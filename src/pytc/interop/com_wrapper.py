"""Base class for pytc objects over one COM object, and the descriptor that exposes the object's other interfaces."""

from __future__ import annotations

from typing import Self, overload

from comtypes import COMError, IUnknown


class ComWrapper:
    """A pytc object over one COM object; mixins reach its other interfaces through `ComInterface` attributes."""

    def __init__(self, com_object: IUnknown) -> None:
        self.__com_object = com_object

    def As[I: IUnknown](self, interface: type[I]) -> I:
        """The wrapped object as `interface`; raises COMError when it does not implement it."""
        return self.__com_object.QueryInterface(interface)

    def Implements(self, interface: type[IUnknown]) -> bool:
        """Whether the wrapped object implements `interface`."""
        try:
            self.As(interface)
        except COMError:
            return False

        return True


class ComInterface[I: IUnknown]:
    """Class attribute that yields the owner's COM object as `I`, queried on first use and then cached on the instance.

    Name it `__wrapped`: name mangling gives each mixin its own attribute, so mixins never overwrite each other."""

    def __init__(self, interface: type[I]) -> None:
        self.interface = interface
        self.attribute = ""

    def __set_name__(self, owner: type, name: str) -> None:
        self.attribute = name

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...

    @overload
    def __get__(self, instance: ComWrapper, owner: type) -> I: ...

    def __get__(self, instance: ComWrapper | None, owner: type) -> Self | I:
        if instance is None:
            return self

        # An instance attribute shadows this non-data descriptor, so later reads skip QueryInterface.
        com_object = instance.As(self.interface)
        instance.__dict__[self.attribute] = com_object
        return com_object
