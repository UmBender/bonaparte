import subprocess
import sys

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
