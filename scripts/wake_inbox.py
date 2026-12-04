#!/usr/bin/env python3
"""Durable inbox for feed-alert webhooks, so an alert is not lost when its run cannot finish.

The feed-alert routine saves the webhook body here first, before taking the
editor lock or touching the checkout. It marks the entry done only after every
row was published, matched to an existing item, or deliberately skipped with a
note. Anything left open (the lock was busy, publishing failed, the run crashed)
is picked up by the next scheduled full run.

A webhook body holds at most 10 rows; when its `total` is larger, `save` says so
and the routine reads the rest from the feed-cache branch's wake.json.

Usage:
  python scripts/wake_inbox.py save --file body.json      # prints the entry id
  python scripts/wake_inbox.py list [--all]               # open entries (default) or all
  python scripts/wake_inbox.py done --id ID --note "published ivanti-epmm; skipped 3 unrelated MSRC rows"
  python scripts/wake_inbox.py prune [--days 14]          # drop done entries older than N days
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import sys


def inbox_dir() -> Path:
    return Path(os.environ.get("PT_STATE_DIR", "/workspace/pt-state")) / "wake-inbox"


def iso(when: datetime) -> str:
    return when.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def save(body: dict, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    if not isinstance(body, dict):
        raise ValueError("the webhook body must be a JSON object")
    rows = body.get("rows") if isinstance(body.get("rows"), list) else []
    digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:12]
    entry_id = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{digest}"
    directory = inbox_dir()
    directory.mkdir(parents=True, exist_ok=True)
    for existing in directory.glob(f"*-{digest}.json"):  # the same body delivered twice
        return json.loads(existing.read_text(encoding="utf-8"))
    total = body.get("total") if isinstance(body.get("total"), int) else len(rows)
    entry = {"id": entry_id, "received_at": iso(now), "status": "open", "reason": body.get("reason"),
             "total": total, "rows_in_body": len(rows), "truncated": total > len(rows), "body": body}
    (directory / f"{entry_id}.json").write_text(json.dumps(entry, indent=1) + "\n", encoding="utf-8")
    return entry


def entries(include_done: bool = False) -> list[dict]:
    rows = []
    for path in sorted(inbox_dir().glob("*.json")):
        try:
            entry = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if include_done or entry.get("status") == "open":
            rows.append(entry)
    return rows


def done(entry_id: str, note: str, now: datetime | None = None) -> dict:
    path = inbox_dir() / f"{entry_id}.json"
    if not path.is_file():
        raise FileNotFoundError(f"no inbox entry {entry_id}")
    if not note.strip():
        raise ValueError("say what happened to the rows (published, matched, or skipped and why)")
    entry = json.loads(path.read_text(encoding="utf-8"))
    entry.update(status="done", done_at=iso(now or datetime.now(timezone.utc)), note=note)
    path.write_text(json.dumps(entry, indent=1) + "\n", encoding="utf-8")
    return entry


def prune(days: int, now: datetime | None = None) -> int:
    cutoff = (now or datetime.now(timezone.utc)) - timedelta(days=days)
    removed = 0
    for entry in entries(include_done=True):
        done_at = entry.get("done_at")
        if entry.get("status") == "done" and done_at and datetime.fromisoformat(done_at.replace("Z", "+00:00")) < cutoff:
            (inbox_dir() / f"{entry['id']}.json").unlink(missing_ok=True)
            removed += 1
    return removed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("save")
    s.add_argument("--file", required=True, help="the webhook body as JSON, or - for stdin")
    l = sub.add_parser("list")
    l.add_argument("--all", action="store_true")
    d = sub.add_parser("done")
    d.add_argument("--id", required=True)
    d.add_argument("--note", required=True)
    p = sub.add_parser("prune")
    p.add_argument("--days", type=int, default=14)
    args = parser.parse_args(argv)
    try:
        if args.command == "save":
            text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
            entry = save(json.loads(text))
            print(json.dumps({k: entry[k] for k in ("id", "status", "total", "rows_in_body", "truncated")}))
            if entry["truncated"]:
                print(f"note: the body carries {entry['rows_in_body']} of {entry['total']} rows; read the rest from "
                      "`git show origin/feed-cache:wake.json`", file=sys.stderr)
        elif args.command == "list":
            print(json.dumps([{k: v for k, v in entry.items() if k != "body"} | {"rows": entry["body"].get("rows")}
                              for entry in entries(args.all)], indent=1))
        elif args.command == "done":
            entry = done(args.id, args.note)
            print(json.dumps({"id": entry["id"], "status": entry["status"]}))
        else:
            print(json.dumps({"pruned": prune(args.days)}))
    except (ValueError, FileNotFoundError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
