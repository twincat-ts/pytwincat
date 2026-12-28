"""Wrappers for I/O tree items; importing this package registers each one with `TreeItem.Create`."""

from __future__ import annotations

from pytc.io.devices import Box, EtherCatIdentity, EtherCatSlaveMixin, IoDevice, Terminal


__all__ = ["Box", "EtherCatIdentity", "EtherCatSlaveMixin", "IoDevice", "Terminal"]
