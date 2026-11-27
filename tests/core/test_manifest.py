import hashlib
import json
import subprocess
from datetime import UTC, datetime
from pathlib import Path

import pytest

from bonaparte import __version__
from bonaparte.core.clock import FixedClock
from bonaparte.core.manifest import (
    InputFile,
    JsonValue,
    Manifest,
    build_manifest,
    git_commit,
    read_manifest,
    write_manifest,
)

INSTANT = datetime(2022, 3, 31, 23, 59, 59, tzinfo=UTC)


def sample_manifest(**params: JsonValue) -> Manifest:
    return Manifest(
        package_version="0.1.0",
        git_commit="unknown",
        seed=42,
        created_at=INSTANT,
        params={"window_end": "2022-03-31", **params},
        inputs=(InputFile(path="raw/hf/a.parquet", sha256="0" * 64),),
    )


def test_build_manifest_given_inputs_records_sorted_relative_sha256(tmp_path: Path) -> None:
    (tmp_path / "raw").mkdir()
    b = tmp_path / "raw" / "b.parquet"
    a = tmp_path / "a.parquet"
    b.write_bytes(b"second")
    a.write_bytes(b"first")
    manifest = build_manifest(
        clock=FixedClock(INSTANT), seed=7, params={"k": 3}, inputs=[b, a], base=tmp_path
    )
    assert manifest.inputs == (
        InputFile("a.parquet", hashlib.sha256(b"first").hexdigest()),
        InputFile("raw/b.parquet", hashlib.sha256(b"second").hexdigest()),
    )
    assert manifest.seed == 7
    assert manifest.params == {"k": 3}
    assert manifest.package_version == __version__


def test_build_manifest_given_input_outside_base_raises(tmp_path: Path) -> None:
    outside = tmp_path / "outside.parquet"
    outside.write_bytes(b"x")
    (tmp_path / "base").mkdir()
    with pytest.raises(ValueError, match="outside"):
        build_manifest(
            clock=FixedClock(INSTANT),
            seed=1,
            params={},
            inputs=[outside],
            base=tmp_path / "base",
        )


def test_build_manifest_given_clock_records_its_instant(tmp_path: Path) -> None:
    manifest = build_manifest(
        clock=FixedClock(INSTANT), seed=1, params={}, inputs=[], base=tmp_path
    )
    assert manifest.created_at == INSTANT
    assert manifest.inputs == ()


def test_git_commit_given_repository_returns_head_sha(tmp_path: Path) -> None:
    git = ["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "x"], check=True)
    head = subprocess.run(
        [*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    assert git_commit(tmp_path) == head
    assert len(head) == 40


def test_git_commit_given_plain_directory_returns_unknown(tmp_path: Path) -> None:
    assert git_commit(tmp_path) == "unknown"


def test_git_commit_given_missing_git_returns_unknown(tmp_path: Path) -> None:
    assert git_commit(tmp_path, git="bonaparte-no-such-git") == "unknown"


def test_write_manifest_given_path_writes_sorted_json_with_format(tmp_path: Path) -> None:
    path = tmp_path / "manifest.json"
    write_manifest(path, sample_manifest())
    text = path.read_text(encoding="utf-8")
    data = json.loads(text)
    assert data == {
        "format": 1,
        "package_version": "0.1.0",
        "git_commit": "unknown",
        "seed": 42,
        "created_at": "2022-03-31T23:59:59+00:00",
        "params": {"window_end": "2022-03-31"},
        "inputs": [{"path": "raw/hf/a.parquet", "sha256": "0" * 64}],
    }
    assert text == json.dumps(data, indent=2, sort_keys=True) + "\n"


def test_write_manifest_given_failure_keeps_old_file_and_no_temp(tmp_path: Path) -> None:
    path = tmp_path / "manifest.json"
    write_manifest(path, sample_manifest())
    before = path.read_bytes()
    with pytest.raises(ValueError, match="JSON compliant"):
        write_manifest(path, sample_manifest(bad=float("nan")))
    assert path.read_bytes() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["manifest.json"]


def test_read_manifest_given_unknown_format_raises(tmp_path: Path) -> None:
    path = tmp_path / "manifest.json"
    write_manifest(path, sample_manifest())
    data = json.loads(path.read_text(encoding="utf-8"))
    data["format"] = 99
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="format"):
        read_manifest(path)


def test_write_manifest_given_replace_failure_removes_temp(tmp_path: Path) -> None:
    target = tmp_path / "manifest.json"
    target.mkdir()
    with pytest.raises(IsADirectoryError):
        write_manifest(target, sample_manifest())
    assert sorted(p.name for p in tmp_path.iterdir()) == ["manifest.json"]
    assert target.is_dir()
