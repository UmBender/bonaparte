"""Network only in src/bonaparte/sources/, and never during tests."""

import re
import socket

import pytest
from pytest_socket import SocketBlockedError

from source_scan import ROOT, SRC, code_lines, python_files

NETWORK = re.compile(
    r"^\s*(import|from)\s+(urllib|http\.client|requests|httpx|aiohttp|socket|huggingface_hub)\b"
    r"|\bhttpfs\b"
)
URL = re.compile(r"https?://(?!example\.(com|org)\b)")


def test_network_given_src_outside_sources_finds_no_network_module() -> None:
    offenders = [
        f"{path.relative_to(ROOT)}:{number}"
        for path in python_files(SRC)
        if "sources" not in path.relative_to(SRC).parts
        for number, line in code_lines(path)
        if NETWORK.search(line)
    ]
    assert offenders == []


def test_network_given_tests_finds_no_real_url() -> None:
    offenders = [
        f"{path.relative_to(ROOT)}:{number}"
        for path in python_files(ROOT / "tests")
        if path.name != "test_network.py"
        for number, line in code_lines(path)
        if URL.search(line)
    ]
    assert offenders == []


def test_network_given_a_test_opening_a_socket_is_blocked() -> None:
    with pytest.warns(UserWarning, match="socket"), pytest.raises(SocketBlockedError):
        socket.socket(socket.AF_INET, socket.SOCK_STREAM)
