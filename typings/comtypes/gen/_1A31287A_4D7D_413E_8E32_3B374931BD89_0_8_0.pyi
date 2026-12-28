from ctypes import *
from comtypes.gen import _80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0 as _80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0
from comtypes.gen import _00020430_0000_0000_C000_000000000046_0_2_0 as _00020430_0000_0000_C000_000000000046_0_2_0
from comtypes import _check_version as _check_version, BSTR as BSTR, CoClass as CoClass, COMMETHOD as COMMETHOD, dispid as dispid, DISPMETHOD as DISPMETHOD, GUID as GUID, helpstring as helpstring, IUnknown as IUnknown
from comtypes.automation import _midlSAFEARRAY as _midlSAFEARRAY, IDispatch as IDispatch, VARIANT as VARIANT
from ctypes import HRESULT as HRESULT
from ctypes.wintypes import VARIANT_BOOL as VARIANT_BOOL
from typing import TYPE_CHECKING as TYPE_CHECKING
from comtypes import hints as hints
_lcid = 0
typelib_path = 'C:\\Program Files (x86)\\Common Files\\Microsoft Shared\\MSEnv\\dte80.olb'
WSTRING = c_wchar_p
vsCMConstKindNone = 0
vsCMConstKindConst = 1
vsCMConstKindReadOnly = 2
vsCMConstKind = c_int
vsCMOverrideKindNone = 0
vsCMOverrideKindAbstract = 1
vsCMOverrideKindVirtual = 2
vsCMOverrideKindOverride = 4
vsCMOverrideKindNew = 8
vsCMOverrideKindSealed = 16
vsCMOverrideKind = c_int
vsCMParameterKindNone = 0
vsCMParameterKindIn = 1
vsCMParameterKindRef = 2
vsCMParameterKindOut = 4
vsCMParameterKindOptional = 8
vsCMParameterKindParamArray = 16
vsCMParameterKind = c_int
vsPublishStateDone = 1
vsPublishStateInProgress = 2
vsPublishStateNotStarted = 4
vsPublishState = c_int
vsCMInheritanceKindNone = 0
vsCMInheritanceKindAbstract = 1
vsCMInheritanceKindSealed = 2
vsCMInheritanceKindNew = 4
vsCMInheritanceKind = c_int
vsCommandStylePict = 1
vsCommandStyleText = 2
vsCommandStylePictAndText = 3
vsCommandStyleComboNoAutoComplete = 64
vsCommandStyleComboCaseSensitive = 128
vsCommandStyle = c_int
vsCMChangeKindRename = 1
vsCMChangeKindUnknown = 2
vsCMChangeKindSignatureChange = 4
vsCMChangeKindTypeRefChange = 8
vsCMChangeKindBaseChange = 16
vsCMChangeKindArgumentChange = 32
vsCMChangeKind = c_int
vsCMDataTypeKindMain = 1
vsCMDataTypeKindBlueprint = 2
vsCMDataTypeKindPartial = 4
vsCMDataTypeKindModule = 8
vsCMDataTypeKind = c_int
vsCMClassKindMainClass = 1
vsCMClassKindBlueprint = 2
vsCMClassKindPartialClass = 4
vsCMClassKindModule = 8
vsCMClassKind = c_int
vsCMParseStatusError = 1
vsCMParseStatusComplete = 2
vsCMParseStatus = c_int
vsCMElementUnknown = 40
vsCMElementAttributeArgument = 41
vsCMElement2 = c_int
vsCMTypeRefUnsignedChar = 17
vsCMTypeRefUnsignedShort = 18
vsCMTypeRefUnsignedInt = 19
vsCMTypeRefUnsignedLong = 20
vsCMTypeRefReference = 21
vsCMTypeRefMCBoxedReference = 22
vsCMTypeRefSByte = 23
vsCMTypeRef2 = c_int
vsCMFunctionAddHandler = 131072
vsCMFunctionRemoveHandler = 262144
vsCMFunctionRaiseEvent = 524288
vsCMFunction2 = c_int
vsThemeColorAccentBorder = 5
vsThemeColorAccentDark = 6
vsThemeColorAccentLight = 7
vsThemeColorAccentMedium = 8
vsThemeColorAccentPale = 9
vsThemeColorCommandbarBorder = 10
vsThemeColorCommandbarDraghandle = 11
vsThemeColorCommandbarDraghandleShadow = 12
vsThemeColorCommandbarGradientBegin = 13
vsThemeColorCommandbarGradientEnd = 14
vsThemeColorCommandbarGradientMiddle = 15
vsThemeColorCommandbarHover = 16
vsThemeColorCommandbarHoveroverSelected = 17
vsThemeColorCommandbarHoveroverSelectedicon = 18
vsThemeColorCommandbarSelected = 19
vsThemeColorCommandbarShadow = 20
vsThemeColorCommandbarTextActive = 21
vsThemeColorCommandbarTextHover = 22
vsThemeColorCommandbarTextInactive = 23
vsThemeColorCommandbarTextSelected = 24
vsThemeColorControlEditHintText = 25
vsThemeColorControlEditRequiredBackground = 26
vsThemeColorControlEditRequiredHintText = 27
vsThemeColorControlLinkText = 28
vsThemeColorControlLinkTextHover = 29
vsThemeColorControlLinkTextPressed = 30
vsThemeColorControlOutline = 31
vsThemeColorDebuggerDatatipActiveBackground = 32
vsThemeColorDebuggerDatatipActiveBorder = 33
vsThemeColorDebuggerDatatipActiveHighlight = 34
vsThemeColorDebuggerDatatipActiveHighlightText = 35
vsThemeColorDebuggerDatatipActiveSeparator = 36
vsThemeColorDebuggerDatatipActiveText = 37
vsThemeColorDebuggerDatatipInactiveBackground = 38
vsThemeColorDebuggerDatatipInactiveBorder = 39
vsThemeColorDebuggerDatatipInactiveHighlight = 40
vsThemeColorDebuggerDatatipInactiveHighlightText = 41
vsThemeColorDebuggerDatatipInactiveSeparator = 42
vsThemeColorDebuggerDatatipInactiveText = 43
vsThemeColorDesignerBackground = 44
vsThemeColorDesignerSelectionDots = 45
vsThemeColorDesignerTray = 46
vsThemeColorDesignerWatermark = 47
vsThemeColorEnvironmentBackground = 48
vsThemeColorEnvironmentBackgroundGradientBegin = 49
vsThemeColorEnvironmentBackgroundGradientEnd = 50
vsThemeColorFileTabBorder = 51
vsThemeColorFileTabChannelBackground = 52
vsThemeColorFileTabGradientDark = 53
vsThemeColorFileTabGradientLight = 54
vsThemeColorFileTabSelectedBackground = 55
vsThemeColorFileTabSelectedBorder = 56
vsThemeColorFileTabSelectedText = 57
vsThemeColorFileTabText = 58
vsThemeColorFormSmartTagActiontagBorder = 59
vsThemeColorFormSmartTagActiontagFill = 60
vsThemeColorFormSmartTagObjecttagBorder = 61
vsThemeColorFormSmartTagObjecttagFill = 62
vsThemeColorGridHeadingBackground = 63
vsThemeColorGridHeadingText = 64
vsThemeColorGridLine = 65
vsThemeColorHelpHowDoIPaneBackground = 66
vsThemeColorHelpHowDoIPaneBorder = 67
vsThemeColorHelpHowDoIPaneLink = 68
vsThemeColorHelpHowDoIPaneText = 69
vsThemeColorHelpHowDoITaskBackground = 70
vsThemeColorHelpHowDoITaskLink = 71
vsThemeColorHelpHowDoITaskText = 72
vsThemeColorHelpSearchBackground = 73
vsThemeColorHelpSearchBorder = 74
vsThemeColorHelpSearchFitlerBackground = 75
vsThemeColorHelpSearchFitlerBorder = 76
vsThemeColorHelpSearchGradientBegin = 77
vsThemeColorHelpSearchGradientEnd = 78
vsThemeColorHelpSearchNavigationDisabled = 79
vsThemeColorHelpSearchNavigationEnabled = 80
vsThemeColorHelpSearchPanelRules = 81
vsThemeColorHelpSearchProviderBackground = 82
vsThemeColorHelpSearchProviderIcon = 83
vsThemeColorHelpSearchProviderText = 84
vsThemeColorHelpSearchResultLinkSelected = 85
vsThemeColorHelpSearchResultLinkUnselected = 86
vsThemeColorHelpSearchResultSelectedBackground = 87
vsThemeColorHelpSearchResultSelectedText = 88
vsThemeColorHelpSearchText = 89
vsThemeColorPanelBorder = 90
vsThemeColorPanelGradientDark = 91
vsThemeColorPanelGradientLight = 92
vsThemeColorPanelHoveroverCloseBorder = 93
vsThemeColorPanelHoveroverCloseFill = 94
vsThemeColorPanelHyperlink = 95
vsThemeColorPanelHyperlinkHover = 96
vsThemeColorPanelHyperlinkPressed = 97
vsThemeColorPanelSeparator = 98
vsThemeColorPanelSubGroupSeparator = 99
vsThemeColorPanelText = 100
vsThemeColorPanelTitlebar = 101
vsThemeColorPanelTitlebarText = 102
vsThemeColorPanelTitlebarUnselected = 103
vsThemeColorProjectDesignerBackgroundGradientBegin = 104
vsThemeColorProjectDesignerBackgroundGradientEnd = 105
vsThemeColorProjectDesignerBorderOutside = 106
vsThemeColorProjectDesignerBorderInside = 107
vsThemeColorProjectDesignerContentsBackground = 108
vsThemeColorProjectDesignerTabBackgroundGradientBegin = 109
vsThemeColorProjectDesignerTabBackgroundGradientEnd = 110
vsThemeColorProjectDesignerTabSelectedInsideborder = 111
vsThemeColorProjectDesignerTabSelectedBorder = 112
vsThemeColorProjectDesignerTabSelectedHighlight1 = 113
vsThemeColorProjectDesignerTabSelectedHighlight2 = 114
vsThemeColorProjectDesignerTabSelectedBackground = 115
vsThemeColorProjectDesignerTabSepBottomGradientBegin = 116
vsThemeColorProjectDesignerTabSepBottomGradientEnd = 117
vsThemeColorProjectDesignerTabSepTopGradientBegin = 118
vsThemeColorProjectDesignerTabSepTopGradientEnd = 119
vsThemeColorScreentipBorder = 120
vsThemeColorScreentipBackground = 121
vsThemeColorScreentipText = 122
vsThemeColorSidebarBackground = 123
vsThemeColorSidebarGradientdark = 124
vsThemeColorSidebarGradientlight = 125
vsThemeColorSidebarText = 126
vsThemeColorSmartTagBorder = 127
vsThemeColorSmartTagFill = 128
vsThemeColorSmartTagHoverBorder = 129
vsThemeColorSmartTagHoverFill = 130
vsThemeColorSmartTagHoverText = 131
vsThemeColorSmartTagText = 132
vsThemeColorSnaplines = 133
vsThemeColorSnaplinesTextBaseline = 134
vsThemeColorTasklistGridlines = 135
vsThemeColorTitlebarActive = 136
vsThemeColorTitlebarActiveGradientBegin = 137
vsThemeColorTitlebarActiveGradientEnd = 138
vsThemeColorTitlebarActiveText = 139
vsThemeColorTitlebarInactive = 140
vsThemeColorTitlebarInactiveGradientBegin = 141
vsThemeColorTitlebarInactiveGradientEnd = 142
vsThemeColorTitlebarInactiveText = 143
vsThemeColorToolboxBackground = 144
vsThemeColorToolboxDivider = 145
vsThemeColorToolboxGradientDark = 146
vsThemeColorToolboxGradientLight = 147
vsThemeColorToolboxHeadingAccent = 148
vsThemeColorToolboxHeadingBegin = 149
vsThemeColorToolboxHeadingEnd = 150
vsThemeColorToolboxIconHighlight = 151
vsThemeColorToolboxIconShadow = 152
vsThemeColorToolWindowBackground = 153
vsThemeColorToolWindowBorder = 154
vsThemeColorToolWindowTabSelectedtab = 155
vsThemeColorToolWindowTabBorder = 156
vsThemeColorToolWindowTabGradientBegin = 157
vsThemeColorToolWindowTabGradientEnd = 158
vsThemeColorToolWindowTabText = 159
vsThemeColorToolWindowTabSelectedtext = 160
vsThemeColorWizardOrientationPanelBackground = 161
vsThemeColorWizardOrientationPanelText = 162
vsThemeColors = c_int
vsBuildErrorLevelLow = 1
vsBuildErrorLevelMedium = 2
vsBuildErrorLevelHigh = 4
vsBuildErrorLevel = c_int
vsFindOptionsWaitForFindToComplete = 16384
vsFindOptions2 = c_int
dbgProcessStateRun = 1
dbgProcessStateStop = 2
dbgProcessState = c_int
vsSourceControlCheckOutOptionLatestVersion = 0
vsSourceControlCheckOutOptionLocalVersion = 1
vsSourceControlCheckOutOptions = c_int
vsIncrementalSearchResultFound = 1
vsIncrementalSearchResultPassedEOB = 2
vsIncrementalSearchResultPassedStart = 4
vsIncrementalSearchResultFailed = 8
vsIncrementalSearchResult = c_int
dbgMinidumpNormal = 1
dbgMinidumpFull = 2
dbgMinidumpOption = c_int
vsCommandControlTypeButton = 2
vsCommandControlTypeDropDownCombo = 32
vsCommandControlTypeMRUCombo = 64
vsCommandControlTypeMRUButton = 8192
vsCommandControlType = c_int
dbgEventReason2None = 1
dbgEventReason2Go = 2
dbgEventReason2AttachProgram = 3
dbgEventReason2DetachProgram = 4
dbgEventReason2LaunchProgram = 5
dbgEventReason2EndProgram = 6
dbgEventReason2StopDebugging = 7
dbgEventReason2Step = 8
dbgEventReason2Breakpoint = 9
dbgEventReason2ExceptionThrown = 10
dbgEventReason2ExceptionNotHandled = 11
dbgEventReason2UserBreak = 12
dbgEventReason2ContextSwitch = 13
dbgEventReason2Evaluation = 14
dbgEventReason2UnwindFromException = 15
dbgEventReason2 = c_int
dbgExpressionEvaluationStateStart = 1
dbgExpressionEvaluationStateStop = 2
dbgExpressionEvaluationState = c_int
vsCMPropertyKindReadWrite = 0
vsCMPropertyKindReadOnly = 1
vsCMPropertyKindWriteOnly = 2
vsCMPropertyKind = c_int
vsContextGuidToolboxInitialized = '{DC5DB425-F0FD-4403-96A1-F475CDBA9EE0}'
vsContextGuidSolutionExplorer = '{3AE79031-E1BC-11D0-8F78-00A0C9110057}'
vsContextGuidSolutionExistsAndNotBuildingAndNotDebugging = '{D0E4DEEC-1B53-4CDA-8559-D454583AD23B}'

class Engines(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{9F998C5E-549E-4C74-9FD8-B3A93D85A248}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Engine':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Engine(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{8CEA6D39-EBEE-4DE9-B282-B5CECE9C9861}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_ID(self) -> hints.Incomplete:
        ...
    ID = hints.normal_property(_get_ID)

    def _get_AttachResult(self) -> hints.Incomplete:
        ...
    AttachResult = hints.normal_property(_get_AttachResult)

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Transport':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Engines':
        ...
    Collection = hints.normal_property(_get_Collection)

class DebuggerExpressionEvaluationEvents(CoClass):
    """Debugger notification on expression evaluation start and stop"""
    _reg_clsid_ = GUID('{1AA6B3E4-42F7-4396-80FA-76728D1B824C}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class _DebuggerExpressionEvaluationEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Debugger notification on expression evaluation start and stop"""
    _case_insensitive_ = True
    _iid_ = GUID('{6973A466-E09C-4195-9AE8-07B7AAFF7D85}')
    _idlflags_ = ['oleautomation']

class _dispDebuggerExpressionEvaluationEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{73FFA13F-AD72-4154-BE77-D4288F2E4FC5}')
    _idlflags_ = []
    _methods_ = []

    def OnExpressionEvaluation(self, pProcess: hints.Incomplete, Thread: hints.Incomplete, evaluationState: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsContextGuidOutput = '{34E76E81-EE4A-11D0-AE2E-00A0C90FFFC3}'
vsContextGuidKindStartPage = '{387CB18D-6153-4156-9257-9AC3F9207BBE}'

class EditPoint2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.EditPoint):
    """Object representing a movable point in a text document."""
    _case_insensitive_ = True
    _iid_ = GUID('{136AFA9F-F243-4ABB-A8F8-4C2D26C47163}')
    _idlflags_ = ['dual', 'oleautomation']

    def InsertNewLine(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

class SolutionBuild2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.SolutionBuild):
    """Object used to build, clean, deploy, etc. the currently active SolutionConfiguration."""
    _case_insensitive_ = True
    _iid_ = GUID('{C2516E4B-5D69-459D-B539-C95A71C4FA3D}')
    _idlflags_ = ['dual', 'oleautomation']

    def Publish(self) -> hints.Hresult:
        ...

    def PublishProject(self, SolutionConfiguration: hints.Incomplete, ProjectUniqueName: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_LastPublishInfo(self) -> hints.Incomplete:
        ...
    LastPublishInfo = hints.normal_property(_get_LastPublishInfo)

    def _get_PublishState(self) -> hints.Incomplete:
        ...
    PublishState = hints.normal_property(_get_PublishState)

    def DeployProject(self, SolutionConfiguration: hints.Incomplete, ProjectUniqueName: hints.Incomplete) -> hints.Hresult:
        ...

class _DebuggerProcessEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{C2EB9070-38B3-404D-BED8-2D5F5D971DF5}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DebuggerProcessEvents(self) -> hints.Incomplete:
        ...
    DebuggerProcessEvents = hints.normal_property(_get_DebuggerProcessEvents)
vsContextGuidCommunityWindow = '{96DB1F3B-0E7A-4406-B73E-C6F0A2C67B97}'

class _TextDocumentKeyPressEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Events fired when a printable character producing key is pressed on the keyboard when the text document is active."""
    _case_insensitive_ = True
    _iid_ = GUID('{505B7600-8FCC-487C-9E4F-C7FD0B5FB690}')
    _idlflags_ = ['dual', 'oleautomation']
vsContextGuidDeviceExplorer = '{B65E9355-A4C7-4855-96BB-1D3EC8514E8F}'
vsContextGuidObjectBrowser = '{269A02DC-6AF8-11D3-BDC4-00C04F688E50}'
vsContextGuidBookmarks = '{A0C5197D-0AC7-4B63-97CD-8872A789D233}'
vsContextGuidFullScreenMode = '{ADFC4E62-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidErrorList = '{D78612C7-9962-4B83-95D9-268046DAD23A}'

class Window2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Window):
    """Represents window(s) in the development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{25731932-3283-4AE0-B7CF-F4691B8BE523}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_CommandBars(self) -> hints.Incomplete:
        ...
    CommandBars = hints.normal_property(_get_CommandBars)

class CodeInterface2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeInterface):
    """Object representing an interface in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{860AB609-8AF2-4434-B4DD-A43DEE31B017}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

    def AddEvent(self, Name: hints.Incomplete, FullDelegateName: hints.Incomplete, CreatePropertyStyleEvent: hints.Incomplete=...) -> 'CodeEvent':
        ...

    def _get_DataTypeKind(self) -> hints.Incomplete:
        ...

    def _set_DataTypeKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    DataTypeKind = hints.normal_property(_get_DataTypeKind, _set_DataTypeKind)

    def _get_Parts(self) -> hints.Incomplete:
        ...
    Parts = hints.normal_property(_get_Parts)

class CodeEvent(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining an event construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{CE615BD2-8ED5-4F0C-A7B6-4A299D8801FD}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> hints.Incomplete:
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_ProjectItem(self) -> hints.Incomplete:
        ...
    ProjectItem = hints.normal_property(_get_ProjectItem)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_IsCodeType(self) -> hints.Incomplete:
        ...
    IsCodeType = hints.normal_property(_get_IsCodeType)

    def _get_InfoLocation(self) -> hints.Incomplete:
        ...
    InfoLocation = hints.normal_property(_get_InfoLocation)

    def _get_Children(self) -> hints.Incomplete:
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> hints.Incomplete:
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> hints.Incomplete:
        ...
    EndPoint = hints.normal_property(_get_EndPoint)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def GetStartPoint(self, Part: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, Access: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> hints.Incomplete:
        ...
    Attributes = hints.normal_property(_get_Attributes)

    def _get_DocComment(self) -> hints.Incomplete:
        ...

    def _set_DocComment(self, pDocComment: hints.Incomplete) -> hints.Hresult:
        ...
    DocComment = hints.normal_property(_get_DocComment, _set_DocComment)

    def _get_Comment(self) -> hints.Incomplete:
        ...

    def _set_Comment(self, pComment: hints.Incomplete) -> hints.Hresult:
        ...
    Comment = hints.normal_property(_get_Comment, _set_Comment)

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_Adder(self) -> hints.Incomplete:
        ...

    def _set_Adder(self, ppCodeFunction: hints.Incomplete) -> hints.Hresult:
        ...
    Adder = hints.normal_property(_get_Adder, _set_Adder)

    def _get_Remover(self) -> hints.Incomplete:
        ...

    def _set_Remover(self, ppCodeFunction: hints.Incomplete) -> hints.Hresult:
        ...
    Remover = hints.normal_property(_get_Remover, _set_Remover)

    def _get_Thrower(self) -> hints.Incomplete:
        ...

    def _set_Thrower(self, ppCodeFunction: hints.Incomplete) -> hints.Hresult:
        ...
    Thrower = hints.normal_property(_get_Thrower, _set_Thrower)

    def _get_IsPropertyStyleEvent(self) -> hints.Incomplete:
        ...
    IsPropertyStyleEvent = hints.normal_property(_get_IsPropertyStyleEvent)

    def _get_Prototype(self, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...
    Prototype = hints.named_property('Prototype', _get_Prototype)

    def _get_Type(self) -> hints.Incomplete:
        ...

    def _set_Type(self, ppCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_OverrideKind(self) -> hints.Incomplete:
        ...

    def _set_OverrideKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    OverrideKind = hints.normal_property(_get_OverrideKind, _set_OverrideKind)

    def _get_IsShared(self) -> hints.Incomplete:
        ...

    def _set_IsShared(self, pIsShared: hints.Incomplete) -> hints.Hresult:
        ...
    IsShared = hints.normal_property(_get_IsShared, _set_IsShared)
vsContextGuidHelpSearch = '{46C87F81-5A06-43A8-9E25-85D33BAC49F8}'
vsContextGuidMacroExplorer = '{07CD18B4-3BA1-11D2-890A-0060083196C6}'

class _dispTextDocumentKeyPressEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{4B57C85E-5100-4CAF-9301-4544B85C7945}')
    _idlflags_ = []
    _methods_ = []

    def BeforeKeyPress(self, Keypress: hints.Incomplete, Selection: hints.Incomplete, InStatementCompletion: hints.Incomplete, CancelKeypress: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def AfterKeyPress(self, Keypress: hints.Incomplete, Selection: hints.Incomplete, InStatementCompletion: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsContextGuidTaskList = '{4A9B7E51-AA16-11D0-A8C5-00A0C921A4D2}'
vsCMLanguageJSharp = '{E6FDF8BF-F3D1-11D4-8576-0002A516ECE8}'
vsContextGuidTextEditor = '{8B382828-6202-11D1-8870-0000F87579D2}'
vsContextGuidDynamicHelp = '{66DBA47C-61DF-11D2-AA79-00C04F990343}'
vsContextGuidClassView = '{C9C0AE26-AA77-11D2-B3F0-0000F87570EE}'
vsContextGuidDesignMode = '{ADFC4E63-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidXMLTextEditor = '{F6819A78-A205-47B5-BE1C-675B3C7F0B8E}'

class Transport(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{C977EAED-9E6C-4122-9D28-9D5EAE2BDC33}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_ID(self) -> hints.Incomplete:
        ...
    ID = hints.normal_property(_get_ID)

    def _get_Engines(self) -> 'Engines':
        ...
    Engines = hints.normal_property(_get_Engines)

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger2':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Transports':
        ...
    Collection = hints.normal_property(_get_Collection)
vsContextGuidCSSTextEditor = '{A764E898-518D-11D2-9A89-00C04F79EFC3}'
vsContextGuidNoSolution = '{ADFC4E64-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidHTMLSourceEditor = '{58E975A0-F8FE-11D2-A6AE-00104BCC7269}'
vsContextGuidResourceView = '{2D7728C2-DE0A-45B5-99AA-89B609DFDE73}'
vsContextGuidToolbox = '{B1E99781-AB81-11D0-B683-00AA00A3EE26}'

class CodeTypeRef2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeTypeRef):
    """An object defining the type of a construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{9883C07A-FA07-4CE7-BD8E-01E1A3F3A3F7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)
vsContextGuidHTMLDesignView = '{CB3FCFEA-03DF-11D1-81D2-00A0C91BBEE3}'

class SourceControlBindings(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Source code control bindigs object"""
    _case_insensitive_ = True
    _iid_ = GUID('{544A6477-BE0B-42ED-B47B-553ED8C5F22C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_ServerName(self) -> hints.Incomplete:
        ...
    ServerName = hints.normal_property(_get_ServerName)

    def _get_LocalBinding(self) -> hints.Incomplete:
        ...
    LocalBinding = hints.normal_property(_get_LocalBinding)

    def _get_ServerBinding(self) -> hints.Incomplete:
        ...
    ServerBinding = hints.normal_property(_get_ServerBinding)

    def _get_ProviderName(self) -> hints.Incomplete:
        ...
    ProviderName = hints.normal_property(_get_ProviderName)

    def _get_ProviderRegKey(self) -> hints.Incomplete:
        ...
    ProviderRegKey = hints.normal_property(_get_ProviderRegKey)
vsContextGuidSolutionExists = '{F1536EF8-92EC-443C-9ED7-FDADF150DA82}'
vsContextGuidHTMLSourceView = '{CB3FCFEB-03DF-11D1-81D2-00A0C91BBEE3}'

class WindowVisibilityEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{C7B4BCC9-E23E-400C-8821-C85B6B31369E}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_WindowVisibilityEvents(self, WindowFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    WindowVisibilityEvents = hints.named_property('WindowVisibilityEvents', _get_WindowVisibilityEvents)
vsContextGuidEmptySolution = '{ADFC4E65-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidHTMLCodeView = '{4C01CBEE-FB8C-4ED0-8EC0-68348C52822E}'

class _CodeModelEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{66ADC510-0CA2-475D-A343-57192BCE38BF}')
    _idlflags_ = ['oleautomation']
vsContextGuidCallStack = '{0504FF91-9D61-11D0-A794-00A0C9110051}'
vsContextGuidDocumentOutline = '{25F7E850-FFA1-11D0-B63F-00A0C922E851}'
vsContextGuidThread = '{E62CE6A0-B439-11D0-A79D-00A0C9110051}'

class CodeDelegate2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeDelegate):
    """Object representing a delegate in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{3B1B24EF-DD8E-4C98-8799-4EFAC80080E9}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

class CodeParameter2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeParameter):
    """An object defining a parameter to a function, property, etc. in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{35CD9E36-7C96-4429-968F-C0C350CB1A47}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ParameterKind(self) -> hints.Incomplete:
        ...

    def _set_ParameterKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    ParameterKind = hints.normal_property(_get_ParameterKind, _set_ParameterKind)

    def _get_DefaultValue(self) -> hints.Incomplete:
        ...

    def _set_DefaultValue(self, Value: hints.Incomplete) -> hints.Hresult:
        ...
    DefaultValue = hints.normal_property(_get_DefaultValue, _set_DefaultValue)

class _DebuggerProcessEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Debugger notifictaion on process stop and resume"""
    _case_insensitive_ = True
    _iid_ = GUID('{CE9DDBA3-B23B-4C53-BB3E-5471659289D1}')
    _idlflags_ = ['oleautomation']

class LifetimeInformation(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object that can be used to determine if the object has been destroyed."""
    _case_insensitive_ = True
    _iid_ = GUID('{C8F4F9CC-B7E5-4458-BCE3-E1542468F26B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_HasBeenDeleted(self) -> hints.Incomplete:
        ...
    HasBeenDeleted = hints.normal_property(_get_HasBeenDeleted)
vsContextGuidAutoLocals = '{F2E84780-2AF1-11D1-A7FA-00A0C9110051}'
vsContextGuidCommandWindow = '{28836128-FC2C-11D2-A433-00C04F72D18A}'
vsContextGuidFindSymbol = '{53024D34-0EF5-11D3-87E0-00C04F7971A5}'

class TaskItems2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.TaskItems):
    """Collection of all items in the Task List."""
    _case_insensitive_ = True
    _iid_ = GUID('{B820F931-645A-473F-8246-922CF069E1FE}')
    _idlflags_ = ['dual', 'oleautomation']

    def Add2(self, Category: hints.Incomplete, SubCategory: hints.Incomplete, Description: hints.Incomplete, Priority: hints.Incomplete=..., Icon: hints.Incomplete=..., Checkable: hints.Incomplete=..., File: hints.Incomplete=..., Line: hints.Incomplete=..., CanUserDelete: hints.Incomplete=..., FlushItem: hints.Incomplete=..., AutoNavigate: hints.Incomplete=...) -> hints.Incomplete:
        ...
vsContextGuidServerExplorer = '{74946827-37A0-11D2-A273-00C04F8EF4FF}'
vsContextGuidFindSymbolResults = '{68487888-204A-11D3-87EB-00C04F7971A5}'

class CodeVariable2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeVariable):
    """An object defining a variable construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{F747A8A0-01B1-4DA2-9259-0D5A0CB4C049}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ConstKind(self) -> hints.Incomplete:
        ...

    def _set_ConstKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    ConstKind = hints.normal_property(_get_ConstKind, _set_ConstKind)

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

class _CodeModelEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{C6E28776-B7FF-421F-8C18-57F82E447704}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_CodeModelEvents(self, CodeElementFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    CodeModelEvents = hints.named_property('CodeModelEvents', _get_CodeModelEvents)

class Transports(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{EA47C3D9-FD41-4402-BDC6-7F07D0C8E3FC}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Transport':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Debugger2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Debugger):
    _case_insensitive_ = True
    _iid_ = GUID('{8B5E2BFD-4642-4EFE-8AF4-0B2DA9AAA23C}')
    _idlflags_ = ['dual', 'oleautomation']

    def WriteMinidump(self, FileName: hints.Incomplete, Option: hints.Incomplete) -> hints.Hresult:
        ...

    def GetProcesses(self, pTransport: hints.Incomplete, TransportQualifier: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetExpression2(self, ExpressionText: hints.Incomplete, UseAutoExpandRules: hints.Incomplete=..., TreatAsStatement: hints.Incomplete=..., Timeout: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Transports(self) -> 'Transports':
        ...
    Transports = hints.normal_property(_get_Transports)

class _dispPublishEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{A0B40B93-9311-410F-B210-1F65BAFB0E27}')
    _idlflags_ = []
    _methods_ = []

    def OnPublishBegin(self, Continue: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnPublishDone(self, Success: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsContextGuidFrames = '{CB3FCFEC-03DF-11D1-81D2-00A0C91BBEE3}'

class DTE2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0._DTE):
    """Root object from which all other objects and collections in environment extensibility are accessed."""
    _case_insensitive_ = True
    _iid_ = GUID('{2EE1E9FA-0AFE-4348-A89F-ED9CB45C99CF}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ToolWindows(self) -> 'ToolWindows':
        ...
    ToolWindows = hints.normal_property(_get_ToolWindows)

    def GetThemeColor(self, Element: hints.Incomplete) -> hints.Incomplete:
        ...

class ToolWindows(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object providing shortcuts for finding some tool window objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{19AC6F68-3019-4D65-8D98-404DFB96B8E2}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def GetToolWindow(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_ToolBox(self) -> hints.Incomplete:
        ...
    ToolBox = hints.normal_property(_get_ToolBox)

    def _get_CommandWindow(self) -> hints.Incomplete:
        ...
    CommandWindow = hints.normal_property(_get_CommandWindow)

    def _get_OutputWindow(self) -> hints.Incomplete:
        ...
    OutputWindow = hints.normal_property(_get_OutputWindow)

    def _get_SolutionExplorer(self) -> hints.Incomplete:
        ...
    SolutionExplorer = hints.normal_property(_get_SolutionExplorer)

    def _get_TaskList(self) -> hints.Incomplete:
        ...
    TaskList = hints.normal_property(_get_TaskList)

    def _get_ErrorList(self) -> 'ErrorList':
        ...
    ErrorList = hints.normal_property(_get_ErrorList)
vsContextGuidFindReplace = '{CF2DDC32-8CAD-11D2-9302-005345000000}'

class _PublishEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Events fired when a project is published."""
    _case_insensitive_ = True
    _iid_ = GUID('{827BE7DC-1817-4171-A8FF-AAB3854913BF}')
    _idlflags_ = ['oleautomation']
vsContextGuidFindResults1 = '{0F887920-C2B6-11D2-9375-0080C747D9A0}'
vsContextGuidSchema = '{E6631B5B-2EAB-41E8-82FD-6469645C76C9}'

class ErrorItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of all items within the Error List."""
    _case_insensitive_ = True
    _iid_ = GUID('{F49A191F-7258-493B-9310-5F7771DDF3D7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'ErrorItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_ErrorLevel(self) -> hints.Incomplete:
        ...
    ErrorLevel = hints.normal_property(_get_ErrorLevel)

    def _get_Description(self) -> hints.Incomplete:
        ...
    Description = hints.normal_property(_get_Description)

    def _get_FileName(self) -> hints.Incomplete:
        ...
    FileName = hints.normal_property(_get_FileName)

    def _get_Line(self) -> hints.Incomplete:
        ...
    Line = hints.normal_property(_get_Line)

    def _get_Column(self) -> hints.Incomplete:
        ...
    Column = hints.normal_property(_get_Column)

    def _get_Project(self) -> hints.Incomplete:
        ...
    Project = hints.normal_property(_get_Project)

    def Navigate(self) -> hints.Hresult:
        ...

class ErrorItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The object representing the Error List window."""
    _case_insensitive_ = True
    _iid_ = GUID('{DCF93A30-D013-42F4-8AEE-9F5BA215FB8B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'ErrorList':
        ...
    Parent = hints.normal_property(_get_Parent)

    def Item(self, index: hints.Incomplete) -> 'ErrorItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class _DebuggerExpressionEvaluationEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{45AE9835-6090-4CCA-97E0-5EA9A5608FBE}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DebuggerExpressionEvaluationEvents(self) -> hints.Incomplete:
        ...
    DebuggerExpressionEvaluationEvents = hints.normal_property(_get_DebuggerExpressionEvaluationEvents)

class Solution2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0._Solution):
    """Collection of all projects in the environment; contains many properties of the solution."""
    _case_insensitive_ = True
    _iid_ = GUID('{FA238614-FBB1-4314-A7F7-49AE8BB6C6BA}')
    _idlflags_ = ['dual', 'oleautomation']

    def AddSolutionFolder(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetProjectTemplate(self, TemplateName: hints.Incomplete, Language: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetProjectItemTemplate(self, TemplateName: hints.Incomplete, Language: hints.Incomplete) -> hints.Incomplete:
        ...
vsContextGuidFindResults2 = '{0F887921-C2B6-11D2-9375-0080C747D9A0}'

class Find2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Find):
    """Object representing Find Symbol."""
    _case_insensitive_ = True
    _iid_ = GUID('{01568308-5B2A-4F30-8D0A-E10EE0F28F4A}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_WaitForFindToComplete(self) -> hints.Incomplete:
        ...

    def _set_WaitForFindToComplete(self, pWait: hints.Incomplete) -> hints.Hresult:
        ...
    WaitForFindToComplete = hints.normal_property(_get_WaitForFindToComplete, _set_WaitForFindToComplete)
vsContextGuidMainWindow = '{9DDABE98-1D02-11D3-89A1-00C04F688DDE}'
vsContextGuidLinkedWindowFrame = '{9DDABE99-1D02-11D3-89A1-00C04F688DDE}'
vsContextGuidWebBrowser = '{E8B06F52-6D01-11D2-AA7D-00C04F990343}'

class IInternalExtenderProvider(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{B85F43C4-C765-4984-AE3D-695E8CD8E992}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation', 'restricted']

    def GetExtenderNames(self, ExtenderCATID: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetExtender(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete, ExtenderSite: hints.Incomplete, Cookie: hints.Incomplete) -> hints.Incomplete:
        ...

    def CanExtend(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...
vsWindowKindKindStartPage = '{387CB18D-6153-4156-9257-9AC3F9207BBE}'
vsWindowKindCommunityWindow = '{96DB1F3B-0E7A-4406-B73E-C6F0A2C67B97}'
vsWindowKindApplicationBrowser = '{399832EA-70A8-4AE7-9B99-3C0850DAD152}'
vsContextGuidData = '{F482F8AF-1E66-4760-919E-964707265994}'

class CodeFunction2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeFunction):
    """An object defining a function construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{7E20CD35-8689-466D-8EA0-A863B7EA5DB9}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_OverrideKind(self) -> hints.Incomplete:
        ...

    def _set_OverrideKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    OverrideKind = hints.normal_property(_get_OverrideKind, _set_OverrideKind)

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)
vsWindowKindFavorites = '{57DC5D59-11C2-4955-A7B4-D7699D677E93}'

class _dispDebuggerProcessEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{7D04C01D-BB7A-47E8-92EB-E914CD61366B}')
    _idlflags_ = []
    _methods_ = []

    def OnProcessStateChanged(self, NewProcess: hints.Incomplete, processState: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsWindowKindErrorList = '{D78612C7-9962-4B83-95D9-268046DAD23A}'

class Events2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Events):
    """Allows access to all events in the extensibility model."""
    _case_insensitive_ = True
    _iid_ = GUID('{BED31E8C-F845-4397-AF13-6B82A6996C0D}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ProjectItemsEvents(self) -> hints.Incomplete:
        ...
    ProjectItemsEvents = hints.normal_property(_get_ProjectItemsEvents)

    def _get_ProjectsEvents(self) -> hints.Incomplete:
        ...
    ProjectsEvents = hints.normal_property(_get_ProjectsEvents)

    def _get_TextDocumentKeyPressEvents(self, TextDocument: hints.Incomplete=...) -> hints.Annotated['_TextDocumentKeyPressEvents', hints.FirstComItfOf['TextDocumentKeyPressEvents']]:
        ...
    TextDocumentKeyPressEvents = hints.named_property('TextDocumentKeyPressEvents', _get_TextDocumentKeyPressEvents)

    def _get_CodeModelEvents(self, Reserved: hints.Incomplete=...) -> hints.Annotated['_CodeModelEvents', hints.FirstComItfOf['CodeModelEvents']]:
        ...
    CodeModelEvents = hints.named_property('CodeModelEvents', _get_CodeModelEvents)

    def _get_WindowVisibilityEvents(self, WindowFilter: hints.Incomplete=...) -> hints.Annotated['_WindowVisibilityEvents', hints.FirstComItfOf['WindowVisibilityEvents']]:
        ...
    WindowVisibilityEvents = hints.named_property('WindowVisibilityEvents', _get_WindowVisibilityEvents)

    def _get_DebuggerProcessEvents(self) -> hints.Annotated['_DebuggerProcessEvents', hints.FirstComItfOf['DebuggerProcessEvents']]:
        ...
    DebuggerProcessEvents = hints.normal_property(_get_DebuggerProcessEvents)

    def _get_DebuggerExpressionEvaluationEvents(self) -> hints.Annotated['_DebuggerExpressionEvaluationEvents', hints.FirstComItfOf['DebuggerExpressionEvaluationEvents']]:
        ...
    DebuggerExpressionEvaluationEvents = hints.normal_property(_get_DebuggerExpressionEvaluationEvents)

    def _get_PublishEvents(self) -> hints.Annotated['_PublishEvents', hints.FirstComItfOf['PublishEvents']]:
        ...
    PublishEvents = hints.normal_property(_get_PublishEvents)

class TextDocumentKeyPressEvents(CoClass):
    """Events fired when the text of a document is changed."""
    _reg_clsid_ = GUID('{E7532A4E-AB9E-41DF-BB9A-7C764677E5C3}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class CodeModelEvents(CoClass):
    _reg_clsid_ = GUID('{B2FA9979-35EB-4CA2-B467-7370152E53B7}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class _dispCodeModelEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{4EA8090E-D289-4D56-98CD-C48DD2853B2E}')
    _idlflags_ = []
    _methods_ = []

    def ElementAdded(self, Element: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ElementChanged(self, Element: hints.Incomplete, Change: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ElementDeleted(self, Parent: hints.Incomplete, Element: hints.Incomplete, /) -> hints.Incomplete:
        ...

class WindowVisibilityEvents(CoClass):
    """Events fired when a tool window is made hidden or visible."""
    _reg_clsid_ = GUID('{8B7E04AD-B109-4B96-8BA3-2F348813F238}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class _WindowVisibilityEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Events fired when a tool window is made hidden or visible."""
    _case_insensitive_ = True
    _iid_ = GUID('{84DE07BC-43A2-4275-BCF9-D207D20E49ED}')
    _idlflags_ = ['dual', 'oleautomation']

class _dispWindowVisibilityEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{94259E4B-A44A-4B77-B18F-F2CC9A601D03}')
    _idlflags_ = []
    _methods_ = []

    def WindowHiding(self, Window: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def WindowShowing(self, Window: hints.Incomplete, /) -> hints.Incomplete:
        ...

class DebuggerProcessEvents(CoClass):
    """Debugger notifictaion on process stop and resume"""
    _reg_clsid_ = GUID('{D14B8B85-E4A8-42F8-B486-8A14DC74ADEB}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class PublishEvents(CoClass):
    """Provides events for publishing."""
    _reg_clsid_ = GUID('{045448EA-E8C1-4122-AC7B-D96D8E5C6E5B}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)
vsWindowKindHelpSearch = '{46C87F81-5A06-43A8-9E25-85D33BAC49F8}'

class CodeImport(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeElement):
    _case_insensitive_ = True
    _iid_ = GUID('{0C9A256E-0FF9-4D4A-88E6-304ACF78225F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Namespace(self) -> hints.Incomplete:
        ...

    def _set_Namespace(self, Name: hints.Incomplete) -> hints.Hresult:
        ...
    Namespace = hints.normal_property(_get_Namespace, _set_Namespace)

    def _get_Alias(self) -> hints.Incomplete:
        ...

    def _set_Alias(self, Alias: hints.Incomplete) -> hints.Hresult:
        ...
    Alias = hints.normal_property(_get_Alias, _set_Alias)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

class IVsExtensibility2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.IVsExtensibility):
    _case_insensitive_ = True
    _iid_ = GUID('{12133BC2-390A-4B30-AD5B-504C1D1C89E7}')
    _idlflags_ = ['hidden', 'oleautomation', 'restricted']

    def FireProjectsEvent_ItemAdded(self, Project: hints.Incomplete) -> hints.Hresult:
        ...

    def FireProjectsEvent_ItemRemoved(self, Project: hints.Incomplete) -> hints.Hresult:
        ...

    def FireProjectsEvent_ItemRenamed(self, Project: hints.Incomplete, OldName: hints.Incomplete) -> hints.Hresult:
        ...

    def FireProjectItemsEvent_ItemAdded(self, ProjectItem: hints.Incomplete) -> hints.Hresult:
        ...

    def FireProjectItemsEvent_ItemRemoved(self, ProjectItem: hints.Incomplete) -> hints.Hresult:
        ...

    def FireProjectItemsEvent_ItemRenamed(self, ProjectItem: hints.Incomplete, OldName: hints.Incomplete) -> hints.Hresult:
        ...

    def BuildUIHierarchyFromTree(self, hwnd: hints.Incomplete, pParent: hints.Incomplete) -> hints.Incomplete:
        ...

    def FireCodeModelEvent(self, dispid: hints.Incomplete, pElement: hints.Incomplete, changeKind: hints.Incomplete) -> hints.Hresult:
        ...

    def IsFireCodeModelEventNeeded(self, vbNeeded: hints.Incomplete) -> hints.Hresult:
        ...

    def RunWizardFileEx(self, bstrWizFilename: hints.Incomplete, hwndOwner: hints.Incomplete, vContextParams: hints.Incomplete, vCustomParams: hints.Incomplete) -> hints.Incomplete:
        ...

    def FireCodeModelEvent3(self, dispid: hints.Incomplete, pParent: hints.Incomplete, pElement: hints.Incomplete, changeKind: hints.Incomplete) -> hints.Hresult:
        ...
vsWindowKindHelpIndex = '{73F6DD58-437E-11D3-B88E-00C04F79F802}'

class CodeElement2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeElement):
    """An object defining a code construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{F03DCCE8-233B-43D7-A66B-A66EFC1F85C3}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ElementID(self) -> hints.Incomplete:
        ...
    ElementID = hints.normal_property(_get_ElementID)

    def RenameSymbol(self, NewName: hints.Incomplete) -> hints.Hresult:
        ...

class SourceControl2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.SourceControl):
    """Source code control automation object"""
    _case_insensitive_ = True
    _iid_ = GUID('{111522AB-F439-4D85-9A36-1716DA4DA114}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetBindings(self, ItemPath: hints.Incomplete) -> 'SourceControlBindings':
        ...

    def CheckOutItem2(self, ItemName: hints.Incomplete, Flags: hints.Incomplete) -> hints.Incomplete:
        ...

    def CheckOutItems2(self, ItemNames: hints.Incomplete, Flags: hints.Incomplete) -> hints.Incomplete:
        ...

    def UndoExcludeItem(self, ProjectFile: hints.Incomplete, ItemName: hints.Incomplete) -> hints.Hresult:
        ...

    def UndoExcludeItems(self, ProjectFile: hints.Incomplete, ItemNames: hints.Incomplete) -> hints.Hresult:
        ...
vsWindowKindHelpContents = '{4A791147-19E4-11D3-B86B-00C04F79F802}'
vsContextGuidCodeWindow = '{8FE2DF1D-E0DA-4EBE-9D5C-415D40E487B5}'
vsContextGuidApplicationBrowser = '{399832EA-70A8-4AE7-9B99-3C0850DAD152}'
vsContextGuidFavorites = '{57DC5D59-11C2-4955-A7B4-D7699D677E93}'

class CodeClass2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeClass):
    """Object representing a class in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{295ADCD4-B052-49EE-934E-C6B36862A7C6}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ClassKind(self) -> hints.Incomplete:
        ...

    def _set_ClassKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    ClassKind = hints.normal_property(_get_ClassKind, _set_ClassKind)

    def _get_PartialClasses(self) -> hints.Incomplete:
        ...
    PartialClasses = hints.normal_property(_get_PartialClasses)

    def _get_DataTypeKind(self) -> hints.Incomplete:
        ...

    def _set_DataTypeKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    DataTypeKind = hints.normal_property(_get_DataTypeKind, _set_DataTypeKind)

    def _get_Parts(self) -> hints.Incomplete:
        ...
    Parts = hints.normal_property(_get_Parts)

    def _get_InheritanceKind(self) -> hints.Incomplete:
        ...

    def _set_InheritanceKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    InheritanceKind = hints.normal_property(_get_InheritanceKind, _set_InheritanceKind)

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

    def AddEvent(self, Name: hints.Incomplete, FullDelegateName: hints.Incomplete, CreatePropertyStyleEvent: hints.Incomplete=...) -> 'CodeEvent':
        ...

    def _get_IsShared(self) -> hints.Incomplete:
        ...

    def _set_IsShared(self, pIsShared: hints.Incomplete) -> hints.Hresult:
        ...
    IsShared = hints.normal_property(_get_IsShared, _set_IsShared)

class Process2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Process):
    _case_insensitive_ = True
    _iid_ = GUID('{95AC1923-6EAA-427C-B43E-6274A8CA6C95}')
    _idlflags_ = ['dual', 'oleautomation']

    def Attach2(self, Engines: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Transport(self) -> 'Transport':
        ...
    Transport = hints.normal_property(_get_Transport)

    def _get_TransportQualifier(self) -> hints.Incomplete:
        ...
    TransportQualifier = hints.normal_property(_get_TransportQualifier)

    def _get_Threads(self) -> hints.Incomplete:
        ...
    Threads = hints.normal_property(_get_Threads)

    def _get_IsBeingDebugged(self) -> hints.Incomplete:
        ...
    IsBeingDebugged = hints.normal_property(_get_IsBeingDebugged)

    def _get_UserName(self) -> hints.Incomplete:
        ...
    UserName = hints.normal_property(_get_UserName)
vsWindowKindCallBrowser = '{5415EA3A-D813-4948-B51E-562082CE0887}'
vsContextGuidSolutionBuilding = '{ADFC4E60-0397-11D1-9F4E-00A0C911004F}'
vsWindowKindCodeDefinition = '{588470CC-84F8-4A57-9AC4-86BCA0625FF4}'
vsWindowKindImmediate = '{28836128-FC2C-11D2-A433-00C04F72D18A}'

class ErrorList(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing the Error List tool window."""
    _case_insensitive_ = True
    _iid_ = GUID('{7BF84EF1-8246-498A-A127-2EA37824FDA1}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_ShowErrors(self) -> hints.Incomplete:
        ...

    def _set_ShowErrors(self, pShowErrors: hints.Incomplete) -> hints.Hresult:
        ...
    ShowErrors = hints.normal_property(_get_ShowErrors, _set_ShowErrors)

    def _get_ShowWarnings(self) -> hints.Incomplete:
        ...

    def _set_ShowWarnings(self, pShowWarnings: hints.Incomplete) -> hints.Hresult:
        ...
    ShowWarnings = hints.normal_property(_get_ShowWarnings, _set_ShowWarnings)

    def _get_ShowMessages(self) -> hints.Incomplete:
        ...

    def _set_ShowMessages(self, pShowMessages: hints.Incomplete) -> hints.Hresult:
        ...
    ShowMessages = hints.normal_property(_get_ShowMessages, _set_ShowMessages)

    def _get_ErrorItems(self) -> 'ErrorItems':
        ...
    ErrorItems = hints.normal_property(_get_ErrorItems)

    def _get_SelectedItems(self) -> hints.Incomplete:
        ...
    SelectedItems = hints.normal_property(_get_SelectedItems)

class SolutionFolder(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a solution folder within a solution."""
    _case_insensitive_ = True
    _iid_ = GUID('{F8F69788-267C-4408-8967-74F26108C438}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def AddSolutionFolder(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def AddFromFile(self, FileName: hints.Incomplete) -> hints.Incomplete:
        ...

    def AddFromTemplate(self, FileName: hints.Incomplete, Destination: hints.Incomplete, ProjectName: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_Hidden(self) -> hints.Incomplete:
        ...

    def _set_Hidden(self, pHidden: hints.Incomplete) -> hints.Hresult:
        ...
    Hidden = hints.normal_property(_get_Hidden, _set_Hidden)

class ToolBoxItem2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.ToolBoxItem):
    """An individual item on a tool box tab."""
    _case_insensitive_ = True
    _iid_ = GUID('{82C9DBF2-1DA8-4ED6-A5EC-8B876B46317C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Data(self) -> hints.Incomplete:
        ...
    Data = hints.normal_property(_get_Data)
vsWindowKindDeviceExplorer = '{B65E9355-A4C7-4855-96BB-1D3EC8514E8F}'
vsContextGuidHelpIndex = '{73F6DD58-437E-11D3-B88E-00C04F79F802}'
vsWindowKindBookmarks = '{A0C5197D-0AC7-4B63-97CD-8872A789D233}'
vsContextGuidSolutionHasSingleProject = '{ADFC4E66-0397-11D1-9F4E-00A0C911004F}'
vsProjectKindSolutionFolder = '{66A26720-8FB5-11D2-AA7E-00C04F688DDE}'
vsContextGuidNotBuildingAndNotDebugging = '{48EA4A80-F14E-4107-88FA-8D0016F30B9C}'

class CodeStruct2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeStruct):
    """Object representing a structure in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{F6DC1A01-E65A-404B-8B6D-9CDD603DB4ED}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

    def AddEvent(self, Name: hints.Incomplete, FullDelegateName: hints.Incomplete, CreatePropertyStyleEvent: hints.Incomplete=...) -> 'CodeEvent':
        ...

    def _get_DataTypeKind(self) -> hints.Incomplete:
        ...

    def _set_DataTypeKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    DataTypeKind = hints.normal_property(_get_DataTypeKind, _set_DataTypeKind)

    def _get_Parts(self) -> hints.Incomplete:
        ...
    Parts = hints.normal_property(_get_Parts)

class Commands2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Commands):
    """Represents commands in the environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{7EAA857B-2356-494B-9E13-0F6EEFA86E43}')
    _idlflags_ = ['dual', 'oleautomation']

    def AddNamedCommand2(self, AddInInstance: hints.Incomplete, Name: hints.Incomplete, ButtonText: hints.Incomplete, Tooltip: hints.Incomplete, MSOButton: hints.Incomplete, Bitmap: hints.Incomplete=..., ContextUIGUIDs: hints.Incomplete=..., vsCommandStatusValue: hints.Incomplete=..., CommandStyleFlags: hints.Incomplete=..., ControlType: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def UpdateCommandUI(self, PerformImmediately: hints.Incomplete) -> hints.Hresult:
        ...

class CodeAttribute2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeAttribute):
    """An object defining an item's attribute."""
    _case_insensitive_ = True
    _iid_ = GUID('{35187E2A-E5F6-4F89-A4CE-DA254640855B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Target(self) -> hints.Incomplete:
        ...

    def _set_Target(self, Target: hints.Incomplete) -> hints.Hresult:
        ...
    Target = hints.normal_property(_get_Target, _set_Target)

    def AddArgument(self, Value: hints.Incomplete, Name: hints.Incomplete=..., Position: hints.Incomplete=...) -> 'CodeAttributeArgument':
        ...

    def _get_Arguments(self) -> hints.Incomplete:
        ...
    Arguments = hints.normal_property(_get_Arguments)

class CodeAttributeArgument(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Removes the argument from the attribue."""
    _case_insensitive_ = True
    _iid_ = GUID('{80F4779B-835D-4873-8356-2F34A759A514}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> hints.Incomplete:
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_ProjectItem(self) -> hints.Incomplete:
        ...
    ProjectItem = hints.normal_property(_get_ProjectItem)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_IsCodeType(self) -> hints.Incomplete:
        ...
    IsCodeType = hints.normal_property(_get_IsCodeType)

    def _get_InfoLocation(self) -> hints.Incomplete:
        ...
    InfoLocation = hints.normal_property(_get_InfoLocation)

    def _get_Children(self) -> hints.Incomplete:
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> hints.Incomplete:
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> hints.Incomplete:
        ...
    EndPoint = hints.normal_property(_get_EndPoint)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def GetStartPoint(self, Part: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Value(self) -> hints.Incomplete:
        ...

    def _set_Value(self, Value: hints.Incomplete) -> hints.Hresult:
        ...
    Value = hints.normal_property(_get_Value, _set_Value)

    def Delete(self) -> hints.Hresult:
        ...

class Breakpoint2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Breakpoint):
    _case_insensitive_ = True
    _iid_ = GUID('{FBC8D85A-E449-4CB3-B026-F7808DEB7792}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Process(self) -> 'Process2':
        ...
    Process = hints.normal_property(_get_Process)

    def _get_BreakWhenHit(self) -> hints.Incomplete:
        ...

    def _set_BreakWhenHit(self, BreakWhenHit: hints.Incomplete) -> hints.Hresult:
        ...
    BreakWhenHit = hints.normal_property(_get_BreakWhenHit, _set_BreakWhenHit)

    def _get_Message(self) -> hints.Incomplete:
        ...

    def _set_Message(self, Message: hints.Incomplete) -> hints.Hresult:
        ...
    Message = hints.normal_property(_get_Message, _set_Message)

    def _get_Macro(self) -> hints.Incomplete:
        ...

    def _set_Macro(self, Macro: hints.Incomplete) -> hints.Hresult:
        ...
    Macro = hints.normal_property(_get_Macro, _set_Macro)

    def _get_FilterBy(self) -> hints.Incomplete:
        ...

    def _set_FilterBy(self, FilterBy: hints.Incomplete) -> hints.Hresult:
        ...
    FilterBy = hints.normal_property(_get_FilterBy, _set_FilterBy)
vsContextGuidDebugging = '{ADFC4E61-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidSolutionOrProjectUpgrading = '{EF4F870B-7B85-4F29-9D15-CE1ABFBE733B}'

class ToolBoxTab2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.ToolBoxTab):
    """An individual tab on the tool box."""
    _case_insensitive_ = True
    _iid_ = GUID('{A64715CB-85D7-41C3-8E71-2302D4EEBC34}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_UniqueID(self) -> hints.Incomplete:
        ...

    def _set_UniqueID(self, pbstrID: hints.Incomplete) -> hints.Hresult:
        ...
    UniqueID = hints.normal_property(_get_UniqueID, _set_UniqueID)

class IVsProfferCommands2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.IVsProfferCommands):
    _case_insensitive_ = True
    _iid_ = GUID('{C508B13C-06C5-40C7-B405-D327D4F8E268}')
    _idlflags_ = ['hidden', 'restricted']

    def AddNamedCommand2(self, pguidPackage: hints.Incomplete, pguidCmdGroup: hints.Incomplete, pszCmdNameCanonical: hints.Incomplete, pszCmdNameLocalized: hints.Incomplete, pszBtnText: hints.Incomplete, pszCmdTooltip: hints.Incomplete, pszSatelliteDLL: hints.Incomplete, dwBitmapResourceId: hints.Incomplete, dwBitmapImageIndex: hints.Incomplete, dwCmdFlagsDefault: hints.Incomplete, cUIContexts: hints.Incomplete, rgguidUIContexts: hints.Incomplete, dwUIElementType: hints.Incomplete) -> hints.Incomplete:
        ...
vsContextGuidDataSourceWindowSupported = '{95C314C4-660B-4627-9F82-1BAF1C764BBF}'
vsContextGuidUIHierarchyDragging = '{B706F393-2E5B-49E7-9E2E-B1825F639B63}'
vsContextGuidDataSourceWindowAutoVisible = '{2E78870D-AC7C-4460-A4A1-3FE37D00EF81}'
vsContextGuidHelpContents = '{4A791147-19E4-11D3-B86B-00C04F79F802}'
vsContextGuidCallBrowser = '{5415EA3A-D813-4948-B51E-562082CE0887}'

class SolutionConfiguration2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.SolutionConfiguration):
    """Object defining a set of which projects and it's configuration should be built."""
    _case_insensitive_ = True
    _iid_ = GUID('{1099AAA6-4169-430D-9F57-0B4C76624B3B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_PlatformName(self) -> hints.Incomplete:
        ...
    PlatformName = hints.normal_property(_get_PlatformName)
vsContextGuidCodeDefinition = '{588470CC-84F8-4A57-9AC4-86BCA0625FF4}'

class TextPane2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.TextPane):
    """Object representing a view on a text document."""
    _case_insensitive_ = True
    _iid_ = GUID('{ACE19C7B-A0AC-4089-94FD-749CF4380E1F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IncrementalSearch(self) -> 'IncrementalSearch':
        ...
    IncrementalSearch = hints.normal_property(_get_IncrementalSearch)

class IncrementalSearch(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object for controlling incremental search within a text editor."""
    _case_insensitive_ = True
    _iid_ = GUID('{C5BEE6D8-ED45-4317-96BF-97EB88EA3A07}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def StartForward(self) -> hints.Hresult:
        ...

    def StartBackward(self) -> hints.Hresult:
        ...

    def _get_IncrementalSearchModeOn(self) -> hints.Incomplete:
        ...
    IncrementalSearchModeOn = hints.normal_property(_get_IncrementalSearchModeOn)

    def SearchWithLastPattern(self) -> hints.Incomplete:
        ...

    def _get_Pattern(self) -> hints.Incomplete:
        ...
    Pattern = hints.normal_property(_get_Pattern)

    def AppendCharAndSearch(self, Character: hints.Incomplete) -> hints.Incomplete:
        ...

    def DeleteCharAndBackup(self) -> hints.Incomplete:
        ...

    def Exit(self) -> hints.Hresult:
        ...

    def SearchForward(self) -> hints.Incomplete:
        ...

    def SearchBackward(self) -> hints.Incomplete:
        ...

class Library(object):
    """Microsoft Development Environment 8.0"""
    name = 'EnvDTE80'
    _reg_typelib_ = ('{1A31287A-4D7D-413E-8E32-3B374931BD89}', 8, 0)

class CodeModel2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeModel):
    """An object allowing access to programmatic constructs in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{99B9CD0E-6C89-4BC4-BBA2-FFD3529D3ACB}')
    _idlflags_ = ['dual', 'oleautomation']

    def Synchronize(self) -> hints.Hresult:
        ...

    def DotNetNameFromLanguageSpecific(self, LanguageName: hints.Incomplete) -> hints.Incomplete:
        ...

    def LanguageSpecificNameFromDotNet(self, DotNETName: hints.Incomplete) -> hints.Incomplete:
        ...

    def ElementFromID(self, ID: hints.Incomplete) -> hints.Incomplete:
        ...
vsContextGuidWindowsFormsDesigner = '{BA09E2AF-9DF2-4068-B2F0-4C7E5CC19E2F}'

class CodeProperty2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.CodeProperty):
    """An object defining a property construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{33770C02-21B7-4224-A577-6877BDBA60EA}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Parameters(self) -> hints.Incomplete:
        ...
    Parameters = hints.normal_property(_get_Parameters)

    def AddParameter(self, Name: hints.Incomplete, Type: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_IsGeneric(self) -> hints.Incomplete:
        ...
    IsGeneric = hints.normal_property(_get_IsGeneric)

    def _get_OverrideKind(self) -> hints.Incomplete:
        ...

    def _set_OverrideKind(self, Kind: hints.Incomplete) -> hints.Hresult:
        ...
    OverrideKind = hints.normal_property(_get_OverrideKind, _set_OverrideKind)

    def _get_IsShared(self) -> hints.Incomplete:
        ...

    def _set_IsShared(self, pIsShared: hints.Incomplete) -> hints.Hresult:
        ...
    IsShared = hints.normal_property(_get_IsShared, _set_IsShared)

    def _get_IsDefault(self) -> hints.Incomplete:
        ...

    def _set_IsDefault(self, pIsDefault: hints.Incomplete) -> hints.Hresult:
        ...
    IsDefault = hints.normal_property(_get_IsDefault, _set_IsDefault)

    def _get_Parent2(self) -> hints.Incomplete:
        ...
    Parent2 = hints.normal_property(_get_Parent2)

    def RemoveParameter(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ReadWrite(self) -> hints.Incomplete:
        ...
    ReadWrite = hints.normal_property(_get_ReadWrite)

class FileCodeModel2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.FileCodeModel):
    """An object allowing access to programmatic constructs in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{A65964DF-3A07-45EB-882A-DD04602016B9}')
    _idlflags_ = ['dual', 'oleautomation']

    def Synchronize(self) -> hints.Hresult:
        ...

    def _get_ParseStatus(self) -> hints.Incomplete:
        ...
    ParseStatus = hints.normal_property(_get_ParseStatus)

    def AddImport(self, Name: hints.Incomplete, Position: hints.Incomplete=..., Alias: hints.Incomplete=...) -> 'CodeImport':
        ...

    def BeginBatch(self) -> hints.Hresult:
        ...

    def EndBatch(self) -> hints.Hresult:
        ...

    def _get_IsBatchOpen(self) -> hints.Incomplete:
        ...
    IsBatchOpen = hints.normal_property(_get_IsBatchOpen)

    def ElementFromID(self, ID: hints.Incomplete) -> hints.Incomplete:
        ...
vsContextGuidLocals = '{4A18F9D0-B838-11D0-93EB-00A0C90F2734}'
vsContextGuidWatch = '{90243340-BD7A-11D0-93EF-00A0C90F2734}'

class Windows2(_80CC9F66_E7D8_4DDD_85B6_D9E6CD0E93E2_0_8_0.Windows):
    """Represents window(s) in the development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{31EFB5B1-C655-4ADA-BB52-3ED87FB2A4AE}')
    _idlflags_ = ['dual', 'oleautomation']

    def CreateToolWindow2(self, Addin: hints.Incomplete, Assembly: hints.Incomplete, Class: hints.Incomplete, Caption: hints.Incomplete, GuidPosition: hints.Incomplete, ControlObject: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

class _TextDocumentKeyPressEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{D7EADE3F-BD19-4422-9C4C-85A02535437C}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_TextDocumentKeyPressEvents(self, TextDocument: hints.Incomplete) -> hints.Incomplete:
        ...
    TextDocumentKeyPressEvents = hints.named_property('TextDocumentKeyPressEvents', _get_TextDocumentKeyPressEvents)
vsContextGuidSolutionHasMultipleProjects = '{93694FA0-0397-11D1-9F4E-00A0C911004F}'
vsContextGuidProperties = '{EEFA5220-E298-11D0-8F78-00A0C9110057}'
__all__ = ['vsContextGuidProperties', 'vsContextGuidToolbox', 'vsThemeColorFileTabGradientLight', 'SolutionConfiguration2', 'vsCMParameterKindParamArray', 'vsCMChangeKindRename', 'vsContextGuidEmptySolution', 'vsCMElementUnknown', 'vsContextGuidFullScreenMode', 'dbgExpressionEvaluationStateStop', 'vsThemeColorToolWindowBackground', '_DebuggerProcessEventsRoot', 'dbgEventReason2ContextSwitch', 'vsBuildErrorLevelHigh', 'vsThemeColorSmartTagHoverText', 'IncrementalSearch', 'vsThemeColorHelpHowDoITaskLink', 'vsWindowKindErrorList', 'dbgEventReason2LaunchProgram', 'vsContextGuidToolboxInitialized', 'vsThemeColorToolboxBackground', 'vsThemeColorFormSmartTagObjecttagFill', 'vsContextGuidTextEditor', 'vsIncrementalSearchResultFailed', 'vsThemeColorProjectDesignerBorderOutside', '_dispDebuggerExpressionEvaluationEvents', 'vsContextGuidLocals', 'vsThemeColorAccentPale', 'vsContextGuidNoSolution', 'vsContextGuidApplicationBrowser', 'vsCMPropertyKindReadOnly', 'vsCMChangeKindSignatureChange', 'vsThemeColorTitlebarActiveText', 'vsWindowKindCommunityWindow', 'vsCMParameterKindNone', 'Events2', 'vsContextGuidHTMLSourceView', 'vsThemeColorDebuggerDatatipInactiveBackground', '_PublishEvents', 'dbgExpressionEvaluationStateStart', 'vsCMInheritanceKindAbstract', 'vsThemeColorFormSmartTagActiontagFill', 'vsContextGuidDesignMode', 'vsThemeColorToolWindowTabBorder', 'Solution2', 'DTE2', 'vsCommandStylePict', 'CodeFunction2', 'vsCMOverrideKindAbstract', 'vsThemeColorToolWindowTabSelectedtext', 'vsCMDataTypeKindMain', 'vsIncrementalSearchResultPassedEOB', 'vsCMConstKind', 'vsThemeColorPanelHyperlinkPressed', 'CodeStruct2', 'IInternalExtenderProvider', 'vsWindowKindBookmarks', 'vsThemeColorPanelText', 'vsContextGuidSolutionHasSingleProject', 'Commands2', 'vsThemeColorPanelTitlebar', 'vsThemeColorProjectDesignerTabSepBottomGradientBegin', 'vsContextGuidXMLTextEditor', 'vsThemeColorCommandbarHoveroverSelectedicon', 'vsFindOptionsWaitForFindToComplete', 'vsCMChangeKind', 'vsThemeColorPanelHoveroverCloseBorder', 'vsIncrementalSearchResult', 'dbgExpressionEvaluationState', 'vsCMChangeKindBaseChange', 'Windows2', 'LifetimeInformation', 'ErrorItem', 'vsContextGuidHelpContents', '_dispTextDocumentKeyPressEvents', 'vsCMInheritanceKind', 'vsSourceControlCheckOutOptionLocalVersion', 'vsThemeColorControlEditHintText', 'vsThemeColorSnaplines', 'TextDocumentKeyPressEvents', 'vsThemeColorDebuggerDatatipActiveBorder', 'vsThemeColorPanelGradientDark', 'vsCMFunctionRaiseEvent', 'vsThemeColorToolboxHeadingBegin', 'vsWindowKindHelpSearch', 'vsSourceControlCheckOutOptions', 'vsThemeColorSmartTagHoverFill', 'vsContextGuidSchema', 'dbgEventReason2EndProgram', 'vsWindowKindHelpContents', 'vsThemeColorSmartTagFill', 'vsThemeColorCommandbarHoveroverSelected', 'Breakpoint2', 'vsThemeColorDesignerSelectionDots', 'vsCMParameterKindOut', 'vsThemeColorProjectDesignerBackgroundGradientEnd', 'vsThemeColorToolboxGradientLight', 'vsCommandStyleComboCaseSensitive', 'vsCMParameterKindRef', 'vsThemeColorAccentLight', 'vsProjectKindSolutionFolder', 'vsContextGuidCodeDefinition', 'vsThemeColorCommandbarGradientBegin', 'vsThemeColorDebuggerDatatipActiveBackground', 'Find2', 'vsThemeColorPanelHoveroverCloseFill', '_dispWindowVisibilityEvents', 'vsCMPropertyKind', 'vsCMTypeRefSByte', 'vsThemeColorToolWindowBorder', 'vsThemeColorEnvironmentBackgroundGradientEnd', 'vsContextGuidWatch', 'vsThemeColorGridLine', 'vsThemeColorFileTabBorder', 'CodeElement2', 'ToolBoxTab2', 'vsContextGuidHelpSearch', 'vsContextGuidFindReplace', 'vsContextGuidCodeWindow', 'vsThemeColorHelpSearchBackground', 'vsThemeColorControlOutline', 'vsContextGuidKindStartPage', 'vsContextGuidResourceView', 'vsThemeColorHelpHowDoIPaneText', 'CodeModelEvents', 'vsThemeColorCommandbarTextInactive', 'vsThemeColorHelpSearchResultLinkUnselected', 'vsThemeColorDebuggerDatatipInactiveSeparator', 'vsIncrementalSearchResultFound', 'vsContextGuidSolutionExistsAndNotBuildingAndNotDebugging', 'vsContextGuidLinkedWindowFrame', 'vsThemeColorHelpSearchProviderText', 'vsCMTypeRefUnsignedChar', 'vsCMDataTypeKindBlueprint', 'vsThemeColorScreentipBorder', 'vsContextGuidSolutionExplorer', 'vsThemeColorDebuggerDatatipActiveSeparator', 'vsThemeColorProjectDesignerTabSelectedBorder', 'vsCMTypeRefUnsignedLong', 'vsCMParameterKind', 'vsContextGuidOutput', 'vsThemeColors', 'vsContextGuidHTMLDesignView', 'vsCMChangeKindArgumentChange', 'vsCMConstKindNone', 'vsThemeColorControlLinkTextHover', 'vsThemeColorHelpSearchFitlerBorder', 'vsCMOverrideKindNew', 'vsThemeColorCommandbarTextHover', 'vsThemeColorDebuggerDatatipActiveText', 'vsThemeColorHelpSearchGradientBegin', 'CodeTypeRef2', 'CodeDelegate2', 'vsSourceControlCheckOutOptionLatestVersion', 'vsThemeColorProjectDesignerTabSelectedBackground', 'vsCommandControlTypeMRUButton', 'SourceControl2', 'vsThemeColorFileTabChannelBackground', 'vsCMChangeKindTypeRefChange', 'vsCMOverrideKindVirtual', 'vsContextGuidSolutionExists', 'vsContextGuidClassView', 'vsThemeColorCommandbarGradientEnd', 'vsThemeColorFileTabText', 'vsCMClassKindBlueprint', 'vsThemeColorPanelBorder', 'vsBuildErrorLevelLow', 'vsContextGuidDebugging', 'IVsExtensibility2', 'vsThemeColorScreentipText', 'vsThemeColorTitlebarActiveGradientEnd', 'vsThemeColorCommandbarShadow', 'CodeAttributeArgument', 'EditPoint2', 'vsWindowKindDeviceExplorer', 'vsCMTypeRefReference', 'vsContextGuidCSSTextEditor', 'vsCMParameterKindOptional', 'TaskItems2', 'vsThemeColorAccentBorder', 'vsWindowKindCodeDefinition', 'vsThemeColorTitlebarActive', 'vsThemeColorEnvironmentBackground', 'vsThemeColorHelpSearchGradientEnd', 'CodeEvent', 'vsContextGuidSolutionBuilding', 'WindowVisibilityEventsRoot', 'vsThemeColorHelpHowDoITaskText', 'vsThemeColorPanelSeparator', 'vsThemeColorProjectDesignerTabSelectedHighlight1', 'vsThemeColorHelpSearchResultSelectedBackground', 'SourceControlBindings', 'vsThemeColorHelpSearchText', 'vsPublishState', 'vsFindOptions2', 'vsThemeColorHelpSearchNavigationEnabled', 'vsThemeColorToolboxDivider', 'dbgEventReason2ExceptionNotHandled', 'vsContextGuidCallBrowser', 'vsThemeColorCommandbarDraghandle', '_TextDocumentKeyPressEvents', 'vsThemeColorDebuggerDatatipActiveHighlightText', 'vsCMConstKindReadOnly', 'vsThemeColorDebuggerDatatipActiveHighlight', 'Engines', 'Transport', 'vsThemeColorDebuggerDatatipInactiveText', 'vsCMDataTypeKindModule', 'typelib_path', 'vsCommandControlTypeMRUCombo', 'CodeParameter2', '_WindowVisibilityEvents', 'vsCMTypeRefUnsignedInt', 'vsThemeColorHelpSearchResultLinkSelected', 'vsThemeColorToolboxIconShadow', 'vsThemeColorDebuggerDatatipInactiveBorder', 'vsThemeColorToolWindowTabText', 'TextPane2', 'vsCMPropertyKindReadWrite', 'dbgEventReason2None', 'vsCMPropertyKindWriteOnly', 'vsThemeColorHelpSearchFitlerBackground', 'vsContextGuidFindSymbol', 'vsThemeColorPanelTitlebarUnselected', 'ErrorList', 'PublishEvents', 'vsCMClassKindModule', 'vsThemeColorProjectDesignerBorderInside', 'vsCommandControlTypeDropDownCombo', 'vsThemeColorHelpSearchNavigationDisabled', 'CodeClass2', 'vsContextGuidMainWindow', 'vsContextGuidHelpIndex', 'vsCMParameterKindIn', 'vsThemeColorWizardOrientationPanelBackground', 'SolutionBuild2', 'CodeVariable2', 'vsThemeColorSmartTagHoverBorder', 'vsThemeColorToolboxHeadingEnd', 'vsThemeColorCommandbarTextActive', 'vsCommandControlType', 'vsPublishStateInProgress', 'vsContextGuidDataSourceWindowAutoVisible', 'vsThemeColorPanelHyperlink', 'vsContextGuidTaskList', 'dbgEventReason2Breakpoint', 'vsContextGuidWebBrowser', 'vsThemeColorControlLinkText', 'vsThemeColorProjectDesignerTabSelectedInsideborder', 'vsThemeColorSidebarText', 'dbgEventReason2UnwindFromException', 'vsContextGuidFindResults1', 'vsThemeColorToolWindowTabGradientEnd', 'dbgEventReason2ExceptionThrown', 'vsWindowKindFavorites', 'vsThemeColorToolboxIconHighlight', 'vsContextGuidFavorites', 'vsThemeColorCommandbarBorder', 'vsThemeColorHelpHowDoIPaneBackground', 'vsContextGuidCommandWindow', 'vsThemeColorControlEditRequiredHintText', 'vsThemeColorProjectDesignerTabSepTopGradientBegin', 'vsBuildErrorLevelMedium', 'WindowVisibilityEvents', 'vsThemeColorSmartTagText', 'vsThemeColorSidebarGradientlight', 'vsContextGuidWindowsFormsDesigner', 'vsCMFunctionRemoveHandler', 'vsContextGuidServerExplorer', 'vsThemeColorPanelGradientLight', 'vsThemeColorSidebarBackground', 'IVsProfferCommands2', 'vsCMFunction2', 'vsContextGuidCallStack', 'vsThemeColorProjectDesignerTabSepBottomGradientEnd', 'dbgEventReason2Step', 'vsThemeColorCommandbarSelected', 'vsThemeColorDebuggerDatatipInactiveHighlightText', 'vsThemeColorProjectDesignerTabSepTopGradientEnd', 'vsCMTypeRef2', 'CodeModel2', 'vsContextGuidErrorList', 'vsContextGuidFindResults2', 'ToolBoxItem2', 'vsThemeColorTasklistGridlines', 'dbgEventReason2Go', 'vsThemeColorHelpHowDoIPaneLink', 'CodeAttribute2', 'Window2', 'vsThemeColorTitlebarInactiveGradientBegin', 'vsCMOverrideKind', 'vsContextGuidBookmarks', 'vsThemeColorToolboxHeadingAccent', 'vsThemeColorGridHeadingText', 'vsThemeColorProjectDesignerContentsBackground', 'vsIncrementalSearchResultPassedStart', 'vsWindowKindImmediate', 'vsThemeColorHelpSearchBorder', 'vsContextGuidSolutionHasMultipleProjects', 'dbgMinidumpFull', '_dispDebuggerProcessEvents', 'vsCMOverrideKindOverride', 'vsThemeColorFileTabGradientDark', 'vsThemeColorTitlebarInactiveText', 'vsContextGuidFrames', 'vsCMOverrideKindNone', 'vsContextGuidCommunityWindow', 'vsCMParseStatusComplete', 'vsThemeColorPanelSubGroupSeparator', 'vsCMTypeRefMCBoxedReference', 'vsThemeColorFormSmartTagActiontagBorder', 'vsContextGuidDeviceExplorer', 'vsThemeColorFileTabSelectedBackground', 'vsCMLanguageJSharp', 'vsThemeColorToolboxGradientDark', 'vsThemeColorWizardOrientationPanelText', 'vsContextGuidDataSourceWindowSupported', 'vsContextGuidHTMLCodeView', 'vsThemeColorSnaplinesTextBaseline', 'vsWindowKindCallBrowser', 'vsCMDataTypeKindPartial', 'vsThemeColorAccentMedium', 'vsThemeColorHelpSearchPanelRules', 'vsThemeColorSmartTagBorder', 'vsCommandStyleComboNoAutoComplete', 'vsThemeColorScreentipBackground', 'vsCMInheritanceKindNone', 'CodeProperty2', 'Debugger2', 'Engine', 'vsContextGuidObjectBrowser', 'vsContextGuidNotBuildingAndNotDebugging', 'vsBuildErrorLevel', 'DebuggerExpressionEvaluationEvents', 'dbgEventReason2StopDebugging', 'vsWindowKindApplicationBrowser', 'vsPublishStateNotStarted', 'vsThemeColorDesignerTray', 'dbgEventReason2UserBreak', 'vsThemeColorHelpHowDoIPaneBorder', 'vsContextGuidFindSymbolResults', 'vsThemeColorProjectDesignerTabBackgroundGradientEnd', 'vsThemeColorControlLinkTextPressed', 'vsThemeColorTitlebarInactiveGradientEnd', '_CodeModelEvents', 'vsContextGuidMacroExplorer', 'vsContextGuidDocumentOutline', '_DebuggerProcessEvents', 'vsThemeColorDesignerBackground', 'vsCommandControlTypeButton', 'dbgProcessStateStop', 'FileCodeModel2', '_TextDocumentKeyPressEventsRoot', 'vsCMConstKindConst', 'Library', 'vsCMOverrideKindSealed', 'vsThemeColorAccentDark', 'Transports', 'ErrorItems', '_dispPublishEvents', 'vsContextGuidUIHierarchyDragging', 'vsCMClassKind', 'vsCMInheritanceKindSealed', 'vsThemeColorCommandbarDraghandleShadow', 'vsThemeColorHelpHowDoITaskBackground', 'vsContextGuidSolutionOrProjectUpgrading', 'dbgEventReason2Evaluation', 'vsPublishStateDone', 'dbgEventReason2', 'vsCMTypeRefUnsignedShort', 'dbgMinidumpOption', 'vsContextGuidData', 'vsCMElement2', 'SolutionFolder', 'dbgProcessStateRun', 'vsCommandStyleText', 'vsCMDataTypeKind', 'vsThemeColorFileTabSelectedText', 'vsCMClassKindMainClass', 'vsCMChangeKindUnknown', 'vsThemeColorProjectDesignerTabSelectedHighlight2', 'vsContextGuidAutoLocals', 'CodeInterface2', 'vsThemeColorProjectDesignerTabBackgroundGradientBegin', 'vsThemeColorDesignerWatermark', 'vsContextGuidDynamicHelp', 'vsThemeColorHelpSearchProviderBackground', 'vsThemeColorProjectDesignerBackgroundGradientBegin', 'vsCMInheritanceKindNew', 'vsCommandStyle', 'vsWindowKindKindStartPage', '_DebuggerExpressionEvaluationEvents', 'ToolWindows', 'dbgEventReason2DetachProgram', 'vsThemeColorEnvironmentBackgroundGradientBegin', 'vsThemeColorGridHeadingBackground', 'vsCMFunctionAddHandler', 'vsThemeColorCommandbarHover', 'Process2', 'dbgMinidumpNormal', 'vsThemeColorFormSmartTagObjecttagBorder', 'vsThemeColorTitlebarInactive', 'vsCMClassKindPartialClass', 'vsWindowKindHelpIndex', 'DebuggerProcessEvents', 'vsThemeColorToolWindowTabSelectedtab', 'vsCMParseStatus', 'vsContextGuidThread', 'vsThemeColorHelpSearchResultSelectedText', 'vsThemeColorSidebarGradientdark', 'vsCMParseStatusError', '_DebuggerExpressionEvaluationEventsRoot', 'vsThemeColorTitlebarActiveGradientBegin', 'vsContextGuidHTMLSourceEditor', 'CodeImport', 'vsThemeColorPanelTitlebarText', '_dispCodeModelEvents', 'vsThemeColorCommandbarGradientMiddle', 'vsThemeColorCommandbarTextSelected', 'vsCommandStylePictAndText', 'vsCMElementAttributeArgument', 'vsThemeColorPanelHyperlinkHover', 'dbgProcessState', 'vsThemeColorControlEditRequiredBackground', 'vsThemeColorFileTabSelectedBorder', 'dbgEventReason2AttachProgram', '_CodeModelEventsRoot', 'vsThemeColorToolWindowTabGradientBegin', 'vsThemeColorHelpSearchProviderIcon', 'vsThemeColorDebuggerDatatipInactiveHighlight']
