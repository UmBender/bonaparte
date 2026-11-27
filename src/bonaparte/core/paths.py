"""Where local data lives: `BONAPARTE_DATA`, then XDG, then `~/.local/share`."""

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataDir:
    root: Path

    @classmethod
    def resolve(
        cls,
        explicit: Path | None = None,
        *,
        env: Mapping[str, str] | None = None,
        home: Path | None = None,
    ) -> "DataDir":
        raise NotImplementedError("todo")

    def layout(self) -> dict[str, Path]:
        raise NotImplementedError("todo")

    def raw_hf(self) -> Path:
        raise NotImplementedError("todo")

    def raw_cf(self) -> Path:
        raise NotImplementedError("todo")

    def corpus(self, version: str) -> Path:
        raise NotImplementedError("todo")

    def cache(self) -> Path:
        raise NotImplementedError("todo")
