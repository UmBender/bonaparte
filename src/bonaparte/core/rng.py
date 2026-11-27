"""The only source of randomness: a seeded generator with deterministic forks."""

from collections.abc import MutableSequence, Sequence


class Rng:
    """Seeded random generator. Every sampling in the project goes through one."""

    def __init__(self, seed: int) -> None:
        raise NotImplementedError("todo")

    @property
    def seed(self) -> int:
        raise NotImplementedError("todo")

    def randint(self, a: int, b: int) -> int:
        raise NotImplementedError("todo")

    def choice[T](self, items: Sequence[T]) -> T:
        raise NotImplementedError("todo")

    def sample[T](self, population: Sequence[T], k: int) -> list[T]:
        raise NotImplementedError("todo")

    def shuffle[T](self, items: MutableSequence[T]) -> None:
        raise NotImplementedError("todo")

    def fork(self, label: str) -> "Rng":
        raise NotImplementedError("todo")
