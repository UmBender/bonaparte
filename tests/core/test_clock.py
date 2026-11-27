from datetime import UTC, datetime, timedelta, timezone

import pytest

from bonaparte.core.clock import FixedClock, ManualClock, SystemClock

INSTANT = datetime(2022, 3, 31, 12, 0, tzinfo=UTC)


def test_system_clock_given_now_returns_aware_utc_between_reads() -> None:
    before = datetime.now(UTC)
    now = SystemClock().now()
    after = datetime.now(UTC)
    assert now.tzinfo is UTC
    assert before <= now <= after


def test_fixed_clock_given_repeated_calls_returns_same_instant() -> None:
    clock = FixedClock(INSTANT)
    assert clock.now() == INSTANT
    assert clock.now() == INSTANT


def test_fixed_clock_given_offset_timezone_converts_to_utc() -> None:
    brasilia = timezone(timedelta(hours=-3))
    now = FixedClock(datetime(2022, 3, 31, 9, 0, tzinfo=brasilia)).now()
    assert now.tzinfo is UTC
    assert now == INSTANT
    assert now.hour == 12


def test_fixed_clock_given_naive_datetime_raises() -> None:
    with pytest.raises(ValueError, match="timezone"):
        FixedClock(datetime(2022, 3, 31))


def test_manual_clock_given_advance_moves_now_forward() -> None:
    clock = ManualClock(INSTANT)
    clock.advance(timedelta(seconds=2))
    assert clock.now() == INSTANT + timedelta(seconds=2)


def test_manual_clock_given_negative_delta_raises() -> None:
    clock = ManualClock(INSTANT)
    with pytest.raises(ValueError, match="negative"):
        clock.advance(timedelta(seconds=-1))
    assert clock.now() == INSTANT


def test_manual_clock_given_naive_start_raises() -> None:
    with pytest.raises(ValueError, match="timezone"):
        ManualClock(datetime(2022, 3, 31))
