"""I/O devices (fieldbus masters) and the boxes and terminals on them, under the I/O Devices (TIID) root."""

from __future__ import annotations

from dataclasses import dataclass

import comtypes.gen.TCatSysManagerLib as TC

from pytc.interop.com_wrapper import ComInterface
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


@dataclass(frozen=True)
class EtherCatIdentity:
    """The identity object (CoE 0x1018) of an EtherCAT slave as configured."""

    vendor_id: int
    product_code: int
    revision: int
    serial_number: int


class EtherCatSlaveMixin(TreeItem):
    """`ITcEtherCATSlave`: the identity of an EtherCAT box; boxes on other fieldbuses raise COMError."""

    __wrapped = ComInterface(TC.ITcEtherCATSlave)

    @property
    def Identity(self) -> EtherCatIdentity:
        """The identity the configuration expects of the slave."""
        return EtherCatIdentity(
            vendor_id=self.__wrapped.vendorId,
            product_code=self.__wrapped.ProductCode,
            revision=self.__wrapped.RevisionNumber,
            serial_number=self.__wrapped.SerialNumber,
        )


class IoDevice(TreeItem, item_type=TreeItemType.DEVICE):
    """A fieldbus master such as `Device 1 (EtherCAT)`."""

    @property
    def Children(self) -> list[TreeItem]:
        """The boxes directly on the device; TwinCAT also lists every box further down the bus as a child, and those are left out."""
        return [child for child in super().Children if child.TreePath == f"{self.TreePath}^{child.Name}"]


class Box(EtherCatSlaveMixin, item_type=TreeItemType.BOX):
    """A box on a fieldbus, such as an EtherCAT coupler or terminal; its process data comes from `Variables`."""


class Terminal(TreeItem, item_type=TreeItemType.TERM):
    """A terminal on a non-EtherCAT bus coupler, such as a K-bus terminal."""
