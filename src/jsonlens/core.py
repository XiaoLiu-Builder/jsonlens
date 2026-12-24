"""Core JSON / JSONL inspection logic for jsonlens. Pure standard library."""
from __future__ import annotations

import json
from typing import Any, Optional


def parse_json(text: str) -> tuple[Optional[Any], Optional[str]]:
    try:
        return json.loads(text), None
    except json.JSONDecodeError as exc:
        return None, f"line {exc.lineno}, col {exc.colno}: {exc.msg}"


def parse_jsonl(text: str) -> tuple[list[Any], list[str]]:
    rows: list[Any] = []
    errors: list[str] = []
    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append(f"row {i}: {exc.msg}")
    return rows, errors


def type_name(obj: Any) -> str:
    if obj is None:
        return "null"
    if isinstance(obj, bool):
        return "boolean"
    if isinstance(obj, (int, float)):
        return "number"
    if isinstance(obj, str):
        return "string"
    if isinstance(obj, list):
        return "array"
    if isinstance(obj, dict):
        return "object"
    return type(obj).__name__


def depth(obj: Any) -> int:
    if isinstance(obj, dict):
        return 1 + max((depth(v) for v in obj.values()), default=0)
    if isinstance(obj, list):
        return 1 + max((depth(v) for v in obj), default=0)
    return 0


def _type_counts(obj: Any, acc: dict[str, int]) -> None:
    t = type_name(obj)
    acc[t] = acc.get(t, 0) + 1
    if isinstance(obj, dict):
        for v in obj.values():
            _type_counts(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            _type_counts(v, acc)


def resolve(data: Any, path: str) -> Any:
    """Resolve a dotted path like ``a.b.0``. Raises KeyError/IndexError/TypeError."""
    cur = data
    if not path:
        return cur
    for seg in path.split("."):
        if isinstance(cur, list):
            idx = int(seg)
            cur = cur[idx]
        elif isinstance(cur, dict):
            cur = cur[seg]
        else:
            raise TypeError(f"cannot index {type_name(cur)} with '{seg}'")
    return cur


def stats_json(data: Any) -> dict:
    types: dict[str, int] = {}
    _type_counts(data, types)
    keys = list(data.keys()) if isinstance(data, dict) else []
    return {
        "type": type_name(data),
        "top_level_keys": len(keys),
        "keys": keys,
        "depth": depth(data),
        "types": dict(sorted(types.items())),
    }


def stats_jsonl(rows: list[Any]) -> dict:
    fields: set[str] = set()
    types: dict[str, int] = {}
    for row in rows:
        if isinstance(row, dict):
            fields.update(row.keys())
        _type_counts(row, types)
    return {
        "rows": len(rows),
        "fields": sorted(fields),
        "types": dict(sorted(types.items())),
    }
