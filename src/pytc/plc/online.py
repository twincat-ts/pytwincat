"""Online control of a PLC application: login, run, stop and reset on the target."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import comtypes.gen.TCatSysManagerLib as TC

from pytc.dump import flags_string
from pytc.interop.com_wrapper import ComInterface
from pytc.log import logger
from pytc.sysman.constants import PlcAppExecutionState, PlcAppOperatingFlags, PlcLoginFlags, PlcResetType
from pytc.sysman.tree_item import TreeItem
from pytc.wait import Wait


@dataclass(frozen=True, kw_only=True)
class PlcOnlineStatus:
    """Point-in-time copy of a PLC application's online state; never refreshed."""

    is_logged_in: bool
    application_state: PlcAppExecutionState
    operation_state: PlcAppOperatingFlags


class PlcOnlineMixin(TreeItem):
    """`ITcPlcOnline`: a PLC application's connection to the runtime; each command waits for its effect unless `wait` is None."""

    __wrapped = ComInterface(TC.ITcPlcOnline)

    @property
    def IsLoggedIn(self) -> bool:
        return bool(self.__wrapped.IsLoggedIn)

    @property
    def OnlineApplicationState(self) -> PlcAppExecutionState:
        return PlcAppExecutionState(self.__wrapped.OnlineApplicationState)

    @property
    def OnlineOperationState(self) -> PlcAppOperatingFlags:
        return PlcAppOperatingFlags(self.__wrapped.OnlineOperationState)

    def Login(self, flags: PlcLoginFlags = PlcLoginFlags.Regular, wait: Wait | None = Wait()) -> None:
        """Log in to the runtime; raises RuntimeError when TwinCAT is not running on the target."""
        logger.info(f"Logging in with flags={flags_string(flags)}.")
        if not self.SystemManager.IsTwinCatStarted:
            raise RuntimeError(f"TwinCAT is not started on target {self.SystemManager.TargetNetId}")

        if wait is None:
            self.__wrapped.Login(flags)
            return

        wait.after(lambda: self.__wrapped.Login(flags), lambda: self.IsLoggedIn, f"Logging in to {self.Name}")

    def Logout(self) -> None:
        logger.info("Logging out of the PLC application.")
        self.__wrapped.Logoff()

    def Run(self, wait: Wait | None = Wait()) -> None:
        """Start the application on the runtime."""
        logger.info("Running the PLC application.")
        self._command(self.__wrapped.Start, PlcAppExecutionState.Running, wait)

    def Stop(self, wait: Wait | None = Wait()) -> None:
        """Stop the application on the runtime."""
        logger.info("Stopping the PLC application.")
        self._command(self.__wrapped.Stop, PlcAppExecutionState.Stopped, wait)

    def Reset(self, reset_type: PlcResetType) -> None:
        """Reset the application's variables as `reset_type` describes."""
        logger.info(f"Resetting the PLC application with type={reset_type.name}.")
        self.__wrapped.Reset(reset_type)

    def OnlineStatus(self) -> PlcOnlineStatus:
        """A copy of the login and application state."""
        return PlcOnlineStatus(
            is_logged_in=self.IsLoggedIn,
            application_state=self.OnlineApplicationState,
            operation_state=self.OnlineOperationState,
        )

    def _command(self, command: Callable[[], object], state: PlcAppExecutionState, wait: Wait | None) -> None:
        """Send `command` and, unless `wait` is None, wait for the application to reach `state`."""
        if wait is None:
            command()
            return

        wait.after(command, lambda: self.OnlineApplicationState == state, f"Putting {self.Name} in {state.name}")
