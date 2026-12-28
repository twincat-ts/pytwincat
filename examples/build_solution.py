"""Build a TwinCAT solution in a hidden TcXaeShell and write its PLC boot projects; run with `uv run examples/build_solution.py PATH.sln`."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pytc.ide.xae import Xae
from pytc.log import setup_logging, timed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("solution", type=Path, help="The .sln file to build.")
    args = parser.parse_args()

    setup_logging()
    with Xae(use_existing=False) as xae:
        solution = xae.OpenSolution(args.solution)
        if not solution.Build().succeeded:
            return 1

        for project in solution.Projects:
            for plc in project.SystemManager.PlcProjects:
                with timed(f"Writing the boot project of {plc.Name}"):
                    plc.GenerateBootProject()

    return 0


if __name__ == "__main__":
    sys.exit(main())
