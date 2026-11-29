"""Command line entry point: ``rag-eval-lab``."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from rag_eval_lab import __version__
from rag_eval_lab.dataset import DatasetError, load_golden


def _validate(args: argparse.Namespace) -> int:
    try:
        items = load_golden(args.path)
    except DatasetError as exc:
        print(exc, file=sys.stderr)
        return 1

    per_category = Counter(item.category.value for item in items)
    summary = ", ".join(f"{name}: {count}" for name, count in sorted(per_category.items()))
    print(f"{args.path}: {len(items)} valid items ({summary})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rag-eval-lab",
        description="A small RAG system and the evals that keep it honest.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser("validate", help="validate a golden dataset (.jsonl)")
    validate.add_argument("path", type=Path, help="path to the dataset, e.g. datasets/golden.jsonl")
    validate.set_defaults(handler=_validate)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    exit_code: int = args.handler(args)
    return exit_code


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
