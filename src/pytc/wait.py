"""Polling for operations TwinCAT finishes after the COM call returns, such as a login or a runtime restart."""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass

from pytc.log import logger


@dataclass(frozen=True)
class Wait:
    """How long to wait for an operation to take effect, how often to check, and how many times to try it."""

    timeout_s: float = 10.0
    interval_s: float = 0.25
    attempts: int = 1
    """How many times `after` runs the action before it gives up."""
    transient: tuple[type[Exception], ...] = ()
    """Errors that mean "not yet", such as an ADS timeout while TwinCAT restarts; any other error propagates."""

    def until(self, condition: Callable[[], bool], description: str) -> None:
        """Poll `condition` until it holds; raises TimeoutError naming `description` after `timeout_s`."""
        deadline = time.monotonic() + self.timeout_s
        while not self._holds(condition):
            if time.monotonic() >= deadline:
                raise TimeoutError(f"{description}: not done after {self.timeout_s:g} s")

            time.sleep(self.interval_s)

    def after(self, action: Callable[[], object], condition: Callable[[], bool], description: str) -> None:
        """Run `action` and wait until `condition` holds, trying the pair up to `attempts` times."""
        for attempt in range(1, self.attempts + 1):
            try:
                action()
                self.until(condition, description)
            except (TimeoutError, *self.transient) as error:
                if attempt == self.attempts:
                    raise

                logger.bind(attempt=attempt, attempts=self.attempts).warning(f"{description}: attempt {attempt} failed, retrying: {error}")
                continue

            return

    def _holds(self, condition: Callable[[], bool]) -> bool:
        """Whether `condition` holds, counting a transient error as not yet."""
        try:
            return condition()
        except self.transient:
            return False
