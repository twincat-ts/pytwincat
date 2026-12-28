from ctypes import *
from comtypes.gen import _00020430_0000_0000_C000_000000000046_0_2_0 as _00020430_0000_0000_C000_000000000046_0_2_0
from comtypes import _check_version as _check_version, BSTR as BSTR, CoClass as CoClass, COMMETHOD as COMMETHOD, dispid as dispid, GUID as GUID, helpstring as helpstring, IUnknown as IUnknown, wireHWND as wireHWND
from ctypes import HRESULT as HRESULT
from ctypes.wintypes import VARIANT_BOOL as VARIANT_BOOL
from comtypes.automation import _midlSAFEARRAY as _midlSAFEARRAY, VARIANT as VARIANT
from typing import TYPE_CHECKING as TYPE_CHECKING
from comtypes import hints as hints
_lcid = 0
typelib_path = 'C:\\Program Files (x86)\\Beckhoff\\TwinCAT\\3.1\\Components\\Base\\TypeLib\\3.4\\TCatSysManager.tlb'
WSTRING = c_wchar_p
STRING = c_char_p
RTS_Unsupported = 0
RTS_Stopped = 1
RTS_Running = 2
RTS_Timeout = 3
RTS_Unknown = 4
RTS_ConfigMode = 5
RTS_FreeRunMode = 6
RTS_Exception = 7
RTIMESTATUS = c_int
PLC_APPSTATE_UNKNOWN = -1
PLC_APPSTATE_NONE = 0
PLC_APPSTATE_RUN = 1
PLC_APPSTATE_STOP = 2
PLC_APPSTATE_HALT_ON_BP = 3
PLC_APPSTATE_DEBUG_STEP = 4
PLC_APPSTATE_SINGLE_CYCLE = 5
PLC_APPSTATE = c_int
SMET_PAGE = 0
SMET_VIEW = 1
SMET_APP = 2
SMET_TREE = 3
__MIDL___MIDL_itf_TCatSysManager_0000_0116_0001 = c_int
DTCG_ADD = 0
DTCG_DEL = 1
__MIDL___MIDL_itf_TCatSysManager_0000_0154_0001 = c_int
PLC_OPSTATE_NONE = 0
PLC_OPSTATE_PROGRAMLOADED = 1
PLC_OPSTATE_DOWNLOAD = 2
PLC_OPSTATE_ONLINECHANGE = 4
PLC_OPSTATE_STOREBOOTPROJECT = 8
PLC_OPSTATE_FORCEACTIVE = 16
PLC_OPSTATE_EXCEPTION = 32
PLC_OPSTATE_RUNAFTERDOWNLOAD = 64
PLC_OPSTATE_STOREBOOTPROJECTONLY = 128
PLC_OPSTATE_EXIT = 256
PLC_OPSTATE_DELETE = 512
PLC_OPSTATE_RESET = 1024
PLC_OPSTATE_RETAINMISMATCH = 2048
PLC_OPSTATE_BOOTPROJECTVALID = 4096
PLC_OPSTATE_LOADBOOTPROJECT = 8192
PLC_OPSTATE_FLOWACTIVE = 16384
PLC_OPSTATE_RUNINFLASH = 32768
PLC_OPSTATE_COREDUMPLOADED = 131072
PLC_OPSTATE_ECECUTIONPOINTSACTIVE = 262144
PLC_OPSTATE_DUMPCREATING = 524288
PLC_OPSTATE = c_int
TC_OBJ_PROTECTION_VIEW = 0
TC_OBJ_PROTECTION_DELETE = 1
TC_OBJ_PROTECTION_MODIFY = 2
TC_OBJ_PROTECTION_ARCHILD = 3
TC_OBJ_PROTECTION_MAX = 4
TC_OBJ_PROTECTION = c_int
COMPARE_MODE_DISABLED = 0
COMPARE_MODE_ENABLED = 1
__MIDL___MIDL_itf_TCatSysManager_0000_0000_0001 = c_int
SMDS_NOT_DISABLED = 0
SMDS_DISABLED = 1
SMDS_PARENT_DISABLED = 2
DISABLED_STATE = c_int
ARCHIVE_IMPORTMODE_ADD = 1
ARCHIVE_IMPORTMODE_RENAME = 2
ARCHIVE_IMPORTMODE_OVERWRITE = 4
ARCHIVE_IMPORTMODE_ADDRENAME = 3
ARCHIVE_IMPORTMODE_ADDOVERWRITE = 5
TCARCHIVE_IMPORTMODE = c_int
PV_NONE = 0
PV_ALL = 1
PV_SELECTED = 2
TCPV_PARA_VALUES = c_int
PLC_LOGIN_FLAGS_NONE = 0
PLC_LOGIN_FLAGS_REGULAR = 1
PLC_LOGIN_FLAGS_FORCEONLINECHANGE = 2
PLC_LOGIN_FLAGS_FORCEDOWNLOAD = 4
PLC_LOGIN_FLAGS_FORCECOMPILECODE = 16
PLC_LOGIN_FLAGS_FORCEGENERATECODE = 32
PLC_LOGIN_FLAGS_SILENT = 256
PLC_LOGIN_FLAGS = c_int
PLC_RESET_TYPE_None = 0
PLC_RESET_TYPE_Cold = 1
PLC_RESET_TYPE_Origin = 2
PLC_RESET_TYPE = c_int
TcEncryptionType_None = 0
TcEncryptionType_Target = 1
TcEncryptionType_Volume = 2
TcEncryptionType_MAX = 2
TcEncryptionType = c_int
ARCHIVE_SELECTIONMODE_ALL = 1
ARCHIVE_SELECTIONMODE_TWINCATOBJECTS = 2
TCARCHIVE_SELECTIONMODE = c_int
ENVCAT_ALL = 0
ENVCAT_TWINCAT = 1
ENVCAT_SHELL = 2
ENVCAT_VISUAL_STUDIO = 3
ENVIRONMENT_CATEGORY = c_int
PDT_DOWNLOAD = 0
PDT_ONLINECHANGE = 1
PDT_BOOTPROJECT = 2
PLC_DOWNLOAD_TYPES = c_int
IECLANGUAGE_NONE = 0
IECLANGUAGE_ST = 1
IECLANGUAGE_IL = 2
IECLANGUAGE_SFC = 3
IECLANGUAGE_FBD = 4
IECLANGUAGE_CFC = 5
IECLANGUAGE_LD = 6
IECLANGUAGE_UMLCD = 7
IECLANGUAGE_UMLSC = 8
IECLANGUAGE_UMLAD = 9
IECLANGUAGETYPES = c_int
TCNPIT_ALL = 0
TCNPIT_REFERENCED_LIBRARIES = 1
TCNPIT_SOURCES_AND_FOLDERS = 2
TCNPIT_ACTIVE_SECURITY = 3
TCNPIT_NOACCESS = 4
__MIDL___MIDL_itf_TCatSysManager_0000_0166_0001 = c_int
TCMB_OK = 0
TCMB_OKCANCEL = 1
TCMB_ABORTRETRYIGNORE = 2
TCMB_YESNOCANCEL = 3
TCMB_YESNO = 4
TCMB_RETRYCANCEL = 5
TCMB_CANCELTRYCONTINUE = 6
TCMB_ICONSTOP = 16
TCMB_ICONQUESTION = 32
TCMB_ICONWARNING = 48
TCMB_ICONINFORMATION = 64
__MIDL___MIDL_itf_TCatSysManager_0000_0153_0001 = c_int
TCMB_IDOK = 1
TCMB_IDCANCEL = 2
TCMB_IDABORT = 3
TCMB_IDRETRY = 4
TCMB_IDIGNORE = 5
TCMB_IDYES = 6
TCMB_IDNO = 7
__MIDL___MIDL_itf_TCatSysManager_0000_0153_0002 = c_int
DISPID_PROPS_NAME = 1
DISPID_PROPS_ITEMTYPE = 2
DISPID_PROPS_DISABLED = 7
DISPID_PROPS_PATHNAME = 8
DISPID_PROPS_SAVEOWNFILE = 29
DISPID_PROPS_SIGNFILE = 30
DISPID_PROPS_ENCRYPTFILE = 31
DISPID_PROPS_OPLEVEL = 32
DISPID_PROPS_TCVERSIONFIXED = 38
DISPID_PROPS_PVDISABLE = 40
DISPID_PROPS_PVPARAMETER = 41
DISPID_PROPS_PVLINK = 42
DISPID_PROPS_PVDEFINE = 43
DISPID_PROPS_PVSPARAMETER = 44
DISPID_PROPS_PVSIMULATION = 45
DISPID_PROPS_PLC2_NAME = 420
DISPID_PROPS_PLC2_KIND = 421
DISPID_PROPS_PLC2_ID = 422
DISPID_PROPS_PLC2_TYPE = 423
DISPID_PROPS_PLC2_PATH = 424
DISPID_PROPS_PLC2_COMPILE = 425
DISPID_PROPS = c_int
TCNPIE_NONE = 0
TCNPIE_PROJECT_RELATIVE_PATH = 1
__MIDL___MIDL_itf_TCatSysManager_0000_0166_0002 = c_int
TSM_DEV_TYPE_UNKNOWN = 0
TSM_DEV_TYPE_C1220 = 1
TSM_DEV_TYPE_C1200 = 2
TSM_DEV_TYPE_SPC3 = 3
TSM_DEV_TYPE_CIF30DPM = 4
TSM_DEV_TYPE_CIF40IBSM = 5
TSM_DEV_TYPE_BKHFPC = 6
TSM_DEV_TYPE_CP5412A2 = 7
TSM_DEV_TYPE_SERCANSISA = 8
TSM_DEV_TYPE_LPTPORT = 9
TSM_DEV_TYPE_DPRAM = 10
TSM_DEV_TYPE_COMPORT = 11
TSM_DEV_TYPE_CIF30CAN = 12
TSM_DEV_TYPE_CIF30PB = 13
TSM_DEV_TYPE_BKHFCP2030 = 14
TSM_DEV_TYPE_IBSSCIT = 15
TSM_DEV_TYPE_CIF30IBM = 16
TSM_DEV_TYPE_CIF30DNM = 17
TSM_DEV_TYPE_FCXXXX = 18
TSM_DEV_TYPE_CIF50PB = 19
TSM_DEV_TYPE_CIF50IBM = 20
TSM_DEV_TYPE_CIF50DNM = 21
TSM_DEV_TYPE_CIF50CAN = 22
TSM_DEV_TYPE_CIF60PB = 23
TSM_DEV_TYPE_CIF60DNM = 24
TSM_DEV_TYPE_CIF60CAN = 25
TSM_DEV_TYPE_CIF104DP = 26
TSM_DEV_TYPE_C104PB = 27
TSM_DEV_TYPE_C104IBM = 28
TSM_DEV_TYPE_C104CAN = 29
TSM_DEV_TYPE_C104DNM = 30
TSM_DEV_TYPE_BKHFCP9030 = 31
TSM_DEV_TYPE_SMB = 32
TSM_DEV_TYPE_PBMON = 33
TSM_DEV_TYPE_CP5613 = 34
TSM_DEV_TYPE_CIF60IBM = 35
TSM_DEV_TYPE_FC200X = 36
TSM_DEV_TYPE_FC3100_OLD = 37
TSM_DEV_TYPE_FC3100 = 38
TSM_DEV_TYPE_FC5100 = 39
TSM_DEV_TYPE_FC5200 = 41
TSM_DEV_TYPE_BKHFNCBP = 43
TSM_DEV_TYPE_SERCANSPCI = 44
TSM_DEV_TYPE_ETHERNET = 45
TSM_DEV_TYPE_SERCONPCI = 46
TSM_DEV_TYPE_IBSSCRIRTLK = 47
TSM_DEV_TYPE_FC7500 = 48
TSM_DEV_TYPE_CIF30IBS = 49
TSM_DEV_TYPE_CIF50IBS = 50
TSM_DEV_TYPE_C104IBS = 51
TSM_DEV_TYPE_BKHFCP9040 = 52
TSM_DEV_TYPE_BKHFAH2000 = 53
TSM_DEV_TYPE_BKHFCP9035 = 54
TSM_DEV_TYPE_AH2000MC = 55
TSM_DEV_TYPE_FC3100MON = 56
TSM_DEV_TYPE_USB = 57
TSM_DEV_TYPE_FC5100MON = 58
TSM_DEV_TYPE_FC5200MON = 59
TSM_DEV_TYPE_FC3100SLV = 60
TSM_DEV_TYPE_FC5100SLV = 61
TSM_DEV_TYPE_FC5200SLV = 62
TSM_DEV_TYPE_IBSSCITPCI = 63
TSM_DEV_TYPE_IBSSCRIRTLKPCI = 64
TSM_DEV_TYPE_CX1100_BK = 65
TSM_DEV_TYPE_ENETRTMP = 66
TSM_DEV_TYPE_CX1500_M200 = 67
TSM_DEV_TYPE_CX1500_B200 = 68
TSM_DEV_TYPE_CX1500_M310 = 69
TSM_DEV_TYPE_CX1500_B310 = 70
TSM_DEV_TYPE_CX1500_M510 = 71
TSM_DEV_TYPE_CX1500_B510 = 72
TSM_DEV_TYPE_CX1500_M520 = 73
TSM_DEV_TYPE_CX1500_B520 = 74
TSM_DEV_TYPE_CX1500_M750 = 75
TSM_DEV_TYPE_CX1500_B750 = 76
TSM_DEV_TYPE_BX_BK = 77
TSM_DEV_TYPE_BX_M510 = 78
TSM_DEV_TYPE_BX_B310 = 79
TSM_DEV_TYPE_IBSSCRIRTPCI = 80
TSM_DEV_TYPE_BX_B510 = 81
TSM_DEV_TYPE_BX_B520 = 82
TSM_DEV_TYPE_BC3150 = 83
TSM_DEV_TYPE_BC5150 = 84
TSM_DEV_TYPE_BC5250 = 85
TSM_DEV_TYPE_EL6731 = 86
TSM_DEV_TYPE_EL6751 = 87
TSM_DEV_TYPE_EL6752 = 88
TSM_DEV_TYPE_COMPB = 89
TSM_DEV_TYPE_COMIBM = 90
TSM_DEV_TYPE_COMDNM = 91
TSM_DEV_TYPE_COMCAN = 92
TSM_DEV_TYPE_COMIBS = 93
TSM_DEV_TYPE_ETHERCAT = 94
TSM_DEV_TYPE_PROFINETIOCONTROLLER = 95
TSM_DEV_TYPE_PROFINETIODEVICE = 96
TSM_DEV_TYPE_EL6731SLV = 97
TSM_DEV_TYPE_EL6751SLV = 98
TSM_DEV_TYPE_EL6752SLV = 99
TSM_DEV_TYPE_C104PPB = 100
TSM_DEV_TYPE_C104PCAN = 101
TSM_DEV_TYPE_C104PDNM = 102
TSM_DEV_TYPE_BC8150 = 103
TSM_DEV_TYPE_BX9000 = 104
TSM_DEV_TYPE_CX9000_BK = 105
TSM_DEV_TYPE_EL6601 = 106
TSM_DEV_TYPE_BC9050 = 107
TSM_DEV_TYPE_BC9120 = 108
TSM_DEV_TYPE_ENETADAPTER = 109
TSM_DEV_TYPE_BC9020 = 110
TSM_DEV_TYPE_ETHERCATPROT = 111
TSM_DEV_TYPE_ETHERNETNVPROT = 112
TSM_DEV_TYPE_ETHERNETPNMPROT = 113
TSM_DEV_TYPE_EL6720 = 114
TSM_DEV_TYPE_ETHERNETPNSPROT = 115
TSM_DEV_TYPE_BKHFCP6608 = 116
TCSYSMANAGERDEVICETYPES = c_int
ENVCONTEXT_LOCAL = 0
ENVCONTEXT_TARGET = 1
ENVIRONMENT_CONTEXT = c_int
TSM_E_ITEMNOTFOUND = -1739522047
TSM_E_INVALIDITEMTYPE = -1739522046
TSM_E_INVALIDITEMSUBTYPE = -1739522045
TSM_E_MISMATCHINGITEMS = -1739522044
TSM_E_CORRUPTEDLINK = -1739522043
TSM_E_ITEMREFERENCED = -1739522042
TSM_E_ITEMDELETED = -1739522041
TSM_E_XMLERROR = -1739522040
TSM_E_INVALIDVINFO = -1739522039
TCSYSMANAGERHRESULTS = c_int
TCNPIA_NONE = 0
TCNPIA_CLEAR_SECURITY = 1
TCNPIA_HIDE_NOACCESS = 2
TCNPIA_ENABLE_USERDB = 3
__MIDL___MIDL_itf_TCatSysManager_0000_0166_0003 = c_int
TCSMEXTENSION_TYPE_NONE = 0
TCSMEXTENSION_TYPE_NOCAT = 1
TCSMEXTENSION_TYPE = c_int
PLCIMPORTOPTIONS_NONE = 0
PLCIMPORTOPTIONS_REPLACE = 1
PLCIMPORTOPTIONS_RENAME = 2
PLCIMPORTOPTIONS_SKIP = 3
PLCIMPORTOPTIONS = c_int
None_ = 0
Var = 1
VAR_INPUT = 2
VAR_OUTPUT = 3
VAR_IN_OUT = 4
VAR_TEMP = 5
VAR_STAT = 6
VAR_GLOBAL = 7
PLC_VARDECL_SCOPE = c_int
VARDECL_FLAGS_CONSTANT = 1
VARDECL_FLAGS_RETAIN = 2
VARDECL_FLAGS_PERSISTENT = 4
PLC_VARDECL_FLAGS = c_int
TREEITEMTYPE_UNKNOWN = 0
TREEITEMTYPE_TASK = 1
TREEITEMTYPE_DEVICE = 2
TREEITEMTYPE_IMAGE = 3
TREEITEMTYPE_MAPPING = 4
TREEITEMTYPE_BOX = 5
TREEITEMTYPE_TERM = 6
TREEITEMTYPE_VAR = 7
TREEITEMTYPE_VARGRP = 8
TREEITEMTYPE_IECPRJ = 9
TREEITEMTYPE_CNCPRJ = 10
TREEITEMTYPE_GSDMOD = 11
TREEITEMTYPE_CDL = 12
TREEITEMTYPE_IECLZS = 13
TREEITEMTYPE_LZSGRP = 14
TREEITEMTYPE_IODEF = 15
TREEITEMTYPE_ADDTASKS = 16
TREEITEMTYPE_DEVICEGRP = 17
TREEITEMTYPE_MAPGRP = 18
TREEITEMTYPE_NCDEF = 19
TREEITEMTYPE_NCAXISES = 20
TREEITEMTYPE_NCCHANNEL = 21
TREEITEMTYPE_NCAXIS = 22
TREEITEMTYPE_NCENCODER = 23
TREEITEMTYPE_NCDRIVE = 24
TREEITEMTYPE_NCCONTROLLER = 25
TREEITEMTYPE_NCGROUP = 26
TREEITEMTYPE_NCINTERPRETER = 27
TREEITEMTYPE_CANPDO = 30
TREEITEMTYPE_RTIMESET = 31
TREEITEMTYPE_BCPLC_VARS = 32
TREEITEMTYPE_FILENAME = 33
TREEITEMTYPE_DNETCONNECT = 34
TREEITEMTYPE_NVPUBLISHERVAR = 35
TREEITEMTYPE_NVSUBSCRIBERVAR = 36
TREEITEMTYPE_FLBCMD = 37
TREEITEMTYPE_NCTABLEGRP = 40
TREEITEMTYPE_NCTABLE = 41
TREEITEMTYPE_NCTABLESLAVE = 42
TREEITEMTYPE_EIPCONNECTION = 43
TREEITEMTYPE_PNIOAPI = 44
TREEITEMTYPE_PNIOMOD = 45
TREEITEMTYPE_PNIOSUBMOD = 46
TREEITEMTYPE_ETHETNETPROTOCOL = 47
TREEITEMTYPE_TCOMOBJECT = 48
TREEITEMTYPE_TCOMOBJECTGRP = 49
TREEITEMTYPE_UDPIPSENDDATA = 50
TREEITEMTYPE_UDPIPRECEIVEDATA = 51
TREEITEMTYPE_TCOMMAPPING = 52
TREEITEMTYPE_MODULECFGEDITGRP = 53
TREEITEMTYPE_MODULECFGEDIT = 54
TREEITEMTYPE_CCATSLOT = 55
TREEITEMTYPE_PROJECTDEF = 56
TREEITEMTYPE_PLCPROJECTDEF = 56
TREEITEMTYPE_TCOMPLCOBJECT = 57
TREEITEMTYPE_HIERARCHYNODE = 58
TREEITEMTYPE_LICENSE = 59
TREEITEMTYPE_FLBMODULE = 60
TREEITEMTYPE_EIPMASTERCONN = 61
TREEITEMTYPE_EIPMASTEREXPLMSG = 62
TREEITEMTYPE_EIPMASTERPRODUCERCONN = 63
TREEITEMTYPE_EIPMASTERCONSUMERCONN = 64
TREEITEMTYPE_USERMNG = 65
TREEITEMTYPE_MQTTPUBLISHERSYM = 66
TREEITEMTYPE_MQTTSUBSCRIBERSYM = 67
TREEITEMTYPE_NC3DEF = 70
TREEITEMTYPE_NC3AXES = 71
TREEITEMTYPE_NC3GRPS = 72
TREEITEMTYPE_NC3TABS = 73
TREEITEMTYPE_NC3OBJS = 74
TREEITEMTYPE_NC3CONTEXTS = 75
TREEITEMTYPE_NC3CONTEXT = 76
TREEITEMTYPE_LICENSE_DEVICE = 77
TREEITEMTYPE_NC3MOVER = 78
TREEITEMTYPE_ANALYTICSCONFIG = 100
TREEITEMTYPE_ANALYTICSLOGGER = 101
TREEITEMTYPE_ANALYTICSSTREAM = 102
TREEITEMTYPE_ANALYTICSSTREAMCONTEXT = 103
TREEITEMTYPE_CAMDEF = 200
TREEITEMTYPE_CAMGROUP = 201
TREEITEMTYPE_CAM = 202
TREEITEMTYPE_CAMENCODER = 203
TREEITEMTYPE_CAMTOOLGRP = 204
TREEITEMTYPE_CAMTOOL = 205
TREEITEMTYPE_LINEDEF = 300
TREEITEMTYPE_ISGDEF = 400
TREEITEMTYPE_ISGCHANNEL = 401
TREEITEMTYPE_ISGAGROUP = 402
TREEITEMTYPE_ISGAXIS = 403
TREEITEMTYPE_ISGVOLCOMPGRP = 404
TREEITEMTYPE_ISGVOLCOMP = 405
TREEITEMTYPE_RTSCONFIG = 500
TREEITEMTYPE_RTSAPP = 501
TREEITEMTYPE_RTSAPPTASK = 502
TREEITEMTYPE_RTSADI = 503
TREEITEMTYPE_CPPCONFIG = 504
TREEITEMTYPE_SPLCCONFIG = 505
TREEITEMTYPE_EXTFILE = 506
TREEITEMTYPE_PLCAPP = 600
TREEITEMTYPE_PLCFOLDER = 601
TREEITEMTYPE_PLCPOUPROG = 602
TREEITEMTYPE_PLCPOUFUNC = 603
TREEITEMTYPE_PLCPOUFB = 604
TREEITEMTYPE_PLCDUTENUM = 605
TREEITEMTYPE_PLCDUTSTRUCT = 606
TREEITEMTYPE_PLCDUTUNION = 607
TREEITEMTYPE_PLCACTION = 608
TREEITEMTYPE_PLCMETHOD = 609
TREEITEMTYPE_PLCITFMETH = 610
TREEITEMTYPE_PLCPROP = 611
TREEITEMTYPE_PLCITFPROP = 612
TREEITEMTYPE_PLCPROPGET = 613
TREEITEMTYPE_PLCPROPSET = 614
TREEITEMTYPE_PLCGVL = 615
TREEITEMTYPE_PLCTRANSITION = 616
TREEITEMTYPE_PLCLIBMAN = 617
TREEITEMTYPE_PLCITF = 618
TREEITEMTYPE_PLCVISOBJ = 619
TREEITEMTYPE_PLCVISMAN = 620
TREEITEMTYPE_PLCTASK = 621
TREEITEMTYPE_PLCPROJECTINFO = 622
TREEITEMTYPE_PLCDUTALIAS = 623
TREEITEMTYPE_PLCTARGETVISU = 624
TREEITEMTYPE_PLCGLOBALTEXTLIST = 625
TREEITEMTYPE_PLCTEXTLIST = 626
TREEITEMTYPE_PLCGLOBALIMAGEPOOL = 627
TREEITEMTYPE_PLCIMAGEPOOL = 628
TREEITEMTYPE_PLCGVLPARAMLIST = 629
TREEITEMTYPE_PLCWEBVISU = 630
TREEITEMTYPE_PLCUMLCLASSDIAGRAM = 631
TREEITEMTYPE_PLCRECIPEMANAGER = 632
TREEITEMTYPE_PLCRECIPEDEFINITION = 633
TREEITEMTYPE_PLCTRENDOBJECT = 634
TREEITEMTYPE_PLCTRENDMANAGER = 635
TREEITEMTYPE_PLCPROGREF = 650
TREEITEMTYPE_PLCEXTDATATYPE = 651
TREEITEMTYPE_PLCEXTDATATYPECONT = 652
TREEITEMTYPE_PLCTMCDESCRIPTION = 653
TREEITEMTYPE_TMCDESCRIPTION = 653
TREEITEMTYPE_PLCITFPROPGET = 654
TREEITEMTYPE_PLCITFPROPSET = 655
TREEITEMTYPE_PLCLIBREF = 656
TREEITEMTYPE_PLCLIBPLACEHOLDER = 657
TREEITEMTYPE_PLCTEXTLISTENUMERATION = 658
TREEITEMTYPE_VISIONCFG = 700
TREEITEMTYPE_VISIONAPP = 701
TREEITEMTYPE_VISIONCAMERA = 702
TREEITEMTYPE_VISIONFILESOURCE = 703
TREEITEMTYPE_VISIONTCOMOBJECT = 704
TREEITEMTYPE_VISIONJOBPOOL = 705
TREEITEMTYPE_SAF_PROJECTDEF = 800
TREEITEMTYPE_SAF_APP = 801
TREEITEMTYPE_SAF_ALIASDEV = 802
TREEITEMTYPE_SAF_GROUP = 803
TREEITEMTYPE_SAF_GENERATEDCODE = 804
TREEITEMTYPE_SAF_SAL_FILE = 805
TREEITEMTYPE_SAF_H_FILE = 806
TREEITEMTYPE_SAF_C_FILE = 807
TREEITEMTYPE_SAF_SDS_FILE = 808
TREEITEMTYPE_SAF_SYSTEMCONFIG = 809
TREEITEMTYPE_SAF_DEPENDENTFILE = 810
TREEITEMTYPE_CPP_PROJECTDEF = 900
TREEITEMTYPE_PLC2CONFIG = 1000
TREEITEMTYPE_PLC2_PROJECTDEF = 1100
TREEITEMTYPE_PLC2_PROJECT = 1110
TREEITEMTYPE_PLC2_PROJECTFILE = 1120
TREEITEMTYPE_PLC2_PROJECTFILEFOLDER = 1130
TREEITEMTYPE_PLC2_PROJECTLIBS = 1140
TREEITEMTYPE_PLC2_PROJECTLIB = 1145
TREEITEMTYPE_PLC2_PROJECTOBJS = 1150
TREEITEMTYPE_PLC2_PROJECTOBJ = 1155
TREEITEMTYPE_TCOMPLC2OBJECT = 1160
TREEITEMTYPE_MEAS_APP = 2000
TREEITEMTYPE_MEAS_SCOPE = 2001
TREEITEMTYPE_MEAS_SCOPECHART = 2002
TREEITEMTYPE_MEAS_SCOPEAXIS = 2003
TREEITEMTYPE_MEAS_SCOPECHANNEL = 2004
TREEITEMTYPE_MEAS_SCOPECURSOR = 2006
TREEITEMTYPE_MEAS_SCOPETRIGGER = 2007
TREEITEMTYPE_MEAS_SCOPEREPORT = 2008
TREEITEMTYPES = c_int
TSM_BOX_TYPE_UNKNOWN = 0
TSM_BOX_TYPE_BK2000 = 1
TSM_BOX_TYPE_M1400 = 2
TSM_BOX_TYPE_M2400 = 3
TSM_BOX_TYPE_M3120_1 = 4
TSM_BOX_TYPE_M3120_2 = 5
TSM_BOX_TYPE_M3120_3 = 6
TSM_BOX_TYPE_M3120_4 = 7
TSM_BOX_TYPE_M3000 = 8
TSM_BOX_TYPE_C1120 = 9
TSM_BOX_TYPE_BK2010 = 10
TSM_BOX_TYPE_AX2000 = 11
TSM_BOX_TYPE_M2510 = 12
TSM_BOX_TYPE_PROG_CDL = 13
TSM_BOX_TYPE_BK2020 = 20
TSM_BOX_TYPE_BC2000 = 21
TSM_BOX_TYPE_FOX20 = 31
TSM_BOX_TYPE_FOX50 = 32
TSM_BOX_TYPE_FOXRK001 = 33
TSM_BOX_TYPE_FOXRK002 = 34
TSM_BOX_TYPE_CP1001 = 35
TSM_BOX_TYPE_SMCEX250 = 36
TSM_BOX_TYPE_IPXB2 = 40
TSM_BOX_TYPE_ILXB2 = 41
TSM_BOX_TYPE_ILXC2 = 42
TSM_BOX_TYPE_TSMBOX_200 = 50
TSM_BOX_TYPE_BX2000 = 51
TSM_BOX_TYPE_CX1500_B200 = 52
TSM_BOX_TYPE_BK3000 = 1001
TSM_BOX_TYPE_BK3100 = 1002
TSM_BOX_TYPE_PBDP_GSD = 1003
TSM_BOX_TYPE_BK3010 = 1004
TSM_BOX_TYPE_BK3110 = 1005
TSM_BOX_TYPE_BK3500 = 1006
TSM_BOX_TYPE_LC3100 = 1007
TSM_BOX_TYPE_PBDP_DRIVE = 1008
TSM_BOX_TYPE_BK3020 = 1009
TSM_BOX_TYPE_BK3120 = 1010
TSM_BOX_TYPE_BC3100 = 1011
TSM_BOX_TYPE_PBDP_DRIVE2 = 1012
TSM_BOX_TYPE_PBDP_DRIVE3 = 1013
TSM_BOX_TYPE_PBDP_DRIVE4 = 1014
TSM_BOX_TYPE_PBDP_DRIVE5 = 1015
TSM_BOX_TYPE_PBDP_DRIVE6 = 1016
TSM_BOX_TYPE_PBDP_DRIVE7 = 1017
TSM_BOX_TYPE_PBDP_DRIVE8 = 1018
TSM_BOX_TYPE_BK3150 = 1019
TSM_BOX_TYPE_BC3150 = 1020
TSM_BOX_TYPE_BK3XXX = 1021
TSM_BOX_TYPE_BC3XXX = 1022
TSM_BOX_TYPE_IPXB3 = 1030
TSM_BOX_TYPE_ILXB3 = 1031
TSM_BOX_TYPE_ILXC3 = 1032
TSM_BOX_TYPE_TSMBOX_310 = 1040
TSM_BOX_TYPE_BX3100 = 1041
TSM_BOX_TYPE_CX1500_B310 = 1042
TSM_BOX_TYPE_FC310X_SLAVE = 1043
TSM_BOX_TYPE_EL6731_SLAVE = 1044
TSM_BOX_TYPE_AX2000_B310 = 1051
TSM_BOX_TYPE_TCPBDPSLAVE = 1100
TSM_BOX_TYPE_TCFDLAGAG = 1101
TSM_BOX_TYPE_TCMPI = 1102
TSM_BOX_TYPE_TCPBMCSLAVE = 1103
TSM_BOX_TYPE_TCPBMCSLAVE2 = 1104
TSM_BOX_TYPE_TCPBMCSLAVE3 = 1105
TSM_BOX_TYPE_TCPBMCSLAVE4 = 1106
TSM_BOX_TYPE_TCPBMCSLAVE5 = 1107
TSM_BOX_TYPE_TCPBMCSLAVE6 = 1108
TSM_BOX_TYPE_TCPBMCSLAVE7 = 1109
TSM_BOX_TYPE_TCPBMCSLAVE8 = 1110
TSM_BOX_TYPE_TCPBMONSLAVE = 1111
TSM_BOX_TYPE_BK4000 = 2001
TSM_BOX_TYPE_IBS_GENERIC = 2002
TSM_BOX_TYPE_IBS_BK = 2003
TSM_BOX_TYPE_BK4010 = 2004
TSM_BOX_TYPE_BK4500 = 2005
TSM_BOX_TYPE_BK4510 = 2006
TSM_BOX_TYPE_IBS_SLAVEBOX = 2007
TSM_BOX_TYPE_BC4000 = 2008
TSM_BOX_TYPE_BK4020 = 2009
TSM_BOX_TYPE_IPXB4 = 2030
TSM_BOX_TYPE_ILXB4 = 2031
TSM_BOX_TYPE_ILXC4 = 2032
TSM_BOX_TYPE_CP2020 = 2020
TSM_BOX_TYPE_SERCOSAXIS = 3001
TSM_BOX_TYPE_AX2000_B750 = 3002
TSM_BOX_TYPE_BK7500 = 3011
TSM_BOX_TYPE_BK7510 = 3012
TSM_BOX_TYPE_BK7520 = 3013
TSM_BOX_TYPE_SERCOSMASTERBOX = 3021
TSM_BOX_TYPE_SERCOSSLAVEBOX = 3031
TSM_BOX_TYPE_BK8100 = 4001
TSM_BOX_TYPE_BK8110 = 4002
TSM_BOX_TYPE_BK8000 = 4003
TSM_BOX_TYPE_BK8010 = 4004
TSM_BOX_TYPE_CP9040 = 4005
TSM_BOX_TYPE_BC8000 = 4011
TSM_BOX_TYPE_BC8100 = 4012
TSM_BOX_TYPE_IPXB80 = 4030
TSM_BOX_TYPE_ILXB80 = 4031
TSM_BOX_TYPE_ILXC80 = 4032
TSM_BOX_TYPE_IPXB81 = 4040
TSM_BOX_TYPE_ILXB81 = 4041
TSM_BOX_TYPE_ILXC81 = 4042
TSM_BOX_TYPE_BC8150 = 4050
TSM_BOX_TYPE_BK5100 = 5001
TSM_BOX_TYPE_BK5110 = 5002
TSM_BOX_TYPE_CANNODE = 5003
TSM_BOX_TYPE_BK5120 = 5004
TSM_BOX_TYPE_LC5100 = 5005
TSM_BOX_TYPE_CANDRIVE = 5006
TSM_BOX_TYPE_AX2000_B510 = 5007
TSM_BOX_TYPE_BK5150 = 5008
TSM_BOX_TYPE_BK5151 = 5009
TSM_BOX_TYPE_BC5150 = 5011
TSM_BOX_TYPE_IPXB51 = 5030
TSM_BOX_TYPE_ILXB51 = 5031
TSM_BOX_TYPE_ILXC51 = 5032
TSM_BOX_TYPE_TSMBOX_510 = 5040
TSM_BOX_TYPE_BX5100 = 5041
TSM_BOX_TYPE_CX1500_B510 = 5042
TSM_BOX_TYPE_FC510XSLV = 5043
TSM_BOX_TYPE_TCCANSLAVE = 5050
TSM_BOX_TYPE_CANQUEUE = 5051
TSM_BOX_TYPE_BK5200 = 5201
TSM_BOX_TYPE_BK5210 = 5202
TSM_BOX_TYPE_DEVICENET = 5203
TSM_BOX_TYPE_BK5220 = 5204
TSM_BOX_TYPE_LC5200 = 5205
TSM_BOX_TYPE_BK5250 = 5208
TSM_BOX_TYPE_BC5250 = 5209
TSM_BOX_TYPE_BK52XX = 5211
TSM_BOX_TYPE_BC52XX = 5212
TSM_BOX_TYPE_IPXB52 = 5230
TSM_BOX_TYPE_ILXB52 = 5231
TSM_BOX_TYPE_ILXC52 = 5232
TSM_BOX_TYPE_TSMBOX_520 = 5240
TSM_BOX_TYPE_BX5200 = 5241
TSM_BOX_TYPE_CX1500_B520 = 5242
TSM_BOX_TYPE_FC520XSLV = 5243
TSM_BOX_TYPE_TCDNSLAVE = 5250
TSM_BOX_TYPE_BK9000 = 9001
TSM_BOX_TYPE_BK9100 = 9002
TSM_BOX_TYPE_BK9050 = 9005
TSM_BOX_TYPE_BC9000 = 9011
TSM_BOX_TYPE_BC9100 = 9012
TSM_BOX_TYPE_BX9000 = 9013
TSM_BOX_TYPE_BX9000SLV = 9014
TSM_BOX_TYPE_BC9050 = 9015
TSM_BOX_TYPE_BC9050SLV = 9016
TSM_BOX_TYPE_BC9120 = 9017
TSM_BOX_TYPE_BC9120SLV = 9018
TSM_BOX_TYPE_BC9020 = 9019
TSM_BOX_TYPE_BC9020SLV = 9020
TSM_BOX_TYPE_IPXB9 = 9030
TSM_BOX_TYPE_ILXB9 = 9031
TSM_BOX_TYPE_ILXC9 = 9032
TSM_BOX_TYPE_REMOTETASK = 9041
TSM_BOX_TYPE_NV_PUBLISHER = 9051
TSM_BOX_TYPE_NV_SUBSCRIBER = 9052
TSM_BOX_TYPE_NV_PUBVAR = 9053
TSM_BOX_TYPE_NV_SUBVAR = 9054
TSM_BOX_TYPE_NV_PUBDATA = 9055
TSM_BOX_TYPE_NV_SUBDATA = 9056
TSM_BOX_TYPE_AX2000_B900 = 9061
TSM_BOX_TYPE_FLB_FRAME = 9071
TSM_BOX_TYPE_BK1120 = 9081
TSM_BOX_TYPE_IPXB11 = 9085
TSM_BOX_TYPE_ILXB11 = 9086
TSM_BOX_TYPE_ILXC11 = 9087
TSM_BOX_TYPE_EK1000 = 9091
TSM_BOX_TYPE_EK1100 = 9092
TSM_BOX_TYPE_EL6731 = 9093
TSM_BOX_TYPE_EL6751 = 9094
TSM_BOX_TYPE_EL6752 = 9095
TSM_BOX_TYPE_EL6731SLV = 9096
TSM_BOX_TYPE_EL6751SLV = 9097
TSM_BOX_TYPE_EL6752SLV = 9098
TSM_BOX_TYPE_EXXXXX = 9099
TSM_BOX_TYPE_EL6601 = 9100
TSM_BOX_TYPE_EL6001 = 9101
TSM_BOX_TYPE_EL6021 = 9103
TSM_BOX_TYPE_EL6720 = 9104
TSM_BOX_TYPE_FSOESLAVE = 9105
TSM_BOX_TYPE_PNIODEVICE = 9121
TSM_BOX_TYPE_PNIOTCDEVICE = 9122
TSM_BOX_TYPE_PNIODEVICEINTF = 9123
TSM_BOX_TYPE_PNIO_DRIVE = 9124
TSM_BOX_TYPE_PNIOBK9103 = 9125
TSM_BOX_TYPE_PNIOILB903 = 9126
TSM_BOX_TYPE_EIPSLAVEINTF = 9133
TSM_BOX_TYPE_PTPSLAVEINTF = 9143
TSM_BOX_TYPE_RAWUDPINTF = 9151
TSM_BOX_TYPE_BK9500 = 9500
TSM_BOX_TYPE_BK9510 = 9510
TSM_BOX_TYPE_BK9520 = 9520
TSM_BOX_TYPE_CPX8XX = 9591
TSM_BOX_TYPE_CX1102 = 9700
TSM_BOX_TYPE_CX1103 = 9701
TSM_BOX_TYPE_CX1190 = 9702
TCSYSMANAGERBOXTYPES = c_int
PLCACCESS_PUBLIC = 0
PLCACCESS_PRIVATE = 1
PLCACCESS_PROTECTED = 2
PLCACCESS_INTERNAL = 3
PLCACCESS = c_int
EXTENSION_TYPE = __MIDL___MIDL_itf_TCatSysManager_0000_0116_0001
TC_NESTED_PROJECT_ITEM_TYPE = __MIDL___MIDL_itf_TCatSysManager_0000_0166_0001
COMPARE_MODE = __MIDL___MIDL_itf_TCatSysManager_0000_0000_0001
TCMESSAGEBOX_TYPE = __MIDL___MIDL_itf_TCatSysManager_0000_0153_0001
TCMESSAGEBOX_RESULT = __MIDL___MIDL_itf_TCatSysManager_0000_0153_0002
TC_NESTED_PROJECT_ITEM_ENUMERATION_FLAGS = __MIDL___MIDL_itf_TCatSysManager_0000_0166_0002
TC_NESTED_PROJECT_ITEM_ACTION = __MIDL___MIDL_itf_TCatSysManager_0000_0166_0003
DATATYPE_CHANGES = __MIDL___MIDL_itf_TCatSysManager_0000_0154_0001

class ITcLicenseManager(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcLicenseManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C0EBC49C-7671-40AC-8654-683D8CDC0470}')
    _idlflags_ = ['oleautomation']

    def QueryLicenses(self) -> 'ITcEnumLicenses':
        ...

class ITcLicenseManager2(ITcLicenseManager):
    """ITcLicenseManager2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{43471AC8-FD6F-4960-96B6-B3C446CEEFFA}')
    _idlflags_ = ['oleautomation']

    def _get_Licenses(self) -> 'ITcLicenseDescCollection':
        ...
    Licenses = hints.normal_property(_get_Licenses)

class ITcEnumLicenses(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Licenses enumerator interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{303FE53A-B6B5-4B7B-A68B-A3A03535F1D4}')
    _idlflags_ = ['oleautomation']

    def Next(self, celt: hints.Incomplete) -> tuple['ITcLicenseDesc', hints.Incomplete]:
        ...

    def Skip(self, celt: hints.Incomplete) -> hints.Hresult:
        ...

    def Reset(self) -> hints.Hresult:
        ...

    def Clone(self) -> 'ITcEnumLicenses':
        ...

class ITcLicenseDescCollection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """License Info collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E2B8EE49-5637-4C18-AF22-AB63B35EBD3F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, vIndex: hints.Incomplete) -> 'ITcLicenseDesc':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def TryLookup(self, guidLic: hints.Incomplete) -> tuple['ITcLicenseDesc', hints.Incomplete]:
        ...

    def Lookup(self, guidLic: hints.Incomplete) -> 'ITcLicenseDesc':
        ...

    def Contains(self, guidLic: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcLicenseDesc(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcLicenseDesc Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3B68451F-EF1A-4BC0-87DE-7D82EF6AAE25}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_LicenseId(self) -> hints.Incomplete:
        ...
    LicenseId = hints.normal_property(_get_LicenseId)

    def _get_OemId(self) -> hints.Incomplete:
        ...
    OemId = hints.normal_property(_get_OemId)

    def _get_VendorName(self) -> hints.Incomplete:
        ...
    VendorName = hints.normal_property(_get_VendorName)

    def _get_DisplayName(self) -> hints.Incomplete:
        ...
    DisplayName = hints.normal_property(_get_DisplayName)

    def _get_Comment(self) -> hints.Incomplete:
        ...
    Comment = hints.normal_property(_get_Comment)

    def _get_Instances(self) -> hints.Incomplete:
        ...
    Instances = hints.normal_property(_get_Instances)

class ITcSmEventHandler(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmEventHandler Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{2B9EED0C-CBC1-433F-A79F-ACB710FB65D7}')
    _idlflags_ = ['hidden', 'oleautomation']

    def RTimeStatusHasChanged(self, status: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmEventHandler2(ITcSmEventHandler):
    """ITcSmEventHandler2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{94CF7678-C656-4156-8770-E8FAFEFFBD3B}')
    _idlflags_ = ['hidden', 'oleautomation']

    def ReloadDevicesExecuted(self, result: hints.Incomplete) -> hints.Hresult:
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

class ITcSysManager15(ITcSysManager14):
    """ITcSysManager15 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A8AFC0ED-6B37-43DA-A8BC-603A62310A5C}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_PlcStandaloneMode(self) -> hints.Incomplete:
        ...
    PlcStandaloneMode = hints.normal_property(_get_PlcStandaloneMode)

class ITcSysManager16(ITcSysManager15):
    """ITcSysManager16 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{998BE3FC-3DBC-4799-9C60-E758A8155F6D}')
    _idlflags_ = ['dual', 'oleautomation']

    def JsonCommand(self, jReq: hints.Incomplete) -> hints.Incomplete:
        ...

    def BuildTargetPlatform(self, platformId: hints.Incomplete=...) -> hints.Hresult:
        ...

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

class ITcSmCommands(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSmCommands Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{EA3324E6-8383-412B-8086-9F227EDA93B5}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def AccessBusCouplerIPLinkFirmware(self) -> hints.Hresult:
        ...

    def ActivateConfiguration2(self) -> hints.Hresult:
        ...

    def CheckVariableLinks(self) -> hints.Hresult:
        ...

    def ChooseTargetSystemDialog(self) -> hints.Hresult:
        ...

    def ChooseTargetSystemCombo(self, route: hints.Incomplete) -> hints.Hresult:
        ...

    def ChooseTargetSystemComboGetList(self) -> hints.Incomplete:
        ...

    def GetCurrentTargetSystem(self) -> hints.Incomplete:
        ...

    def ExportXMLDescription(self) -> hints.Hresult:
        ...

    def GenerateMappings(self) -> hints.Hresult:
        ...

    def ImportXMLDescription(self) -> hints.Hresult:
        ...

    def ReadTargetServerVersions(self) -> hints.Hresult:
        ...

    def ReloadDevices(self) -> hints.Hresult:
        ...

    def ReSetToConfigMode(self) -> hints.Hresult:
        ...

    def ReSetToRunMode(self) -> hints.Hresult:
        ...

    def SearchDevices(self) -> hints.Hresult:
        ...

    def ShowRealtimeCompatibleDevices(self) -> hints.Hresult:
        ...

    def ToggleFreeRun(self) -> hints.Hresult:
        ...

    def UpdateBusCouplerIPLinkFirmware(self) -> hints.Hresult:
        ...

    def GetTargetRealTimeStatus(self) -> hints.Incomplete:
        ...

    def Register(self, pEventHandlerInterface: hints.Incomplete) -> hints.Hresult:
        ...

    def Unregister(self, pEventHandlerInterface: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmCommands2(ITcSmCommands):
    """ITcSmCommands2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{15A969ED-7267-48EE-A726-8C60E0391D7B}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def ChooseProjectVariantDialog(self) -> hints.Hresult:
        ...

    def ChooseProjectVariantCombo(self, variant: hints.Incomplete) -> hints.Hresult:
        ...

    def ChooseProjectVariantComboGetList(self) -> hints.Incomplete:
        ...

    def GetCurrentProjectVariant(self) -> hints.Incomplete:
        ...

class ITcSmExtension(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSmExtension Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C44658D3-6267-4F97-925C-E2B2136E3E60}')
    _idlflags_ = ['dual', 'oleautomation']

    def Init(self, ipItem: hints.Incomplete) -> hints.Hresult:
        ...

    def Extension(self, extensionType: hints.Incomplete, extensionIdx: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcSmExtension2(ITcSmExtension):
    """ITcSmExtension2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{126E28A9-C2AF-4234-8856-8D4859C39C4A}')
    _idlflags_ = ['dual', 'oleautomation']

    def ExtensionCount(self, extensionType: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcSmExtension4(ITcSmExtension2):
    """ITcSmExtension4 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FF43F3B2-07E8-45A0-85B7-1D403FCA5803}')
    _idlflags_ = ['dual', 'oleautomation']

    def Init3(self, ipItem: hints.Incomplete, ipSysMan: hints.Incomplete) -> hints.Hresult:
        ...

class _ITcPlcLibRef(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Plc Library Reference Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{D8439C08-3F00-40E1-99CA-47EEB99C1051}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

class ITcPlcArchiveSettings(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcPlcArchiveSettings Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6C5EE824-53AE-4EE4-9C10-DB201A31F9FA}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_SaveLoginInformation(self) -> hints.Incomplete:
        ...

    def _set_SaveLoginInformation(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    SaveLoginInformation = hints.normal_property(_get_SaveLoginInformation, _set_SaveLoginInformation)

    def _get_SaveProjectSources(self) -> hints.Incomplete:
        ...

    def _set_SaveProjectSources(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    SaveProjectSources = hints.normal_property(_get_SaveProjectSources, _set_SaveProjectSources)

    def _get_SaveCompiledLibraries(self) -> hints.Incomplete:
        ...

    def _set_SaveCompiledLibraries(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    SaveCompiledLibraries = hints.normal_property(_get_SaveCompiledLibraries, _set_SaveCompiledLibraries)

    def _get_SaveSourceLibraries(self) -> hints.Incomplete:
        ...

    def _set_SaveSourceLibraries(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    SaveSourceLibraries = hints.normal_property(_get_SaveSourceLibraries, _set_SaveSourceLibraries)

class ITcPlcOpenImportExport(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """PlcOpen Import / Export interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B7E842BB-24CC-411C-92D1-EB317E0F1D86}')
    _idlflags_ = ['oleautomation']

    def PlcOpenExport(self, bstrFile: hints.Incomplete, bstrSelection: hints.Incomplete) -> hints.Hresult:
        ...

    def PlcOpenImport(self, bstrFile: hints.Incomplete, options: hints.Incomplete=..., bstrSelection: hints.Incomplete=..., bSubTree: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcPlcIECProject(ITcPlcOpenImportExport):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{4FC6F07D-5A18-4F2A-B95D-CF65FFAEC538}')
    _idlflags_ = ['oleautomation']

    def SaveAsLibrary(self, bstrLibraryPath: hints.Incomplete, binstall: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcPlcIECProject2(ITcPlcIECProject):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{DA31B44A-2FE9-4011-A8DD-0706CD662244}')
    _idlflags_ = ['oleautomation']

    def CheckAllObjects(self) -> hints.Incomplete:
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

class ITcTypeInstance2(ITcTypeInstance):
    """ITcTypeInstance2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{EADB557A-1DB5-47B4-BB74-C06A3AAF2D0B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_CDeclaration(self) -> hints.Incomplete:
        ...
    CDeclaration = hints.normal_property(_get_CDeclaration)

    def GetCDeclaration(self, createInclusionGuard: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_IsAligned(self) -> hints.Incomplete:
        ...
    IsAligned = hints.normal_property(_get_IsAligned)

class ITcTypeInstance3(ITcTypeInstance2):
    """ITcTypeInstance3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{83E35ABD-20FA-48A1-8FFB-3AB72E64D796}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ChildItemCount(self) -> hints.Incomplete:
        ...
    ChildItemCount = hints.normal_property(_get_ChildItemCount)

    def GetChildItemName(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetChildItemType(self, idx: hints.Incomplete) -> 'ITcTypeInstance3':
        ...

    def GetChildItemBitOffs(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcTypeInstance4(ITcTypeInstance3):
    """ITcTypeInstance4 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6FDFCBEC-E980-4566-B8F7-6879AAE5D15A}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_AutoDeleteType(self) -> hints.Incomplete:
        ...

    def _set_AutoDeleteType(self, pget: hints.Incomplete) -> hints.Hresult:
        ...
    AutoDeleteType = hints.normal_property(_get_AutoDeleteType, _set_AutoDeleteType)

    def _get_HiddenType(self) -> hints.Incomplete:
        ...

    def _set_HiddenType(self, pget: hints.Incomplete) -> hints.Hresult:
        ...
    HiddenType = hints.normal_property(_get_HiddenType, _set_HiddenType)

class ITcTypeInstance5(ITcTypeInstance4):
    """ITcTypeInstance5 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FB4FCEF4-C4DD-49CA-8E1F-9810CF53E372}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_HiddenThrough(self) -> hints.Incomplete:
        ...
    HiddenThrough = hints.normal_property(_get_HiddenThrough)

class ITcTypeInstance6(ITcTypeInstance5):
    """ITcTypeInstance6 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{08957C92-A2C6-4ED4-82B9-7F4763AF2BE4}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ByteSize(self) -> hints.Incomplete:
        ...
    ByteSize = hints.normal_property(_get_ByteSize)

    def _get_TypeFormats(self) -> hints.Incomplete:
        ...
    TypeFormats = hints.normal_property(_get_TypeFormats)

    def TypeFormatName(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def TypeFormatPreview(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def TypicalFormatCharCount(self, formatIdx: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def GetValueToString(self, data: hints.Incomplete, formatIdx: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def SetValueToString(self, text: hints.Incomplete, formatIdx: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcTypeInstance7(ITcTypeInstance6):
    """ITcTypeInstance7 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{9B316003-1C4D-483D-BB6F-B642AFB512AB}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_NamedConstants(self) -> hints.Incomplete:
        ...
    NamedConstants = hints.normal_property(_get_NamedConstants)

    def NamedConstantName(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def NamedConstantValue(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcTypeInstance8(ITcTypeInstance7):
    """ITcTypeInstance8 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{CE19403E-D8B2-4F74-9165-DD1461A46BF5}')
    _idlflags_ = ['dual', 'oleautomation']

    def ExportTranslationsXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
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

class ITcSmTreeItemExtension(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmTreeItemExtension Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{364EDD76-197E-4BA0-8501-46487D6EF9C9}')
    _idlflags_ = ['oleautomation']

    def Recalc(self) -> hints.Incomplete:
        ...

    def Freshup(self) -> hints.Hresult:
        ...

    def CheckConfig(self) -> hints.Incomplete:
        ...

    def ScanDevices(self, bQuiet: hints.Incomplete, bVerify: hints.Incomplete) -> hints.Incomplete:
        ...

    def IsScanDevicesAvailable(self) -> hints.Incomplete:
        ...

class ITcInternalSecurityInfo(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcInternalSecurityInfo Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{ED924BC0-936C-4D82-97D9-1A2DB9B44AF5}')
    _idlflags_ = ['hidden', 'oleautomation']

    def TcGenerateSignature(self, bstrAuth: hints.Incomplete, bstrHash: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcVerifySignature(self, bstrHash: hints.Incomplete, bstrSignature: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcGetEncryptionKey(self, bstrAuth: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcLoadUnsignedFile(self, bstrPath: hints.Incomplete, bChangeUserDlg: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcViewEncryptedFile(self, bstrPath: hints.Incomplete, bChangeUserDlg: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcGetWriteOptions(self, bstrPath: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def TcGetObjectProtectionLevelCnt(self) -> hints.Incomplete:
        ...

    def TcGetObjectProtectionLevelInfo(self, idx: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete]:
        ...

    def TcGetObjectProtectionLevel(self, opLevel: hints.Incomplete, req: hints.Incomplete, bChangeUserDlg: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcHasUserRight(self, right: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcSmGasExtension(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Gas COM extension interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{32E4F163-C7DE-4288-BC4F-269AC9076DD3}')
    _idlflags_ = ['oleautomation']

    def Register(self, ipReq: hints.Incomplete) -> hints.Hresult:
        ...

    def Unregister(self) -> hints.Hresult:
        ...

class ITcGasJsonCommand(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Gas COM extension Json request/repy interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{7090181A-74C3-4CFD-9B9A-AA51BC704790}')
    _idlflags_ = ['oleautomation']

    def JsonReq(self, session: hints.Incomplete, jReq: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonExecute(self) -> hints.Hresult:
        ...

    def JsonRegisterNoteHandler(self, ipNote: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSysManagerCommand(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSysManagerCommand Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{1CFC47E5-3BDC-4361-A57E-37D123B347E5}')
    _idlflags_ = ['hidden', 'oleautomation']

    def ExecuteCommand(self, bstrXML: hints.Incomplete) -> hints.Incomplete:
        ...

class _ITcSmTreeItem(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Dispatch only implementation for the ITcSmTreeItem rooted interfaces"""
    _case_insensitive_ = True
    _iid_ = GUID('{3E06F905-353B-4410-8F13-6BC0EEB57B61}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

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

    def _get_ResourcesCount(self) -> hints.Incomplete:
        ...
    ResourcesCount = hints.normal_property(_get_ResourcesCount)

    def ChangeChildSubType(self, bstrChild: hints.Incomplete, nNewSubType: hints.Incomplete, bAggressive: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> 'ITcSmTreeItem2':
        ...

    def ClaimResources(self, resourceIdx: hints.Incomplete=...) -> hints.Hresult:
        ...

    def CompareItem(self, pItem: hints.Incomplete, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def _get_LanguageIndependentName(self) -> hints.Incomplete:
        ...
    LanguageIndependentName = hints.normal_property(_get_LanguageIndependentName)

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

    def _get_ChildItems(self) -> 'ITcTreeItemCollection':
        ...
    ChildItems = hints.normal_property(_get_ChildItems)

    def _get_SystemManager(self) -> 'ITcSysManager12':
        ...
    SystemManager = hints.normal_property(_get_SystemManager)

    def _get_VSProjectItem(self) -> hints.Incomplete:
        ...
    VSProjectItem = hints.normal_property(_get_VSProjectItem)

    def ImportArchive(self, bstrFile: hints.Incomplete, mode: hints.Incomplete, bstrBefore: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> 'ITcTreeItemCollection':
        ...

    def ExportArchive(self, bstrFile: hints.Incomplete, vInfo: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ExportArchive2(self, bstrFile: hints.Incomplete, pChilds: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_DocumentationTopics(self) -> 'ITcDocTopicCollection':
        ...
    DocumentationTopics = hints.normal_property(_get_DocumentationTopics)

    def _get_PvDisable(self) -> hints.Incomplete:
        ...

    def _set_PvDisable(self, pPvDisable: hints.Incomplete) -> hints.Hresult:
        ...
    PvDisable = hints.normal_property(_get_PvDisable, _set_PvDisable)

    def _get_PvParameter(self) -> hints.Incomplete:
        ...

    def _set_PvParameter(self, pPvParameter: hints.Incomplete) -> hints.Hresult:
        ...
    PvParameter = hints.normal_property(_get_PvParameter, _set_PvParameter)

    def _get_PvLink(self) -> hints.Incomplete:
        ...

    def _set_PvLink(self, pPvLink: hints.Incomplete) -> hints.Hresult:
        ...
    PvLink = hints.normal_property(_get_PvLink, _set_PvLink)

    def _get_PvDefine(self) -> hints.Incomplete:
        ...

    def _set_PvDefine(self, pPvDefine: hints.Incomplete) -> hints.Hresult:
        ...
    PvDefine = hints.normal_property(_get_PvDefine, _set_PvDefine)

    def _get_PvSParameter(self) -> hints.Incomplete:
        ...

    def _set_PvSParameter(self, pPvSParameter: hints.Incomplete) -> hints.Hresult:
        ...
    PvSParameter = hints.normal_property(_get_PvSParameter, _set_PvSParameter)

    def _get_PvSimulation(self) -> hints.Incomplete:
        ...

    def _set_PvSimulation(self, pPvSimulation: hints.Incomplete) -> hints.Hresult:
        ...
    PvSimulation = hints.normal_property(_get_PvSimulation, _set_PvSimulation)

class _ITcPlcVarDecl(_ITcSmTreeItem):
    """Dispatch implementatiton for ITcPlcDeclaration and ITcPlcVarDeclObject derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{C222D768-361C-4FA6-B3FD-4FB08C3FDFA5}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DeclarationText(self) -> hints.Incomplete:
        ...

    def _set_DeclarationText(self, pbstrDeclaration: hints.Incomplete) -> hints.Hresult:
        ...
    DeclarationText = hints.normal_property(_get_DeclarationText, _set_DeclarationText)

    def Declare(self, pDeclaration: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveDeclaration(self, bstrIdentifier: hints.Incomplete) -> hints.Incomplete:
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

class ITcDocTopicCollection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Documentation Collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{935152BC-18B9-4B02-A04C-451977D30470}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, vIndex: hints.Incomplete) -> 'ITcDocTopic':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

class ITcPlcVarDeclaration(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcPlcVarDeclaration Interface. Describes a variable / Symbol declaration to add / remove via the ITcPlcVarDeclObject interface."""
    _case_insensitive_ = True
    _iid_ = GUID('{14A3603F-273A-411C-A4F5-F8B69F28C8BE}')
    _idlflags_ = ['oleautomation']

    def _get_Scope(self) -> hints.Incomplete:
        ...
    Scope = hints.normal_property(_get_Scope)

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Type(self) -> hints.Incomplete:
        ...
    Type = hints.normal_property(_get_Type)

    def _get_InitValue(self) -> hints.Incomplete:
        ...
    InitValue = hints.normal_property(_get_InitValue)

    def _get_Address(self) -> hints.Incomplete:
        ...
    Address = hints.normal_property(_get_Address)

    def _get_Comment(self) -> hints.Incomplete:
        ...
    Comment = hints.normal_property(_get_Comment)

    def _get_Flags(self) -> hints.Incomplete:
        ...
    Flags = hints.normal_property(_get_Flags)

class TcRemoteManager(CoClass):
    """Remote / Version Manager Class. Accessible vial Global Visual Studio Services"""
    _reg_clsid_ = GUID('{9F6F1D2B-18F8-494B-AC81-2089C92C53C6}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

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

class ITcTypeInstance9(ITcTypeInstance8):
    """ITcTypeInstance9 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{95A36892-6157-40F8-AAAF-5E2E19A9A74F}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_MethodCount(self) -> hints.Incomplete:
        ...
    MethodCount = hints.normal_property(_get_MethodCount)

    def _get_ImplementedInterfaceCount(self) -> hints.Incomplete:
        ...
    ImplementedInterfaceCount = hints.normal_property(_get_ImplementedInterfaceCount)

    def _get_CTypeName(self) -> hints.Incomplete:
        ...
    CTypeName = hints.normal_property(_get_CTypeName)

    def GetCSignatureOfMethod(self, MethodIdx: hints.Incomplete, IgnoreParamNames: hints.Incomplete, Owner: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetCDeclarationOfMethod(self, MethodIdx: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetCDefinitionOfMethod(self, MethodIdx: hints.Incomplete, Owner: hints.Incomplete, CustomImpl: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_CDeclarationsOfMethods(self) -> hints.Incomplete:
        ...
    CDeclarationsOfMethods = hints.normal_property(_get_CDeclarationsOfMethods)

    def _get_CDeclarationsOfDataFields(self) -> hints.Incomplete:
        ...
    CDeclarationsOfDataFields = hints.normal_property(_get_CDeclarationsOfDataFields)

    def GetInterfaceType(self, InterfaceIdx: hints.Incomplete) -> 'ITcTypeInstance9':
        ...

    def _get_ExtendedType(self) -> 'ITcTypeInstance9':
        ...
    ExtendedType = hints.normal_property(_get_ExtendedType)

class ITcModuleManager2(ITcModuleManager):
    """ITcModuleManager2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{723CF6B5-4C79-49C6-BEDF-9DCF09F6E290}')
    _idlflags_ = ['oleautomation']

    def LookupModule(self, bstrModuleType: hints.Incomplete) -> 'ITcEnumModuleInstances':
        ...

    def TryLookupModule(self, bstrModuleType: hints.Incomplete) -> tuple['ITcEnumModuleInstances', hints.Incomplete]:
        ...

class ITcEnumModuleInstances(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ModuleInstance Enumerator interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{12194149-D45E-47FA-BCA9-E066B4B42D71}')
    _idlflags_ = ['oleautomation']

    def Next(self, celt: hints.Incomplete) -> tuple['ITcModuleInstance2', hints.Incomplete]:
        ...

    def Skip(self, celt: hints.Incomplete) -> hints.Hresult:
        ...

    def Reset(self) -> hints.Hresult:
        ...

    def Clone(self) -> 'ITcEnumModuleInstances':
        ...

class ITcExternalSecurityInfo(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcExternalSecurityInfo Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{DAE6C55E-BF2B-43AE-8A39-0F3D9F609955}')
    _idlflags_ = ['oleautomation']

    def TcRetrieveEncryptionKey(self, bstrAuth: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TcCheckObjectProtectionLevel(self, opLevel: hints.Incomplete, req: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TcCheckUserRight(self, right: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TcCanRetrieveFile(self, fileName: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TcIsEncryptedFile(self, fileName: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcRetrieveEncryptedFile(self, bstrAuth: hints.Incomplete, fileName: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def TcStoreFile(self, bstrAuth: hints.Incomplete, fileName: hints.Incomplete, bEncrypt: hints.Incomplete, bSign: hints.Incomplete, strXml: hints.Incomplete, bChangeUserDlg: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcAdsSymbolWatchWindow(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcAdsSymbolWatchWindow Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{97ABEB56-586C-4B5D-AD33-EA83541CAC8B}')
    _idlflags_ = ['hidden', 'oleautomation']

    def AswAddSymbol(self, bstrDisplayName: hints.Incomplete, ipAds: hints.Incomplete, ipType: hints.Incomplete) -> hints.Hresult:
        ...

    def AswRemoveSymbol(self, ip: hints.Incomplete) -> hints.Hresult:
        ...

class ITcTypeAdsOnline(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcTypeAdsOnline Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{8F0964A8-9385-4996-B3F5-BCE7FD71F6A2}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetValueToString(self, onlineStamp: hints.Incomplete=..., bstrSubItem: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def SymbolRemoved(self) -> hints.Hresult:
        ...

class ITcPlcOnline(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Online methods for the ITcPlcIECProject"""
    _case_insensitive_ = True
    _iid_ = GUID('{E636343B-DB5B-4C2A-951D-E08ABC0868D5}')
    _idlflags_ = ['oleautomation']

    def Login(self, loginFlags: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Logoff(self) -> hints.Hresult:
        ...

    def Start(self) -> hints.Hresult:
        ...

    def Stop(self) -> hints.Hresult:
        ...

    def Reset(self, resetType: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_IsLoggedIn(self) -> hints.Incomplete:
        ...
    IsLoggedIn = hints.normal_property(_get_IsLoggedIn)

    def _get_OnlineApplicationState(self) -> hints.Incomplete:
        ...
    OnlineApplicationState = hints.normal_property(_get_OnlineApplicationState)

    def _get_OnlineOperationState(self) -> hints.Incomplete:
        ...
    OnlineOperationState = hints.normal_property(_get_OnlineOperationState)

class ITcExternalSecurityInfo2(ITcExternalSecurityInfo):
    """ITcExternalSecurityInfo2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E7B27FAA-FA81-4A8A-8F60-79646489FA7E}')
    _idlflags_ = ['oleautomation']

    def TcGenerateSignature(self, bstrAuth: hints.Incomplete, bstrHash: hints.Incomplete) -> hints.Incomplete:
        ...

    def TcVerifySignature(self, bstrHash: hints.Incomplete, bstrSignature: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcInterfaceInstance(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcInterfaceInstance Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{AF84430B-DC7F-45A4-8226-DE8D7F067BC7}')
    _idlflags_ = ['dual', 'oleautomation']

    def ExportXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ImportXml(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_ITcId(self) -> hints.Incomplete:
        ...
    ITcId = hints.normal_property(_get_ITcId)

    def _get_IecDeclaration(self) -> hints.Incomplete:
        ...
    IecDeclaration = hints.normal_property(_get_IecDeclaration)

class TcAutomationSettings(CoClass):
    """Automation Settings. Accessible via Global Visual Studio Services"""
    _reg_clsid_ = GUID('{DF8E3A6B-E64F-4897-A0E8-6CD54292FA77}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcAutomationSettings(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcAutomationSettings Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{9820CE2B-3C90-454C-B51D-651B7D8637C8}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_SilentMode(self) -> hints.Incomplete:
        ...

    def _set_SilentMode(self, pbSilent: hints.Incomplete) -> hints.Hresult:
        ...
    SilentMode = hints.normal_property(_get_SilentMode, _set_SilentMode)

    def _get_TypeLibVersion(self) -> hints.Incomplete:
        ...
    TypeLibVersion = hints.normal_property(_get_TypeLibVersion)

class ITcPlcIECProject3(ITcPlcIECProject2):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{4ACFF35D-3190-47CE-84A4-9B71C2FFBFFA}')
    _idlflags_ = ['oleautomation']

    def RunStaticAnalysis(self, bCheckAll: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcPlcIECProject4(ITcPlcIECProject3):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{2065A0CE-A40C-4D35-9C4E-187D8F6FC6E5}')
    _idlflags_ = ['oleautomation']

    def LoadStaticAnalysisSettings(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

    def SaveStaticAnalysisSettings(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcIECProject5(ITcPlcIECProject4):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{0CBF014B-52DE-487F-9E2E-968F311FE321}')
    _idlflags_ = ['oleautomation']

    def ExportStandardMetrics(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

class _ITcProjectRoot(_ITcSmTreeItem):
    """_ITcProjectRoot Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C6338F35-5014-41AE-8373-22231237E930}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_NestedProject(self) -> 'ITcSmTreeItem':
        ...
    NestedProject = hints.normal_property(_get_NestedProject)

class _ITcPlcProject(_ITcProjectRoot):
    """Dispatch only implementation for ITcPlcProject and ITcSmTreeItem derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{643C181D-2DDF-4E1C-A9A9-B228E56B875F}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def GenerateBootProject(self, bActivate: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_BootProjectAutostart(self) -> hints.Incomplete:
        ...

    def _set_BootProjectAutostart(self, pbSet: hints.Incomplete) -> hints.Hresult:
        ...
    BootProjectAutostart = hints.normal_property(_get_BootProjectAutostart, _set_BootProjectAutostart)

    def _get_BootProjectEncryption(self) -> hints.Incomplete:
        ...

    def _set_BootProjectEncryption(self, pEncryption: hints.Incomplete) -> hints.Hresult:
        ...
    BootProjectEncryption = hints.normal_property(_get_BootProjectEncryption, _set_BootProjectEncryption)

    def CompileProject(self) -> hints.Hresult:
        ...

    def _get_TmcFileCopy(self) -> hints.Incomplete:
        ...

    def _set_TmcFileCopy(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    TmcFileCopy = hints.normal_property(_get_TmcFileCopy, _set_TmcFileCopy)

    def _get_TargetArchiveSettings(self) -> 'ITcPlcArchiveSettings':
        ...
    TargetArchiveSettings = hints.normal_property(_get_TargetArchiveSettings)

    def _get_FileArchiveSettings(self) -> 'ITcPlcArchiveSettings':
        ...
    FileArchiveSettings = hints.normal_property(_get_FileArchiveSettings)

class TcArchivePersist(CoClass):
    """Automation Settings. Accessible via Global Visual Studio Services"""
    _reg_clsid_ = GUID('{13939203-BC15-4C08-B215-C88A460395DF}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcArchivePersist(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcArchivePersist Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{93630854-05D2-42EB-A0A7-48A893B04EF3}')
    _idlflags_ = ['dual', 'oleautomation']

    def SaveAsArchive(self, bstrPath: hints.Incomplete) -> hints.Hresult:
        ...

    def LoadFromArchive(self, bstrPath: hints.Incomplete, solutionFolder: hints.Incomplete) -> hints.Hresult:
        ...

class ITcLicenseInfo(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcLicenseInfo Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{81A7AF46-7FEA-4640-886D-BF5EEE53A00B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Instances(self) -> hints.Incomplete:
        ...
    Instances = hints.normal_property(_get_Instances)

    def _get_LicenseId(self) -> hints.Incomplete:
        ...
    LicenseId = hints.normal_property(_get_LicenseId)

class ITcDocTopic(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Documentation item interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{94360F4E-7CF4-4894-B348-FC993EDF0A08}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_TopicName(self) -> hints.Incomplete:
        ...
    TopicName = hints.normal_property(_get_TopicName)

    def _get_DocumentationXml(self) -> hints.Incomplete:
        ...
    DocumentationXml = hints.normal_property(_get_DocumentationXml)

    def _get_SubTopics(self) -> 'ITcDocTopicCollection':
        ...
    SubTopics = hints.normal_property(_get_SubTopics)

class _ITcModuleManager(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ModuleManager Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4A4ECF6D-82C0-486A-A9BD-972F93CF9315}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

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

    def LookupModule2(self, bstrModuleType: hints.Incomplete) -> 'ITcEnumModuleInstances':
        ...

    def TryLookupModule(self, bstrModuleType: hints.Incomplete) -> tuple['ITcEnumModuleInstances', hints.Incomplete]:
        ...

    def QueryTaskModules(self) -> 'ITcEnumTaskModules':
        ...

    def CreateTaskModule(self, bstrName: hints.Incomplete, CycleTime: hints.Incomplete, Priority: hints.Incomplete) -> 'ITcTaskModule':
        ...

    def GetFreeTaskPriority(self, Priority: hints.Incomplete) -> hints.Incomplete:
        ...

    def QueryLicenses(self) -> 'ITcEnumLicenses':
        ...

    def _get_Licenses(self) -> 'ITcLicenseDescCollection':
        ...
    Licenses = hints.normal_property(_get_Licenses)

    def _get_Modules(self) -> 'ITcModuleInstanceCollection':
        ...
    Modules = hints.normal_property(_get_Modules)

class ITcEnumTaskModules(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """	 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A54FDCF9-7A20-4D71-9514-AF2EEF67F04E}')
    _idlflags_ = ['oleautomation']

    def Next(self, celt: hints.Incomplete) -> tuple['ITcTaskModule', hints.Incomplete]:
        ...

    def Skip(self, celt: hints.Incomplete) -> hints.Hresult:
        ...

    def Reset(self) -> hints.Hresult:
        ...

    def Clone(self) -> 'ITcEnumTaskModules':
        ...

class ITcTaskModule(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcTaskModule Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{8BD0FE99-139C-4CDA-9E49-ED62BEE40015}')
    _idlflags_ = ['oleautomation']

    def _get_CycleTime(self) -> hints.Incomplete:
        ...

    def _set_CycleTime(self, pCycleTime: hints.Incomplete) -> hints.Hresult:
        ...
    CycleTime = hints.normal_property(_get_CycleTime, _set_CycleTime)

    def _get_Priority(self) -> hints.Incomplete:
        ...

    def _set_Priority(self, pPriority: hints.Incomplete) -> hints.Hresult:
        ...
    Priority = hints.normal_property(_get_Priority, _set_Priority)

class ITcModuleInstanceCollection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """License Info collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B880061A-91CD-4CB7-98FC-3D1023C0AF09}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, vIndex: hints.Incomplete) -> 'ITcModuleInstance':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

class TcUserManagement(CoClass):
    """User Management Automation Interface. Accessible via Global Visual Studio Services"""
    _reg_clsid_ = GUID('{85533733-4B4B-4B28-A407-95BED4069E8B}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcUserManagement(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcUserManagement Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{85C52550-B9C4-484E-84F2-01AE9CEA4981}')
    _idlflags_ = ['dual', 'oleautomation']

    def LoginUser(self, bstrUserName: hints.Incomplete, bstrPassword: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ActiveUser(self) -> hints.Incomplete:
        ...
    ActiveUser = hints.normal_property(_get_ActiveUser)

class ITcUserManagement2(ITcUserManagement):
    """ITcUserManagement2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{87834FEC-2CA9-4D11-8722-9D978B862402}')
    _idlflags_ = ['dual', 'oleautomation']

    def SelectUserDB(self, bstrUserDBSpecifier: hints.Incomplete) -> hints.Hresult:
        ...

class ITcModuleManager3(ITcModuleManager2):
    """ITcModuleManager2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{63702C44-5E32-4C0E-96EA-63C8AE54FA09}')
    _idlflags_ = ['oleautomation']

    def _get_Modules(self) -> 'ITcModuleInstanceCollection':
        ...
    Modules = hints.normal_property(_get_Modules)

class ITcArchiveImportExport(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcArchiveImportExport Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B0F6220B-AF88-4E6A-9080-C8B6FBA5AA9B}')
    _idlflags_ = ['oleautomation']

    def ImportArchive(self, bstrFile: hints.Incomplete, mode: hints.Incomplete, bstrBefore: hints.Incomplete=..., vInfo: hints.Incomplete=...) -> 'ITcTreeItemCollection':
        ...

    def ExportArchive(self, bstrFile: hints.Incomplete, vInfo: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ExportArchive2(self, bstrFile: hints.Incomplete, pChilds: hints.Incomplete, vInfo: hints.Incomplete=...) -> hints.Hresult:
        ...

class _ITcPlcDeclImpl(_ITcPlcVarDecl):
    """Dispatch only implementation for ITcPlcImplementation, ITcPlcDeclaration and ITcPlcVarDeclObject and  derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{C29E5AF1-9EFC-4E93-AD5E-F4BEA5A160E6}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_ImplementationText(self) -> hints.Incomplete:
        ...

    def _set_ImplementationText(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationText = hints.normal_property(_get_ImplementationText, _set_ImplementationText)

    def _get_ImplementationXml(self) -> hints.Incomplete:
        ...

    def _set_ImplementationXml(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationXml = hints.normal_property(_get_ImplementationXml, _set_ImplementationXml)

    def _get_Language(self) -> hints.Incomplete:
        ...

    def _set_Language(self, peLanguage: hints.Incomplete) -> hints.Hresult:
        ...
    Language = hints.normal_property(_get_Language, _set_Language)

class _ITcPlcPou(_ITcPlcDeclImpl):
    """Dispatch only implementation for ITcPlcPou, ITcXmlDocument, ITcPlcImplementation, ITcPlcDeclaration and ITcPlcVarDeclObject and  derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{CB5BE205-1FB9-4783-B7F0-23DBD874BA0C}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DocumentXml(self) -> hints.Incomplete:
        ...

    def _set_DocumentXml(self, pbstrDocument: hints.Incomplete) -> hints.Hresult:
        ...
    DocumentXml = hints.normal_property(_get_DocumentXml, _set_DocumentXml)

    def _get_ReturnType(self) -> hints.Incomplete:
        ...

    def _set_ReturnType(self, pbstrType: hints.Incomplete) -> hints.Hresult:
        ...
    ReturnType = hints.normal_property(_get_ReturnType, _set_ReturnType)

class TcSmCommands(CoClass):
    """TcSmCommands Class"""
    _reg_clsid_ = GUID('{003F81A0-77B4-4662-BD14-13684897AA04}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcTaskModuleEventHandler(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcTaskModuleEventHandler Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{F2962AE1-EC36-4AD8-B39E-28B371FB70D3}')
    _idlflags_ = ['oleautomation']

    def OnItemDeleted(self) -> hints.Hresult:
        ...

    def OnPriorityChanged(self, prior: hints.Incomplete) -> hints.Hresult:
        ...

    def OnCycleTimeChanged(self, CycleTime: hints.Incomplete) -> hints.Hresult:
        ...

    def OnNameChanged(self, newName: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSysManagerCompare(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSysManagerCompare Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C8FF7DC0-D321-429A-AB50-044288177D27}')
    _idlflags_ = ['oleautomation']

    def SetCompareMode(self, compareMode: hints.Incomplete) -> hints.Hresult:
        ...

class TcConfigManager(CoClass):
    """TcConfigManager Class"""
    _reg_clsid_ = GUID('{8CEC71B0-9B27-4238-B4D5-04849B1E688B}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class TCID_SmRTimeConfiguration(CoClass):
    """SmRTimeConfiguration TCID"""
    _reg_clsid_ = GUID('{46422161-2AD8-4DB1-8A16-CEA24466A25D}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class __MIDL_IWinTypes_0009(Union):
    pass

class ITcSmExtensionPP(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSmExtensionPP Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C44658D4-6267-4F97-925C-E2B2136E3E60}')
    _idlflags_ = ['dual', 'oleautomation']

    def Init(self, ipSysMan: hints.Incomplete, ipItem: hints.Incomplete, ipExtension: hints.Incomplete) -> hints.Hresult:
        ...

    def SetActivate(self, newActivateState: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Caption(self) -> hints.Incomplete:
        ...
    Caption = hints.normal_property(_get_Caption)

class ITcSmExtensionPP2(ITcSmExtensionPP):
    """ITcSmExtensionPP2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{8ED631CE-E164-463A-A014-654A8F8FC1E6}')
    _idlflags_ = ['dual', 'oleautomation']

    def Init2(self, ipSysMan: hints.Incomplete, ipItem: hints.Incomplete, ipExtension: hints.Incomplete, bConfigIdActual: hints.Incomplete, bSuperUser: hints.Incomplete, languageId: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmExtensionPP3(ITcSmExtensionPP2):
    """ITcSmExtensionPP3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{5E6EBF04-502E-4C85-AB85-C540F45E1767}')
    _idlflags_ = ['dual', 'oleautomation']

    def UpdateData(self, bSaveAndValidate: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmExtensionPP4(ITcSmExtensionPP3):
    """ITcSmExtensionPP4 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{139F9BB4-176C-4329-9206-3681CF79349A}')
    _idlflags_ = ['dual', 'oleautomation']

    def OnClose(self) -> hints.Hresult:
        ...

    def GetSize(self, pcx: hints.Incomplete, pcy: hints.Incomplete) -> hints.Hresult:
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

class ITcSmExtensionOwner(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmExtensionOwner Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{DF54941B-56E3-44A3-8231-6CAADB7FA94B}')
    _idlflags_ = ['oleautomation']

    def ProduceExtensionXml(self, ipExtension: hints.Incomplete) -> hints.Incomplete:
        ...

    def ConsumeExtensionXml(self, ipExtension: hints.Incomplete, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def TcMessageBox(self, bstrMessage: hints.Incomplete, nType: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcSmExtensionOwner2(ITcSmExtensionOwner):
    """ITcSmExtensionOwner2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{CF86653A-D562-40FA-9609-889833518B06}')
    _idlflags_ = ['oleautomation']

    def EnableReloadView(self, bEnable: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmExtensionOwner3(ITcSmExtensionOwner2):
    """ITcSmExtensionOwner3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{13FC6652-59D3-4450-9D12-C26AC114F873}')
    _idlflags_ = ['oleautomation']

    def CreateWebBrowser(self, windowsHandle: hints.Incomplete) -> hints.Incomplete:
        ...

    def CreateWinFormsWebBrowser(self) -> hints.Incomplete:
        ...

class _ITcPlcDeclDoc(_ITcPlcVarDecl):
    """Dispatch only implementation for ITcXmlDocument, ITcPlcDeclaration and ITcPlcVarDeclObject and  derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{7990DC35-2D29-4579-870E-3B74D6587BD1}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_DocumentXml(self) -> hints.Incomplete:
        ...

    def _set_DocumentXml(self, pbstrDocument: hints.Incomplete) -> hints.Hresult:
        ...
    DocumentXml = hints.normal_property(_get_DocumentXml, _set_DocumentXml)

class ITcModuleInstance(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcModuleInstance Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E4282A6A-9EAC-42CF-AE43-2CF2BCC0E277}')
    _idlflags_ = ['oleautomation']

    def ExportXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ImportXml(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ClassID(self) -> hints.Incomplete:
        ...
    ClassID = hints.normal_property(_get_ClassID)

    def _get_ParentOID(self) -> hints.Incomplete:
        ...
    ParentOID = hints.normal_property(_get_ParentOID)

    def _get_oid(self) -> hints.Incomplete:
        ...
    oid = hints.normal_property(_get_oid)

    def GetModulePara(self, pid: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetModulePara(self, pid: hints.Incomplete, vData: hints.Incomplete) -> hints.Hresult:
        ...

    def GetModuleParaDWORD(self, pid: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetModuleParaDWORD(self, pid: hints.Incomplete, data: hints.Incomplete) -> hints.Hresult:
        ...

    def GetTypeOfModulePara(self, pid: hints.Incomplete) -> 'ITcTypeInstance':
        ...

class ITcNestedProjectTemplate(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcNestedProjectTemplate Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{9068398A-3EBC-432A-BDA2-68BEB39B7806}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetProjectTemplateGuid(self) -> hints.Incomplete:
        ...

class _ITcPlcIECProject(_ITcSmTreeItem):
    """Dispatch only implementation for PLC IEC Nested Projects"""
    _case_insensitive_ = True
    _iid_ = GUID('{90C0AE62-668F-4DEE-84D4-0EC3CE3AD398}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def PlcOpenExport(self, bstrFile: hints.Incomplete, bstrSelection: hints.Incomplete) -> hints.Hresult:
        ...

    def PlcOpenImport(self, bstrFile: hints.Incomplete, options: hints.Incomplete=..., bstrSelection: hints.Incomplete=..., bFolderStructure: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SaveAsLibrary(self, bstrLibraryPath: hints.Incomplete, binstall: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Login(self, loginFlags: hints.Incomplete=...) -> hints.Hresult:
        ...

    def Logoff(self) -> hints.Hresult:
        ...

    def Start(self) -> hints.Hresult:
        ...

    def Stop(self) -> hints.Hresult:
        ...

    def Reset(self, resetType: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_IsLoggedIn(self) -> hints.Incomplete:
        ...
    IsLoggedIn = hints.normal_property(_get_IsLoggedIn)

    def _get_OnlineApplicationState(self) -> hints.Incomplete:
        ...
    OnlineApplicationState = hints.normal_property(_get_OnlineApplicationState)

    def _get_OnlineOperationState(self) -> hints.Incomplete:
        ...
    OnlineOperationState = hints.normal_property(_get_OnlineOperationState)

    def AddLibrary(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def RemoveReference(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_References(self) -> 'ITcPlcReferences':
        ...
    References = hints.normal_property(_get_References)

    def InsertRepository(self, bstrName: hints.Incomplete, rootFolder: hints.Incomplete, iIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveRepository(self, bstrName: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveRepository(self, bstrRepositoryName: hints.Incomplete, iNewIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Repositories(self) -> 'ITcPlcLibRepositories':
        ...
    Repositories = hints.normal_property(_get_Repositories)

    def InstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibPath: hints.Incomplete, bOverwrite: hints.Incomplete) -> hints.Hresult:
        ...

    def UninstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibraryName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ScanLibraries(self) -> 'ITcPlcReferences':
        ...

    def AddPlaceholder(self, bstrPlaceholderName: hints.Incomplete, bstrDefaultLibName: hints.Incomplete=..., bstrDefaultVersion: hints.Incomplete=..., bstrDefaultDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetEffectiveResolution(self, bstrPlaceholderName: hints.Incomplete, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def FreezePlaceholder(self, bstrPlaceholderName: hints.Incomplete=...) -> hints.Hresult:
        ...

    def PlcOpenExport2(self, bstrFile: hints.Incomplete, bstrSelection: hints.Incomplete, bSubTree: hints.Incomplete) -> hints.Hresult:
        ...

    def CheckAllObjects(self) -> hints.Incomplete:
        ...

    def ProduceLibrarySignatures(self, pLibRef: hints.Incomplete) -> hints.Incomplete:
        ...

    def ProduceAllLibrarySignatures(self) -> hints.Incomplete:
        ...

    def RunStaticAnalysis(self, bCheckAll: hints.Incomplete=...) -> hints.Hresult:
        ...

    def LoadStaticAnalysisSettings(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

    def SaveStaticAnalysisSettings(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

    def ExportStandardMetrics(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcReferences(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcPlcReferences Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E83B64D0-BD1E-4B16-888C-0A81CBFEF32B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, n: hints.Incomplete) -> 'ITcPlcLibRef':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

class ITcPlcLibRepositories(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcPlcLibRepositories Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4058A5DC-0D15-434E-BA9B-A8C81FE1F1A2}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, n: hints.Incomplete) -> 'ITcPlcLibRepository':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

class ITcPlcLibRef(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Plc Library Reference Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4B1EBA75-E5F2-43C1-B5EA-901EE8F80822}')
    _idlflags_ = ['oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

class Library(object):
    """Beckhoff TwinCAT XAE Base 3.4 Type Library"""
    name = 'TCatSysManagerLib'
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcPlcProject(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcPlcProject Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{47CD2055-314B-4F10-81C5-39E5BA2ED985}')
    _idlflags_ = ['oleautomation']

    def GenerateBootProject(self, bActivate: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_BootProjectAutostart(self) -> hints.Incomplete:
        ...

    def _set_BootProjectAutostart(self, pbSet: hints.Incomplete) -> hints.Hresult:
        ...
    BootProjectAutostart = hints.normal_property(_get_BootProjectAutostart, _set_BootProjectAutostart)

    def _get_BootProjectEncryption(self) -> hints.Incomplete:
        ...

    def _set_BootProjectEncryption(self, pEncryption: hints.Incomplete) -> hints.Hresult:
        ...
    BootProjectEncryption = hints.normal_property(_get_BootProjectEncryption, _set_BootProjectEncryption)

    def CompileProject(self) -> hints.Hresult:
        ...

    def _get_TmcFileCopy(self) -> hints.Incomplete:
        ...

    def _set_TmcFileCopy(self, pbValue: hints.Incomplete) -> hints.Hresult:
        ...
    TmcFileCopy = hints.normal_property(_get_TmcFileCopy, _set_TmcFileCopy)

class ITcPlcProject2(ITcPlcProject):
    """ITcPlcProject2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{89EA9E62-74C4-4E85-B41D-0E33472B4CD0}')
    _idlflags_ = ['oleautomation']

    def _get_TargetArchiveSettings(self) -> 'ITcPlcArchiveSettings':
        ...
    TargetArchiveSettings = hints.normal_property(_get_TargetArchiveSettings)

    def _get_FileArchiveSettings(self) -> 'ITcPlcArchiveSettings':
        ...
    FileArchiveSettings = hints.normal_property(_get_FileArchiveSettings)

class ITcXmlDocument(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Document Accessor"""
    _case_insensitive_ = True
    _iid_ = GUID('{59A58579-9CE3-4A77-ABF7-8C0132021420}')
    _idlflags_ = ['oleautomation']

    def _get_DocumentXml(self) -> hints.Incomplete:
        ...

    def _set_DocumentXml(self, pbstrDocument: hints.Incomplete) -> hints.Hresult:
        ...
    DocumentXml = hints.normal_property(_get_DocumentXml, _set_DocumentXml)

class ITcPlcIECProject6(ITcPlcIECProject5):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{88781E83-188D-47BD-9445-475ECCD3C768}')
    _idlflags_ = ['oleautomation']

    def SaveAsLibrary2(self, bstrLibraryPath: hints.Incomplete, bEncrypt: hints.Incomplete=..., binstall: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcPlcIECProject7(ITcPlcIECProject6):
    """Common interface for the nested PLC Project 'ProjectName Project'"""
    _case_insensitive_ = True
    _iid_ = GUID('{33025E79-FFD5-4769-8F7B-F2500FADB068}')
    _idlflags_ = ['oleautomation']

    def ExportToSarif(self, bstrFilename: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcProfiler(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Interface for Plc Profiler"""
    _case_insensitive_ = True
    _iid_ = GUID('{B24C5BD4-C742-47A7-A222-A9B5987FF0C6}')
    _idlflags_ = ['oleautomation']

    def AddProfiler(self, relativePath: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveProfiler(self) -> hints.Hresult:
        ...

    def SetProfiler(self, enable: hints.Incomplete) -> hints.Hresult:
        ...

    def AddConfiguration(self, Name: hints.Incomplete, config: hints.Incomplete) -> hints.Hresult:
        ...

    def SetActiveConfig(self, Name: hints.Incomplete) -> hints.Hresult:
        ...

    def GetActiveConfig(self) -> hints.Incomplete:
        ...

    def StartProfiling(self) -> hints.Hresult:
        ...

    def SnapshotProfiling(self) -> hints.Hresult:
        ...

    def StopProfiling(self) -> hints.Hresult:
        ...

    def GetProfilerStatus(self) -> hints.Incomplete:
        ...

    def GetResults(self, configName: hints.Incomplete, lastItems: hints.Incomplete, format: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcEtherCATSlave(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcEtherCATSlave Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{7111C292-9A3D-43B4-9291-1DB6C3B6AFFB}')
    _idlflags_ = ['oleautomation']

    def _get_vendorId(self) -> hints.Incomplete:
        ...
    vendorId = hints.normal_property(_get_vendorId)

    def _get_ProductCode(self) -> hints.Incomplete:
        ...
    ProductCode = hints.normal_property(_get_ProductCode)

    def _get_RevisionNumber(self) -> hints.Incomplete:
        ...
    RevisionNumber = hints.normal_property(_get_RevisionNumber)

    def _get_SerialNumber(self) -> hints.Incomplete:
        ...
    SerialNumber = hints.normal_property(_get_SerialNumber)

    def LookupCoeVariable(self, inOut: hints.Incomplete, index: hints.Incomplete, subIndex: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

class ITcPlcLibRepository(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Plc Library Repository"""
    _case_insensitive_ = True
    _iid_ = GUID('{148B8014-2437-4698-8356-1F5EE25D9D17}')
    _idlflags_ = ['oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Folder(self) -> hints.Incomplete:
        ...
    Folder = hints.normal_property(_get_Folder)

class ITcTypeAdsOnline2(ITcTypeAdsOnline):
    """ITcTypeAdsOnline2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4D73294C-0FCE-4DE8-A619-F78E50C19A36}')
    _idlflags_ = ['hidden', 'oleautomation']

    def CountTypeFormats(self) -> hints.Incomplete:
        ...

    def TypeFormatName(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def TypeFormatPreview(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetValueToStringEx(self, onlineStamp: hints.Incomplete=..., bstrSubItem: hints.Incomplete=..., formatIdx: hints.Incomplete=...) -> hints.Incomplete:
        ...

class _ITcModuleInstance(_ITcSmTreeItem):
    """_ITcModuleInstance Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{D2CE4F2F-6B66-4DB4-AF01-8588FF954A85}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def ExportXml(self, bRecursive: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def ImportXml(self, bstrXML: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ClassID(self) -> hints.Incomplete:
        ...
    ClassID = hints.normal_property(_get_ClassID)

    def _get_ParentOID(self) -> hints.Incomplete:
        ...
    ParentOID = hints.normal_property(_get_ParentOID)

    def _get_oid(self) -> hints.Incomplete:
        ...
    oid = hints.normal_property(_get_oid)

    def GetModulePara(self, pid: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetModulePara(self, pid: hints.Incomplete, vData: hints.Incomplete) -> hints.Hresult:
        ...

    def GetModuleParaDWORD(self, pid: hints.Incomplete) -> hints.Incomplete:
        ...

    def SetModuleParaDWORD(self, pid: hints.Incomplete, data: hints.Incomplete) -> hints.Hresult:
        ...

    def GetTypeOfModulePara(self, pid: hints.Incomplete) -> 'ITcTypeInstance':
        ...

    def SetModuleContext(self, index: hints.Incomplete, pOid: hints.Incomplete) -> hints.Hresult:
        ...

    def GetModuleContext(self, index: hints.Incomplete, pOid: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ModuleTypeName(self) -> hints.Incomplete:
        ...
    ModuleTypeName = hints.normal_property(_get_ModuleTypeName)

    def _get_ModuleInstanceName(self) -> hints.Incomplete:
        ...
    ModuleInstanceName = hints.normal_property(_get_ModuleInstanceName)

class _ITcTaskModule(_ITcModuleInstance):
    """_ITcTaskModule Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B695CF77-E2AE-4715-A000-D7C0779CCEEC}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_CycleTime(self) -> hints.Incomplete:
        ...

    def _set_CycleTime(self, pCycleTime: hints.Incomplete) -> hints.Hresult:
        ...
    CycleTime = hints.normal_property(_get_CycleTime, _set_CycleTime)

    def _get_Priority(self) -> hints.Incomplete:
        ...

    def _set_Priority(self, pPriority: hints.Incomplete) -> hints.Hresult:
        ...
    Priority = hints.normal_property(_get_Priority, _set_Priority)

    def Advise(self, pEventHandlerInterface: hints.Incomplete) -> hints.Incomplete:
        ...

    def Unadvise(self, cookie: hints.Incomplete) -> hints.Hresult:
        ...

class _RemotableHandle(Structure):
    pass

class ITcSysManager17(ITcSysManager16):
    """ITcSysManager17 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6499AE02-F324-4359-A746-FD941969AFD4}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_ProjectName(self) -> hints.Incomplete:
        ...

    def _set_ProjectName(self, pbName: hints.Incomplete) -> hints.Hresult:
        ...
    ProjectName = hints.normal_property(_get_ProjectName, _set_ProjectName)

    def _get_ProjectFilePath(self) -> hints.Incomplete:
        ...

    def _set_ProjectFilePath(self, pbPath: hints.Incomplete) -> hints.Hresult:
        ...
    ProjectFilePath = hints.normal_property(_get_ProjectFilePath, _set_ProjectFilePath)

class ITcTaskModuleManager(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcTaskModuleManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B3EC3592-62AC-4D61-BB71-2E467CF9BF6A}')
    _idlflags_ = ['oleautomation']

    def QueryTaskModules(self) -> 'ITcEnumTaskModules':
        ...

    def CreateTaskModule(self, bstrName: hints.Incomplete, CycleTime: hints.Incomplete, Priority: hints.Incomplete) -> 'ITcTaskModule':
        ...

    def GetFreeTaskPriority(self, Priority: hints.Incomplete) -> hints.Incomplete:
        ...

class ITcInternalVersionInfo(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcInternalVersionInfo Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A1CFB05D-1C7A-463F-BB89-EA6F54101567}')
    _idlflags_ = ['oleautomation']

    def SetVersion(self, major: hints.Incomplete, minor: hints.Incomplete, build: hints.Incomplete, revision: hints.Incomplete) -> hints.Hresult:
        ...

class _TcTComObjectDef(_ITcModuleInstance):
    """_TcTComObjectDef Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4C8212B9-15E5-4D48-AD60-30A5B42BB9C4}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

class _ITcPlcLibRepository(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """Plc Library Repository Dispatch interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A189F055-DDC0-4727-B02B-C5BAB23B9168}')
    _idlflags_ = ['hidden', 'oleautomation']

    def _get_Name(self) -> hints.Incomplete:
        ...
    Name = hints.normal_property(_get_Name)

    def _get_Folder(self) -> hints.Incomplete:
        ...
    Folder = hints.normal_property(_get_Folder)

class ITcSmTreeItem8(ITcSmTreeItem7):
    """ITcSysManager8 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{513AA442-47F1-43B5-A729-66A843B700B0}')
    _idlflags_ = ['oleautomation']

    def _get_VSProjectItem(self) -> hints.Incomplete:
        ...
    VSProjectItem = hints.normal_property(_get_VSProjectItem)

class ITcSmEcTermExtension(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcSmEcTermExtension Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E2DA60B8-8DE7-4B5D-9776-95BB0C560B22}')
    _idlflags_ = ['dual', 'oleautomation']

    def IsCompatibleWith(self, nVendorId: hints.Incomplete, nProductCode: hints.Incomplete, nRevisionNo: hints.Incomplete, nSerialNo: hints.Incomplete, bStrict: hints.Incomplete) -> hints.Hresult:
        ...

    def ChangeTypeTo(self, nVendorId: hints.Incomplete, nProductCode: hints.Incomplete, nRevisionNo: hints.Incomplete, nSerialNo: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSecurityFactory(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSecurityFactory Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{F327AB8C-6BFE-4E99-8E20-FF4ABD2A1FEE}')
    _idlflags_ = ['hidden', 'oleautomation']

    def SetSecurityInfo(self, ipSI: hints.Incomplete) -> hints.Hresult:
        ...

class _ITcFlbBoxDef(_ITcModuleInstance):
    """_ITcFlbBoxDef Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{77F52E5A-195F-430B-AA91-C62658B6AE7D}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_vendorId(self) -> hints.Incomplete:
        ...
    vendorId = hints.normal_property(_get_vendorId)

    def _get_ProductCode(self) -> hints.Incomplete:
        ...
    ProductCode = hints.normal_property(_get_ProductCode)

    def _get_RevisionNumber(self) -> hints.Incomplete:
        ...
    RevisionNumber = hints.normal_property(_get_RevisionNumber)

    def _get_SerialNumber(self) -> hints.Incomplete:
        ...
    SerialNumber = hints.normal_property(_get_SerialNumber)

    def LookupCoeVariable(self, inOut: hints.Incomplete, index: hints.Incomplete, subIndex: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

class ITcNestedProject(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcNestedProject Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{95DA4822-3076-4DCC-A154-039854E92637}')
    _idlflags_ = ['hidden', 'oleautomation']

    def DatatypeChanged(self, typeGuid: hints.Incomplete, changeType: hints.Incomplete) -> hints.Hresult:
        ...

    def TargetStateChanged(self, adsState: hints.Incomplete, deviceState: hints.Incomplete, restartIndex: hints.Incomplete) -> hints.Hresult:
        ...

class ITcNestedProject2(ITcNestedProject):
    """ITcNestedProject2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{9AAEC0FD-26F3-4C8C-93D2-59EA3767D71D}')
    _idlflags_ = ['hidden', 'oleautomation']

    def BeginDatatypeChange(self) -> hints.Hresult:
        ...

    def EndDatatypeChange(self) -> hints.Hresult:
        ...

class ITcPlcNode(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcPlcNode Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{F64EB429-AF81-42B7-9202-8046ED82A604}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetUniqueProjectPathName(self, sProjectName: hints.Incomplete) -> hints.Incomplete:
        ...

    def AppendProjectRoot(self, fileName: hints.Incomplete) -> 'ITcPlcProjectInternal':
        ...

    def RemoveProjectRoot(self, vsItemID: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcProjectInternal(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcPlcProjectInternal Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{696A45FA-82E1-48E8-AF16-E93C0CB57D34}')
    _idlflags_ = ['hidden', 'oleautomation']

    def _get_ApplicationOID(self) -> hints.Incomplete:
        ...
    ApplicationOID = hints.normal_property(_get_ApplicationOID)

    def _get_ApplicationName(self) -> hints.Incomplete:
        ...
    ApplicationName = hints.normal_property(_get_ApplicationName)

    def _get_AdsPort(self) -> hints.Incomplete:
        ...
    AdsPort = hints.normal_property(_get_AdsPort)

    def GetTaskPouObjectOID(self, prio: hints.Incomplete) -> hints.Incomplete:
        ...

    def BeforeDownload(self, onlineChange: hints.Incomplete) -> hints.Hresult:
        ...

    def AfterDownload(self, downloadType: hints.Incomplete) -> hints.Hresult:
        ...

    def BeforeLogin(self) -> hints.Hresult:
        ...

    def _get_LanguageModel(self) -> hints.Incomplete:
        ...
    LanguageModel = hints.normal_property(_get_LanguageModel)

class ITcTypeSystem2(ITcTypeSystem):
    """ITcTypeSystem2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B7C53A73-875B-4694-A465-31945EAE9998}')
    _idlflags_ = ['dual', 'oleautomation']

    def CreateTemporaryDataType(self, xml: hints.Incomplete) -> 'ITcTypeInstance2':
        ...

    def CreateAlignedDataType(self, xml: hints.Incomplete, alignmentSizeInBytes: hints.Incomplete) -> tuple['ITcTypeInstance2', hints.Incomplete, hints.Incomplete]:
        ...

    def ImportDataTypesFromTmcFile(self, filePath: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

class ITcDocExport(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcDocExport Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B8F8A67E-6BEF-4957-9436-45471057C775}')
    _idlflags_ = ['oleautomation']

    def _get_DocumentationTopics(self) -> 'ITcDocTopicCollection':
        ...
    DocumentationTopics = hints.normal_property(_get_DocumentationTopics)

class ITcPlcLibraryManager(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Library Manager interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{2CB19F38-0DC6-4A65-8847-2B450248185E}')
    _idlflags_ = ['oleautomation']

    def AddLibrary(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def RemoveReference(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_References(self) -> 'ITcPlcReferences':
        ...
    References = hints.normal_property(_get_References)

    def InsertRepository(self, bstrName: hints.Incomplete, rootFolder: hints.Incomplete, iIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveRepository(self, bstrName: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveRepository(self, bstrRepositoryName: hints.Incomplete, iNewIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Repositories(self) -> 'ITcPlcLibRepositories':
        ...
    Repositories = hints.normal_property(_get_Repositories)

    def InstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibPath: hints.Incomplete, bOverwrite: hints.Incomplete) -> hints.Hresult:
        ...

    def UninstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibraryName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ScanLibraries(self) -> 'ITcPlcReferences':
        ...

    def AddPlaceholder(self, bstrPlaceholderName: hints.Incomplete, bstrDefaultLibName: hints.Incomplete=..., bstrDefaultVersion: hints.Incomplete=..., bstrDefaultDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetEffectiveResolution(self, bstrPlaceholderName: hints.Incomplete, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def FreezePlaceholder(self, bstrPlaceholderName: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcGasJsonNotification(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Gas COM extension Json notification interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{68040B0E-BF63-4E57-AEBD-A16CB8851CCE}')
    _idlflags_ = ['oleautomation']

    def JsonNote(self, jNote: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonRes(self, session: hints.Incomplete, jRes: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonSignal(self) -> hints.Hresult:
        ...

class ITcSmExtensionEventHandler(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmExtensionEventHandler Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{00AD7418-9821-476C-90B9-CA6F9A62CD5C}')
    _idlflags_ = ['oleautomation']

    def OnClose(self) -> hints.Hresult:
        ...

class ITcTypeSystem3(ITcTypeSystem2):
    """ITcTypeSystem3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3CE21707-2830-47AA-8711-01DAF0C0E803}')
    _idlflags_ = ['dual', 'oleautomation']

    def QueryHiddenThroughTypes(self, Guid: hints.Incomplete) -> 'ITcEnumTypeGuid':
        ...

class ITcLicenseDesc2(ITcLicenseDesc):
    """ITcLicenseDesc Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3E42A942-DFC0-4FB2-9584-2A336CE857AF}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_OrderId(self) -> hints.Incomplete:
        ...
    OrderId = hints.normal_property(_get_OrderId)

    def _get_LicensesContained(self) -> 'ITcLicenseInfoCollection':
        ...
    LicensesContained = hints.normal_property(_get_LicensesContained)

    def _get_LicensesRequired(self) -> 'ITcLicenseInfoCollection':
        ...
    LicensesRequired = hints.normal_property(_get_LicensesRequired)

    def _get_LicenseAlternatives(self) -> 'ITcLicenseInfoCollection':
        ...
    LicenseAlternatives = hints.normal_property(_get_LicenseAlternatives)

class ITcLicenseInfoCollection(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """License Info collection interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{61D3E0C0-366B-4CF0-9C6A-ABD5B27FD1F5}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, vIndex: hints.Incomplete) -> 'ITcLicenseInfo':
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

class ITcItemExport(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcItemExport Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A74E2C4F-CA91-49BE-A0E0-54C26EB4CDD5}')
    _idlflags_ = ['oleautomation']

    def _get_ExportInfo(self) -> hints.Incomplete:
        ...
    ExportInfo = hints.normal_property(_get_ExportInfo)

class ITcItemExport2(ITcItemExport):
    """ITcItemExport2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E9BA588B-3BC4-46D9-B1C3-49958DD162C4}')
    _idlflags_ = ['oleautomation']

    def ExportCompilerMessages(self, bstrParameter: hints.Incomplete) -> hints.Incomplete:
        ...

class _ITcFlbBoxDef2(_ITcFlbBoxDef):
    """_ITcFlbBoxDef2 Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{9B12631C-F860-46E9-8949-7C2DEA2A0D61}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_BicString(self, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BicString = hints.named_property('BicString', _get_BicString)

    def _get_BtnString(self, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BtnString = hints.named_property('BtnString', _get_BtnString)

    def _get_BicElement(self, id: hints.Incomplete, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BicElement = hints.named_property('BicElement', _get_BicElement)

class ITcBicDevice(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcBicDevice Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{DBC19FA7-019B-4596-BD9D-B54068660EAE}')
    _idlflags_ = ['oleautomation']

    def _get_BicString(self, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BicString = hints.named_property('BicString', _get_BicString)

    def _get_BtnString(self, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BtnString = hints.named_property('BtnString', _get_BtnString)

    def _get_BicElement(self, id: hints.Incomplete, bReadFromDevice: hints.Incomplete=...) -> hints.Incomplete:
        ...
    BicElement = hints.named_property('BicElement', _get_BicElement)

class ITcSysManager18(ITcSysManager17):
    """ITcSysManager18 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FDA7AC82-A8D1-436B-973C-385F506784AC}')
    _idlflags_ = ['dual', 'oleautomation']

    def SelectTreeItem(self, bstrItem: hints.Incomplete) -> hints.Hresult:
        ...

class ITcModuleInstance2(ITcModuleInstance):
    """ITcModuleInstance2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{DDADA39B-917C-4DFD-BA01-29A2222F1736}')
    _idlflags_ = ['oleautomation']

    def SetModuleContext(self, index: hints.Incomplete, pOid: hints.Incomplete) -> hints.Hresult:
        ...

    def GetModuleContext(self, index: hints.Incomplete, pOid: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_ModuleTypeName(self) -> hints.Incomplete:
        ...
    ModuleTypeName = hints.normal_property(_get_ModuleTypeName)

    def _get_ModuleInstanceName(self) -> hints.Incomplete:
        ...
    ModuleInstanceName = hints.normal_property(_get_ModuleInstanceName)

class ITcPlcLibraryManager2(ITcPlcLibraryManager):
    """Library Manager interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{A1DAD007-D6DA-461C-8679-8244E06D0983}')
    _idlflags_ = ['oleautomation']

    def ProduceLibrarySignatures(self, pLibRef: hints.Incomplete) -> hints.Incomplete:
        ...

    def ProduceAllLibrarySignatures(self) -> hints.Incomplete:
        ...

class ITcPlcLibraryManager3(ITcPlcLibraryManager2):
    """Library Manager interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{FDD910F9-ED04-4EE6-8F9F-09AC42F8DB25}')
    _idlflags_ = ['oleautomation']

    def _get_ReferencesRecursive(self) -> 'ITcPlcReferences':
        ...
    ReferencesRecursive = hints.normal_property(_get_ReferencesRecursive)

class ITcSmTreeItem9(ITcSmTreeItem8):
    """ITcSysManager9 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{D9396AC5-4A75-479D-8080-C33C8D4E99DC}')
    _idlflags_ = ['oleautomation']

    def _get_PvDisable(self) -> hints.Incomplete:
        ...

    def _set_PvDisable(self, pPvDisable: hints.Incomplete) -> hints.Hresult:
        ...
    PvDisable = hints.normal_property(_get_PvDisable, _set_PvDisable)

    def _get_PvParameter(self) -> hints.Incomplete:
        ...

    def _set_PvParameter(self, pPvParameter: hints.Incomplete) -> hints.Hresult:
        ...
    PvParameter = hints.normal_property(_get_PvParameter, _set_PvParameter)

    def _get_PvLink(self) -> hints.Incomplete:
        ...

    def _set_PvLink(self, pPvLink: hints.Incomplete) -> hints.Hresult:
        ...
    PvLink = hints.normal_property(_get_PvLink, _set_PvLink)

    def _get_PvDefine(self) -> hints.Incomplete:
        ...

    def _set_PvDefine(self, pPvDefine: hints.Incomplete) -> hints.Hresult:
        ...
    PvDefine = hints.normal_property(_get_PvDefine, _set_PvDefine)

    def _get_PvSParameter(self) -> hints.Incomplete:
        ...

    def _set_PvSParameter(self, pPvSParameter: hints.Incomplete) -> hints.Hresult:
        ...
    PvSParameter = hints.normal_property(_get_PvSParameter, _set_PvSParameter)

class ITcPlcVarDeclObject(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Variable Declaration Provider"""
    _case_insensitive_ = True
    _iid_ = GUID('{6A0844E2-0B05-469A-8985-C32E50DF11F8}')
    _idlflags_ = ['oleautomation']

    def Declare(self, pDeclaration: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveDeclaration(self, bstrIdentifier: hints.Incomplete) -> hints.Incomplete:
        ...

class _ITcTaskDef(_ITcTaskModule):
    """_ITcTaskDef Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{1C402D21-ECAB-4706-83A4-CF5AD0455918}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

class ITcPlcProjectInternal2(ITcPlcProjectInternal):
    """ITcPlcProjectInternal2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{834F3D55-3407-4047-886A-A928E7F0242C}')
    _idlflags_ = ['hidden', 'oleautomation']

    def AfterLogin(self, bUpToDate: hints.Incomplete, bOnlineChangePossible: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcPlaceholderRef(ITcPlcLibRef):
    """Plc Placeholder reference interface."""
    _case_insensitive_ = True
    _iid_ = GUID('{B13F13CB-D3D5-49CD-85FC-1971AC9C106C}')
    _idlflags_ = ['oleautomation']

    def _get_PlaceholderName(self) -> hints.Incomplete:
        ...
    PlaceholderName = hints.normal_property(_get_PlaceholderName)

    def _get_EffectiveResolution(self) -> 'ITcPlcLibrary':
        ...
    EffectiveResolution = hints.normal_property(_get_EffectiveResolution)

    def _get_CurrentLibrary(self) -> 'ITcPlcLibrary':
        ...
    CurrentLibrary = hints.normal_property(_get_CurrentLibrary)

class ITcPlcLibrary(ITcPlcLibRef):
    """Plc Library reference interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{ED482252-59CA-49C4-80D0-E62681727502}')
    _idlflags_ = ['oleautomation']

    def _get_LibraryName(self) -> hints.Incomplete:
        ...
    LibraryName = hints.normal_property(_get_LibraryName)

    def _get_Version(self) -> hints.Incomplete:
        ...
    Version = hints.normal_property(_get_Version)

    def _get_Distributor(self) -> hints.Incomplete:
        ...
    Distributor = hints.normal_property(_get_Distributor)

    def _get_DisplayName(self) -> hints.Incomplete:
        ...
    DisplayName = hints.normal_property(_get_DisplayName)

class TCID_SmPlcConfiguration(CoClass):
    """SmPlcConfiguration TCID"""
    _reg_clsid_ = GUID('{46422163-2AD8-4DB1-8A16-CEA24466A25D}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcIecProjectInternal(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcIecProject Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3752E0E6-87BA-4622-A30B-4CF5BA473A75}')
    _idlflags_ = ['hidden', 'oleautomation']

    def SetTargetNetId(self, netId: hints.Incomplete) -> hints.Hresult:
        ...

    def CreateOfflineBootPrj(self, filePath: hints.Incomplete) -> hints.Hresult:
        ...

    def AfterPlcProjectInserted(self) -> hints.Hresult:
        ...

class ITcIecProjectInternal2(ITcIecProjectInternal):
    """ITcIecProjectInternal2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{04AED55D-2054-4A06-B0A6-26FBA6DDA99E}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetReferencedLibraryFilesRecursive(self) -> 'ITcPlcFiles':
        ...

class ITcIecProjectInternal3(ITcIecProjectInternal2):
    """ITcIecProjectInternal3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{94705205-C025-4B4E-BB66-26FDCED8A5D3}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetVariableDeclarationLocation(self, sVarName: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

class ITcPlcFiles(_00020430_0000_0000_C000_000000000046_0_2_0.IDispatch):
    """ITcPlcLibraries Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{4C6C4095-1284-4530-BBD6-1125060BEFC8}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get__NewEnum(self) -> hints.Incomplete:
        ...
    _NewEnum = hints.normal_property(_get__NewEnum)
    __iter__ = hints.to_dunder_iter(_NewEnum)

    def _get_Count(self) -> hints.Incomplete:
        ...
    Count = hints.normal_property(_get_Count)
    __len__ = hints.to_dunder_len(Count)

    def _get_Item(self, n: hints.Incomplete) -> hints.Incomplete:
        ...
    Item = hints.named_property('Item', _get_Item)
    __call__ = hints.to_dunder_call(Item)
    __getitem__ = hints.to_dunder_getitem(Item)
    __setitem__ = hints.to_dunder_setitem(Item)

class TCID_SmIoConfiguration(CoClass):
    """SmIoConfiguration TCID"""
    _reg_clsid_ = GUID('{46422162-2AD8-4DB1-8A16-CEA24466A25D}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcPlcProjectInternal3(ITcPlcProjectInternal2):
    """ITcPlcProjectInternal3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6801BD0C-8C39-4001-A018-73E7C5D3080F}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GetApplicationInstanceCount(self) -> hints.Incomplete:
        ...

    def GetApplicationInstanceName(self, idx: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetActiveApplicationInstance(self) -> hints.Incomplete:
        ...

    def SetActiveApplicationInstance(self, Name: hints.Incomplete) -> hints.Hresult:
        ...

class _ITcSmPlc2Object(_ITcSmTreeItem):
    """_ITcSmPlc2Object Dispatch Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{567FDA81-2BB5-4772-AADE-82A190AD4D92}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_Plc2Name(self) -> hints.Incomplete:
        ...
    Plc2Name = hints.normal_property(_get_Plc2Name)

    def _get_Plc2Kind(self) -> hints.Incomplete:
        ...
    Plc2Kind = hints.normal_property(_get_Plc2Kind)

    def _get_Plc2Id(self) -> hints.Incomplete:
        ...
    Plc2Id = hints.normal_property(_get_Plc2Id)

    def _get_Plc2Type(self) -> hints.Incomplete:
        ...
    Plc2Type = hints.normal_property(_get_Plc2Type)

    def _get_Plc2Path(self) -> hints.Incomplete:
        ...
    Plc2Path = hints.normal_property(_get_Plc2Path)

    def _get_Plc2Compile(self) -> hints.Incomplete:
        ...

    def _set_Plc2Compile(self, pCompile: hints.Incomplete) -> hints.Hresult:
        ...
    Plc2Compile = hints.normal_property(_get_Plc2Compile, _set_Plc2Compile)

class TCID_SmNcConfiguration(CoClass):
    """SmNcConfiguration TCID"""
    _reg_clsid_ = GUID('{46422164-2AD8-4DB1-8A16-CEA24466A25D}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcJsonCommand(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Json request/repy interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{343DE66D-7DD1-4350-8C24-621C613F0476}')
    _idlflags_ = ['oleautomation']

    def JsonReq(self, session: hints.Incomplete, jReq: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonExecute(self) -> hints.Hresult:
        ...

    def JsonRegisterNoteHandler(self, ipNote: hints.Incomplete) -> hints.Hresult:
        ...

class ITcJsonNotification(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Json notification interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{02BD10B6-2A61-46AE-A8EB-85DC0134A3B6}')
    _idlflags_ = ['oleautomation']

    def JsonNote(self, jNote: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonRes(self, session: hints.Incomplete, jRes: hints.Incomplete) -> hints.Hresult:
        ...

    def JsonSignal(self) -> hints.Hresult:
        ...

class TCID_SmIoDevices(CoClass):
    """SmIoDevices TCID"""
    _reg_clsid_ = GUID('{46422165-2AD8-4DB1-8A16-CEA24466A25D}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcPlcTaskReference(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Plc TaskReference interface."""
    _case_insensitive_ = True
    _iid_ = GUID('{D12A11CA-5E57-4F2C-82C6-21EFB8FCB282}')
    _idlflags_ = ['oleautomation']

    def _get_LinkedTask(self) -> hints.Incomplete:
        ...

    def _set_LinkedTask(self, pbstrItemPath: hints.Incomplete) -> hints.Hresult:
        ...
    LinkedTask = hints.normal_property(_get_LinkedTask, _set_LinkedTask)

class ITcProjectNodeAO(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcProjectNodeAO Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{CCD4138C-3D50-498A-B2DC-C856A700A908}')
    _idlflags_ = ['hidden', 'oleautomation']

    def TreeItemDeleted(self, pItem: hints.Incomplete) -> hints.Hresult:
        ...

class CATID_SmExtension(CoClass):
    """SmExtension CATID"""
    _reg_clsid_ = GUID('{30310000-A0DB-4D87-BD82-3941414419EF}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcSmDriveExtension(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmDriveExtension Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6365CBB8-2A47-4602-A886-AA7196962CF9}')
    _idlflags_ = ['oleautomation']

    def OnLinkedToNc(self, nChannel: hints.Incomplete) -> hints.Hresult:
        ...

class ITcInternalGasServer(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcInternalGasServer Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{04699A2B-1409-4C32-BB26-1378CB3A156E}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GasMainStart(self) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def GasMainStop(self) -> hints.Hresult:
        ...

    def GasAddSmProject(self, ipSysMan: hints.Incomplete) -> hints.Incomplete:
        ...

    def GasCloseSmProject(self, projectId: hints.Incomplete) -> hints.Hresult:
        ...

    def GasMainIsStarted(self) -> hints.Incomplete:
        ...

    def GasGetWebsocketPort(self) -> hints.Incomplete:
        ...

class ITcInternalGasServer2(ITcInternalGasServer):
    """ITcInternalGasServer2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{6662C569-68BC-44B2-B989-3E2494DCD6AB}')
    _idlflags_ = ['hidden', 'oleautomation']

    def GasCreateJsonCommandSession(self) -> 'ITcJsonCommand':
        ...

    def GasCloseJsonCommandSession(self, ipCmd: hints.Incomplete) -> hints.Hresult:
        ...

class TcSysManagerDll(CoClass):
    """TcSysManagerDll Class"""
    _reg_clsid_ = GUID('{E919E912-1C89-4A58-8D1B-DE0468AE365E}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class GUID_SmOptionPage(CoClass):
    """SmOptionPage GUID"""
    _reg_clsid_ = GUID('{4AE51E32-9529-47D1-A2F6-B9B7FC431F28}')
    _idlflags_ = []
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class _ITcPlcLibrary(_ITcPlcLibRef):
    """Plc Library reference dispatch interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E3C59A76-EA7A-4E62-9330-F0F3AEC3EE36}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_LibraryName(self) -> hints.Incomplete:
        ...
    LibraryName = hints.normal_property(_get_LibraryName)

    def _get_Version(self) -> hints.Incomplete:
        ...
    Version = hints.normal_property(_get_Version)

    def _get_Distributor(self) -> hints.Incomplete:
        ...
    Distributor = hints.normal_property(_get_Distributor)

    def _get_DisplayName(self) -> hints.Incomplete:
        ...
    DisplayName = hints.normal_property(_get_DisplayName)

class TcTreeItemCollection(CoClass):
    """TcTreeItemCollection"""
    _reg_clsid_ = GUID('{FC45E48D-F0B6-4662-BBA9-4B1811F8E55C}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcNestedProjectItems(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcNestedProjectItems Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B3FAA95C-852C-4325-8023-443E79150911}')
    _idlflags_ = ['hidden', 'oleautomation']

    def EnumerateProjectItems(self, tcnpit: hints.Incomplete, enumFlags: hints.Incomplete) -> 'ITcPlcFiles':
        ...

    def ApplyToProjectItems(self, tcnpit: hints.Incomplete, itemAction: hints.Incomplete) -> hints.Hresult:
        ...

class ITcTypeInstance10(ITcTypeInstance9):
    """ITcTypeInstance10 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{3877B8F2-D61F-41F6-BCD5-ED9354262B0C}')
    _idlflags_ = ['dual', 'oleautomation']

    def GetIecDeclaration(self, bUseNamespaceForMembers: hints.Incomplete) -> hints.Incomplete:
        ...

    def _get_FullName(self) -> hints.Incomplete:
        ...
    FullName = hints.normal_property(_get_FullName)

    def _get_Namespace(self) -> hints.Incomplete:
        ...
    Namespace = hints.normal_property(_get_Namespace)

class ITcLibraryManager(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcLibraryManager Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{53C5C378-1114-47CD-9417-2BAD317A603B}')
    _idlflags_ = ['oleautomation']

    def GetLibraryIecDeclaration(self, bstrLibraryId: hints.Incomplete, bTryToLoad: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcSmPlc2Object(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSysManager10 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C7126CE1-614A-48AC-959B-BCA3582997EB}')
    _idlflags_ = ['oleautomation']

    def _get_Plc2Name(self) -> hints.Incomplete:
        ...
    Plc2Name = hints.normal_property(_get_Plc2Name)

    def _get_Plc2Kind(self) -> hints.Incomplete:
        ...
    Plc2Kind = hints.normal_property(_get_Plc2Kind)

    def _get_Plc2Id(self) -> hints.Incomplete:
        ...
    Plc2Id = hints.normal_property(_get_Plc2Id)

    def _get_Plc2Type(self) -> hints.Incomplete:
        ...
    Plc2Type = hints.normal_property(_get_Plc2Type)

    def _get_Plc2Path(self) -> hints.Incomplete:
        ...
    Plc2Path = hints.normal_property(_get_Plc2Path)

    def _get_Plc2Compile(self) -> hints.Incomplete:
        ...

    def _set_Plc2Compile(self, pCompile: hints.Incomplete) -> hints.Hresult:
        ...
    Plc2Compile = hints.normal_property(_get_Plc2Compile, _set_Plc2Compile)

class ITcModuleOnlineMode(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcModuleOnlineMode Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{792125C8-3689-4184-BFBE-79004BDA659F}')
    _idlflags_ = ['oleautomation']

    def _get_OnlineMode(self) -> hints.Incomplete:
        ...

    def _set_OnlineMode(self, pOnlineMode: hints.Incomplete) -> hints.Hresult:
        ...
    OnlineMode = hints.normal_property(_get_OnlineMode, _set_OnlineMode)

    def TcGetObjPara(self, oid: hints.Incomplete, pid: hints.Incomplete, pnData: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete]:
        ...

    def TcSetObjPara(self, oid: hints.Incomplete, pid: hints.Incomplete, nData: hints.Incomplete, data: hints.Incomplete) -> hints.Hresult:
        ...

class ITcVariable(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcVariable Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{449F759C-023A-474F-805D-9E9F5763B710}')
    _idlflags_ = ['oleautomation']

    def _get_LinkCount(self) -> hints.Incomplete:
        ...
    LinkCount = hints.normal_property(_get_LinkCount)

    def GetPathOfLinkedVariable(self, index: hints.Incomplete) -> hints.Incomplete:
        ...

    def GetLinkedVariable(self, index: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

    def GetOwnerByType(self, Type: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

class _ITcPlcPlaceholderRef(_ITcPlcLibRef):
    """Plc Placeholder reference interface."""
    _case_insensitive_ = True
    _iid_ = GUID('{FB4D4C83-00CF-4C59-8B45-870AC3DB023B}')
    _idlflags_ = ['dual', 'oleautomation']

    def _get_PlaceholderName(self) -> hints.Incomplete:
        ...
    PlaceholderName = hints.normal_property(_get_PlaceholderName)

    def _get_EffectiveResolution(self) -> 'ITcPlcLibrary':
        ...
    EffectiveResolution = hints.normal_property(_get_EffectiveResolution)

    def _get_DefaultResolution(self) -> 'ITcPlcLibrary':
        ...
    DefaultResolution = hints.normal_property(_get_DefaultResolution)

class _ITcPlcImplementation(_ITcSmTreeItem):
    """Dispatch only implementation for ITcPlcImplementation derived objects"""
    _case_insensitive_ = True
    _iid_ = GUID('{50732052-CD7B-49C5-9078-49C2A990537C}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_ImplementationText(self) -> hints.Incomplete:
        ...

    def _set_ImplementationText(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationText = hints.normal_property(_get_ImplementationText, _set_ImplementationText)

    def _get_ImplementationXml(self) -> hints.Incomplete:
        ...

    def _set_ImplementationXml(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationXml = hints.normal_property(_get_ImplementationXml, _set_ImplementationXml)

    def _get_Language(self) -> hints.Incomplete:
        ...

    def _set_Language(self, peLanguage: hints.Incomplete) -> hints.Hresult:
        ...
    Language = hints.normal_property(_get_Language, _set_Language)

class ITcSmExtension3(ITcSmExtension2):
    """ITcSmExtension3 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C059FEE1-0CFF-4A88-BFD9-0D949EA47A3A}')
    _idlflags_ = ['dual', 'oleautomation']

    def Init2(self, ipItem: hints.Incomplete, nType: hints.Incomplete, vInfo: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcProjectRoot(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcProjectRoot Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{E622F975-F90F-4BA3-A484-571BD1B7298C}')
    _idlflags_ = []

    def _get_NestedProject(self) -> 'ITcSmTreeItem':
        ...
    NestedProject = hints.normal_property(_get_NestedProject)

class ITcNestedProjectFactory(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcNestedProjectFactory Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C6648B5B-FF60-48DE-8BC5-AFAED4D4AEEF}')
    _idlflags_ = ['hidden', 'oleautomation']

    def SetParentHierarchy(self, ipHier: hints.Incomplete, idNestedNode: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcPlaceholderRef2(ITcPlcPlaceholderRef):
    """Plc Placeholder reference interface."""
    _case_insensitive_ = True
    _iid_ = GUID('{3C674BB2-70EC-4A52-A858-94B082C01501}')
    _idlflags_ = ['oleautomation']

    def _get_DefaultResolution(self) -> 'ITcPlcLibrary':
        ...
    DefaultResolution = hints.normal_property(_get_DefaultResolution)

class ITcPlc2ProjectInternal(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcPlc2ProjectInternal Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{EE32717C-AF34-400A-8CFE-D7FE7E42B2FE}')
    _idlflags_ = ['hidden', 'oleautomation']

    def _get_AdsPort(self) -> hints.Incomplete:
        ...
    AdsPort = hints.normal_property(_get_AdsPort)

class ITcNestedProjectAO(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcNestedProjectAO Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{F5FB3AF1-89FD-419F-AD42-483ABC19D5C5}')
    _idlflags_ = ['hidden', 'oleautomation']

    def LookupNestedTreeItem(self, bstrItem: hints.Incomplete) -> 'ITcSmTreeItem':
        ...

class ITcPlcPou(ITcXmlDocument):
    """PLC Pou Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{38549D6A-11CE-479D-B0AA-28129D0B6C31}')
    _idlflags_ = ['oleautomation']

    def _get_ReturnType(self) -> hints.Incomplete:
        ...

    def _set_ReturnType(self, pbstrType: hints.Incomplete) -> hints.Hresult:
        ...
    ReturnType = hints.normal_property(_get_ReturnType, _set_ReturnType)

class ITcLibraryManager2(ITcLibraryManager):
    """ITcLibraryManager2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{2B551621-37F3-4C70-A78E-27AA7C29F19C}')
    _idlflags_ = ['oleautomation']

    def GetLibraryIecDeclarationEx(self, bstrLibraryId: hints.Incomplete, bTryToLoad: hints.Incomplete=..., bUseNamespaceForMembers: hints.Incomplete=...) -> hints.Incomplete:
        ...

class ITcPlcOpenImportExport2(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """PlcOpen Import / Export interface 2"""
    _case_insensitive_ = True
    _iid_ = GUID('{074B455D-9BCD-4544-99FC-3DFC6B6D7EB0}')
    _idlflags_ = ['oleautomation']

    def PlcOpenExport2(self, bstrFile: hints.Incomplete, bstrSelection: hints.Incomplete, bSubTree: hints.Incomplete) -> hints.Hresult:
        ...

class _ITcPlcIECProject2(_ITcPlcIECProject):
    """Dispatch only implementation for PLC IEC Nested Projects"""
    _case_insensitive_ = True
    _iid_ = GUID('{83B1578D-4CC0-46DE-B358-C95ADA40B8AF}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def SaveAsLibrary2(self, bstrLibraryPath: hints.Incomplete, bEncrypt: hints.Incomplete=..., binstall: hints.Incomplete=...) -> hints.Hresult:
        ...

class ITcVariable2(ITcVariable):
    """ITcVariable2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{B5E607FF-7807-4BEB-8453-986027DD2684}')
    _idlflags_ = ['oleautomation']

    def OpenLinkToDialog(self, bstrCaption: hints.Incomplete=...) -> hints.Hresult:
        ...

    def AddLinkToVariable(self, bstrPath: hints.Incomplete, offs: hints.Incomplete=..., offsVar: hints.Incomplete=..., size: hints.Incomplete=...) -> hints.Hresult:
        ...

    def GetLinkedVariableOffsSize(self, index: hints.Incomplete) -> tuple[hints.Incomplete, hints.Incomplete, hints.Incomplete, 'ITcSmTreeItem']:
        ...

class ITcSmTreeItem10(ITcSmTreeItem9):
    """ITcSysManager11 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{16638E0C-C506-4F9E-A18F-4A9297639267}')
    _idlflags_ = ['oleautomation']

    def _get_PvSimulation(self) -> hints.Incomplete:
        ...

    def _set_PvSimulation(self, pPvSimulation: hints.Incomplete) -> hints.Hresult:
        ...
    PvSimulation = hints.normal_property(_get_PvSimulation, _set_PvSimulation)

class ITcProjectArchive(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcProjectArchive Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{2457A4C8-1CF6-4C0E-A880-A36E63BDEE7B}')
    _idlflags_ = ['oleautomation']

    def AddFilesToArchive(self, bstrArchivePath: hints.Incomplete, bstrRootFolder: hints.Incomplete, ulFlags: hints.Incomplete) -> hints.Hresult:
        ...

class ITcSmExtensionRegistrar(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSmExtensionRegistrar Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{7FF24134-AC9A-4916-A54E-1929C31250D3}')
    _idlflags_ = ['oleautomation']

    def RegisterInterface(self, riid: hints.Incomplete, pProvider: hints.Incomplete) -> hints.Hresult:
        ...

    def UnregisterInterface(self, riid: hints.Incomplete) -> hints.Hresult:
        ...

    def RegisterInterfaceFromExtension(self, riid: hints.Incomplete) -> hints.Hresult:
        ...

class ITcTaskModule2(ITcTaskModule):
    """ITcTaskModule2 Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{C4BB7AD5-5D05-462E-96EE-B2BFCA1D3366}')
    _idlflags_ = ['oleautomation']

    def Advise(self, pEventHandlerInterface: hints.Incomplete) -> hints.Incomplete:
        ...

    def Unadvise(self, cookie: hints.Incomplete) -> hints.Hresult:
        ...

class ITcPlcDeclaration(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Interface Declarations of POUs and Variable Worksheets"""
    _case_insensitive_ = True
    _iid_ = GUID('{E937E819-2185-420D-91C0-3D8136FCC517}')
    _idlflags_ = ['oleautomation']

    def _get_DeclarationText(self) -> hints.Incomplete:
        ...

    def _set_DeclarationText(self, pbstrDeclaration: hints.Incomplete) -> hints.Hresult:
        ...
    DeclarationText = hints.normal_property(_get_DeclarationText, _set_DeclarationText)

class _ITcPlcTaskReference(_ITcSmTreeItem):
    """Plc Task Item dispatch implementation."""
    _case_insensitive_ = True
    _iid_ = GUID('{86B24C81-63C1-4E7D-BBF9-C2D7DBEE56C5}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def _get_LinkedTask(self) -> hints.Incomplete:
        ...

    def _set_LinkedTask(self, pbstrItemPath: hints.Incomplete) -> hints.Hresult:
        ...
    LinkedTask = hints.normal_property(_get_LinkedTask, _set_LinkedTask)

class ITcPlcImplementation(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """Implementation code access of PLC Code objects."""
    _case_insensitive_ = True
    _iid_ = GUID('{1E70BCEE-A064-4A22-A408-9EA73954AF16}')
    _idlflags_ = ['oleautomation']

    def _get_ImplementationText(self) -> hints.Incomplete:
        ...

    def _set_ImplementationText(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationText = hints.normal_property(_get_ImplementationText, _set_ImplementationText)

    def _get_ImplementationXml(self) -> hints.Incomplete:
        ...

    def _set_ImplementationXml(self, pbstrImplementation: hints.Incomplete) -> hints.Hresult:
        ...
    ImplementationXml = hints.normal_property(_get_ImplementationXml, _set_ImplementationXml)

    def _get_Language(self) -> hints.Incomplete:
        ...

    def _set_Language(self, peLanguage: hints.Incomplete) -> hints.Hresult:
        ...
    Language = hints.normal_property(_get_Language, _set_Language)

class _ITcPlcLibraryManager(_ITcSmTreeItem):
    """Dispatch only implementation of the LibraryManager (References) Node!"""
    _case_insensitive_ = True
    _iid_ = GUID('{C051C036-D214-4AB7-892F-C48205965BFA}')
    _idlflags_ = ['hidden', 'dual', 'oleautomation']

    def AddLibrary(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def RemoveReference(self, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrCompany: hints.Incomplete=...) -> hints.Hresult:
        ...

    def _get_References(self) -> 'ITcPlcReferences':
        ...
    References = hints.normal_property(_get_References)

    def InsertRepository(self, bstrName: hints.Incomplete, rootFolder: hints.Incomplete, iIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def RemoveRepository(self, bstrName: hints.Incomplete) -> hints.Hresult:
        ...

    def MoveRepository(self, bstrRepositoryName: hints.Incomplete, iNewIndex: hints.Incomplete) -> hints.Hresult:
        ...

    def _get_Repositories(self) -> 'ITcPlcLibRepositories':
        ...
    Repositories = hints.normal_property(_get_Repositories)

    def InstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibPath: hints.Incomplete, bOverwrite: hints.Incomplete) -> hints.Hresult:
        ...

    def UninstallLibrary(self, bstrRepositoryName: hints.Incomplete, bstrLibraryName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ScanLibraries(self) -> 'ITcPlcReferences':
        ...

    def AddPlaceholder(self, bstrPlaceholderName: hints.Incomplete, bstrDefaultLibName: hints.Incomplete=..., bstrDefaultVersion: hints.Incomplete=..., bstrDefaultDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def SetEffectiveResolution(self, bstrPlaceholderName: hints.Incomplete, bstrLibName: hints.Incomplete, bstrVersion: hints.Incomplete=..., bstrDistributor: hints.Incomplete=...) -> hints.Hresult:
        ...

    def FreezePlaceholder(self, bstrPlaceholderName: hints.Incomplete=...) -> hints.Hresult:
        ...

    def ProduceLibrarySignatures(self, pLibRef: hints.Incomplete) -> hints.Incomplete:
        ...

    def ProduceAllLibrarySignatures(self) -> hints.Incomplete:
        ...

class ITcSysManagerRM(ITcRemoteManager):
    _case_insensitive_ = True
    _iid_ = GUID('{ACC64194-84D7-4676-92C0-FBFF36B0031D}')
    _idlflags_ = ['dual', 'nonextensible', 'oleautomation']

    def CreateSysManager(self, riid: hints.Incomplete, bstrVersion: hints.Incomplete=...) -> hints.Incomplete:
        ...

    def CreateSysManager15(self, bstrVersion: hints.Incomplete=...) -> 'ITcSysManager15':
        ...

class TcSysManager(CoClass):
    """TcSysManager Class"""
    _reg_clsid_ = GUID('{FD1299C0-86B4-4639-86A1-933301623740}')
    _idlflags_ = ['hidden', 'noncreatable']
    _typelib_path_ = typelib_path
    _reg_typelib_ = ('{3C49D6C3-93DC-11D0-B162-00A0248C244B}', 3, 4)

class ITcSysManagerFileFolder(_00020430_0000_0000_C000_000000000046_0_2_0.IUnknown):
    """ITcSysManagerFileFolder Interface"""
    _case_insensitive_ = True
    _iid_ = GUID('{907483A0-9CC5-441E-BBA7-028A16388BF1}')
    _idlflags_ = ['oleautomation']

    def GetSpecialFolderOrFilePath(self, idFileFolder: hints.Incomplete, vInfo: hints.Incomplete=...) -> hints.Incomplete:
        ...
__all__ = ['TSM_BOX_TYPE_AX2000_B750', 'PLC_OPSTATE_FORCEACTIVE', 'ITcSysManager8', 'TREEITEMTYPE_PLCACTION', 'TREEITEMTYPE_PLCVISOBJ', 'DISPID_PROPS_SAVEOWNFILE', 'TSM_BOX_TYPE_M3000', 'TSM_BOX_TYPE_FC310X_SLAVE', 'ITcBicDevice', 'TSM_BOX_TYPE_CANDRIVE', 'TREEITEMTYPE_PLCGVL', 'TcEncryptionType_MAX', 'TSM_BOX_TYPE_BC8100', 'TSM_DEV_TYPE_EL6731', 'TSM_BOX_TYPE_PBDP_GSD', 'ITcUserManagement', 'PLC_RESET_TYPE_Cold', 'TSM_DEV_TYPE_FC5100MON', 'TREEITEMTYPE_PLCDUTUNION', 'TREEITEMTYPE_NCINTERPRETER', 'TREEITEMTYPE_RTSCONFIG', 'IECLANGUAGE_UMLCD', 'TSM_BOX_TYPE_BK3150', 'TSM_BOX_TYPE_CP2020', 'TSM_BOX_TYPE_CP9040', 'TSM_BOX_TYPE_EL6752SLV', 'TREEITEMTYPE_USERMNG', 'PLC_OPSTATE_STOREBOOTPROJECTONLY', 'TREEITEMTYPE_NVPUBLISHERVAR', 'TSM_E_MISMATCHINGITEMS', 'TREEITEMTYPES', 'PLCIMPORTOPTIONS_REPLACE', 'TREEITEMTYPE_LICENSE_DEVICE', 'ITcTypeInstance10', 'TREEITEMTYPE_NC3OBJS', 'TREEITEMTYPE_FLBMODULE', 'PLC_RESET_TYPE_Origin', 'TREEITEMTYPE_CAMGROUP', 'TREEITEMTYPE_PLCTRENDOBJECT', 'SMET_VIEW', 'TSM_BOX_TYPE_BK9500', 'TSM_BOX_TYPE_BK4000', 'SMET_APP', 'TCMB_IDNO', 'TREEITEMTYPE_NCCONTROLLER', 'TREEITEMTYPE_PNIOAPI', 'TREEITEMTYPE_MEAS_SCOPE', 'TSM_BOX_TYPE_TCPBMCSLAVE4', 'TREEITEMTYPE_CCATSLOT', 'TCNPIE_PROJECT_RELATIVE_PATH', 'TSM_DEV_TYPE_SERCANSPCI', 'DISPID_PROPS_NAME', 'ARCHIVE_SELECTIONMODE_ALL', 'TCMB_IDABORT', 'TREEITEMTYPE_PLCPROJECTINFO', 'TSM_BOX_TYPE_TSMBOX_510', 'TSM_BOX_TYPE_EL6021', 'TSM_DEV_TYPE_IBSSCITPCI', 'TSM_BOX_TYPE_IPXB51', 'TREEITEMTYPE_PLCTRENDMANAGER', 'RTIMESTATUS', 'TREEITEMTYPE_MAPGRP', 'TSM_BOX_TYPE_BC9120', 'ITcLibraryManager2', 'TSM_DEV_TYPE_COMPB', 'PLC_OPSTATE_EXIT', 'TcUserManagement', 'TCID_SmRTimeConfiguration', 'ITcEtherCATSlave', 'TSM_BOX_TYPE_EL6731', 'TSM_BOX_TYPE_EL6752', 'TSM_BOX_TYPE_ILXC81', 'ITcVariable', 'TREEITEMTYPE_SAF_SDS_FILE', 'TSM_DEV_TYPE_CIF30DNM', 'PLC_APPSTATE_STOP', 'TC_NESTED_PROJECT_ITEM_ACTION', 'TREEITEMTYPE_MEAS_SCOPECHANNEL', 'TSM_BOX_TYPE_EL6720', 'COMPARE_MODE_ENABLED', '_ITcPlcPlaceholderRef', 'TSM_BOX_TYPE_BK2010', 'TCNPIT_ACTIVE_SECURITY', 'TREEITEMTYPE_PLCPROP', 'TREEITEMTYPE_PLCTEXTLISTENUMERATION', 'ITcTaskModuleEventHandler', 'TSM_DEV_TYPE_BC5150', 'TC_OBJ_PROTECTION_VIEW', 'TREEITEMTYPE_PLCTRANSITION', 'ITcSysManager11', 'IECLANGUAGE_SFC', 'TREEITEMTYPE_NCTABLEGRP', 'ENVCAT_SHELL', 'ITcPlcProject2', 'TREEITEMTYPE_NCCHANNEL', 'ITcPlc2ProjectInternal', 'ITcPlcVarDeclaration', 'TSM_BOX_TYPE_TCPBMCSLAVE8', 'ITcPlcLibrary', 'TREEITEMTYPE_FILENAME', 'TREEITEMTYPE_CPPCONFIG', 'TREEITEMTYPE_SAF_SYSTEMCONFIG', 'TSM_E_INVALIDITEMTYPE', 'ITcDocTopicCollection', 'PLC_LOGIN_FLAGS_FORCEDOWNLOAD', 'TSM_DEV_TYPE_EL6751SLV', 'TSM_DEV_TYPE_EL6751', 'TCNPIA_ENABLE_USERDB', 'TSM_BOX_TYPE_ILXB4', 'TSM_BOX_TYPE_BK5151', 'TSM_BOX_TYPE_CX1500_B510', 'TREEITEMTYPE_NC3CONTEXT', 'ITcTypeSystem2', 'TSM_BOX_TYPE_BC9020', 'ITcSmTreeItem2', 'PLC_VARDECL_SCOPE', 'ITcSysManager14', 'TCMB_ABORTRETRYIGNORE', 'ITcSysManager9', 'TSM_DEV_TYPE_PROFINETIODEVICE', 'ITcSmEventHandler2', 'TSM_DEV_TYPE_CX1500_B520', 'ITcSysManager10', 'PLC_OPSTATE_PROGRAMLOADED', 'TSM_BOX_TYPE_IBS_GENERIC', 'TSM_DEV_TYPE_IBSSCRIRTLKPCI', 'TSM_BOX_TYPE_BK9520', 'TCMB_IDIGNORE', 'TREEITEMTYPE_NCTABLESLAVE', 'ITcSmCommands2', 'TSM_DEV_TYPE_CIF60IBM', 'TREEITEMTYPE_UNKNOWN', 'TSM_BOX_TYPE_BK5220', 'ITcPlcIECProject2', 'TSM_BOX_TYPE_NV_PUBDATA', 'TSM_BOX_TYPE_CPX8XX', 'TSM_BOX_TYPE_BC3100', 'TSM_DEV_TYPE_EL6752', 'TREEITEMTYPE_PLCPROPGET', 'ITcSmPlc2Object', 'TSM_BOX_TYPE_BK8010', 'TSM_BOX_TYPE_PNIODEVICEINTF', 'TSM_BOX_TYPE_EK1000', 'ITcTypeAdsOnline', 'TREEITEMTYPE_EIPMASTEREXPLMSG', 'TSM_BOX_TYPE_BK7500', 'TSM_BOX_TYPE_BK9100', 'ITcConfigManager', 'TREEITEMTYPE_MODULECFGEDIT', 'TSM_BOX_TYPE_TSMBOX_200', 'TSM_DEV_TYPE_CP5613', '_ITcProjectRoot', 'DISPID_PROPS_PVDISABLE', 'TcSmCommands', 'DISPID_PROPS_PLC2_KIND', 'TSM_DEV_TYPE_CX1500_M520', 'TSM_DEV_TYPE_BKHFCP6608', 'TSM_DEV_TYPE_CX9000_BK', 'TSM_DEV_TYPE_BC9020', 'PLCIMPORTOPTIONS_RENAME', 'TSM_BOX_TYPE_BK8110', 'TSM_E_XMLERROR', 'TSM_DEV_TYPE_CIF30IBS', 'TCSMEXTENSION_TYPE_NONE', 'TREEITEMTYPE_PLCGVLPARAMLIST', 'TSM_BOX_TYPE_BK3020', 'TREEITEMTYPE_PLCITFPROP', 'ITcPlcLibRepositories', 'TSM_DEV_TYPE_CIF104DP', 'TSM_BOX_TYPE_EL6751SLV', 'TREEITEMTYPE_PLCRECIPEDEFINITION', 'TCMB_YESNO', 'ITcNestedProjectAO', 'CATID_SmExtension', 'ITcModuleInstance2', 'TSM_BOX_TYPE_M2400', 'TSM_BOX_TYPE_IPXB80', 'TSM_BOX_TYPE_TCCANSLAVE', 'TREEITEMTYPE_PLCITFPROPGET', 'ITcExternalSecurityInfo2', 'PLC_OPSTATE_FLOWACTIVE', 'TSM_BOX_TYPE_M2510', 'PV_SELECTED', 'ITcPlcLibraryManager3', 'TSM_BOX_TYPE_FLB_FRAME', 'ITcSysManager18', 'TSM_BOX_TYPE_BX9000', 'TREEITEMTYPE_ANALYTICSSTREAM', 'DISABLED_STATE', 'ITcModuleManager2', 'ITcEnumTaskModules', '_ITcPlcProject', 'TREEITEMTYPE_PLCIMAGEPOOL', 'TSM_DEV_TYPE_CX1500_M750', 'TSM_BOX_TYPE_ILXC4', 'TSM_DEV_TYPE_ETHERNETPNMPROT', 'TSM_BOX_TYPE_AX2000_B510', 'ITcTypeInstance6', 'ENVCAT_ALL', 'ITcSmTreeItem8', 'TCMB_OK', 'TREEITEMTYPE_EIPCONNECTION', 'TSM_BOX_TYPE_PNIODEVICE', 'PLC_OPSTATE_RUNAFTERDOWNLOAD', 'TC_OBJ_PROTECTION_DELETE', 'DISPID_PROPS_PVSPARAMETER', 'ENVIRONMENT_CONTEXT', 'TREEITEMTYPE_PLCTMCDESCRIPTION', 'DATATYPE_CHANGES', 'TSM_DEV_TYPE_BC9050', 'ITcSmExtensionPP', 'TREEITEMTYPE_UDPIPRECEIVEDATA', 'TSM_DEV_TYPE_C104PDNM', 'TSM_BOX_TYPE_ILXB81', 'TSM_BOX_TYPE_PNIOILB903', 'TREEITEMTYPE_PLCTEXTLIST', 'TREEITEMTYPE_NCTABLE', 'ITcSmExtensionPP3', 'ITcSmTreeItem', 'ITcPlcLibraryManager2', 'TSM_BOX_TYPE_BK9510', 'TSM_BOX_TYPE_BK3XXX', 'ITcSmTreeItem10', 'ITcSysManager6', 'TCNPIE_NONE', 'TcConfigManager', 'ITcGasJsonCommand', 'TCMB_OKCANCEL', '__MIDL___MIDL_itf_TCatSysManager_0000_0166_0002', 'TSM_DEV_TYPE_CX1500_M310', 'TSM_BOX_TYPE_FC510XSLV', 'TSM_DEV_TYPE_FC3100SLV', 'ITcSysManager15', 'TREEITEMTYPE_CAMTOOL', 'TC_NESTED_PROJECT_ITEM_TYPE', 'TSM_DEV_TYPE_BC3150', 'TSM_BOX_TYPE_ILXB51', 'TSM_BOX_TYPE_LC5200', 'TREEITEMTYPE_NCAXIS', 'TREEITEMTYPE_PLCUMLCLASSDIAGRAM', 'TREEITEMTYPE_NCAXISES', 'ITcSmEventHandler', 'TSM_DEV_TYPE_EL6752SLV', 'TSM_DEV_TYPE_CIF30IBM', 'TSM_DEV_TYPE_CX1500_B510', 'TREEITEMTYPE_VISIONJOBPOOL', 'ITcSysManagerRM', 'ITcSysManager2', '_ITcPlcDeclDoc', 'TREEITEMTYPE_ADDTASKS', 'TCSMEXTENSION_TYPE_NOCAT', 'DISPID_PROPS_PVSIMULATION', 'TREEITEMTYPE_ISGDEF', 'ITcRemoteManager', 'ITcSysManagerFileFolder', 'DISPID_PROPS_DISABLED', 'ITcPlcArchiveSettings', 'ITcTypeInstance5', '_ITcSmTreeItem', 'None_', 'TCMB_ICONINFORMATION', 'TREEITEMTYPE_EXTFILE', 'TSM_BOX_TYPE_BC5150', '__MIDL___MIDL_itf_TCatSysManager_0000_0153_0002', 'TSM_BOX_TYPE_ILXC3', 'ITcLicenseManager', 'TREEITEMTYPE_EIPMASTERPRODUCERCONN', 'TCSYSMANAGERBOXTYPES', 'TCID_SmIoConfiguration', 'TSM_DEV_TYPE_ETHERCATPROT', 'DISPID_PROPS_PVLINK', 'PLC_LOGIN_FLAGS_FORCEGENERATECODE', 'TSM_BOX_TYPE_LC5100', 'TSM_BOX_TYPE_BC9100', 'TREEITEMTYPE_MEAS_SCOPECHART', 'TSM_DEV_TYPE_ETHERNETNVPROT', 'ITcSmExtensionOwner2', 'TSM_DEV_TYPE_FCXXXX', 'TSM_BOX_TYPE_BC3XXX', 'PLCACCESS_PUBLIC', 'RTS_FreeRunMode', 'ITcEnvironment', 'RTS_Exception', 'TREEITEMTYPE_CAMENCODER', 'TREEITEMTYPE_SPLCCONFIG', 'TSM_BOX_TYPE_EK1100', 'PV_ALL', 'TCMB_YESNOCANCEL', 'TCMB_ICONSTOP', 'TREEITEMTYPE_GSDMOD', 'TREEITEMTYPE_ANALYTICSSTREAMCONTEXT', 'TREEITEMTYPE_PLC2_PROJECTOBJS', 'TSM_DEV_TYPE_C104PCAN', 'TREEITEMTYPE_MQTTSUBSCRIBERSYM', 'ITcPlcOpenImportExport2', 'ITcTaskModuleManager', 'ITcTaskModule', 'TREEITEMTYPE_PLCTASK', 'ITcPlcPlaceholderRef2', 'IECLANGUAGE_UMLAD', 'ITcSysManagerCompare', '__MIDL___MIDL_itf_TCatSysManager_0000_0154_0001', 'TSM_DEV_TYPE_BX9000', 'TSM_BOX_TYPE_BK5120', '_ITcPlcLibraryManager', 'TSM_BOX_TYPE_BC9120SLV', 'ITcSmDriveExtension', 'TSM_DEV_TYPE_BKHFCP9035', 'TSM_DEV_TYPE_ETHERNETPNSPROT', 'TSM_DEV_TYPE_C104PB', 'ITcModuleInstanceCollection', 'PLC_RESET_TYPE_None', 'TSM_BOX_TYPE_M3120_2', 'TSM_BOX_TYPE_ILXB2', 'TSM_BOX_TYPE_CX1500_B520', 'TSM_DEV_TYPE_FC5200MON', 'TSM_BOX_TYPE_IPXB11', 'ITcTypeInstance3', 'TREEITEMTYPE_PLC2_PROJECTLIB', 'TREEITEMTYPE_PLCEXTDATATYPE', 'PLCACCESS', 'ITcGasJsonNotification', 'TSM_DEV_TYPE_CX1100_BK', 'IECLANGUAGE_LD', 'TSM_DEV_TYPE_CX1500_M200', 'TREEITEMTYPE_NCDRIVE', 'TcSysManagerDll', 'ARCHIVE_SELECTIONMODE_TWINCATOBJECTS', 'TREEITEMTYPE_CNCPRJ', 'ITcLicenseManager2', 'EXTENSION_TYPE', 'TC_NESTED_PROJECT_ITEM_ENUMERATION_FLAGS', 'TSM_BOX_TYPE_TSMBOX_520', 'ITcSysManager13', 'IECLANGUAGE_FBD', 'TSM_BOX_TYPE_RAWUDPINTF', 'ITcLicenseDescCollection', 'RTS_Timeout', 'ITcSmExtensionPP4', 'ITcInternalGasServer2', 'TcEncryptionType_Volume', 'ITcPlcReferences', 'PLC_LOGIN_FLAGS_NONE', 'TSM_DEV_TYPE_DPRAM', 'TSM_BOX_TYPE_BK5200', 'TSM_DEV_TYPE_FC3100', 'TREEITEMTYPE_ISGVOLCOMP', 'TREEITEMTYPE_PLCTARGETVISU', 'TSM_BOX_TYPE_ILXC11', 'TSM_BOX_TYPE_BK7510', 'TSM_DEV_TYPE_ENETRTMP', 'TSM_BOX_TYPE_PNIOBK9103', 'ITcSecurityFactory', 'ITcSmTreeItem7', 'TSM_DEV_TYPE_CX1500_B310', 'TSM_BOX_TYPE_LC3100', 'ITcTypeInstance', 'TREEITEMTYPE_HIERARCHYNODE', 'ITcModuleOnlineMode', 'IECLANGUAGE_UMLSC', 'TREEITEMTYPE_ANALYTICSLOGGER', 'TC_OBJ_PROTECTION_ARCHILD', 'ITcInterfaceInstance', 'TSM_DEV_TYPE_AH2000MC', 'TREEITEMTYPE_EIPMASTERCONN', 'TSM_BOX_TYPE_ILXC9', 'DISPID_PROPS_PLC2_NAME', 'ITcDocTopic', 'PLC_APPSTATE', 'PLC_OPSTATE_STOREBOOTPROJECT', 'TSM_DEV_TYPE_BX_B520', 'TREEITEMTYPE_NC3DEF', '_ITcFlbBoxDef', 'TSM_DEV_TYPE_CIF50IBS', 'TSM_DEV_TYPE_BX_BK', 'ITcSysManager17', 'TREEITEMTYPE_VAR', 'TSM_BOX_TYPE_BK2000', 'ITcEnumModuleInstances', 'TSM_BOX_TYPE_PROG_CDL', '_ITcPlcTaskReference', 'ITcPlcPlaceholderRef', 'ENVCONTEXT_LOCAL', 'DTCG_DEL', '_RemotableHandle', 'ITcItemExport2', 'TREEITEMTYPE_CAMDEF', 'TREEITEMTYPE_PLCPOUFB', 'TSM_DEV_TYPE_C104DNM', 'TSM_BOX_TYPE_EL6731SLV', 'TSM_BOX_TYPE_EXXXXX', 'TSM_BOX_TYPE_EL6601', 'TREEITEMTYPE_PLC2CONFIG', 'ITcPlcProject', 'TSM_DEV_TYPE_C104CAN', 'TREEITEMTYPE_PNIOMOD', 'Var', 'DISPID_PROPS_PATHNAME', 'TC_OBJ_PROTECTION_MODIFY', 'TREEITEMTYPE_VISIONAPP', 'TSM_DEV_TYPE_BC8150', 'TSM_BOX_TYPE_BK3100', 'DISPID_PROPS_ENCRYPTFILE', 'TREEITEMTYPE_PLCWEBVISU', 'TREEITEMTYPE_PLCITF', 'TREEITEMTYPE_TMCDESCRIPTION', 'ITcTypeInstance2', 'TCNPIA_NONE', '_ITcTaskModule', 'ITcSysManager7', 'ITcInternalGasServer', 'ITcSmTreeItemExtension', 'TSM_BOX_TYPE_PBDP_DRIVE4', 'PLC_OPSTATE_RETAINMISMATCH', 'ITcSmExtensionOwner', 'TSM_BOX_TYPE_PNIO_DRIVE', 'TCMB_ICONWARNING', 'TREEITEMTYPE_TERM', 'ITcPlcIECProject6', 'TSM_DEV_TYPE_C1220', 'TREEITEMTYPE_LINEDEF', 'TREEITEMTYPE_PLCPOUPROG', 'ITcModuleInstance', 'TCID_SmPlcConfiguration', 'TSM_BOX_TYPE_CX1103', 'TSM_BOX_TYPE_SERCOSMASTERBOX', 'IECLANGUAGE_CFC', 'ITcEnumTypeGuid', '__MIDL_IWinTypes_0009', 'ITcPlcVarDeclObject', 'TCMB_IDYES', 'TREEITEMTYPE_IECLZS', 'GUID_SmOptionPage', 'DISPID_PROPS_PLC2_TYPE', 'ITcTaskModule2', 'DISPID_PROPS_PLC2_COMPILE', 'ARCHIVE_IMPORTMODE_ADDRENAME', 'ARCHIVE_IMPORTMODE_RENAME', 'ITcTypeInstance8', 'TSM_DEV_TYPE_C104IBM', 'TSM_DEV_TYPE_EL6720', 'TSM_DEV_TYPE_BX_B510', 'TSM_E_INVALIDVINFO', 'TREEITEMTYPE_VARGRP', 'TSM_BOX_TYPE_ILXC51', 'TSM_BOX_TYPE_EIPSLAVEINTF', 'TREEITEMTYPE_PLCRECIPEMANAGER', 'ITcPlcIECProject7', 'TSM_BOX_TYPE_BK3500', 'TSM_BOX_TYPE_PBDP_DRIVE8', 'TREEITEMTYPE_LICENSE', 'TREEITEMTYPE_MEAS_SCOPEREPORT', 'PLC_DOWNLOAD_TYPES', 'TSM_BOX_TYPE_FOXRK002', 'TSM_BOX_TYPE_AX2000_B310', 'ITcItemExport', 'ITcLibraryManager', 'ITcSmGasExtension', 'TSM_DEV_TYPE_SERCANSISA', 'TREEITEMTYPE_EIPMASTERCONSUMERCONN', 'TREEITEMTYPE_ISGAGROUP', 'TREEITEMTYPE_LZSGRP', 'TREEITEMTYPE_MQTTPUBLISHERSYM', 'ITcProjectRoot', 'TSM_BOX_TYPE_BC9000', 'TREEITEMTYPE_SAF_H_FILE', 'ARCHIVE_IMPORTMODE_ADDOVERWRITE', 'TSM_BOX_TYPE_PTPSLAVEINTF', 'TREEITEMTYPE_PLCITFPROPSET', 'TSM_DEV_TYPE_CP5412A2', 'TCPV_PARA_VALUES', '_ITcModuleInstance', 'TSM_DEV_TYPE_EL6731SLV', 'TCSYSMANAGERDEVICETYPES', 'ITcSysManager5', '_ITcPlcVarDecl', 'TSM_BOX_TYPE_IPXB81', 'TSM_BOX_TYPE_PNIOTCDEVICE', 'TSM_BOX_TYPE_CX1190', 'ITcProjectArchive', '_ITcPlcIECProject', 'TSM_BOX_TYPE_PBDP_DRIVE', 'TSM_BOX_TYPE_TCPBMCSLAVE7', 'IECLANGUAGE_ST', 'TREEITEMTYPE_PLCDUTSTRUCT', 'TSM_BOX_TYPE_EL6751', 'PLC_OPSTATE_DUMPCREATING', 'ITcSmCommands', 'ITcJsonNotification', '_ITcPlcLibRef', 'TREEITEMTYPE_SAF_DEPENDENTFILE', 'TREEITEMTYPE_PLCVISMAN', 'ITcSmEnumTreeItem', 'TSM_BOX_TYPE_IBS_SLAVEBOX', 'TSM_DEV_TYPE_BX_B310', 'ITcSmTreeItem4', 'TSM_DEV_TYPE_C1200', 'TSM_BOX_TYPE_BX5100', 'TSM_DEV_TYPE_SPC3', 'TSM_BOX_TYPE_BK5100', 'TREEITEMTYPE_RTSAPP', 'PLC_APPSTATE_NONE', 'TREEITEMTYPE_PLC2_PROJECT', 'DISPID_PROPS_ITEMTYPE', 'ITcPlcProjectInternal', 'PLCIMPORTOPTIONS_SKIP', 'TcRemoteManager', 'TREEITEMTYPE_SAF_GROUP', 'TSM_BOX_TYPE_PBDP_DRIVE2', 'TSM_DEV_TYPE_C104PPB', 'TSM_BOX_TYPE_TSMBOX_310', 'TREEITEMTYPE_PLCPROGREF', 'ITcTypeInstance4', 'DISPID_PROPS', 'ITcSmExtensionRegistrar', 'typelib_path', 'DISPID_PROPS_OPLEVEL', 'TSM_E_CORRUPTEDLINK', 'TSM_BOX_TYPE_BK3120', 'TREEITEMTYPE_SAF_ALIASDEV', 'TREEITEMTYPE_NCGROUP', 'TREEITEMTYPE_PLCPROPSET', 'ITcPlcIECProject4', 'TSM_BOX_TYPE_TCPBDPSLAVE', 'TREEITEMTYPE_ETHETNETPROTOCOL', 'ITcIecProjectInternal2', 'TSM_BOX_TYPE_BC8000', 'TREEITEMTYPE_MEAS_SCOPEAXIS', '_ITcPlcPou', 'ITcSysManager3', 'TSM_BOX_TYPE_BX2000', 'TREEITEMTYPE_ISGAXIS', 'COMPARE_MODE_DISABLED', 'ITcSysManager16', 'TSM_DEV_TYPE_COMIBS', 'PLC_OPSTATE_LOADBOOTPROJECT', 'ITcDocExport', 'TREEITEMTYPE_NC3GRPS', 'PLC_OPSTATE_NONE', 'TSM_DEV_TYPE_ETHERNET', 'TREEITEMTYPE_NC3TABS', 'TREEITEMTYPE_PNIOSUBMOD', 'TREEITEMTYPE_PLCITFMETH', 'TSM_BOX_TYPE_TCPBMCSLAVE6', 'TCNPIA_CLEAR_SECURITY', 'TREEITEMTYPE_CAM', 'TSM_BOX_TYPE_FSOESLAVE', 'TSM_DEV_TYPE_USB', 'PLCIMPORTOPTIONS', 'VARDECL_FLAGS_CONSTANT', 'TSM_BOX_TYPE_TCPBMCSLAVE5', 'TSM_BOX_TYPE_BC9050', 'TSM_BOX_TYPE_IPXB4', 'PLC_LOGIN_FLAGS', 'PLCIMPORTOPTIONS_NONE', '__MIDL___MIDL_itf_TCatSysManager_0000_0153_0001', 'TSM_BOX_TYPE_BK52XX', 'TCARCHIVE_IMPORTMODE', 'TCSYSMANAGERHRESULTS', 'ITcPlcProjectInternal3', 'TSM_DEV_TYPE_IBSSCIT', 'TREEITEMTYPE_UDPIPSENDDATA', 'TREEITEMTYPE_PLCLIBREF', 'TCMB_IDRETRY', 'TSM_BOX_TYPE_UNKNOWN', 'TSM_BOX_TYPE_AX2000_B900', 'PV_NONE', '_ITcFlbBoxDef2', 'TSM_BOX_TYPE_IPXB2', 'PLC_LOGIN_FLAGS_REGULAR', 'TSM_DEV_TYPE_CIF50CAN', 'ITcTypeSystem3', 'TSM_DEV_TYPE_ETHERCAT', 'ITcPlcLibraryManager', 'TREEITEMTYPE_VISIONCFG', 'TREEITEMTYPE_MEAS_SCOPECURSOR', 'TSM_BOX_TYPE_ILXC80', 'TcEncryptionType_Target', 'ITcArchiveImportExport', 'DTCG_ADD', 'TREEITEMTYPE_DEVICEGRP', 'ITcSmTreeItem6', 'TREEITEMTYPE_ISGVOLCOMPGRP', 'ITcNestedProjectItems', 'COMPARE_MODE', 'TcSysManager', 'TREEITEMTYPE_PLCLIBPLACEHOLDER', 'TSM_DEV_TYPE_CIF30CAN', 'TSM_DEV_TYPE_FC3100_OLD', 'ITcTypeInstance9', 'ITcPlcProfiler', 'TSM_DEV_TYPE_PBMON', 'ITcSysManager', 'ITcAutomationSettings', 'TREEITEMTYPE_NCENCODER', 'ITcLicenseDesc2', 'DISPID_PROPS_PVPARAMETER', 'TREEITEMTYPE_PLCDUTALIAS', 'ITcTypeInstance7', 'ITcSmExtensionOwner3', '_ITcPlcLibrary', 'PLC_OPSTATE_DOWNLOAD', 'TREEITEMTYPE_PLC2_PROJECTFILE', 'TSM_BOX_TYPE_BX9000SLV', 'TSM_BOX_TYPE_BK3000', 'TSM_DEV_TYPE_CIF60CAN', 'TSM_BOX_TYPE_M3120_4', 'TSM_BOX_TYPE_AX2000', 'TSM_DEV_TYPE_BC5250', 'VAR_STAT', 'ITcTreeItemCollection2', 'TSM_BOX_TYPE_CX1102', 'PDT_ONLINECHANGE', 'ENVCAT_VISUAL_STUDIO', 'TREEITEMTYPE_PLCLIBMAN', 'TREEITEMTYPE_FLBCMD', 'PLC_APPSTATE_SINGLE_CYCLE', 'TCMESSAGEBOX_RESULT', 'TSM_DEV_TYPE_CIF50IBM', 'PLC_VARDECL_FLAGS', 'TSM_DEV_TYPE_BKHFCP2030', 'TCMB_IDCANCEL', 'ITcPlcLibRepository', 'ITcLicenseDesc', 'TSM_E_INVALIDITEMSUBTYPE', 'DISPID_PROPS_PLC2_PATH', 'ITcSmEcTermExtension', 'ENVCONTEXT_TARGET', 'TCNPIT_SOURCES_AND_FOLDERS', 'RTS_Running', 'PLC_OPSTATE_DELETE', '__MIDL___MIDL_itf_TCatSysManager_0000_0166_0001', 'TSM_DEV_TYPE_COMDNM', 'ITcSysManager12', 'TSM_DEV_TYPE_BKHFCP9040', 'TCSMEXTENSION_TYPE', 'ITcInternalVersionInfo', 'PLC_OPSTATE_ECECUTIONPOINTSACTIVE', 'TSM_BOX_TYPE_M3120_3', 'TSM_BOX_TYPE_BK3110', 'TSM_BOX_TYPE_M3120_1', '_ITcPlcIECProject2', 'TSM_BOX_TYPE_BK2020', 'ITcSmExtension', 'TREEITEMTYPE_PLC2_PROJECTFILEFOLDER', 'TSM_BOX_TYPE_BC5250', 'TREEITEMTYPE_VISIONCAMERA', 'TREEITEMTYPE_SAF_APP', 'ITcSmExtensionEventHandler', 'TCMESSAGEBOX_TYPE', 'TSM_BOX_TYPE_M1400', 'TSM_BOX_TYPE_NV_SUBVAR', 'ITcPlcOpenImportExport', 'TREEITEMTYPE_PROJECTDEF', 'ITcVariable2', 'TSM_BOX_TYPE_BC8150', 'ITcPlcImplementation', 'TSM_DEV_TYPE_CIF50DNM', 'ITcUserManagement2', 'TSM_BOX_TYPE_BK5250', 'PLC_APPSTATE_UNKNOWN', 'ITcPlcTaskReference', 'TREEITEMTYPE_IMAGE', 'RTS_Unknown', 'TREEITEMTYPE_IODEF', 'PLC_LOGIN_FLAGS_SILENT', 'TREEITEMTYPE_IECPRJ', 'PLC_RESET_TYPE', 'TSM_BOX_TYPE_BC4000', 'ENVCAT_TWINCAT', 'TSM_BOX_TYPE_TCPBMCSLAVE3', 'ENVIRONMENT_CATEGORY', 'DISPID_PROPS_SIGNFILE', 'TCNPIT_ALL', 'TREEITEMTYPE_SAF_C_FILE', 'TcAutomationSettings', 'TSM_DEV_TYPE_FC3100MON', 'TSM_BOX_TYPE_FC520XSLV', 'ITcPlcNode', 'ITcPlcLibRef', 'ITcSmExtensionPP2', 'SMET_TREE', 'TREEITEMTYPE_TCOMOBJECT', 'ITcPlcDeclaration', 'TSM_DEV_TYPE_CIF50PB', 'IECLANGUAGETYPES', 'ITcTreeItemCollection', 'TREEITEMTYPE_DNETCONNECT', 'TREEITEMTYPE_BCPLC_VARS', 'TCMB_ICONQUESTION', 'TREEITEMTYPE_MAPPING', 'TREEITEMTYPE_NC3AXES', 'DISPID_PROPS_TCVERSIONFIXED', 'ITcExternalSecurityInfo', 'TSM_DEV_TYPE_COMIBM', 'TSM_BOX_TYPE_BK4010', 'ITcIecProjectInternal3', 'TREEITEMTYPE_CDL', 'TSM_BOX_TYPE_PBDP_DRIVE7', 'TSM_BOX_TYPE_BX3100', 'ITcLicenseInfo', 'TSM_DEV_TYPE_ENETADAPTER', 'ITcSysManagerCommand', '__MIDL___MIDL_itf_TCatSysManager_0000_0116_0001', 'TSM_BOX_TYPE_BC9050SLV', 'RTS_Unsupported', 'ITcModuleManager3', 'TSM_DEV_TYPE_C104IBS', 'TSM_DEV_TYPE_IBSSCRIRTPCI', 'PLC_APPSTATE_DEBUG_STEP', 'TREEITEMTYPE_PLCDUTENUM', 'TSM_BOX_TYPE_CX1500_B200', 'TSM_BOX_TYPE_SERCOSSLAVEBOX', 'ITcSmTreeItem3', 'TCMB_IDOK', 'TSM_DEV_TYPE_LPTPORT', 'TREEITEMTYPE_MEAS_SCOPETRIGGER', 'IECLANGUAGE_NONE', 'TSM_DEV_TYPE_CIF60PB', 'TSM_BOX_TYPE_BK5110', 'PLCACCESS_PROTECTED', 'TC_OBJ_PROTECTION', 'ITcTypeSystem', '_ITcPlcDeclImpl', 'TREEITEMTYPE_PLC2_PROJECTOBJ', 'TSM_DEV_TYPE_FC5200SLV', 'RTS_Stopped', 'TREEITEMTYPE_TCOMPLC2OBJECT', 'VAR_GLOBAL', 'TSM_DEV_TYPE_SMB', 'TSM_DEV_TYPE_FC7500', 'TSM_BOX_TYPE_BK4510', 'TREEITEMTYPE_PLCFOLDER', 'TSM_BOX_TYPE_BK7520', 'TREEITEMTYPE_PLCGLOBALTEXTLIST', 'TSM_DEV_TYPE_CIF30DPM', 'ARCHIVE_IMPORTMODE_ADD', 'TREEITEMTYPE_CANPDO', 'PLC_OPSTATE_RUNINFLASH', 'TREEITEMTYPE_PLCPROJECTDEF', 'ITcIecProjectInternal', 'ITcJsonCommand', 'TSM_BOX_TYPE_IBS_BK', 'ITcPlcOnline', '_ITcModuleManager', 'TSM_BOX_TYPE_ILXB3', 'TSM_DEV_TYPE_PROFINETIOCONTROLLER', '__MIDL___MIDL_itf_TCatSysManager_0000_0166_0003', 'TSM_BOX_TYPE_DEVICENET', 'TSM_BOX_TYPE_NV_SUBSCRIBER', 'TSM_BOX_TYPE_ILXB11', 'VAR_INPUT', 'VAR_TEMP', 'SMDS_NOT_DISABLED', 'ITcXmlDocument', 'VARDECL_FLAGS_PERSISTENT', 'TSM_BOX_TYPE_ILXC2', 'PLC_OPSTATE_RESET', 'TREEITEMTYPE_NC3MOVER', 'TSM_DEV_TYPE_CIF40IBSM', 'TCNPIA_HIDE_NOACCESS', 'TSM_DEV_TYPE_BX_M510', 'TREEITEMTYPE_ISGCHANNEL', 'TSM_BOX_TYPE_BC52XX', 'TSM_DEV_TYPE_FC5100', 'TSM_BOX_TYPE_PBDP_DRIVE3', 'TSM_BOX_TYPE_ILXC52', 'TSM_BOX_TYPE_CANQUEUE', 'TREEITEMTYPE_NC3CONTEXTS', 'ITcNestedProject2', 'TSM_BOX_TYPE_TCPBMONSLAVE', 'TcEncryptionType_None', 'TSM_BOX_TYPE_ILXB52', 'DISPID_PROPS_PVDEFINE', 'PLC_LOGIN_FLAGS_FORCECOMPILECODE', 'TREEITEMTYPE_TASK', 'TSM_DEV_TYPE_CX1500_B200', 'TSM_BOX_TYPE_REMOTETASK', 'TSM_BOX_TYPE_FOX20', 'TSM_BOX_TYPE_PBDP_DRIVE6', 'TREEITEMTYPE_DEVICE', 'VARDECL_FLAGS_RETAIN', 'TCID_SmIoDevices', 'TSM_BOX_TYPE_TCMPI', 'TSM_DEV_TYPE_BC9120', 'TSM_DEV_TYPE_CX1500_B750', 'ITcProjectNodeAO', 'TSM_DEV_TYPE_BKHFNCBP', 'TSM_DEV_TYPE_FC5100SLV', 'TREEITEMTYPE_BOX', 'TSM_BOX_TYPE_BC3150', 'PLC_OPSTATE_EXCEPTION', 'ITcPlcFiles', 'TSM_BOX_TYPE_EL6001', 'TREEITEMTYPE_PLCMETHOD', 'TREEITEMTYPE_PLC2_PROJECTLIBS', 'Library', 'TREEITEMTYPE_NVSUBSCRIBERVAR', 'ITcEnumLicenses', 'TcArchivePersist', 'TREEITEMTYPE_SAF_GENERATEDCODE', 'TSM_BOX_TYPE_BK4020', 'TSM_BOX_TYPE_TCFDLAGAG', 'ITcPlcPou', 'TSM_BOX_TYPE_BK8100', 'TSM_BOX_TYPE_BC2000', 'ARCHIVE_IMPORTMODE_OVERWRITE', 'TCNPIT_NOACCESS', 'ITcSmTreeItem9', 'ITcTypeAdsOnline2', 'PLC_APPSTATE_RUN', 'SMDS_DISABLED', 'TSM_DEV_TYPE_FC5200', 'TSM_BOX_TYPE_PBDP_DRIVE5', 'TSM_BOX_TYPE_CX1500_B310', 'TREEITEMTYPE_SAF_SAL_FILE', 'TREEITEMTYPE_NCDEF', 'TREEITEMTYPE_VISIONTCOMOBJECT', 'TSM_BOX_TYPE_TCPBMCSLAVE2', '_ITcPlcLibRepository', 'TSM_DEV_TYPE_BKHFCP9030', 'VAR_OUTPUT', 'ITcNestedProjectTemplate', 'TSM_BOX_TYPE_BK9050', 'RTS_ConfigMode', 'TREEITEMTYPE_TCOMMAPPING', 'TSM_BOX_TYPE_CP1001', 'TREEITEMTYPE_TCOMPLCOBJECT', 'TREEITEMTYPE_CAMTOOLGRP', 'ITcInternalSecurityInfo', 'TSM_DEV_TYPE_IBSSCRIRTLK', 'TCARCHIVE_SELECTIONMODE', 'TSM_DEV_TYPE_CIF30PB', 'TSM_BOX_TYPE_BK5150', 'ITcNestedProject', 'TSM_DEV_TYPE_SERCONPCI', 'TCMB_CANCELTRYCONTINUE', 'TSM_BOX_TYPE_BK5210', 'VAR_IN_OUT', 'TSM_BOX_TYPE_BX5200', 'TSM_BOX_TYPE_TCPBMCSLAVE', 'TREEITEMTYPE_RTSAPPTASK', 'ITcSmTreeItem5', 'TSM_BOX_TYPE_BK1120', 'ITcPlcIECProject3', 'PLC_APPSTATE_HALT_ON_BP', 'TREEITEMTYPE_ANALYTICSCONFIG', 'TSM_BOX_TYPE_FOXRK001', 'ITcArchivePersist', 'ITcSmExtension3', 'TSM_DEV_TYPE_CIF60DNM', 'TREEITEMTYPE_PLC2_PROJECTDEF', 'TSM_DEV_TYPE_BKHFAH2000', 'TcTreeItemCollection', 'TCNPIT_REFERENCED_LIBRARIES', 'TREEITEMTYPE_RTSADI', 'TSM_BOX_TYPE_FOX50', 'PLCACCESS_INTERNAL', 'TCID_SmNcConfiguration', 'TSM_BOX_TYPE_BK4500', 'TSM_E_ITEMDELETED', 'SMDS_PARENT_DISABLED', 'ITcPlcIECProject', 'PLC_LOGIN_FLAGS_FORCEONLINECHANGE', 'TSM_DEV_TYPE_COMPORT', 'ITcPlcIECProject5', '_TcTComObjectDef', 'TREEITEMTYPE_PLCEXTDATATYPECONT', 'IECLANGUAGE_IL', 'TSM_E_ITEMNOTFOUND', 'TSM_DEV_TYPE_FC200X', 'TREEITEMTYPE_MODULECFGEDITGRP', 'TSM_BOX_TYPE_CANNODE', 'DISPID_PROPS_PLC2_ID', '_ITcSmPlc2Object', 'TREEITEMTYPE_VISIONFILESOURCE', 'ITcAdsSymbolWatchWindow', 'TSM_BOX_TYPE_SERCOSAXIS', 'TSM_BOX_TYPE_BK8000', 'PLC_OPSTATE_COREDUMPLOADED', 'PLC_OPSTATE_ONLINECHANGE', 'TREEITEMTYPE_PLCGLOBALIMAGEPOOL', 'TSM_BOX_TYPE_BK3010', 'TREEITEMTYPE_SAF_PROJECTDEF', 'TSM_BOX_TYPE_EL6731_SLAVE', 'TSM_BOX_TYPE_BK9000', 'PLC_OPSTATE_BOOTPROJECTVALID', 'TSM_DEV_TYPE_UNKNOWN', 'ITcSmExtension4', 'TSM_BOX_TYPE_ILXB80', 'ITcLicenseInfoCollection', 'TREEITEMTYPE_RTIMESET', 'TREEITEMTYPE_MEAS_APP', 'PLC_OPSTATE', 'TSM_BOX_TYPE_IPXB52', 'ITcNestedProjectFactory', 'TSM_BOX_TYPE_IPXB9', '_ITcTaskDef', 'TCMB_RETRYCANCEL', 'TSM_BOX_TYPE_SMCEX250', 'ITcSmExtension2', 'TSM_BOX_TYPE_NV_PUBLISHER', 'TSM_BOX_TYPE_C1120', 'PDT_BOOTPROJECT', 'TSM_E_ITEMREFERENCED', 'TREEITEMTYPE_CPP_PROJECTDEF', 'TREEITEMTYPE_PLCPOUFUNC', 'TSM_BOX_TYPE_NV_PUBVAR', 'TcEncryptionType', 'TSM_BOX_TYPE_TCDNSLAVE', 'TSM_DEV_TYPE_CX1500_M510', 'PDT_DOWNLOAD', 'TREEITEMTYPE_PLCAPP', 'TSM_BOX_TYPE_IPXB3', 'TSM_BOX_TYPE_NV_SUBDATA', 'SMET_PAGE', 'PLCACCESS_PRIVATE', '_ITcPlcImplementation', 'TSM_DEV_TYPE_COMCAN', 'TSM_DEV_TYPE_EL6601', 'ITcSysManager4', 'ITcPlcProjectInternal2', 'TC_OBJ_PROTECTION_MAX', 'TREEITEMTYPE_TCOMOBJECTGRP', '__MIDL___MIDL_itf_TCatSysManager_0000_0000_0001', 'TSM_BOX_TYPE_BC9020SLV', 'TSM_DEV_TYPE_BKHFPC', 'ITcModuleManager', 'TSM_BOX_TYPE_ILXB9']
