"""A PLC project's library references: listing them and adding libraries and placeholders."""

from __future__ import annotations

from dataclasses import dataclass

import comtypes.gen.TCatSysManagerLib as TC
from comtypes import COMError

from pytc.interop.com_wrapper import ComInterface
from pytc.log import logger
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


BECKHOFF = "Beckhoff Automation GmbH"
"""Distributor of the libraries TwinCAT ships."""
LATEST_VERSION = "*"
"""Version that resolves to the newest installed version of a library."""


@dataclass(frozen=True, kw_only=True)
class LibraryReference:
    """Point-in-time copy of one entry under a PLC project's References node; never refreshed."""

    name: str
    """The placeholder's name, or the library's name for a direct reference."""
    library: str
    """Name of the library the project compiles against."""
    version: str
    """Version the project compiles against, such as `3.3.75.0`."""
    distributor: str
    """Company that publishes the library."""
    is_placeholder: bool
    """Whether the entry is a placeholder, whose library the project resolves, rather than a fixed library."""

    @classmethod
    def FromCom(cls, reference: TC.ITcPlcLibRef) -> LibraryReference:
        """Copy an `ITcPlcLibRef`, reading a placeholder through its effective resolution."""
        try:
            placeholder = reference.QueryInterface(TC.ITcPlcPlaceholderRef)
        except COMError:
            library = reference.QueryInterface(TC.ITcPlcLibrary)
            return cls(
                name=library.LibraryName,
                library=library.LibraryName,
                version=library.Version,
                distributor=library.Distributor,
                is_placeholder=False,
            )

        resolution = placeholder.EffectiveResolution
        return cls(
            name=placeholder.PlaceholderName,
            library=resolution.LibraryName,
            version=resolution.Version,
            distributor=resolution.Distributor,
            is_placeholder=True,
        )


class PlcLibraryManagerMixin(TreeItem):
    """`ITcPlcLibraryManager3`: the libraries and placeholders a PLC project references."""

    __wrapped = ComInterface(TC.ITcPlcLibraryManager3)

    @property
    def References(self) -> list[LibraryReference]:
        """The project's direct references, in the order TwinCAT lists them."""
        # Item(n) hands back NULL for the template's placeholders, so enumerate instead.
        return [LibraryReference.FromCom(reference) for reference in self.__wrapped.References]

    def AddLibrary(self, name: str, version: str = LATEST_VERSION, distributor: str = BECKHOFF) -> None:
        """Reference library `name` directly; raises COMError when no matching version is installed.

        Args:
            name: Library to reference.
            version: Version to reference; TwinCAT pins `LATEST_VERSION` to the newest installed one.
            distributor: Company that publishes the library.
        """
        logger.info(f"Adding library {name} {version} ({distributor}).")
        self.__wrapped.AddLibrary(name, version, distributor)

    def AddPlaceholder(self, name: str, library: str | None = None, version: str = LATEST_VERSION, distributor: str = BECKHOFF) -> None:
        """Add placeholder `name` resolving to `library` (by default `name`); raises COMError if the placeholder exists.

        Args:
            name: Placeholder name that code and other libraries refer to.
            library: Library the placeholder resolves to by default.
            version: Version of that library; `LATEST_VERSION` follows the newest installed one.
            distributor: Company that publishes that library.
        """
        library = library or name
        logger.info(f"Adding placeholder {name} for {library} {version} ({distributor}).")
        self.__wrapped.AddPlaceholder(name, library, version, distributor)


class LibraryManager(PlcLibraryManagerMixin, item_type=TreeItemType.PLCLIBMAN):
    """A PLC application's References node (`TIPC^<name>^<name> Project^References`)."""
