"""Tests for the ComInterface descriptor that mixins use to reach their COM interface."""

from __future__ import annotations

from typing import Any

from comtypes import COMError, IUnknown

from pytc.interop.com_wrapper import ComInterface, ComWrapper


class FirstInterface(IUnknown):
    pass


class SecondInterface(IUnknown):
    pass


class RecordingObject:
    """Answers QueryInterface with a tag naming the interface, and counts the calls."""

    def __init__(self, *supported: type) -> None:
        self.supported = supported
        self.queries: list[type] = []

    def QueryInterface(self, interface: type) -> Any:
        self.queries.append(interface)
        if interface not in self.supported:
            raise COMError(-2147467262, "No such interface supported", (None, None, None, 0, None))

        return f"as {interface.__name__}"


class FirstMixin(ComWrapper):
    __wrapped = ComInterface(FirstInterface)

    def First(self) -> object:
        return self.__wrapped


class SecondMixin(ComWrapper):
    __wrapped = ComInterface(SecondInterface)

    def Second(self) -> object:
        return self.__wrapped


class Both(FirstMixin, SecondMixin):
    pass


def make(*supported: type) -> tuple[Both, RecordingObject]:
    """A `Both` over a recording object that supports `supported`, and that object."""
    com_object = RecordingObject(*supported)
    return Both(com_object), com_object  # pyright: ignore[reportArgumentType]


def test_each_mixin_gets_its_own_interface() -> None:
    both, _ = make(FirstInterface, SecondInterface)
    assert both.First() == "as FirstInterface"
    assert both.Second() == "as SecondInterface"


def test_the_interface_is_queried_once_per_instance() -> None:
    both, com_object = make(FirstInterface, SecondInterface)
    both.First()
    both.First()
    assert com_object.queries == [FirstInterface]

    other, _ = make(FirstInterface)
    other.First()
    assert com_object.queries == [FirstInterface]


def test_an_unsupported_interface_fails_on_use_not_on_construction() -> None:
    both, com_object = make(FirstInterface)
    assert com_object.queries == []
    assert both.Implements(FirstInterface)
    assert not both.Implements(SecondInterface)


def test_class_access_returns_the_descriptor() -> None:
    assert isinstance(FirstMixin.__dict__["_FirstMixin__wrapped"], ComInterface)
