from datetime import UTC
from pathlib import Path
from tempfile import TemporaryDirectory

from hypothesis import given
from hypothesis import strategies as st

from bonaparte.core.manifest import InputFile, JsonValue, Manifest, read_manifest, write_manifest

json_values: st.SearchStrategy[JsonValue] = st.recursive(
    st.none()
    | st.booleans()
    | st.integers()
    | st.floats(allow_nan=False, allow_infinity=False)
    | st.text(),
    lambda children: (
        st.lists(children, max_size=4) | st.dictionaries(st.text(max_size=8), children, max_size=4)
    ),
    max_leaves=12,
)

manifests = st.builds(
    Manifest,
    package_version=st.text(min_size=1, max_size=10),
    git_commit=st.one_of(st.just("unknown"), st.text("0123456789abcdef", min_size=40, max_size=40)),
    seed=st.integers(min_value=0, max_value=2**64),
    created_at=st.datetimes(timezones=st.just(UTC)),
    params=st.dictionaries(st.text(max_size=8), json_values, max_size=5),
    inputs=st.lists(
        st.builds(
            InputFile,
            path=st.text(min_size=1, max_size=20),
            sha256=st.text("0123456789abcdef", min_size=64, max_size=64),
        ),
        max_size=4,
    ).map(tuple),
)


@given(manifests)
def test_manifest_given_write_then_read_returns_same_manifest(manifest: Manifest) -> None:
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "manifest.json"
        write_manifest(path, manifest)
        assert read_manifest(path) == manifest
