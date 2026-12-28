"""Create a TwinCAT project with a function block in it and build it; run with `uv run examples/create_project.py FOLDER`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pytc.ide.xae import Xae


DECLARATION = """\
FUNCTION_BLOCK FB_Conveyor
VAR_INPUT
	Enable : BOOL;
	Speed  : LREAL; // mm/s
END_VAR
VAR_OUTPUT
	Setpoint : LREAL; // mm/s
END_VAR
"""

IMPLEMENTATION = """\
Setpoint := SEL(Enable, 0, Speed);
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="A new folder for the solution.")
    folder: Path = parser.parse_args().folder
    if folder.exists():
        parser.error(f"{folder} already exists")

    with Xae(use_existing=False) as xae:
        solution = xae.CreateSolution(folder, "Demo")
        system_manager = solution.AddTwinCatProject("Machine").SystemManager
        plc = system_manager.CreatePlcProject("Plc")

        conveyor = plc.Application.CreateFunctionBlock("FB_Conveyor")
        conveyor.Declaration = DECLARATION
        conveyor.Implementation = IMPLEMENTATION
        system_manager.SaveProject()

        result = solution.Build()

    for message in result.errors:
        print(message)

    return 0 if result.succeeded else 1


if __name__ == "__main__":
    sys.exit(main())
