"""ADS ports and device states."""

from __future__ import annotations

from enum import Enum, IntEnum


#                                [Power Failure (9)]
#                                        │
#                                        ▼
#                [Invalid (0)] ──► [Init (3)] ──► [Config (15)] ◄──► [Reconfig (16)]
#                                    │                 │
#                                    ▼                 ▼
#                                [Start (4)] ◄─── [LoadConfig (8)] / [SaveConfig (7)]
#                                    │
#                                    ▼
#                                [Run (5)] ◄────────────────────────┐
#                                    │
#              (Stop Command / Halt) │                              │ (Resume / Start)
#                                    ▼                              │
#                                [Stopping (17)]                    │
#                                    │                              │
#                                    ▼                              │
#                                [Stop (6)] ────────────────────────┘
#                                    │
#                                    ├─────────────────────────────┐ (Error / Exception)
#                                    │                             │
#                                    ▼                             ▼
#                                [Error (11)] / [Exception (19)]  [Shutdown (12)]


class AdsState(Enum):
    """State of an ADS device; the system service port reports the TwinCAT runtime's state."""

    Invalid = 0
    """Invalid or uninitialized state."""
    Idle = 1
    """Device is idle."""
    Reset = 2
    """Device is performing a reset."""
    Init = 3
    """Initializing resources."""
    Start = 4
    """Starting up."""
    Run = 5
    """Running normally (active PLC execution)."""
    Stop = 6
    """Stopped (PLC/runtime halted)."""
    SaveCfg = 7
    """Saving configuration."""
    LoadCfg = 8
    """Loading configuration."""
    PowerFailure = 9
    """Power failure detected."""
    PowerGood = 10
    """Power restored / good."""
    Error = 11
    """General error state."""
    Shutdown = 12
    """Shutting down."""
    Suspend = 13
    """Suspended."""
    Resume = 14
    """Resumed from suspend."""
    Config = 15
    """System is in Config mode (Engineering/IO setup)."""
    Reconfig = 16
    """System should restart in Config mode."""
    Stopping = 17
    """Actively transitioning to stop."""
    Incompatible = 18
    """Incompatible version or runtime."""
    Exception = 19
    """Unhandled exception occurred."""


class AdsPort(IntEnum):
    """Well-known ADS ports on a TwinCAT target."""

    LOGGER = 100
    EVENTLOGGER = 110
    REALTIME_CORE = 200
    IO = 300
    SPECIALTASK1 = 301
    SPECIALTASK2 = 302
    NC = 500
    SPS1 = 801
    SPS2 = 811
    SPS3 = 821
    SPS4 = 831
    TC2PLC1 = 801
    """TwinCAT 2 PLC Runtime 1"""
    TC2PLC2 = 811
    """TwinCAT 2 PLC Runtime 2"""
    TC2PLC3 = 821
    """TwinCAT 2 PLC Runtime 3"""
    TC2PLC4 = 831
    """TwinCAT 2 PLC Runtime 4"""
    TC3PLC1 = 851
    """TwinCAT 3 PLC Runtime 1"""
    TC3PLC2 = 852
    """TwinCAT 3 PLC Runtime 2"""
    TC3PLC3 = 853
    """TwinCAT 3 PLC Runtime 3"""
    TC3PLC4 = 854
    """TwinCAT 3 PLC Runtime 4"""
    NOCKE = 900
    CAM = 900
    SYSTEMSERVICE = 10000
    """System service"""
    SCOPE = 14000
    """Scope service"""
    REMOTE_UDP = 48899
    """Remote UDP service"""
