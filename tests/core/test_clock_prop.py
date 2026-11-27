from datetime import UTC, datetime, timedelta

from hypothesis import given
from hypothesis import strategies as st

from bonaparte.core.clock import ManualClock

deltas = st.lists(st.timedeltas(min_value=timedelta(0), max_value=timedelta(days=30)), max_size=20)


@given(deltas)
def test_manual_clock_given_nonnegative_advances_never_goes_back(steps: list[timedelta]) -> None:
    start = datetime(2010, 1, 1, tzinfo=UTC)
    clock = ManualClock(start)
    previous = clock.now()
    for step in steps:
        clock.advance(step)
        assert clock.now() >= previous
        previous = clock.now()
    assert clock.now() == start + sum(steps, timedelta(0))
