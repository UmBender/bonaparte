"""The `bonaparte` command. Subcommands are registered in `build_parser`."""

import argparse
from collections.abc import Sequence

from bonaparte import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bonaparte",
        description="Data lab on how competitive programmers write and solve problems.",
    )
    parser.add_argument("-v", "--version", action="version", version=f"bonaparte {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
