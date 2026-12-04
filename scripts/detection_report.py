#!/usr/bin/env python3
"""How early is patch-these? A plain report over recent editions. Reads data/*.json only; no network.

For the last N days of editions:
- early signals by discovery type (new flaw, exploitation, exploitability,
  published-CVE echo, or not yet classified), and how many named a CVE;
- early signals whose social posts all came from repost-bot accounts
  (social/denylist.json): these were found through echoes, not early detection;
- the social accounts cited most, marked when they are on the denylist, so the
  watchlist and denylist can be tuned toward accounts that report first;
- lead time, where discovery records give it: original post to first seen;
- early signals that a later edition carries as verified, with the days it took
  (a promotion within the same day's edition is not counted).

With --state-dir (the bot's $PT_STATE_DIR), it also reports search quality:
- per query family: runs, pages and posts read (from social-report-history.jsonl),
  published early signals whose discovery.detected_via names that family, and
  pages per published lead, so budget moves toward searches that find things;
- the oldest unread gap (social-checkpoints.json), the no-CVE queue's pending and
  deferred leads with the oldest (early-signals.json), and open feed-alert inbox entries.

Usage:
  python scripts/detection_report.py [--days 7] [--json] [--state-dir /workspace/pt-state]
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta
import json
from pathlib import Path
import re
from statistics import median
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITION = re.compile(r"^\d{4}-\d{2}-\d{2}\.json$")
ACCOUNT = (
    (re.compile(r"https://(?:x|twitter)\.com/([^/]+)/status/"), "x"),
    (re.compile(r"https://bsky\.app/profile/([^/]+)/post/"), "bluesky"),
    (re.compile(r"https://([^/]+)/@([^/]+)/"), "mastodon"),
)


def account_of(url: str) -> tuple[str, str] | None:
    for pattern, platform in ACCOUNT:
        match = pattern.match(url or "")
        if match:
            if platform == "mastodon":
                return platform, f"{match.group(2)}@{match.group(1)}"
            return platform, match.group(1)
    return None


def load_editions(root: Path, days: int, today: date) -> list[dict]:
    cutoff = today - timedelta(days=days - 1)
    found = []
    for path in sorted((root / "data").glob("*.json")):
        if not EDITION.match(path.name) or date.fromisoformat(path.stem) < cutoff or date.fromisoformat(path.stem) > today:
            continue
        found.append(json.loads(path.read_text(encoding="utf-8")))
    return found


def _hours(start: str | None, end: str | None) -> float | None:
    try:
        a = datetime.fromisoformat(start.replace("Z", "+00:00"))
        b = datetime.fromisoformat(end.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None
    return round((b - a).total_seconds() / 3600, 1)


def report(root: Path = ROOT, days: int = 7, today: date | None = None) -> dict:
    today = today or date.today()
    editions = load_editions(root, days, today)
    deny_raw = json.loads((root / "social" / "denylist.json").read_text(encoding="utf-8")).get("accounts") or {}
    denied = {platform: {name.lower().lstrip("@") for name in names} for platform, names in deny_raw.items()}
    kinds, accounts, via, bot_only, lead_hours = Counter(), Counter(), Counter(), [], []
    signals = with_cve = 0
    first_early: dict[str, str] = {}
    promoted = []
    for edition in sorted(editions, key=lambda e: e["digest_date"]):
        for item in edition.get("items") or []:
            early = item.get("verification") == "early_signal"
            if not early:
                if item["id"] in first_early:
                    gap = (date.fromisoformat(edition["digest_date"]) - date.fromisoformat(first_early.pop(item["id"]))).days
                    promoted.append({"id": item["id"], "days": gap})
                continue
            first_early.setdefault(item["id"], edition["digest_date"])
            signals += 1
            with_cve += bool(item.get("cves"))
            discovery = item.get("discovery") or {}
            kinds[discovery.get("type", "unclassified")] += 1
            if discovery.get("detected_via") and discovery.get("type") != "advisory_echo":
                via[family_of(discovery["detected_via"])] += 1
            hours = _hours(discovery.get("original_published_at"), discovery.get("first_seen_at"))
            if hours is not None:
                lead_hours.append(hours)
            social = [account_of(source["url"]) for source in item.get("sources") or [] if source.get("kind") == "social_report"]
            social = [entry for entry in social if entry]
            for platform, name in social:
                accounts[f"{platform}:{name}"] += 1
            if social and all(name.lower() in denied.get(platform, set()) for platform, name in social):
                bot_only.append(f"{edition['digest_date']} {item['id']}")
    top = []
    for key, count in accounts.most_common(15):
        platform, name = key.split(":", 1)
        top.append({"account": key, "citations": count, "denylisted": name.lower() in denied.get(platform, set())})
    return {
        "window": f"last {days} days to {today.isoformat()}", "editions": len(editions),
        "early_signals": signals, "named_a_cve": with_cve, "no_cve": signals - with_cve,
        "by_discovery_type": dict(kinds), "bot_only": bot_only, "top_accounts": top,
        "lead_hours_median": median(lead_hours) if lead_hours else None, "lead_hours_samples": len(lead_hours),
        "promoted": promoted, "promotion_days_median": median([p["days"] for p in promoted]) if promoted else None,
        "detected_via_families": dict(via),
    }


def family_of(query_id: str) -> str:
    """x:firsthand -> firsthand; bluesky:auth:auth-bypass -> auth; x:watchlist2 -> watchlist; x:auth@backfill -> auth."""
    parts = query_id.split("@", 1)[0].split(":")
    name = parts[1] if len(parts) > 1 else parts[0]
    if name in ("tag", "local"):
        return "tags" if name == "tag" else "local_timeline"
    return "watchlist" if name.startswith("watchlist") else name


def search_quality(state_dir: Path, result: dict, root: Path, days: int, today: date) -> dict:
    cutoff = datetime.combine(today - timedelta(days=days - 1), datetime.min.time())
    families: dict[str, dict] = {}
    history = state_dir / "social-report-history.jsonl"
    for line in history.read_text(encoding="utf-8").splitlines() if history.is_file() else []:
        try:
            run = json.loads(line)
            started = datetime.fromisoformat(run["run_started_at"].replace("Z", "+00:00")).replace(tzinfo=None)
        except (ValueError, KeyError, AttributeError):
            continue
        if started < cutoff:
            continue
        for query in run.get("queries") or []:
            row = families.setdefault(family_of(query.get("id", "")), {"queries_run": 0, "pages": 0, "posts": 0, "x_pages": 0,
                                                                       "incomplete_or_failed": 0, "published_leads": 0})
            row["queries_run"] += 1
            row["pages"] += int(query.get("pages") or 0)
            row["posts"] += int(query.get("posts") or 0)
            row["x_pages"] += int(query.get("pages") or 0) if str(query.get("id", "")).startswith("x:") else 0
            row["incomplete_or_failed"] += query.get("state") in ("incomplete", "failed")
    for family, count in result.get("detected_via_families", {}).items():
        families.setdefault(family, {"queries_run": 0, "pages": 0, "posts": 0, "x_pages": 0, "incomplete_or_failed": 0,
                                     "published_leads": 0})["published_leads"] += count
    for row in families.values():
        row["x_pages_per_published_lead"] = round(row["x_pages"] / row["published_leads"], 1) if row["published_leads"] else None
    gaps = []
    checkpoints = state_dir / "social-checkpoints.json"
    for qid, entry in (json.loads(checkpoints.read_text(encoding="utf-8")) if checkpoints.is_file() else {}).items():
        for gap in entry.get("gaps") or []:
            gaps.append((gap.get("start"), qid))
    queue_path = state_dir / "early-signals.json"
    queue = json.loads(queue_path.read_text(encoding="utf-8")) if queue_path.is_file() else []
    open_leads = sorted((row for row in queue if row.get("queue_status") in ("pending", "deferred")),
                        key=lambda row: row.get("first_queued_at") or "")
    inbox_dir = state_dir / "wake-inbox"
    inbox = [json.loads(path.read_text(encoding="utf-8")) for path in sorted(inbox_dir.glob("*.json"))] if inbox_dir.is_dir() else []
    open_inbox = [entry for entry in inbox if entry.get("status") == "open"]
    return {
        "families": dict(sorted(families.items(), key=lambda item: -item[1]["x_pages"])),
        "oldest_gap": min(gaps) if gaps else None, "gap_count": len(gaps),
        "open_no_cve_leads": len(open_leads),
        "oldest_open_no_cve_lead": ({"id": open_leads[0]["id"], "since": open_leads[0].get("first_queued_at")} if open_leads else None),
        "open_inbox_entries": len(open_inbox),
        "oldest_open_inbox_entry": open_inbox[0]["received_at"] if open_inbox else None,
    }


def markdown(result: dict) -> str:
    lines = [f"# Early-detection report ({result['window']})", "",
             f"- Editions: {result['editions']}; early signals: {result['early_signals']} "
             f"({result['no_cve']} without a CVE, {result['named_a_cve']} naming one)",
             "- By discovery type: " + (", ".join(f"{k} {v}" for k, v in sorted(result["by_discovery_type"].items())) or "none"),
             f"- Found only through repost-bot posts: {len(result['bot_only'])}" + (" — " + "; ".join(result["bot_only"][:10]) if result["bot_only"] else ""),
             f"- Original post to first seen (median hours): {result['lead_hours_median']} from {result['lead_hours_samples']} classified signals",
             f"- Verified in a later edition: {len(result['promoted'])} (median {result['promotion_days_median']} days)", "",
             "| Most-cited account | Citations | Denylisted |", "| --- | ---: | --- |"]
    lines += [f"| {row['account']} | {row['citations']} | {'yes' if row['denylisted'] else ''} |" for row in result["top_accounts"]]
    quality = result.get("search_quality")
    if quality:
        lines += ["", "## Search quality", "",
                  "Published leads count early signals (not published-CVE echoes) whose discovery record names the family.", "",
                  "| Family | Queries run | Pages | Posts | X pages | Incomplete/failed | Published leads | X pages per lead |",
                  "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for name, row in quality["families"].items():
            lines.append(f"| {name} | {row['queries_run']} | {row['pages']} | {row['posts']} | {row['x_pages']} | "
                         f"{row['incomplete_or_failed']} | {row['published_leads']} | {row['x_pages_per_published_lead'] or ''} |")
        gap = quality["oldest_gap"]
        lead = quality["oldest_open_no_cve_lead"]
        lines += ["", f"- Unread gaps: {quality['gap_count']}" + (f"; oldest starts {gap[0]} ({gap[1]})" if gap else ""),
                  f"- Open no-CVE leads: {quality['open_no_cve_leads']}" + (f"; oldest {lead['id']} since {lead['since']}" if lead else ""),
                  f"- Open feed-alert inbox entries: {quality['open_inbox_entries']}"
                  + (f"; oldest received {quality['oldest_open_inbox_entry']}" if quality["oldest_open_inbox_entry"] else "")]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--state-dir", type=Path, help="the bot's PT_STATE_DIR, for search-quality figures")
    args = parser.parse_args(argv)
    result = report(days=args.days)
    if args.state_dir:
        result["search_quality"] = search_quality(args.state_dir, result, ROOT, args.days, date.today())
    sys.stdout.write(json.dumps(result, indent=1) + "\n" if args.json else markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
