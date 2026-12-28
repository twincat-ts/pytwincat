"""PLC project structure: the project, its code application and tasks."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import comtypes.gen.TCatSysManagerLib as TC
from comtypes import COMError

from pytc.interop.com_wrapper import ComInterface
from pytc.log import logger
from pytc.plc.container import PlcObjectContainer
from pytc.plc.library import LibraryManager
from pytc.plc.online import PlcOnlineMixin, PlcOnlineStatus
from pytc.sysman.constants import TreeItemType
from pytc.sysman.project_root import ProjectRootMixin
from pytc.sysman.tree_item import TreeItem, TreeItemInfo


class PlcProjectMixin(TreeItem):
    """`ITcPlcProject2`: compiling a PLC project and producing its boot project."""

    __wrapped = ComInterface(TC.ITcPlcProject2)

    def CompileProject(self) -> None:
        logger.info("Compiling project.")
        self.__wrapped.CompileProject()

    def GenerateBootProject(self, activate: bool = False) -> None:
        """Write the boot project, and with `activate` also make it the one the target starts with."""
        logger.info(f"Generating boot project with activate={activate}.")
        try:
            self.__wrapped.GenerateBootProject(activate)
        except COMError as error:
            logger.error(f"Failed to generate boot project for {self.Name}: {error} (hresult={error.hresult & 0xFFFFFFFF:#x})")
            raise

    @property
    def BootProjectAutostart(self) -> bool:
        """Whether the target starts the boot project when TwinCAT starts."""
        return bool(self.__wrapped.BootProjectAutostart)

    @BootProjectAutostart.setter
    def BootProjectAutostart(self, enabled: bool) -> None:
        self.__wrapped.BootProjectAutostart = enabled


class PlcProject(ProjectRootMixin, PlcProjectMixin, item_type=TreeItemType.PLCPROJECTDEF):
    """A PLC project node, a direct child of the PLC Configuration (TIPC) root."""

    @property
    def Application(self) -> PlcApplication:
        """The project's code (POUs, DUTs, GVLs, tasks)."""
        application = self.NestedProject
        if not isinstance(application, PlcApplication):
            raise TypeError(f"{self.TreePath} nests {application!r}, not a PLC application")

        return application

    @property
    def Libraries(self) -> LibraryManager:
        """The application's References node, which adds and lists libraries and placeholders."""
        managers = self.Application.ChildrenOfType(LibraryManager)
        if not managers:
            raise LookupError(f"{self.Application.TreePath} has no References node")

        return managers[0]

    @property
    def Instance(self) -> TreeItem | None:
        """The PLC's TcCOM instance (`<name> Instance`), which owns the process image variables such as `PlcTask Inputs`."""
        return next((child for child in super().Children if child.ItemType == TreeItemType.TCOMPLCOBJECT), None)


class PlcIecProjectMixin(TreeItem):
    """`ITcPlcIECProject7`: checks, static analysis and library export of PLC code."""

    __wrapped = ComInterface(TC.ITcPlcIECProject7)

    def CheckAllObjects(self) -> None:
        """Compile every object, including those the application does not use."""
        self.__wrapped.CheckAllObjects()

    def RunStaticAnalysis(self, check_all: bool = True) -> None:
        """Run TE1200 static analysis; `check_all` includes objects the application does not use."""
        self.__wrapped.RunStaticAnalysis(check_all)

    def ExportToSarif(self, path: str | Path) -> None:
        """Write the last build's and static analysis's messages as a SARIF log."""
        self.__wrapped.ExportToSarif(str(path))

    def SaveAsLibrary(self, path: str | Path, install: bool = False, encrypt: bool = False) -> None:
        """Save the PLC code as a library file.

        Args:
            path: Where to write the library.
            install: Also install the library in the library repository.
            encrypt: Encrypt the library.
        """
        self.__wrapped.SaveAsLibrary2(str(path), encrypt, install)


@dataclass(frozen=True, kw_only=True)
class PlcApplicationInfo(TreeItemInfo):
    """Point-in-time copy of a PLC application's subtree and online state; never refreshed."""

    online: PlcOnlineStatus


class PlcApplication(PlcIecProjectMixin, PlcOnlineMixin, PlcObjectContainer, item_type=TreeItemType.PLCAPP):
    """The code side of a PLC project (`TIPC^<name>^<name> Project`)."""

    def Snapshot(self, max_depth: int | None = None) -> PlcApplicationInfo:
        """Copy this application's subtree down to `max_depth` levels, with its online state."""
        tree = super().Snapshot(max_depth)
        return PlcApplicationInfo(**vars(tree), online=self.OnlineStatus())


class PlcTaskReferenceMixin(TreeItem):
    """`ITcPlcTaskReference`: the real-time task a PLC task reference runs on."""

    __wrapped = ComInterface(TC.ITcPlcTaskReference)

    @property
    def LinkedTask(self) -> str:
        """Tree path of the real-time task, such as `TIRT^PlcTask`."""
        return self.__wrapped.LinkedTask

    @LinkedTask.setter
    def LinkedTask(self, tree_path: str) -> None:
        self.__wrapped.LinkedTask = tree_path


class PlcTask(PlcTaskReferenceMixin, item_type=TreeItemType.PLCTASK):
    """A PLC task reference; its children are the programs it calls."""
