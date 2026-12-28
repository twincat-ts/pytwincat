"""Tests for waiting on and terminating launched processes."""

from __future__ import annotations

import subprocess
import sys

from pytc.interop.process import wait_or_terminate


def test_hung_process_is_terminated() -> None:
    process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    assert wait_or_terminate(process.pid, 0.2)
    assert process.wait(timeout=5) == 1


def test_exited_process_is_left_alone() -> None:
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait(timeout=10)
    assert not wait_or_terminate(process.pid, 0.2)
