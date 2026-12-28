"""Mixin for nested projects (PLC, safety) whose content TwinCAT keeps behind the project node rather than under it."""

from __future__ import annotations

import comtypes.gen.TCatSysManagerLib as TC

from pytc.interop.com_wrapper import ComInterface
from pytc.sysman.tree_item import TreeItem


class ProjectRootMixin(TreeItem):
    """`ITcProjectRoot`: the node of a nested project, such as `TIPC^<name>` or `TISC^<name>`."""

    __wrapped = ComInterface(TC.ITcProjectRoot)

    @property
    def NestedProject(self) -> TreeItem:
        """The project's content, such as the PLC code or the safety application; it is not one of the node's children."""
        return TreeItem.Create(self.__wrapped.NestedProject, self.SystemManager)

    @property
    def Children(self) -> list[TreeItem]:
        """The nested project followed by the COM children, matching the Solution Explorer."""
        return [self.NestedProject, *super().Children]
