"""The only source of time. Everything else receives a `Clock` injected."""

from datetime import datetime, timedelta
from typing import Protocol


class Clock(Protocol):
    def now(self) -> datetime:
        """The current instant, timezone-aware and in UTC."""
        ...


class SystemClock:
    """Reads the real clock. The only place in `src/` allowed to."""

    def now(self) -> datetime:
        raise NotImplementedError("todo")


class FixedClock:
    """Always returns the same instant."""

    def __init__(self, at: datetime) -> None:
        raise NotImplementedError("todo")

    def now(self) -> datetime:
        raise NotImplementedError("todo")


class ManualClock:
    """Starts at an instant and moves only when told to."""

    def __init__(self, start: datetime) -> None:
        raise NotImplementedError("todo")

    def now(self) -> datetime:
        raise NotImplementedError("todo")

    def advance(self, delta: timedelta) -> None:
        raise NotImplementedError("todo")
