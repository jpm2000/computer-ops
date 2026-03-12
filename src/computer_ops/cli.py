from __future__ import annotations

import argparse
from pathlib import Path

from computer_ops.inventory import print_inventory


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="computer_ops",
        description="Utilities for organizing local folders and documenting the system.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    inventory_parser = subparsers.add_parser(
        "inventory", help="Summarize Desktop, Downloads, and Documents."
    )
    inventory_parser.add_argument(
        "--home",
        type=Path,
        default=Path.home(),
        help="Home directory to inspect. Defaults to the current user's home.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "inventory":
        print_inventory(args.home)
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2
