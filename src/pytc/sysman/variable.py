"""Process image variables (I/O, PLC instance, NC) and the links between them."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass

import comtypes.gen.TCatSysManagerLib as TC

from pytc.interop.com_wrapper import ComInterface
from pytc.sysman.constants import TreeItemType, VariableDirection
from pytc.sysman.tree_item import TreeItem


@dataclass(frozen=True)
class VariableLink:
    """One link from a variable to another, as TwinCAT stores it on the variable."""

    tree_path: str
    """Tree path of the variable at the other end."""
    offset: int
    """`[bit]` Where the linked range starts in this variable."""
    linked_offset: int
    """`[bit]` Where the linked range starts in the other variable."""
    size: int
    """`[bit]` Length of the linked range."""


@dataclass(frozen=True)
class BitRange:
    """The part of two variables a link connects; the default links the whole of both."""

    offset: int = 0
    """`[bit]` Where the range starts in the first variable."""
    other_offset: int = 0
    """`[bit]` Where the range starts in the second variable."""
    size: int = 0
    """`[bit]` Length of the range; 0 links the whole variable."""


@dataclass(frozen=True)
class MappingLink:
    """One link in the system manager's mapping export (`ProduceMappingInfo`), with both ends as full tree paths."""

    variable_a: str
    """Tree path of the link's `VarA` end."""
    variable_b: str
    """Tree path of the link's `VarB` end."""

    @classmethod
    def parse(cls, mapping_xml: str) -> list[MappingLink]:
        """Every link in a `<VarLinks>` document; each `Link` names its variables relative to the enclosing owners."""
        root = ET.fromstring(mapping_xml)
        links: list[MappingLink] = []
        for owner_a in root.iter("OwnerA"):
            for owner_b in owner_a.iter("OwnerB"):
                for link in owner_b.iter("Link"):
                    variable_a = f"{owner_a.get('Name')}^{link.get('VarA')}"
                    variable_b = f"{owner_b.get('Name')}^{link.get('VarB')}"
                    links.append(cls(variable_a, variable_b))

        return links


@dataclass(frozen=True)
class VariableInfo:
    """Point-in-time copy of a variable's definition; never refreshed."""

    name: str
    tree_path: str
    data_type: str
    bit_size: int
    """`[bit]` Size of the variable."""
    bit_address: int
    """`[bit]` Offset in the owner's process image."""
    direction: VariableDirection
    links: tuple[VariableLink, ...]


class VariableMixin(TreeItem):
    """`ITcVariable2`: the links of a process image variable."""

    __wrapped = ComInterface(TC.ITcVariable2)

    @property
    def LinkCount(self) -> int:
        return self.__wrapped.LinkCount

    @property
    def Links(self) -> list[VariableLink]:
        """Each link as TwinCAT stores it on this variable."""
        links: list[VariableLink] = []
        for index in range(self.LinkCount):
            offset, linked_offset, size, _ = self.__wrapped.GetLinkedVariableOffsSize(index)
            tree_path = self.__wrapped.GetPathOfLinkedVariable(index)
            link = VariableLink(
                tree_path,
                offset,
                linked_offset,
                size,
            )
            links.append(link)

        return links

    @property
    def LinkedVariables(self) -> list[Variable]:
        """The variables at the other end of each link."""
        variables: list[Variable] = []
        for index in range(self.LinkCount):
            linked = self.__wrapped.GetLinkedVariable(index)
            item = TreeItem.Create(linked, self.SystemManager)
            if isinstance(item, Variable):
                variables.append(item)

        return variables

    def OwnerOfType[T: TreeItem](self, cls: type[T]) -> T | None:
        """The nearest owner registered as `cls`, such as the `Box` a PDO entry belongs to."""
        if cls.ITEM_TYPE is None:
            raise TypeError(f"{cls.__name__} is not registered for an item type")

        owner = self.__wrapped.GetOwnerByType(cls.ITEM_TYPE)
        if not owner:
            return None

        item = TreeItem.Create(owner, self.SystemManager)
        return item if isinstance(item, cls) else None


class Variable(VariableMixin, TreeItem, item_type=TreeItemType.VAR):
    """A process image variable; its children are the members of a structured variable."""

    def LinkTo(self, other: Variable | str, bits: BitRange = BitRange()) -> None:
        """Link this variable to `other`, a variable or tree path, over `bits`."""
        other_path = other if isinstance(other, str) else other.TreePath
        self.SystemManager.LinkVariables(self.TreePath, other_path, bits)

    def Unlink(self, other: Variable | str | None = None) -> None:
        """Remove the link to `other`, or every link of this variable when `other` is None."""
        if other is None:
            other_path = ""
        elif isinstance(other, str):
            other_path = other
        else:
            other_path = other.TreePath

        self.SystemManager.UnlinkVariables(self.TreePath, other_path)

    def Info(self) -> VariableInfo:
        """A snapshot of the variable's definition and links."""
        xml = self.ProduceXml(False)
        definition = ET.fromstring(xml).find("VarDef")
        if definition is None:
            raise ValueError(f"{self.TreePath} has no VarDef in its XML")

        in_out = int(definition.findtext("VarInOut", "0"))
        return VariableInfo(
            name=self.Name,
            tree_path=self.TreePath,
            data_type=definition.findtext("VarType", ""),
            bit_size=int(definition.findtext("VarBitSize", "0")),
            bit_address=int(definition.findtext("VarBitAddr", "0")),
            direction=VariableDirection(in_out),
            links=tuple(self.Links),
        )


class VariableGroup(TreeItem, item_type=TreeItemType.VARGRP):
    """A group of variables such as a PDO, `Inputs`, or a PLC task's `PlcTask Inputs`; its children are the variables."""
