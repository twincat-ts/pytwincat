"""Data types (DUTs) and global variable lists."""

from __future__ import annotations

from pytc.plc.code import PlcDeclarationMixin
from pytc.sysman.constants import TreeItemType


class Dut(PlcDeclarationMixin):
    """A data unit type: enumeration, struct, union or alias."""


class Enumeration(Dut, item_type=TreeItemType.PLCDUTENUM):
    pass


class Struct(Dut, item_type=TreeItemType.PLCDUTSTRUCT):
    pass


class Union(Dut, item_type=TreeItemType.PLCDUTUNION):
    pass


class Alias(Dut, item_type=TreeItemType.PLCDUTALIAS):
    pass


class Gvl(PlcDeclarationMixin, item_type=TreeItemType.PLCGVL):
    pass
