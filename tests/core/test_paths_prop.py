import re
from pathlib import Path
from tempfile import TemporaryDirectory

from hypothesis import given
from hypothesis import strategies as st

from bonaparte.core.paths import DataDir

VALID = re.compile(r"v[1-9][0-9]*")


@given(st.one_of(st.integers(min_value=1).map(lambda n: f"v{n}"), st.text(max_size=8)))
def test_data_dir_corpus_given_version_accepts_only_v_n(version: str) -> None:
    with TemporaryDirectory() as tmp:
        data = DataDir(Path(tmp))
        try:
            path = data.corpus(version)
        except ValueError:
            accepted = False
        else:
            accepted = True
            assert path == Path(tmp) / "corpus" / version
            assert path.is_dir()
        assert accepted == bool(VALID.fullmatch(version))
