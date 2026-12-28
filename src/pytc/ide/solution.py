"""The open solution: building it, reading the build output, and adding TwinCAT projects."""

from __future__ import annotations

import os
import re
import time
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

import comtypes.gen.EnvDTE as EnvDTE
from comtypes import COMError

from pytc.ide.project import Project
from pytc.interop.com_wrapper import ComWrapper
from pytc.log import logger
from pytc.wait import Wait


if TYPE_CHECKING:
    from pytc.ide.xae import Xae


VS_BUILD_STATE_IN_PROGRESS = EnvDTE.vsBuildStateInProgress
VS_BUILD_STATE_DONE = EnvDTE.vsBuildStateDone
BUILD_POLL_S = 0.25
TWINCAT_DIR = Path(os.environ.get("TWINCAT3DIR", r"C:\TwinCAT\3.1"))
TWINCAT_PROJECT_TEMPLATE = TWINCAT_DIR / "Components" / "Base" / "PrjTemplate" / "TwinCAT Project.tsproj"

# PLC compiler lines look like `C:\...\MAIN.TcPOU(5) : error: C0007: Expression expected instead of ';'`.
LOCATED_MESSAGE = re.compile(r"^(?P<file>.+?)\((?P<line>\d+)\) : (?P<level>error|warning): (?:(?P<code>[A-Z]\d+): )?(?P<text>.*)$")
PLAIN_MESSAGE = re.compile(r"^(?P<level>Error|Warning): (?P<text>.*)$")


@dataclass(frozen=True)
class BuildMessage:
    """One error or warning from the build output."""

    level: str
    """`error` or `warning`."""
    text: str
    file: str = ""
    """The source file, or empty when the message names none."""
    line: int = 0
    """Line in `file`, or 0 when the message names none."""
    code: str = ""
    """The compiler's code, such as `C0007`."""

    def __str__(self) -> str:
        location = f"{self.file}({self.line}): " if self.file else ""
        code = f"{self.code}: " if self.code else ""
        return f"{location}{self.level}: {code}{self.text}"


@dataclass(frozen=True)
class BuildResult:
    """What a build reported."""

    failed_projects: int
    messages: tuple[BuildMessage, ...]
    output: str
    """The Build output pane's text for this build."""

    @property
    def succeeded(self) -> bool:
        return self.failed_projects == 0

    @property
    def errors(self) -> list[BuildMessage]:
        return [message for message in self.messages if message.level == "error"]

    @property
    def warnings(self) -> list[BuildMessage]:
        return [message for message in self.messages if message.level == "warning"]


def parse_build_output(output: str) -> tuple[BuildMessage, ...]:
    """The errors and warnings in the Build output pane's text."""
    messages = []
    for line in output.splitlines():
        if match := LOCATED_MESSAGE.match(line):
            messages.append(
                BuildMessage(
                    match["level"],
                    match["text"],
                    match["file"],
                    int(match["line"]),
                    match["code"] or "",
                )
            )
        elif match := PLAIN_MESSAGE.match(line):
            messages.append(BuildMessage(match["level"].lower(), match["text"]))
    return tuple(messages)


class Solution(ComWrapper):
    """Represents a Visual Studio solution, `.sln`."""

    def __init__(self, xae: Xae, solution: EnvDTE._Solution):
        super().__init__(solution)
        self.XAE = xae
        self.__wrapped = solution

    @property
    def FullName(self) -> str:
        return self.__wrapped.FullName

    @property
    def IsBuilding(self) -> bool:
        """Whether a build, rebuild or clean is running; the shell rejects most other calls until it finishes."""
        return self.__wrapped.SolutionBuild.BuildState == VS_BUILD_STATE_IN_PROGRESS

    def Clean(self) -> None:
        logger.info("Cleaning solution")
        self.__wrapped.SolutionBuild.Clean(True)

    def Build(self, timeout_s: float = 600.0) -> BuildResult:
        """Build without blocking the shell, raising TimeoutError after `timeout_s`; errors come back in the result."""
        logger.info("Building solution")
        pane = self._build_pane()
        if pane is not None:
            pane.Clear()
        build = self.__wrapped.SolutionBuild
        start = time.monotonic()
        Wait(timeout_s, BUILD_POLL_S).after(lambda: build.Build(False), lambda: build.BuildState == VS_BUILD_STATE_DONE, "Building the solution")

        pane = pane or self._build_pane()
        output = "" if pane is None else _pane_text(pane)
        result = BuildResult(build.LastBuildInfo, parse_build_output(output), output)
        for message in result.errors:
            logger.error(str(message))
        for message in result.warnings:
            logger.warning(str(message))
        elapsed = time.monotonic() - start
        if result.succeeded:
            logger.success(f"Build succeeded in {elapsed:.1f} s")
        else:
            logger.error(f"Build failed in {elapsed:.1f} s: {result.failed_projects} project(s), {len(result.errors)} error(s)")
        return result

    def Rebuild(self, timeout_s: float = 600.0) -> BuildResult:
        """Clean, then build."""
        self.Clean()
        return self.Build(timeout_s)

    @property
    def Projects(self) -> list[Project]:
        """List of all system-level `.tsproj` projects contained in the solution."""
        return [Project(self, p) for p in self.__wrapped.Projects]

    def AddTwinCatProject(self, name: str, template: str | Path = TWINCAT_PROJECT_TEMPLATE) -> Project:
        """Create a TwinCAT project from `template` in a folder next to the solution, then save the solution."""
        directory = Path(self.FullName).parent / name
        self.__wrapped.AddFromTemplate(
            str(template),
            str(directory),
            name,
            False,
        )
        self.__wrapped.SaveAs(self.FullName)
        return next(project for project in self.Projects if project.Name == name)

    def _build_pane(self) -> EnvDTE.OutputWindowPane | None:
        """The Build output pane, or None before the first build of the session creates it."""
        try:
            return self.XAE.DTE.ToolWindows.OutputWindow.OutputWindowPanes.Item("Build")
        except COMError:
            return None


def _pane_text(pane: EnvDTE.OutputWindowPane) -> str:
    document = pane.TextDocument
    return document.StartPoint.CreateEditPoint().GetText(document.EndPoint)
