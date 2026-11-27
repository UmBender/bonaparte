"""Run manifests: code version, seed, date and hashed inputs (ADR-T01-1)."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from bonaparte.core.clock import Clock

type JsonValue = bool | int | float | str | list[JsonValue] | dict[str, JsonValue] | None

FORMAT = 1


@dataclass(frozen=True)
class InputFile:
    path: str
    sha256: str


@dataclass(frozen=True)
class Manifest:
    package_version: str
    git_commit: str
    seed: int
    created_at: datetime
    params: Mapping[str, JsonValue]
    inputs: tuple[InputFile, ...]


def git_commit(directory: Path, *, git: str = "git") -> str:
    raise NotImplementedError("todo")


def build_manifest(
    *,
    clock: Clock,
    seed: int,
    params: Mapping[str, JsonValue],
    inputs: Sequence[Path],
    base: Path,
) -> Manifest:
    raise NotImplementedError("todo")


def write_manifest(path: Path, manifest: Manifest) -> None:
    raise NotImplementedError("todo")


def read_manifest(path: Path) -> Manifest:
    raise NotImplementedError("todo")
