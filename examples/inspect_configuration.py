"""Print the configuration that is open in TcXaeShell, without changing it; run with `uv run examples/inspect_configuration.py [--trees] [--types]`."""

from __future__ import annotations

import argparse
import sys

from pytc.ide.xae import Xae
from pytc.log import logger, setup_logging
from pytc.sysman import TreeRoot
from pytc.sysman.system_manager import SystemManager
from pytc.sysman.tree_item import TreeItemNotFoundError


def print_trees(system_manager: SystemManager) -> None:
    """Print every tree root the configuration has, with everything below it."""
    for root in TreeRoot:
        try:
            item = system_manager.LookupItem(root)
        except TreeItemNotFoundError:
            logger.info(f"{root}: not in this configuration")
            continue

        item.DumpInfo()


def print_types(system_manager: SystemManager) -> None:
    """Print each data type with its size and members."""
    for data_type in system_manager.DataTypes:
        data_type.DumpInfo()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trees", action="store_true", help="Also print each tree in full.")
    parser.add_argument("--types", action="store_true", help="Also print the data types.")
    args = parser.parse_args()

    setup_logging()
    with Xae() as xae:
        system_manager = xae.Solution.Projects[0].SystemManager
        system_manager.DumpInfo(max_depth=1)
        if args.trees:
            print_trees(system_manager)

        if args.types:
            print_types(system_manager)

    return 0


if __name__ == "__main__":
    sys.exit(main())
