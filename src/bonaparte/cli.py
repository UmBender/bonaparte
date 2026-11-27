"""The `bonaparte` command. Subcommands are registered in `build_parser`."""

import argparse
from collections.abc import Sequence
from pathlib import Path

from bonaparte import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bonaparte",
        description="Data lab on how competitive programmers write and solve problems.",
    )
    parser.add_argument("-v", "--version", action="version", version=f"bonaparte {__version__}")
    commands = parser.add_subparsers(dest="command")
    paths = commands.add_parser("paths", help="print the resolved data directory and its folders")
    paths.add_argument("--data-dir", type=Path, help="use this data root instead of the default")
    paths.set_defaults(handler=run_paths)
    return parser


def run_paths(args: argparse.Namespace) -> int:
    raise NotImplementedError("todo")


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
