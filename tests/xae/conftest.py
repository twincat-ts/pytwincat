"""Fixtures that drive a private hidden TcXaeShell against a scratch TwinCAT project built for the session."""

from __future__ import annotations

import faulthandler
import itertools
import re
from collections.abc import Iterator
from pathlib import Path

import pytest

from pytc.ide.solution import Solution
from pytc.ide.xae import Xae
from pytc.plc import Folder, PlcProject
from pytc.sysman.system_manager import SystemManager


_folder_numbers = itertools.count(1)


@pytest.fixture(scope="session")
def xae() -> Iterator[Xae]:
    # Never attach: a running shell would be the user's own IDE.
    with Xae(use_existing=False) as session:
        yield session
        # Proxies pytest still holds are released after the shell exits; each Release raises a handled
        # RPC_S_SERVER_UNAVAILABLE (0x800706BA) that faulthandler would print as a fatal exception.
        faulthandler.disable()


@pytest.fixture(scope="session")
def solution(xae: Xae, tmp_path_factory: pytest.TempPathFactory) -> Solution:
    solution = xae.CreateSolution(tmp_path_factory.mktemp("scratch") / "new" / "folder", "Scratch")
    solution.AddTwinCatProject("Scratch")
    return solution


@pytest.fixture(scope="session")
def system_manager(solution: Solution) -> SystemManager:
    system_manager = solution.Projects[0].SystemManager
    assert system_manager is not None
    system_manager.CreatePlcProject("Plc")
    return system_manager


@pytest.fixture(scope="session")
def plc(system_manager: SystemManager) -> PlcProject:
    return system_manager.PlcProjects[0]


@pytest.fixture(scope="session")
def plcproj_path(system_manager: SystemManager) -> Path:
    return system_manager.ProjectFilepath.parent / "Plc" / "Plc.plcproj"


@pytest.fixture
def folder(plc: PlcProject, request: pytest.FixtureRequest) -> Iterator[Folder]:
    """A fresh folder under the PLC application for one test, deleted afterwards."""
    name = f"T{next(_folder_numbers)}_{re.sub(r'\W', '_', request.node.name)}"[:60]
    folder = plc.Application.CreateFolder(name)
    yield folder
    plc.Application.DeleteChild(name)
