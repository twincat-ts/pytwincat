"""Tree items: the wrapper every node of the TwinCAT tree gets, and the registry of its subclasses."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar

import comtypes.gen.EnvDTE as EnvDTE
import comtypes.gen.TCatSysManagerLib as TC
from comtypes import COMError

from pytc.dump import dump
from pytc.interop.com_wrapper import ComWrapper
from pytc.log import logger
from pytc.sysman.constants import TreeItemType, TreeRoot, VariableDirection


E_NOINTERFACE = -2147467262


if TYPE_CHECKING:
    from pytc.sysman.system_manager import SystemManager
    from pytc.sysman.variable import Variable


class TreeItemNotFoundError(LookupError):
    """No item in the TwinCAT tree has the requested path."""

    def __init__(self, tree_path: str, system_manager: SystemManager):
        parts = tree_path.split("^")
        message = f"No tree item at {tree_path!r}: {parts[0]!r} is not a tree root (roots: {', '.join(TreeRoot)})"

        for depth in range(len(parts) - 1, 0, -1):
            parent = system_manager.TryLookupItem("^".join(parts[:depth]))
            if parent is None:
                continue

            children = ", ".join(repr(child.Name) for child in parent.Children) or "none"
            message = f"No tree item at {tree_path!r}: {parent.TreePath!r} has no child {parts[depth]!r} (its children: {children})"
            break

        super().__init__(message)


@dataclass(frozen=True)
class TreeItemInfo:
    """Point-in-time copy of a tree item's properties; never refreshed."""

    name: str
    kind: str
    tree_path: str
    item_type: TreeItemType | int
    item_sub_type: int | None
    item_sub_type_name: str | None
    children: tuple[TreeItemInfo, ...] = ()


class TreeItem(ComWrapper):
    """Live wrapper over a node in the TwinCAT tree (`ITcSmTreeItem`); every property reads through to the system manager."""

    ITEM_TYPE: ClassVar[TreeItemType | None] = None
    _registry: ClassVar[dict[int, type[TreeItem]]] = {}

    def __init_subclass__(cls, item_type: TreeItemType | None = None, **kwargs: Any) -> None:
        """Register `cls` as the wrapper `Create` uses for `item_type`."""
        super().__init_subclass__(**kwargs)
        if item_type is None:
            return

        if registered := TreeItem._registry.get(item_type):
            raise TypeError(f"{cls.__name__} and {registered.__name__} both register {item_type.name}")

        cls.ITEM_TYPE = item_type
        TreeItem._registry[item_type] = cls

    def __init__(self, node: TC.ITcSmTreeItem10, system_manager: SystemManager):
        super().__init__(node)
        self.__node = node
        self.SystemManager = system_manager

    @staticmethod
    def Create(node: TC.ITcSmTreeItem, system_manager: SystemManager) -> TreeItem:
        """Wrap `node` in the class registered for its item type, or in a plain TreeItem."""
        node = node.QueryInterface(TC.ITcSmTreeItem10)
        return TreeItem._registry.get(node.ItemType, TreeItem)(node, system_manager)

    def __repr__(self) -> str:
        return f"<{type(self).__name__} {self.TreePath}>"

    @property
    def Name(self) -> str:
        return self.__node.Name

    @property
    def TreePath(self) -> str:
        """Path from the tree root, such as `TIPC^Plc^Plc Project^MAIN`."""
        return self.__node.PathName

    @property
    def ItemSubTypeName(self) -> str:
        return self.__node.ItemSubTypeName

    @property
    def ItemSubType(self) -> int:
        """TwinCAT's number for the model of a device or box."""
        return self.__node.ItemSubType

    @property
    def ItemType(self) -> TreeItemType | int:
        """What the item is, or TwinCAT's number for a type that `TreeItemType` lacks."""
        raw = self.__node.ItemType
        return TreeItemType(raw) if raw in TreeItemType else raw

    @property
    def Comment(self) -> str:
        return self.__node.Comment

    @Comment.setter
    def Comment(self, text: str) -> None:
        self.__node.Comment = text

    @property
    def Disabled(self) -> bool:
        return bool(self.__node.Disabled)

    @property
    def ChildCount(self) -> int:
        return self.__node.ChildCount

    def Child(self, index: int) -> TreeItem:
        """The child at 1-based `index`."""
        return TreeItem.Create(self.__node.Child(index), self.SystemManager)

    @property
    def Children(self) -> list[TreeItem]:
        """The children TwinCAT can hand out; it fails to cast some, such as a safety project's References, and those are skipped."""
        children: list[TreeItem] = []
        for index in range(1, self.ChildCount + 1):
            try:
                children.append(self.Child(index))
            except COMError as error:
                if error.hresult != E_NOINTERFACE:
                    raise

                logger.bind(tree_path=self.TreePath, index=index).debug(f"Skipped child {index}, which TwinCAT cannot hand out: {error.details[0]}")

        return children

    def LookupChild(self, name: str) -> TreeItem:
        """The direct child called `name`; raises TreeItemNotFoundError if there is none."""
        try:
            node = self.__node.LookupChild(name)
        except COMError as error:
            if error.hresult != TC.TSM_E_ITEMNOTFOUND:
                error.add_note(f"Looking up child {name!r} of {self.TreePath!r}")
                raise

            raise TreeItemNotFoundError(f"{self.TreePath}^{name}", self.SystemManager) from error

        return TreeItem.Create(node, self.SystemManager)

    def CreateChildItem(self, name: str, sub_type: int, info: Any = None, before: str = "") -> TreeItem:
        """Create a child of `sub_type`, whatever wrapper it gets; `info` is TwinCAT's type-specific vInfo argument (see docs/plc-code.md)."""
        try:
            node = self.__node.CreateChild(
                name,
                sub_type,
                before,
                info,
            )
        except COMError as error:
            # Interface property accessors are created, then TwinCAT fails to hand them back.
            if error.hresult != E_NOINTERFACE:
                raise

            node = self.__node.LookupChild(name)

        return TreeItem.Create(node, self.SystemManager)

    def CreateChild[T: TreeItem](self, name: str, cls: type[T], info: Any = None, before: str = "") -> T:
        """Create a `cls` child; `info` is TwinCAT's type-specific vInfo argument (see docs/plc-code.md)."""
        if cls.ITEM_TYPE is None:
            raise TypeError(f"{cls.__name__} is not registered for an item type")

        child = self.CreateChildItem(
            name,
            cls.ITEM_TYPE,
            info,
            before,
        )
        if not isinstance(child, cls):
            raise TypeError(f"TwinCAT created {child!r} instead of a {cls.__name__}; check the info argument")

        return child

    def DeleteChild(self, name: str) -> None:
        self.__node.DeleteChild(name)

    def ChildrenOfType[T: TreeItem](self, cls: type[T]) -> list[T]:
        """The children wrapped by `cls` or a subclass, which includes mixins."""
        return [child for child in self.Children if isinstance(child, cls)]

    @property
    def Descendants(self) -> Iterator[TreeItem]:
        """Every item below this one, depth first, fetched as you iterate."""
        for child in self.Children:
            yield child
            yield from child.Descendants

    def DescendantsOfType[T: TreeItem](self, cls: type[T]) -> Iterator[T]:
        return (item for item in self.Descendants if isinstance(item, cls))

    @property
    def Parent(self) -> TreeItem | None:
        """The parent item, or None for a root such as TIPC (whose COM Parent fails with E_FAIL)."""
        try:
            parent = self.__node.Parent
        except COMError:
            return None

        return TreeItem.Create(parent, self.SystemManager) if parent else None

    @property
    def Ancestors(self) -> Iterator[TreeItem]:
        """The parent, its parent, and so on up to the root."""
        item = self.Parent
        while item is not None:
            yield item
            item = item.Parent

    def AncestorsOfType[T: TreeItem](self, cls: type[T]) -> Iterator[T]:
        return (item for item in self.Ancestors if isinstance(item, cls))

    def NearestAncestor[T: TreeItem](self, cls: type[T]) -> T | None:
        return next(self.AncestorsOfType(cls), None)

    def VariableCount(self, direction: VariableDirection) -> int:
        """How many `direction` variables this item and everything below it carry."""
        return self.__node.VarCount(direction)

    def Variables(self, direction: VariableDirection) -> list[Variable]:
        """The top-level `direction` variables of this item and everything below it, such as a terminal's PDO entries."""
        # Imported here because variable.py subclasses TreeItem.
        from pytc.sysman.variable import Variable

        count = self.VariableCount(direction)
        variables: list[Variable] = []
        for index in range(1, count + 1):
            node = self.__node.Var(direction, index)
            item = TreeItem.Create(node, self.SystemManager)
            if isinstance(item, Variable):
                variables.append(item)

        return variables

    @property
    def ProjectFile(self) -> Path | None:
        """The file the IDE saves this item in, or None for items that live inside their parent's file or outside the IDE."""
        try:
            project_item = self.__node.VSProjectItem
        except COMError:
            return None

        if project_item is None:
            return None

        for interface in (EnvDTE.ProjectItem, EnvDTE.Project):
            try:
                handle = project_item.QueryInterface(interface)
            except COMError:
                continue

            path = handle.FileNames(1) if isinstance(handle, EnvDTE.ProjectItem) else handle.FullName
            return Path(path) if path else None

        return None

    def ProduceXml(self, recursive: bool = True) -> str:
        """The item's configuration as XML, in one call; prefer this to walking large subtrees."""
        return self.__node.ProduceXml(recursive)

    def ConsumeXml(self, xml: str) -> None:
        """Apply the settings in `xml`, which uses the same schema as `ProduceXml`."""
        self.__node.ConsumeXml(xml)

    def Snapshot(self, max_depth: int | None = None) -> TreeItemInfo:
        """Copy this item and its descendants down to `max_depth` levels (None for the whole subtree, 0 for none)."""
        if max_depth is None or max_depth > 0:
            next_depth = None if max_depth is None else max_depth - 1
            children = tuple(child.Snapshot(next_depth) for child in self.Children)
        else:
            children = ()

        has_sub_type = (sub_type := self.ItemSubType) > 0
        return TreeItemInfo(
            name=self.Name,
            kind=type(self).__name__,
            tree_path=self.TreePath,
            item_type=self.ItemType,
            item_sub_type=sub_type if has_sub_type else None,
            item_sub_type_name=self.ItemSubTypeName if has_sub_type else None,
            children=children,
        )

    def DumpInfo(self, max_depth: int | None = None) -> None:
        """Print `Snapshot` as a tree."""
        dump(self.Snapshot(max_depth))
