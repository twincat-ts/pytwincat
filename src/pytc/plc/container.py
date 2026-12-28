"""The PLC application and its folders, with helpers that create Structured Text objects in them."""

from __future__ import annotations

import re
from collections.abc import Sequence
from pathlib import Path

from pytc.plc.constants import IecLanguage
from pytc.plc.data import Alias, Enumeration, Gvl, Struct, Union
from pytc.plc.pou import Function, FunctionBlock, Interface, Program
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


ST = str(IecLanguage.ST.value)
PLC_IMPORT_SUB_TYPE = 58
"""`CreateChild` sub type that adds an existing .TcPOU, .TcDUT, .TcGVL or .TcIO file; TwinCAT copies it into the project."""
PLC_OBJECT_SUFFIXES = (".TcPOU", ".TcDUT", ".TcGVL", ".TcIO")
"""Suffixes of the PLC object files that `ImportFile` accepts."""
OBJECT_NAME = re.compile(r'<(?:POU|DUT|GVL|Itf)\s+Name="([^"]+)"')
"""The object's name in a PLC object file's XML."""


class PlcObjectContainer(TreeItem):
    """A PLC application or folder, which holds POUs, DUTs, GVLs and folders."""

    def CreateFolder(self, name: str) -> Folder:
        return self.CreateChild(name, Folder)

    def EnsureFolder(self, name: str) -> Folder:
        """The child folder called `name`, created when there is none."""
        existing = next((folder for folder in self.ChildrenOfType(Folder) if folder.Name == name), None)
        return existing or self.CreateFolder(name)

    def ImportFile(self, path: str | Path) -> TreeItem:
        """Add a copy of an existing PLC object file and return the new object; the source file is left alone."""
        path = Path(path)
        name = object_name(path)
        self.CreateChildItem("", PLC_IMPORT_SUB_TYPE, str(path.resolve()))
        return self.LookupChild(name)

    def ImportFolder(self, directory: str | Path) -> list[TreeItem]:
        """Import every PLC object file below `directory`, mirroring its subfolders as PLC folders; returns the new objects."""
        directory = Path(directory)
        files = [path for path in sorted(directory.iterdir()) if path.suffix in PLC_OBJECT_SUFFIXES]
        imported = [self.ImportFile(path) for path in files]

        subdirectories = sorted(path for path in directory.iterdir() if path.is_dir())
        for subdirectory in subdirectories:
            folder = self.EnsureFolder(subdirectory.name)
            imported += folder.ImportFolder(subdirectory)

        return imported

    def CreateProgram(self, name: str) -> Program:
        return self.CreateChild(name, Program, IecLanguage.ST)

    def CreateFunctionBlock(self, name: str, extends: str | None = None, implements: Sequence[str] = ()) -> FunctionBlock:
        """Create a function block that extends the block `extends` and implements the interfaces in `implements`."""
        if not extends and not implements:
            return self.CreateChild(name, FunctionBlock, IecLanguage.ST)

        info = [ST]
        if extends:
            info += ["Extends", extends]
        if implements:
            info += ["Implements", ", ".join(implements)]
        return self.CreateChild(name, FunctionBlock, info)

    def CreateFunction(self, name: str, return_type: str) -> Function:
        """Create a function that returns `return_type`, such as `"BOOL"`."""
        return self.CreateChild(name, Function, [ST, return_type])

    def CreateInterface(self, name: str, extends: Sequence[str] = ()) -> Interface:
        return self.CreateChild(name, Interface, ", ".join(extends))

    def CreateStruct(self, name: str, fields: str = "") -> Struct:
        """Create a struct whose body is `fields`, e.g. `"x : INT;\\ny : REAL;"`."""
        return self.CreateChild(name, Struct, _dut(name, f"STRUCT\n{_indent(fields)}END_STRUCT"))

    def CreateUnion(self, name: str, fields: str) -> Union:
        """Create a union whose body is `fields`, e.g. `"raw : DWORD;\\nreal : REAL;"`."""
        return self.CreateChild(name, Union, _dut(name, f"UNION\n{_indent(fields)}END_UNION"))

    def CreateEnumeration(self, name: str, values: Sequence[str], base_type: str = "") -> Enumeration:
        """Create an enumeration from `values` such as `["Idle := 0", "Busy"]`, optionally on `base_type` such as `"UINT"`."""
        return self.CreateChild(name, Enumeration, _dut(name, f"(\n{_indent(',\n'.join(values))}){base_type};"))

    def CreateAlias(self, name: str, aliased_type: str) -> Alias:
        return self.CreateChild(name, Alias, _dut(name, f"{aliased_type};"))

    def CreateGvl(self, name: str) -> Gvl:
        return self.CreateChild(name, Gvl, "")


class Folder(PlcObjectContainer, item_type=TreeItemType.PLCFOLDER):
    pass


def object_name(path: Path) -> str:
    """The name of the POU, DUT, GVL or interface a PLC object file holds; raises ValueError for other files."""
    match = OBJECT_NAME.search(path.read_text(encoding="utf-8-sig"))
    if match is None:
        raise ValueError(f"{path} is not a TwinCAT PLC object file")

    return match[1]


def _dut(name: str, body: str) -> str:
    """TwinCAT picks the DUT kind from this text, and creates an alias for anything it can't parse."""
    return f"TYPE {name} :\n{body}\nEND_TYPE\n"


def _indent(lines: str) -> str:
    return "".join(f"\t{line}\n" for line in lines.splitlines())
