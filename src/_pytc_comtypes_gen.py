"""Import hook, run from pytc_comtypes_gen.pth, that makes `comtypes.gen` resolve to pytc's generated wrappers in any import order."""

from __future__ import annotations

import sys


# Not imported from typing, which would add ~7 ms to every interpreter start; type checkers treat it the same.
TYPE_CHECKING = False

if TYPE_CHECKING:
    from collections.abc import Sequence
    from importlib.machinery import ModuleSpec
    from types import ModuleType


class ComtypesGenFinder:
    def find_spec(self, fullname: str, path: Sequence[str] | None, target: ModuleType | None = None) -> ModuleSpec | None:
        if fullname != "comtypes.gen":
            return None
        # Imported here because this module loads at every interpreter start.

        import os
        from importlib.machinery import PathFinder
        from importlib.util import find_spec

        spec = PathFinder.find_spec(fullname, path, target)
        package = find_spec("pytc")
        if spec is None or spec.submodule_search_locations is None or package is None or not package.submodule_search_locations:
            return spec
        # Only the generated directory, so comtypes also picks it as the directory to generate into (it uses the last entry).

        spec.submodule_search_locations[:] = [os.path.join(package.submodule_search_locations[0], "interop", "gen")]
        return spec


if not any(isinstance(finder, ComtypesGenFinder) for finder in sys.meta_path):
    sys.meta_path.insert(0, ComtypesGenFinder())
