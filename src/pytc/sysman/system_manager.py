"""The TwinCAT system manager: the configuration tree, the target, the type system and the links between variables."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Self

import comtypes.gen.TCatSysManagerLib as TC
import comtypes.gen.TcSysManRMLib as TcRM
import pyads
from comtypes import COMError, client

from pytc.ads import AdsConnection, AdsState
from pytc.dump import dump
from pytc.interop.com_wrapper import ComWrapper
from pytc.io import IoDevice
from pytc.log import logger
from pytc.plc import PlcProject
from pytc.safety import SafetyProject
from pytc.sysman.constants import PlatformType, TreeRoot
from pytc.sysman.tree_item import TreeItem, TreeItemInfo, TreeItemNotFoundError
from pytc.sysman.type_system import TypeSystem
from pytc.sysman.variable import BitRange, MappingLink
from pytc.wait import Wait


if TYPE_CHECKING:
    from pytc.ide.project import Project


RESTART_WAIT = Wait(timeout_s=30.0, interval_s=0.5, transient=(pyads.ADSError,))
"""How `StartRestartTwinCat` waits for the target to report Run."""


@dataclass(frozen=True)
class SystemManagerTargetInfo:
    net_id: str
    platform: str
    twincat_started: bool
    ads_state: AdsState | None
    """None when the target does not answer over ADS."""


@dataclass(frozen=True)
class SystemManagerInfo:
    """Point-in-time copy of a system manager's properties; never refreshed."""

    project_name: str
    project_path: str
    target: SystemManagerTargetInfo
    plc_projects: tuple[TreeItemInfo, ...]
    safety_projects: tuple[TreeItemInfo, ...]


class SystemManager(ComWrapper):
    """Live wrapper over a TwinCAT system manager, from `Project.SystemManager` (in the IDE) or `SystemManager.Standalone()`."""

    def __init__(self, system_manager: TC.ITcSysManager18, project: Project | None = None):
        super().__init__(system_manager)
        self.__wrapped = system_manager
        self.Project = project
        self.RemoteManager: TC.ITcSysManagerRM | None = None

    @classmethod
    def Standalone(cls) -> Self:
        """A system manager outside the IDE, for Automation Legacy Mode scripts."""
        remote_manager = client.CreateObject(progid=TcRM.TcSysManagerRM, interface=TC.ITcSysManagerRM)
        instance = cls(remote_manager.CreateSysManager15().QueryInterface(TC.ITcSysManager18))
        instance.RemoteManager = remote_manager
        return instance

    def OpenProject(self, path: str | Path) -> None:
        """Open a `.tsproj` file, for a `Standalone` system manager; in the IDE, open the solution instead."""
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Project file not found: {path}")

        logger.bind(path=str(path)).info("Opening project.")
        try:
            self.__wrapped.OpenConfiguration(str(path))
        except COMError as error:
            logger.bind(path=str(path)).error(f"Failed to open project: {error}; TwinCAT reports: {self.LastErrorMessages}")
            raise

    def SaveProject(self) -> None:
        """Save through the IDE project when there is one; SaveConfiguration only works in Automation Legacy Mode."""
        logger.bind(path=str(self.ProjectFilepath)).info("Saving project.")
        if self.Project is not None:
            self.Project.Save()
        else:
            self.__wrapped.SaveConfiguration()

    @property
    def LastErrorMessages(self) -> str:
        return self.__wrapped.GetLastErrorMessages()

    @property
    def ProjectFilepath(self) -> Path:
        return Path(self.__wrapped.ProjectFilePath)

    @property
    def ProjectName(self) -> str:
        return self.__wrapped.ProjectName

    @property
    def TargetPlatforms(self) -> list[str]:
        return list(self.__wrapped.ConfigurationManager.TargetPlatforms)

    @property
    def ActiveTargetPlatform(self) -> str:
        """The platform a build is for, such as `TwinCAT RT (x64)`."""
        return self.__wrapped.ConfigurationManager.ActiveTargetPlatform

    @ActiveTargetPlatform.setter
    def ActiveTargetPlatform(self, platform: PlatformType | str) -> None:
        self.__wrapped.ConfigurationManager.ActiveTargetPlatform = str(platform)

    @property
    def TargetNetId(self) -> str:
        """AMS NetID of the target that `Activate`, `StartRestartTwinCat` and a login act on."""
        return self.__wrapped.GetTargetNetId()

    @TargetNetId.setter
    def TargetNetId(self, net_id: str) -> None:
        self.__wrapped.SetTargetNetId(net_id)

    @property
    def IsTwinCatStarted(self) -> bool:
        """Whether TwinCAT is started on the target, as the IDE reports it."""
        return bool(self.__wrapped.IsTwinCATStarted())

    @property
    def TargetState(self) -> AdsState:
        """The target runtime's ADS state; raises pyads.ADSError when the target does not answer."""
        with AdsConnection(self.TargetNetId) as connection:
            return connection.State

    @property
    def IsConfigMode(self) -> bool:
        return self.TargetState == AdsState.Config

    @property
    def IsRunMode(self) -> bool:
        return self.TargetState == AdsState.Run

    def BuildTargetPlatform(self, platform: PlatformType) -> None:
        with logger.contextualize(platform=str(platform)):
            logger.info("Building target platform.")
            self.__wrapped.BuildTargetPlatform(platform)
            logger.info("Building target platform completed.")

    def Activate(self) -> None:
        """Download the configuration to the target; it takes effect at the next `StartRestartTwinCat`."""
        logger.info(f"Activating configuration onto target {self.TargetNetId}")
        self.__wrapped.ActivateConfiguration()

    def StartRestartTwinCat(self, wait: Wait | None = RESTART_WAIT) -> None:
        """Restart TwinCAT on the target in Run mode and, unless `wait` is None, wait until it reports Run."""
        logger.info(f"Starting or restarting TwinCAT on target {self.TargetNetId}")
        if wait is None:
            self.__wrapped.StartRestartTwinCAT()
            return

        wait.after(self.__wrapped.StartRestartTwinCAT, lambda: self.IsRunMode, f"Restarting TwinCAT on {self.TargetNetId}")

    def LookupItem(self, tree_path: str) -> TreeItem:
        """Resolve a tree path such as `TIPC^Plc` to its registered wrapper class; raises TreeItemNotFoundError if no item has that path."""
        try:
            node = self.__wrapped.LookupTreeItem(tree_path)
        except COMError as error:
            if error.hresult != TC.TSM_E_ITEMNOTFOUND:
                error.add_note(f"Looking up tree item {tree_path!r}")
                raise

            raise TreeItemNotFoundError(tree_path, self) from error

        return TreeItem.Create(node, self)

    def TryLookupItem(self, tree_path: str) -> TreeItem | None:
        """Like `LookupItem`, but None when no item has that path."""
        node, found = self.__wrapped.TryLookupTreeItem(tree_path)
        return TreeItem.Create(node, self) if found else None

    def LookupTreeItem(self, tree_root: TreeRoot | str) -> list[TreeItem]:
        """The children of the item at `tree_root`."""
        return self.LookupItem(tree_root).Children

    @property
    def PlcProjects(self) -> list[PlcProject]:
        return self.LookupItem(TreeRoot.TIPC).ChildrenOfType(PlcProject)

    @property
    def SafetyProjects(self) -> list[SafetyProject]:
        return self.LookupItem(TreeRoot.TISC).ChildrenOfType(SafetyProject)

    @property
    def IoDevices(self) -> list[IoDevice]:
        return self.LookupItem(TreeRoot.TIID).ChildrenOfType(IoDevice)

    def CreatePlcProject(self, name: str, template: str = "Standard PLC Template") -> PlcProject:
        """Create a PLC project from an installed template, named as in the IDE's Add New Item dialog."""
        root = self.LookupItem(TreeRoot.TIPC)
        root.CreateChildItem(name, 0, template)
        project = root.LookupChild(name)
        if not isinstance(project, PlcProject):
            raise TypeError(f"Template {template!r} created {project!r}, not a PLC project")

        return project

    @property
    def DataTypes(self) -> TypeSystem:
        """The configuration's type system."""
        return TypeSystem(self.__wrapped.GetTypeSystem())

    @property
    def Links(self) -> list[MappingLink]:
        """Every variable link in the configuration."""
        return MappingLink.parse(self.ExportLinks())

    def LinkVariables(self, tree_path_a: str, tree_path_b: str, bits: BitRange = BitRange()) -> None:
        """Link two variables by tree path over `bits`, the whole of both by default."""
        logger.bind(variable_a=tree_path_a, variable_b=tree_path_b).info("Linking variables.")
        self.__wrapped.LinkVariables(
            tree_path_a,
            tree_path_b,
            bits.offset,
            bits.other_offset,
            bits.size,
        )

    def UnlinkVariables(self, tree_path_a: str, tree_path_b: str = "") -> None:
        """Remove the link between two variables, or every link of the first when the second is empty."""
        logger.bind(variable_a=tree_path_a, variable_b=tree_path_b).info("Unlinking variables.")
        self.__wrapped.UnlinkVariables(tree_path_a, tree_path_b)

    def ExportLinks(self) -> str:
        """Every variable link as `<VarLinks>` XML, which `ImportLinks` accepts."""
        return self.__wrapped.ProduceMappingInfo()

    def ImportLinks(self, mapping_xml: str) -> None:
        """Apply the links in `mapping_xml`, `<VarLinks>` XML such as `ExportLinks` produces."""
        self.__wrapped.ConsumeMappingInfo(mapping_xml)

    def ClearLinks(self) -> None:
        """Remove every variable link in the configuration."""
        self.__wrapped.ClearMappingInfo()

    def TargetInfo(self) -> SystemManagerTargetInfo:
        """A copy of the target's settings and state; the ADS state is None when the target does not answer."""
        try:
            ads_state = self.TargetState
        except pyads.ADSError as error:
            logger.bind(net_id=self.TargetNetId).debug(f"Target does not answer over ADS: {error}")
            ads_state = None

        return SystemManagerTargetInfo(
            net_id=self.TargetNetId,
            platform=self.ActiveTargetPlatform,
            twincat_started=self.IsTwinCatStarted,
            ads_state=ads_state,
        )

    def Snapshot(self, max_depth: int | None = None) -> SystemManagerInfo:
        """Copy the system manager and each PLC and safety project's subtree down to `max_depth` levels below the project."""
        return SystemManagerInfo(
            project_name=self.ProjectName,
            project_path=str(self.ProjectFilepath),
            target=self.TargetInfo(),
            plc_projects=tuple(project.Snapshot(max_depth) for project in self.PlcProjects),
            safety_projects=tuple(project.Snapshot(max_depth) for project in self.SafetyProjects),
        )

    def DumpInfo(self, max_depth: int | None = None) -> None:
        """Print `Snapshot` as a tree."""
        dump(self.Snapshot(max_depth), "System Manager")
