"""Fake COM tree nodes and system manager that answer the calls the tree item wrappers make."""

from __future__ import annotations

from typing import Any

import comtypes.gen.TCatSysManagerLib as TC
from comtypes import COMError

from pytc.sysman.system_manager import SystemManager
from pytc.sysman.tree_item import E_NOINTERFACE, TreeItem


def com_error(hresult: int) -> COMError:
    """A COMError with `hresult`, shaped as comtypes raises it."""
    return COMError(hresult, None, (None, None, None, 0, None))


def create(node: Any) -> TreeItem:
    """The wrapper for `node`, with no system manager."""
    return TreeItem.Create(node, None)  # pyright: ignore[reportArgumentType]


class FakeNode:
    """A tree node with children, an optional nested project, variables and XML."""

    def __init__(self, name: str, item_type: int, *children: FakeNode, nested: FakeNode | None = None):
        self.Name = name
        self.ItemType = item_type
        self.children = children
        self.NestedProject = nested
        self.xml = ""
        """What ProduceXml returns."""
        self.variables: dict[int, list[FakeNode]] = {}
        self.Parent: FakeNode | None = None

        owned = [*children, nested] if nested else [*children]
        for child in owned:
            child.Parent = self

    def QueryInterface(self, interface: object) -> FakeNode:
        return self

    @property
    def PathName(self) -> str:
        return f"{self.Parent.PathName}^{self.Name}" if self.Parent else self.Name

    @property
    def ChildCount(self) -> int:
        return len(self.children)

    def Child(self, index: int) -> FakeNode:
        return self.children[index - 1]

    def LookupChild(self, name: str) -> FakeNode:
        child = next((child for child in self.children if child.Name == name), None)
        if child is None:
            raise com_error(TC.TSM_E_ITEMNOTFOUND)

        return child

    def CreateChild(self, name: str, item_type: int, before: str, info: object) -> FakeNode:
        child = FakeNode(name, item_type)
        child.Parent = self
        self.children = (*self.children, child)
        return child

    def VarCount(self, direction: int) -> int:
        return len(self.variables.get(direction, []))

    def Var(self, direction: int, index: int) -> FakeNode:
        return self.variables[direction][index - 1]

    def ProduceXml(self, recursive: bool) -> str:
        return self.xml


class UncastableChildNode(FakeNode):
    """A node whose first child fails to come back, as a safety project's References node does."""

    def Child(self, index: int) -> FakeNode:
        if index == 1:
            raise com_error(E_NOINTERFACE)

        return super().Child(index)


class FakeSysManager:
    """A system manager that resolves tree paths from its roots and records link calls."""

    def __init__(self, *roots: FakeNode):
        self.roots = {root.Name: root for root in roots}
        self.calls: list[tuple[str, tuple[object, ...]]] = []

    def LookupTreeItem(self, tree_path: str) -> FakeNode:
        root, *names = tree_path.split("^")
        if root not in self.roots:
            raise com_error(TC.TSM_E_ITEMNOTFOUND)

        node = self.roots[root]
        for name in names:
            node = node.LookupChild(name)

        return node

    def TryLookupTreeItem(self, tree_path: str) -> tuple[FakeNode | None, bool]:
        try:
            return self.LookupTreeItem(tree_path), True
        except COMError:
            return None, False

    def LinkVariables(self, *args: object) -> None:
        self.calls.append(("LinkVariables", args))

    def UnlinkVariables(self, *args: object) -> None:
        self.calls.append(("UnlinkVariables", args))


def make_system_manager(*roots: FakeNode) -> tuple[SystemManager, FakeSysManager]:
    """A SystemManager over a fake with `roots`, and the fake itself."""
    fake = FakeSysManager(*roots)
    return SystemManager(fake), fake  # pyright: ignore[reportArgumentType]
