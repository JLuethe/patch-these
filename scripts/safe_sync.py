#!/usr/bin/env python3
"""Bring the editorial checkout up to origin/main without losing unpublished work.

Replaces `git fetch origin && git reset --hard origin/main` in the editorial
routines. Run it while holding the editor lock (scripts/editor_lock.py).

1. Fetch origin/main.
2. If the checkout is clean and has no local commits, fast-forward it
   (`git merge --ff-only origin/main`).
3. Otherwise, save every edited edition (data/YYYY-MM-DD.json) that differs from
   origin/main to $PT_STATE_DIR/pending/ with its base commit, plus a patch of
   every local change for the record, and only then move the checkout to
   origin/main. Generated files (digests, README) are rebuilt on publish, so they
   are not saved separately.
4. If something other than edition or generated files changed (a script, the
   schema, social/*.json), stop without touching the checkout: that needs a person.

Then run `scripts/recover_pending.py merge --apply` to merge saved work back in, item by item.

Usage:
  python scripts/safe_sync.py            # prints JSON; exit 0 synced, 2 needs a person
  python scripts/safe_sync.py --dry-run  # report only
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

EDITION = re.compile(r"^data/\d{4}-\d{2}-\d{2}\.json$")
GENERATED = re.compile(r"^(README\.md|digests/[^/]+\.md|data/products\.json)$")
NEEDS_A_PERSON = 2


def git(root: Path, *args: str, check: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=check)


def local_changes(root: Path, upstream: str = "origin/main") -> dict:
    """Files that differ from upstream through local commits or the working tree (untracked included)."""
    ahead = [line for line in git(root, "rev-list", f"{upstream}..HEAD").stdout.split() if line]
    status = git(root, "status", "--porcelain", "--untracked-files=all").stdout.splitlines()
    dirty = sorted({line[3:].split(" -> ")[-1] for line in status if line.strip()})
    committed = []
    if ahead:
        base = git(root, "merge-base", "HEAD", upstream).stdout.strip()
        committed = [line for line in git(root, "diff", "--name-only", base, "HEAD").stdout.splitlines() if line]
    files = sorted(set(dirty) | set(committed))
    return {"ahead": ahead, "dirty": dirty, "files": files}


def classify(files: list[str]) -> dict:
    editions = [name for name in files if EDITION.match(name)]
    generated = [name for name in files if GENERATED.match(name)]
    other = [name for name in files if name not in editions and name not in generated and not name.startswith("_")]
    return {"editions": editions, "generated": generated, "other": other}


def save_patch(root: Path, upstream: str, when: datetime) -> Path | None:
    """A full diff of local work (commits and working tree) against upstream, for the record."""
    git(root, "add", "-N", ".")  # include untracked files in the diff without staging content
    diff = git(root, "diff", "--binary", upstream).stdout
    if not diff.strip():
        return None
    directory = Path(os.environ.get("PT_STATE_DIR") or "/workspace/pt-state") / "pending" / "patches"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"local-work-{when.strftime('%Y%m%dT%H%M%SZ')}.patch"
    path.write_text(diff, encoding="utf-8")
    return path


def sync(root: Path = ROOT, *, dry_run: bool = False, fetch: bool = True, upstream: str = "origin/main") -> tuple[int, dict]:
    from publish_direct import save_pending

    when = datetime.now(timezone.utc)
    if fetch:
        fetched = git(root, "fetch", "origin", "main")
        if fetched.returncode != 0:
            return NEEDS_A_PERSON, {"synced": False, "error": "git fetch failed; the checkout was not changed",
                                    "detail": fetched.stderr.strip()[-300:]}
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    changes = local_changes(root, upstream)
    kinds = classify(changes["files"])
    result = {"branch": branch, "local_commits": len(changes["ahead"]), **kinds}
    if kinds["other"]:
        result.update(synced=False, error="non-edition files changed locally; not touching the checkout",
                      action="A person must review these changes; editorial runs should stop and report this.")
        return NEEDS_A_PERSON, result
    if dry_run:
        result.update(synced=False, dry_run=True)
        return 0, result
    if changes["files"]:
        saved = save_pending([root / name for name in kinds["editions"] if (root / name).is_file()],
                             when, reason="unpublished work found before sync", root=root)
        patch = save_patch(root, upstream, when)
        result["preserved"] = [path.name for path in saved]
        result["patch"] = patch.name if patch else None
        # Safe only now: every edited edition and a full patch of local work were saved above.
        git(root, "reset", "-q", "--hard", "HEAD")
        git(root, "clean", "-q", "-fd", "--", "data", "digests")
        moved = git(root, "checkout", "-q", "-B", "main", upstream)
        if moved.returncode != 0:
            result.update(synced=False, error="could not move to origin/main after saving work", detail=moved.stderr[-300:])
            return NEEDS_A_PERSON, result
    else:
        if branch != "main":
            git(root, "checkout", "-q", "main")
        merged = git(root, "merge", "--ff-only", upstream)
        if merged.returncode != 0:
            result.update(synced=False, error="fast-forward failed", detail=merged.stderr.strip()[-300:])
            return NEEDS_A_PERSON, result
    result.update(synced=True, head=git(root, "rev-parse", "HEAD").stdout.strip())
    if result.get("preserved"):
        result["next"] = "Run scripts/recover_pending.py merge --apply, then publish the merged editions."
    return 0, result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    code, result = sync(dry_run=args.dry_run)
    print(json.dumps(result, indent=1))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
