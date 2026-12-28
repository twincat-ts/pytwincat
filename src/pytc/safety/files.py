"""Files in a TwinSAFE project: the group logic (.sal), alias devices (.sds), generated code and the target system config."""

from __future__ import annotations

from pathlib import Path

from pytc.safety.sal import SafetyLogic
from pytc.safety.sds import AliasDeviceInfo
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


class SafetyFile(TreeItem):
    """A tree item that stands for one file of the safety project; TwinCAT's COM API exposes nothing of its content."""

    @property
    def FilePath(self) -> Path:
        """Where the file is on disk; raises RuntimeError outside the IDE, where TwinCAT does not report it."""
        path = self.ProjectFile
        if path is None:
            raise RuntimeError(f"TwinCAT reports no file for {self.TreePath}; safety files are only located in the IDE")

        return path

    def ReadText(self) -> str:
        """The file's content; TwinCAT writes a BOM, which is dropped."""
        return self.FilePath.read_text(encoding="utf-8-sig")


class SalFile(SafetyFile, item_type=TreeItemType.SAF_SAL_FILE):
    """A safety group's logic (`<group>.sal`): the function block networks and the variables between them."""

    def Logic(self) -> SafetyLogic:
        """The logic parsed from the file as it is on disk now."""
        return SafetyLogic.parse(self.ReadText())


class HeaderFile(SafetyFile, item_type=TreeItemType.SAF_H_FILE):
    """A C header file of the safety project."""


class SourceFile(SafetyFile, item_type=TreeItemType.SAF_C_FILE):
    """A C source file of the safety project."""


class SystemConfigFile(SafetyFile, item_type=TreeItemType.SAF_SYSTEMCONFIG):
    """The safety project's target system settings (`TargetSystemConfig.xml`)."""


class DependentFile(SafetyFile, item_type=TreeItemType.SAF_DEPENDENTFILE):
    """A file saved alongside another, such as the diagram layout of a .sal file."""


class GeneratedCodeFolder(TreeItem, item_type=TreeItemType.SAF_GENERATEDCODE):
    """The C code TwinCAT generates from a safety project for safety-on-PLC targets."""


class AliasDevice(SafetyFile, item_type=TreeItemType.SAF_SDS_FILE):
    """An alias device (`.sds`): a safe terminal or a standard signal the safety logic reads or writes."""

    def Info(self) -> AliasDeviceInfo:
        """The device's .sds content, read from disk now."""
        return AliasDeviceInfo.parse(self.FilePath.stem, self.ReadText())
