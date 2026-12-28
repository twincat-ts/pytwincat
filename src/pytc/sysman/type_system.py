"""The system manager's type system: every data type the configuration knows, from BOOL to PLC structs and TcCOM types."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import comtypes.gen.TCatSysManagerLib as TC
from comtypes import GUID, COMError

from pytc.dump import dump
from pytc.interop.com_wrapper import ComInterface, ComWrapper


@dataclass(frozen=True)
class DataTypeMember:
    """A field of a struct or function block type."""

    name: str
    data_type: DataType
    bit_offset: int
    """`[bit]` Offset from the start of the owning type."""


@dataclass(frozen=True)
class DataTypeMemberInfo:
    """Point-in-time copy of a data type member; never refreshed."""

    name: str
    data_type: str
    """The full name of the member's type."""
    bit_offset: int
    """`[bit]` Offset from the start of the owning type."""


@dataclass(frozen=True)
class DataTypeInfo:
    """Point-in-time copy of a data type's properties; never refreshed."""

    name: str
    full_name: str
    guid: str
    byte_size: int
    """`[byte]` Size of the type."""
    members: tuple[DataTypeMemberInfo, ...]


class DataType(ComWrapper):
    """One data type (`ITcTypeInstance10`)."""

    __wrapped = ComInterface(TC.ITcTypeInstance10)

    def __repr__(self) -> str:
        return f"<DataType {self.FullName}>"

    @property
    def Name(self) -> str:
        return self.__wrapped.Name

    @property
    def FullName(self) -> str:
        """The name qualified by its namespace or library, such as `Tc2_MC2.AXIS_REF`."""
        return self.__wrapped.FullName

    @property
    def Namespace(self) -> str:
        return self.__wrapped.Namespace

    @property
    def Guid(self) -> GUID:
        return self.__wrapped.Guid

    @property
    def ByteSize(self) -> int:
        return self.__wrapped.ByteSize

    @property
    def IecDeclaration(self) -> str:
        """The `TYPE ... END_TYPE` source, or an empty string for types that have none, such as library types."""
        return self.__wrapped.IecDeclaration

    @property
    def CDeclaration(self) -> str:
        return self.__wrapped.CDeclaration

    @property
    def Members(self) -> list[DataTypeMember]:
        """The fields of a struct or function block, in declaration order; empty for other types."""
        members: list[DataTypeMember] = []
        for index in range(self.__wrapped.ChildItemCount):
            name = self.__wrapped.GetChildItemName(index).removeprefix(".")
            data_type = DataType(self.__wrapped.GetChildItemType(index))
            bit_offset = self.__wrapped.GetChildItemBitOffs(index)
            members.append(DataTypeMember(name, data_type, bit_offset))

        return members

    def ExportXml(self, recursive: bool = False) -> str:
        """The type as TMC-style XML; `recursive` includes the types it depends on."""
        return self.__wrapped.ExportXml(recursive)

    def Snapshot(self) -> DataTypeInfo:
        """A copy of the type's properties and members."""
        members: list[DataTypeMemberInfo] = []
        for member in self.Members:
            members.append(DataTypeMemberInfo(member.name, member.data_type.FullName, member.bit_offset))

        return DataTypeInfo(
            self.Name,
            self.FullName,
            str(self.Guid),
            self.ByteSize,
            tuple(members),
        )

    def DumpInfo(self) -> None:
        """Print the snapshot as a tree."""
        dump(self.Snapshot())


class TypeSystem(ComWrapper):
    """The data types of one system manager (`ITcTypeSystem3`); look types up by GUID, or by name with `Find`."""

    __wrapped = ComInterface(TC.ITcTypeSystem3)

    def __len__(self) -> int:
        return self.__wrapped.TypeCount

    def __iter__(self) -> Iterator[DataType]:
        """Every type, fetched as you iterate; a full pass over a few hundred types takes about half a second."""
        for index in range(len(self)):
            yield DataType(self.__wrapped.Type(index))

    def Lookup(self, guid: GUID | str) -> DataType:
        """The type with `guid`; raises COMError if there is none."""
        key = GUID(guid) if isinstance(guid, str) else guid
        return DataType(self.__wrapped.LookupType(key))

    def Find(self, name: str) -> DataType | None:
        """The first type whose name or full name is `name`, such as `AXIS_REF` or `Tc2_MC2.AXIS_REF`."""
        return next((data_type for data_type in self if name in (data_type.Name, data_type.FullName)), None)

    def Create(self, xml: str) -> DataType:
        """Add a type described by TMC-style `<DataType>` XML."""
        return DataType(self.__wrapped.CreateType(xml))

    def CreateTemporary(self, xml: str) -> DataType:
        """Add a type that TwinCAT drops when nothing references it any more."""
        return DataType(self.__wrapped.CreateTemporaryDataType(xml))

    def Delete(self, data_type: DataType) -> None:
        """Remove `data_type` from the type system."""
        self.__wrapped.DeleteType(data_type.Guid)

    def ImportTmcFile(self, path: str | Path) -> None:
        """Add the data types declared in a `.tmc` file."""
        self.__wrapped.ImportDataTypesFromTmcFile(str(path))

    def Contains(self, guid: GUID | str) -> bool:
        """Whether a type with `guid` exists."""
        try:
            self.Lookup(guid)
        except COMError:
            return False

        return True
