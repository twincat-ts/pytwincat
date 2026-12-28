from ctypes import *
from comtypes.gen import _00020430_0000_0000_C000_000000000046_0_2_0 as _00020430_0000_0000_C000_000000000046_0_2_0
from comtypes import _check_version as _check_version, BSTR as BSTR, CoClass as CoClass, COMMETHOD as COMMETHOD, dispid as dispid, GUID as GUID, helpstring as helpstring, IUnknown as IUnknown
from ctypes import HRESULT as HRESULT
from comtypes.automation import _midlSAFEARRAY as _midlSAFEARRAY, VARIANT as VARIANT
from ctypes.wintypes import VARIANT_BOOL as VARIANT_BOOL
from typing import TYPE_CHECKING as TYPE_CHECKING
from comtypes import hints as hints
_lcid = 0
typelib_path = 'C:\\Program Files (x86)\\Beckhoff\\TwinCAT\\3.1\\Components\\Base\\TcSysManRM.x64.dll'
SMDS_NOT_DISABLED = 0
SMDS_DISABLED = 1
SMDS_PARENT_DISABLED = 2
DISABLED_STATE = c_int
ENVCAT_ALL = 0
ENVCAT_TWINCAT = 1
ENVCAT_SHELL = 2
ENVCAT_VISUAL_STUDIO = 3
ENVIRONMENT_CATEGORY = c_int
ENVCONTEXT_LOCAL = 0
ENVCONTEXT_TARGET = 1
ENVIRONMENT_CONTEXT = c_int

class ITcSmTreeItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSmTreeItem Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A935C4B0-668C-42C9-9815-0441FCB623C6}')
    _idlflags_ = ['oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Name(self) -> hints.Incomplete:
        ...

    def _set_Name(self, pName: hints.Incomplete) -> hints.Hresult:
        ...
    Name = hints.normal_property(_get_Name, _set_Name)

    def _get_ItemType(self) -> hints.Incomplete:
        ...
    ItemType = hints.normal_property(_get_ItemType)

    def _get_ItemSubType(self) -> hints.Incomplete:
        ...

    def _set_ItemSubType(self, pnSubType: hints.Incomplete) -> hints.Hresult:
        ...
    ItemSubType = hints.normal_property(_get_ItemSubType, _set_ItemSubType)

    def _get_ItemSubTypeName(self) -> hints.Incomplete:
        ...
    ItemSubTypeName = hints.normal_property(_get_ItemSubTypeName)

    def _get_Comment(self) -> hints.Incomplete:
        ...

    def _set_Comment(self, pComment: hints.Incomplete) -> hints.Hresult:
        ...
    Comment = hints.normal_property(_get_Comment, _set_Comment)

    def _get_Parent(self) -> 'ITcSmTreeItem':
        ...
    Parent = hints.normal_property(_get_Parent)

    def _get_Disabled(self) -> hints.Incomplete:
        ...

    def _set_Disabled(self, pVal: hints.Incomplete) -> hints.Hresult:
        ...
    Disabled = hints.normal_property(_get_Disabled, _set_Disabled)

    def _get_PathName(self) -> hints.Incomplete:
        ...
    PathName = hints.normal_property(_get_PathName)

    def _get_Child(self, n: hints.Incomplete) -> 'ITcSmTreeItem':
        ...
    Child = hints.named_property('Child', _get_Child)

    def _get_ChildCount(self) -> hints.Incomplete:
        ...
    ChildCount = hints.normal_property(_get_ChildCount)

    def _get_Var(self, nInOut: hints.Incomplete, n: hints.Incomplete) -> 'ITcSmTreeItem':
        ...
    Var = hints.named_property('Var', _get_Var)

    def _get_VarCount(self, nInOut: hints.Incomplete) -> hints.Incomplete:
        ...
    VarCount = hints.named_property('VarCount', _get_VarCount)

    def CreateChild(self, bstrName: hints.Incomplete, nSubType: hints.Incomplete=..., bstrBefore: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> 'ITcSmTreeItem':
        ...

    def DeleteChild(self, bstrName: hints.Incomplete) -> hints.Hresult:
        ...

    def ImportChild(self, bstrFile: hints.Incomplete=..., bstrBefore: hints.Incomplete=..., bReconnect: hints.Incomplete=..., bstrName: hints.Incomplete=...) -> 'ITcSmTreeItem':
        ...

    def ExportChild(self, bstrName: hints.Incomplete, bstrFile: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ProduceXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ConsumeXml(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def GetLastXmlError(self) -> hints.Incomplete:
        ...

    def LookupChild(self, bstrName: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

class ITcSmTreeItem2(ITcSmTreeItem):
    """ITcSmTreeItem2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{32883049-7ABE-454C-8301-FE41432F72B7}')
    _idlflags_ = ['oleautomation']

    def _get_ResourcesCount(self) -> hints.Incomplete:
        ...
    ResourcesCount = hints.normal_property(_get_ResourcesCount)

    def ChangeChildSubType(self, bstrChild: hints.Incomplete, nNewSubType: hints.Incomplete, bAggressive: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> 'ITcSmTreeItem2':
        ...

    def ClaimResources(self, resourceIdx: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcSmTreeItem3(ITcSmTreeItem2):
    """ITcSmTreeItem3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3288304A-7ABE-454C-8301-FE41432F72B7}')
    _idlflags_ = ['hidden', 'oleautomation']

    def CompareItem(self, pItem: hints.Incomplete, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcSmTreeItem4(ITcSmTreeItem3):
    """ITcSmTreeItem4 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{78CC4030-82E4-4D5B-A6CE-7EDB53D897E4}')
    _idlflags_ = ['hidden', 'oleautomation']

    def _get_TreeItemId(self) -> hints.Incomplete:
        ...
    TreeItemId = hints.normal_property(_get_TreeItemId)

    def _get_ToolWindowId(self) -> hints.Incomplete:
        ...
    ToolWindowId = hints.normal_property(_get_ToolWindowId)

    def _get_Project(self) -> hints.Incomplete:
        ...
    Project = hints.normal_property(_get_Project)

class ITcSmTreeItem5(ITcSmTreeItem4):
    """ITcSmTreeItem5 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{54A66FEE-32BC-40B4-90B2-FCE34EF9C941}')
    _idlflags_ = ['oleautomation']

    def _get_LanguageIndependentName(self) -> hints.Incomplete:
        ...
    LanguageIndependentName = hints.normal_property(_get_LanguageIndependentName)

class ITcSmTreeItem6(ITcSmTreeItem5):
    """ITcSmTreeItem6 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{33316A3B-AF99-4AF0-893A-D665D23A11BC}')
    _idlflags_ = ['oleautomation']

    def _get_SaveInOwnFile(self) -> hints.Incomplete:
        ...

    def _set_SaveInOwnFile(self, pSaveInOwnFile: hints.Incomplete) -> hints.Hresult:
        ...
    SaveInOwnFile = hints.normal_property(_get_SaveInOwnFile, _set_SaveInOwnFile)

    def _get_SignFile(self) -> hints.Incomplete:
        ...

    def _set_SignFile(self, pSignFile: hints.Incomplete) -> hints.Hresult:
        ...
    SignFile = hints.normal_property(_get_SignFile, _set_SignFile)

    def _get_EncryptFile(self) -> hints.Incomplete:
        ...

    def _set_EncryptFile(self, pEncryptFile: hints.Incomplete) -> hints.Hresult:
        ...
    EncryptFile = hints.normal_property(_get_EncryptFile, _set_EncryptFile)

    def _get_ObjectProtectionLevel(self) -> hints.Incomplete:
        ...

    def _set_ObjectProtectionLevel(self, pOpl: hints.Incomplete) -> hints.Hresult:
        ...
    ObjectProtectionLevel = hints.normal_property(_get_ObjectProtectionLevel, _set_ObjectProtectionLevel)

class ITcModuleManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcModuleManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{85851A40-68E9-494B-8FDA-5537E51972CB}')
    _idlflags_ = ['oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_ModuleCount(self) -> hints.Incomplete:
        ...
    ModuleCount = hints.normal_property(_get_ModuleCount)

    def LookupModule(self, oid: hints.Incomplete, riid: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetOnlineModulePara(self, oid: hints.Incomplete, pid: hints.Incomplete, maxData: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetOnlineModulePara(self, oid: hints.Incomplete, pid: hints.Incomplete, vData: hints.Incomplete) -> hints.Hresult:
        ...

    def GetOnlineModuleParaDWORD(self, oid: hints.Incomplete, pid: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetOnlineModuleParaDWORD(self, oid: hints.Incomplete, pid: hints.Incomplete, data: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSysManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSysManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{25FC8633-1B78-4F0D-A4F8-A96DACCC110E}')
    _idlflags_ = ['dual', 'oleautomation']

    def OpenConfiguration(self, bstrFile: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SaveConfiguration(self, bstrFile: hints.Incomplete=...) -> hints.Hresult:
        ...

    def NewConfiguration(self) -> hints.Hresult:
        ...

    def ActivateConfiguration(self) -> hints.Hresult:
        ...

    def LookupTreeItem(self, bstrItem: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

    def StartRestartTwinCAT(self) -> hints.Hresult:
        ...

    def IsTwinCATStarted(self) -> hints.Incomplete:
        ...

    def LinkVariables(self, bstrV1: hints.Incomplete, bstrV2: hints.Incomplete, offs1: hints.Incomplete=..., offs2: hints.Incomplete=..., size: hints.Incomplete=...) -> hints.Hresult:
        ...

    def UnlinkVariables(self, bstrV1: hints.Incomplete, bstrV2: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcSysManager2(ITcSysManager):
    """ITcSysManager2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3B08AA01-3D86-4E68-BF72-CF9CF6F14B25}')
    _idlflags_ = ['dual', 'oleautomation']

    def SetTargetNetId(self, bstrNetId: hints.Incomplete=...) -> hints.Hresult:
        ...

    def GetTargetNetId(self) -> hints.Incomplete:
        ...

    def GetLastErrorMessages(self) -> hints.Incomplete:
        ...

class ITcSysManager3(ITcSysManager2):
    """ITcSysManager3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3B08AA02-3D86-4E68-BF72-CF9CF6F14B25}')
    _idlflags_ = ['dual', 'oleautomation']

    def LookupTreeItemById(self, ItemType: hints.Incomplete, itemId: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

    def ProduceMappingInfo(self) -> hints.Incomplete:
        ...

    def ConsumeMappingInfo(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def ClearMappingInfo(self) -> hints.Hresult:
        ...

class ITcSysManager4(ITcSysManager3):
    """ITcSysManager4 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3B08AA03-3D86-4E68-BF72-CF9CF6F14B25}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetTypeSystem(self) -> 'ITcTypeSystem':
        ...

    def GetModuleManager(self) -> 'ITcModuleManager':
        ...

    def QueryTreeItems(self, bstrCategory: hints.Incomplete) -> 'ITcSmEnumTreeItem':
        ...

class ITcSysManager5(ITcSysManager4):
    """ITcSysManager5 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{17F52E34-8BF2-40B3-AF1D-E81A510204B1}')
    _idlflags_ = ['dual', 'oleautomation']

    def SelectECatModuleByIdent(self, moduleIdent: hints.Incomplete, bstrCaption: hints.Incomplete, currentOid: hints.Incomplete=...) -> 'ITcSmTreeItem':
        ...

class ITcSysManager6(ITcSysManager5):
    """ITcSysManager6 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E94E1029-92BE-4C94-A58E-A97DFAC6DF70}')
    _idlflags_ = ['dual', 'oleautomation']

    def TryLookupTreeItem(self, bstrItem: hints.Incomplete) -> tuple['ITcSmTreeItem', hints.Incomplete]:
        ...

    def TestItemPath(self, bstrItem: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcSysManager7(ITcSysManager6):
    """ITcSysManager7 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{52B66A90-56F6-4F45-BFDD-153D552D1FB5}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ConfigurationManager(self) -> 'ITcConfigManager':
        ...
    ConfigurationManager = hints.normal_property(_get_ConfigurationManager)

class ITcSysManager8(ITcSysManager7):
    """ITcSysManager8 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{7C9CF057-9FD0-4F34-A59C-32B6E4F8A1AD}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Environment(self) -> 'ITcEnvironment':
        ...
    Environment = hints.normal_property(_get_Environment)

    def _get_SignFile(self) -> hints.Incomplete:
        ...

    def _set_SignFile(self, pSignFile: hints.Incomplete) -> hints.Hresult:
        ...
    SignFile = hints.normal_property(_get_SignFile, _set_SignFile)

    def _get_EncryptFile(self) -> hints.Incomplete:
        ...

    def _set_EncryptFile(self, pEncryptFile: hints.Incomplete) -> hints.Hresult:
        ...
    EncryptFile = hints.normal_property(_get_EncryptFile, _set_EncryptFile)

    def _get_ObjectProtectionLevel(self) -> hints.Incomplete:
        ...

    def _set_ObjectProtectionLevel(self, pOpl: hints.Incomplete) -> hints.Hresult:
        ...
    ObjectProtectionLevel = hints.normal_property(_get_ObjectProtectionLevel, _set_ObjectProtectionLevel)

class ITcSysManager9(ITcSysManager8):
    """ITcSysManager9 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{F2F92CE3-0AC1-4EEA-897B-AACC62102E14}')
    _idlflags_ = ['dual', 'oleautomation']

    def SaveAsArchive(self, bstrArchivePath: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSysManager10(ITcSysManager9):
    """ITcSysManager10 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3B56A5CE-0C02-440B-8CED-F1F3E83F66ED}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_DTE(self) -> hints.Incomplete:
        ...
    DTE = hints.normal_property(_get_DTE)

    def _get_VsProject(self) -> hints.Incomplete:
        ...
    VsProject = hints.normal_property(_get_VsProject)

class ITcSysManager11(ITcSysManager10):
    """ITcSysManager11 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{18FD9A74-074C-4454-8C77-762A87F8A273}')
    _idlflags_ = ['dual', 'oleautomation']

    def SelectSafetyModuleByIdent(self, protocolType: hints.Incomplete, vendorId: hints.Incomplete, moduleIdent: hints.Incomplete, bstrCaption: hints.Incomplete, currentOid: hints.Incomplete=...) -> 'ITcSmTreeItem':
        ...

    def _get_AutoSaveProjectToTarget(self) -> hints.Incomplete:
        ...

    def _set_AutoSaveProjectToTarget(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    AutoSaveProjectToTarget = hints.normal_property(_get_AutoSaveProjectToTarget, _set_AutoSaveProjectToTarget)

class ITcSysManager12(ITcSysManager11):
    """ITcSysManager12 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FEE0D4AB-6630-4804-B17A-F789E30FD576}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_TcVersionFixed(self) -> hints.Incomplete:
        ...

    def _set_TcVersionFixed(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    TcVersionFixed = hints.normal_property(_get_TcVersionFixed, _set_TcVersionFixed)

class ITcTypeSystem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcTypeSystem Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FD56539D-C78A-4A22-9A69-1A7BA9E59E19}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_TypeCount(self) -> hints.Incomplete:
        ...
    TypeCount = hints.normal_property(_get_TypeCount)

    def _get_Type(self, n: hints.Incomplete) -> 'ITcTypeInstance':
        ...
    Type = hints.named_property('Type', _get_Type)

    def LookupType(self, Guid: hints.Incomplete) -> 'ITcTypeInstance':
        ...

    def CreateType(self, xml: hints.Incomplete) -> 'ITcTypeInstance':
        ...

    def DeleteType(self, Guid: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmEnumTreeItem(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmEnumTreeItem Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{8914D1BA-DA8F-43F6-8A09-16AA563E7D9E}')
    _idlflags_ = ['oleautomation']

    def Next(self, celt: hints.Incomplete) -> tuple['ITcSmTreeItem', hints.Incomplete]:
        ...

    def Skip(self, celt: hints.Incomplete) -> hints.Hresult:
        ...

    def Reset(self) -> hints.Hresult:
        ...

    def Clone(self) -> 'ITcSmEnumTreeItem':
        ...

class ITcConfigManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcConfigManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{BAB7A636-B651-4AA0-B505-8D64013ABDF2}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ActiveTargetPlatform(self) -> hints.Incomplete:
        ...

    def _set_ActiveTargetPlatform(self, pPlatformId: hints.Incomplete) -> hints.Hresult:
        ...
    ActiveTargetPlatform = hints.normal_property(_get_ActiveTargetPlatform, _set_ActiveTargetPlatform)

    def _get_TargetPlatforms(self) -> hints.Incomplete:
        ...
    TargetPlatforms = hints.normal_property(_get_TargetPlatforms)

class ITcEnvironment(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Interface for Environment Variables access"""
    _case_insensitive_ = True
    _iid_ = GUID('{6D633989-A9D0-441D-9A4A-E3FFC5BAB25F}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetVariableNames(self, ectx: hints.Incomplete=..., eCat: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GetVariableValue(self, bstrName: hints.Incomplete, eContext: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def Expand(self, bstrString: hints.Incomplete, eContext: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GetEnvStrings(self, ectx: hints.Incomplete=..., eCat: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcTypeInstance(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcTypeInstance Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{8325CBCA-52DE-4DEF-B1E4-5E621EF70D8F}')
    _idlflags_ = ['dual', 'oleautomation']

    def ExportXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ImportXml(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Guid(self) -> hints.Incomplete:
        ...
    Guid = hints.normal_property(_get_Guid)

    def _get_BaseType(self) -> 'ITcTypeInstance':
        ...
    BaseType = hints.normal_property(_get_BaseType)

    def _get_IecDeclaration(self) -> hints.Incomplete:
        ...
    IecDeclaration = hints.normal_property(_get_IecDeclaration)

    def QueryDependingTypes(self, bRecursive: hints.Incomplete=..., bIgnoreGlobalTypes: hints.Incomplete=...) -> 'ITcEnumTypeGuid':
        ...

class ITcSysManager13(ITcSysManager12):
    """ITcSysManager13 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{DB5AA150-F537-4025-BCD5-BAD3913A960E}')
    _idlflags_ = ['dual', 'oleautomation']

    def CreateItemCollection(self, bAllowDuplicates: hints.Incomplete=...) -> 'ITcTreeItemCollection2':
        ...

class ITcSysManager14(ITcSysManager13):
    """ITcSysManager14 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4304D7CF-68A9-4148-8350-B4091A67C98F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_CurrentProjectVariant(self) -> hints.Incomplete:
        ...

    def _set_CurrentProjectVariant(self, pPvName: hints.Incomplete) -> hints.Hresult:
        ...
    CurrentProjectVariant = hints.normal_property(_get_CurrentProjectVariant, _set_CurrentProjectVariant)

    def _get_ProjectVariantConfig(self) -> hints.Incomplete:
        ...

    def _set_ProjectVariantConfig(self, pXML: hints.Incomplete) -> hints.Hresult:
        ...
    ProjectVariantConfig = hints.normal_property(_get_ProjectVariantConfig, _set_ProjectVariantConfig)

    def _get_ProjectVariantItems(self) -> hints.Incomplete:
        ...

    def _set_ProjectVariantItems(self, pXML: hints.Incomplete) -> hints.Hresult:
        ...
    ProjectVariantItems = hints.normal_property(_get_ProjectVariantItems, _set_ProjectVariantItems)

    def _get_PinnedTcVersion(self) -> hints.Incomplete:
        ...
    PinnedTcVersion = hints.normal_property(_get_PinnedTcVersion)

class ITcTreeItemCollection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """TreeItem Collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{70E409DE-DF1F-42B9-9B25-12422919BC38}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, vIndex: hints.Incomplete) -> 'ITcSmTreeItem7':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

class ITcTreeItemCollection2(ITcTreeItemCollection):
    """TreeItem Collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{688FAE26-DBDE-44FC-A060-2AA35DC34285}')
    _idlflags_ = ['dual', 'oleautomation']

    def Add(self, pItem: hints.Incomplete) -> hints.Hresult:
        ...

    def AddRange(self, pColl: hints.Incomplete) -> hints.Hresult:
        ...

    def Remove(self, pItem: hints.Incomplete) -> hints.Incomplete:
        ...

    def Clear(self) -> hints.Hresult:
        ...

    def Contains(self, pItem: hints.Incomplete) -> hints.Incomplete:
        ...

    def ContainsPath(self, PathName: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcEnumTypeGuid(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcEnumTypeGuid Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B00C3739-8A59-4546-BAAF-24080D12BB1D}')
    _idlflags_ = ['oleautomation']

    def Next(self, celt: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def Skip(self, celt: hints.Incomplete) -> hints.Hresult:
        ...

    def Reset(self) -> hints.Hresult:
        ...

    def Clone(self) -> 'ITcEnumTypeGuid':
        ...

class ITcSysManager15(ITcSysManager14):
    """ITcSysManager15 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A8AFC0ED-6B37-43DA-A8BC-603A62310A5C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_PlcStandaloneMode(self) -> hints.Incomplete:
        ...
    PlcStandaloneMode = hints.normal_property(_get_PlcStandaloneMode)

class ITcSmTreeItem7(ITcSmTreeItem6):
    """ITcSysManager7 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{7FD2809C-C485-4DC9-9DFA-B2DC8A70D002}')
    _idlflags_ = ['oleautomation']

    def _get_ChildItems(self) -> 'ITcTreeItemCollection':
        ...
    ChildItems = hints.normal_property(_get_ChildItems)

    def _get_SystemManager(self) -> 'ITcSysManager12':
        ...
    SystemManager = hints.normal_property(_get_SystemManager)

class TcSysManagerRM(CoClass):
    _reg_clsid_ = GUID('{B5A42A3C-6BE5-49EB-B57E-5A53CEF75319}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{7B75909C-BB93-4B6C-814B-6378D36C2C58}', 1, 0)

class ITcRemoteManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcRemoteManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{2DC71697-BC29-4DB5-93E8-A63F54D252FD}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Version(self) -> hints.Incomplete:
        ...

    def _set_Version(self, bstrVersion: hints.Incomplete) -> hints.Hresult:
        ...
    Version = hints.normal_property(_get_Version, _set_Version)

    def _get_Versions(self) -> hints.Incomplete:
        ...
    Versions = hints.normal_property(_get_Versions)

    def SetComponentVersion(self, bstrComponent: hints.Incomplete, bstrVersion: hints.Incomplete) -> hints.Hresult:
        ...

    def GetComponentVersion(self, bstrComponent: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetComponentVersions(self, bstrComponent: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcSysManagerRM(ITcRemoteManager):
    _case_insensitive_ = True
    _iid_ = GUID('{ACC64194-84D7-4676-92C0-FBFF36B0031D}')
    _idlflags_ = ['dual', 'nonextensible', 'oleautomation']

    def CreateSysManager(self, riid: hints.Incomplete, bstrVersion: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def CreateSysManager15(self, bstrVersion: hints.Incomplete=...) -> 'ITcSysManager15':
        ...

class Library(object):
    name = 'TcSysManRMLib'
    _reg_typelib_ = ('{7B75909C-BB93-4B6C-814B-6378D36C2C58}', 1, 0)
__all__ = ['ITcSysManager2', 'ENVCAT_VISUAL_STUDIO', 'ITcSysManager8', 'ITcSmTreeItem3', 'ENVCONTEXT_LOCAL', 'ITcRemoteManager', 'ENVCAT_ALL', 'typelib_path', 'ENVIRONMENT_CONTEXT', 'ITcConfigManager', 'ENVCAT_TWINCAT', 'ENVCONTEXT_TARGET', 'ITcTypeSystem', 'ITcSysManager11', 'ENVIRONMENT_CATEGORY', 'ITcSysManager12', 'ENVCAT_SHELL', 'ITcSysManager13', 'ITcSysManager7', 'ITcSmTreeItem6', 'ITcSmTreeItem5', 'ITcSysManager3', 'ITcSmTreeItem', 'Library', 'ITcSysManager5', 'ITcSysManagerRM', 'ITcSysManager', 'ITcSysManager6', 'TcSysManagerRM', 'ITcTreeItemCollection', 'ITcEnvironment', 'ITcSmTreeItem2', 'ITcSysManager14', 'ITcSysManager9', 'ITcSysManager15', 'ITcSmTreeItem7', 'ITcSmEnumTreeItem', 'ITcSysManager10', 'SMDS_NOT_DISABLED', 'ITcTypeInstance', 'ITcEnumTypeGuid', 'ITcSmTreeItem4', 'SMDS_PARENT_DISABLED', 'ITcSysManager4', 'SMDS_DISABLED', 'DISABLED_STATE', 'ITcTreeItemCollection2', 'ITcModuleManager']
