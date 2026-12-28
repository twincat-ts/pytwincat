"""Tests for polling an operation until it takes effect."""

from __future__ import annotations

import pytest

from pytc.wait import Wait


FAST = Wait(timeout_s=0.05, interval_s=0.001)
"""A wait that gives up quickly."""


class Countdown:
    """A condition that holds after `polls` checks, raising `error` on the checks before that when one is given."""

    def __init__(self, polls: int, error: Exception | None = None) -> None:
        self.remaining = polls
        self.error = error

    def __call__(self) -> bool:
        if self.remaining <= 0:
            return True

        self.remaining -= 1
        if self.error is not None:
            raise self.error

        return False


def test_until_returns_once_the_condition_holds() -> None:
    FAST.until(Countdown(3), "three polls")


def test_until_names_the_operation_when_it_times_out() -> None:
    with pytest.raises(TimeoutError, match="never: not done after 0.05 s"):
        FAST.until(lambda: False, "never")


def test_transient_errors_count_as_not_yet() -> None:
    wait = Wait(timeout_s=0.05, interval_s=0.001, transient=(ConnectionError,))
    wait.until(Countdown(2, ConnectionError()), "restart")


def test_other_errors_propagate() -> None:
    with pytest.raises(ValueError):
        FAST.until(Countdown(2, ValueError()), "broken")


def test_after_retries_the_action_until_attempts_run_out() -> None:
    wait = Wait(timeout_s=0.01, interval_s=0.001, attempts=3)
    actions: list[int] = []

    with pytest.raises(TimeoutError):
        wait.after(lambda: actions.append(1), lambda: False, "login")

    assert len(actions) == 3


def test_after_stops_at_the_first_attempt_that_takes_effect() -> None:
    wait = Wait(timeout_s=0.05, interval_s=0.001, attempts=3)
    actions: list[int] = []

    wait.after(lambda: actions.append(1), lambda: bool(actions), "login")
    assert actions == [1]
