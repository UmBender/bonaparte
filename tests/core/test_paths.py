from pathlib import Path

import pytest

from bonaparte.core.paths import DataDir


def test_data_dir_given_explicit_path_wins_over_env(tmp_path: Path) -> None:
    env = {"BONAPARTE_DATA": str(tmp_path / "env"), "XDG_DATA_HOME": str(tmp_path / "xdg")}
    data = DataDir.resolve(tmp_path / "explicit", env=env, home=tmp_path / "home")
    assert data.root == tmp_path / "explicit"


def test_data_dir_given_env_var_wins_over_xdg(tmp_path: Path) -> None:
    env = {"BONAPARTE_DATA": str(tmp_path / "env"), "XDG_DATA_HOME": str(tmp_path / "xdg")}
    assert DataDir.resolve(env=env, home=tmp_path / "home").root == tmp_path / "env"


def test_data_dir_given_empty_env_var_falls_back_to_xdg(tmp_path: Path) -> None:
    env = {"BONAPARTE_DATA": "", "XDG_DATA_HOME": str(tmp_path / "xdg")}
    data = DataDir.resolve(env=env, home=tmp_path / "home")
    assert data.root == tmp_path / "xdg" / "bonaparte"


def test_data_dir_given_xdg_data_home_uses_bonaparte_under_it(tmp_path: Path) -> None:
    data = DataDir.resolve(env={"XDG_DATA_HOME": str(tmp_path / "xdg")}, home=tmp_path / "home")
    assert data.root == tmp_path / "xdg" / "bonaparte"


def test_data_dir_given_relative_xdg_falls_back_to_home(tmp_path: Path) -> None:
    data = DataDir.resolve(env={"XDG_DATA_HOME": "relative/xdg"}, home=tmp_path / "home")
    assert data.root == tmp_path / "home" / ".local" / "share" / "bonaparte"


def test_data_dir_given_nothing_uses_home_local_share(tmp_path: Path) -> None:
    data = DataDir.resolve(env={}, home=tmp_path / "home")
    assert data.root == tmp_path / "home" / ".local" / "share" / "bonaparte"


def test_data_dir_given_defaults_reads_process_env(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("BONAPARTE_DATA", str(tmp_path / "from-env"))
    assert DataDir.resolve().root == tmp_path / "from-env"


def test_data_dir_layout_given_fresh_root_creates_nothing(tmp_path: Path) -> None:
    root = tmp_path / "data"
    layout = DataDir(root).layout()
    assert layout == {
        "root": root,
        "raw/hf": root / "raw" / "hf",
        "raw/cf": root / "raw" / "cf",
        "corpus": root / "corpus",
        "cache": root / "cache",
    }
    assert not root.exists()


def test_data_dir_given_accessors_creates_folders_on_demand(tmp_path: Path) -> None:
    data = DataDir(tmp_path / "data")
    created = [data.raw_hf(), data.raw_cf(), data.corpus("v1"), data.cache()]
    assert created == [
        tmp_path / "data" / "raw" / "hf",
        tmp_path / "data" / "raw" / "cf",
        tmp_path / "data" / "corpus" / "v1",
        tmp_path / "data" / "cache",
    ]
    assert all(path.is_dir() for path in created)


@pytest.mark.parametrize("version", ["", "v0", "1", "v01", "../v1", "v1/..", "V1", "v1 "])
def test_data_dir_corpus_given_invalid_version_raises(tmp_path: Path, version: str) -> None:
    with pytest.raises(ValueError, match="corpus version"):
        DataDir(tmp_path).corpus(version)
    assert not (tmp_path / "corpus").exists()
