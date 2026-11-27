"""Where local data lives: `BONAPARTE_DATA`, then XDG, then `~/.local/share`."""

import os
import re
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

ENV_VAR = "BONAPARTE_DATA"
CORPUS_VERSION = re.compile(r"v[1-9][0-9]*")


@dataclass(frozen=True)
class DataDir:
    """The data root and its folders. Accessors create folders on demand."""

    root: Path

    @classmethod
    def resolve(
        cls,
        explicit: Path | None = None,
        *,
        env: Mapping[str, str] | None = None,
        home: Path | None = None,
    ) -> "DataDir":
        """Explicit path, then `BONAPARTE_DATA`, then `$XDG_DATA_HOME`, then home."""
        if explicit is not None:
            return cls(explicit.expanduser().absolute())
        env = os.environ if env is None else env
        if value := env.get(ENV_VAR, ""):
            return cls(Path(value).expanduser().absolute())
        xdg = Path(env.get("XDG_DATA_HOME", ""))
        if xdg.is_absolute():
            return cls(xdg / "bonaparte")
        home = Path.home() if home is None else home
        return cls(home / ".local" / "share" / "bonaparte")

    def layout(self) -> dict[str, Path]:
        """Every folder by name, without creating any."""
        return {
            "root": self.root,
            "raw/hf": self.root / "raw" / "hf",
            "raw/cf": self.root / "raw" / "cf",
            "corpus": self.root / "corpus",
            "cache": self.root / "cache",
        }

    def raw_hf(self) -> Path:
        return _ensure(self.layout()["raw/hf"])

    def raw_cf(self) -> Path:
        return _ensure(self.layout()["raw/cf"])

    def corpus(self, version: str) -> Path:
        if not CORPUS_VERSION.fullmatch(version):
            raise ValueError(f"corpus version must look like v1, v2…: {version!r}")
        return _ensure(self.layout()["corpus"] / version)

    def cache(self) -> Path:
        return _ensure(self.layout()["cache"])


def _ensure(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path
