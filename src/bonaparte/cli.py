"""The `bonaparte` command. Subcommands are registered in `build_parser`."""

import argparse
from collections.abc import Callable, Sequence
from pathlib import Path

from bonaparte import __version__
from bonaparte.core.paths import DataDir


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
    layout = DataDir.resolve(args.data_dir).layout()
    width = max(len(name) for name in layout)
    for name, path in layout.items():
        print(f"{name:<{width}}  {path}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    handler: Callable[[argparse.Namespace], int] = args.handler
    return handler(args)
