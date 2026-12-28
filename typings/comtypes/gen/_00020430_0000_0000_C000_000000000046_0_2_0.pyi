from ctypes import *
from comtypes import _check_version as _check_version, BSTR as BSTR, CoClass as CoClass, COMMETHOD as COMMETHOD, dispid as dispid, DISPMETHOD as DISPMETHOD, DISPPROPERTY as DISPPROPERTY, GUID as GUID, IUnknown as IUnknown
from comtypes.automation import DISPPARAMS as DISPPARAMS, EXCEPINFO as EXCEPINFO, IDispatch as IDispatch, IEnumVARIANT as IEnumVARIANT
from ctypes import HRESULT as HRESULT
from ctypes.wintypes import VARIANT_BOOL as VARIANT_BOOL
from typing import TYPE_CHECKING as TYPE_CHECKING
from comtypes import hints as hints
_lcid = 0
typelib_path = 'C:\\Windows\\System32\\stdole2.tlb'
OLE_YSIZE_CONTAINER = c_float
OLE_XPOS_HIMETRIC = c_int
OLE_HANDLE = c_int
OLE_OPTEXCLUSIVE = VARIANT_BOOL
OLE_CANCELBOOL = VARIANT_BOOL
OLE_XPOS_PIXELS = c_int
OLE_ENABLEDEFAULTBOOL = VARIANT_BOOL
FONTNAME = BSTR
OLE_XSIZE_HIMETRIC = c_int
OLE_YSIZE_HIMETRIC = c_int
OLE_YPOS_HIMETRIC = c_int
FONTSIZE = c_longlong
OLE_COLOR = c_ulong
FONTBOLD = VARIANT_BOOL
OLE_YPOS_PIXELS = c_int
FONTITALIC = VARIANT_BOOL
OLE_XSIZE_PIXELS = c_int
FONTUNDERSCORE = VARIANT_BOOL
FONTSTRIKETHROUGH = VARIANT_BOOL
OLE_YSIZE_PIXELS = c_int
OLE_XPOS_CONTAINER = c_float
OLE_YPOS_CONTAINER = c_float
OLE_XSIZE_CONTAINER = c_float
Default = 0
Monochrome = 1
VgaColor = 2
Color = 4
LoadPictureConstants = c_int
Unchecked = 0
Checked = 1
Gray = 2
OLE_TRISTATE = c_int

class FontEvents(IDispatch):
    """Event interface for the Font object"""
    _case_insensitive_ = True
    _iid_ = GUID('{4EF6100A-AF88-11D0-9846-00C04FC29993}')
    _idlflags_ = ['hidden']
    _methods_ = []

    def FontChanged(self, PropertyName: hints.Incomplete, /) -> hints.Incomplete:
        ...

class Library(object):
    """OLE Automation"""
    name = 'stdole'
    _reg_typelib_ = ('{00020430-0000-0000-C000-000000000046}', 2, 0)

class IFont(IUnknown):
    """Font Object"""
    _case_insensitive_ = True
    _iid_ = GUID('{BEF6E002-A874-101A-8BBA-00AA00300CAB}')
    _idlflags_ = ['hidden']

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pname: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_Size(self) -> hints.Incomplete:
        ...

    def _set_Size(self, psize: hints.Incomplete) -> hints.Hresult:
        ...
    Size = hints.normal_property(_get_Size, _set_Size)

    def _get_Bold(self) -> hints.Incomplete:
        ...

    def _set_Bold(self, pbold: hints.Incomplete) -> hints.Hresult:
        ...
    Bold = hints.normal_property(_get_Bold, _set_Bold)

    def _get_Italic(self) -> hints.Incomplete:
        ...

    def _set_Italic(self, pitalic: hints.Incomplete) -> hints.Hresult:
        ...
    Italic = hints.normal_property(_get_Italic, _set_Italic)

    def _get_Underline(self) -> hints.Incomplete:
        ...

    def _set_Underline(self, punderline: hints.Incomplete) -> hints.Hresult:
        ...
    Underline = hints.normal_property(_get_Underline, _set_Underline)

    def _get_Strikethrough(self) -> hints.Incomplete:
        ...

    def _set_Strikethrough(self, pstrikethrough: hints.Incomplete) -> hints.Hresult:
        ...
    Strikethrough = hints.normal_property(_get_Strikethrough, _set_Strikethrough)

    def _get_Weight(self) -> hints.Incomplete:
        ...

    def _set_Weight(self, pweight: hints.Incomplete) -> hints.Hresult:
        ...
    Weight = hints.normal_property(_get_Weight, _set_Weight)

    def _get_Charset(self) -> hints.Incomplete:
        ...

    def _set_Charset(self, pcharset: hints.Incomplete) -> hints.Hresult:
        ...
    Charset = hints.normal_property(_get_Charset, _set_Charset)

    def _get_hFont(self) -> hints.Incomplete:
        ...
    hFont = hints.normal_property(_get_hFont)

    def Clone(self) -> 'IFont':
        ...

    def IsEqual(self, pfontOther: hints.Incomplete) -> hints.Hresult:
        ...

    def SetRatio(self, cyLogical: hints.Incomplete, cyHimetric: hints.Incomplete) -> hints.Hresult:
        ...

    def AddRefHfont(self, hFont: hints.Incomplete) -> hints.Hresult:
        ...

    def ReleaseHfont(self, hFont: hints.Incomplete) -> hints.Hresult:
        ...

class StdPicture(CoClass):
    _reg_clsid_ = GUID('{0BE35204-8F91-11CE-9DE3-00AA004BB851}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{00020430-0000-0000-C000-000000000046}', 2, 0)

class Picture(IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{7BF80981-BF32-101A-8BBB-00AA00300CAB}')
    _idlflags_ = []
    _methods_ = []

    @property
    def Handle(self) -> hints.Incomplete:
        ...

    @property
    def hPal(self) -> hints.Incomplete:
        ...

    @property
    def Type(self) -> hints.Incomplete:
        ...

    @property
    def Width(self) -> hints.Incomplete:
        ...

    @property
    def Height(self) -> hints.Incomplete:
        ...

    def Render(self, hdc: hints.Incomplete, x: hints.Incomplete, y: hints.Incomplete, cx: hints.Incomplete, cy: hints.Incomplete, xSrc: hints.Incomplete, ySrc: hints.Incomplete, cxSrc: hints.Incomplete, cySrc: hints.Incomplete, prcWBounds: hints.Incomplete, /) -> hints.Incomplete:
        ...

class IPicture(IUnknown):
    """Picture Object"""
    _case_insensitive_ = True
    _iid_ = GUID('{7BF80980-BF32-101A-8BBB-00AA00300CAB}')
    _idlflags_ = ['hidden']

    def _get_Handle(self) -> hints.Incomplete:
        ...
    Handle = hints.normal_property(_get_Handle)

    def _get_hPal(self) -> hints.Incomplete:
        ...

    def _set_hPal(self, phpal: hints.Incomplete) -> hints.Hresult:
        ...
    hPal = hints.normal_property(_get_hPal, _set_hPal)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_Width(self) -> hints.Incomplete:
        ...
    Width = hints.normal_property(_get_Width)

    def _get_Height(self) -> hints.Incomplete:
        ...
    Height = hints.normal_property(_get_Height)

    def Render(self, hdc: hints.Incomplete, x: hints.Incomplete, y: hints.Incomplete, cx: hints.Incomplete, cy: hints.Incomplete, xSrc: hints.Incomplete, ySrc: hints.Incomplete, cxSrc: hints.Incomplete, cySrc: hints.Incomplete, prcWBounds: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_CurDC(self) -> hints.Incomplete:
        ...
    CurDC = hints.normal_property(_get_CurDC)

    def SelectPicture(self, hdcIn: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def _get_KeepOriginalFormat(self) -> hints.Incomplete:
        ...

    def _set_KeepOriginalFormat(self, pfkeep: hints.Incomplete) -> hints.Hresult:
        ...
    KeepOriginalFormat = hints.normal_property(_get_KeepOriginalFormat, _set_KeepOriginalFormat)

    def PictureChanged(self) -> hints.Hresult:
        ...

    def SaveAsFile(self, pstm: hints.Incomplete, fSaveMemCopy: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_Attributes(self) -> hints.Incomplete:
        ...
    Attributes = hints.normal_property(_get_Attributes)

    def SetHdc(self, hdc: hints.Incomplete) -> hints.Hresult:
        ...
IFontEventsDisp = FontEvents

class StdFont(CoClass):
    _reg_clsid_ = GUID('{0BE35203-8F91-11CE-9DE3-00AA004BB851}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{00020430-0000-0000-C000-000000000046}', 2, 0)

class Font(IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{BEF6E003-A874-101A-8BBA-00AA00300CAB}')
    _idlflags_ = []
    _methods_ = []

    @property
    def Name(self) -> hints.Incomplete:
        ...

    @property
    def Size(self) -> hints.Incomplete:
        ...

    @property
    def Bold(self) -> hints.Incomplete:
        ...

    @property
    def Italic(self) -> hints.Incomplete:
        ...

    @property
    def Underline(self) -> hints.Incomplete:
        ...

    @property
    def Strikethrough(self) -> hints.Incomplete:
        ...

    @property
    def Weight(self) -> hints.Incomplete:
        ...

    @property
    def Charset(self) -> hints.Incomplete:
        ...
IFontDisp = Font
IPictureDisp = Picture
__all__ = ['Checked', 'FontEvents', 'Monochrome', 'OLE_XPOS_PIXELS', 'OLE_YPOS_CONTAINER', 'FONTSTRIKETHROUGH', 'typelib_path', 'OLE_YPOS_HIMETRIC', 'OLE_ENABLEDEFAULTBOOL', 'OLE_OPTEXCLUSIVE', 'StdFont', 'VgaColor', 'FONTUNDERSCORE', 'OLE_CANCELBOOL', 'IPicture', 'OLE_YSIZE_CONTAINER', 'StdPicture', 'IFontDisp', 'Picture', 'LoadPictureConstants', 'Library', 'OLE_YSIZE_HIMETRIC', 'OLE_XSIZE_HIMETRIC', 'Unchecked', 'OLE_COLOR', 'OLE_YPOS_PIXELS', 'FONTBOLD', 'OLE_XPOS_HIMETRIC', 'Default', 'FONTITALIC', 'IPictureDisp', 'IFont', 'OLE_HANDLE', 'Font', 'Gray', 'OLE_XSIZE_CONTAINER', 'OLE_XSIZE_PIXELS', 'Color', 'OLE_YSIZE_PIXELS', 'OLE_TRISTATE', 'IFontEventsDisp', 'OLE_XPOS_CONTAINER', 'FONTNAME', 'FONTSIZE']
