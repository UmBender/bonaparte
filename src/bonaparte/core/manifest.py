"""Run manifests: code version, seed, date and hashed inputs (ADR-T01-1)."""

import hashlib
import json
import os
import subprocess
import tempfile
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from bonaparte import __version__
from bonaparte.core.clock import Clock

type JsonValue = bool | int | float | str | list[JsonValue] | dict[str, JsonValue] | None

FORMAT = 1
UNKNOWN_COMMIT = "unknown"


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
    """The commit at `HEAD` of the repository holding `directory`, or "unknown"."""
    try:
        result = subprocess.run(
            [git, "-C", str(directory), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=False,
        )
    except FileNotFoundError:
        return UNKNOWN_COMMIT
    return result.stdout.strip() if result.returncode == 0 else UNKNOWN_COMMIT


def build_manifest(
    *,
    clock: Clock,
    seed: int,
    params: Mapping[str, JsonValue],
    inputs: Sequence[Path],
    base: Path,
) -> Manifest:
    """Hash `inputs` and record them relative to `base`, sorted by path."""
    files = sorted(
        (InputFile(_relative(path, base), _sha256(path)) for path in inputs),
        key=lambda f: f.path,
    )
    return Manifest(
        package_version=__version__,
        git_commit=git_commit(Path(__file__).parent),
        seed=seed,
        created_at=clock.now(),
        params=dict(params),
        inputs=tuple(files),
    )


def write_manifest(path: Path, manifest: Manifest) -> None:
    """Write atomically: a temporary file in the same folder, then `os.replace`."""
    text = json.dumps(_to_json(manifest), indent=2, sort_keys=True, allow_nan=False) + "\n"
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        Path(tmp).replace(path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def read_manifest(path: Path) -> Manifest:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("format") != FORMAT:
        raise ValueError(f"unknown manifest format {data.get('format')!r} in {path}")
    return Manifest(
        package_version=data["package_version"],
        git_commit=data["git_commit"],
        seed=data["seed"],
        created_at=datetime.fromisoformat(data["created_at"]),
        params=data["params"],
        inputs=tuple(InputFile(i["path"], i["sha256"]) for i in data["inputs"]),
    )


def _to_json(manifest: Manifest) -> dict[str, Any]:
    return {
        "format": FORMAT,
        "package_version": manifest.package_version,
        "git_commit": manifest.git_commit,
        "seed": manifest.seed,
        "created_at": manifest.created_at.astimezone(UTC).isoformat(),
        "params": manifest.params,
        "inputs": [{"path": i.path, "sha256": i.sha256} for i in manifest.inputs],
    }


def _relative(path: Path, base: Path) -> str:
    try:
        return path.absolute().relative_to(base.absolute()).as_posix()
    except ValueError:
        raise ValueError(f"input {path} is outside the manifest base {base}") from None


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()
