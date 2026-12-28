"""A project in the open solution, and the way from it to its TwinCAT system manager."""

from __future__ import annotations

from typing import TYPE_CHECKING

import comtypes.gen.EnvDTE as EnvDTE
import comtypes.gen.TCatSysManagerLib as TC
from comtypes import COMError

from pytc.interop.com_wrapper import ComWrapper
from pytc.log import logger
from pytc.sysman import system_manager


if TYPE_CHECKING:
    from pytc.ide import solution


class Project(ComWrapper):
    """Represents a Visual Studio project, typically a `.tsproj` file within a solution."""

    def __init__(self, Solution: solution.Solution, project: EnvDTE.Project):
        super().__init__(project)
        self.Solution = Solution
        self.__wrapped = project

    @property
    def SystemManager(self) -> system_manager.SystemManager:
        """The TwinCAT system manager behind this project; raises RuntimeError when it is not a TwinCAT project."""
        try:
            return system_manager.SystemManager(self.__wrapped.Object.QueryInterface(TC.ITcSysManager18), self)
        except (COMError, AttributeError) as error:
            logger.bind(project=self.__wrapped.Name).debug(f"No system manager: {error!r}")
            raise RuntimeError(f"No system manager available for project {self.__wrapped.Name}")

    @property
    def Name(self) -> str:
        return self.__wrapped.Name

    @property
    def FullName(self) -> str:
        """Path of the project file."""
        return self.__wrapped.FullName

    @property
    def Kind(self) -> str:
        """GUID of the project type."""
        return self.__wrapped.Kind

    def Save(self) -> None:
        """Save the project and its nested PLC projects to disk."""
        self.__wrapped.Save()
