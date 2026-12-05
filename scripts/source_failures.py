#!/usr/bin/env python3
"""Remember which discovery sources are currently failing.

The store is private state on the routine's machine, never in the repository:

  $PT_STATE_DIR/failures.json   (PT_STATE_DIR defaults to /workspace/pt-state)

One entry per source that is failing right now:

  source        stable name (a query id, or an extra-signals source such as lobsters:security)
  first_failed  when it first failed; kept until the source succeeds
  last_seen     when it most recently failed
  last_error    the latest error string

`apply` takes the sources a run actually checked. A failure records a new entry
or updates the existing one. A success removes the entry. A source left out of
the call is unchanged. The result says which failures are new this call, which
resolved, and which were already failing and still are.

Usage:
  python scripts/source_failures.py list
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile

DEFAULT_STATE_DIR = "/workspace/pt-state"
FILE = "failures.json"


def store_path() -> Path:
    return Path(os.environ.get("PT_STATE_DIR") or DEFAULT_STATE_DIR) / FILE


def stamp(when: datetime) -> str:
    when = when if when.tzinfo else when.replace(tzinfo=timezone.utc)
    return when.astimezone(timezone.utc).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def load(path: Path | None = None) -> dict[str, dict]:
    path = path or store_path()
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    raw = data.get("failures") if isinstance(data, dict) else None
    if not isinstance(raw, dict):
        return {}
    entries = {}
    for key, entry in raw.items():
        if not isinstance(entry, dict):
            continue
        source = str(entry.get("source") or key)
        entries[source] = {
            "source": source,
            "first_failed": entry.get("first_failed") or "",
            "last_seen": entry.get("last_seen") or entry.get("first_failed") or "",
            "last_error": entry.get("last_error") or "",
        }
    return entries


def save(path: Path, entries: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"failures": {key: entries[key] for key in sorted(entries)}}
    text = json.dumps(payload, indent=1, ensure_ascii=False) + "\n"
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as handle:
        handle.write(text)
        temporary = handle.name
    os.replace(temporary, path)


def apply(outcomes: dict[str, str | None], now: datetime | None = None) -> dict:
    """Record this run's source outcomes and report new, resolved, and ongoing failures.

    `outcomes` maps a source name to an error string, or to None when that source
    succeeded. Sources omitted here are not checked and stay as they are.
    """
    when = stamp(now or datetime.now(timezone.utc))
    path = store_path()
    entries = load(path)
    new, resolved = [], []
    created = set()
    for source, error in outcomes.items():
        if not source:
            continue
        current = entries.get(source)
        if error:
            if current is None:
                entry = {"source": source, "first_failed": when, "last_seen": when, "last_error": str(error)}
                entries[source] = entry
                new.append(dict(entry))
                created.add(source)
            else:
                current["last_seen"] = when
                current["last_error"] = str(error)
        elif current is not None:
            resolved.append(dict(current))
            del entries[source]
    save(path, entries)
    ongoing = [dict(entries[key]) for key in sorted(entries) if key not in created]
    new.sort(key=lambda entry: entry["source"])
    resolved.sort(key=lambda entry: entry["source"])
    return {"new": new, "resolved": resolved, "ongoing": ongoing}


def combine(first: dict, second: dict) -> dict:
    """Merge two apply() results from the same run. `second` is the later one."""
    new = list(first.get("new") or []) + list(second.get("new") or [])
    resolved = list(first.get("resolved") or []) + list(second.get("resolved") or [])
    resolved_sources = {entry["source"] for entry in resolved}
    new = [entry for entry in new if entry["source"] not in resolved_sources]
    new_sources = {entry["source"] for entry in new}
    ongoing = [entry for entry in (second.get("ongoing") or []) if entry["source"] not in new_sources]
    result = {"new": new, "resolved": resolved, "ongoing": ongoing}
    error = second.get("error") or first.get("error")
    if error:
        result["error"] = error
    return result


def list_lines(entries: dict | None = None) -> list[str]:
    entries = load() if entries is None else entries
    if not entries:
        return ["no open source failures"]
    noun = "source failure" if len(entries) == 1 else "source failures"
    lines = [f"{len(entries)} open {noun}"]
    for key in sorted(entries):
        entry = entries[key]
        lines.append(f"  {entry['source']}  since {entry['first_failed']}  last {entry['last_seen']}  {entry['last_error']}")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="Print sources that are currently failing.")
    args = parser.parse_args(argv)
    if args.command == "list":
        print("\n".join(list_lines()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
