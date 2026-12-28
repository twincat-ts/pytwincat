"""A TcXaeShell session, attached to or launched, that opens and creates solutions."""

from __future__ import annotations

from pathlib import Path

import comtypes.client
import comtypes.gen.EnvDTE80 as EnvDTE80
from comtypes import COMError

from pytc.ide import solution
from pytc.interop import message_filter
from pytc.interop.process import wait_or_terminate, window_process_id
from pytc.interop.rot import get_running_object
from pytc.log import logger
from pytc.wait import Wait


DTE_TARGET = "TcXaeShell.DTE.17.0"
QUIT_TIMEOUT_S = 30.0
SOLUTION_LOAD_WAIT = Wait(timeout_s=120.0, interval_s=0.25)


class Xae:
    """A TcXaeShell DTE session; use as a context manager so calls are retried and launched shells are closed."""

    def __init__(self, use_existing: bool = True, pid: int | None = None):
        self.use_existing = use_existing
        self.pid = pid
        self.owned = False
        self._filter = message_filter()
        self._dte: EnvDTE80.DTE2 | None = None

    def __enter__(self) -> Xae:
        self._filter.__enter__()
        try:
            self._dte = self._attach() if self.use_existing or self.pid is not None else None
            if self._dte is None:
                self._dte = self._launch()
        except BaseException as e:
            self._filter.__exit__(type(e), e, e.__traceback__)
            raise

        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        try:
            if self.owned and self._dte is not None:
                self._quit()
        finally:
            self._dte = None
            self._filter.__exit__(exc_type, exc, tb)

    def _attach(self) -> EnvDTE80.DTE2 | None:
        if self.pid is not None:
            dte = get_running_object(f"{DTE_TARGET}:{self.pid}").QueryInterface(EnvDTE80.DTE2)
            logger.info(f"Attached to TcXaeShell PID {self.pid}")
            return dte

        try:
            dte = comtypes.client.GetActiveObject(DTE_TARGET, interface=EnvDTE80.DTE2)
        except (OSError, COMError) as e:
            logger.info(f"No running TcXaeShell found: {e}")
            return None

        logger.info("Attached to a running TcXaeShell")
        return dte

    def _launch(self) -> EnvDTE80.DTE2:
        dte = comtypes.client.CreateObject(DTE_TARGET, interface=EnvDTE80.DTE2)
        self.owned = True
        self.pid = window_process_id(dte.MainWindow.HWnd)
        dte.SuppressUI = True
        logger.info(f"Launched a hidden TcXaeShell, PID {self.pid}")
        return dte

    def _quit(self) -> None:
        """Discard unsaved changes and quit the shell this session launched, terminating it if it is still running after QUIT_TIMEOUT_S."""
        assert self._dte is not None
        logger.info(f"Closing TcXaeShell PID {self.pid}")
        try:
            # With SuppressUI, Quit saves every modified project instead of asking, so close without saving first.
            self._dte.Solution.Close(False)
            self._dte.Quit()
        except (COMError, OSError) as error:
            logger.warning(f"TcXaeShell PID {self.pid} refused to quit: {error!r}")
        if self.pid is not None and wait_or_terminate(self.pid, QUIT_TIMEOUT_S):
            logger.warning(f"TcXaeShell PID {self.pid} was still running {QUIT_TIMEOUT_S:.0f} s after Quit; terminated it")

    @property
    def DTE(self) -> EnvDTE80.DTE2:
        """The shell's own automation object, for anything pytc doesn't wrap."""
        if self._dte is None:
            raise RuntimeError("Xae is not connected; use it as a context manager")

        return self._dte

    @property
    def Solution(self) -> solution.Solution:
        """The solution that is open in the shell."""
        return solution.Solution(self, self.DTE.Solution)

    def OpenSolution(self, path: str | Path, wait: Wait = SOLUTION_LOAD_WAIT) -> solution.Solution:
        """Open the solution and wait until every project has loaded; `Open` returns while they still come back as null."""
        path = Path(path).resolve()
        if not path.exists():
            raise FileNotFoundError(f"Solution not found: {path}")

        logger.bind(path=str(path)).info("Opening solution")
        self.DTE.Solution.Open(str(path))

        wait.until(self.projects_loaded, f"Loading {path.name}")
        return self.Solution

    def projects_loaded(self) -> bool:
        """Whether the open solution has projects and every one of them has loaded."""
        projects = list(self.DTE.Solution.Projects)
        return bool(projects) and all(project is not None for project in projects)

    def CreateSolution(self, directory: str | Path, name: str) -> solution.Solution:
        """Create and save an empty solution `directory/name.sln`, closing any open one; creates the folder when it is missing."""
        directory = Path(directory).resolve()
        # Without the folder, SaveAs opens a Save File As dialog, even in a hidden shell, and waits for someone to answer it.
        directory.mkdir(parents=True, exist_ok=True)

        self.DTE.Solution.Create(str(directory), name)
        self.DTE.Solution.SaveAs(str(directory / f"{name}.sln"))
        return self.Solution
