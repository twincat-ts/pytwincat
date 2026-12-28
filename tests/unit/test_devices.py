"""Tests for I/O device wrappers."""

from __future__ import annotations

from fake_tree import FakeNode, create

from pytc.io import Box, IoDevice
from pytc.sysman.constants import TreeItemType


class FlatteningDeviceNode(FakeNode):
    """Lists every box on the bus as a child, as TwinCAT does for an EtherCAT master."""

    def __init__(self, name: str, coupler: FakeNode):
        super().__init__(name, TreeItemType.DEVICE, coupler)
        self.flattened = (coupler, *coupler.children)

    @property
    def ChildCount(self) -> int:
        return len(self.flattened)

    def Child(self, index: int) -> FakeNode:
        return self.flattened[index - 1]


def test_device_children_are_only_the_boxes_directly_on_it() -> None:
    coupler = FakeNode(
        "Term 1 (EK1100)",
        TreeItemType.BOX,
        FakeNode("Term 2 (EL6910)", TreeItemType.BOX),
        FakeNode("Term 3 (EL1918)", TreeItemType.BOX),
    )

    device = create(FlatteningDeviceNode("Device 1 (EtherCAT)", coupler))
    assert isinstance(device, IoDevice)
    assert [child.Name for child in device.Children] == ["Term 1 (EK1100)"]

    boxes = [item.Name for item in device.DescendantsOfType(Box)]
    assert boxes == ["Term 1 (EK1100)", "Term 2 (EL6910)", "Term 3 (EL1918)"]
