from hypothesis import given
from hypothesis import strategies as st

from bonaparte.core.rng import Rng

seeds = st.integers(min_value=0, max_value=2**64)
labels = st.text(max_size=20)


def draws(rng: Rng) -> list[object]:
    items = list(range(10))
    rng.shuffle(items)
    return [
        rng.randint(0, 1000),
        rng.choice("abcdef"),
        rng.sample(range(100), 5),
        items,
    ]


@given(seeds)
def test_rng_given_same_seed_gives_same_sequence(seed: int) -> None:
    assert draws(Rng(seed)) == draws(Rng(seed))


@given(seeds, labels)
def test_rng_fork_given_same_seed_and_label_gives_same_sequence(seed: int, label: str) -> None:
    assert draws(Rng(seed).fork(label)) == draws(Rng(seed).fork(label))


@given(seeds, labels, st.integers(min_value=0, max_value=20))
def test_rng_fork_given_parent_draws_is_unaffected(seed: int, label: str, consumed: int) -> None:
    parent = Rng(seed)
    for _ in range(consumed):
        parent.randint(0, 10)
    assert draws(parent.fork(label)) == draws(Rng(seed).fork(label))


@given(seeds, labels)
def test_rng_fork_given_fork_does_not_advance_parent(seed: int, label: str) -> None:
    parent = Rng(seed)
    parent.fork(label)
    assert draws(parent) == draws(Rng(seed))
