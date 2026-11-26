"""Helpers for the repository-wide static tests."""

from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "bonaparte"


def python_files(base: Path) -> Iterator[Path]:
    yield from sorted(p for p in base.rglob("*.py") if "__pycache__" not in p.parts)


def code_lines(path: Path) -> Iterator[tuple[int, str]]:
    """Lines of a file without full-line comments, numbered from 1."""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.lstrip().startswith("#"):
            yield number, line
