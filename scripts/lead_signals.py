#!/usr/bin/env python3
"""Rank social leads by CVE before the editorial pass.

Reads the collector's candidates ($PT_STATE_DIR/social-candidates.json, X posts
recorded with `social_collect.py record` included) and writes, under
$PT_STATE_DIR (never the repository):

  lead-signals.json   one row per CVE id seen in posts, highest score first

Score per CVE (a ranking hint, never evidence):
  2 x platforms it appeared on (X, Bluesky, Mastodon), or just 2 when one person posted it everywhere
  + distinct authors (the same handle on two platforms is one author), capped at 5
  + 3 if a watchlist account posted it
  + 5 if it is in CISA KEV (the feed-cache branch's kev-seen.json)
  + 1 if a post came from the teaser, scanning, exploitation or zero_day family
  Posts by accounts in social/denylist.json count for nothing.

Every row also says whether the CVE is in KEV and whether an edition from the
last N days (default 7) already covers it. `kev` lists only the KEV hits that no
recent edition covers: those are confirmed-exploited flaws people are talking
about and patch-these has not published, so the editorial pass checks them first.

Usage:
  python scripts/lead_signals.py rank [--days 7] [--top 25]
  python scripts/lead_signals.py kev  [--days 7]

KEV ids come from feeds/cache/kev-seen.json, or `git show origin/feed-cache:kev-seen.json`
when the local copy is missing; pass --kev FILE to use another copy.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import date, timedelta
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CVE = re.compile(r"\bCVE-(\d{4})-(\d{4,7})\b", re.I)
SIGNAL_FAMILIES = {"teaser", "scanning", "exploitation", "zero_day"}


def state_dir() -> Path:
    return Path(os.environ.get("PT_STATE_DIR", "/workspace/pt-state"))


def cve_ids(text: str) -> set[str]:
    return {f"CVE-{year}-{number}" for year, number in CVE.findall(text or "")}


def load_kev(root: Path = ROOT, path: str | None = None) -> set[str]:
    if path:
        return set(json.loads(Path(path).read_text(encoding="utf-8")).get("ids", []))
    local = root / "feeds" / "cache" / "kev-seen.json"
    if local.is_file():
        return set(json.loads(local.read_text(encoding="utf-8")).get("ids", []))
    try:
        text = subprocess.run(["git", "-C", str(root), "show", "origin/feed-cache:kev-seen.json"], check=True,
                              capture_output=True, text=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return set()
    return set(json.loads(text).get("ids", []))


def covered_cves(root: Path = ROOT, days: int = 7, today: date | None = None) -> set[str]:
    today = today or date.today()
    covered: set[str] = set()
    for path in sorted((root / "data").glob("20??-??-??.json")):
        try:
            day = date.fromisoformat(path.stem)
        except ValueError:
            continue
        if day < today - timedelta(days=days):
            continue
        for item in json.loads(path.read_text(encoding="utf-8")).get("items", []):
            covered.update(item.get("cves") or [])
    return covered


def denied(root: Path = ROOT) -> dict[str, set[str]]:
    path = root / "social" / "denylist.json"
    accounts = json.loads(path.read_text(encoding="utf-8")).get("accounts", {}) if path.is_file() else {}
    return {platform: {name.lower().lstrip("@") for name in names} for platform, names in accounts.items()}


def author_of(post: dict) -> str:
    author = (post.get("author") or "").lower().lstrip("@")
    if not author and post.get("platform") == "x":
        match = re.search(r"(?:x|twitter)\.com/([^/]+)/status/", post.get("url", ""))
        author = match.group(1).lower() if match else ""
    return author


def person(author: str) -> str:
    """One person cross-posting counts once: alice.bsky.social, alice@infosec.exchange and alice are all 'alice'."""
    return author.split("@", 1)[0].split(".", 1)[0]


def rank(candidates: list[dict], kev: set[str], covered: set[str], denylist: dict[str, set[str]]) -> list[dict]:
    rows: dict[str, dict] = {}
    for post in candidates:
        platform = post.get("platform") or "unknown"
        author = author_of(post)
        if author and author in denylist.get(platform, set()) and not post.get("watchlist"):
            continue
        for cve in cve_ids(post.get("text", "")):
            row = rows.setdefault(cve, {"cve": cve, "platforms": set(), "authors": set(), "watchlist": False,
                                        "families": set(), "posts": []})
            row["platforms"].add(platform)
            if author:
                row["authors"].add(person(author))
            row["watchlist"] = row["watchlist"] or bool(post.get("watchlist"))
            row["families"].update(post.get("families") or [])
            if len(row["posts"]) < 5:
                row["posts"].append(post.get("url"))
    out = []
    for cve, row in rows.items():
        in_kev = cve in kev
        platform_points = 2 * len(row["platforms"]) if len(row["authors"]) > 1 else 2
        score = (platform_points + min(5, len(row["authors"])) + (3 if row["watchlist"] else 0)
                 + (5 if in_kev else 0) + (1 if row["families"] & SIGNAL_FAMILIES else 0))
        out.append({"cve": cve, "score": score, "kev": in_kev, "covered": cve in covered,
                    "platforms": sorted(row["platforms"]), "authors": len(row["authors"]), "watchlist": row["watchlist"],
                    "families": sorted(row["families"]), "posts": row["posts"]})
    return sorted(out, key=lambda r: (-r["score"], r["cve"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("rank", "kev"):
        p = sub.add_parser(name)
        p.add_argument("--days", type=int, default=7)
        p.add_argument("--kev", help="kev-seen.json to use instead of the feed cache")
        if name == "rank":
            p.add_argument("--top", type=int, default=25)
    args = parser.parse_args(argv)
    path = state_dir() / "social-candidates.json"
    candidates = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []
    kev = load_kev(path=args.kev)
    if not kev:
        print("warning: no KEV ids found; scores omit KEV", file=sys.stderr)
    rows = rank(candidates, kev, covered_cves(days=args.days), denied())
    state_dir().mkdir(parents=True, exist_ok=True)
    (state_dir() / "lead-signals.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    if args.command == "kev":
        rows = [row for row in rows if row["kev"] and not row["covered"]]
    else:
        rows = rows[: args.top]
    for row in rows:
        flags = "KEV " if row["kev"] else ""
        flags += "covered " if row["covered"] else ""
        print(f"{row['score']:>3} {row['cve']:<18} {flags}{','.join(row['platforms'])} authors={row['authors']}"
              f"{' watchlist' if row['watchlist'] else ''} {row['posts'][0] if row['posts'] else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
