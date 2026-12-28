from ctypes import *
from comtypes.gen import _00020430_0000_0000_C000_000000000046_0_2_0 as _00020430_0000_0000_C000_000000000046_0_2_0
from comtypes import _check_version as _check_version, BSTR as BSTR, CoClass as CoClass, COMMETHOD as COMMETHOD, dispid as dispid, DISPMETHOD as DISPMETHOD, GUID as GUID, helpstring as helpstring, IUnknown as IUnknown
from ctypes import HRESULT as HRESULT
from comtypes.automation import _midlSAFEARRAY as _midlSAFEARRAY, IDispatch as IDispatch, VARIANT as VARIANT
from ctypes.wintypes import VARIANT_BOOL as VARIANT_BOOL
from comtypes.typeinfo import ULONG_PTR as ULONG_PTR
from typing import TYPE_CHECKING as TYPE_CHECKING
from comtypes import hints as hints
_lcid = 0
typelib_path = 'C:\\Program Files (x86)\\Common Files\\Microsoft Shared\\MSEnv\\dte80a.olb'
WSTRING = c_wchar_p
LONG_PTR = c_int
dbgBreakpointTypePending = 1
dbgBreakpointTypeBound = 2
dbgBreakpointType = c_int
vsCMElementOther = 0
vsCMElementClass = 1
vsCMElementFunction = 2
vsCMElementVariable = 3
vsCMElementProperty = 4
vsCMElementNamespace = 5
vsCMElementParameter = 6
vsCMElementAttribute = 7
vsCMElementInterface = 8
vsCMElementDelegate = 9
vsCMElementEnum = 10
vsCMElementStruct = 11
vsCMElementUnion = 12
vsCMElementLocalDeclStmt = 13
vsCMElementFunctionInvokeStmt = 14
vsCMElementPropertySetStmt = 15
vsCMElementAssignmentStmt = 16
vsCMElementInheritsStmt = 17
vsCMElementImplementsStmt = 18
vsCMElementOptionStmt = 19
vsCMElementVBAttributeStmt = 20
vsCMElementVBAttributeGroup = 21
vsCMElementEventsDeclaration = 22
vsCMElementUDTDecl = 23
vsCMElementDeclareDecl = 24
vsCMElementDefineStmt = 25
vsCMElementTypeDef = 26
vsCMElementIncludeStmt = 27
vsCMElementUsingStmt = 28
vsCMElementMacro = 29
vsCMElementMap = 30
vsCMElementIDLImport = 31
vsCMElementIDLImportLib = 32
vsCMElementIDLCoClass = 33
vsCMElementIDLLibrary = 34
vsCMElementImportStmt = 35
vsCMElementMapEntry = 36
vsCMElementVCBase = 37
vsCMElementEvent = 38
vsCMElementModule = 39
vsCMElement = c_int
vsCMInfoLocationProject = 1
vsCMInfoLocationExternal = 2
vsCMInfoLocationNone = 4
vsCMInfoLocationVirtual = 8
vsCMInfoLocation = c_int
vsCMPartName = 1
vsCMPartAttributes = 2
vsCMPartHeader = 4
vsCMPartWhole = 8
vsCMPartBody = 16
vsCMPartNavigate = 32
vsCMPartAttributesWithDelimiter = 68
vsCMPartBodyWithDelimiter = 80
vsCMPartHeaderWithAttributes = 6
vsCMPartWholeWithAttributes = 10
vsCMPart = c_int
vsCMAccessPublic = 1
vsCMAccessPrivate = 2
vsCMAccessProject = 4
vsCMAccessProtected = 8
vsCMAccessDefault = 32
vsCMAccessAssemblyOrFamily = 64
vsCMAccessWithEvents = 128
vsCMAccessProjectOrProtected = 12
vsCMAccess = c_int
dbgBreakpointLocationTypeNone = 1
dbgBreakpointLocationTypeFunction = 2
dbgBreakpointLocationTypeFile = 3
dbgBreakpointLocationTypeData = 4
dbgBreakpointLocationTypeAddress = 5
dbgBreakpointLocationType = c_int
dbgBreakpointConditionTypeWhenTrue = 1
dbgBreakpointConditionTypeWhenChanged = 2
dbgBreakpointConditionType = c_int
dbgHitCountTypeNone = 1
dbgHitCountTypeEqual = 2
dbgHitCountTypeGreaterOrEqual = 3
dbgHitCountTypeMultiple = 4
dbgHitCountType = c_int
vsPaneShowCentered = 0
vsPaneShowTop = 1
vsPaneShowAsIs = 2
vsPaneShowHow = c_int
vsSaveChangesYes = 1
vsSaveChangesNo = 2
vsSaveChangesPrompt = 3
vsSaveChanges = c_int
vsCMFunctionOther = 0
vsCMFunctionConstructor = 1
vsCMFunctionPropertyGet = 2
vsCMFunctionPropertyLet = 4
vsCMFunctionPropertySet = 8
vsCMFunctionPutRef = 16
vsCMFunctionPropertyAssign = 32
vsCMFunctionSub = 64
vsCMFunctionFunction = 128
vsCMFunctionTopLevel = 256
vsCMFunctionDestructor = 512
vsCMFunctionOperator = 1024
vsCMFunctionVirtual = 2048
vsCMFunctionPure = 4096
vsCMFunctionConstant = 8192
vsCMFunctionShared = 16384
vsCMFunctionInline = 32768
vsCMFunctionComMethod = 65536
vsCMFunction = c_int
dbgDesignMode = 1
dbgBreakMode = 2
dbgRunMode = 3
dbgDebugMode = c_int
vsIDEModeDesign = 1
vsIDEModeDebug = 2
vsIDEMode = c_int
vsWhitespaceOptionsHorizontal = 0
vsWhitespaceOptionsVertical = 1
vsWhitespaceOptions = c_int
vsStartOfLineOptionsFirstColumn = 0
vsStartOfLineOptionsFirstText = 1
vsStartOfLineOptions = c_int
vsDisplayMDI = 1
vsDisplayMDITabs = 2
vsDisplay = c_int
vsContextAttributeFilter = 1
vsContextAttributeLookup = 2
vsContextAttributeLookupF1 = 3
vsContextAttributeType = c_int
vsFindActionFind = 1
vsFindActionFindAll = 2
vsFindActionReplace = 3
vsFindActionReplaceAll = 4
vsFindActionBookmarkAll = 5
vsFindAction = c_int
vsFindPatternSyntaxLiteral = 0
vsFindPatternSyntaxRegExpr = 1
vsFindPatternSyntaxWildcards = 2
vsFindPatternSyntax = c_int
vsFindTargetCurrentDocument = 1
vsFindTargetCurrentDocumentSelection = 2
vsFindTargetCurrentDocumentFunction = 3
vsFindTargetOpenDocuments = 4
vsFindTargetCurrentProject = 5
vsFindTargetSolution = 6
vsFindTargetFiles = 7
vsFindTarget = c_int
vsFindResultsNone = 0
vsFindResults1 = 1
vsFindResults2 = 2
vsFindResultsLocation = c_int
vsFindResultNotFound = 0
vsFindResultFound = 1
vsFindResultReplaceAndNotFound = 2
vsFindResultReplaceAndFound = 3
vsFindResultReplaced = 4
vsFindResultPending = 5
vsFindResultError = 6
vsFindResult = c_int
vsCMTypeRefOther = 0
vsCMTypeRefCodeType = 1
vsCMTypeRefArray = 2
vsCMTypeRefVoid = 3
vsCMTypeRefPointer = 4
vsCMTypeRefString = 5
vsCMTypeRefObject = 6
vsCMTypeRefByte = 7
vsCMTypeRefChar = 8
vsCMTypeRefShort = 9
vsCMTypeRefInt = 10
vsCMTypeRefLong = 11
vsCMTypeRefFloat = 12
vsCMTypeRefDouble = 13
vsCMTypeRefDecimal = 14
vsCMTypeRefBool = 15
vsCMTypeRefVariant = 16
vsCMTypeRef = c_int
vsIndentStyleNone = 0
vsIndentStyleDefault = 1
vsIndentStyleSmart = 2
_vsIndentStyle = c_int
vsConfigurationTypeProject = 1
vsConfigurationTypeProjectItem = 2
vsConfigurationType = c_int
vsStartUpShowHomePage = 0
vsStartUpLoadLastSolution = 1
vsStartUpOpenProjectDialog = 2
vsStartUpNewProjectDialog = 3
vsStartUpEmptyEnvironment = 4
vsStartUp = c_int
RESULT_Success = -1
RESULT_Failure = 0
RESULT_Cancel = 1
VSEXECRESULT = c_int
vsBuildStateNotStarted = 1
vsBuildStateInProgress = 2
vsBuildStateDone = 3
vsBuildState = c_int
vsBrowserViewSourceSource = 1
vsBrowserViewSourceDesign = 2
vsBrowserViewSourceExternal = 3
vsBrowserViewSource = c_int
vsCaseOptionsLowercase = 1
vsCaseOptionsUppercase = 2
vsCaseOptionsCapitalize = 3
vsCaseOptions = c_int
vsSelectionModeStream = 0
vsSelectionModeBox = 1
vsSelectionMode = c_int
vsTaskPriorityLow = 1
vsTaskPriorityMedium = 2
vsTaskPriorityHigh = 3
vsTaskPriority = c_int
dbgEventReasonNone = 1
dbgEventReasonGo = 2
dbgEventReasonAttachProgram = 3
dbgEventReasonDetachProgram = 4
dbgEventReasonLaunchProgram = 5
dbgEventReasonEndProgram = 6
dbgEventReasonStopDebugging = 7
dbgEventReasonStep = 8
dbgEventReasonBreakpoint = 9
dbgEventReasonExceptionThrown = 10
dbgEventReasonExceptionNotHandled = 11
dbgEventReasonUserBreak = 12
dbgEventReasonContextSwitch = 13
dbgEventReason = c_int
dbgExecutionActionDefault = 1
dbgExecutionActionGo = 2
dbgExecutionActionStopDebugging = 3
dbgExecutionActionStepInto = 4
dbgExecutionActionStepOut = 5
dbgExecutionActionStepOver = 6
dbgExecutionActionRunToCursor = 7
dbgExecutionAction = c_int
dbgExceptionActionDefault = 1
dbgExceptionActionIgnore = 2
dbgExceptionActionBreak = 3
dbgExceptionActionContinue = 4
dbgExceptionAction = c_int
vsCommandBarTypePopup = 10
vsCommandBarTypeToolbar = 23
vsCommandBarTypeMenu = 24
vsCommandBarType = c_int
vsLinkedWindowTypeDocked = 0
vsLinkedWindowTypeVertical = 2
vsLinkedWindowTypeHorizontal = 3
vsLinkedWindowTypeTabbed = 1
vsLinkedWindowType = c_int
vsWindowStateNormal = 0
vsWindowStateMinimize = 1
vsWindowStateMaximize = 2
vsWindowState = c_int
vsWindowTypeCodeWindow = 0
vsWindowTypeDesigner = 1
vsWindowTypeBrowser = 2
vsWindowTypeWatch = 3
vsWindowTypeLocals = 4
vsWindowTypeImmediate = 5
vsWindowTypeSolutionExplorer = 6
vsWindowTypeProperties = 7
vsWindowTypeFind = 8
vsWindowTypeFindReplace = 9
vsWindowTypeToolbox = 10
vsWindowTypeLinkedWindowFrame = 11
vsWindowTypeMainWindow = 12
vsWindowTypePreview = 13
vsWindowTypeColorPalette = 14
vsWindowTypeToolWindow = 15
vsWindowTypeDocument = 16
vsWindowTypeOutput = 17
vsWindowTypeTaskList = 18
vsWindowTypeAutos = 19
vsWindowTypeCallStack = 20
vsWindowTypeThreads = 21
vsWindowTypeDocumentOutline = 22
vsWindowTypeRunningDocuments = 23
vsWindowType = c_int
vsFontCharSetANSI = 0
vsFontCharSetDefault = 1
vsFontCharSetSymbol = 2
vsFontCharSetShiftJIS = 128
vsFontCharSetHangeul = 129
vsFontCharSetGB2312 = 134
vsFontCharSetChineseBig5 = 136
vsFontCharSetOEM = 255
vsFontCharSetJohab = 130
vsFontCharSetHebrew = 177
vsFontCharSetArabic = 178
vsFontCharSetGreek = 161
vsFontCharSetTurkish = 162
vsFontCharSetVietnamese = 163
vsFontCharSetThai = 222
vsFontCharSetEastEurope = 238
vsFontCharSetRussian = 204
vsFontCharSetMac = 77
vsFontCharSetBaltic = 186
vsFontCharSet = c_int
vsBuildScopeSolution = 1
vsBuildScopeBatch = 2
vsBuildScopeProject = 3
vsBuildScope = c_int
vsBuildActionBuild = 1
vsBuildActionRebuildAll = 2
vsBuildActionClean = 3
vsBuildActionDeploy = 4
vsBuildAction = c_int
vsTaskListColumnPriority = 1
vsTaskListColumnGlyph = 2
vsTaskListColumnCheck = 4
vsTaskListColumnDescription = 8
vsTaskListColumnFile = 16
vsTaskListColumnLine = 32
vsTaskListColumn = c_int
vsNavigateOptionsDefault = 0
vsNavigateOptionsNewWindow = 1
vsNavigateOptions = c_int
vsPromptResultYes = 1
vsPromptResultNo = 2
vsPromptResultCancelled = 3
vsPromptResult = c_int
wizardResultSuccess = -1
wizardResultFailure = 0
wizardResultCancel = 1
wizardResultBackOut = 2
wizardResult = c_int
vsToolBoxItemFormatText = 1
vsToolBoxItemFormatHTML = 2
vsToolBoxItemFormatGUID = 4
vsToolBoxItemFormatDotNETComponent = 8
vsToolBoxItemFormat = c_int
vsContextAttributesGlobal = 1
vsContextAttributesWindow = 2
vsContextAttributesHighPriority = 3
vsContextAttributes = c_int
vsTaskIconNone = 0
vsTaskIconCompile = 1
vsTaskIconSquiggle = 2
vsTaskIconComment = 3
vsTaskIconShortcut = 4
vsTaskIconUser = 5
vsTaskIcon = c_int
vsFilterPropertiesNone = 0
vsFilterPropertiesAll = 1
vsFilterPropertiesSet = 2
vsFilterProperties = c_int
vsCMPrototypeFullname = 1
vsCMPrototypeNoName = 2
vsCMPrototypeClassName = 4
vsCMPrototypeParamTypes = 8
vsCMPrototypeParamNames = 16
vsCMPrototypeParamDefaultValues = 32
vsCMPrototypeUniqueSignature = 64
vsCMPrototypeType = 128
vsCMPrototypeInitExpression = 256
vsCMPrototype = c_int
vsUISelectionTypeSelect = 1
vsUISelectionTypeToggle = 2
vsUISelectionTypeExtend = 3
vsUISelectionTypeSetCaret = 4
vsUISelectionType = c_int
vsNavigateBrowserDefault = 0
vsNavigateBrowserHelp = 1
vsNavigateBrowserNewWindow = 2
vsNavigateBrowser = c_int
vsCommandDisabledFlagsEnabled = 0
vsCommandDisabledFlagsGrey = 16
vsCommandDisabledFlagsHidden = 32
vsCommandDisabledFlags = c_int
vsInitializeModeStartup = 0
vsInitializeModeReset = 1
vsInitializeMode = c_int
vsFindOptionsNone = 0
vsFindOptionsMatchWholeWord = 2
vsFindOptionsMatchCase = 4
vsFindOptionsRegularExpression = 8
vsFindOptionsBackwards = 128
vsFindOptionsFromStart = 256
vsFindOptionsMatchInHiddenText = 512
vsFindOptionsWildcards = 1024
vsFindOptionsSearchSubfolders = 4096
vsFindOptionsKeepModifiedDocumentsOpen = 8192
vsFindOptions = c_int
vsMovementOptionsMove = 0
vsMovementOptionsExtend = 1
vsMovementOptions = c_int
vsSmartFormatOptionsNone = 0
vsSmartFormatOptionsBlock = 1
vsSmartFormatOptionsSmart = 2
vsSmartFormatOptions = c_int
vsGoToLineOptionsLast = -1
vsGoToLineOptionsFirst = -2
vsGoToLineOptions = c_int
vsCommandStatusTextWantedNone = 0
vsCommandStatusTextWantedName = 1
vsCommandStatusTextWantedStatus = 2
vsCommandStatusTextWanted = c_int
vsInsertFlagsCollapseToEnd = 1
vsInsertFlagsCollapseToStart = 2
vsInsertFlagsContainNewText = 4
vsInsertFlagsInsertAtEnd = 8
vsInsertFlagsInsertAtStart = 16
vsInsertFlags = c_int
vsMoveToColumnLineFirst = 0
vsMoveToColumnLineLast = 1
vsMoveToColumnLine = c_int
vsEPReplaceTextKeepMarkers = 1
vsEPReplaceTextNormalizeNewlines = 2
vsEPReplaceTextTabsSpaces = 4
vsEPReplaceTextAutoformat = 8
vsEPReplaceTextOptions = c_int
vsCommandExecOptionDoDefault = 0
vsCommandExecOptionPromptUser = 1
vsCommandExecOptionDoPromptUser = 2
vsCommandExecOptionShowHelp = 3
vsCommandExecOption = c_int
vsCommandStatusUnsupported = 0
vsCommandStatusSupported = 1
vsCommandStatusEnabled = 2
vsCommandStatusLatched = 4
vsCommandStatusNinched = 8
vsCommandStatusInvisible = 16
vsCommandStatus = c_int
vsext_ws_Normal = 0
vsext_ws_Minimize = 1
vsext_ws_Maximize = 2
vsext_WindowState = c_int
vsext_fontcs_ANSI = 0
vsext_fontcs_DEFAULT = 1
vsext_fontcs_SYMBOL = 2
vsext_fontcs_SHIFTJIS = 128
vsext_fontcs_HANGEUL = 129
vsext_fontcs_GB2312 = 134
vsext_fontcs_CHINESEBIG5 = 136
vsext_fontcs_OEM = 255
vsext_fontcs_JOHAB = 130
vsext_fontcs_HEBREW = 177
vsext_fontcs_ARABIC = 178
vsext_fontcs_GREEK = 161
vsext_fontcs_TURKISH = 162
vsext_fontcs_VIETNAMESE = 163
vsext_fontcs_THAI = 222
vsext_fontcs_EASTEUROPE = 238
vsext_fontcs_RUSSIAN = 204
vsext_fontcs_MAC = 77
vsext_fontcs_BALTIC = 186
vsext_FontCharSet = c_int
vsext_dm_SDI = 0
vsext_dm_MDI = 1
vsext_DisplayMode = c_int
vsext_wt_CodeWindow = 0
vsext_wt_Designer = 1
vsext_wt_Browser = 2
vsext_wt_Watch = 3
vsext_wt_Locals = 4
vsext_wt_Immediate = 5
vsext_wt_ProjectWindow = 6
vsext_wt_PropertyWindow = 7
vsext_wt_Find = 8
vsext_wt_FindReplace = 9
vsext_wt_Toolbox = 10
vsext_wt_LinkedWindowFrame = 11
vsext_wt_MainWindow = 12
vsext_wt_Preview = 13
vsext_wt_ColorPalette = 14
vsext_wt_ToolWindow = 15
vsext_wt_Document = 16
vsext_wt_OutPutWindow = 17
vsext_wt_TaskList = 18
vsext_wt_Autos = 19
vsext_wt_CallStack = 20
vsext_wt_Threads = 21
vsext_wt_DocumentOutline = 22
vsext_wt_RunningDocuments = 23
vsext_WindowType = c_int
vsext_lwt_Docked = 0
vsext_lwt_Tabbed = 1
vsext_LinkedWindowType = c_int
vsext_su_EMPTY_ENVIRONMENT = 0
vsext_su_NEW_SOLUTION_DIALOG = 1
vsext_su_LOAD_LAST_SOLUTION = 2
vsext_StartUp = c_int
vsext_bld_SAVE_CHANGES = 0
vsext_bld_CONFIRM_SAVE = 1
vsext_bld_NO_SAVE = 2
vsext_Build = c_int
vsBuildKindSolution = 0
vsBuildKindProject = 1
vsBuildKindProjectItem = 2
vsBuildKind = c_int
dsMatchWord = 2
dsMatchCase = 4
dsMatchNoRegExp = 0
dsMatchRegExp = 8
dsMatchRegExpB = 16
dsMatchRegExpE = 32
dsMatchRegExpCur = 64
dsMatchForward = 0
dsMatchBackward = 128
dsMatchFromStart = 256
DsTextSearchOptions = c_int
dsSaveChangesYes = 1
dsSaveChangesNo = 2
dsSaveChangesPrompt = 3
DsSaveChanges = c_int
vsTextChangedMultiLine = 1
vsTextChangedSave = 2
vsTextChangedCaretMoved = 4
vsTextChangedReplaceAll = 8
vsTextChangedNewline = 16
vsTextChangedFindStarting = 32
vsTextChanged = c_int
dsLastLine = -1
DsGoToLineOptions = c_int
dsFirstColumn = 0
dsFirstText = 1
DsStartOfLineOptions = c_int
dsMove = 0
dsExtend = 1
DsMovementOptions = c_int
vsStatusAnimationGeneral = 0
vsStatusAnimationPrint = 1
vsStatusAnimationSave = 2
vsStatusAnimationDeploy = 3
vsStatusAnimationSync = 4
vsStatusAnimationBuild = 5
vsStatusAnimationFind = 6
vsStatusAnimation = c_int
dsHorizontal = 0
dsVertical = 1
DsWhitespaceOptions = c_int
dsLowercase = 1
dsUppercase = 2
dsCapitalize = 3
DsCaseOptions = c_int
dsSaveCancelled = 2
dsSaveSucceeded = 1
dsSaveStatus = c_int
vsHTMLTabsSource = 0
vsHTMLTabsDesign = 1
vsHTMLTabs = c_int
vsSaveCancelled = 2
vsSaveSucceeded = 1
vsSaveStatus = c_int
vsIndentStyle = _vsIndentStyle
vs_exec_Result = VSEXECRESULT

class TextRanges(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of TextRange objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{B6422E9C-9EFD-4F87-BDDC-C7FD8F2FD303}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'TextDocument':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Item(self, index: hints.Incomplete) -> 'TextRange':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

class DTE(CoClass):
    """Root object from which all other objects and collections in environment extensibility are accessed."""
    _reg_clsid_ = GUID('{3C9CFE1E-389F-4118-9FAD-365385190329}')
    _idlflags_ = ['appobject']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _DTE(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Root object from which all other objects and collections in environment extensibility are accessed."""
    _case_insensitive_ = True
    _iid_ = GUID('{04A72314-32E9-48E2-9B87-A63603454F3E}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_FileName(self) -> hints.Incomplete:
        ...
    FileName = hints.normal_property(_get_FileName)

    def _get_Version(self) -> hints.Incomplete:
        ...
    Version = hints.normal_property(_get_Version)

    def _get_CommandBars(self) -> hints.Incomplete:
        ...
    CommandBars = hints.normal_property(_get_CommandBars)

    def _get_Windows(self) -> 'Windows':
        ...
    Windows = hints.normal_property(_get_Windows)

    def _get_Events(self) -> 'Events':
        ...
    Events = hints.normal_property(_get_Events)

    def _get_AddIns(self) -> 'AddIns':
        ...
    AddIns = hints.normal_property(_get_AddIns)

    def _get_MainWindow(self) -> 'Window':
        ...
    MainWindow = hints.normal_property(_get_MainWindow)

    def _get_ActiveWindow(self) -> 'Window':
        ...
    ActiveWindow = hints.normal_property(_get_ActiveWindow)

    def Quit(self) -> hints.Hresult:
        ...

    def _get_DisplayMode(self) -> hints.Incomplete:
        ...

    def _set_DisplayMode(self, lpDispMode: hints.Incomplete) -> hints.Hresult:
        ...
    DisplayMode = hints.normal_property(_get_DisplayMode, _set_DisplayMode)

    def _get_Solution(self) -> hints.Annotated['_Solution', hints.FirstComItfOf['Solution']]:
        ...
    Solution = hints.normal_property(_get_Solution)

    def _get_Commands(self) -> 'Commands':
        ...
    Commands = hints.normal_property(_get_Commands)

    def GetObject(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_Properties(self, Category: hints.Incomplete, Page: hints.Incomplete) -> 'Properties':
        ...
    Properties = hints.named_property('Properties', _get_Properties)

    def _get_SelectedItems(self) -> 'SelectedItems':
        ...
    SelectedItems = hints.normal_property(_get_SelectedItems)

    def _get_CommandLineArguments(self) -> hints.Incomplete:
        ...
    CommandLineArguments = hints.normal_property(_get_CommandLineArguments)

    def OpenFile(self, ViewKind: hints.Incomplete, FileName: hints.Incomplete) -> 'Window':
        ...

    def _get_IsOpenFile(self, ViewKind: hints.Incomplete, FileName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsOpenFile = hints.named_property('IsOpenFile', _get_IsOpenFile)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_LocaleID(self) -> hints.Incomplete:
        ...
    LocaleID = hints.normal_property(_get_LocaleID)

    def _get_WindowConfigurations(self) -> 'WindowConfigurations':
        ...
    WindowConfigurations = hints.normal_property(_get_WindowConfigurations)

    def _get_Documents(self) -> 'Documents':
        ...
    Documents = hints.normal_property(_get_Documents)

    def _get_ActiveDocument(self) -> 'Document':
        ...
    ActiveDocument = hints.normal_property(_get_ActiveDocument)

    def ExecuteCommand(self, CommandName: hints.Incomplete, CommandArgs: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Globals(self) -> 'Globals':
        ...
    Globals = hints.normal_property(_get_Globals)

    def _get_StatusBar(self) -> 'StatusBar':
        ...
    StatusBar = hints.normal_property(_get_StatusBar)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_UserControl(self) -> hints.Incomplete:
        ...

    def _set_UserControl(self, UserControl: hints.Incomplete) -> hints.Hresult:
        ...
    UserControl = hints.normal_property(_get_UserControl, _set_UserControl)

    def _get_ObjectExtenders(self) -> 'ObjectExtenders':
        ...
    ObjectExtenders = hints.normal_property(_get_ObjectExtenders)

    def _get_Find(self) -> 'Find':
        ...
    Find = hints.normal_property(_get_Find)

    def _get_Mode(self) -> hints.Incomplete:
        ...
    Mode = hints.normal_property(_get_Mode)

    def LaunchWizard(self, VSZFile: hints.Incomplete, ContextParams: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_ItemOperations(self) -> 'ItemOperations':
        ...
    ItemOperations = hints.normal_property(_get_ItemOperations)

    def _get_UndoContext(self) -> 'UndoContext':
        ...
    UndoContext = hints.normal_property(_get_UndoContext)

    def _get_Macros(self) -> 'Macros':
        ...
    Macros = hints.normal_property(_get_Macros)

    def _get_ActiveSolutionProjects(self) -> hints.Incomplete:
        ...
    ActiveSolutionProjects = hints.normal_property(_get_ActiveSolutionProjects)

    def _get_MacrosIDE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    MacrosIDE = hints.normal_property(_get_MacrosIDE)

    def _get_RegistryRoot(self) -> hints.Incomplete:
        ...
    RegistryRoot = hints.normal_property(_get_RegistryRoot)

    def _get_Application(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Application = hints.normal_property(_get_Application)

    def _get_ContextAttributes(self) -> 'ContextAttributes':
        ...
    ContextAttributes = hints.normal_property(_get_ContextAttributes)

    def _get_SourceControl(self) -> 'SourceControl':
        ...
    SourceControl = hints.normal_property(_get_SourceControl)

    def _get_SuppressUI(self) -> hints.Incomplete:
        ...

    def _set_SuppressUI(self, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    SuppressUI = hints.normal_property(_get_SuppressUI, _set_SuppressUI)

    def _get_Debugger(self) -> 'Debugger':
        ...
    Debugger = hints.normal_property(_get_Debugger)

    def SatelliteDllPath(self, Path: hints.Incomplete, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_Edition(self) -> hints.Incomplete:
        ...
    Edition = hints.normal_property(_get_Edition)

class TextDocument(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing an open text-based document such as a file of code."""
    _case_insensitive_ = True
    _iid_ = GUID('{CB218890-1382-472B-9118-782700C88115}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Document':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Selection(self) -> 'TextSelection':
        ...
    Selection = hints.normal_property(_get_Selection)

    def ClearBookmarks(self) -> hints.Hresult:
        ...

    def MarkText(self, Pattern: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ReplacePattern(self, Pattern: hints.Incomplete, Replace: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., Tags: hints.Incomplete=...) -> tuple['TextRanges', hints.Incomplete]:
        ...

    def CreateEditPoint(self, TextPoint: hints.Incomplete=...) -> 'EditPoint':
        ...

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
        ...
    EndPoint = hints.normal_property(_get_EndPoint)

    def _get_Language(self) -> hints.Incomplete:
        ...

    def _set_Language(self, pLanguage: hints.Incomplete) -> hints.Hresult:
        ...
    Language = hints.normal_property(_get_Language, _set_Language)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_IndentSize(self) -> hints.Incomplete:
        ...
    IndentSize = hints.normal_property(_get_IndentSize)

    def _get_TabSize(self) -> hints.Incomplete:
        ...
    TabSize = hints.normal_property(_get_TabSize)

    def ReplaceText(self, FindText: hints.Incomplete, ReplaceText: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def PrintOut(self) -> hints.Hresult:
        ...

class TextRange(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a contiguous range of text between two points."""
    _case_insensitive_ = True
    _iid_ = GUID('{72767524-E3B3-43D0-BB46-BBE1D556A9FF}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'TextRanges':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_StartPoint(self) -> 'EditPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'EditPoint':
        ...
    EndPoint = hints.normal_property(_get_EndPoint)

class _dispCommandBarControlEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The CommandBarEvents object triggers an event when a control on the command bar is clicked."""
    _case_insensitive_ = True
    _iid_ = GUID('{987FB893-F96D-11D0-BBBB-00A0C90F2744}')
    _idlflags_ = []
    _methods_ = []

    def Click(self, CommandBarControl: hints.Incomplete, Handled: hints.Incomplete, CancelDefault: hints.Incomplete, /) -> hints.Incomplete:
        ...

class TaskListEvents(CoClass):
    """The TaskListEvents object triggers events about the Task List."""
    _reg_clsid_ = GUID('{29617ACD-7859-4328-BE09-298F91F48196}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _TaskListEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The TaskListEvents object triggers events about the Task List."""
    _case_insensitive_ = True
    _iid_ = GUID('{1125C422-49BD-11D2-8823-00C04FB6C6FF}')
    _idlflags_ = ['oleautomation']

class _dispTaskListEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The TaskListEvents object triggers events about the Task List."""
    _case_insensitive_ = True
    _iid_ = GUID('{1125C423-49BD-11D2-8823-00C04FB6C6FF}')
    _idlflags_ = []
    _methods_ = []

    def TaskAdded(self, TaskItem: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def TaskRemoved(self, TaskItem: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def TaskModified(self, TaskItem: hints.Incomplete, ColumnModified: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def TaskNavigated(self, TaskItem: hints.Incomplete, NavigateHandled: hints.Incomplete, /) -> hints.Incomplete:
        ...

class CodeProperty(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a property construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2BB-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> 'CodeClass':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Prototype(self, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...
    Prototype = hints.named_property('Prototype', _get_Prototype)

    def _get_Type(self) -> 'CodeTypeRef':
        ...

    def _set_Type(self, pCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_Getter(self) -> 'CodeFunction':
        ...

    def _set_Getter(self, ppCodeFunction: hints.Incomplete) -> hints.Hresult:
        ...
    Getter = hints.normal_property(_get_Getter, _set_Getter)

    def _get_Setter(self) -> 'CodeFunction':
        ...

    def _set_Setter(self, ppCodeFunction: hints.Incomplete) -> hints.Hresult:
        ...
    Setter = hints.normal_property(_get_Setter, _set_Setter)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, Access: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

class CodeElements(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of objects defining code constructs in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B5-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def Item(self, index: hints.Incomplete) -> 'CodeElement':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Reserved1(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def CreateUniqueID(self, Prefix: hints.Incomplete, NewName: hints.Incomplete=...) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

class ProjectItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object representing items contained in project/current instance of development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{0B48100A-473E-433C-AB8F-66B9739AB620}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_IsDirty(self) -> hints.Incomplete:
        ...

    def _set_IsDirty(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    IsDirty = hints.normal_property(_get_IsDirty, _set_IsDirty)

    def _get_FileNames(self, index: hints.Incomplete) -> hints.Incomplete:
        ...
    FileNames = hints.named_property('FileNames', _get_FileNames)

    def SaveAs(self, NewFileName: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_FileCount(self) -> hints.Incomplete:
        ...
    FileCount = hints.normal_property(_get_FileCount)

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pbstrReturn: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_Collection(self) -> 'ProjectItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Properties(self) -> 'Properties':
        ...
    Properties = hints.normal_property(_get_Properties)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_ProjectItems(self) -> 'ProjectItems':
        ...
    ProjectItems = hints.normal_property(_get_ProjectItems)

    def _get_IsOpen(self, ViewKind: hints.Incomplete=...) -> hints.Incomplete:
        ...
    IsOpen = hints.named_property('IsOpen', _get_IsOpen)

    def Open(self, ViewKind: hints.Incomplete=...) -> 'Window':
        ...

    def Remove(self) -> hints.Hresult:
        ...

    def ExpandView(self) -> hints.Hresult:
        ...

    def _get_Object(self) -> hints.Incomplete:
        ...
    Object = hints.normal_property(_get_Object)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def _get_Saved(self) -> hints.Incomplete:
        ...

    def _set_Saved(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    Saved = hints.normal_property(_get_Saved, _set_Saved)

    def _get_ConfigurationManager(self) -> 'ConfigurationManager':
        ...
    ConfigurationManager = hints.normal_property(_get_ConfigurationManager)

    def _get_FileCodeModel(self) -> 'FileCodeModel':
        ...
    FileCodeModel = hints.normal_property(_get_FileCodeModel)

    def Save(self) -> hints.Hresult:
        ...

    def _get_Document(self) -> 'Document':
        ...
    Document = hints.normal_property(_get_Document)

    def _get_SubProject(self) -> 'Project':
        ...
    SubProject = hints.normal_property(_get_SubProject)

    def _get_ContainingProject(self) -> 'Project':
        ...
    ContainingProject = hints.normal_property(_get_ContainingProject)

    def Delete(self) -> hints.Hresult:
        ...

class TextPoint(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a fixed (but tracking) point within a text document."""
    _case_insensitive_ = True
    _iid_ = GUID('{7F59E94E-4939-40D2-9F7F-B7651C25905D}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'TextDocument':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Line(self) -> hints.Incomplete:
        ...
    Line = hints.normal_property(_get_Line)

    def _get_LineCharOffset(self) -> hints.Incomplete:
        ...
    LineCharOffset = hints.normal_property(_get_LineCharOffset)

    def _get_AbsoluteCharOffset(self) -> hints.Incomplete:
        ...
    AbsoluteCharOffset = hints.normal_property(_get_AbsoluteCharOffset)

    def _get_DisplayColumn(self) -> hints.Incomplete:
        ...
    DisplayColumn = hints.normal_property(_get_DisplayColumn)

    def _get_AtEndOfDocument(self) -> hints.Incomplete:
        ...
    AtEndOfDocument = hints.normal_property(_get_AtEndOfDocument)

    def _get_AtStartOfDocument(self) -> hints.Incomplete:
        ...
    AtStartOfDocument = hints.normal_property(_get_AtStartOfDocument)

    def _get_AtEndOfLine(self) -> hints.Incomplete:
        ...
    AtEndOfLine = hints.normal_property(_get_AtEndOfLine)

    def _get_AtStartOfLine(self) -> hints.Incomplete:
        ...
    AtStartOfLine = hints.normal_property(_get_AtStartOfLine)

    def _get_LineLength(self) -> hints.Incomplete:
        ...
    LineLength = hints.normal_property(_get_LineLength)

    def EqualTo(self, Point: hints.Incomplete) -> hints.Incomplete:
        ...

    def LessThan(self, Point: hints.Incomplete) -> hints.Incomplete:
        ...

    def GreaterThan(self, Point: hints.Incomplete) -> hints.Incomplete:
        ...

    def TryToShow(self, How: hints.Incomplete=..., PointOrCount: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_CodeElement(self, Scope: hints.Incomplete) -> 'CodeElement':
        ...
    CodeElement = hints.named_property('CodeElement', _get_CodeElement)

    def CreateEditPoint(self) -> 'EditPoint':
        ...

class CodeClass(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a class in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{B1F42514-91CD-4D3A-8B25-A317D8032B24}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)

    def _get_ImplementedInterfaces(self) -> 'CodeElements':
        ...
    ImplementedInterfaces = hints.normal_property(_get_ImplementedInterfaces)

    def _get_IsAbstract(self) -> hints.Incomplete:
        ...

    def _set_IsAbstract(self, pIsAbstract: hints.Incomplete) -> hints.Hresult:
        ...
    IsAbstract = hints.normal_property(_get_IsAbstract, _set_IsAbstract)

    def AddImplementedInterface(self, Base: hints.Incomplete) -> 'CodeInterface':
        ...

    def AddFunction(self, Name: hints.Incomplete, Kind: hints.Incomplete, Type: hints.Incomplete) -> 'CodeFunction':
        ...

    def AddVariable(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeVariable':
        ...

    def AddProperty(self, GetterName: hints.Incomplete, PutterName: hints.Incomplete, Type: hints.Incomplete) -> 'CodeProperty':
        ...

    def AddClass(self, Name: hints.Incomplete) -> 'CodeClass':
        ...

    def AddStruct(self, Name: hints.Incomplete) -> 'CodeStruct':
        ...

    def AddEnum(self, Name: hints.Incomplete) -> 'CodeEnum':
        ...

    def AddDelegate(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeDelegate':
        ...

    def RemoveInterface(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

class CodeTypeRef(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining the type of a construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2BC-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_TypeKind(self) -> hints.Incomplete:
        ...
    TypeKind = hints.normal_property(_get_TypeKind)

    def _get_CodeType(self) -> 'CodeType':
        ...

    def _set_CodeType(self, ppCodeType: hints.Incomplete) -> hints.Hresult:
        ...
    CodeType = hints.normal_property(_get_CodeType, _set_CodeType)

    def _get_ElementType(self) -> 'CodeTypeRef':
        ...

    def _set_ElementType(self, ppCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    ElementType = hints.normal_property(_get_ElementType, _set_ElementType)

    def _get_AsString(self) -> hints.Incomplete:
        ...
    AsString = hints.normal_property(_get_AsString)

    def _get_AsFullName(self) -> hints.Incomplete:
        ...
    AsFullName = hints.normal_property(_get_AsFullName)

    def _get_Rank(self) -> hints.Incomplete:
        ...

    def _set_Rank(self, pRank: hints.Incomplete) -> hints.Hresult:
        ...
    Rank = hints.normal_property(_get_Rank, _set_Rank)

    def CreateArrayType(self) -> 'CodeTypeRef':
        ...

class CodeFunction(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a function construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B9-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_FunctionKind(self) -> hints.Incomplete:
        ...
    FunctionKind = hints.normal_property(_get_FunctionKind)

    def _get_Prototype(self, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...
    Prototype = hints.named_property('Prototype', _get_Prototype)

    def _get_Type(self) -> 'CodeTypeRef':
        ...

    def _set_Type(self, ppCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_Parameters(self) -> 'CodeElements':
        ...
    Parameters = hints.normal_property(_get_Parameters)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, Access: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_IsOverloaded(self) -> hints.Incomplete:
        ...
    IsOverloaded = hints.normal_property(_get_IsOverloaded)

    def _get_IsShared(self) -> hints.Incomplete:
        ...

    def _set_IsShared(self, Shared: hints.Incomplete) -> hints.Hresult:
        ...
    IsShared = hints.normal_property(_get_IsShared, _set_IsShared)

    def _get_MustImplement(self) -> hints.Incomplete:
        ...

    def _set_MustImplement(self, MustImplement: hints.Incomplete) -> hints.Hresult:
        ...
    MustImplement = hints.normal_property(_get_MustImplement, _set_MustImplement)

    def _get_Overloads(self) -> 'CodeElements':
        ...
    Overloads = hints.normal_property(_get_Overloads)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddParameter(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeParameter':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveParameter(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_CanOverride(self) -> hints.Incomplete:
        ...

    def _set_CanOverride(self, pCanOverride: hints.Incomplete) -> hints.Hresult:
        ...
    CanOverride = hints.normal_property(_get_CanOverride, _set_CanOverride)

class CodeAttribute(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining an item's attribute."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2BE-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Value(self) -> hints.Incomplete:
        ...

    def _set_Value(self, pValue: hints.Incomplete) -> hints.Hresult:
        ...
    Value = hints.normal_property(_get_Value, _set_Value)

    def Delete(self) -> hints.Hresult:
        ...

class _MiscSlnFilesEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{7658B944-F37B-11D2-AACF-00C04F688DDE}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_SolutionItemsEvents(self) -> hints.Incomplete:
        ...
    SolutionItemsEvents = hints.normal_property(_get_SolutionItemsEvents)

    def _get_MiscFilesEvents(self) -> hints.Incomplete:
        ...
    MiscFilesEvents = hints.normal_property(_get_MiscFilesEvents)

class Properties(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object representing property of another object/containing all currently available Property objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{4CC8CCF5-A926-4646-B17F-B4940CAED472}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Property':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Application(self) -> hints.Incomplete:
        ...
    Application = hints.normal_property(_get_Application)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

class Property(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object representing property of another object/containing all currently available Property objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{7B988E06-2581-485E-9322-04881E0600D0}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Value(self) -> hints.Incomplete:
        ...

    def _set_Value(self, lppvReturn: hints.Incomplete) -> hints.Hresult:
        ...

    def _setref_Value(self, lppvReturn: hints.Incomplete) -> hints.Hresult:
        ...
    Value = hints.normal_property(_get_Value, hints.put_or_putref(_set_Value, _setref_Value))

    def _get_IndexedValue(self, Index1: hints.Incomplete, Index2: hints.Incomplete=..., Index3: hints.Incomplete=..., Index4: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _set_IndexedValue(self, Index1: hints.Incomplete, Index2: hints.Incomplete=..., Index3: hints.Incomplete=..., Index4: hints.Incomplete=..., /, *args: hints.Unpack[tuple[hints.Incomplete]]) -> hints.Hresult:
        ...
    IndexedValue = hints.named_property('IndexedValue', _get_IndexedValue, _set_IndexedValue)

    def _get_NumIndices(self) -> hints.Incomplete:
        ...
    NumIndices = hints.normal_property(_get_NumIndices)

    def _get_Application(self) -> hints.Incomplete:
        ...
    Application = hints.normal_property(_get_Application)

    def _get_Parent(self) -> 'Properties':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Collection(self) -> 'Properties':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Object(self) -> hints.Incomplete:
        ...

    def _setref_Object(self, lppunk: hints.Incomplete) -> hints.Hresult:
        ...
    Object = hints.normal_property(_get_Object, _setref_Object)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

class _TextEditorEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{23B7A868-6C89-436A-94FA-25D755456A77}')
    _idlflags_ = ['oleautomation']

class DTEEvents(CoClass):
    """The DTEEvents object triggers events about the state of the environment."""
    _reg_clsid_ = GUID('{C6304BAB-6765-4C63-9017-4940AEB6F207}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _DTEEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The DTEEvents object triggers events about the state of the environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{FA1BB6D7-CA83-11D2-AAB2-00C04F688DDE}')
    _idlflags_ = ['oleautomation']

class _dispDTEEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The DTEEvents object triggers events about the state of the environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{B50C9708-C909-4B87-A03D-AF6CC4BFB422}')
    _idlflags_ = []
    _methods_ = []

    def OnStartupComplete(self) -> hints.Incomplete:
        ...

    def OnBeginShutdown(self) -> hints.Incomplete:
        ...

    def ModeChanged(self, LastMode: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnMacrosRuntimeReset(self) -> hints.Incomplete:
        ...

class ToolBoxItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An individual item on a tool box tab."""
    _case_insensitive_ = True
    _iid_ = GUID('{46538D1B-4D81-4002-8BB4-DBDB65BABB23}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, Name: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_Collection(self) -> 'ToolBoxItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def Delete(self) -> hints.Hresult:
        ...

    def Select(self) -> hints.Hresult:
        ...

class ToolBoxItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of all items on a tool box page."""
    _case_insensitive_ = True
    _iid_ = GUID('{395C7DFB-F158-431C-8F43-DDA83B4EF54E}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'ToolBoxItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Parent(self) -> 'ToolBoxTab':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Name: hints.Incomplete, Data: hints.Incomplete, Format: hints.Incomplete=...) -> 'ToolBoxItem':
        ...

    def _get_SelectedItem(self) -> 'ToolBoxItem':
        ...
    SelectedItem = hints.normal_property(_get_SelectedItem)

class VirtualPoint(TextPoint):
    """A TextPoint that may represent a location in virtual space (beyond the end of a line)."""
    _case_insensitive_ = True
    _iid_ = GUID('{42320454-626C-4DD0-9ECB-357C4F1966D8}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_VirtualCharOffset(self) -> hints.Incomplete:
        ...
    VirtualCharOffset = hints.normal_property(_get_VirtualCharOffset)

    def _get_VirtualDisplayColumn(self) -> hints.Incomplete:
        ...
    VirtualDisplayColumn = hints.normal_property(_get_VirtualDisplayColumn)

class CodeElement(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a code construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B6-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

class EditPoint(TextPoint):
    """Object representing a movable point in a text document."""
    _case_insensitive_ = True
    _iid_ = GUID('{C1FFE800-028B-4475-A907-14F51F19BB7D}')
    _idlflags_ = ['dual', 'oleautomation']

    def CharLeft(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def CharRight(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def EndOfLine(self) -> hints.Hresult:
        ...

    def StartOfLine(self) -> hints.Hresult:
        ...

    def EndOfDocument(self) -> hints.Hresult:
        ...

    def StartOfDocument(self) -> hints.Hresult:
        ...

    def WordLeft(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def WordRight(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def LineUp(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def LineDown(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def MoveToPoint(self, Point: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveToLineAndOffset(self, Line: hints.Incomplete, Offset: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveToAbsoluteOffset(self, Offset: hints.Incomplete) -> hints.Hresult:
        ...

    def SetBookmark(self) -> hints.Hresult:
        ...

    def ClearBookmark(self) -> hints.Hresult:
        ...

    def NextBookmark(self) -> hints.Incomplete:
        ...

    def PreviousBookmark(self) -> hints.Incomplete:
        ...

    def PadToColumn(self, Column: hints.Incomplete) -> hints.Hresult:
        ...

    def Insert(self, Text: hints.Incomplete) -> hints.Hresult:
        ...

    def InsertFromFile(self, File: hints.Incomplete) -> hints.Hresult:
        ...

    def GetText(self, PointOrCount: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetLines(self, Start: hints.Incomplete, ExclusiveEnd: hints.Incomplete) -> hints.Incomplete:
        ...

    def Copy(self, PointOrCount: hints.Incomplete, Append: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Cut(self, PointOrCount: hints.Incomplete, Append: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Delete(self, PointOrCount: hints.Incomplete) -> hints.Hresult:
        ...

    def Paste(self) -> hints.Hresult:
        ...

    def ReadOnly(self, PointOrCount: hints.Incomplete) -> hints.Incomplete:
        ...

    def FindPattern(self, Pattern: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., EndPoint: hints.Incomplete=..., Tags: hints.Incomplete=...) -> tuple['EditPoint', 'TextRanges', hints.Incomplete]:
        ...

    def ReplacePattern(self, Point: hints.Incomplete, Pattern: hints.Incomplete, Replace: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., Tags: hints.Incomplete=...) -> tuple['TextRanges', hints.Incomplete]:
        ...

    def Indent(self, Point: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Unindent(self, Point: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SmartFormat(self, Point: hints.Incomplete) -> hints.Hresult:
        ...

    def OutlineSection(self, PointOrCount: hints.Incomplete) -> hints.Hresult:
        ...

    def ReplaceText(self, PointOrCount: hints.Incomplete, Text: hints.Incomplete, Flags: hints.Incomplete) -> hints.Hresult:
        ...

    def ChangeCase(self, PointOrCount: hints.Incomplete, How: hints.Incomplete) -> hints.Hresult:
        ...

    def DeleteWhitespace(self, Direction: hints.Incomplete=...) -> hints.Hresult:
        ...

class Solution(CoClass):
    """Collection of all projects in the environment; contains many properties of the solution."""
    _reg_clsid_ = GUID('{B35CAA8C-77DE-4AB3-8E5A-F038E3FC6056}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _Solution(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of all projects in the environment; contains many properties of the solution."""
    _case_insensitive_ = True
    _iid_ = GUID('{26F6CC4B-7A48-4E4D-8AF5-9E960232E05F}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Project':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_FileName(self) -> hints.Incomplete:
        ...
    FileName = hints.normal_property(_get_FileName)

    def SaveAs(self, FileName: hints.Incomplete) -> hints.Hresult:
        ...

    def AddFromTemplate(self, FileName: hints.Incomplete, Destination: hints.Incomplete, ProjectName: hints.Incomplete, Exclusive: hints.Incomplete=...) -> 'Project':
        ...

    def AddFromFile(self, FileName: hints.Incomplete, Exclusive: hints.Incomplete=...) -> 'Project':
        ...

    def Open(self, FileName: hints.Incomplete) -> hints.Hresult:
        ...

    def Close(self, SaveFirst: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Properties(self) -> 'Properties':
        ...
    Properties = hints.normal_property(_get_Properties)

    def _get_IsDirty(self) -> hints.Incomplete:
        ...

    def _set_IsDirty(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    IsDirty = hints.normal_property(_get_IsDirty, _set_IsDirty)

    def Remove(self, proj: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_TemplatePath(self, ProjectType: hints.Incomplete) -> hints.Incomplete:
        ...
    TemplatePath = hints.named_property('TemplatePath', _get_TemplatePath)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_Saved(self) -> hints.Incomplete:
        ...

    def _set_Saved(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    Saved = hints.normal_property(_get_Saved, _set_Saved)

    def _get_Globals(self) -> 'Globals':
        ...
    Globals = hints.normal_property(_get_Globals)

    def _get_AddIns(self) -> 'AddIns':
        ...
    AddIns = hints.normal_property(_get_AddIns)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def _get_IsOpen(self) -> hints.Incomplete:
        ...
    IsOpen = hints.normal_property(_get_IsOpen)

    def _get_SolutionBuild(self) -> 'SolutionBuild':
        ...
    SolutionBuild = hints.normal_property(_get_SolutionBuild)

    def Create(self, Destination: hints.Incomplete, Name: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Projects(self) -> 'Projects':
        ...
    Projects = hints.normal_property(_get_Projects)

    def FindProjectItem(self, FileName: hints.Incomplete) -> 'ProjectItem':
        ...

    def ProjectItemsTemplatePath(self, ProjectKind: hints.Incomplete) -> hints.Incomplete:
        ...

class TextPane(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a view on a text document."""
    _case_insensitive_ = True
    _iid_ = GUID('{0A3BF283-05F8-4669-9BCB-A84B6423349A}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'TextPanes':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Window(self) -> 'Window':
        ...
    Window = hints.normal_property(_get_Window)

    def _get_Height(self) -> hints.Incomplete:
        ...
    Height = hints.normal_property(_get_Height)

    def _get_Width(self) -> hints.Incomplete:
        ...
    Width = hints.normal_property(_get_Width)

    def _get_Selection(self) -> 'TextSelection':
        ...
    Selection = hints.normal_property(_get_Selection)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def Activate(self) -> hints.Hresult:
        ...

    def IsVisible(self, Point: hints.Incomplete, PointOrCount: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TryToShow(self, Point: hints.Incomplete, How: hints.Incomplete=..., PointOrCount: hints.Incomplete=...) -> hints.Incomplete:
        ...

class TextPanes(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of text panes representing different views on the same document."""
    _case_insensitive_ = True
    _iid_ = GUID('{D9013D31-3652-46B2-A25A-29A881B9F86B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'TextWindow':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Item(self, index: hints.Incomplete) -> 'TextPane':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

class Window(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents window(s) in the development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{0BEAB46B-4C07-4F94-A8D7-1626020E4E53}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Collection(self) -> 'Windows':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Visible(self) -> hints.Incomplete:
        ...

    def _set_Visible(self, pfVisible: hints.Incomplete) -> hints.Hresult:
        ...
    Visible = hints.normal_property(_get_Visible, _set_Visible)

    def _get_Left(self) -> hints.Incomplete:
        ...

    def _set_Left(self, plLeft: hints.Incomplete) -> hints.Hresult:
        ...
    Left = hints.normal_property(_get_Left, _set_Left)

    def _get_Top(self) -> hints.Incomplete:
        ...

    def _set_Top(self, plTop: hints.Incomplete) -> hints.Hresult:
        ...
    Top = hints.normal_property(_get_Top, _set_Top)

    def _get_Width(self) -> hints.Incomplete:
        ...

    def _set_Width(self, plWidth: hints.Incomplete) -> hints.Hresult:
        ...
    Width = hints.normal_property(_get_Width, _set_Width)

    def _get_Height(self) -> hints.Incomplete:
        ...

    def _set_Height(self, plHeight: hints.Incomplete) -> hints.Hresult:
        ...
    Height = hints.normal_property(_get_Height, _set_Height)

    def _get_WindowState(self) -> hints.Incomplete:
        ...

    def _set_WindowState(self, plWindowState: hints.Incomplete) -> hints.Hresult:
        ...
    WindowState = hints.normal_property(_get_WindowState, _set_WindowState)

    def SetFocus(self) -> hints.Hresult:
        ...

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def SetKind(self, eKind: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_LinkedWindows(self) -> 'LinkedWindows':
        ...
    LinkedWindows = hints.normal_property(_get_LinkedWindows)

    def _get_LinkedWindowFrame(self) -> 'Window':
        ...
    LinkedWindowFrame = hints.normal_property(_get_LinkedWindowFrame)

    def Detach(self) -> hints.Hresult:
        ...

    def Attach(self, lWindowHandle: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_HWnd(self) -> hints.Incomplete:
        ...
    HWnd = hints.normal_property(_get_HWnd)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_ObjectKind(self) -> hints.Incomplete:
        ...
    ObjectKind = hints.normal_property(_get_ObjectKind)

    def _get_Object(self) -> hints.Incomplete:
        ...
    Object = hints.normal_property(_get_Object)

    def _get_DocumentData(self, bstrWhichData: hints.Incomplete=...) -> hints.Incomplete:
        ...
    DocumentData = hints.named_property('DocumentData', _get_DocumentData)

    def _get_ProjectItem(self) -> 'ProjectItem':
        ...
    ProjectItem = hints.normal_property(_get_ProjectItem)

    def _get_Project(self) -> 'Project':
        ...
    Project = hints.normal_property(_get_Project)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Document(self) -> 'Document':
        ...
    Document = hints.normal_property(_get_Document)

    def _get_Selection(self) -> hints.Incomplete:
        ...
    Selection = hints.normal_property(_get_Selection)

    def _get_Linkable(self) -> hints.Incomplete:
        ...

    def _set_Linkable(self, pLinkable: hints.Incomplete) -> hints.Hresult:
        ...
    Linkable = hints.normal_property(_get_Linkable, _set_Linkable)

    def Activate(self) -> hints.Hresult:
        ...

    def Close(self, SaveChanges: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Caption(self) -> hints.Incomplete:
        ...

    def _set_Caption(self, pbstrTitle: hints.Incomplete) -> hints.Hresult:
        ...
    Caption = hints.normal_property(_get_Caption, _set_Caption)

    def SetSelectionContainer(self, Objects: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsFloating(self) -> hints.Incomplete:
        ...

    def _set_IsFloating(self, Floating: hints.Incomplete) -> hints.Hresult:
        ...
    IsFloating = hints.normal_property(_get_IsFloating, _set_IsFloating)

    def _get_AutoHides(self) -> hints.Incomplete:
        ...

    def _set_AutoHides(self, Hides: hints.Incomplete) -> hints.Hresult:
        ...
    AutoHides = hints.normal_property(_get_AutoHides, _set_AutoHides)

    def SetTabPicture(self, Picture: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ContextAttributes(self) -> 'ContextAttributes':
        ...
    ContextAttributes = hints.normal_property(_get_ContextAttributes)

class TextSelection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing the selection or caret in a text view."""
    _case_insensitive_ = True
    _iid_ = GUID('{1FA0E135-399A-4D2C-A4FE-D21E2480F921}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'TextDocument':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_AnchorPoint(self) -> 'VirtualPoint':
        ...
    AnchorPoint = hints.normal_property(_get_AnchorPoint)

    def _get_ActivePoint(self) -> 'VirtualPoint':
        ...
    ActivePoint = hints.normal_property(_get_ActivePoint)

    def _get_AnchorColumn(self) -> hints.Incomplete:
        ...
    AnchorColumn = hints.normal_property(_get_AnchorColumn)

    def _get_BottomLine(self) -> hints.Incomplete:
        ...
    BottomLine = hints.normal_property(_get_BottomLine)

    def _get_BottomPoint(self) -> 'VirtualPoint':
        ...
    BottomPoint = hints.normal_property(_get_BottomPoint)

    def _get_CurrentColumn(self) -> hints.Incomplete:
        ...
    CurrentColumn = hints.normal_property(_get_CurrentColumn)

    def _get_CurrentLine(self) -> hints.Incomplete:
        ...
    CurrentLine = hints.normal_property(_get_CurrentLine)

    def _get_IsEmpty(self) -> hints.Incomplete:
        ...
    IsEmpty = hints.normal_property(_get_IsEmpty)

    def _get_IsActiveEndGreater(self) -> hints.Incomplete:
        ...
    IsActiveEndGreater = hints.normal_property(_get_IsActiveEndGreater)

    def _get_Text(self) -> hints.Incomplete:
        ...

    def _set_Text(self, pText: hints.Incomplete) -> hints.Hresult:
        ...
    Text = hints.normal_property(_get_Text, _set_Text)

    def _get_TopLine(self) -> hints.Incomplete:
        ...
    TopLine = hints.normal_property(_get_TopLine)

    def _get_TopPoint(self) -> 'VirtualPoint':
        ...
    TopPoint = hints.normal_property(_get_TopPoint)

    def ChangeCase(self, How: hints.Incomplete) -> hints.Hresult:
        ...

    def CharLeft(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def CharRight(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ClearBookmark(self) -> hints.Hresult:
        ...

    def Collapse(self) -> hints.Hresult:
        ...

    def OutlineSection(self) -> hints.Hresult:
        ...

    def Copy(self) -> hints.Hresult:
        ...

    def Cut(self) -> hints.Hresult:
        ...

    def Paste(self) -> hints.Hresult:
        ...

    def Delete(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def DeleteLeft(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def DeleteWhitespace(self, Direction: hints.Incomplete=...) -> hints.Hresult:
        ...

    def EndOfLine(self, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def StartOfLine(self, Where: hints.Incomplete=..., Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def EndOfDocument(self, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def StartOfDocument(self, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def FindPattern(self, Pattern: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., Tags: hints.Incomplete=...) -> tuple['TextRanges', hints.Incomplete]:
        ...

    def ReplacePattern(self, Pattern: hints.Incomplete, Replace: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., Tags: hints.Incomplete=...) -> tuple['TextRanges', hints.Incomplete]:
        ...

    def FindText(self, Pattern: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ReplaceText(self, Pattern: hints.Incomplete, Replace: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GotoLine(self, Line: hints.Incomplete, Select: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Indent(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Unindent(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Insert(self, Text: hints.Incomplete, vsInsertFlagsCollapseToEndValue: hints.Incomplete=...) -> hints.Hresult:
        ...

    def InsertFromFile(self, File: hints.Incomplete) -> hints.Hresult:
        ...

    def LineDown(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def LineUp(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def MoveToPoint(self, Point: hints.Incomplete, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def MoveToLineAndOffset(self, Line: hints.Incomplete, Offset: hints.Incomplete, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def MoveToAbsoluteOffset(self, Offset: hints.Incomplete, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def NewLine(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetBookmark(self) -> hints.Hresult:
        ...

    def NextBookmark(self) -> hints.Incomplete:
        ...

    def PreviousBookmark(self) -> hints.Incomplete:
        ...

    def PadToColumn(self, Column: hints.Incomplete) -> hints.Hresult:
        ...

    def SmartFormat(self) -> hints.Hresult:
        ...

    def SelectAll(self) -> hints.Hresult:
        ...

    def SelectLine(self) -> hints.Hresult:
        ...

    def SwapAnchor(self) -> hints.Hresult:
        ...

    def Tabify(self) -> hints.Hresult:
        ...

    def Untabify(self) -> hints.Hresult:
        ...

    def WordLeft(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def WordRight(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_TextPane(self) -> 'TextPane':
        ...
    TextPane = hints.normal_property(_get_TextPane)

    def _get_Mode(self) -> hints.Incomplete:
        ...

    def _set_Mode(self, pMode: hints.Incomplete) -> hints.Hresult:
        ...
    Mode = hints.normal_property(_get_Mode, _set_Mode)

    def _get_TextRanges(self) -> 'TextRanges':
        ...
    TextRanges = hints.normal_property(_get_TextRanges)

    def Backspace(self, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Cancel(self) -> hints.Hresult:
        ...

    def DestructiveInsert(self, Text: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveTo(self, Line: hints.Incomplete, Column: hints.Incomplete, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def MoveToDisplayColumn(self, Line: hints.Incomplete, Column: hints.Incomplete, Extend: hints.Incomplete=...) -> hints.Hresult:
        ...

    def PageUp(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def PageDown(self, Extend: hints.Incomplete=..., Count: hints.Incomplete=...) -> hints.Hresult:
        ...

class _OutputWindowEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{AA6F4085-33B6-4629-B9EA-692101007CC2}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_OutputWindowEvents(self, PaneFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    OutputWindowEvents = hints.named_property('OutputWindowEvents', _get_OutputWindowEvents)

class CodeParameter(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a parameter to a function, property, etc. in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2BD-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> 'CodeElement':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Type(self) -> 'CodeTypeRef':
        ...

    def _set_Type(self, pCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_Attributes(self) -> 'CodeElements':
        ...
    Attributes = hints.normal_property(_get_Attributes)

    def _get_DocComment(self) -> hints.Incomplete:
        ...

    def _set_DocComment(self, pDocComment: hints.Incomplete) -> hints.Hresult:
        ...
    DocComment = hints.normal_property(_get_DocComment, _set_DocComment)

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

class _CommandBarControlEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The CommandBarEvents object triggers an event when a control on the command bar is clicked."""
    _case_insensitive_ = True
    _iid_ = GUID('{9E66FE98-A1C6-421D-8C0C-6DA4E652E770}')
    _idlflags_ = ['oleautomation']

class WindowConfigurations(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of window layouts available."""
    _case_insensitive_ = True
    _iid_ = GUID('{E577442A-98E1-46C5-BD2E-D25807EC81CE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'WindowConfiguration':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Name: hints.Incomplete) -> 'WindowConfiguration':
        ...

    def _get_ActiveConfigurationName(self) -> hints.Incomplete:
        ...
    ActiveConfigurationName = hints.normal_property(_get_ActiveConfigurationName)

class WindowConfiguration(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a window layout."""
    _case_insensitive_ = True
    _iid_ = GUID('{41D02413-8A67-4C28-A980-AD7539ED415D}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'WindowConfigurations':
        ...
    Collection = hints.normal_property(_get_Collection)

    def Apply(self, FromCustomViews: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Delete(self) -> hints.Hresult:
        ...

    def Update(self) -> hints.Hresult:
        ...

class _ProjectsEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The _ProjectsEvents object triggers events of actions taken against projects."""
    _case_insensitive_ = True
    _iid_ = GUID('{85451F83-B5CA-437F-A619-0CB705707420}')
    _idlflags_ = ['dual', 'oleautomation']

class Expressions(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Expression objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{2685337A-BB9E-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Expression':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Expression(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate the item returned by an expression evaluation."""
    _case_insensitive_ = True
    _iid_ = GUID('{27ADC812-BB07-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_DataMembers(self) -> 'Expressions':
        ...
    DataMembers = hints.normal_property(_get_DataMembers)

    def _get_Value(self) -> hints.Incomplete:
        ...

    def _set_Value(self, Value: hints.Incomplete) -> hints.Hresult:
        ...
    Value = hints.normal_property(_get_Value, _set_Value)

    def _get_IsValidValue(self) -> hints.Incomplete:
        ...
    IsValidValue = hints.normal_property(_get_IsValidValue)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Expressions':
        ...
    Collection = hints.normal_property(_get_Collection)

class Debugger(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to manipulate the general state of the debugger."""
    _case_insensitive_ = True
    _iid_ = GUID('{338FB9A0-BAE5-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetExpression(self, ExpressionText: hints.Incomplete, UseAutoExpandRules: hints.Incomplete=..., Timeout: hints.Incomplete=...) -> 'Expression':
        ...

    def DetachAll(self) -> hints.Hresult:
        ...

    def StepInto(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def StepOver(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def StepOut(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Go(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Break(self, WaitForBreakMode: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Stop(self, WaitForDesignMode: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetNextStatement(self) -> hints.Hresult:
        ...

    def RunToCursor(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ExecuteStatement(self, Statement: hints.Incomplete, Timeout: hints.Incomplete=..., TreatAsExpression: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Breakpoints(self) -> 'Breakpoints':
        ...
    Breakpoints = hints.normal_property(_get_Breakpoints)

    def _get_Languages(self) -> 'Languages':
        ...
    Languages = hints.normal_property(_get_Languages)

    def _get_CurrentMode(self) -> hints.Incomplete:
        ...
    CurrentMode = hints.normal_property(_get_CurrentMode)

    def _get_CurrentProcess(self) -> 'Process':
        ...

    def _set_CurrentProcess(self, Process: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentProcess = hints.normal_property(_get_CurrentProcess, _set_CurrentProcess)

    def _get_CurrentProgram(self) -> 'Program':
        ...

    def _set_CurrentProgram(self, Program: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentProgram = hints.normal_property(_get_CurrentProgram, _set_CurrentProgram)

    def _get_CurrentThread(self) -> 'Thread':
        ...

    def _set_CurrentThread(self, Thread: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentThread = hints.normal_property(_get_CurrentThread, _set_CurrentThread)

    def _get_CurrentStackFrame(self) -> 'StackFrame':
        ...

    def _set_CurrentStackFrame(self, StackFrame: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentStackFrame = hints.normal_property(_get_CurrentStackFrame, _set_CurrentStackFrame)

    def _get_HexDisplayMode(self) -> hints.Incomplete:
        ...

    def _set_HexDisplayMode(self, HexModeOn: hints.Incomplete) -> hints.Hresult:
        ...
    HexDisplayMode = hints.normal_property(_get_HexDisplayMode, _set_HexDisplayMode)

    def _get_HexInputMode(self) -> hints.Incomplete:
        ...

    def _set_HexInputMode(self, HexModeOn: hints.Incomplete) -> hints.Hresult:
        ...
    HexInputMode = hints.normal_property(_get_HexInputMode, _set_HexInputMode)

    def _get_LastBreakReason(self) -> hints.Incomplete:
        ...
    LastBreakReason = hints.normal_property(_get_LastBreakReason)

    def _get_BreakpointLastHit(self) -> 'Breakpoint':
        ...
    BreakpointLastHit = hints.normal_property(_get_BreakpointLastHit)

    def _get_AllBreakpointsLastHit(self) -> 'Breakpoints':
        ...
    AllBreakpointsLastHit = hints.normal_property(_get_AllBreakpointsLastHit)

    def _get_DebuggedProcesses(self) -> 'Processes':
        ...
    DebuggedProcesses = hints.normal_property(_get_DebuggedProcesses)

    def _get_LocalProcesses(self) -> 'Processes':
        ...
    LocalProcesses = hints.normal_property(_get_LocalProcesses)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def TerminateAll(self) -> hints.Hresult:
        ...

class TextEditorEvents(CoClass):
    """Events fired when the text of a document is changed."""
    _reg_clsid_ = GUID('{ADF22C37-0069-4ADF-B12D-D8D47C38FE79}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _dispTextEditorEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{2699DD44-C507-4DA3-AA34-314A6C21DFE2}')
    _idlflags_ = []
    _methods_ = []

    def LineChanged(self, StartPoint: hints.Incomplete, EndPoint: hints.Incomplete, Hint: hints.Incomplete, /) -> hints.Incomplete:
        ...

class WindowEvents(CoClass):
    """The WindowEvents object triggers events about Windows."""
    _reg_clsid_ = GUID('{2E260FD4-C130-4E6D-8EBC-4A3BFD188181}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _WindowEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The WindowEvents object triggers events about Windows."""
    _case_insensitive_ = True
    _iid_ = GUID('{0D3A23A8-67BB-11D2-97C1-00C04FB6C6FF}')
    _idlflags_ = ['oleautomation']

class _dispWindowEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The WindowEvents object triggers events about Windows."""
    _case_insensitive_ = True
    _iid_ = GUID('{0D3A23A9-67BB-11D2-97C1-00C04FB6C6FF}')
    _idlflags_ = []
    _methods_ = []

    def WindowClosing(self, Window: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def WindowMoved(self, Window: hints.Incomplete, Top: hints.Incomplete, Left: hints.Incomplete, Width: hints.Incomplete, Height: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def WindowActivated(self, GotFocus: hints.Incomplete, LostFocus: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def WindowCreated(self, Window: hints.Incomplete, /) -> hints.Incomplete:
        ...

class ObjectExtenders(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object that provides access to Automation Extenders."""
    _case_insensitive_ = True
    _iid_ = GUID('{8D0AA9CC-8465-42F3-AD6E-DFDE28CCC75D}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def RegisterExtenderProvider(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtenderProvider: hints.Incomplete, LocalizedName: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def UnregisterExtenderProvider(self, Cookie: hints.Incomplete) -> hints.Hresult:
        ...

    def GetExtender(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetExtenderNames(self, ExtenderCATID: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetContextualExtenderCATIDs(self) -> hints.Incomplete:
        ...

    def GetLocalizedExtenderName(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...

    def RegisterExtenderProviderUnk(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtenderProvider: hints.Incomplete, LocalizedName: hints.Incomplete=...) -> hints.Incomplete:
        ...

class IExtenderProvider(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object that represents an Extender Provider."""
    _case_insensitive_ = True
    _iid_ = GUID('{4DB06329-23F4-443B-9ABD-9CF611E8AE07}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetExtender(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete, ExtenderSite: hints.Incomplete, Cookie: hints.Incomplete) -> hints.Incomplete:
        ...

    def CanExtend(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...

class IExtenderProviderUnk(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object that represents an Extender Provider."""
    _case_insensitive_ = True
    _iid_ = GUID('{F69B64A3-9017-4E48-9784-E152B51AA722}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetExtender(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete, ExtenderSite: hints.Incomplete, Cookie: hints.Incomplete) -> hints.Incomplete:
        ...

    def CanExtend(self, ExtenderCATID: hints.Incomplete, ExtenderName: hints.Incomplete, ExtendeeObject: hints.Incomplete) -> hints.Incomplete:
        ...

class OutputWindow(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object representing the output window."""
    _case_insensitive_ = True
    _iid_ = GUID('{EAB0A63D-C3A8-496E-9ACF-A82CEF6A43B3}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_OutputWindowPanes(self) -> 'OutputWindowPanes':
        ...
    OutputWindowPanes = hints.normal_property(_get_OutputWindowPanes)

    def _get_ActivePane(self) -> 'OutputWindowPane':
        ...
    ActivePane = hints.normal_property(_get_ActivePane)

class OutputWindowPanes(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object containing OutputWindowPanes."""
    _case_insensitive_ = True
    _iid_ = GUID('{B02CF62A-9470-4308-A521-9675FBA395AB}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'OutputWindow':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Name: hints.Incomplete) -> 'OutputWindowPane':
        ...

    def Item(self, index: hints.Incomplete) -> 'OutputWindowPane':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

class OutputWindowPane(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object used for displaying text output to the user."""
    _case_insensitive_ = True
    _iid_ = GUID('{FFC9DFC4-61CA-4B0C-83C2-0703A24F5C16}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'OutputWindowPanes':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Guid(self) -> hints.Incomplete:
        ...
    Guid = hints.normal_property(_get_Guid)

    def OutputString(self, Text: hints.Incomplete) -> hints.Hresult:
        ...

    def ForceItemsToTaskList(self) -> hints.Hresult:
        ...

    def Activate(self) -> hints.Hresult:
        ...

    def Clear(self) -> hints.Hresult:
        ...

    def OutputTaskItemString(self, Text: hints.Incomplete, Priority: hints.Incomplete, SubCategory: hints.Incomplete, Icon: hints.Incomplete, FileName: hints.Incomplete, Line: hints.Incomplete, Description: hints.Incomplete, Force: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_TextDocument(self) -> 'TextDocument':
        ...
    TextDocument = hints.normal_property(_get_TextDocument)

class _DocumentEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{DC5437F4-F114-11D2-AACF-00C04F688DDE}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DocumentEvents(self, WindowFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    DocumentEvents = hints.named_property('DocumentEvents', _get_DocumentEvents)

class Document(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A Document open for editing."""
    _case_insensitive_ = True
    _iid_ = GUID('{63EB5C39-CA8F-498E-9A66-6DD4A27AC95B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_Collection(self) -> 'Documents':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_ActiveWindow(self) -> 'Window':
        ...
    ActiveWindow = hints.normal_property(_get_ActiveWindow)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Path(self) -> hints.Incomplete:
        ...
    Path = hints.normal_property(_get_Path)

    def _get_ReadOnly(self) -> hints.Incomplete:
        ...

    def _set_ReadOnly(self, pRetval: hints.Incomplete) -> hints.Hresult:
        ...
    ReadOnly = hints.normal_property(_get_ReadOnly, _set_ReadOnly)

    def _get_Saved(self) -> hints.Incomplete:
        ...

    def _set_Saved(self, pRetval: hints.Incomplete) -> hints.Hresult:
        ...
    Saved = hints.normal_property(_get_Saved, _set_Saved)

    def _get_Windows(self) -> 'Windows':
        ...
    Windows = hints.normal_property(_get_Windows)

    def _get_ProjectItem(self) -> 'ProjectItem':
        ...
    ProjectItem = hints.normal_property(_get_ProjectItem)

    def Activate(self) -> hints.Hresult:
        ...

    def Close(self, Save: hints.Incomplete=...) -> hints.Hresult:
        ...

    def NewWindow(self) -> 'Window':
        ...

    def Redo(self) -> hints.Incomplete:
        ...

    def Undo(self) -> hints.Incomplete:
        ...

    def Save(self, FileName: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Selection(self) -> hints.Incomplete:
        ...
    Selection = hints.normal_property(_get_Selection)

    def Object(self, ModelKind: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def PrintOut(self) -> hints.Hresult:
        ...

    def _get_IndentSize(self) -> hints.Incomplete:
        ...
    IndentSize = hints.normal_property(_get_IndentSize)

    def _get_Language(self) -> hints.Incomplete:
        ...

    def _set_Language(self, pLanguage: hints.Incomplete) -> hints.Hresult:
        ...
    Language = hints.normal_property(_get_Language, _set_Language)

    def _get_TabSize(self) -> hints.Incomplete:
        ...
    TabSize = hints.normal_property(_get_TabSize)

    def ClearBookmarks(self) -> hints.Hresult:
        ...

    def MarkText(self, Pattern: hints.Incomplete, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ReplaceText(self, FindText: hints.Incomplete, ReplaceText: hints.Incomplete, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

class _dispOutputWindowEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The OutputWindowEvents object triggers events about the Output Window."""
    _case_insensitive_ = True
    _iid_ = GUID('{0D3A23AF-67BB-11D2-97C1-00C04FB6C6FF}')
    _idlflags_ = []
    _methods_ = []

    def PaneAdded(self, pPane: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def PaneUpdated(self, pPane: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def PaneClearing(self, pPane: hints.Incomplete, /) -> hints.Incomplete:
        ...

class IExtensibleObject(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{86C31347-5B52-4715-B454-A6E5FCAB975D}')
    _idlflags_ = ['hidden', 'restricted']

    def GetAutomationObject(self, Name: hints.Incomplete, pParent: hints.Incomplete) -> hints.Incomplete:
        ...

class IExtensibleObjectSite(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{EB5BE8A7-E593-4DE6-A923-C2AFECB96336}')
    _idlflags_ = ['hidden', 'restricted']

    def NotifyDelete(self, punkObj: hints.Incomplete) -> hints.Hresult:
        ...

class _TextEditorEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{B3C38885-B288-44A8-B290-34FE63BF3C76}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_TextEditorEvents(self, TextDocumentFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    TextEditorEvents = hints.named_property('TextEditorEvents', _get_TextEditorEvents)

class ProjectItemsEvents(CoClass):
    """The _ProjectItemsEvents object triggers events of actions taken against projects and their items."""
    _reg_clsid_ = GUID('{DE6C1098-93CA-4F49-BEF0-262A13CA1176}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _ProjectItemsEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The _ProjectItemsEvents object triggers events of actions taken against projects and their items."""
    _case_insensitive_ = True
    _iid_ = GUID('{22800963-2811-410D-BF87-A7808EAC977D}')
    _idlflags_ = ['dual', 'oleautomation']

class _dispProjectItemsEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The _ProjectItemsEvents object triggers events of actions taken against projects and their items."""
    _case_insensitive_ = True
    _iid_ = GUID('{6962753F-EFD5-41C5-B083-D70687166AEB}')
    _idlflags_ = []
    _methods_ = []

    def ItemAdded(self, ProjectItem: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ItemRemoved(self, ProjectItem: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ItemRenamed(self, ProjectItem: hints.Incomplete, OldName: hints.Incomplete, /) -> hints.Incomplete:
        ...

class _dispDocumentEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{DC5437F6-F114-11D2-AACF-00C04F688DDE}')
    _idlflags_ = []
    _methods_ = []

    def DocumentSaved(self, Document: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def DocumentClosing(self, Document: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def DocumentOpening(self, DocumentPath: hints.Incomplete, ReadOnly: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def DocumentOpened(self, Document: hints.Incomplete, /) -> hints.Incomplete:
        ...

class Globals(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object used for storing temporary or persistent data."""
    _case_insensitive_ = True
    _iid_ = GUID('{E68A3E0E-B435-4DDE-86B7-F5ADEFC19DF2}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_VariableValue(self, VariableName: hints.Incomplete) -> hints.Incomplete:
        ...

    def _set_VariableValue(self, VariableName: hints.Incomplete, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    VariableValue = hints.named_property('VariableValue', _get_VariableValue, _set_VariableValue)

    def _get_VariablePersists(self, VariableName: hints.Incomplete) -> hints.Incomplete:
        ...

    def _set_VariablePersists(self, VariableName: hints.Incomplete, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    VariablePersists = hints.named_property('VariablePersists', _get_VariablePersists, _set_VariablePersists)

    def _get_VariableExists(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...
    VariableExists = hints.named_property('VariableExists', _get_VariableExists)

    def _get_VariableNames(self) -> hints.Incomplete:
        ...
    VariableNames = hints.normal_property(_get_VariableNames)

class DocumentEvents(CoClass):
    _reg_clsid_ = GUID('{DC5437F7-F114-11D2-AACF-00C04F688DDE}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _DocumentEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{DC5437F5-F114-11D2-AACF-00C04F688DDE}')
    _idlflags_ = ['oleautomation']

class OutputGroups(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of OutputGroup objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{F9FA748E-E302-44CF-891B-E263189D585E}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Configuration':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'OutputGroup':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Configuration(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Defines a configuration, or build settings, within a platform."""
    _case_insensitive_ = True
    _iid_ = GUID('{90813589-FE21-4AA4-A2E5-053FD274E980}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'ConfigurationManager':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_ConfigurationName(self) -> hints.Incomplete:
        ...
    ConfigurationName = hints.normal_property(_get_ConfigurationName)

    def _get_PlatformName(self) -> hints.Incomplete:
        ...
    PlatformName = hints.normal_property(_get_PlatformName)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_Owner(self) -> hints.Incomplete:
        ...
    Owner = hints.normal_property(_get_Owner)

    def _get_Properties(self) -> 'Properties':
        ...
    Properties = hints.normal_property(_get_Properties)

    def _get_IsBuildable(self) -> hints.Incomplete:
        ...
    IsBuildable = hints.normal_property(_get_IsBuildable)

    def _get_IsRunable(self) -> hints.Incomplete:
        ...
    IsRunable = hints.normal_property(_get_IsRunable)

    def _get_IsDeployable(self) -> hints.Incomplete:
        ...
    IsDeployable = hints.normal_property(_get_IsDeployable)

    def _get_Object(self) -> hints.Incomplete:
        ...
    Object = hints.normal_property(_get_Object)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def _get_OutputGroups(self) -> 'OutputGroups':
        ...
    OutputGroups = hints.normal_property(_get_OutputGroups)

class OutputGroup(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object detailing which files are build by the project."""
    _case_insensitive_ = True
    _iid_ = GUID('{A3A80783-875F-435B-9639-E5CE888DF737}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'OutputGroups':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_FileNames(self) -> hints.Incomplete:
        ...
    FileNames = hints.normal_property(_get_FileNames)

    def _get_FileCount(self) -> hints.Incomplete:
        ...
    FileCount = hints.normal_property(_get_FileCount)

    def _get_DisplayName(self) -> hints.Incomplete:
        ...
    DisplayName = hints.normal_property(_get_DisplayName)

    def _get_CanonicalName(self) -> hints.Incomplete:
        ...
    CanonicalName = hints.normal_property(_get_CanonicalName)

    def _get_FileURLs(self) -> hints.Incomplete:
        ...
    FileURLs = hints.normal_property(_get_FileURLs)

    def _get_Description(self) -> hints.Incomplete:
        ...
    Description = hints.normal_property(_get_Description)

class Find(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing Find Symbol."""
    _case_insensitive_ = True
    _iid_ = GUID('{40D4B9B6-739B-4965-8D65-692AEC692266}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Action(self) -> hints.Incomplete:
        ...

    def _set_Action(self, pAction: hints.Incomplete) -> hints.Hresult:
        ...
    Action = hints.normal_property(_get_Action, _set_Action)

    def _get_FindWhat(self) -> hints.Incomplete:
        ...

    def _set_FindWhat(self, pFindWhat: hints.Incomplete) -> hints.Hresult:
        ...
    FindWhat = hints.normal_property(_get_FindWhat, _set_FindWhat)

    def _get_MatchCase(self) -> hints.Incomplete:
        ...

    def _set_MatchCase(self, pMatchCase: hints.Incomplete) -> hints.Hresult:
        ...
    MatchCase = hints.normal_property(_get_MatchCase, _set_MatchCase)

    def _get_MatchWholeWord(self) -> hints.Incomplete:
        ...

    def _set_MatchWholeWord(self, pMatchWholeWord: hints.Incomplete) -> hints.Hresult:
        ...
    MatchWholeWord = hints.normal_property(_get_MatchWholeWord, _set_MatchWholeWord)

    def _get_MatchInHiddenText(self) -> hints.Incomplete:
        ...

    def _set_MatchInHiddenText(self, pMatchInHiddenText: hints.Incomplete) -> hints.Hresult:
        ...
    MatchInHiddenText = hints.normal_property(_get_MatchInHiddenText, _set_MatchInHiddenText)

    def _get_Backwards(self) -> hints.Incomplete:
        ...

    def _set_Backwards(self, pBackwards: hints.Incomplete) -> hints.Hresult:
        ...
    Backwards = hints.normal_property(_get_Backwards, _set_Backwards)

    def _get_SearchSubfolders(self) -> hints.Incomplete:
        ...

    def _set_SearchSubfolders(self, pSearchSubfolders: hints.Incomplete) -> hints.Hresult:
        ...
    SearchSubfolders = hints.normal_property(_get_SearchSubfolders, _set_SearchSubfolders)

    def _get_KeepModifiedDocumentsOpen(self) -> hints.Incomplete:
        ...

    def _set_KeepModifiedDocumentsOpen(self, pKeepModifiedDocumentsOpen: hints.Incomplete) -> hints.Hresult:
        ...
    KeepModifiedDocumentsOpen = hints.normal_property(_get_KeepModifiedDocumentsOpen, _set_KeepModifiedDocumentsOpen)

    def _get_PatternSyntax(self) -> hints.Incomplete:
        ...

    def _set_PatternSyntax(self, pPatternSyntax: hints.Incomplete) -> hints.Hresult:
        ...
    PatternSyntax = hints.normal_property(_get_PatternSyntax, _set_PatternSyntax)

    def _get_ReplaceWith(self) -> hints.Incomplete:
        ...

    def _set_ReplaceWith(self, pReplaceWith: hints.Incomplete) -> hints.Hresult:
        ...
    ReplaceWith = hints.normal_property(_get_ReplaceWith, _set_ReplaceWith)

    def _get_Target(self) -> hints.Incomplete:
        ...

    def _set_Target(self, pTarget: hints.Incomplete) -> hints.Hresult:
        ...
    Target = hints.normal_property(_get_Target, _set_Target)

    def _get_SearchPath(self) -> hints.Incomplete:
        ...

    def _set_SearchPath(self, pSearchPath: hints.Incomplete) -> hints.Hresult:
        ...
    SearchPath = hints.normal_property(_get_SearchPath, _set_SearchPath)

    def _get_FilesOfType(self) -> hints.Incomplete:
        ...

    def _set_FilesOfType(self, pFilesOfType: hints.Incomplete) -> hints.Hresult:
        ...
    FilesOfType = hints.normal_property(_get_FilesOfType, _set_FilesOfType)

    def _get_ResultsLocation(self) -> hints.Incomplete:
        ...

    def _set_ResultsLocation(self, pResultsLocation: hints.Incomplete) -> hints.Hresult:
        ...
    ResultsLocation = hints.normal_property(_get_ResultsLocation, _set_ResultsLocation)

    def Execute(self) -> hints.Incomplete:
        ...

    def FindReplace(self, Action: hints.Incomplete, FindWhat: hints.Incomplete, vsFindOptionsValue: hints.Incomplete=..., ReplaceWith: hints.Incomplete=..., Target: hints.Incomplete=..., SearchPath: hints.Incomplete=..., FilesOfType: hints.Incomplete=..., ResultsLocation: hints.Incomplete=...) -> hints.Incomplete:
        ...

class _WindowEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{17D12026-BA99-403E-A359-71FD1E5A72CD}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_WindowEvents(self, WindowFilter: hints.Incomplete) -> hints.Incomplete:
        ...
    WindowEvents = hints.named_property('WindowEvents', _get_WindowEvents)

class DebuggerEvents(CoClass):
    """Events supported by the Debugger."""
    _reg_clsid_ = GUID('{0C763210-0FBB-11D3-B880-00C04F79E479}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _DebuggerEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Events supported by the Debugger."""
    _case_insensitive_ = True
    _iid_ = GUID('{D4EAE958-0FBA-11D3-B880-00C04F79E479}')
    _idlflags_ = ['oleautomation']

class _dispDebuggerEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{46209330-0FBA-11D3-B880-00C04F79E479}')
    _idlflags_ = []
    _methods_ = []

    def OnEnterRunMode(self, Reason: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnEnterDesignMode(self, Reason: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnEnterBreakMode(self, Reason: hints.Incomplete, ExecutionAction: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnExceptionThrown(self, ExceptionType: hints.Incomplete, Name: hints.Incomplete, Code: hints.Incomplete, Description: hints.Incomplete, ExceptionAction: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnExceptionNotHandled(self, ExceptionType: hints.Incomplete, Name: hints.Incomplete, Code: hints.Incomplete, Description: hints.Incomplete, ExceptionAction: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnContextChanged(self, NewProcess: hints.Incomplete, NewProgram: hints.Incomplete, NewThread: hints.Incomplete, NewStackFrame: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsTaskCategoryBuildCompile = 'BuildCompile'

class CodeType(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a class construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B7-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)
vsTaskCategoryUser = 'User'

class CodeModel(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object allowing access to programmatic constructs in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B4-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Project':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_CodeElements(self) -> 'CodeElements':
        ...
    CodeElements = hints.normal_property(_get_CodeElements)

    def CodeTypeFromFullName(self, Name: hints.Incomplete) -> 'CodeType':
        ...

    def AddNamespace(self, Name: hints.Incomplete, Location: hints.Incomplete) -> 'CodeNamespace':
        ...

    def AddClass(self, Name: hints.Incomplete, Location: hints.Incomplete) -> 'CodeClass':
        ...

    def AddInterface(self, Name: hints.Incomplete, Location: hints.Incomplete) -> 'CodeInterface':
        ...

    def AddFunction(self, Name: hints.Incomplete, Location: hints.Incomplete, Kind: hints.Incomplete, Type: hints.Incomplete) -> 'CodeFunction':
        ...

    def AddVariable(self, Name: hints.Incomplete, Location: hints.Incomplete, Type: hints.Incomplete) -> 'CodeVariable':
        ...

    def AddStruct(self, Name: hints.Incomplete, Location: hints.Incomplete) -> 'CodeStruct':
        ...

    def AddEnum(self, Name: hints.Incomplete, Location: hints.Incomplete) -> 'CodeEnum':
        ...

    def AddDelegate(self, Name: hints.Incomplete, Location: hints.Incomplete, Type: hints.Incomplete) -> 'CodeDelegate':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Location: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def Remove(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def IsValidID(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_IsCaseSensitive(self) -> hints.Incomplete:
        ...
    IsCaseSensitive = hints.normal_property(_get_IsCaseSensitive)

    def CreateCodeTypeRef(self, Type: hints.Incomplete) -> 'CodeTypeRef':
        ...

class Project(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object used to represent projects."""
    _case_insensitive_ = True
    _iid_ = GUID('{866311E6-C887-4143-9833-645F5B93F6F1}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, lpbstrName: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_FileName(self) -> hints.Incomplete:
        ...
    FileName = hints.normal_property(_get_FileName)

    def _get_IsDirty(self) -> hints.Incomplete:
        ...

    def _set_IsDirty(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    IsDirty = hints.normal_property(_get_IsDirty, _set_IsDirty)

    def _get_Collection(self) -> 'Projects':
        ...
    Collection = hints.normal_property(_get_Collection)

    def SaveAs(self, NewFileName: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def _get_ProjectItems(self) -> 'ProjectItems':
        ...
    ProjectItems = hints.normal_property(_get_ProjectItems)

    def _get_Properties(self) -> 'Properties':
        ...
    Properties = hints.normal_property(_get_Properties)

    def _get_UniqueName(self) -> hints.Incomplete:
        ...
    UniqueName = hints.normal_property(_get_UniqueName)

    def _get_Object(self) -> hints.Incomplete:
        ...
    Object = hints.normal_property(_get_Object)

    def _get_Extender(self, ExtenderName: hints.Incomplete) -> hints.Incomplete:
        ...
    Extender = hints.named_property('Extender', _get_Extender)

    def _get_ExtenderNames(self) -> hints.Incomplete:
        ...
    ExtenderNames = hints.normal_property(_get_ExtenderNames)

    def _get_ExtenderCATID(self) -> hints.Incomplete:
        ...
    ExtenderCATID = hints.normal_property(_get_ExtenderCATID)

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_Saved(self) -> hints.Incomplete:
        ...

    def _set_Saved(self, lpfReturn: hints.Incomplete) -> hints.Hresult:
        ...
    Saved = hints.normal_property(_get_Saved, _set_Saved)

    def _get_ConfigurationManager(self) -> 'ConfigurationManager':
        ...
    ConfigurationManager = hints.normal_property(_get_ConfigurationManager)

    def _get_Globals(self) -> 'Globals':
        ...
    Globals = hints.normal_property(_get_Globals)

    def Save(self) -> hints.Hresult:
        ...

    def _get_ParentProjectItem(self) -> 'ProjectItem':
        ...
    ParentProjectItem = hints.normal_property(_get_ParentProjectItem)

    def _get_CodeModel(self) -> 'CodeModel':
        ...
    CodeModel = hints.normal_property(_get_CodeModel)

    def Delete(self) -> hints.Hresult:
        ...

class CodeNamespace(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a namespace construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2B8-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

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

    def AddNamespace(self, Name: hints.Incomplete) -> 'CodeNamespace':
        ...

    def AddClass(self, Name: hints.Incomplete) -> 'CodeClass':
        ...

    def AddInterface(self, Name: hints.Incomplete) -> 'CodeInterface':
        ...

    def AddStruct(self, Name: hints.Incomplete) -> 'CodeStruct':
        ...

    def AddEnum(self, Name: hints.Incomplete) -> 'CodeEnum':
        ...

    def AddDelegate(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeDelegate':
        ...

    def Remove(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

class CodeInterface(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing an interface in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{B1F42510-91CD-4D3A-8B25-A317D8032B24}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)

    def AddFunction(self, Name: hints.Incomplete, Kind: hints.Incomplete, Type: hints.Incomplete) -> 'CodeFunction':
        ...

    def AddProperty(self, GetterName: hints.Incomplete, PutterName: hints.Incomplete, Type: hints.Incomplete) -> 'CodeProperty':
        ...

class CodeVariable(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object defining a variable construct in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{0CFBC2BA-0D4E-11D3-8997-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_InitExpression(self) -> hints.Incomplete:
        ...

    def _set_InitExpression(self, pExpr: hints.Incomplete) -> hints.Hresult:
        ...
    InitExpression = hints.normal_property(_get_InitExpression, _set_InitExpression)

    def _get_Prototype(self, Flags: hints.Incomplete=...) -> hints.Incomplete:
        ...
    Prototype = hints.named_property('Prototype', _get_Prototype)

    def _get_Type(self) -> 'CodeTypeRef':
        ...

    def _set_Type(self, pCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, Access: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_IsConstant(self) -> hints.Incomplete:
        ...

    def _set_IsConstant(self, pIsConstant: hints.Incomplete) -> hints.Hresult:
        ...
    IsConstant = hints.normal_property(_get_IsConstant, _set_IsConstant)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def _get_IsShared(self) -> hints.Incomplete:
        ...

    def _set_IsShared(self, pShared: hints.Incomplete) -> hints.Hresult:
        ...
    IsShared = hints.normal_property(_get_IsShared, _set_IsShared)

class CodeStruct(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a structure in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{B1F42511-91CD-4D3A-8B25-A317D8032B24}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)

    def _get_ImplementedInterfaces(self) -> 'CodeElements':
        ...
    ImplementedInterfaces = hints.normal_property(_get_ImplementedInterfaces)

    def _get_IsAbstract(self) -> hints.Incomplete:
        ...

    def _set_IsAbstract(self, pIsAbstract: hints.Incomplete) -> hints.Hresult:
        ...
    IsAbstract = hints.normal_property(_get_IsAbstract, _set_IsAbstract)

    def AddImplementedInterface(self, Base: hints.Incomplete) -> 'CodeInterface':
        ...

    def AddFunction(self, Name: hints.Incomplete, Kind: hints.Incomplete, Type: hints.Incomplete) -> 'CodeFunction':
        ...

    def AddVariable(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeVariable':
        ...

    def AddProperty(self, GetterName: hints.Incomplete, PutterName: hints.Incomplete, Type: hints.Incomplete) -> 'CodeProperty':
        ...

    def AddClass(self, Name: hints.Incomplete) -> 'CodeClass':
        ...

    def AddStruct(self, Name: hints.Incomplete) -> 'CodeStruct':
        ...

    def AddEnum(self, Name: hints.Incomplete) -> 'CodeEnum':
        ...

    def AddDelegate(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeDelegate':
        ...

    def RemoveInterface(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

class CodeEnum(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing an enumeration in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{B1F42512-91CD-4D3A-8B25-A317D8032B24}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)

    def AddMember(self, Name: hints.Incomplete) -> 'CodeVariable':
        ...

class CodeDelegate(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a delegate in source code."""
    _case_insensitive_ = True
    _iid_ = GUID('{B1F42513-91CD-4D3A-8B25-A317D8032B24}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'CodeElements':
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

    def _get_ProjectItem(self) -> 'ProjectItem':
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

    def _get_Children(self) -> 'CodeElements':
        ...
    Children = hints.normal_property(_get_Children)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_StartPoint(self) -> 'TextPoint':
        ...
    StartPoint = hints.normal_property(_get_StartPoint)

    def _get_EndPoint(self) -> 'TextPoint':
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

    def GetStartPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def GetEndPoint(self, Part: hints.Incomplete=...) -> 'TextPoint':
        ...

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Namespace(self) -> 'CodeNamespace':
        ...
    Namespace = hints.normal_property(_get_Namespace)

    def _get_Bases(self) -> 'CodeElements':
        ...
    Bases = hints.normal_property(_get_Bases)

    def _get_Members(self) -> 'CodeElements':
        ...
    Members = hints.normal_property(_get_Members)

    def _get_Access(self) -> hints.Incomplete:
        ...

    def _set_Access(self, pAccess: hints.Incomplete) -> hints.Hresult:
        ...
    Access = hints.normal_property(_get_Access, _set_Access)

    def _get_Attributes(self) -> 'CodeElements':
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

    def AddBase(self, Base: hints.Incomplete) -> 'CodeElement':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def RemoveBase(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveMember(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsDerivedFrom(self, FullName: hints.Incomplete) -> hints.Incomplete:
        ...
    IsDerivedFrom = hints.named_property('IsDerivedFrom', _get_IsDerivedFrom)

    def _get_DerivedTypes(self) -> 'CodeElements':
        ...
    DerivedTypes = hints.normal_property(_get_DerivedTypes)

    def _get_BaseClass(self) -> 'CodeClass':
        ...
    BaseClass = hints.normal_property(_get_BaseClass)

    def _get_Prototype(self) -> hints.Incomplete:
        ...
    Prototype = hints.normal_property(_get_Prototype)

    def _get_Type(self) -> 'CodeTypeRef':
        ...

    def _set_Type(self, pCodeTypeRef: hints.Incomplete) -> hints.Hresult:
        ...
    Type = hints.normal_property(_get_Type, _set_Type)

    def _get_Parameters(self) -> 'CodeElements':
        ...
    Parameters = hints.normal_property(_get_Parameters)

    def AddParameter(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeParameter':
        ...

    def RemoveParameter(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

class ConfigurationManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object containing Configuration and Platform objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{9043FDA1-345B-4364-900F-BC8598EB8E4F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'Configuration':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def ConfigurationRow(self, Name: hints.Incomplete) -> 'Configurations':
        ...

    def AddConfigurationRow(self, NewName: hints.Incomplete, ExistingName: hints.Incomplete, Propagate: hints.Incomplete) -> 'Configurations':
        ...

    def DeleteConfigurationRow(self, Name: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ConfigurationRowNames(self) -> hints.Incomplete:
        ...
    ConfigurationRowNames = hints.normal_property(_get_ConfigurationRowNames)

    def Platform(self, Name: hints.Incomplete) -> 'Configurations':
        ...

    def AddPlatform(self, NewName: hints.Incomplete, ExistingName: hints.Incomplete, Propagate: hints.Incomplete) -> 'Configurations':
        ...

    def DeletePlatform(self, Name: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_PlatformNames(self) -> hints.Incomplete:
        ...
    PlatformNames = hints.normal_property(_get_PlatformNames)

    def _get_SupportedPlatforms(self) -> hints.Incomplete:
        ...
    SupportedPlatforms = hints.normal_property(_get_SupportedPlatforms)

    def _get_ActiveConfiguration(self) -> 'Configuration':
        ...
    ActiveConfiguration = hints.normal_property(_get_ActiveConfiguration)

class Configurations(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Configuration objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{B6B4C8D6-4D27-43B9-B45C-52BD16B6BA38}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'Configuration':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)
vsTaskCategoryMisc = 'Misc'

class TextWindow(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a window on a text document, which may contain multiple text panes."""
    _case_insensitive_ = True
    _iid_ = GUID('{2FC54DC9-922B-44EB-8CC0-BA182584DC4B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Selection(self) -> 'TextSelection':
        ...
    Selection = hints.normal_property(_get_Selection)

    def _get_ActivePane(self) -> 'TextPane':
        ...
    ActivePane = hints.normal_property(_get_ActivePane)

    def _get_Panes(self) -> 'TextPanes':
        ...
    Panes = hints.normal_property(_get_Panes)

class _EnvironmentGeneral(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{48E61D9C-8C8D-42D3-914B-46D70C8B7A40}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_OnStartUp(self) -> hints.Incomplete:
        ...

    def _set_OnStartUp(self, pstartup: hints.Incomplete) -> hints.Hresult:
        ...
    OnStartUp = hints.normal_property(_get_OnStartUp, _set_OnStartUp)

    def _get_ShowStatusBar(self) -> hints.Incomplete:
        ...

    def _set_ShowStatusBar(self, pfshow: hints.Incomplete) -> hints.Hresult:
        ...
    ShowStatusBar = hints.normal_property(_get_ShowStatusBar, _set_ShowStatusBar)

    def _get_WindowMenuContainsNItems(self) -> hints.Incomplete:
        ...

    def _set_WindowMenuContainsNItems(self, plCount: hints.Incomplete) -> hints.Hresult:
        ...
    WindowMenuContainsNItems = hints.normal_property(_get_WindowMenuContainsNItems, _set_WindowMenuContainsNItems)

    def _get_MRUListContainsNItems(self) -> hints.Incomplete:
        ...

    def _set_MRUListContainsNItems(self, plCount: hints.Incomplete) -> hints.Hresult:
        ...
    MRUListContainsNItems = hints.normal_property(_get_MRUListContainsNItems, _set_MRUListContainsNItems)

    def _get_AnimationSpeed(self) -> hints.Incomplete:
        ...

    def _set_AnimationSpeed(self, pSpeed: hints.Incomplete) -> hints.Hresult:
        ...
    AnimationSpeed = hints.normal_property(_get_AnimationSpeed, _set_AnimationSpeed)

    def _get_Animations(self) -> hints.Incomplete:
        ...

    def _set_Animations(self, pAnimations: hints.Incomplete) -> hints.Hresult:
        ...
    Animations = hints.normal_property(_get_Animations, _set_Animations)

    def _get_ShowCommandWindowCompletion(self) -> hints.Incomplete:
        ...

    def _set_ShowCommandWindowCompletion(self, pComplete: hints.Incomplete) -> hints.Hresult:
        ...
    ShowCommandWindowCompletion = hints.normal_property(_get_ShowCommandWindowCompletion, _set_ShowCommandWindowCompletion)

    def _get_CloseButtonActiveTabOnly(self) -> hints.Incomplete:
        ...

    def _set_CloseButtonActiveTabOnly(self, CloseActiveOnly: hints.Incomplete) -> hints.Hresult:
        ...
    CloseButtonActiveTabOnly = hints.normal_property(_get_CloseButtonActiveTabOnly, _set_CloseButtonActiveTabOnly)

    def _get_AutohidePinActiveTabOnly(self) -> hints.Incomplete:
        ...

    def _set_AutohidePinActiveTabOnly(self, AutohidePinActiveOnly: hints.Incomplete) -> hints.Hresult:
        ...
    AutohidePinActiveTabOnly = hints.normal_property(_get_AutohidePinActiveTabOnly, _set_AutohidePinActiveTabOnly)

class SolutionEvents(CoClass):
    """Provides events for changes to a solution."""
    _reg_clsid_ = GUID('{88AC98C7-B38C-404B-BD86-D2A4F2E89DCA}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _SolutionEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides events for changes to a solution."""
    _case_insensitive_ = True
    _iid_ = GUID('{BF8BBF37-5415-46A9-940D-594CAD9DEC26}')
    _idlflags_ = ['oleautomation']

class _dispSolutionEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{FBCFF1C2-261C-11D1-AE5E-00A0C90F26F4}')
    _idlflags_ = []
    _methods_ = []

    def Opened(self) -> hints.Incomplete:
        ...

    def BeforeClosing(self) -> hints.Incomplete:
        ...

    def AfterClosing(self) -> hints.Incomplete:
        ...

    def QueryCloseSolution(self, fCancel: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def Renamed(self, OldName: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ProjectAdded(self, Project: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ProjectRemoved(self, Project: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ProjectRenamed(self, Project: hints.Incomplete, OldName: hints.Incomplete, /) -> hints.Incomplete:
        ...

class _EnvironmentHelp(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{AEBDED64-A206-11D3-B8B5-00C04F79F802}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_PreferredLanguage(self) -> hints.Incomplete:
        ...

    def _set_PreferredLanguage(self, LCID: hints.Incomplete) -> hints.Hresult:
        ...
    PreferredLanguage = hints.normal_property(_get_PreferredLanguage, _set_PreferredLanguage)

    def _get_PreferredCollection(self) -> hints.Incomplete:
        ...

    def _set_PreferredCollection(self, Namespace: hints.Incomplete) -> hints.Hresult:
        ...
    PreferredCollection = hints.normal_property(_get_PreferredCollection, _set_PreferredCollection)

    def _get_External(self) -> hints.Incomplete:
        ...

    def _set_External(self, ExternalHelp: hints.Incomplete) -> hints.Hresult:
        ...
    External = hints.normal_property(_get_External, _set_External)

class _EnvironmentWebBrowser(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{A3286B03-5AC6-44F0-8CC3-EBED7F1124E5}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_UseDefaultHomePage(self) -> hints.Incomplete:
        ...

    def _set_UseDefaultHomePage(self, pUseDefault: hints.Incomplete) -> hints.Hresult:
        ...
    UseDefaultHomePage = hints.normal_property(_get_UseDefaultHomePage, _set_UseDefaultHomePage)

    def _get_HomePage(self) -> hints.Incomplete:
        ...

    def _set_HomePage(self, URL: hints.Incomplete) -> hints.Hresult:
        ...
    HomePage = hints.normal_property(_get_HomePage, _set_HomePage)

    def _get_UseDefaultSearchPage(self) -> hints.Incomplete:
        ...

    def _set_UseDefaultSearchPage(self, pUseDefault: hints.Incomplete) -> hints.Hresult:
        ...
    UseDefaultSearchPage = hints.normal_property(_get_UseDefaultSearchPage, _set_UseDefaultSearchPage)

    def _get_SearchPage(self) -> hints.Incomplete:
        ...

    def _set_SearchPage(self, URL: hints.Incomplete) -> hints.Hresult:
        ...
    SearchPage = hints.normal_property(_get_SearchPage, _set_SearchPage)

    def _get_ViewSourceIn(self) -> hints.Incomplete:
        ...

    def _set_ViewSourceIn(self, Location: hints.Incomplete) -> hints.Hresult:
        ...
    ViewSourceIn = hints.normal_property(_get_ViewSourceIn, _set_ViewSourceIn)

    def _get_ViewSourceExternalProgram(self) -> hints.Incomplete:
        ...

    def _set_ViewSourceExternalProgram(self, Path: hints.Incomplete) -> hints.Hresult:
        ...
    ViewSourceExternalProgram = hints.normal_property(_get_ViewSourceExternalProgram, _set_ViewSourceExternalProgram)

class ProjectItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object representing items contained in project/current instance of development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{8E2F1269-185E-43C7-8899-950AD2769CCF}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'ProjectItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

    def AddFromFile(self, FileName: hints.Incomplete) -> 'ProjectItem':
        ...

    def AddFromTemplate(self, FileName: hints.Incomplete, Name: hints.Incomplete) -> 'ProjectItem':
        ...

    def AddFromDirectory(self, Directory: hints.Incomplete) -> 'ProjectItem':
        ...

    def _get_ContainingProject(self) -> 'Project':
        ...
    ContainingProject = hints.normal_property(_get_ContainingProject)

    def AddFolder(self, Name: hints.Incomplete) -> 'ProjectItem':
        ...

    def AddFromFileCopy(self, FilePath: hints.Incomplete) -> 'ProjectItem':
        ...

class FileCodeModel(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An object allowing access to programmatic constructs in a source file."""
    _case_insensitive_ = True
    _iid_ = GUID('{ED1A3F99-4477-11D3-89BF-00C04F688DDE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'ProjectItem':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_CodeElements(self) -> 'CodeElements':
        ...
    CodeElements = hints.normal_property(_get_CodeElements)

    def CodeElementFromPoint(self, Point: hints.Incomplete, Scope: hints.Incomplete) -> 'CodeElement':
        ...

    def AddNamespace(self, Name: hints.Incomplete) -> 'CodeNamespace':
        ...

    def AddClass(self, Name: hints.Incomplete) -> 'CodeClass':
        ...

    def AddInterface(self, Name: hints.Incomplete) -> 'CodeInterface':
        ...

    def AddFunction(self, Name: hints.Incomplete, Kind: hints.Incomplete, Type: hints.Incomplete) -> 'CodeFunction':
        ...

    def AddVariable(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeVariable':
        ...

    def AddAttribute(self, Name: hints.Incomplete, Value: hints.Incomplete) -> 'CodeAttribute':
        ...

    def AddStruct(self, Name: hints.Incomplete) -> 'CodeStruct':
        ...

    def AddEnum(self, Name: hints.Incomplete) -> 'CodeEnum':
        ...

    def AddDelegate(self, Name: hints.Incomplete, Type: hints.Incomplete) -> 'CodeDelegate':
        ...

    def Remove(self, Element: hints.Incomplete) -> hints.Hresult:
        ...

class ColorableItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{E5D17051-D6E5-4DA7-8B3A-CA888617A5E7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Foreground(self) -> hints.Incomplete:
        ...

    def _set_Foreground(self, pColor: hints.Incomplete) -> hints.Hresult:
        ...
    Foreground = hints.normal_property(_get_Foreground, _set_Foreground)

    def _get_Background(self) -> hints.Incomplete:
        ...

    def _set_Background(self, pColor: hints.Incomplete) -> hints.Hresult:
        ...
    Background = hints.normal_property(_get_Background, _set_Background)

    def _get_Bold(self) -> hints.Incomplete:
        ...

    def _set_Bold(self, Bold: hints.Incomplete) -> hints.Hresult:
        ...
    Bold = hints.normal_property(_get_Bold, _set_Bold)

class LinkedWindows(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Returns the collection of all linked windows contained in a linked window frame."""
    _case_insensitive_ = True
    _iid_ = GUID('{F00EF34A-A654-4C1B-897A-585D5BCBB35A}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def Item(self, index: hints.Incomplete) -> 'Window':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Remove(self, Window: hints.Incomplete) -> hints.Hresult:
        ...

    def Add(self, Window: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

class StatusBar(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object for manipulating the Status Bar."""
    _case_insensitive_ = True
    _iid_ = GUID('{C34301A1-3EF1-41D8-932A-FEA4A8A8CE0C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def Clear(self) -> hints.Hresult:
        ...

    def Animate(self, On: hints.Incomplete, AnimationType: hints.Incomplete) -> hints.Hresult:
        ...

    def Progress(self, InProgress: hints.Incomplete, Label: hints.Incomplete=..., AmountCompleted: hints.Incomplete=..., Total: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetXYWidthHeight(self, X: hints.Incomplete, Y: hints.Incomplete, Width: hints.Incomplete, Height: hints.Incomplete) -> hints.Hresult:
        ...

    def SetLineColumnCharacter(self, Line: hints.Incomplete, Column: hints.Incomplete, Character: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Text(self) -> hints.Incomplete:
        ...

    def _set_Text(self, pTextc: hints.Incomplete) -> hints.Hresult:
        ...
    Text = hints.normal_property(_get_Text, _set_Text)

    def Highlight(self, Highlight: hints.Incomplete) -> hints.Hresult:
        ...

    def ShowTextUpdates(self, TextUpdates: hints.Incomplete) -> hints.Incomplete:
        ...

class ProjectsEvents(CoClass):
    """The _ProjectsEvents object triggers events of actions taken against projects."""
    _reg_clsid_ = GUID('{536A4BE3-A376-408E-954C-471C779E216F}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _dispProjectsEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The _ProjectsEvents object triggers events of actions taken against projects."""
    _case_insensitive_ = True
    _iid_ = GUID('{7F508D55-627F-4D7F-BE0B-9E3D829FF0ED}')
    _idlflags_ = []
    _methods_ = []

    def ItemAdded(self, Project: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ItemRemoved(self, Project: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def ItemRenamed(self, Project: hints.Incomplete, OldName: hints.Incomplete, /) -> hints.Incomplete:
        ...

class IDTToolsOptionsPage(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """This interface is implemented by tools options page writers to construct a tools options page."""
    _case_insensitive_ = True
    _iid_ = GUID('{BDCAF240-2692-4713-902A-B110B1D0F100}')
    _idlflags_ = ['dual', 'oleautomation']

    def OnAfterCreated(self, DTEObject: hints.Incomplete) -> hints.Hresult:
        ...

    def GetProperties(self, PropertiesObject: hints.Incomplete) -> hints.Incomplete:
        ...

    def OnOK(self) -> hints.Hresult:
        ...

    def OnCancel(self) -> hints.Hresult:
        ...

    def OnHelp(self) -> hints.Hresult:
        ...

class CommandBarEvents(CoClass):
    """The CommandBarEvents object triggers an event when a control on the command bar is clicked."""
    _reg_clsid_ = GUID('{BFD4B2B2-9EEC-4DB8-ABA0-AC316F4C7328}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class TaskItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of all items in the Task List."""
    _case_insensitive_ = True
    _iid_ = GUID('{4B51103D-513C-4773-B56A-354D0928FD04}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'TaskList':
        ...
    Parent = hints.normal_property(_get_Parent)

    def Item(self, index: hints.Incomplete) -> 'TaskItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Category: hints.Incomplete, SubCategory: hints.Incomplete, Description: hints.Incomplete, Priority: hints.Incomplete=..., Icon: hints.Incomplete=..., Checkable: hints.Incomplete=..., File: hints.Incomplete=..., Line: hints.Incomplete=..., CanUserDelete: hints.Incomplete=..., FlushItem: hints.Incomplete=...) -> 'TaskItem':
        ...

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def ForceItemsToTaskList(self) -> hints.Hresult:
        ...

class TaskList(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The object representing the Task List."""
    _case_insensitive_ = True
    _iid_ = GUID('{4E4F0569-E16A-4DA1-92DE-10882A4DDD8C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_DefaultCommentToken(self) -> hints.Incomplete:
        ...
    DefaultCommentToken = hints.normal_property(_get_DefaultCommentToken)

    def _get_TaskItems(self) -> 'TaskItems':
        ...
    TaskItems = hints.normal_property(_get_TaskItems)

    def _get_SelectedItems(self) -> hints.Incomplete:
        ...
    SelectedItems = hints.normal_property(_get_SelectedItems)

class TaskItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An individual item within the task list."""
    _case_insensitive_ = True
    _iid_ = GUID('{58E4D419-6B8C-4C63-92DE-70161CD95890}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'TaskItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Category(self) -> hints.Incomplete:
        ...
    Category = hints.normal_property(_get_Category)

    def _get_SubCategory(self) -> hints.Incomplete:
        ...
    SubCategory = hints.normal_property(_get_SubCategory)

    def _get_Priority(self) -> hints.Incomplete:
        ...

    def _set_Priority(self, pPriority: hints.Incomplete) -> hints.Hresult:
        ...
    Priority = hints.normal_property(_get_Priority, _set_Priority)

    def _get_Description(self) -> hints.Incomplete:
        ...

    def _set_Description(self, pDescription: hints.Incomplete) -> hints.Hresult:
        ...
    Description = hints.normal_property(_get_Description, _set_Description)

    def _get_FileName(self) -> hints.Incomplete:
        ...

    def _set_FileName(self, pFileName: hints.Incomplete) -> hints.Hresult:
        ...
    FileName = hints.normal_property(_get_FileName, _set_FileName)

    def _get_IsSettable(self, Column: hints.Incomplete) -> hints.Incomplete:
        ...
    IsSettable = hints.named_property('IsSettable', _get_IsSettable)

    def _get_Line(self) -> hints.Incomplete:
        ...

    def _set_Line(self, pLine: hints.Incomplete) -> hints.Hresult:
        ...
    Line = hints.normal_property(_get_Line, _set_Line)

    def _get_Displayed(self) -> hints.Incomplete:
        ...
    Displayed = hints.normal_property(_get_Displayed)

    def _get_Checked(self) -> hints.Incomplete:
        ...

    def _set_Checked(self, pChecked: hints.Incomplete) -> hints.Hresult:
        ...
    Checked = hints.normal_property(_get_Checked, _set_Checked)

    def Navigate(self) -> hints.Hresult:
        ...

    def Delete(self) -> hints.Hresult:
        ...

    def Select(self) -> hints.Hresult:
        ...

class _TaskListEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{6BC8C372-C6F0-4BE6-B255-827AC190BF71}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_TaskListEvents(self) -> hints.Incomplete:
        ...
    TaskListEvents = hints.normal_property(_get_TaskListEvents)

class Process(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate Processes."""
    _case_insensitive_ = True
    _iid_ = GUID('{5C5A0070-F396-4E37-A82A-1B767E272DF9}')
    _idlflags_ = ['dual', 'oleautomation']

    def Attach(self) -> hints.Hresult:
        ...

    def Detach(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Break(self, WaitForBreakMode: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Terminate(self, WaitForBreakOrEnd: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_ProcessID(self) -> hints.Incomplete:
        ...
    ProcessID = hints.normal_property(_get_ProcessID)

    def _get_Programs(self) -> 'Programs':
        ...
    Programs = hints.normal_property(_get_Programs)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Processes':
        ...
    Collection = hints.normal_property(_get_Collection)

class Program(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate Programs."""
    _case_insensitive_ = True
    _iid_ = GUID('{6A38D87C-BBA0-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Process(self) -> 'Process':
        ...
    Process = hints.normal_property(_get_Process)

    def _get_Threads(self) -> 'Threads':
        ...
    Threads = hints.normal_property(_get_Threads)

    def _get_IsBeingDebugged(self) -> hints.Incomplete:
        ...
    IsBeingDebugged = hints.normal_property(_get_IsBeingDebugged)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Programs':
        ...
    Collection = hints.normal_property(_get_Collection)

class Thread(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate Threads."""
    _case_insensitive_ = True
    _iid_ = GUID('{9407F466-BBA1-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Freeze(self) -> hints.Hresult:
        ...

    def Thaw(self) -> hints.Hresult:
        ...

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_SuspendCount(self) -> hints.Incomplete:
        ...
    SuspendCount = hints.normal_property(_get_SuspendCount)

    def _get_ID(self) -> hints.Incomplete:
        ...
    ID = hints.normal_property(_get_ID)

    def _get_StackFrames(self) -> 'StackFrames':
        ...
    StackFrames = hints.normal_property(_get_StackFrames)

    def _get_Program(self) -> 'Program':
        ...
    Program = hints.normal_property(_get_Program)

    def _get_IsAlive(self) -> hints.Incomplete:
        ...
    IsAlive = hints.normal_property(_get_IsAlive)

    def _get_Priority(self) -> hints.Incomplete:
        ...
    Priority = hints.normal_property(_get_Priority)

    def _get_Location(self) -> hints.Incomplete:
        ...
    Location = hints.normal_property(_get_Location)

    def _get_IsFrozen(self) -> hints.Incomplete:
        ...
    IsFrozen = hints.normal_property(_get_IsFrozen)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Threads':
        ...
    Collection = hints.normal_property(_get_Collection)

class StackFrame(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate stack-frames.  Essentially a stack frame is a function-call."""
    _case_insensitive_ = True
    _iid_ = GUID('{1342D0D8-BBA3-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_FunctionName(self) -> hints.Incomplete:
        ...
    FunctionName = hints.normal_property(_get_FunctionName)

    def _get_ReturnType(self) -> hints.Incomplete:
        ...
    ReturnType = hints.normal_property(_get_ReturnType)

    def _get_Locals(self) -> 'Expressions':
        ...
    Locals = hints.normal_property(_get_Locals)

    def _get_Arguments(self) -> 'Expressions':
        ...
    Arguments = hints.normal_property(_get_Arguments)

    def _get_Module(self) -> hints.Incomplete:
        ...
    Module = hints.normal_property(_get_Module)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Thread':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'StackFrames':
        ...
    Collection = hints.normal_property(_get_Collection)
vsViewKindAny = '{FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF}'
vsViewKindPrimary = '{00000000-0000-0000-0000-000000000000}'

class FontsAndColorsItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of objects detailing the color, appearance, and other attributes of an item."""
    _case_insensitive_ = True
    _iid_ = GUID('{F25AE7E6-1460-4BA4-8E5E-BBBE746DE353}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'ColorableItems':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Windows(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents window(s) in the development environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{2294311A-B7BC-4789-B365-1C15FF2CD17C}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Window':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def CreateToolWindow(self, AddInInst: hints.Incomplete, ProgID: hints.Incomplete, Caption: hints.Incomplete, GuidPosition: hints.Incomplete, DocObj: hints.Incomplete) -> tuple[hints.Incomplete, 'Window']:
        ...

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def CreateLinkedWindowFrame(self, Window1: hints.Incomplete, Window2: hints.Incomplete, Link: hints.Incomplete) -> 'Window':
        ...

class AddIn(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides information about an add-in to other Add-in objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{53A87FA1-CE93-48BF-958B-C6DA793C5028}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Description(self) -> hints.Incomplete:
        ...

    def _set_Description(self, lpbstr: hints.Incomplete) -> hints.Hresult:
        ...
    Description = hints.normal_property(_get_Description, _set_Description)

    def _get_Collection(self) -> 'AddIns':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_ProgID(self) -> hints.Incomplete:
        ...
    ProgID = hints.normal_property(_get_ProgID)

    def _get_Guid(self) -> hints.Incomplete:
        ...
    Guid = hints.normal_property(_get_Guid)

    def _get_Connected(self) -> hints.Incomplete:
        ...

    def _set_Connected(self, lpfConnect: hints.Incomplete) -> hints.Hresult:
        ...
    Connected = hints.normal_property(_get_Connected, _set_Connected)

    def _get_Object(self) -> hints.Incomplete:
        ...

    def _set_Object(self, lppdisp: hints.Incomplete) -> hints.Hresult:
        ...
    Object = hints.normal_property(_get_Object, _set_Object)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def Remove(self) -> hints.Hresult:
        ...

    def _get_SatelliteDllPath(self) -> hints.Incomplete:
        ...
    SatelliteDllPath = hints.normal_property(_get_SatelliteDllPath)

class _EnvironmentProjectsAndSolution(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{478F06D4-5D57-473F-9B74-5F8E88EFA5E7}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_OnRunOrPreview(self) -> hints.Incomplete:
        ...

    def _set_OnRunOrPreview(self, pbld: hints.Incomplete) -> hints.Hresult:
        ...
    OnRunOrPreview = hints.normal_property(_get_OnRunOrPreview, _set_OnRunOrPreview)

    def _get_ProjectsLocation(self) -> hints.Incomplete:
        ...

    def _set_ProjectsLocation(self, pLocation: hints.Incomplete) -> hints.Hresult:
        ...
    ProjectsLocation = hints.normal_property(_get_ProjectsLocation, _set_ProjectsLocation)

    def _get_ShowOutputWindowBeforeBuild(self) -> hints.Incomplete:
        ...

    def _set_ShowOutputWindowBeforeBuild(self, pfshow: hints.Incomplete) -> hints.Hresult:
        ...
    ShowOutputWindowBeforeBuild = hints.normal_property(_get_ShowOutputWindowBeforeBuild, _set_ShowOutputWindowBeforeBuild)

    def _get_ShowTaskListAfterBuild(self) -> hints.Incomplete:
        ...

    def _set_ShowTaskListAfterBuild(self, pfshow: hints.Incomplete) -> hints.Hresult:
        ...
    ShowTaskListAfterBuild = hints.normal_property(_get_ShowTaskListAfterBuild, _set_ShowTaskListAfterBuild)

class Breakpoints(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Breakpoint objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{25968106-BAFB-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Breakpoint':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Function: hints.Incomplete=..., File: hints.Incomplete=..., Line: hints.Incomplete=..., Column: hints.Incomplete=..., Condition: hints.Incomplete=..., ConditionType: hints.Incomplete=..., Language: hints.Incomplete=..., Data: hints.Incomplete=..., DataCount: hints.Incomplete=..., Address: hints.Incomplete=..., HitCount: hints.Incomplete=..., HitCountType: hints.Incomplete=...) -> 'Breakpoints':
        ...

class Languages(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Language objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{A4F4246C-C131-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Language':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Breakpoint(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to manipulate a breakpoint."""
    _case_insensitive_ = True
    _iid_ = GUID('{11C5114C-BB00-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Delete(self) -> hints.Hresult:
        ...

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, Name: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_LocationType(self) -> hints.Incomplete:
        ...
    LocationType = hints.normal_property(_get_LocationType)

    def _get_FunctionName(self) -> hints.Incomplete:
        ...
    FunctionName = hints.normal_property(_get_FunctionName)

    def _get_FunctionLineOffset(self) -> hints.Incomplete:
        ...
    FunctionLineOffset = hints.normal_property(_get_FunctionLineOffset)

    def _get_FunctionColumnOffset(self) -> hints.Incomplete:
        ...
    FunctionColumnOffset = hints.normal_property(_get_FunctionColumnOffset)

    def _get_File(self) -> hints.Incomplete:
        ...
    File = hints.normal_property(_get_File)

    def _get_FileLine(self) -> hints.Incomplete:
        ...
    FileLine = hints.normal_property(_get_FileLine)

    def _get_FileColumn(self) -> hints.Incomplete:
        ...
    FileColumn = hints.normal_property(_get_FileColumn)

    def _get_ConditionType(self) -> hints.Incomplete:
        ...
    ConditionType = hints.normal_property(_get_ConditionType)

    def _get_Condition(self) -> hints.Incomplete:
        ...
    Condition = hints.normal_property(_get_Condition)

    def _get_Language(self) -> hints.Incomplete:
        ...
    Language = hints.normal_property(_get_Language)

    def _get_HitCountType(self) -> hints.Incomplete:
        ...
    HitCountType = hints.normal_property(_get_HitCountType)

    def _get_HitCountTarget(self) -> hints.Incomplete:
        ...
    HitCountTarget = hints.normal_property(_get_HitCountTarget)

    def _get_Enabled(self) -> hints.Incomplete:
        ...

    def _set_Enabled(self, Enabled: hints.Incomplete) -> hints.Hresult:
        ...
    Enabled = hints.normal_property(_get_Enabled, _set_Enabled)

    def _get_Tag(self) -> hints.Incomplete:
        ...

    def _set_Tag(self, Tag: hints.Incomplete) -> hints.Hresult:
        ...
    Tag = hints.normal_property(_get_Tag, _set_Tag)

    def _get_CurrentHits(self) -> hints.Incomplete:
        ...
    CurrentHits = hints.normal_property(_get_CurrentHits)

    def _get_Program(self) -> 'Program':
        ...
    Program = hints.normal_property(_get_Program)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Breakpoint':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Breakpoints':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Children(self) -> 'Breakpoints':
        ...
    Children = hints.normal_property(_get_Children)

    def ResetHitCount(self) -> hints.Hresult:
        ...

class Processes(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Process objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{9F379969-5EAC-4A54-B2BC-6946CFFB56EF}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Process':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)
vsViewKindTextView = '{7651A703-06E5-11D1-8EBD-00A0C90F26EA}'
vsViewKindDesigner = '{7651A702-06E5-11D1-8EBD-00A0C90F26EA}'

class Macros(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object allowing access to the macro recorder."""
    _case_insensitive_ = True
    _iid_ = GUID('{F9F99155-6D4D-49B1-AD63-C78C3E8A5916}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_IsRecording(self) -> hints.Incomplete:
        ...
    IsRecording = hints.normal_property(_get_IsRecording)

    def EmitMacroCode(self, Code: hints.Incomplete) -> hints.Hresult:
        ...

    def Pause(self) -> hints.Hresult:
        ...

    def Resume(self) -> hints.Hresult:
        ...
vsTaskCategoryHTML = 'HTML'
vsDocumentKindText = '{8E7B96A8-E33D-11D0-A6D5-00C04FB67F6A}'
vsDocumentKindBinary = '{25834150-CD7E-11D0-92DF-00A0C9138C45}'

class ContextAttributes(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{33C5EBB8-244E-449D-9CEE-FAD70A774E59}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'ContextAttribute':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, AttributeName: hints.Incomplete, AttributeValue: hints.Incomplete, Type: hints.Incomplete) -> 'ContextAttribute':
        ...

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_HighPriorityAttributes(self) -> 'ContextAttributes':
        ...
    HighPriorityAttributes = hints.normal_property(_get_HighPriorityAttributes)

    def Refresh(self) -> hints.Hresult:
        ...
vsDocumentKindHTML = '{C76D83F8-A489-11D0-8195-00A0C91BBEE3}'

class _FontsAndColors(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{256068F6-1ADD-4F7B-BA76-571314C413AD}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_FontFamily(self) -> hints.Incomplete:
        ...

    def _set_FontFamily(self, pFamily: hints.Incomplete) -> hints.Hresult:
        ...
    FontFamily = hints.normal_property(_get_FontFamily, _set_FontFamily)

    def _get_FontCharacterSet(self) -> hints.Incomplete:
        ...

    def _set_FontCharacterSet(self, pFontCharSet: hints.Incomplete) -> hints.Hresult:
        ...
    FontCharacterSet = hints.normal_property(_get_FontCharacterSet, _set_FontCharacterSet)

    def _get_FontSize(self) -> hints.Incomplete:
        ...

    def _set_FontSize(self, pSize: hints.Incomplete) -> hints.Hresult:
        ...
    FontSize = hints.normal_property(_get_FontSize, _set_FontSize)

    def _get_FontsAndColorsItems(self) -> 'FontsAndColorsItems':
        ...
    FontsAndColorsItems = hints.normal_property(_get_FontsAndColorsItems)
vsDocumentKindResource = '{00000000-0000-0000-0000-000000000000}'

class Programs(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Program objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{DC6A118A-BBAB-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Program':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class BuildEvents(CoClass):
    """Provides events for solution builds."""
    _reg_clsid_ = GUID('{D83D60E3-229F-4660-8DD0-28B629EEDCDA}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _BuildEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides events for solution builds."""
    _case_insensitive_ = True
    _iid_ = GUID('{794A2BA5-FFA6-4FC5-BF13-957B2C22EDD7}')
    _idlflags_ = ['oleautomation']

class _dispBuildEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{1926364E-6B90-46CB-A44D-8A80FB11ACD9}')
    _idlflags_ = []
    _methods_ = []

    def OnBuildBegin(self, Scope: hints.Incomplete, Action: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnBuildDone(self, Scope: hints.Incomplete, Action: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnBuildProjConfigBegin(self, Project: hints.Incomplete, ProjectConfig: hints.Incomplete, Platform: hints.Incomplete, SolutionConfig: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def OnBuildProjConfigDone(self, Project: hints.Incomplete, ProjectConfig: hints.Incomplete, Platform: hints.Incomplete, SolutionConfig: hints.Incomplete, Success: hints.Incomplete, /) -> hints.Incomplete:
        ...

class _EnvironmentKeyboard(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{9C722678-490D-408F-98AE-B6B9A68AA45D}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_Scheme(self) -> hints.Incomplete:
        ...

    def _set_Scheme(self, pbstr: hints.Incomplete) -> hints.Hresult:
        ...
    Scheme = hints.normal_property(_get_Scheme, _set_Scheme)

class _EnvironmentDocuments(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{76ED1C48-ED86-4E9E-ACF8-A40E765DAF25}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_ReuseSavedActiveDocWindow(self) -> hints.Incomplete:
        ...

    def _set_ReuseSavedActiveDocWindow(self, pReuse: hints.Incomplete) -> hints.Hresult:
        ...
    ReuseSavedActiveDocWindow = hints.normal_property(_get_ReuseSavedActiveDocWindow, _set_ReuseSavedActiveDocWindow)

    def _get_DetectFileChangesOutsideIDE(self) -> hints.Incomplete:
        ...

    def _set_DetectFileChangesOutsideIDE(self, pfAutoRead: hints.Incomplete) -> hints.Hresult:
        ...
    DetectFileChangesOutsideIDE = hints.normal_property(_get_DetectFileChangesOutsideIDE, _set_DetectFileChangesOutsideIDE)

    def _get_AutoloadExternalChanges(self) -> hints.Incomplete:
        ...

    def _set_AutoloadExternalChanges(self, pfAutoload: hints.Incomplete) -> hints.Hresult:
        ...
    AutoloadExternalChanges = hints.normal_property(_get_AutoloadExternalChanges, _set_AutoloadExternalChanges)

    def _get_InitializeOpenFileFromCurrentDocument(self) -> hints.Incomplete:
        ...

    def _set_InitializeOpenFileFromCurrentDocument(self, pfInit: hints.Incomplete) -> hints.Hresult:
        ...
    InitializeOpenFileFromCurrentDocument = hints.normal_property(_get_InitializeOpenFileFromCurrentDocument, _set_InitializeOpenFileFromCurrentDocument)

    def _get_MiscFilesProjectSavesLastNItems(self) -> hints.Incomplete:
        ...

    def _set_MiscFilesProjectSavesLastNItems(self, plCount: hints.Incomplete) -> hints.Hresult:
        ...
    MiscFilesProjectSavesLastNItems = hints.normal_property(_get_MiscFilesProjectSavesLastNItems, _set_MiscFilesProjectSavesLastNItems)

    def _get_FindReplaceShowMessageBoxes(self) -> hints.Incomplete:
        ...

    def _set_FindReplaceShowMessageBoxes(self, pShow: hints.Incomplete) -> hints.Hresult:
        ...
    FindReplaceShowMessageBoxes = hints.normal_property(_get_FindReplaceShowMessageBoxes, _set_FindReplaceShowMessageBoxes)

    def _get_FindReplaceInitializeFromEditor(self) -> hints.Incomplete:
        ...

    def _set_FindReplaceInitializeFromEditor(self, pShow: hints.Incomplete) -> hints.Hresult:
        ...
    FindReplaceInitializeFromEditor = hints.normal_property(_get_FindReplaceInitializeFromEditor, _set_FindReplaceInitializeFromEditor)

class ItemOperations(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object for performing common file actions."""
    _case_insensitive_ = True
    _iid_ = GUID('{D5DBE57B-C074-4E95-B015-ABEEAA391693}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def OpenFile(self, FileName: hints.Incomplete, ViewKind: hints.Incomplete=...) -> 'Window':
        ...

    def NewFile(self, Item: hints.Incomplete=..., Name: hints.Incomplete=..., ViewKind: hints.Incomplete=...) -> 'Window':
        ...

    def IsFileOpen(self, FileName: hints.Incomplete, ViewKind: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def AddExistingItem(self, FileName: hints.Incomplete) -> 'ProjectItem':
        ...

    def AddNewItem(self, Item: hints.Incomplete=..., Name: hints.Incomplete=...) -> 'ProjectItem':
        ...

    def Navigate(self, URL: hints.Incomplete=..., Options: hints.Incomplete=...) -> 'Window':
        ...

    def _get_PromptToSave(self) -> hints.Incomplete:
        ...
    PromptToSave = hints.normal_property(_get_PromptToSave)

class SelectedItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents selected project(s) or project item(s)."""
    _case_insensitive_ = True
    _iid_ = GUID('{049D2CDF-3731-4CB6-A233-BE97BCE922D3}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Collection(self) -> 'SelectedItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Project(self) -> 'Project':
        ...
    Project = hints.normal_property(_get_Project)

    def _get_ProjectItem(self) -> 'ProjectItem':
        ...
    ProjectItem = hints.normal_property(_get_ProjectItem)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_InfoCount(self) -> hints.Incomplete:
        ...
    InfoCount = hints.normal_property(_get_InfoCount)

    def _get_Info(self, index: hints.Incomplete) -> hints.Incomplete:
        ...
    Info = hints.named_property('Info', _get_Info)

class SelectedItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents selected project(s) or project item(s)."""
    _case_insensitive_ = True
    _iid_ = GUID('{6CAA67CF-43AE-4184-AAAB-0200DDF6B240}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'SelectedItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_MultiSelect(self) -> hints.Incomplete:
        ...
    MultiSelect = hints.normal_property(_get_MultiSelect)

    def _get_SelectionContainer(self) -> 'SelectionContainer':
        ...
    SelectionContainer = hints.normal_property(_get_SelectionContainer)

class _EnvironmentFontsAndColors(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{F809CAB6-2C9F-41F2-A5AF-E26FB80E62AD}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

class SolutionBuild(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object used to build, clean, deploy, etc. the currently active SolutionConfiguration."""
    _case_insensitive_ = True
    _iid_ = GUID('{A3C1C40C-9218-4D4C-9DAA-075F64F6922C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_Solution', hints.FirstComItfOf['Solution']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_ActiveConfiguration(self) -> 'SolutionConfiguration':
        ...
    ActiveConfiguration = hints.normal_property(_get_ActiveConfiguration)

    def _get_BuildDependencies(self) -> 'BuildDependencies':
        ...
    BuildDependencies = hints.normal_property(_get_BuildDependencies)

    def _get_BuildState(self) -> hints.Incomplete:
        ...
    BuildState = hints.normal_property(_get_BuildState)

    def _get_LastBuildInfo(self) -> hints.Incomplete:
        ...
    LastBuildInfo = hints.normal_property(_get_LastBuildInfo)

    def _get_StartupProjects(self) -> hints.Incomplete:
        ...

    def _set_StartupProjects(self, pProject: hints.Incomplete) -> hints.Hresult:
        ...
    StartupProjects = hints.normal_property(_get_StartupProjects, _set_StartupProjects)

    def Build(self, WaitForBuildToFinish: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Debug(self) -> hints.Hresult:
        ...

    def Deploy(self, WaitForDeployToFinish: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Clean(self, WaitForCleanToFinish: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Run(self) -> hints.Hresult:
        ...

    def _get_SolutionConfigurations(self) -> 'SolutionConfigurations':
        ...
    SolutionConfigurations = hints.normal_property(_get_SolutionConfigurations)

    def BuildProject(self, SolutionConfiguration: hints.Incomplete, ProjectUniqueName: hints.Incomplete) -> hints.Hresult:
        ...

class SolutionConfiguration(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object defining a set of which projects and it's configuration should be built."""
    _case_insensitive_ = True
    _iid_ = GUID('{60AAAD75-CB8D-4C62-9959-24D6A6A50DE7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'SolutionConfigurations':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_SolutionContexts(self) -> 'SolutionContexts':
        ...
    SolutionContexts = hints.normal_property(_get_SolutionContexts)

    def Delete(self) -> hints.Hresult:
        ...

    def Activate(self) -> hints.Hresult:
        ...

class BuildDependencies(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of projects that must be built before the owning project can be built."""
    _case_insensitive_ = True
    _iid_ = GUID('{EAD260EB-1E5B-450A-B628-4CFADA11B4A1}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'SolutionBuild':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'BuildDependency':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class SolutionConfigurations(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of defined SolutionConfiguration objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{23E78ED7-C9E1-462D-8BC6-366003486ED9}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'SolutionConfiguration':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'SolutionBuild':
        ...
    Parent = hints.normal_property(_get_Parent)

    def Add(self, NewName: hints.Incomplete, ExistingName: hints.Incomplete, Propagate: hints.Incomplete) -> 'SolutionConfiguration':
        ...

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class Command(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents a command in the environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{5FE10FB0-91A1-4E55-BAAA-ECCAE5CCEB94}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Collection(self) -> 'Commands':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Guid(self) -> hints.Incomplete:
        ...
    Guid = hints.normal_property(_get_Guid)

    def _get_ID(self) -> hints.Incomplete:
        ...
    ID = hints.normal_property(_get_ID)

    def _get_IsAvailable(self) -> hints.Incomplete:
        ...
    IsAvailable = hints.normal_property(_get_IsAvailable)

    def AddControl(self, Owner: hints.Incomplete, Position: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def Delete(self) -> hints.Hresult:
        ...

    def _get_Bindings(self) -> hints.Incomplete:
        ...

    def _set_Bindings(self, pVar: hints.Incomplete) -> hints.Hresult:
        ...
    Bindings = hints.normal_property(_get_Bindings, _set_Bindings)

    def _get_LocalizedName(self) -> hints.Incomplete:
        ...
    LocalizedName = hints.normal_property(_get_LocalizedName)

class Commands(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents commands in the environment."""
    _case_insensitive_ = True
    _iid_ = GUID('{E6B96CAC-B8C7-40AE-B705-5C81878C4A9E}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def Add(self, Guid: hints.Incomplete, ID: hints.Incomplete, Control: hints.Incomplete) -> hints.Hresult:
        ...

    def Raise(self, Guid: hints.Incomplete, ID: hints.Incomplete, CustomIn: hints.Incomplete, CustomOut: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def CommandInfo(self, CommandBarControl: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Item(self, index: hints.Incomplete, ID: hints.Incomplete=...) -> 'Command':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def AddNamedCommand(self, AddInInstance: hints.Incomplete, Name: hints.Incomplete, ButtonText: hints.Incomplete, Tooltip: hints.Incomplete, MSOButton: hints.Incomplete, Bitmap: hints.Incomplete=..., ContextUIGUIDs: hints.Incomplete=..., vsCommandDisabledFlagsValue: hints.Incomplete=...) -> 'Command':
        ...

    def AddCommandBar(self, Name: hints.Incomplete, Type: hints.Incomplete, CommandBarParent: hints.Incomplete=..., Position: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def RemoveCommandBar(self, CommandBar: hints.Incomplete) -> hints.Hresult:
        ...

class ToolBox(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing the tool box window."""
    _case_insensitive_ = True
    _iid_ = GUID('{56FCD5AF-7F17-4C5C-AA8D-AE2BB2DDBF38}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_ActiveTab(self) -> 'ToolBoxTab':
        ...
    ActiveTab = hints.normal_property(_get_ActiveTab)

    def _get_ToolBoxTabs(self) -> 'ToolBoxTabs':
        ...
    ToolBoxTabs = hints.normal_property(_get_ToolBoxTabs)

class ToolBoxTab(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """An individual tab on the tool box."""
    _case_insensitive_ = True
    _iid_ = GUID('{CE2DEF9E-3387-4BF2-967B-A1F7F70DF325}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pName: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_Collection(self) -> 'ToolBoxTabs':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def Activate(self) -> hints.Hresult:
        ...

    def Delete(self) -> hints.Hresult:
        ...

    def _get_ToolBoxItems(self) -> 'ToolBoxItems':
        ...
    ToolBoxItems = hints.normal_property(_get_ToolBoxItems)

    def _get_ListView(self) -> hints.Incomplete:
        ...

    def _set_ListView(self, pListView: hints.Incomplete) -> hints.Hresult:
        ...
    ListView = hints.normal_property(_get_ListView, _set_ListView)

class ToolBoxTabs(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of all pages on the tool box."""
    _case_insensitive_ = True
    _iid_ = GUID('{CF177B52-4F2F-42A0-8DA3-CE78679A0D2D}')
    _idlflags_ = ['dual', 'oleautomation']

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'ToolBoxTab':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'ToolBox':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Name: hints.Incomplete) -> 'ToolBoxTab':
        ...

class _EnvironmentTaskList(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{4BC18A5B-DBB6-4AF5-A443-2E3F19365304}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_ConfirmTaskDeletion(self) -> hints.Incomplete:
        ...

    def _set_ConfirmTaskDeletion(self, pConfirm: hints.Incomplete) -> hints.Hresult:
        ...
    ConfirmTaskDeletion = hints.normal_property(_get_ConfirmTaskDeletion, _set_ConfirmTaskDeletion)

    def _get_WarnOnAddingHiddenItem(self) -> hints.Incomplete:
        ...

    def _set_WarnOnAddingHiddenItem(self, pWarn: hints.Incomplete) -> hints.Hresult:
        ...
    WarnOnAddingHiddenItem = hints.normal_property(_get_WarnOnAddingHiddenItem, _set_WarnOnAddingHiddenItem)

    def _get_CommentTokens(self) -> hints.Incomplete:
        ...

    def _set_CommentTokens(self, pTokens: hints.Incomplete) -> hints.Hresult:
        ...
    CommentTokens = hints.normal_property(_get_CommentTokens, _set_CommentTokens)

class _dispSelectionEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{DEEB28B3-23E6-11D1-AE5C-00A0C90F26F4}')
    _idlflags_ = []
    _methods_ = []

    def OnChange(self) -> hints.Incomplete:
        ...

class Language(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Used to examine and manipulate Language objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{B3CCFA68-C145-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Collection(self) -> 'Languages':
        ...
    Collection = hints.normal_property(_get_Collection)

class IVsProfferCommands(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{8CC0CDE1-C16A-4749-99AF-6F7523C34A57}')
    _idlflags_ = ['hidden', 'restricted']

    def AddNamedCommand(self, pguidPackage: hints.Incomplete, pguidCmdGroup: hints.Incomplete, pszCmdNameCanonical: hints.Incomplete, pszCmdNameLocalized: hints.Incomplete, pszBtnText: hints.Incomplete, pszCmdTooltip: hints.Incomplete, pszSatelliteDLL: hints.Incomplete, dwBitmapResourceId: hints.Incomplete, dwBitmapImageIndex: hints.Incomplete, dwCmdFlagsDefault: hints.Incomplete, cUIContexts: hints.Incomplete, rgguidUIContexts: hints.Incomplete) -> hints.Incomplete:
        ...

    def RemoveNamedCommand(self, pszCmdNameCanonical: hints.Incomplete) -> hints.Hresult:
        ...

    def RenameNamedCommand(self, pszCmdNameCanonical: hints.Incomplete, pszCmdNameCanonicalNew: hints.Incomplete, pszCmdNameLocalizedNew: hints.Incomplete) -> hints.Hresult:
        ...

    def AddCommandBarControl(self, pszCmdNameCanonical: hints.Incomplete, pCmdBarParent: hints.Incomplete, dwIndex: hints.Incomplete, dwCmdType: hints.Incomplete) -> hints.Incomplete:
        ...

    def RemoveCommandBarControl(self, pCmdBarCtrl: hints.Incomplete) -> hints.Hresult:
        ...

    def AddCommandBar(self, pszCmdBarName: hints.Incomplete, dwType: hints.Incomplete, pCmdBarParent: hints.Incomplete, dwIndex: hints.Incomplete) -> hints.Incomplete:
        ...

    def RemoveCommandBar(self, pCmdBar: hints.Incomplete) -> hints.Hresult:
        ...

    def FindCommandBar(self, pToolbarSet: hints.Incomplete, pguidCmdGroup: hints.Incomplete, dwMenuId: hints.Incomplete) -> hints.Incomplete:
        ...
vsCMLanguageIDL = '{B5E9BD35-6D3E-4B5D-925E-8A43B79820B4}'

class SelectionEvents(CoClass):
    """Provides events for changes to a selection."""
    _reg_clsid_ = GUID('{AF37511E-9E9D-4234-A5A1-7584D290E061}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _SelectionEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides events for changes to a selection."""
    _case_insensitive_ = True
    _iid_ = GUID('{EB6783DB-1819-496D-84A4-3CFF883010F6}')
    _idlflags_ = ['oleautomation']
vsCMLanguageMC = '{B5E9BD36-6D3E-4B5D-925E-8A43B79820B4}'

class TextBuffer(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides access to the code associated with a project item."""
    _case_insensitive_ = True
    _iid_ = GUID('{F47DC7E7-84B6-474F-BB91-631640AA0560}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def AddFromString(self, String: hints.Incomplete, StartLine: hints.Incomplete=...) -> hints.Hresult:
        ...

    def AddFromFile(self, FileName: hints.Incomplete, StartLine: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_Lines(self, StartLine: hints.Incomplete, Count: hints.Incomplete) -> hints.Incomplete:
        ...
    Lines = hints.named_property('Lines', _get_Lines)

    def _get_CountOfLines(self) -> hints.Incomplete:
        ...
    CountOfLines = hints.normal_property(_get_CountOfLines)

    def DeleteLines(self, StartLine: hints.Incomplete, Count: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Find(self, Target: hints.Incomplete, StartLine: hints.Incomplete, StartColumn: hints.Incomplete, EndLine: hints.Incomplete, EndColumn: hints.Incomplete, WholeWord: hints.Incomplete=..., MatchCase: hints.Incomplete=..., PatternSearch: hints.Incomplete=...) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete, hints.Incomplete]:
        ...

class UndoContext(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Allows actions within the source editor to be undone as one atomic unit."""
    _case_insensitive_ = True
    _iid_ = GUID('{D8DEC44D-CAF2-4B39-A539-B91AE921BA92}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def Open(self, Name: hints.Incomplete, Strict: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Close(self) -> hints.Hresult:
        ...

    def SetAborted(self) -> hints.Hresult:
        ...

    def _get_IsStrict(self) -> hints.Incomplete:
        ...
    IsStrict = hints.normal_property(_get_IsStrict)

    def _get_IsAborted(self) -> hints.Incomplete:
        ...
    IsAborted = hints.normal_property(_get_IsAborted)

    def _get_IsOpen(self) -> hints.Incomplete:
        ...
    IsOpen = hints.normal_property(_get_IsOpen)

class ISupportVSProperties(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{6659ED14-2AB6-47F3-A890-00C8ABA43B84}')
    _idlflags_ = ['hidden', 'oleautomation']

    def NotifyPropertiesDelete(self) -> hints.Hresult:
        ...

class SelectionContainer(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Represents the selection context with objects that model the selection below the project item level."""
    _case_insensitive_ = True
    _iid_ = GUID('{02273422-8DD4-4A9F-8A8B-D70443D510F4}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> hints.Incomplete:
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Parent(self) -> 'SelectedItems':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)
vsProjectItemKindPhysicalFolder = '{6BB5F8EF-4483-11D3-8BCF-00C04F8EC28C}'
vsProjectItemKindVirtualFolder = '{6BB5F8F0-4483-11D3-8BCF-00C04F8EC28C}'

class _OutputWindowEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """The OutputWindowEvents object triggers events about the Output Window."""
    _case_insensitive_ = True
    _iid_ = GUID('{0A3546A8-6840-11D2-97C1-00C04FB6C6FF}')
    _idlflags_ = ['oleautomation']

class IExtenderSite(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Site Object for an Automation Extender."""
    _case_insensitive_ = True
    _iid_ = GUID('{E57C510B-968B-4A3C-A467-EE4013157DC9}')
    _idlflags_ = ['dual', 'oleautomation']

    def NotifyDelete(self, Cookie: hints.Incomplete) -> hints.Hresult:
        ...

    def GetObject(self, Name: hints.Incomplete=...) -> hints.Incomplete:
        ...
vsProjectItemKindSubProject = '{EA6618E8-6E24-4528-94BE-6889FE16485C}'

class BuildDependency(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object defining which projects must be built before the owning project can be built."""
    _case_insensitive_ = True
    _iid_ = GUID('{9C5CEAAC-062F-4434-A2ED-78AB4D6134FE}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'BuildDependencies':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Project(self) -> 'Project':
        ...
    Project = hints.normal_property(_get_Project)

    def _get_RequiredProjects(self) -> hints.Incomplete:
        ...
    RequiredProjects = hints.normal_property(_get_RequiredProjects)

    def AddProject(self, ProjectUniqueName: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveProject(self, ProjectUniqueName: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveAllProjects(self) -> hints.Hresult:
        ...
vsext_vk_Primary = '{00000000-0000-0000-0000-000000000000}'
vsext_vk_Debugging = '{7651A700-06E5-11D1-8EBD-00A0C90F26EA}'
vsext_vk_Code = '{7651A701-06E5-11D1-8EBD-00A0C90F26EA}'
vsCMLanguageVB = '{B5E9BD33-6D3E-4B5D-925E-8A43B79820B4}'
vsext_vk_Designer = '{7651A702-06E5-11D1-8EBD-00A0C90F26EA}'
vsext_vk_TextView = '{7651A703-06E5-11D1-8EBD-00A0C90F26EA}'
vsext_wk_TaskList = '{4A9B7E51-AA16-11D0-A8C5-00A0C921A4D2}'

class SolutionContexts(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of SolutionContext objects within a SolutionConfiguration object."""
    _case_insensitive_ = True
    _iid_ = GUID('{0685B546-FB84-4917-AB98-98D40F892D61}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'SolutionConfiguration':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'SolutionContext':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)
vsext_wk_Toolbox = '{B1E99781-AB81-11D0-B683-00AA00A3EE26}'
vsext_wk_CallStackWindow = '{0504FF91-9D61-11D0-A794-00A0C9110051}'
vsext_wk_ThreadWindow = '{E62CE6A0-B439-11D0-A79D-00A0C9110051}'
vsCMLanguageCSharp = '{B5E9BD34-6D3E-4B5D-925E-8A43B79820B4}'
vsext_wk_LocalsWindow = '{4A18F9D0-B838-11D0-93EB-00A0C90F2734}'
vsext_wk_AutoLocalsWindow = '{F2E84780-2AF1-11D1-A7FA-00A0C9110051}'
vsext_wk_WatchWindow = '{90243340-BD7A-11D0-93EF-00A0C90F2734}'
vsext_wk_ImmedWindow = '{98731960-965C-11D0-A78F-00A0C9110051}'

class ContextAttribute(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{1A6E2CB3-B897-42EB-96BE-FF0FDB65DB2F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'ContextAttributes':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Values(self) -> hints.Incomplete:
        ...
    Values = hints.normal_property(_get_Values)

    def Remove(self) -> hints.Hresult:
        ...
vsext_wk_PropertyBrowser = '{EEFA5220-E298-11D0-8F78-00A0C9110057}'
vsext_wk_SProjectWindow = '{3AE79031-E1BC-11D0-8F78-00A0C9110057}'

class Events(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Allows access to all events in the extensibility model."""
    _case_insensitive_ = True
    _iid_ = GUID('{134170F8-93B1-42DD-9F89-A2AC7010BA07}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_CommandBarEvents(self, CommandBarControl: hints.Incomplete) -> hints.Incomplete:
        ...
    CommandBarEvents = hints.named_property('CommandBarEvents', _get_CommandBarEvents)

    def _get_CommandEvents(self, Guid: hints.Incomplete=..., ID: hints.Incomplete=...) -> hints.Annotated['_CommandEvents', hints.FirstComItfOf['CommandEvents']]:
        ...
    CommandEvents = hints.named_property('CommandEvents', _get_CommandEvents)

    def _get_SelectionEvents(self) -> hints.Annotated['_SelectionEvents', hints.FirstComItfOf['SelectionEvents']]:
        ...
    SelectionEvents = hints.normal_property(_get_SelectionEvents)

    def _get_SolutionEvents(self) -> hints.Annotated['_SolutionEvents', hints.FirstComItfOf['SolutionEvents']]:
        ...
    SolutionEvents = hints.normal_property(_get_SolutionEvents)

    def _get_BuildEvents(self) -> hints.Annotated['_BuildEvents', hints.FirstComItfOf['BuildEvents']]:
        ...
    BuildEvents = hints.normal_property(_get_BuildEvents)

    def _get_WindowEvents(self, WindowFilter: hints.Incomplete=...) -> hints.Annotated['_WindowEvents', hints.FirstComItfOf['WindowEvents']]:
        ...
    WindowEvents = hints.named_property('WindowEvents', _get_WindowEvents)

    def _get_OutputWindowEvents(self, Pane: hints.Incomplete=...) -> hints.Annotated['_OutputWindowEvents', hints.FirstComItfOf['OutputWindowEvents']]:
        ...
    OutputWindowEvents = hints.named_property('OutputWindowEvents', _get_OutputWindowEvents)

    def _get_FindEvents(self) -> hints.Annotated['_FindEvents', hints.FirstComItfOf['FindEvents']]:
        ...
    FindEvents = hints.normal_property(_get_FindEvents)

    def _get_TaskListEvents(self, Filter: hints.Incomplete=...) -> hints.Annotated['_TaskListEvents', hints.FirstComItfOf['TaskListEvents']]:
        ...
    TaskListEvents = hints.named_property('TaskListEvents', _get_TaskListEvents)

    def _get_DTEEvents(self) -> hints.Annotated['_DTEEvents', hints.FirstComItfOf['DTEEvents']]:
        ...
    DTEEvents = hints.normal_property(_get_DTEEvents)

    def _get_DocumentEvents(self, Document: hints.Incomplete=...) -> hints.Annotated['_DocumentEvents', hints.FirstComItfOf['DocumentEvents']]:
        ...
    DocumentEvents = hints.named_property('DocumentEvents', _get_DocumentEvents)

    def _get_SolutionItemsEvents(self) -> hints.Annotated['_ProjectItemsEvents', hints.FirstComItfOf['ProjectItemsEvents']]:
        ...
    SolutionItemsEvents = hints.normal_property(_get_SolutionItemsEvents)

    def _get_MiscFilesEvents(self) -> hints.Annotated['_ProjectItemsEvents', hints.FirstComItfOf['ProjectItemsEvents']]:
        ...
    MiscFilesEvents = hints.normal_property(_get_MiscFilesEvents)

    def _get_DebuggerEvents(self) -> hints.Annotated['_DebuggerEvents', hints.FirstComItfOf['DebuggerEvents']]:
        ...
    DebuggerEvents = hints.normal_property(_get_DebuggerEvents)

    def _get_TextEditorEvents(self, TextDocumentFilter: hints.Incomplete=...) -> hints.Annotated['_TextEditorEvents', hints.FirstComItfOf['TextEditorEvents']]:
        ...
    TextEditorEvents = hints.named_property('TextEditorEvents', _get_TextEditorEvents)

    def GetObject(self, Name: hints.Incomplete) -> hints.Incomplete:
        ...

class CommandEvents(CoClass):
    """Provides command events for add-ins."""
    _reg_clsid_ = GUID('{1DED92B5-9A46-4B29-93EF-B5E07016659E}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _CommandEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides command events for add-ins."""
    _case_insensitive_ = True
    _iid_ = GUID('{A79FC678-0D0A-496A-B9DC-0D5B9E1CA9FC}')
    _idlflags_ = ['oleautomation']

class _dispCommandEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides command events for add-ins."""
    _case_insensitive_ = True
    _iid_ = GUID('{FF2D5C12-FEEA-11D0-BBC8-00A0C90F2744}')
    _idlflags_ = []
    _methods_ = []

    def BeforeExecute(self, Guid: hints.Incomplete, ID: hints.Incomplete, CustomIn: hints.Incomplete, CustomOut: hints.Incomplete, CancelDefault: hints.Incomplete, /) -> hints.Incomplete:
        ...

    def AfterExecute(self, Guid: hints.Incomplete, ID: hints.Incomplete, CustomIn: hints.Incomplete, CustomOut: hints.Incomplete, /) -> hints.Incomplete:
        ...

class OutputWindowEvents(CoClass):
    """The OutputWindowEvents object triggers events about the Output Window."""
    _reg_clsid_ = GUID('{3760037F-B012-44F8-9C23-3609D7A16DEF}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class FindEvents(CoClass):
    """Provides events for Find operations."""
    _reg_clsid_ = GUID('{811322BC-042D-4828-BFF2-640EF8B7209F}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)

class _FindEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides events for Find operations."""
    _case_insensitive_ = True
    _iid_ = GUID('{C5331ACD-C5D5-11D2-8598-006097C68E81}')
    _idlflags_ = ['oleautomation']

class _dispFindEvents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{C5331ACE-C5D5-11D2-8598-006097C68E81}')
    _idlflags_ = []
    _methods_ = []

    def FindDone(self, Result: hints.Incomplete, Cancelled: hints.Incomplete, /) -> hints.Incomplete:
        ...
vsext_wk_OutputWindow = '{34E76E81-EE4A-11D0-AE2E-00A0C90FFFC3}'
vsext_wk_ObjectBrowser = '{269A02DC-6AF8-11D3-BDC4-00C04F688E50}'
vsext_wk_ContextWindow = '{66DBA47C-61DF-11D2-AA79-00C04F990343}'

class AddIns(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Provides information about an add-in to other Add-in objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{50590801-D13E-4404-80C2-5CA30A4D0EE8}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'AddIn':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Update(self) -> hints.Hresult:
        ...

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def Add(self, ProgID: hints.Incomplete, Description: hints.Incomplete, Name: hints.Incomplete, Connected: hints.Incomplete) -> 'AddIn':
        ...

class Threads(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of Thread objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{6AA23FB4-BBA1-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Thread':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)
vsext_wk_ClassView = '{C9C0AE26-AA77-11D2-B3F0-0000F87570EE}'
vsWindowKindTaskList = '{4A9B7E51-AA16-11D0-A8C5-00A0C921A4D2}'
vsext_GUID_AddItemWizard = '{0F90E1D1-4999-11D1-B6D1-00A0C90F2744}'
vsext_GUID_NewProjectWizard = '{0F90E1D0-4999-11D1-B6D1-00A0C90F2744}'

class SourceControl(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A Document open for editing."""
    _case_insensitive_ = True
    _iid_ = GUID('{F1DDC2C2-DF76-4EBB-9DE8-48AD2557062C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def IsItemUnderSCC(self, ItemName: hints.Incomplete) -> hints.Incomplete:
        ...

    def IsItemCheckedOut(self, ItemName: hints.Incomplete) -> hints.Incomplete:
        ...

    def CheckOutItem(self, ItemName: hints.Incomplete) -> hints.Incomplete:
        ...

    def CheckOutItems(self, ItemNames: hints.Incomplete) -> hints.Incomplete:
        ...

    def ExcludeItem(self, ProjectFile: hints.Incomplete, ItemName: hints.Incomplete) -> hints.Hresult:
        ...

    def ExcludeItems(self, ProjectFile: hints.Incomplete, ItemNames: hints.Incomplete) -> hints.Hresult:
        ...
dsCPP = 'C/C++'
dsHTML_IE3 = 'HTML - IE 3.0'
dsHTML_RFC1866 = 'HTML 2.0 (RFC 1866)'
dsFortran_Fixed = 'Fortran Fixed'
dsFortran_Free = 'Fortran Free'

class UIHierarchyItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing a node in a UI Hierarchy window (e.g. Solution Explorer)."""
    _case_insensitive_ = True
    _iid_ = GUID('{FBD0D024-09CD-4D9F-9E2B-CACD628426A5}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'UIHierarchyItems':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_UIHierarchyItems(self) -> 'UIHierarchyItems':
        ...
    UIHierarchyItems = hints.normal_property(_get_UIHierarchyItems)

    def _get_Object(self) -> hints.Incomplete:
        ...
    Object = hints.normal_property(_get_Object)

    def Select(self, How: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_IsSelected(self) -> hints.Incomplete:
        ...
    IsSelected = hints.normal_property(_get_IsSelected)

class UIHierarchyItems(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing collection of UIHierarchyItem objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{DB8406B0-A916-449C-A277-BB04028F4394}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Incomplete:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Item(self, index: hints.Incomplete) -> 'UIHierarchyItem':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Expanded(self) -> hints.Incomplete:
        ...

    def _set_Expanded(self, pfExpanded: hints.Incomplete) -> hints.Hresult:
        ...
    Expanded = hints.normal_property(_get_Expanded, _set_Expanded)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)
dsJava = 'Java'

class _DebuggerEventsRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{D4BB39FB-0F0E-11D3-B880-00C04F79E479}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DebuggerEvents(self) -> hints.Incomplete:
        ...
    DebuggerEvents = hints.normal_property(_get_DebuggerEvents)
dsVBSMacro = 'VBS Macro'
dsIDL = 'ODL/IDL'
vsCATIDSolution = '{52AEFF70-BBD8-11d2-8598-006097C68E81}'
vsCATIDSolutionBrowseObject = '{A2392464-7C22-11d3-BDCA-00C04F688E50}'
vsCATIDMiscFilesProject = '{610d4612-d0d5-11d2-8599-006097c68e81}'
vsCATIDMiscFilesProjectItem = '{610d4613-d0d5-11d2-8599-006097c68e81}'
vsCATIDGenericProject = '{610d4616-d0d5-11d2-8599-006097c68e81}'
vsCATIDDocument = '{610d4611-d0d5-11d2-8599-006097c68e81}'

class Projects(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Generic object used to represent projects."""
    _case_insensitive_ = True
    _iid_ = GUID('{E3EC0ADD-31B3-461F-8303-8A5E6931257A}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'Project':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Properties(self) -> 'Properties':
        ...
    Properties = hints.normal_property(_get_Properties)

    def _get_Kind(self) -> hints.Incomplete:
        ...
    Kind = hints.normal_property(_get_Kind)

class SolutionContext(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object defining a project's configuration within a SolutionConfiguration object."""
    _case_insensitive_ = True
    _iid_ = GUID('{FC6A1A82-9C8A-47BB-A046-6E965DF5A99B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Collection(self) -> 'SolutionContexts':
        ...
    Collection = hints.normal_property(_get_Collection)

    def _get_ProjectName(self) -> hints.Incomplete:
        ...
    ProjectName = hints.normal_property(_get_ProjectName)

    def _get_ConfigurationName(self) -> hints.Incomplete:
        ...

    def _set_ConfigurationName(self, pConfigurationName: hints.Incomplete) -> hints.Hresult:
        ...
    ConfigurationName = hints.normal_property(_get_ConfigurationName, _set_ConfigurationName)

    def _get_PlatformName(self) -> hints.Incomplete:
        ...
    PlatformName = hints.normal_property(_get_PlatformName)

    def _get_ShouldBuild(self) -> hints.Incomplete:
        ...

    def _set_ShouldBuild(self, pPlatformName: hints.Incomplete) -> hints.Hresult:
        ...
    ShouldBuild = hints.normal_property(_get_ShouldBuild, _set_ShouldBuild)

    def _get_ShouldDeploy(self) -> hints.Incomplete:
        ...

    def _set_ShouldDeploy(self, pPlatformName: hints.Incomplete) -> hints.Hresult:
        ...
    ShouldDeploy = hints.normal_property(_get_ShouldDeploy, _set_ShouldDeploy)

class Library(object):
    """Microsoft Development Environment 8.0 (Version 7.0 Object Model)"""
    name = 'EnvDTE'
    _reg_typelib_ = ('{80CC9F66-E7D8-4DDD-85B6-D9E6CD0E93E2}', 8, 0)
vsViewKindCode = '{7651A701-06E5-11D1-8EBD-00A0C90F26EA}'

class IFilterProperties(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Interface an Automation Extender should support if it wants to filters one or more Extendee properties."""
    _case_insensitive_ = True
    _iid_ = GUID('{AADE1F59-6ACE-43D1-8FCA-42AF3A5C4F3C}')
    _idlflags_ = ['dual', 'oleautomation']

    def IsPropertyHidden(self, PropertyName: hints.Incomplete) -> hints.Incomplete:
        ...

class Documents(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Collection of Documents open for editing."""
    _case_insensitive_ = True
    _iid_ = GUID('{9E2CF3EA-140F-413E-BD4B-7D46740CD2F4}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def Item(self, index: hints.Incomplete) -> 'Document':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def Add(self, Kind: hints.Incomplete) -> 'Document':
        ...

    def CloseAll(self, Save: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SaveAll(self) -> hints.Hresult:
        ...

    def Open(self, PathName: hints.Incomplete) -> 'Document':
        ...
vsWindowKindToolbox = '{B1E99781-AB81-11D0-B683-00AA00A3EE26}'
vsWindowKindCallStack = '{0504FF91-9D61-11D0-A794-00A0C9110051}'

class IVsTextEditPerLanguage(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{5943BD7E-D722-42DB-A251-FE2ADD8711EA}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_TabSize(self) -> hints.Incomplete:
        ...

    def _set_TabSize(self, piTabSize: hints.Incomplete) -> hints.Hresult:
        ...
    TabSize = hints.normal_property(_get_TabSize, _set_TabSize)

    def _get_IndentSize(self) -> hints.Incomplete:
        ...

    def _set_IndentSize(self, piIndentSize: hints.Incomplete) -> hints.Hresult:
        ...
    IndentSize = hints.normal_property(_get_IndentSize, _set_IndentSize)

    def _get_InsertTabs(self) -> hints.Incomplete:
        ...

    def _set_InsertTabs(self, pfInsertTabs: hints.Incomplete) -> hints.Hresult:
        ...
    InsertTabs = hints.normal_property(_get_InsertTabs, _set_InsertTabs)

    def _get_IndentStyle(self) -> hints.Incomplete:
        ...

    def _set_IndentStyle(self, pfIndentStyle: hints.Incomplete) -> hints.Hresult:
        ...
    IndentStyle = hints.normal_property(_get_IndentStyle, _set_IndentStyle)

    def _get_AutoListMembers(self) -> hints.Incomplete:
        ...

    def _set_AutoListMembers(self, pfAutoListMembers: hints.Incomplete) -> hints.Hresult:
        ...
    AutoListMembers = hints.normal_property(_get_AutoListMembers, _set_AutoListMembers)

    def _get_AutoListParams(self) -> hints.Incomplete:
        ...

    def _set_AutoListParams(self, pfAutoListParams: hints.Incomplete) -> hints.Hresult:
        ...
    AutoListParams = hints.normal_property(_get_AutoListParams, _set_AutoListParams)

    def _get_VirtualSpace(self) -> hints.Incomplete:
        ...

    def _set_VirtualSpace(self, pfVirtualSpace: hints.Incomplete) -> hints.Hresult:
        ...
    VirtualSpace = hints.normal_property(_get_VirtualSpace, _set_VirtualSpace)

    def _get_EnableLeftClickForURLs(self) -> hints.Incomplete:
        ...

    def _set_EnableLeftClickForURLs(self, pfHotURLs: hints.Incomplete) -> hints.Hresult:
        ...
    EnableLeftClickForURLs = hints.normal_property(_get_EnableLeftClickForURLs, _set_EnableLeftClickForURLs)

    def _get_WordWrap(self) -> hints.Incomplete:
        ...

    def _set_WordWrap(self, pfWrap: hints.Incomplete) -> hints.Hresult:
        ...
    WordWrap = hints.normal_property(_get_WordWrap, _set_WordWrap)

    def _get_ShowLineNumbers(self) -> hints.Incomplete:
        ...

    def _set_ShowLineNumbers(self, pfshow: hints.Incomplete) -> hints.Hresult:
        ...
    ShowLineNumbers = hints.normal_property(_get_ShowLineNumbers, _set_ShowLineNumbers)

    def _get_ShowNavigationBar(self) -> hints.Incomplete:
        ...

    def _set_ShowNavigationBar(self, pfshow: hints.Incomplete) -> hints.Hresult:
        ...
    ShowNavigationBar = hints.normal_property(_get_ShowNavigationBar, _set_ShowNavigationBar)

    def _get_HideAdvancedMembers(self) -> hints.Incomplete:
        ...

    def _set_HideAdvancedMembers(self, pfHide: hints.Incomplete) -> hints.Hresult:
        ...
    HideAdvancedMembers = hints.normal_property(_get_HideAdvancedMembers, _set_HideAdvancedMembers)
vsTaskCategoryComment = 'Comment'
vsCMLanguageVC = '{B5E9BD32-6D3E-4B5D-925E-8A43B79820B4}'

class IVsTextEditGeneral(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{2E1BFD1C-5B26-4ACA-B97B-ED9D261BA3E7}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_SelectionMargin(self) -> hints.Incomplete:
        ...

    def _set_SelectionMargin(self, pfSelectionMargin: hints.Incomplete) -> hints.Hresult:
        ...
    SelectionMargin = hints.normal_property(_get_SelectionMargin, _set_SelectionMargin)

    def _get_GoToAnchorAfterEscape(self) -> hints.Incomplete:
        ...

    def _set_GoToAnchorAfterEscape(self, pfGoToAnchorAfterEscape: hints.Incomplete) -> hints.Hresult:
        ...
    GoToAnchorAfterEscape = hints.normal_property(_get_GoToAnchorAfterEscape, _set_GoToAnchorAfterEscape)

    def _get_DragNDropTextEditing(self) -> hints.Incomplete:
        ...

    def _set_DragNDropTextEditing(self, pfDragNDropTextEditing: hints.Incomplete) -> hints.Hresult:
        ...
    DragNDropTextEditing = hints.normal_property(_get_DragNDropTextEditing, _set_DragNDropTextEditing)

    def _get_UndoCaretActions(self) -> hints.Incomplete:
        ...

    def _set_UndoCaretActions(self, pfUndoCaretActions: hints.Incomplete) -> hints.Hresult:
        ...
    UndoCaretActions = hints.normal_property(_get_UndoCaretActions, _set_UndoCaretActions)

    def _get_MarginIndicatorBar(self) -> hints.Incomplete:
        ...

    def _set_MarginIndicatorBar(self, pfMarginIndicatorBar: hints.Incomplete) -> hints.Hresult:
        ...
    MarginIndicatorBar = hints.normal_property(_get_MarginIndicatorBar, _set_MarginIndicatorBar)

    def _get_HorizontalScrollBar(self) -> hints.Incomplete:
        ...

    def _set_HorizontalScrollBar(self, pfHorizontalScrollBar: hints.Incomplete) -> hints.Hresult:
        ...
    HorizontalScrollBar = hints.normal_property(_get_HorizontalScrollBar, _set_HorizontalScrollBar)

    def _get_VerticalScrollBar(self) -> hints.Incomplete:
        ...

    def _set_VerticalScrollBar(self, pfVerticalScrollBar: hints.Incomplete) -> hints.Hresult:
        ...
    VerticalScrollBar = hints.normal_property(_get_VerticalScrollBar, _set_VerticalScrollBar)

    def _get_AutoDelimiterHighlighting(self) -> hints.Incomplete:
        ...

    def _set_AutoDelimiterHighlighting(self, pfHighlighting: hints.Incomplete) -> hints.Hresult:
        ...
    AutoDelimiterHighlighting = hints.normal_property(_get_AutoDelimiterHighlighting, _set_AutoDelimiterHighlighting)

class UIHierarchy(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{72A2A2EF-C209-408C-A377-76871774ADB7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_UIHierarchyItems(self) -> 'UIHierarchyItems':
        ...
    UIHierarchyItems = hints.normal_property(_get_UIHierarchyItems)

    def _get_SelectedItems(self) -> hints.Incomplete:
        ...
    SelectedItems = hints.normal_property(_get_SelectedItems)

    def GetItem(self, Names: hints.Incomplete) -> 'UIHierarchyItem':
        ...

    def SelectUp(self, How: hints.Incomplete, Count: hints.Incomplete) -> hints.Hresult:
        ...

    def SelectDown(self, How: hints.Incomplete, Count: hints.Incomplete) -> hints.Hresult:
        ...

    def DoDefaultAction(self) -> hints.Hresult:
        ...

class HTMLWindow(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{F6576203-FBCE-477E-A66B-EDA237BB68A7}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_CurrentTab(self) -> hints.Incomplete:
        ...

    def _set_CurrentTab(self, pTab: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentTab = hints.normal_property(_get_CurrentTab, _set_CurrentTab)

    def _get_CurrentTabObject(self) -> hints.Incomplete:
        ...
    CurrentTabObject = hints.normal_property(_get_CurrentTabObject)

class IVsTextEditFonts(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{F39AB913-E6C9-4546-A265-1E43F8DE924C}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation', 'restricted']

    def _get_FontFamily(self) -> hints.Incomplete:
        ...

    def _set_FontFamily(self, pbstrFontFamily: hints.Incomplete) -> hints.Hresult:
        ...
    FontFamily = hints.normal_property(_get_FontFamily, _set_FontFamily)

    def _get_FontCharacterSet(self) -> hints.Incomplete:
        ...

    def _set_FontCharacterSet(self, pbstrCharacterSet: hints.Incomplete) -> hints.Hresult:
        ...
    FontCharacterSet = hints.normal_property(_get_FontCharacterSet, _set_FontCharacterSet)

    def _get_FontSize(self) -> hints.Incomplete:
        ...

    def _set_FontSize(self, piFontSize: hints.Incomplete) -> hints.Hresult:
        ...
    FontSize = hints.normal_property(_get_FontSize, _set_FontSize)

class StackFrames(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """A collection of StackFrame objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{4ED85664-BBA2-11D2-8AD1-00C04F79E479}')
    _idlflags_ = ['dual', 'oleautomation']

    def Item(self, index: hints.Incomplete) -> 'StackFrame':
        ...
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _NewEnum(self) -> hints.Incomplete:
        ...
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Debugger':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

class IDTWizard(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """This interface is implemented by wizard writers to construct a wizard."""
    _case_insensitive_ = True
    _iid_ = GUID('{E914BBE1-03A4-11D1-BBCD-00A0C90F2744}')
    _idlflags_ = ['dual', 'oleautomation']

    def Execute(self, Application: hints.Incomplete, hwndOwner: hints.Incomplete, ContextParams: hints.Incomplete, CustomParams: hints.Incomplete, retval: hints.Incomplete) -> hints.Incomplete:
        ...
vsViewKindDebugging = '{7651A700-06E5-11D1-8EBD-00A0C90F26EA}'

class TextEditor(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    _case_insensitive_ = True
    _iid_ = GUID('{9FF3DDCA-1795-4191-A5B1-02D1AE35D074}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_Application(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Application = hints.normal_property(_get_Application)

    def _get_Parent(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Emulation(self) -> hints.Incomplete:
        ...

    def _set_Emulation(self, pEditorType: hints.Incomplete) -> hints.Hresult:
        ...
    Emulation = hints.normal_property(_get_Emulation, _set_Emulation)

    def _get_Overtype(self) -> hints.Incomplete:
        ...

    def _set_Overtype(self, pbOT: hints.Incomplete) -> hints.Hresult:
        ...
    Overtype = hints.normal_property(_get_Overtype, _set_Overtype)

    def _get_VisibleWhitespace(self) -> hints.Incomplete:
        ...

    def _set_VisibleWhitespace(self, pbVW: hints.Incomplete) -> hints.Hresult:
        ...
    VisibleWhitespace = hints.normal_property(_get_VisibleWhitespace, _set_VisibleWhitespace)

class IVsExtensibility(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{3C536122-57B1-46DE-AB34-ACC524140093}')
    _idlflags_ = ['hidden', 'restricted']

    def get_Properties(self, pParent: hints.Incomplete, pdispPropObj: hints.Incomplete) -> 'Properties':
        ...

    def RunWizardFile(self, bstrWizFilename: hints.Incomplete, hwndOwner: hints.Incomplete, vContextParams: hints.Incomplete) -> hints.Incomplete:
        ...

    def Get_TextBuffer(self, pVsTextStream: hints.Incomplete, pParent: hints.Incomplete) -> 'TextBuffer':
        ...

    def EnterAutomationFunction(self) -> hints.Hresult:
        ...

    def ExitAutomationFunction(self) -> hints.Hresult:
        ...

    def IsInAutomationFunction(self) -> hints.Incomplete:
        ...

    def GetUserControl(self) -> hints.Incomplete:
        ...

    def SetUserControl(self, fUserControl: hints.Incomplete) -> hints.Hresult:
        ...

    def SetUserControlUnlatched(self, fUserControl: hints.Incomplete) -> hints.Hresult:
        ...

    def LockServer(self, __MIDL__IVsExtensibility0000: hints.Incomplete) -> hints.Hresult:
        ...

    def GetLockCount(self) -> hints.Incomplete:
        ...

    def TestForShutdown(self) -> hints.Incomplete:
        ...

    def GetGlobalsObject(self, ExtractFrom: hints.Incomplete) -> 'Globals':
        ...

    def GetConfigMgr(self, pIVsProject: hints.Incomplete, itemid: hints.Incomplete) -> 'ConfigurationManager':
        ...

    def FireMacroReset(self) -> hints.Hresult:
        ...

    def GetDocumentFromDocCookie(self, lDocCookie: hints.Incomplete) -> 'Document':
        ...

    def IsMethodDisabled(self, pGUID: hints.Incomplete, dispid: hints.Incomplete) -> hints.Hresult:
        ...

    def SetSuppressUI(self, In: hints.Incomplete) -> hints.Hresult:
        ...

    def GetSuppressUI(self, pOut: hints.Incomplete) -> hints.Hresult:
        ...
vsWindowKindAutoLocals = '{F2E84780-2AF1-11D1-A7FA-00A0C9110051}'
vsWindowKindWatch = '{90243340-BD7A-11D0-93EF-00A0C90F2734}'
vsWindowKindThread = '{E62CE6A0-B439-11D0-A79D-00A0C9110051}'
vsWindowKindLocals = '{4A18F9D0-B838-11D0-93EB-00A0C90F2734}'
vsWindowKindProperties = '{EEFA5220-E298-11D0-8F78-00A0C9110057}'
vsWindowKindSolutionExplorer = '{3AE79031-E1BC-11D0-8F78-00A0C9110057}'
vsWindowKindOutput = '{34E76E81-EE4A-11D0-AE2E-00A0C90FFFC3}'
vsWindowKindObjectBrowser = '{269A02DC-6AF8-11D3-BDC4-00C04F688E50}'
vsWindowKindMacroExplorer = '{07CD18B4-3BA1-11D2-890A-0060083196C6}'
vsWindowKindDynamicHelp = '{66DBA47C-61DF-11D2-AA79-00C04F990343}'
vsWindowKindClassView = '{C9C0AE26-AA77-11D2-B3F0-0000F87570EE}'

class IVsGlobalsCallback(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{E2CC506A-588B-4F65-A1F0-2244C060ABCB}')
    _idlflags_ = ['hidden', 'restricted']

    def WriteVariablesToData(self, pVariableName: hints.Incomplete, varData: hints.Incomplete) -> hints.Hresult:
        ...

    def ReadData(self, pGlobals: hints.Incomplete) -> hints.Hresult:
        ...

    def ClearVariables(self) -> hints.Hresult:
        ...

    def VariableChanged(self) -> hints.Hresult:
        ...

    def CanModifySource(self) -> hints.Hresult:
        ...

    def GetParent(self, ppOut: hints.Incomplete) -> hints.Hresult:
        ...
vsWindowKindResourceView = '{2D7728C2-DE0A-45b5-99AA-89B609DFDE73}'
vsWindowKindDocumentOutline = '{25F7E850-FFA1-11D0-B63F-00A0C922E851}'
vsWindowKindServerExplorer = '{74946827-37A0-11D2-A273-00C04F8EF4FF}'
vsWindowKindCommandWindow = '{28836128-FC2C-11D2-A433-00C04F72D18A}'
vsWindowKindFindSymbol = '{53024D34-0EF5-11D3-87E0-00C04F7971A5}'
vsWindowKindFindSymbolResults = '{68487888-204A-11D3-87EB-00C04F7971A5}'
vsWindowKindFindReplace = '{CF2DDC32-8CAD-11D2-9302-005345000000}'
vsWindowKindFindResults1 = '{0F887920-C2B6-11D2-9375-0080C747D9A0}'
vsWindowKindFindResults2 = '{0F887921-C2B6-11D2-9375-0080C747D9A0}'
vsTaskCategoryShortcut = 'Shortcut'
vsWindowKindMainWindow = '{9DDABE98-1D02-11D3-89A1-00C04F688DDE}'
vsWindowKindLinkedWindowFrame = '{9DDABE99-1D02-11D3-89A1-00C04F688DDE}'
vsWindowKindWebBrowser = '{E8B06F52-6D01-11D2-AA7D-00C04F990343}'
vsWizardAddSubProject = '{0F90E1D2-4999-11D1-B6D1-00A0C90F2744}'
vsWizardAddItem = '{0F90E1D1-4999-11D1-B6D1-00A0C90F2744}'
vsWizardNewProject = '{0F90E1D0-4999-11D1-B6D1-00A0C90F2744}'
vsProjectKindMisc = '{66A2671D-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectItemsKindMisc = '{66A2671E-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectItemKindMisc = '{66A2671F-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectKindUnmodeled = '{67294A52-A4F0-11D2-AA88-00C04F688DDE}'
vsProjectKindSolutionItems = '{66A26720-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectItemsKindSolutionItems = '{66A26721-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectItemKindSolutionItems = '{66A26722-8FB5-11D2-AA7E-00C04F688DDE}'
vsProjectsKindSolution = '{96410B9F-3542-4A14-877F-BC7227B51D3B}'
vsAddInCmdGroup = '{1E58696E-C90F-11D2-AAB2-00C04F688DDE}'

class IVsGlobals(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    _case_insensitive_ = True
    _iid_ = GUID('{192AC688-E7C6-4F9D-8180-4B37EFBF6F3A}')
    _idlflags_ = ['hidden', 'restricted']

    def Load(self) -> hints.Hresult:
        ...

    def Save(self) -> hints.Hresult:
        ...

    def Empty(self) -> hints.Hresult:
        ...
vsContextSolutionBuilding = '{ADFC4E60-0397-11D1-9F4E-00A0C911004F}'

class CommandWindow(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Object representing the Command Window."""
    _case_insensitive_ = True
    _iid_ = GUID('{509B9955-7303-48C9-90D4-E165B974E6BA}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Annotated['_DTE', hints.FirstComItfOf['DTE']]:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_Parent(self) -> 'Window':
        ...
    Parent = hints.normal_property(_get_Parent)

    def SendInput(self, Command: hints.Incomplete, Execute: hints.Incomplete) -> hints.Hresult:
        ...

    def OutputString(self, Text: hints.Incomplete) -> hints.Hresult:
        ...

    def Clear(self) -> hints.Hresult:
        ...

    def _get_TextDocument(self) -> 'TextDocument':
        ...
    TextDocument = hints.normal_property(_get_TextDocument)
vsContextDebugging = '{ADFC4E61-0397-11D1-9F4E-00A0C911004F}'
vsContextFullScreenMode = '{ADFC4E62-0397-11D1-9F4E-00A0C911004F}'
vsContextDesignMode = '{ADFC4E63-0397-11D1-9F4E-00A0C911004F}'
vsContextNoSolution = '{ADFC4E64-0397-11D1-9F4E-00A0C911004F}'

class IDTCommandTarget(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Called to determine the status or execute a command added through Commands.AddNamedCommand. Implemented by the Add-in writer."""
    _case_insensitive_ = True
    _iid_ = GUID('{7EF39A3E-590D-4879-88D4-C9BE5BCFD92E}')
    _idlflags_ = ['dual', 'oleautomation']

    def QueryStatus(self, CmdName: hints.Incomplete, NeededText: hints.Incomplete, StatusOption: hints.Incomplete, CommandText: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def Exec(self, CmdName: hints.Incomplete, ExecuteOption: hints.Incomplete, VariantIn: hints.Incomplete, VariantOut: hints.Incomplete, Handled: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...
vsContextEmptySolution = '{ADFC4E65-0397-11D1-9F4E-00A0C911004F}'
vsContextSolutionHasSingleProject = '{ADFC4E66-0397-11D1-9F4E-00A0C911004F}'
vsContextSolutionHasMultipleProjects = '{93694FA0-0397-11D1-9F4E-00A0C911004F}'
vsContextMacroRecording = '{04BBF6A5-4697-11D2-890E-0060083196C6}'
vsContextMacroRecordingToolbar = '{85A70471-270A-11D2-88F9-0060083196C6}'
vsMiscFilesProjectUniqueName = '<MiscFiles>'
vsSolutionItemsProjectUniqueName = '<SolnItems>'
vsProjectItemKindPhysicalFile = '{6BB5F8EE-4483-11D3-8BCF-00C04F8EC28C}'
__all__ = ['vsCMPrototypeUniqueSignature', 'vsCMPartHeaderWithAttributes', '_CommandBarControlEvents', 'vsBuildActionClean', 'vsWindowKindToolbox', 'TextRanges', 'vsext_wk_PropertyBrowser', '_DocumentEvents', 'vsext_wt_Designer', 'dbgEventReason', 'vsStartUpShowHomePage', 'vsWindowKindObjectBrowser', 'dsHTML_RFC1866', 'dbgHitCountTypeGreaterOrEqual', 'vsext_DisplayMode', 'vsCMFunctionShared', 'CodeProperty', 'vsProjectItemsKindMisc', 'IDTWizard', 'dbgExecutionActionStepOver', 'vsCMPrototypeType', 'dsVBSMacro', 'vsViewKindDesigner', 'vsext_wk_TaskList', 'vsGoToLineOptionsFirst', 'vsContextAttributeType', 'ColorableItems', 'vsFontCharSet', 'dbgHitCountTypeMultiple', 'vsCMPartWhole', 'vsWindowKindClassView', 'IDTToolsOptionsPage', 'vsext_fontcs_CHINESEBIG5', 'vsBrowserViewSource', 'vsWindowKindFindSymbolResults', '_EnvironmentKeyboard', 'vsProjectItemsKindSolutionItems', 'dbgBreakpointConditionTypeWhenChanged', 'vsTextChangedCaretMoved', 'dsMatchRegExp', 'vsext_wk_ContextWindow', 'ProjectItemsEvents', 'vsCMElementIDLImport', 'vsFindOptionsMatchCase', 'vsext_fontcs_SYMBOL', 'vsStatusAnimationSync', 'dbgEventReasonBreakpoint', 'vsFontCharSetANSI', 'vsFontCharSetTurkish', 'vsProjectItemKindPhysicalFolder', 'vsWindowKindMainWindow', 'dsMatchRegExpCur', 'vsWindowKindWatch', 'vsWindowTypePreview', 'vsext_lwt_Docked', 'IFilterProperties', 'vsIDEMode', '_dispDocumentEvents', 'vsDocumentKindResource', 'vsGoToLineOptionsLast', 'vsWindowKindResourceView', 'vsCMTypeRefLong', 'vsext_fontcs_GREEK', 'vsTaskCategoryHTML', 'vsCMElementEventsDeclaration', 'Languages', 'vsToolBoxItemFormatHTML', 'vsCommandStatusTextWantedName', 'dbgEventReasonGo', 'OutputWindowPane', 'vsWindowKindProperties', 'vsTaskListColumnCheck', 'dsFirstText', 'TextSelection', 'vsCMPartName', 'dbgBreakpointLocationTypeFunction', 'vsext_wt_Threads', 'vsFindOptionsRegularExpression', 'vsContextNoSolution', 'dbgEventReasonLaunchProgram', 'OutputWindowPanes', 'CodeVariable', 'vsext_wk_ClassView', '_TaskListEvents', 'vsCMElementLocalDeclStmt', 'vsWindowTypeCallStack', 'vsFontCharSetSymbol', 'dbgBreakpointConditionType', 'wizardResultCancel', 'vsFontCharSetHangeul', 'vsext_wt_Toolbox', 'vsWindowType', 'dsFortran_Fixed', 'vsCMPrototypeInitExpression', 'dbgExecutionActionRunToCursor', 'vsPaneShowCentered', 'ToolBoxItem', 'vsCaseOptionsUppercase', 'vsTaskIconShortcut', 'Properties', 'vsFindTargetCurrentProject', 'ToolBox', 'vsext_su_LOAD_LAST_SOLUTION', 'vsCMTypeRefFloat', 'vsSaveChangesYes', 'vsInsertFlags', 'vsFontCharSetGreek', 'Document', 'vsWindowTypeSolutionExplorer', '_MiscSlnFilesEventsRoot', 'vsWindowKindOutput', 'vsContextAttributeLookupF1', 'Window', '_CommandEvents', 'vsCommandStatusUnsupported', 'IVsExtensibility', 'vsBuildStateDone', 'dbgDesignMode', 'AddIns', 'vsTaskListColumnGlyph', 'vsWindowTypeWatch', 'vsEPReplaceTextTabsSpaces', 'vsContextDesignMode', 'vsCMElementFunction', 'vsext_StartUp', 'wizardResultBackOut', 'vsInsertFlagsCollapseToEnd', 'vsProjectKindUnmodeled', 'vsContextAttributes', 'ProjectItem', 'vsProjectItemKindSolutionItems', 'dbgExecutionActionGo', 'vsCATIDMiscFilesProjectItem', 'vsFindActionReplace', 'vsFontCharSetGB2312', 'vsCMPartBodyWithDelimiter', 'vsCommandStatusInvisible', 'vsext_WindowType', 'vsCommandExecOptionDoDefault', 'vsCMFunctionComMethod', 'vsCommandDisabledFlagsGrey', 'BuildDependencies', 'vsEPReplaceTextOptions', 'vsCMTypeRefOther', 'vsTaskListColumnDescription', 'vsTextChangedSave', 'vsext_wt_ProjectWindow', 'vsWindowTypeToolbox', 'TextRange', 'dsHTML_IE3', 'vsFindPatternSyntaxRegExpr', 'vsUISelectionTypeSelect', 'vsContextAttributeLookup', 'dbgHitCountType', 'vsWindowKindServerExplorer', 'vsContextEmptySolution', 'vsTextChangedNewline', 'vsCMInfoLocationProject', 'vsStartUp', 'vsAddInCmdGroup', 'dbgEventReasonUserBreak', 'vsMovementOptionsMove', 'dbgExecutionActionStepInto', 'vsTaskPriority', 'vsext_wt_RunningDocuments', 'vsPaneShowAsIs', 'vsCMPart', 'vsTextChangedReplaceAll', 'dsMove', 'Language', 'dbgBreakpointType', 'vsCMElementIncludeStmt', 'vsCMFunctionOther', 'vsIDEModeDesign', 'vsWindowTypeThreads', 'vsext_WindowState', 'vsext_wt_DocumentOutline', 'vsNavigateOptionsNewWindow', 'vsLinkedWindowTypeHorizontal', 'DsMovementOptions', 'Program', 'vsFilterPropertiesNone', 'vsFindResults1', 'Thread', 'vsWindowKindFindSymbol', 'vsBuildState', 'dsLastLine', 'vsFindTargetCurrentDocumentFunction', 'vsFindPatternSyntax', 'vsEPReplaceTextNormalizeNewlines', 'vsext_wt_Preview', '_DTEEvents', 'vsCommandDisabledFlagsEnabled', 'vsCMAccessProjectOrProtected', 'vsWindowTypeRunningDocuments', 'vsCMElementMap', 'vsext_wt_Locals', 'vsWindowKindWebBrowser', '_Solution', 'vsCMElementDeclareDecl', 'vsUISelectionTypeExtend', 'CodeType', 'vsCMElementMapEntry', 'vsStatusAnimationFind', 'vsMovementOptions', 'vsext_GUID_NewProjectWizard', 'vsViewKindAny', 'vsCommandExecOptionDoPromptUser', 'vsCMAccessDefault', '_TextEditorEvents', 'vsext_vk_Designer', 'vsWindowStateMinimize', 'vsFontCharSetJohab', 'vsTaskCategoryComment', 'vsCMElementOther', 'vsCMInfoLocationVirtual', 'vsFindResults2', 'vsDocumentKindBinary', 'vsFindPatternSyntaxWildcards', 'TextEditorEvents', 'vsFindTargetSolution', 'dsSaveChangesNo', 'vsDisplay', 'TextEditor', 'ToolBoxItems', 'AddIn', 'vsWindowTypeOutput', 'vsext_wt_CallStack', 'vsext_wk_OutputWindow', 'vsext_bld_SAVE_CHANGES', '_TextEditorEventsRoot', 'vsFindTargetFiles', 'vsCMTypeRefCodeType', 'dbgExceptionActionDefault', 'FileCodeModel', 'vsTaskPriorityMedium', 'dsExtend', 'vsProjectKindMisc', 'vsMiscFilesProjectUniqueName', 'vsWhitespaceOptionsHorizontal', 'TextPanes', 'DocumentEvents', 'vsInitializeMode', 'vsCommandBarTypeToolbar', 'SelectedItem', 'vsWindowTypeColorPalette', 'ToolBoxTab', 'TaskList', 'vsext_wt_Autos', '_DocumentEventsRoot', 'Configurations', 'vsPromptResultYes', 'vsCMPrototypeClassName', 'Globals', 'TaskItems', 'vsStatusAnimationBuild', 'vsCMPartAttributes', 'vsext_fontcs_DEFAULT', 'CodeParameter', 'CommandWindow', 'vsCMElementPropertySetStmt', 'SelectionEvents', 'vsext_wk_WatchWindow', 'dbgBreakpointTypePending', 'vsext_fontcs_ARABIC', '_dispSolutionEvents', 'vsCMTypeRefInt', 'vsBuildActionBuild', 'vsCMInfoLocationNone', 'vsCMTypeRefBool', 'vsCMPrototypeParamTypes', 'UndoContext', 'vsContextSolutionBuilding', '_dispTaskListEvents', 'vsFindOptionsBackwards', 'vsCaseOptions', 'vsDisplayMDI', 'vsNavigateBrowserNewWindow', 'vsFindActionBookmarkAll', 'dbgBreakpointTypeBound', 'vsTextChanged', 'Find', 'TextPane', 'vsHTMLTabs', 'vsext_wk_Toolbox', 'IExtensibleObject', 'vsCMElementStruct', 'vs_exec_Result', 'vsToolBoxItemFormatText', 'BuildEvents', 'vsSaveStatus', 'vsIndentStyleSmart', 'vsCMElementEvent', 'vsFindResultFound', 'vsTaskPriorityHigh', 'vsCMElementTypeDef', '_dispBuildEvents', 'Processes', 'CodeElements', 'dbgEventReasonContextSwitch', 'vsFindAction', 'vsWindowTypeDesigner', 'IExtenderProviderUnk', 'vsFindOptionsSearchSubfolders', 'CommandEvents', 'CodeElement', 'vsCMElementUsingStmt', 'vsWindowKindFindResults1', 'vsProjectKindSolutionItems', 'WindowConfigurations', 'Expressions', 'vsBuildScopeSolution', 'SolutionContext', 'dbgHitCountTypeNone', 'vsWindowTypeCodeWindow', 'vsFindResult', 'CodeModel', 'RESULT_Cancel', 'vsCMElementImportStmt', 'vsProjectItemKindVirtualFolder', 'vsFindTargetOpenDocuments', 'vsBuildScope', 'dbgExecutionActionStopDebugging', 'Documents', 'vsLinkedWindowTypeDocked', 'vsFindResultReplaceAndNotFound', 'vsWindowTypeLinkedWindowFrame', 'FindEvents', 'vsext_fontcs_GB2312', 'dsUppercase', 'vsPaneShowHow', 'vsNavigateBrowserDefault', 'vsCMElementUnion', 'vsCMFunctionConstructor', 'vsPaneShowTop', 'SolutionContexts', 'vsFontCharSetEastEurope', 'vsCaseOptionsCapitalize', 'vsext_vk_Primary', 'vsConfigurationTypeProject', 'ContextAttribute', 'vsext_wk_CallStackWindow', 'dbgBreakpointLocationTypeNone', 'vsext_fontcs_HANGEUL', 'vsStatusAnimationPrint', '_ProjectsEvents', 'vsUISelectionTypeToggle', 'vsViewKindCode', 'vsDocumentKindHTML', 'vsFontCharSetThai', '_OutputWindowEvents', 'vsCMPrototypeParamDefaultValues', 'DTEEvents', 'dbgBreakpointConditionTypeWhenTrue', 'Expression', 'vsWindowTypeDocument', 'vsCMTypeRefString', 'vsStatusAnimationSave', 'vsSmartFormatOptionsSmart', 'vsCMElementInheritsStmt', 'vsCMFunctionPure', 'vsViewKindTextView', 'vsIDEModeDebug', 'vsCMElementFunctionInvokeStmt', 'vsCMTypeRef', 'dbgRunMode', 'vsSaveChanges', 'vsFindResultPending', 'vsTaskListColumnPriority', 'vsCMPrototypeNoName', 'dbgEventReasonStep', 'vsBuildScopeBatch', 'DsCaseOptions', 'vsWhitespaceOptionsVertical', 'DebuggerEvents', 'vsext_vk_TextView', '_dispTextEditorEvents', 'vsCMPrototypeFullname', 'vsMoveToColumnLineFirst', 'vsContextMacroRecording', 'vsCMPartNavigate', '_EnvironmentWebBrowser', 'vsContextDebugging', 'vsCATIDDocument', 'vsContextAttributesGlobal', 'vsCATIDMiscFilesProject', 'vsStartUpLoadLastSolution', 'vsext_wk_ImmedWindow', 'vsCMFunctionVirtual', 'ItemOperations', 'RESULT_Failure', 'vsTaskCategoryUser', '_DebuggerEvents', 'dsMatchCase', 'dsFirstColumn', 'vsext_wt_FindReplace', 'vsext_wt_ToolWindow', 'vsTaskIconUser', 'vsCATIDGenericProject', 'DsWhitespaceOptions', 'StackFrame', 'vsFontCharSetChineseBig5', 'vsFontCharSetOEM', 'vsext_wt_ColorPalette', 'vsStatusAnimation', 'vsWizardAddItem', 'Breakpoint', 'vsext_fontcs_VIETNAMESE', 'vsCommandStatusSupported', 'vsMoveToColumnLine', 'vsCMFunctionPropertyLet', 'vsCMFunctionFunction', 'dbgExceptionActionIgnore', 'Programs', 'vsext_wt_Immediate', 'OutputWindowEvents', 'Macros', 'dsMatchWord', 'vsSaveSucceeded', 'vsext_su_NEW_SOLUTION_DIALOG', 'vsWindowStateNormal', 'vsext_fontcs_HEBREW', 'Command', '_dispCommandEvents', 'dbgBreakMode', 'vsFontCharSetVietnamese', 'vsFindResultsLocation', 'vsext_fontcs_OEM', 'vsContextSolutionHasMultipleProjects', 'HTMLWindow', 'typelib_path', '_EnvironmentDocuments', 'dsMatchBackward', 'dbgExecutionAction', 'vsEPReplaceTextAutoformat', 'vsContextAttributesHighPriority', 'vsFindOptionsNone', 'vsext_fontcs_THAI', 'vsProjectsKindSolution', 'vsCMElementNamespace', 'vsEPReplaceTextKeepMarkers', 'vsProjectItemKindSubProject', 'vsSaveChangesPrompt', 'vsWindowKindLocals', 'vsCommandExecOption', 'vsCommandStatusTextWanted', 'StackFrames', 'dsSaveSucceeded', 'vsCMElementUDTDecl', 'vsCMTypeRefArray', 'vsBuildActionRebuildAll', 'dsMatchForward', '_dispDTEEvents', 'vsCMPrototype', 'vsFindOptionsMatchWholeWord', 'vsInsertFlagsCollapseToStart', 'vsWizardNewProject', 'dbgExecutionActionStepOut', 'vsWindowKindMacroExplorer', '_EnvironmentHelp', '_dispDebuggerEvents', 'TaskListEvents', 'dsJava', 'vsSmartFormatOptionsNone', '_EnvironmentProjectsAndSolution', 'Configuration', 'vsFilterPropertiesAll', 'vsext_wk_LocalsWindow', 'vsCMFunctionTopLevel', 'vsCMTypeRefChar', 'dsIDL', 'vsCMFunctionDestructor', 'vsCommandBarType', 'vsDocumentKindText', 'vsContextSolutionHasSingleProject', 'Projects', 'vsext_wk_AutoLocalsWindow', 'vsext_dm_MDI', 'vsWindowTypeToolWindow', 'UIHierarchy', 'CodeStruct', 'vsCMFunction', 'vsCMPartWholeWithAttributes', 'vsStartOfLineOptions', 'dbgBreakpointLocationTypeData', 'OutputGroup', 'vsFindOptionsMatchInHiddenText', 'dbgHitCountTypeEqual', 'OutputWindow', 'dsSaveChangesPrompt', 'vsBuildStateInProgress', 'vsCMTypeRefObject', 'Events', 'vsext_su_EMPTY_ENVIRONMENT', 'vsBrowserViewSourceExternal', 'StatusBar', 'vsext_fontcs_RUSSIAN', 'vsWindowKindThread', 'vsCMFunctionPropertyAssign', 'vsPromptResultNo', 'dsCPP', '_EnvironmentTaskList', 'vsHTMLTabsSource', 'vsTaskIconCompile', 'vsLinkedWindowTypeVertical', 'vsCMLanguageCSharp', 'vsext_wt_TaskList', 'vsFindOptions', 'vsTaskIconSquiggle', 'vsext_fontcs_ANSI', 'vsext_LinkedWindowType', 'vsCMFunctionOperator', '_DebuggerEventsRoot', 'vsGoToLineOptions', 'vsCMElementParameter', 'CommandBarEvents', 'vsCommandStatusLatched', 'vsWindowKindAutoLocals', 'vsCMInfoLocation', 'vsCMElementVCBase', 'LONG_PTR', 'vsFontCharSetRussian', 'vsCMTypeRefShort', 'vsWizardAddSubProject', 'vsConfigurationTypeProjectItem', 'vsCMFunctionPutRef', 'dbgExecutionActionDefault', 'vsWhitespaceOptions', 'Windows', 'vsTaskListColumnLine', 'ToolBoxTabs', 'IVsTextEditFonts', 'vsCMTypeRefVariant', 'OutputGroups', 'vsCommandBarTypePopup', 'VSEXECRESULT', 'vsWindowTypeFindReplace', 'vsFilterPropertiesSet', 'vsWindowTypeLocals', 'vsFontCharSetArabic', 'vsext_wt_CodeWindow', 'vsCMTypeRefDouble', 'vsFindActionFind', '_DTE', 'vsext_wt_PropertyWindow', 'Solution', 'vsext_dm_SDI', 'vsCMElementIDLCoClass', 'SolutionBuild', 'vsWindowKindTaskList', 'dsMatchRegExpB', '_SolutionEvents', 'vsToolBoxItemFormatGUID', 'vsFindOptionsFromStart', 'vsCMElementVariable', 'vsCMPrototypeParamNames', 'vsDisplayMDITabs', 'vsext_fontcs_BALTIC', 'vsext_ws_Maximize', 'vsFindResultReplaceAndFound', 'vsCMTypeRefByte', 'IVsTextEditPerLanguage', 'DsTextSearchOptions', '_FindEvents', '_BuildEvents', 'vsWindowTypeAutos', 'DsSaveChanges', 'dbgEventReasonAttachProgram', 'vsFontCharSetMac', '_SelectionEvents', 'vsFindResultsNone', 'vsCMAccessPublic', 'vsTaskCategoryBuildCompile', '_vsIndentStyle', 'vsCommandExecOptionShowHelp', 'IVsProfferCommands', 'vsSelectionMode', 'TaskItem', 'vsCMInfoLocationExternal', 'vsCMElementInterface', 'vsBuildStateNotStarted', 'vsext_wt_MainWindow', 'vsNavigateOptionsDefault', 'vsWindowState', 'dsHorizontal', 'UIHierarchyItems', 'vsCMElementAssignmentStmt', 'vsext_wt_OutPutWindow', 'CodeDelegate', 'IExtenderProvider', 'vsBrowserViewSourceSource', 'vsFindTarget', 'vsext_bld_CONFIRM_SAVE', 'vsCMAccessProtected', 'wizardResultSuccess', 'vsCMLanguageVB', 'TextDocument', 'dbgEventReasonExceptionThrown', 'vsCMFunctionConstant', 'SolutionEvents', 'vsSmartFormatOptionsBlock', 'vsext_fontcs_MAC', 'vsCMElementIDLImportLib', 'ContextAttributes', 'vsext_vk_Code', 'dbgEventReasonNone', 'vsCMAccessPrivate', 'vsConfigurationType', 'UIHierarchyItem', 'SelectedItems', 'vsStartOfLineOptionsFirstColumn', 'EditPoint', 'Process', 'CodeInterface', 'vsStatusAnimationDeploy', 'vsTaskIcon', 'TextBuffer', 'ObjectExtenders', 'vsSaveCancelled', 'DsGoToLineOptions', '_dispCommandBarControlEvents', 'SelectionContainer', 'vsLinkedWindowTypeTabbed', 'vsCMAccessWithEvents', 'vsCommandExecOptionPromptUser', 'vsTaskCategoryShortcut', 'vsCMElementDelegate', 'vsCMElementIDLLibrary', 'vsFindTargetCurrentDocumentSelection', '_EnvironmentGeneral', 'vsWindowKindCommandWindow', 'vsext_fontcs_TURKISH', 'vsWindowKindDynamicHelp', 'vsWindowKindSolutionExplorer', '_EnvironmentFontsAndColors', 'vsCMPartAttributesWithDelimiter', 'vsCMElementOptionStmt', '_OutputWindowEventsRoot', 'CodeNamespace', 'vsFindTargetCurrentDocument', 'vsCMElementVBAttributeGroup', 'vsext_wk_SProjectWindow', 'vsCommandStatus', 'vsWindowKindFindResults2', 'vsCMFunctionSub', 'vsContextAttributeFilter', 'vsext_fontcs_JOHAB', 'vsInsertFlagsInsertAtStart', 'ProjectItems', 'vsIndentStyleNone', 'vsStartUpNewProjectDialog', 'dbgEventReasonDetachProgram', 'IExtenderSite', 'vsIndentStyle', 'ISupportVSProperties', 'SolutionConfiguration', 'vsext_fontcs_EASTEUROPE', 'vsCMTypeRefDecimal', 'WindowEvents', 'vsContextMacroRecordingToolbar', 'vsWindowTypeImmediate', 'vsCMFunctionPropertyGet', 'vsCMTypeRefVoid', 'vsInsertFlagsInsertAtEnd', 'CodeEnum', 'vsFindPatternSyntaxLiteral', 'vsFindActionFindAll', 'vsCATIDSolutionBrowseObject', 'vsext_wt_Watch', 'vsTextChangedMultiLine', 'vsCMAccess', '_FontsAndColors', 'vsCMPartBody', 'vsSelectionModeStream', 'vsCaseOptionsLowercase', 'SolutionConfigurations', 'vsext_wt_LinkedWindowFrame', 'vsCommandStatusTextWantedStatus', 'vsext_vk_Debugging', '_dispSelectionEvents', 'vsFindResultNotFound', 'vsFontCharSetHebrew', 'wizardResultFailure', 'vsCMElementMacro', 'DTE', 'TextWindow', '_TaskListEventsRoot', 'Property', 'dbgBreakpointLocationTypeFile', 'dbgBreakpointLocationTypeAddress', 'vsCMFunctionInline', 'dbgEventReasonExceptionNotHandled', 'wizardResult', 'IExtensibleObjectSite', 'dsMatchFromStart', 'vsext_fontcs_SHIFTJIS', 'vsFontCharSetShiftJIS', '_dispOutputWindowEvents', 'vsStatusAnimationGeneral', 'RESULT_Success', 'CodeFunction', 'dsMatchRegExpE', 'vsCMPartHeader', 'FontsAndColorsItems', 'vsext_wt_Find', 'vsFontCharSetDefault', 'dbgExceptionAction', 'dsCapitalize', 'vsCMElementDefineStmt', 'vsUISelectionType', 'vsCommandBarTypeMenu', 'vsFindOptionsWildcards', 'vsPromptResultCancelled', 'vsProjectItemKindPhysicalFile', 'Library', '_ProjectItemsEvents', 'ProjectsEvents', 'vsTaskCategoryMisc', 'vsCMElementImplementsStmt', 'vsCMTypeRefPointer', '_WindowEventsRoot', 'vsext_wt_Document', 'vsBuildActionDeploy', 'vsTaskIconNone', 'vsMoveToColumnLineLast', 'vsSolutionItemsProjectUniqueName', 'vsCommandStatusEnabled', 'vsext_bld_NO_SAVE', 'DsStartOfLineOptions', 'IDTCommandTarget', 'vsStartOfLineOptionsFirstText', 'vsFontCharSetBaltic', 'vsCMLanguageIDL', 'vsToolBoxItemFormat', 'vsCommandStatusNinched', 'vsWindowKindFindReplace', 'vsCMLanguageVC', 'vsWindowTypeProperties', 'SourceControl', 'dbgBreakpointLocationType', 'vsUISelectionTypeSetCaret', 'vsMovementOptionsExtend', 'vsCATIDSolution', 'dbgEventReasonEndProgram', 'vsext_wk_ThreadWindow', 'vsCMElementClass', 'dsFortran_Free', 'vsCMElement', 'vsFindActionReplaceAll', '_dispWindowEvents', 'vsPromptResult', 'vsWindowStateMaximize', 'vsFindResultError', 'dbgEventReasonStopDebugging', 'Threads', 'CodeTypeRef', 'vsTaskIconComment', 'vsTaskListColumnFile', 'vsBuildKind', 'dsVertical', 'vsNavigateBrowserHelp', 'vsext_GUID_AddItemWizard', 'Project', 'vsWindowTypeDocumentOutline', 'dsSaveCancelled', '_dispFindEvents', 'vsNavigateBrowser', 'vsBuildKindProject', 'Commands', '_WindowEvents', 'vsNavigateOptions', 'vsCMElementProperty', 'vsToolBoxItemFormatDotNETComponent', 'vsIndentStyleDefault', 'dsMatchNoRegExp', 'vsInsertFlagsContainNewText', 'IVsTextEditGeneral', 'vsHTMLTabsDesign', 'vsViewKindPrimary', 'dsSaveStatus', 'TextPoint', 'vsProjectItemKindMisc', 'vsInitializeModeReset', 'vsWindowTypeFind', 'dsLowercase', 'vsWindowTypeBrowser', 'CodeAttribute', 'vsCMElementModule', 'vsContextFullScreenMode', 'IVsGlobalsCallback', 'vsCommandStatusTextWantedNone', 'vsWindowKindDocumentOutline', 'vsSelectionModeBox', 'vsWindowTypeTaskList', 'vsext_ws_Normal', 'ConfigurationManager', 'vsFilterProperties', 'vsCommandDisabledFlagsHidden', 'vsWindowKindCallStack', 'vsFindOptionsKeepModifiedDocumentsOpen', 'vsBrowserViewSourceDesign', 'vsCMAccessProject', 'LinkedWindows', 'dbgExceptionActionBreak', 'vsBuildKindProjectItem', 'vsSaveChangesNo', 'vsCMElementVBAttributeStmt', 'VirtualPoint', 'WindowConfiguration', 'vsCMElementAttribute', 'vsStartUpEmptyEnvironment', 'vsFindResultReplaced', 'vsBuildAction', '_dispProjectItemsEvents', 'vsInitializeModeStartup', 'vsext_lwt_Tabbed', 'vsext_wk_ObjectBrowser', 'vsCMAccessAssemblyOrFamily', 'vsCMFunctionPropertySet', 'vsBuildScopeProject', 'vsTextChangedFindStarting', 'vsBuildKindSolution', 'dsSaveChangesYes', 'Debugger', 'vsWindowTypeMainWindow', 'Breakpoints', 'IVsGlobals', 'vsSmartFormatOptions', 'vsext_ws_Minimize', 'vsTaskPriorityLow', 'vsCommandDisabledFlags', 'vsext_Build', 'vsViewKindDebugging', '_dispProjectsEvents', 'vsext_wt_Browser', 'vsTaskListColumn', 'vsCMElementEnum', 'vsext_FontCharSet', 'BuildDependency', 'vsCMLanguageMC', 'vsLinkedWindowType', 'dbgDebugMode', 'vsStartUpOpenProjectDialog', 'vsWindowKindLinkedWindowFrame', 'vsContextAttributesWindow', 'CodeClass', 'dbgExceptionActionContinue']
