"""System manager constants; `TreeItemType` is regenerated from TCatSysManagerLib by scripts/code_generate.py."""

from __future__ import annotations

from enum import Enum, IntEnum, IntFlag, StrEnum


class PlatformType(StrEnum):
    TwinCAT_OS_ARMV7_A = "TwinCAT OS (ARMV7-A)"
    TwinCAT_OS_ARMV7_M = "TwinCAT OS (ARMV7-M)"
    TwinCAT_OS_ARMV8_A = "TwinCAT OS (ARMV8-A)"
    TwinCAT_OS_x64 = "TwinCAT OS (x64)"
    TwinCAT_OS_x64_E = "TwinCAT OS (x64-E)"
    TwinCAT_RT_x64 = "TwinCAT RT (x64)"
    TwinCAT_RT_x86 = "TwinCAT RT (x86)"


class PlcAppExecutionState(Enum):
    Unknown = -1
    NotLoggedIn = 0
    Running = 1
    Stopped = 2
    Breakpoint = 3
    DebugStep = 4
    SingleCycle = 5


class PlcAppOperatingFlags(IntFlag):
    NotLoggedIn = 0
    ProgramLoaded = 1
    Download = 2
    OnlineChange = 4
    StoreBootProject = 8
    ForceActive = 16
    Exception = 32
    RunAfterDownload = 64
    StoreBootProjectOnly = 128
    Exit = 256
    Delete = 512
    Reset = 1024
    RetainMismatch = 2048
    BootProjectValid = 4096
    LoadBootProject = 8192
    FlowActive = 16384
    RunInFlash = 32768
    CoreDumpLoaded = 131072
    ExecutionPointsActive = 262144
    DumpCreating = 524288


class PlcLoginFlags(IntFlag):
    None_ = 0
    Regular = 1
    ForceOnlineChange = 2
    ForceDownload = 4
    ForceCompileCode = 16
    ForceGenerateCode = 32
    Silent = 256


class PlcResetType(IntEnum):
    None_ = 0
    Cold = 1
    """Keeps `RETAIN` and `PERSISTENT` variables intact."""
    Origin = 2
    """Resets the PLC to its original state, typically used for factory reset."""


class VariableDirection(IntEnum):
    """Which variables `ITcSmTreeItem.Var` hands out, seen from the item that owns them."""

    Input = 0
    Output = 1


class TreeRoot(StrEnum):
    TIIC = "TIIC"
    "I/O Configuration"

    TIID = "TIID"
    """\""I/O Configuration^I/O Devices\" or \"I/O Configuration\" TAB \"I/O Devices\""""

    TIRC = "TIRC"
    """Real-Time Configuration"""

    TIRR = "TIRR"
    """Real-Time Configuration^Route Settings"""

    TIRT = "TIRT"
    """Real-Time Configuration^Additional Tasks or Real-Time Configuration TAB Additional Tasks"""

    TIRS = "TIRS"
    """\"Real-Time Configuration^Real-Time Settings\" or \"Real-Time Configuration\" TAB \"Real-Time Settings\""""

    TIPC = "TIPC"
    "PLC Configuration"

    TINC = "TINC"
    "NC Configuration"

    TICC = "TICC"
    "CNC Configuration"

    TIAC = "TIAC"
    "CAM Configuration"

    TISC = "TISC"
    "Safety Configuration (SAFETY)"

    TIXC = "TIXC"
    "C++ Configuration (C++)"

    TILC = "TILC"
    "Line Configuration (LINE)"

    TIVC = "TIVC"
    "Vision Configuration (VISION)"

    TIAN = "TIAN"
    "Analytics Configuration (ANALYTICS)"


class TreeItemType(IntEnum):
    UNKNOWN = 0
    TASK = 1
    DEVICE = 2
    IMAGE = 3
    MAPPING = 4
    BOX = 5
    TERM = 6
    VAR = 7
    VARGRP = 8
    IECPRJ = 9
    CNCPRJ = 10
    GSDMOD = 11
    CDL = 12
    IECLZS = 13
    LZSGRP = 14
    """Also the PLC Configuration (TIPC) root."""
    IODEF = 15
    ADDTASKS = 16
    DEVICEGRP = 17
    MAPGRP = 18
    NCDEF = 19
    NCAXISES = 20
    NCCHANNEL = 21
    NCAXIS = 22
    NCENCODER = 23
    NCDRIVE = 24
    NCCONTROLLER = 25
    NCGROUP = 26
    NCINTERPRETER = 27
    CANPDO = 30
    RTIMESET = 31
    BCPLC_VARS = 32
    FILENAME = 33
    DNETCONNECT = 34
    NVPUBLISHERVAR = 35
    NVSUBSCRIBERVAR = 36
    FLBCMD = 37
    NCTABLEGRP = 40
    NCTABLE = 41
    NCTABLESLAVE = 42
    EIPCONNECTION = 43
    PNIOAPI = 44
    PNIOMOD = 45
    PNIOSUBMOD = 46
    ETHETNETPROTOCOL = 47
    TCOMOBJECT = 48
    TCOMOBJECTGRP = 49
    UDPIPSENDDATA = 50
    UDPIPRECEIVEDATA = 51
    TCOMMAPPING = 52
    MODULECFGEDITGRP = 53
    MODULECFGEDIT = 54
    CCATSLOT = 55
    PLCPROJECTDEF = 56
    """PLC project (TIPC^<name>); its code is the ITcProjectRoot.NestedProject, not a child."""
    PROJECTDEF = 56
    TCOMPLCOBJECT = 57
    """PLC Instance."""
    HIERARCHYNODE = 58
    LICENSE = 59
    FLBMODULE = 60
    EIPMASTERCONN = 61
    EIPMASTEREXPLMSG = 62
    EIPMASTERPRODUCERCONN = 63
    EIPMASTERCONSUMERCONN = 64
    USERMNG = 65
    MQTTPUBLISHERSYM = 66
    MQTTSUBSCRIBERSYM = 67
    NC3DEF = 70
    NC3AXES = 71
    NC3GRPS = 72
    NC3TABS = 73
    NC3OBJS = 74
    NC3CONTEXTS = 75
    NC3CONTEXT = 76
    LICENSE_DEVICE = 77
    NC3MOVER = 78
    ANALYTICSCONFIG = 100
    ANALYTICSLOGGER = 101
    ANALYTICSSTREAM = 102
    ANALYTICSSTREAMCONTEXT = 103
    CAMDEF = 200
    CAMGROUP = 201
    CAM = 202
    CAMENCODER = 203
    CAMTOOLGRP = 204
    CAMTOOL = 205
    LINEDEF = 300
    ISGDEF = 400
    ISGCHANNEL = 401
    ISGAGROUP = 402
    ISGAXIS = 403
    ISGVOLCOMPGRP = 404
    ISGVOLCOMP = 405
    RTSCONFIG = 500
    RTSAPP = 501
    RTSAPPTASK = 502
    RTSADI = 503
    CPPCONFIG = 504
    SPLCCONFIG = 505
    EXTFILE = 506
    PLCAPP = 600
    """PLC project code (TIPC^<name>^<name> Project)."""
    PLCFOLDER = 601
    PLCPOUPROG = 602
    PLCPOUFUNC = 603
    PLCPOUFB = 604
    PLCDUTENUM = 605
    PLCDUTSTRUCT = 606
    PLCDUTUNION = 607
    PLCACTION = 608
    PLCMETHOD = 609
    PLCITFMETH = 610
    PLCPROP = 611
    PLCITFPROP = 612
    PLCPROPGET = 613
    PLCPROPSET = 614
    PLCGVL = 615
    PLCTRANSITION = 616
    PLCLIBMAN = 617
    PLCITF = 618
    PLCVISOBJ = 619
    PLCVISMAN = 620
    PLCTASK = 621
    PLCPROJECTINFO = 622
    PLCDUTALIAS = 623
    PLCTARGETVISU = 624
    PLCGLOBALTEXTLIST = 625
    PLCTEXTLIST = 626
    PLCGLOBALIMAGEPOOL = 627
    PLCIMAGEPOOL = 628
    PLCGVLPARAMLIST = 629
    PLCWEBVISU = 630
    PLCUMLCLASSDIAGRAM = 631
    PLCRECIPEMANAGER = 632
    PLCRECIPEDEFINITION = 633
    PLCTRENDOBJECT = 634
    PLCTRENDMANAGER = 635
    PLCPROGREF = 650
    PLCEXTDATATYPE = 651
    PLCEXTDATATYPECONT = 652
    PLCTMCDESCRIPTION = 653
    TMCDESCRIPTION = 653
    PLCITFPROPGET = 654
    PLCITFPROPSET = 655
    PLCLIBREF = 656
    PLCLIBPLACEHOLDER = 657
    PLCTEXTLISTENUMERATION = 658
    VISIONCFG = 700
    VISIONAPP = 701
    VISIONCAMERA = 702
    VISIONFILESOURCE = 703
    VISIONTCOMOBJECT = 704
    VISIONJOBPOOL = 705
    SAF_PROJECTDEF = 800
    SAF_APP = 801
    SAF_ALIASDEV = 802
    SAF_GROUP = 803
    SAF_GENERATEDCODE = 804
    SAF_SAL_FILE = 805
    SAF_H_FILE = 806
    SAF_C_FILE = 807
    SAF_SDS_FILE = 808
    SAF_SYSTEMCONFIG = 809
    SAF_DEPENDENTFILE = 810
    CPP_PROJECTDEF = 900
    PLC2CONFIG = 1000
    PLC2_PROJECTDEF = 1100
    PLC2_PROJECT = 1110
    PLC2_PROJECTFILE = 1120
    PLC2_PROJECTFILEFOLDER = 1130
    PLC2_PROJECTLIBS = 1140
    PLC2_PROJECTLIB = 1145
    PLC2_PROJECTOBJS = 1150
    PLC2_PROJECTOBJ = 1155
    TCOMPLC2OBJECT = 1160
    MEAS_APP = 2000
    MEAS_SCOPE = 2001
    MEAS_SCOPECHART = 2002
    MEAS_SCOPEAXIS = 2003
    MEAS_SCOPECHANNEL = 2004
    MEAS_SCOPECURSOR = 2006
    MEAS_SCOPETRIGGER = 2007
    MEAS_SCOPEREPORT = 2008

    @classmethod
    def name_of(cls, value: int) -> str:
        try:
            return cls(value).name
        except ValueError:
            return f"UNDOCUMENTED_{value}"
