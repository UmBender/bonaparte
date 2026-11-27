import os
import subprocess
import sys
from pathlib import Path

import pytest

from bonaparte import __version__
from bonaparte.cli import main


def test_cli_given_version_flag_prints_package_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert capsys.readouterr().out.strip() == f"bonaparte {__version__}"


def test_cli_given_no_arguments_prints_help_and_succeeds(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert main([]) == 0
    assert "usage: bonaparte" in capsys.readouterr().out


def test_cli_given_python_module_entry_runs_the_command() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "bonaparte", "--version"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == f"bonaparte {__version__}"


def test_cli_paths_given_data_dir_flag_prints_layout(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    root = tmp_path / "data"
    assert main(["paths", "--data-dir", str(root)]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert [line.split() for line in lines] == [
        ["root", str(root)],
        ["raw/hf", str(root / "raw" / "hf")],
        ["raw/cf", str(root / "raw" / "cf")],
        ["corpus", str(root / "corpus")],
        ["cache", str(root / "cache")],
    ]
    assert not root.exists()


def test_cli_paths_given_env_var_prints_layout_in_subprocess(tmp_path: Path) -> None:
    root = tmp_path / "data"
    result = subprocess.run(
        [sys.executable, "-m", "bonaparte", "paths"],
        capture_output=True,
        text=True,
        check=True,
        env={**os.environ, "BONAPARTE_DATA": str(root)},
    )
    first, *rest = result.stdout.splitlines()
    assert first.split() == ["root", str(root)]
    assert [line.split()[0] for line in rest] == ["raw/hf", "raw/cf", "corpus", "cache"]
    assert not root.exists()
