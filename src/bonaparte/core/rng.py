"""The only source of randomness: a seeded generator with deterministic forks."""

import hashlib
import random
from collections.abc import MutableSequence, Sequence


class Rng:
    """Seeded random generator. Every sampling in the project goes through one.

    `fork(label)` derives an independent child from `sha256(f"{seed}/{label}")`,
    so independent samplings never shift each other and the derivation is the
    same in every process (unlike `hash()`).
    """

    def __init__(self, seed: int) -> None:
        self._seed = seed
        self._random = random.Random(seed)

    @property
    def seed(self) -> int:
        return self._seed

    def randint(self, a: int, b: int) -> int:
        return self._random.randint(a, b)

    def choice[T](self, items: Sequence[T]) -> T:
        return self._random.choice(items)

    def sample[T](self, population: Sequence[T], k: int) -> list[T]:
        return self._random.sample(population, k)

    def shuffle[T](self, items: MutableSequence[T]) -> None:
        self._random.shuffle(items)

    def fork(self, label: str) -> "Rng":
        digest = hashlib.sha256(f"{self._seed}/{label}".encode()).digest()
        return Rng(int.from_bytes(digest[:8], "big"))
