"""TwinSAFE projects under the Safety Configuration (TISC) root."""

from __future__ import annotations

from pytc.safety.files import SystemConfigFile
from pytc.safety.group import SafetyGroup
from pytc.sysman.constants import TreeItemType
from pytc.sysman.project_root import ProjectRootMixin
from pytc.sysman.tree_item import TreeItem


class SafetyApplication(TreeItem, item_type=TreeItemType.SAF_APP):
    """The content of a safety project (`TISC^<name>^<name> Project`): its groups, GVLs, user FBs and target system."""

    @property
    def Groups(self) -> list[SafetyGroup]:
        """Every TwinSAFE group, including those in folders."""
        return list(self.DescendantsOfType(SafetyGroup))

    def Group(self, name: str) -> SafetyGroup:
        """The group called `name`; raises LookupError when there is none."""
        group = next((group for group in self.Groups if group.Name == name), None)
        if group is None:
            names = ", ".join(other.Name for other in self.Groups) or "none"
            raise LookupError(f"{self.TreePath} has no safety group {name!r} (groups: {names})")

        return group

    @property
    def SystemConfig(self) -> SystemConfigFile | None:
        """The target system settings file, or None when the project has none."""
        return next(iter(self.ChildrenOfType(SystemConfigFile)), None)


class SafetyProject(ProjectRootMixin, item_type=TreeItemType.SAF_PROJECTDEF):
    """A TwinSAFE project node, a direct child of the Safety Configuration (TISC) root."""

    @property
    def Application(self) -> SafetyApplication:
        """The safety application the project nests; raises TypeError when it nests something else."""
        application = self.NestedProject
        if not isinstance(application, SafetyApplication):
            raise TypeError(f"{self.TreePath} nests {application!r}, not a safety application")

        return application
