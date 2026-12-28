"""The content of an alias device's .sds file: which signals a safe terminal or standard signal carries."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass


@dataclass(frozen=True)
class AliasDeviceIo:
    """One signal of an alias device, as the .sds file declares it."""

    name: str
    direction: str | None
    """`In` or `Out` as seen from the safety logic; standard alias devices leave it out."""
    data_type: str
    bit_size: int
    """`[bit]` Size of the signal."""
    bit_offset: int
    """`[bit]` Offset in the safety message."""
    data_bit_offset: int | None
    """`[bit]` Offset in the safe data, or None for protocol fields such as the command and CRC."""

    @classmethod
    def from_element(cls, element: ET.Element) -> AliasDeviceIo:
        data_bit_offset = int(element.findtext("BitOffsData", "-1"))
        return cls(
            name=element.findtext("Name", ""),
            direction=element.findtext("Direction"),
            data_type=element.findtext("DataType", ""),
            bit_size=int(element.findtext("BitSize", "0")),
            bit_offset=int(element.findtext("BitOffsMessage", "0")),
            data_bit_offset=None if data_bit_offset < 0 else data_bit_offset,
        )


@dataclass(frozen=True)
class AliasDeviceInfo:
    """Point-in-time copy of an alias device's .sds file; never refreshed."""

    name: str
    """The .sds file name without its extension."""
    sds_id: int
    """The ID the .sal file uses to refer to this device."""
    standard: bool
    """A standard (non-safe) signal from or to the PLC, rather than a safe terminal."""
    ios: tuple[AliasDeviceIo, ...]

    @classmethod
    def parse(cls, name: str, sds_xml: str) -> AliasDeviceInfo:
        root = ET.fromstring(sds_xml)
        return cls(
            name=name,
            sds_id=int(root.findtext("SDSID", "0")),
            standard=root.find("StandardAliasDevice") is not None,
            ios=tuple(AliasDeviceIo.from_element(io) for io in root.iter("IO")),
        )

    def io_for_channel(self, direction: str, channel: int) -> AliasDeviceIo | None:
        """The signal a .sal `aliasDeviceIoUsage` with `channel` refers to; a standard device has only one."""
        if self.standard:
            return self.ios[0] if self.ios else None

        for io in self.ios:
            if io.direction == direction and io.data_bit_offset == channel - 1:
                return io

        return None
