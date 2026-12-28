"""Loguru setup: Rich-highlighted console output plus a rotating log file on disk."""

from __future__ import annotations

import logging
import re
import sys
import sysconfig
import time
import traceback
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from types import TracebackType

from loguru import logger
from loguru_logging_intercept import setup_loguru_logging_intercept
from rich.console import Console, ConsoleRenderable
from rich.logging import RichHandler
from rich.text import Text
from rich.theme import Theme


FILE_FORMAT = "{time:YYYY-MM-DD HH:mm:ss.SSS} {level: <7} {name}:{function}:{line} {message}"

# Records bound with file_only=True skip the console sink, for output already shown there in another form.
FILE_ONLY = "file_only"

LIBRARY_DIRS = tuple({Path(path).resolve() for key in ("stdlib", "platstdlib", "purelib", "platlib") if (path := sysconfig.get_paths().get(key))})


class _ConsoleHandler(RichHandler):
    """RichHandler that styles keyword argument values in the message and appends a short traceback of your own frames."""

    def render_message(self, record: logging.LogRecord, message: str) -> ConsoleRenderable:
        _, exc, tb = record.exc_info or (None, None, None)
        text = super().render_message(record, message.rstrip() if exc else message)
        if not isinstance(text, Text):
            return text
        # loguru keeps keyword arguments (and bound values) in extra; positional arguments are discarded.

        for key, value in getattr(record, "extra", {}).items():
            if key != FILE_ONLY and (word := str(value)):
                text.highlight_regex(rf"(?<!\w){re.escape(word)}(?!\w)", "logging.parameter")
        if exc is not None:
            text.append("\n").append_text(_short_traceback(exc, tb))
        return text


def _is_library(filename: str) -> bool:
    path = Path(filename).resolve()
    return any(path.is_relative_to(directory) for directory in LIBRARY_DIRS)


def _short_traceback(exc: BaseException, tb: TracebackType | None) -> Text:
    """One line per frame outside the standard library and site-packages, then the exception and what it was raised from."""
    frames = traceback.extract_tb(tb)
    text = Text()
    for frame in [frame for frame in frames if not _is_library(frame.filename)] or frames[-1:]:
        path = Path(frame.filename)
        location = path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path
        text.append(f"{location}:{frame.lineno} in {frame.name}", "dim")
        text.append(f"  {frame.line}\n" if frame.line else "\n")
    text.append(type(exc).__name__, "logging.exception").append(f": {exc}" if str(exc) else "", "logging.exception.message")
    cause = exc.__cause__
    while cause is not None:
        text.append("\ncaused by ", "dim").append(type(cause).__name__, "logging.exception.cause").append(f": {cause}" if str(cause) else "")
        cause = cause.__cause__
    return text


def setup_logging(log_dir: str | Path = "logs", console_level: str = "INFO") -> Path:
    """Send logs to the console and to `pytc.log` in `log_dir`, a folder relative to the working directory; returns the log file's path."""
    log_file = Path(log_dir).resolve() / "pytc.log"

    # Remove any existing loguru handlers to start with a clean slate.
    logger.remove()

    for level in ("TRACE", "SUCCESS"):
        logging.addLevelName(logger.level(level).no, level)

    console = Console(
        stderr=True,
        theme=Theme(
            {
                "logging.level.success": "bold green",
                "logging.level.trace": "dim",
                "logging.parameter": "bold cyan",
                "logging.exception": "bold bright_red",
                "logging.exception.message": "bright_red",
                "logging.exception.cause": "red",
            }
        ),
    )

    handler = _ConsoleHandler(
        console=console,
        markup=False,
        log_time_format=lambda time: Text(time.strftime("%H:%M:%S.%f")[:-3]),
    )

    # A callable format stops loguru appending its own traceback text; _ConsoleHandler renders a short one instead.
    logger.add(
        handler,
        level=console_level,
        format=lambda _: "{message}",
        filter=lambda record: not record["extra"].get(FILE_ONLY),
        backtrace=False,
        diagnose=False,
    )

    # backtrace=False stops loguru re-adding the frames above where a traceback starts, such as debugpy's launcher.
    logger.add(
        log_file,
        level="DEBUG",
        format=FILE_FORMAT,
        rotation="5 MB",
        retention=10,
        encoding="utf-8",
        backtrace=False,
    )

    setup_loguru_logging_intercept(level=logging.DEBUG)
    sys.excepthook = _log_uncaught

    return log_file


def _log_uncaught(exc_type: type[BaseException], exc: BaseException, tb: TracebackType | None) -> None:
    """Log an uncaught exception with its traceback starting at the `__main__` script, not at a launcher such as debugpy."""

    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc, tb)
        return

    start = tb
    while tb is not None:
        if tb.tb_frame.f_globals.get("__name__") == "__main__" and tb.tb_frame.f_code.co_name == "<module>":
            start = tb
        tb = tb.tb_next
    logger.opt(exception=(exc_type, exc, start)).error("Uncaught exception")


@contextmanager
def timed(step: str) -> Iterator[None]:
    """Log the start of a step, then how long it took or how long it ran before failing."""
    # depth=2 skips this generator and contextlib so the log shows the caller's file and line
    log = logger.opt(depth=2)
    log.info(f"{step}")
    start = time.perf_counter()
    try:
        yield
    except BaseException:
        log.error(f"{step} failed after {time.perf_counter() - start:.1f} s")
        raise

    log.success(f"{step} done in {time.perf_counter() - start:.1f} s")
