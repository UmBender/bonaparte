"""Skipped, focused or expected-to-fail tests are never committed (AGENTS.md > Testes)."""

import re

from source_scan import ROOT, SRC, code_lines, python_files

MARKERS = re.compile(r"pytest\.mark\.(skip|skipif|xfail)\b|pytest\.(skip|xfail)\(|\bimportorskip\(")


def test_focused_given_test_files_finds_no_skip_or_xfail() -> None:
    files = [p for base in (ROOT / "tests", SRC) for p in python_files(base) if "test" in p.name]
    offenders = [
        f"{path.relative_to(ROOT)}:{number}"
        for path in files
        if path.name != "test_focused.py"
        for number, line in code_lines(path)
        if MARKERS.search(line)
    ]
    assert offenders == []
