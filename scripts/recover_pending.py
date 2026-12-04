#!/usr/bin/env python3
"""Merge unpublished edition copies from $PT_STATE_DIR/pending/ into the current editions, item by item.

publish_direct.py and safe_sync.py save an edition copy with a .meta.json
naming the commit it was edited from. Copying that old whole file over a newer
main would delete findings and corrections another run published since. This
script does a three-way merge instead (base = the saved base commit, ours = the
pending copy, theirs = the edition in the working tree, which safe_sync.py has
just brought up to origin/main):

- an item only the pending copy added is added;
- an item only the pending copy changed takes the pending version;
- an item both sides changed differently is a conflict: main's version stays and
  the conflict is reported for the editor to resolve by hand;
- an item the pending copy removed is reported, never removed automatically;
- corrections entries the pending copy added are appended; updated_at takes the later time;
- other top-level fields take the pending value only when main left them unchanged.

Usage:
  python scripts/recover_pending.py list
  python scripts/recover_pending.py merge            # report only
  python scripts/recover_pending.py merge --apply    # write merged editions into data/
  python scripts/recover_pending.py archive          # after publishing: archive copies whose items reached origin/main

After `merge --apply`, publish the touched editions with publish_direct.py as usual,
then run `archive`. `archive` moves a copy to pending/archive/ only when every
item it added or updated is in origin/main with the merged content.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
import copy
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TIME_FIELDS = ("updated_at", "last_checked_at")
MERGED_FIELDS = {"items", "corrections", *TIME_FIELDS}


def pending_dir() -> Path:
    return Path(os.environ.get("PT_STATE_DIR") or "/workspace/pt-state") / "pending"


def _time(value) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def merge_edition(base: dict | None, ours: dict, theirs: dict | None) -> tuple[dict, dict]:
    """Three-way merge of one edition. Returns (merged edition, report)."""
    report = {"added": [], "updated": [], "conflicts": [], "removed_locally": [], "corrections_added": 0, "fields": []}
    if theirs is None:  # the day file never reached main: the pending copy is the edition
        report["added"] = [item["id"] for item in ours.get("items") or []]
        report["new_edition"] = True
        return copy.deepcopy(ours), report
    base = base or {}
    merged = copy.deepcopy(theirs)
    base_items = {item["id"]: item for item in base.get("items") or []}
    their_items = {item["id"]: item for item in theirs.get("items") or []}
    our_items = {item["id"]: item for item in ours.get("items") or []}
    items = merged.setdefault("items", [])
    for item_id, ours_item in our_items.items():
        base_item, their_item = base_items.get(item_id), their_items.get(item_id)
        if ours_item == base_item or ours_item == their_item:
            continue
        if their_item is None and base_item is None:
            items.append(copy.deepcopy(ours_item))
            report["added"].append(item_id)
        elif their_item is None:
            report["conflicts"].append({"id": item_id, "reason": "removed on main but changed in the pending copy"})
        elif their_item == base_item:
            items[[item["id"] for item in items].index(item_id)] = copy.deepcopy(ours_item)
            report["updated"].append(item_id)
        else:
            report["conflicts"].append({"id": item_id, "reason": "changed on main and in the pending copy; main kept"})
    report["removed_locally"] = sorted((set(base_items) - set(our_items)) & set(their_items))
    corrections = merged.setdefault("corrections", [])
    base_corrections = base.get("corrections") or []
    for entry in ours.get("corrections") or []:
        if entry not in corrections and entry not in base_corrections:
            corrections.append(copy.deepcopy(entry))
            report["corrections_added"] += 1
    if report["added"] or report["updated"] or report["corrections_added"]:
        for key in TIME_FIELDS:
            ours_time, theirs_time = _time(ours.get(key)), _time(theirs.get(key))
            if ours_time and (theirs_time is None or ours_time > theirs_time):
                merged[key] = ours[key]
    for key in set(ours) - MERGED_FIELDS:
        if ours.get(key) != base.get(key) and theirs.get(key) == base.get(key):
            merged[key] = copy.deepcopy(ours[key])
            report["fields"].append(key)
        elif ours.get(key) != base.get(key) and ours.get(key) != theirs.get(key):
            report["conflicts"].append({"field": key, "reason": "changed on main and in the pending copy; main kept"})
    featured = merged.get("featured_item_ids")
    if isinstance(featured, list):
        ids = {item["id"] for item in merged.get("items") or []}
        merged["featured_item_ids"] = [item_id for item_id in featured if item_id in ids]
    return merged, report


def git_show(rev: str | None, path: str, root: Path = ROOT) -> dict | None:
    if not rev:
        return None
    result = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=root, capture_output=True, text=True)
    if result.returncode != 0:
        return None
    try:
        return json.loads(result.stdout)
    except ValueError:
        return None


def snapshots(status: str | None = "pending") -> list[tuple[Path, dict]]:
    found = []
    for path in sorted(pending_dir().glob("*.json")):
        if path.name.endswith(".meta.json"):
            continue
        meta_path = path.with_suffix(".meta.json")
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {
            "edition": f"data/{path.stem[:10]}.json", "base_commit": None, "status": "pending", "legacy": True}
        if status is None or meta.get("status", "pending") == status:
            found.append((path, meta))
    return found


def _save_meta(path: Path, meta: dict) -> None:
    path.with_suffix(".meta.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")


def merge_all(apply: bool, root: Path = ROOT) -> list[dict]:
    results = []
    for path, meta in snapshots("pending"):
        edition = meta["edition"]
        target = root / edition
        ours = json.loads(path.read_text(encoding="utf-8"))
        theirs = json.loads(target.read_text(encoding="utf-8")) if target.is_file() else None
        base = git_show(meta.get("base_commit"), edition, root)
        merged, report = merge_edition(base, ours, theirs)
        if base is None and theirs is not None:
            report["warning"] = "base commit unavailable: every differing item was treated as a conflict or an addition"
        report.update({"snapshot": path.name, "edition": edition})
        if apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            meta.update(status="merged", merged_items=report["added"] + report["updated"],
                        merged_corrections=report["corrections_added"], conflicts=report["conflicts"])
            _save_meta(path, meta)
        results.append(report)
    return results


def archive(root: Path = ROOT, ref: str = "origin/main") -> list[dict]:
    """Archive merged copies whose recovered items are all on `ref` with the content the merge wrote."""
    subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=root, capture_output=True)
    results = []
    for path, meta in snapshots("merged"):
        remote = git_show(ref, meta["edition"], root) or {}
        remote_items = {item["id"]: item for item in remote.get("items") or []}
        ours = {item["id"]: item for item in json.loads(path.read_text(encoding="utf-8")).get("items") or []}
        missing = [item_id for item_id in meta.get("merged_items") or [] if remote_items.get(item_id) != ours.get(item_id)]
        if missing:
            results.append({"snapshot": path.name, "archived": False, "not_on_main": missing})
            continue
        archive_dir = pending_dir() / "archive"
        archive_dir.mkdir(parents=True, exist_ok=True)
        meta["status"] = "archived"
        _save_meta(path, meta)
        for file in (path, path.with_suffix(".meta.json")):
            os.replace(file, archive_dir / file.name)
        results.append({"snapshot": path.name, "archived": True})
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    m = sub.add_parser("merge")
    m.add_argument("--apply", action="store_true")
    sub.add_parser("archive")
    args = parser.parse_args(argv)
    if args.command == "list":
        rows = [{"snapshot": path.name, **meta} for path, meta in snapshots(None)]
        print(json.dumps(rows, indent=1))
        return 0
    if args.command == "merge":
        results = merge_all(args.apply)
        print(json.dumps(results, indent=1))
        return 1 if any(result["conflicts"] for result in results) else 0
    print(json.dumps(archive(), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
