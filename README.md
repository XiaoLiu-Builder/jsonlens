<div align="center">

# jsonlens

**Validate, pretty-print, query and profile JSON / JSONL from the command line — zero dependencies.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## Why

JSON and JSONL show up in config files, API responses, logs, exports and data dumps,
but you usually only need a quick answer: *is this valid?*, *what does this nested field
hold?*, *what keys and types are in here?*. Opening an editor or writing an ad-hoc script
every time is slow.

**jsonlens** is a small local CLI that validates JSON and JSONL, pretty-prints a document,
reads a dotted path out of a nested structure, and profiles key count, depth and type
distribution. It detects JSONL automatically where it can and reports per-line errors.
Pure standard library, offline and private.

## What you get

```text
$ jsonlens get config.json database.connections.0.host
"db.internal"

$ jsonlens stats events.jsonl
{
  "rows": 1204,
  "keys": ["event", "user_id", "ts"],
  "max_depth": 4,
  "types": {"string": 3, "number": 1, "object": 1}
}
```

- **Validate** — single JSON document, or JSONL (one object per line) with `--jsonl`;
  invalid lines are reported by line number.
- **Pretty-print** — reformat a document with consistent two-space indent.
- **Dotted-path query** — `get a.b.0` reads nested objects and list indices out of the
  document.
- **Profile** — number of keys, max depth and type breakdown for JSON; union of fields
  across rows for JSONL.
- **Auto-detect** — a document that is not valid JSON falls back to JSONL diagnosis.
- **Offline & private** — everything runs locally; no file leaves the disk.
- **Zero hard dependencies** — Python standard library only.

## Quick start

> Requires Python 3.11+.

### Install from source

```bash
git clone https://github.com/XiaoLiu-Builder/jsonlens.git
cd jsonlens
pip install -e .
```

### Run without installing

```bash
set PYTHONPATH=src
python -m jsonlens validate config.json
```

## Commands

| Command | What it does |
|---|---|
| `jsonlens validate <file>` | Check whether the file is valid JSON. |
| `jsonlens validate <file> --jsonl` | Treat the file as JSONL and report bad rows. |
| `jsonlens pretty <file>` | Pretty-print the JSON document. |
| `jsonlens get <file> a.b.0` | Read a dotted path (object keys and list indices). |
| `jsonlens stats <file>` | Profile keys, depth and type distribution (JSON or JSONL). |

## Path syntax

| Segment | Meaning |
|---|---|
| `key` | Object key, e.g. `database` |
| `0`, `1`, … | List index, e.g. `connections.0` |
| `a.b.0.host` | Nested chain through objects and lists |

## Roadmap

- [ ] Diff two JSON documents
- [ ] Flatten / unflatten nested objects
- [ ] Select and filter JSONL rows by a field condition
- [ ] Colorized output and JSON Schema validation hints
- [ ] Stdin support for piping responses

## Contributing

Issues and PRs are welcome. Keep the standard-library-first principle: a new hard
dependency needs a good reason.

## License

[MIT](./LICENSE)
