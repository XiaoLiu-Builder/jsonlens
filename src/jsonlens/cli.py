"""Command-line interface for jsonlens."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from . import __version__
from .core import parse_json, parse_jsonl, resolve, stats_json, stats_jsonl


def _read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jsonlens",
        description="Validate, pretty-print, query and profile JSON / JSONL offline.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Check whether a file is valid JSON or JSONL.")
    p_val.add_argument("file")
    p_val.add_argument("--jsonl", action="store_true", help="Treat as JSONL (one object per line).")

    p_pretty = sub.add_parser("pretty", help="Pretty-print a JSON document.")
    p_pretty.add_argument("file")

    p_get = sub.add_parser("get", help="Read a dotted path, e.g. a.b.0.")
    p_get.add_argument("file")
    p_get.add_argument("path")

    p_stats = sub.add_parser("stats", help="Profile keys, depth and type distribution.")
    p_stats.add_argument("file")

    parser.add_argument("--version", action="version", version=f"jsonlens {__version__}")
    return parser


def _cmd_validate(args) -> int:
    text = _read(args.file)
    if args.jsonl:
        rows, errors = parse_jsonl(text)
        if errors:
            print("Invalid JSONL:")
            for e in errors:
                print(f"  - {e}")
            return 1
        print(f"Valid JSONL: {len(rows)} rows.")
        return 0
    data, err = parse_json(text)
    if err is None:
        print("Valid JSON.")
        return 0
    # Fall back to JSONL diagnosis.
    rows, jl_errors = parse_jsonl(text)
    if not jl_errors:
        print(f"Valid JSONL: {len(rows)} rows. (Not a single JSON document.)")
        return 0
    print(f"Invalid JSON: {err}")
    for e in jl_errors:
        print(f"  - {e}")
    return 1


def _cmd_pretty(args) -> int:
    data, err = parse_json(_read(args.file))
    if err:
        print(f"Invalid JSON: {err}", file=sys.stderr)
        return 1
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


def _cmd_get(args) -> int:
    data, err = parse_json(_read(args.file))
    if err:
        print(f"Invalid JSON: {err}", file=sys.stderr)
        return 1
    try:
        value = resolve(data, args.path)
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        print(f"Path not found: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(value, ensure_ascii=False, indent=2))
    return 0


def _cmd_stats(args) -> int:
    text = _read(args.file)
    data, err = parse_json(text)
    if err is None:
        print(json.dumps(stats_json(data), ensure_ascii=False, indent=2))
        return 0
    rows, jl_errors = parse_jsonl(text)
    if jl_errors:
        print("Not valid JSON or JSONL:", file=sys.stderr)
        for e in jl_errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(json.dumps(stats_jsonl(rows), ensure_ascii=False, indent=2))
    return 0


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    handlers = {
        "validate": _cmd_validate,
        "pretty": _cmd_pretty,
        "get": _cmd_get,
        "stats": _cmd_stats,
    }
    return handlers[args.command](args)
