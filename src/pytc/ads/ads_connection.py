"""A short-lived ADS connection to one port of a target, for reading runtime state."""

from __future__ import annotations

from types import TracebackType
from typing import Self

import pyads

from pytc.ads.constants import AdsPort, AdsState


SYMBOL_VERSION_GROUP = 0xF008
"""ADS index group of the symbol table's version."""


class AdsConnection:
    """An ADS connection to `port` on `net_id`; use as a context manager."""

    def __init__(self, net_id: str, port: AdsPort | int = AdsPort.SYSTEMSERVICE):
        self.net_id = net_id
        self.port = port
        self._connection: pyads.Connection | None = None

    def __enter__(self) -> Self:
        self._connection = pyads.Connection(self.net_id, self.port)
        self._connection.open()
        return self

    def __exit__(self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None) -> None:
        if self._connection is not None:
            self._connection.close()

        self._connection = None

    def _open_connection(self) -> pyads.Connection:
        if self._connection is None:
            raise RuntimeError("ADS connection is not open; use AdsConnection as a context manager")

        return self._connection

    @property
    def State(self) -> AdsState:
        """The ADS state of the port; on the system service port, whether TwinCAT is in Run, Config or Stop."""
        state = self._open_connection().read_state()
        if state is None:
            raise RuntimeError(f"Reading the ADS state of {self.net_id}:{self.port} returned nothing")

        ads_state, _ = state
        return AdsState(ads_state)

    @property
    def SymbolTableVersion(self) -> int:
        """A counter from 0 to 255 that changes with every download and online change; read it on a PLC port, such as `AdsPort.TC3PLC1`."""
        return self._open_connection().read(SYMBOL_VERSION_GROUP, 0, pyads.PLCTYPE_BYTE)
