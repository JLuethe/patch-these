#!/usr/bin/env python3
"""Rank social leads and keep a separate queue for leads without a CVE.

Reads the collector's candidates ($PT_STATE_DIR/social-candidates.json, X posts
recorded with `social_collect.py record` included) and writes, under
$PT_STATE_DIR (never the repository):

  lead-signals.json   one row per CVE id seen in posts, highest score first
  early-signals.json  durable editorial queue for contextual leads with no CVE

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
  python scripts/lead_signals.py discover [--top 25]
  python scripts/lead_signals.py review --id early-... --status deferred --note "Check vendor reply"

`discover` requires concrete security language, including on watchlist posts.
Its priority_score is a review-order hint, never credibility or corroboration.
It does not establish that a vulnerability exists or that no CVE has been assigned.
Explicit reposts and bots are excluded. Posts identifying the same original URL
are grouped without an author-count or platform-count bonus. Pending/deferred
leads survive later collection runs; `review` records an editorial disposition.
The original post text, URL, author, and supplied timestamps stay in `sources`.

KEV ids come from feeds/cache/kev-seen.json, or `git show origin/feed-cache:kev-seen.json`
when the local copy is missing; pass --kev FILE to use another copy.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
CVE = re.compile(r"\bCVE-(\d{4})-(\d{4,7})\b", re.I)
SIGNAL_FAMILIES = {"teaser", "scanning", "exploitation", "zero_day"}
EARLY_FAMILY_POINTS = {
    "early_disclosure": 4, "scanning": 3, "teaser": 2, "exploitation": 2,
    "zero_day": 2, "auth": 2, "execution": 2, "file_request": 2,
    "privilege": 2, "new_exploitability": 2,
    "pre_cve_ids": 4, "firsthand": 4, "silent_fix": 3, "edge_exploitation": 3,
}
SECURITY_CONTEXT = re.compile(
    r"\b(?:vulnerabilit(?:y|ies)|vulns?|exploits?|exploited|exploitation|"
    r"RCE|SSRF|XSS|(?:auth(?:entication|orization)?|patch)\s+bypass|"
    r"(?:remote\s+)?code\s+execution|(?:command|SQL)\s+injection|"
    r"(?:path|directory)\s+traversal|(?:privilege|permission)\s+escalation|"
    r"(?:sandbox|container)\s+escape|(?:security|authentication)\s+(?:bug|flaw)|"
    r"arbitrary\s+file\s+(?:read|write)|pre[-\s]?auth|backdoor(?:ed)?|webshells?|"
    r"malicious\s+(?:package|packages|update|version|commit)|supply[-\s]chain\s+(?:attack|compromise))\b", re.I,
)
EARLY_LANGUAGE = re.compile(
    r"\b(?:no\s+CVE|CVE\s+pending|unpatched|vendor\s+notified|"
    r"(?:details|writeup)\s+soon|coordinated\s+disclosure|"
    r"responsible\s+disclosure|incomplete\s+fix|patch\s+bypass|"
    r"still\s+vulnerable|honeypot|mass\s+scanning|silently\s+patched|quietly\s+patched|"
    r"out[-\s]of[-\s]band|emergency\s+(?:patch|update)|CVE\s+requested|ZDI-CAN-\d+|GHSA(?:-[a-z0-9]{4}){3}|"
    r"EUVD-\d{4}-\d+|in\s+our\s+logs|our\s+honeypots|we(?:'re|\s+are)\s+seeing)\b", re.I,
)
FIRST_PERSON_FINDING = re.compile(
    r"\b(?:I|we)\s+(?:have\s+|just\s+|recently\s+)?"
    r"(?:found|discovered|identified|reported|observed|reproduced)\b", re.I,
)
EARLY_STATUSES = ("pending", "deferred", "published", "dismissed")
EVIDENCE_FIELDS = (
    "url", "platform", "author", "text", "created_at", "source_created_at", "published_at", "indexed_at",
    "observed_at", "fetched_at", "collected_at", "first_seen_at", "createdAt", "indexedAt",
    "original_url", "canonical_url", "families", "queries", "watchlist",
)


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


def canonical_url(value: str | None) -> str | None:
    """Normalize known social aliases and tracking parameters, not author identities."""
    if not isinstance(value, str):
        return None
    try:
        parts = urlsplit(value.strip())
        if parts.scheme.lower() not in {"http", "https"} or not parts.hostname or parts.username or parts.password:
            return None
        host = parts.hostname.lower()
        port = parts.port
    except ValueError:
        return None
    if host in {"x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com"}:
        match = re.fullmatch(r"/(?:[^/]+/status|i/web/status|i/status)/(\d+)(?:/(?:photo|video)/\d+)?/?", parts.path)
        if match:
            return f"https://x.com/i/status/{match.group(1)}"
    netloc = host if port is None else f"{host}:{port}"
    query = [(key, val) for key, val in parse_qsl(parts.query, keep_blank_values=True)
             if not key.lower().startswith("utm_") and key.lower() not in {"fbclid", "gclid"}]
    return urlunsplit((parts.scheme.lower(), netloc, parts.path or "/", urlencode(sorted(query)), ""))


def _early_evidence(post: dict) -> dict:
    return {key: post[key] for key in EVIDENCE_FIELDS if key in post}


def _merge_evidence(before: list[dict], after: list[dict]) -> list[dict]:
    """A cross-platform account match is never used as evidence of identity."""
    rows: dict[str, dict] = {}
    for source in before + after:
        key = canonical_url(source.get("url"))
        if key:
            rows[key] = {**rows.get(key, {}), **source}
    return list(rows.values())


def discover(candidates: list[dict], denylist: dict[str, set[str]]) -> list[dict]:
    """Find review candidates with no CVE identifier in the collected evidence.

    This is intentionally independent of KEV/CVE ranking: a missing identifier is
    not evidence of novelty, and several posts do not establish corroboration.
    """
    rows: dict[str, dict] = {}
    for post in candidates:
        text = post.get("text") or ""
        if not isinstance(text, str) or cve_ids(text):
            continue
        if cve_ids(str(post.get("cves") or post.get("cve") or "")):
            continue
        platform = post.get("platform") or "unknown"
        author = author_of(post)
        if author in denylist.get(platform, set()) or post.get("bot") or post.get("is_bot"):
            continue
        if any(post.get(key) for key in ("reblog", "retweeted_status", "is_retweet", "is_repost", "repost_of")):
            continue
        if re.match(r"^\s*RT\s+@[^\s:]+:", text, re.I):
            continue
        if not SECURITY_CONTEXT.search(text):
            continue
        families = set(post.get("families") or []) & EARLY_FAMILY_POINTS.keys()
        early_language = bool(EARLY_LANGUAGE.search(text))
        firsthand_language = bool(FIRST_PERSON_FINDING.search(text))
        watchlist = bool(post.get("watchlist"))
        if not (families or early_language or firsthand_language or watchlist):
            continue
        post_url = canonical_url(post.get("url"))
        if not post_url:
            continue
        original_url = canonical_url(post.get("original_url")) or canonical_url(post.get("canonical_url")) or post_url
        reasons = ["concrete security language"]
        priority = 1 + max((EARLY_FAMILY_POINTS[family] for family in families), default=0)
        if families:
            reasons.append("discovery families: " + ", ".join(sorted(families)))
        if early_language:
            priority += 2
            reasons.append("early-disclosure or observation language")
        if firsthand_language:
            priority += 2
            reasons.append("first-person finding language; not verified")
        if watchlist:
            priority += 3
            reasons.append("watchlist account")
        row = rows.setdefault(original_url, {
            "id": "early-" + hashlib.sha256(original_url.encode()).hexdigest()[:16],
            "canonical_source_url": original_url,
            "queue_status": "pending", "verification": "unverified",
            "cve_status": "No CVE identifier found in collected text; assignment not checked.",
            "priority_score": 0, "priority_reasons": [], "families": [], "watchlist": False, "sources": [],
        })
        # Amplification can add context, but cannot raise the score by itself.
        if priority > row["priority_score"]:
            row["priority_score"], row["priority_reasons"] = priority, reasons
        row["families"] = sorted(set(row["families"]) | families)
        row["watchlist"] = row["watchlist"] or watchlist
        row["sources"] = _merge_evidence(row["sources"], [_early_evidence(post)])
    return sorted(rows.values(), key=lambda row: (-row["priority_score"], row["id"]))


def merge_early_queue(existing: list[dict], discovered: list[dict], now: str) -> list[dict]:
    """Retain unresolved leads when the collector replaces its candidate file."""
    rows = {row["id"]: dict(row) for row in existing}
    for lead in discovered:
        old = rows.get(lead["id"], {})
        row = {**old, **lead}
        row["queue_status"] = old.get("queue_status", "pending")
        row["first_queued_at"] = old.get("first_queued_at", now)
        row["last_queued_at"] = now
        row["sources"] = _merge_evidence(old.get("sources", []), lead["sources"])
        row["families"] = sorted(set(old.get("families", [])) | set(lead["families"]))
        row["watchlist"] = old.get("watchlist", False) or lead["watchlist"]
        if old.get("priority_score", 0) > lead["priority_score"]:
            row["priority_score"] = old["priority_score"]
            row["priority_reasons"] = old["priority_reasons"]
        rows[lead["id"]] = row
    return sorted(rows.values(), key=lambda row: (-row["priority_score"], row["first_queued_at"], row["id"]))


def write_early_queue(path: Path, rows: list[dict]) -> None:
    """Replace the queue atomically so an interrupted write does not lose leads."""
    import tempfile
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as handle:
        json.dump(rows, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
        temporary = handle.name
    os.replace(temporary, path)


def _early_command(args, parser: argparse.ArgumentParser) -> int:
    queue_path = state_dir() / "early-signals.json"
    existing = json.loads(queue_path.read_text(encoding="utf-8")) if queue_path.is_file() else []
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    if args.command == "review":
        target = next((row for row in existing if row["id"] == args.id), None)
        if target is None:
            parser.error(f"unknown early lead: {args.id}")
        if not args.note.strip():
            parser.error("review requires a nonempty note")
        target["queue_status"] = args.status
        target.setdefault("reviews", []).append({"at": now, "status": args.status, "note": args.note})
        write_early_queue(queue_path, existing)
        print(f"{args.id}: {args.status}")
        return 0
    if args.top < 1:
        parser.error("--top must be positive")
    path = state_dir() / "social-candidates.json"
    candidates = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []
    rows = merge_early_queue(existing, discover(candidates, denied()), now)
    write_early_queue(queue_path, rows)
    pending = [row for row in rows if row["queue_status"] in {"pending", "deferred"}]
    for row in pending[:args.top]:
        print(f"{row['priority_score']:>3} {row['id']} {row['queue_status']} {row['canonical_source_url']}")
    print(f"{len(pending)} unresolved early leads; priority is a review-order hint, not credibility.", file=sys.stderr)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("rank", "kev"):
        p = sub.add_parser(name)
        p.add_argument("--days", type=int, default=7)
        p.add_argument("--kev", help="kev-seen.json to use instead of the feed cache")
        if name == "rank":
            p.add_argument("--top", type=int, default=25)
    p = sub.add_parser("discover", help="Queue contextual leads without a CVE; preserve unresolved older leads.")
    p.add_argument("--top", type=int, default=25)
    p = sub.add_parser("review", help="Record an editorial disposition for an early lead.")
    p.add_argument("--id", required=True)
    p.add_argument("--status", required=True, choices=EARLY_STATUSES)
    p.add_argument("--note", required=True, help="What was checked or what should be checked next.")
    args = parser.parse_args(argv)
    if args.command in {"discover", "review"}:
        import fcntl
        state_dir().mkdir(parents=True, exist_ok=True)
        # Share this lock between discovery and editorial review so concurrent
        # runs cannot discard a newly queued lead or an editorial disposition.
        with (state_dir() / "early-signals.lock").open("a") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            return _early_command(args, parser)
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
