"""Mixins for PLC objects that hold Structured Text declarations or implementations."""

from __future__ import annotations

import comtypes.gen.TCatSysManagerLib as TC

from pytc.interop.com_wrapper import ComInterface
from pytc.plc.constants import IecLanguage
from pytc.sysman.tree_item import TreeItem


class PlcDeclarationMixin(TreeItem):
    """`ITcPlcDeclaration`: a PLC object's declaration part (the header and variable sections)."""

    __wrapped = ComInterface(TC.ITcPlcDeclaration)

    @property
    def Declaration(self) -> str:
        return self.__wrapped.DeclarationText

    @Declaration.setter
    def Declaration(self, text: str) -> None:
        self.__wrapped.DeclarationText = text


class PlcImplementationMixin(TreeItem):
    """`ITcPlcImplementation`: a PLC object's implementation part (the code body)."""

    __wrapped = ComInterface(TC.ITcPlcImplementation)

    @property
    def Implementation(self) -> str:
        return self.__wrapped.ImplementationText

    @Implementation.setter
    def Implementation(self, text: str) -> None:
        self.__wrapped.ImplementationText = text

    @property
    def Language(self) -> IecLanguage | int:
        """The language of the body, or TwinCAT's number for one that `IecLanguage` lacks."""
        raw = self.__wrapped.Language
        return IecLanguage(raw) if raw in IecLanguage else raw
