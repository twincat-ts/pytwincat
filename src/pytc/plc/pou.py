"""POUs (programs, function blocks, functions), interfaces, and the members that hang off them."""

from __future__ import annotations

from pytc.plc.code import PlcDeclarationMixin, PlcImplementationMixin
from pytc.plc.constants import IecLanguage
from pytc.sysman.constants import TreeItemType
from pytc.sysman.tree_item import TreeItem


class Pou(PlcDeclarationMixin, PlcImplementationMixin):
    """A program, function block or function."""


class HasMembers(TreeItem):
    """A program, function block or interface that can own methods and properties."""

    @property
    def Members(self) -> list[PouMember]:
        return self.ChildrenOfType(PouMember)

    @property
    def Methods(self) -> list[MethodBase]:
        return self.ChildrenOfType(MethodBase)

    @property
    def Properties(self) -> list[PropertyBase]:
        return self.ChildrenOfType(PropertyBase)

    @property
    def Actions(self) -> list[Action]:
        return self.ChildrenOfType(Action)


class PouWithMembers(Pou, HasMembers):
    """A program or function block."""

    def CreateMethod(self, name: str, return_type: str = "") -> Method:
        """Create a method that returns `return_type`, or nothing when it is empty."""
        return self.CreateChild(name, Method, return_type)

    def CreateProperty(self, name: str, property_type: str, getter: bool = True, setter: bool = True) -> Property:
        """Create a property of `property_type` with the chosen accessors."""
        prop = self.CreateChild(name, Property, property_type)
        if getter:
            prop.CreateGetter()
        if setter:
            prop.CreateSetter()
        return prop

    def CreateAction(self, name: str) -> Action:
        return self.CreateChild(name, Action, IecLanguage.ST)


class Program(PouWithMembers, item_type=TreeItemType.PLCPOUPROG):
    pass


class FunctionBlock(PouWithMembers, item_type=TreeItemType.PLCPOUFB):
    pass


class Function(Pou, item_type=TreeItemType.PLCPOUFUNC):
    pass


class Interface(PlcDeclarationMixin, HasMembers, item_type=TreeItemType.PLCITF):
    def CreateMethod(self, name: str, return_type: str = "") -> InterfaceMethod:
        """Create a method that returns `return_type`, or nothing when it is empty."""
        return self.CreateChild(name, InterfaceMethod, return_type)

    def CreateProperty(self, name: str, property_type: str, getter: bool = True, setter: bool = True) -> InterfaceProperty:
        """Create a property of `property_type` with the chosen accessors."""
        prop = self.CreateChild(name, InterfaceProperty, property_type)
        if getter:
            prop.CreateGetter()
        if setter:
            prop.CreateSetter()
        return prop


class PouMember(TreeItem):
    """A method, property, action or property accessor."""

    @property
    def Owner(self) -> HasMembers | None:
        """The program, function block or interface this member belongs to."""
        return self.NearestAncestor(HasMembers)


class Action(PouMember, PlcImplementationMixin, item_type=TreeItemType.PLCACTION):
    pass


class MethodBase(PouMember, PlcDeclarationMixin):
    """A method of a POU or an interface."""


class Method(MethodBase, PlcImplementationMixin, item_type=TreeItemType.PLCMETHOD):
    pass


class InterfaceMethod(MethodBase, item_type=TreeItemType.PLCITFMETH):
    pass


class PropertyBase(PouMember, PlcDeclarationMixin):
    """A property of a POU or an interface."""


class Property(PropertyBase, item_type=TreeItemType.PLCPROP):
    @property
    def Getter(self) -> PropertyGetter | None:
        return next(iter(self.ChildrenOfType(PropertyGetter)), None)

    @property
    def Setter(self) -> PropertySetter | None:
        return next(iter(self.ChildrenOfType(PropertySetter)), None)

    def CreateGetter(self) -> PropertyGetter:
        return self.CreateChild("Get", PropertyGetter, "")

    def CreateSetter(self) -> PropertySetter:
        return self.CreateChild("Set", PropertySetter, "")


class InterfaceProperty(PropertyBase, item_type=TreeItemType.PLCITFPROP):
    @property
    def Getter(self) -> InterfacePropertyGetter | None:
        return next(iter(self.ChildrenOfType(InterfacePropertyGetter)), None)

    @property
    def Setter(self) -> InterfacePropertySetter | None:
        return next(iter(self.ChildrenOfType(InterfacePropertySetter)), None)

    def CreateGetter(self) -> InterfacePropertyGetter:
        return self.CreateChild("Get", InterfacePropertyGetter, "")

    def CreateSetter(self) -> InterfacePropertySetter:
        return self.CreateChild("Set", InterfacePropertySetter, "")


class PropertyAccessor(PouMember):
    """A property's Get or Set."""

    @property
    def OwnerProperty(self) -> PropertyBase | None:
        parent = self.Parent
        return parent if isinstance(parent, PropertyBase) else None


class PropertyGetter(PropertyAccessor, PlcDeclarationMixin, PlcImplementationMixin, item_type=TreeItemType.PLCPROPGET):
    pass


class PropertySetter(PropertyAccessor, PlcDeclarationMixin, PlcImplementationMixin, item_type=TreeItemType.PLCPROPSET):
    pass


class InterfacePropertyGetter(PropertyAccessor, item_type=TreeItemType.PLCITFPROPGET):
    """Marks the interface property as readable; it has no declaration or code of its own."""


class InterfacePropertySetter(PropertyAccessor, item_type=TreeItemType.PLCITFPROPSET):
    """Marks the interface property as writable; it has no declaration or code of its own."""
