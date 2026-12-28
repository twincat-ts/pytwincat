"""TwinSAFE groups and the folder of alias devices each one owns."""

from __future__ import annotations

from pytc.safety.files import AliasDevice, SalFile
from pytc.safety.sds import AliasDeviceInfo
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


class AliasDeviceFolder(TreeItem, item_type=TreeItemType.SAF_ALIASDEV):
    """A group's `Alias Devices` folder; alias devices may sit in subfolders."""

    @property
    def AliasDevices(self) -> list[AliasDevice]:
        """Every alias device in the folder, including its subfolders."""
        return list(self.DescendantsOfType(AliasDevice))


class SafetyGroup(TreeItem, item_type=TreeItemType.SAF_GROUP):
    """A TwinSAFE group: one .sal file of safety logic and the alias devices it reads and writes."""

    @property
    def AliasDevices(self) -> list[AliasDevice]:
        """Every alias device in the group's alias device folders."""
        devices: list[AliasDevice] = []
        for folder in self.ChildrenOfType(AliasDeviceFolder):
            devices.extend(folder.AliasDevices)

        return devices

    def AliasDeviceInfos(self) -> dict[int, AliasDeviceInfo]:
        """Each alias device's .sds content, keyed by the SDS ID the .sal file uses."""
        infos = [device.Info() for device in self.AliasDevices]
        return {info.sds_id: info for info in infos}

    @property
    def LogicFile(self) -> SalFile:
        """The group's .sal file; raises LookupError when it has none."""
        sal_files = self.ChildrenOfType(SalFile)
        if not sal_files:
            raise LookupError(f"{self.TreePath} has no .sal file")

        return sal_files[0]
