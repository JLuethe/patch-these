#!/usr/bin/env python3
"""Extra read-only discovery sources and the early-signal promotion check.

Everything here is a lead, never an edition fact. Nothing writes to the repository:
output goes to $PT_STATE_DIR (default /workspace/pt-state).

  promote      early signals in recent editions: promote when KEV or a vendor
               advisory row in the feed cache matches; flag "no confirmation"
               after 72 hours.                              -> early-promotion.json
  external     Hacker News, Lobsters and public Telegram channels,
               keyword matched (no accounts).                -> extra-external.json
  github       merged security-labelled PRs and "fix CVE-" commits in widely
               used repos (public search; GITHUB_TOKEN is used only when set,
               and never printed).                           -> extra-github.json
  cve-delta    cvelistV5 delta feed: spikes in new CVE records and in CNAs
               publishing many at once.                      -> extra-cve-delta.json
  changelogs   release feeds of widely used software that look security-only.
                                                              -> extra-changelogs.json
  packs        Bluesky starter-pack members as watchlist suggestions (never
               added automatically).                          -> extra-bsky-packs.json
  feedly       weekly, no account: Feedly subscriber count per feed, appended to
               feedly-history.jsonl (not part of `all`).    -> extra-feedly.json
  all          every command above except feedly; one failing source never stops the rest.

Every row says it is not yet verified. Feed fetches are best effort: a source
that fails is listed under "errors" and the exit code stays 0.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

import source_failures

ROOT = Path(__file__).resolve().parents[1]
UA = "patch-these-extra-signals/1 (+https://github.com/JLuethe/patch-these)"
CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.I)
NO_CONFIRMATION_HOURS = 72
NOTE = "Lead only, not yet verified."


class FetchError(Exception):
    pass


def state_dir() -> Path:
    path = Path(os.environ.get("PT_STATE_DIR", "/workspace/pt-state"))
    path.mkdir(parents=True, exist_ok=True)
    return path


def now() -> datetime:
    return datetime.now(timezone.utc)


def iso(when: datetime) -> str:
    return when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def http_text(url: str, github: bool = False) -> str:
    """GET text. Tests replace this function."""
    headers = {"User-Agent": UA, "Accept": "*/*"}
    token = os.environ.get("GITHUB_TOKEN")
    if github and token:
        headers["Authorization"] = "Bearer " + token
    try:
        with urlopen(Request(url, headers=headers), timeout=25) as response:
            return response.read().decode("utf-8", "replace")
    except HTTPError as error:
        raise FetchError(f"HTTP {error.code}") from None
    except (URLError, TimeoutError, OSError) as error:
        raise FetchError(type(error).__name__) from None


def http_json(url: str, github: bool = False):
    try:
        return json.loads(http_text(url, github))
    except ValueError:
        raise FetchError("bad JSON") from None


def load_config(root: Path = ROOT) -> dict:
    return json.loads((root / "social" / "extra_sources.json").read_text(encoding="utf-8"))


def remember(outcomes: dict[str, str | None]) -> dict:
    """Record source outcomes in $PT_STATE_DIR/failures.json. A ledger error does not stop the run."""
    try:
        return source_failures.apply(outcomes)
    except (OSError, ValueError) as error:
        return {"new": [], "resolved": [], "ongoing": [], "error": type(error).__name__}


def keyword_hits(text: str, keywords: list[str]) -> list[str]:
    low = (text or "").lower()
    hits = [k for k in keywords if re.search(rf"(?<![a-z0-9]){re.escape(k.lower())}(?![a-z0-9])", low)]
    if CVE_RE.search(text or ""):
        hits.append("CVE")
    return hits


def strip_tags(markup: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup or ""))).strip()


def row(source: str, url: str, title: str, when: str | None, hits: list[str], **extra) -> dict:
    return {"source": source, "url": url, "title": (title or "")[:240], "published": when, "matched": hits,
            "cves": sorted({c.upper() for c in CVE_RE.findall(title or "")}), "note": NOTE, **extra}


# ---------- 7. promotion check ----------

def edition_early_signals(root: Path, days: int, today: date) -> list[dict]:
    found: dict[str, dict] = {}
    for path in sorted((root / "data").glob("20??-??-??.json")):
        try:
            day = date.fromisoformat(path.stem)
        except ValueError:
            continue
        if day < today - timedelta(days=days):
            continue
        edition = json.loads(path.read_text(encoding="utf-8"))
        for item in edition.get("items", []):
            if item.get("verification") == "early_signal":
                previous = found.get(item["id"])
                found[item["id"]] = {"id": item["id"], "product": item.get("product") or item["id"],
                                     "cves": item.get("cves") or [], "digest_date": edition.get("digest_date"),
                                     "published_at": previous["published_at"] if previous else edition.get("published_at")}
            else:
                found.pop(item["id"], None)  # verified (or otherwise changed) in a later edition
    return list(found.values())


def feed_cache_file(root: Path, name: str, default):
    local = root / "feeds" / "cache" / name
    try:
        if local.is_file():
            return json.loads(local.read_text(encoding="utf-8"))
        text = subprocess.run(["git", "-C", str(root), "show", f"origin/feed-cache:{name}"], check=True,
                              capture_output=True, text=True).stdout
        return json.loads(text)
    except (OSError, subprocess.CalledProcessError, ValueError):
        return default


def promotion_report(signals: list[dict], kev: set[str], rows: list[dict], first_seen: dict, at: datetime) -> list[dict]:
    """Say, per early signal, whether KEV or a vendor-feed/advisory row now matches it."""
    from patchthese.feedcache import VENDOR_FEEDS
    from patchthese.wake import match_products
    out = []
    for signal in signals:
        cves = {c.upper() for c in signal["cves"]}
        confirmations = []
        for cve in sorted(cves & kev):
            confirmations.append({"kind": "kev", "cve": cve})
        covered = [{"id": signal["id"], "product": signal["product"]}]
        for r in rows:
            by_cve = cves & {c.upper() for c in r.get("cves") or []}
            by_product = r.get("source") in VENDOR_FEEDS and bool(match_products(r, covered))
            if (by_cve and r.get("source") not in ("hacker-news",)) or by_product:
                confirmations.append({"kind": "advisory", "source": r["source"], "url": r["url"], "title": r["title"],
                                      "match": "cve" if by_cve else "product"})
        started = parse_time(first_seen.get(signal["id"])) or parse_time(signal.get("published_at")) or at
        age = (at - started).total_seconds() / 3600
        strong = [c for c in confirmations if c["kind"] == "kev" or c.get("match") == "cve"]
        if strong:
            status = "promote_candidate"
        elif confirmations:
            status = "advisory_for_product"
        elif age >= NO_CONFIRMATION_HOURS:
            status = "no_confirmation"
        else:
            status = "waiting"
        out.append({"id": signal["id"], "product": signal["product"], "cves": sorted(cves), "age_hours": round(age, 1),
                    "status": status, "confirmations": confirmations[:5],
                    "note": "A match is a pointer. Open the primary source before promoting. promote_candidate means KEV or an advisory row names the same CVE; advisory_for_product matches the product name only and can be unrelated."})
    return out


def cmd_promote(cfg: dict, root: Path = ROOT, at: datetime | None = None) -> dict:
    at = at or now()
    signals = edition_early_signals(root, 14, at.date())
    kev = set((feed_cache_file(root, "kev-seen.json", {}) or {}).get("ids", []))
    latest = feed_cache_file(root, "latest.json", [])
    rows = latest.get("items", []) if isinstance(latest, dict) else latest
    path = state_dir() / "early-first-seen.json"
    first_seen = json.loads(path.read_text()) if path.is_file() else {}
    for signal in signals:
        first_seen.setdefault(signal["id"], signal.get("published_at") or iso(at))
    path.write_text(json.dumps(first_seen, indent=1) + "\n")
    report = promotion_report(signals, kev, rows, first_seen, at)
    return {"generated_at": iso(at), "early_signals": report,
            "summary": {s: sum(1 for r in report if r["status"] == s) for s in ("promote_candidate", "advisory_for_product", "no_confirmation", "waiting")},
            "source_failures": remember({})}


# ---------- 10, 17. Hacker News, Lobsters, Telegram ----------

def hn_rows(cfg: dict, since: datetime, errors: dict, outcomes: dict) -> list[dict]:
    out, seen = [], set()
    for query in cfg["hacker_news"]["queries"]:
        source = "hacker-news:" + query
        url = ("https://hn.algolia.com/api/v1/search_by_date?tags=story&hitsPerPage=40&numericFilters="
               f"created_at_i>{int(since.timestamp())}&query={quote(query)}")
        try:
            hits = http_json(url).get("hits", [])
        except FetchError as error:
            errors[source] = str(error)
            outcomes[source] = str(error)
            continue
        outcomes[source] = None
        for hit in hits:
            if hit.get("objectID") in seen or (hit.get("points") or 0) < cfg["hacker_news"]["min_points"]:
                continue
            seen.add(hit.get("objectID"))
            title = hit.get("title") or ""
            matched = keyword_hits(title, cfg["keywords"])
            if matched:
                out.append(row("hacker-news", f"https://news.ycombinator.com/item?id={hit['objectID']}", title,
                               hit.get("created_at"), matched, points=hit.get("points"), comments=hit.get("num_comments")))
    return out


def lobsters_rows(cfg: dict, since: datetime, errors: dict, outcomes: dict) -> list[dict]:
    out = []
    for tag in cfg["lobsters"]["tags"]:
        source = "lobsters:" + tag
        try:
            stories = http_json(f"https://lobste.rs/t/{quote(tag)}.json")
        except FetchError as error:
            errors[source] = str(error)
            outcomes[source] = str(error)
            continue
        outcomes[source] = None
        for story in stories:
            when = parse_time(story.get("created_at"))
            text = f"{story.get('title', '')} {story.get('description_plain', '') or ''}"
            matched = keyword_hits(text, cfg["keywords"])
            if when and when >= since and matched:
                out.append(row("lobsters", story.get("comments_url") or story.get("url"), story.get("title"),
                               iso(when), matched, points=story.get("score")))
    return out


def atom_entries(text: str) -> list[dict]:
    root = ET.fromstring(text)
    out = []
    for node in root.iter():
        if node.tag.split("}")[-1] not in ("entry", "item"):
            continue
        fields = {}
        for child in node:
            name = child.tag.split("}")[-1]
            if name == "link":
                fields.setdefault("link", child.get("href") or (child.text or ""))
            elif name in ("title", "updated", "published", "pubDate", "content", "description", "summary"):
                fields.setdefault(name, child.text or "")
        out.append({"title": strip_tags(fields.get("title", "")), "link": fields.get("link", ""),
                    "when": fields.get("updated") or fields.get("published") or fields.get("pubDate"),
                    "text": strip_tags(fields.get("content") or fields.get("summary") or fields.get("description") or "")})
    return out


TG_POST = re.compile(r'data-post="([^"]+)".*?<div class="tgme_widget_message_text[^"]*"[^>]*>(.*?)</div>.*?<time[^>]*datetime="([^"]+)"', re.S)


def telegram_posts(page: str) -> list[dict]:
    return [{"post": post, "text": strip_tags(text), "when": when} for post, text, when in TG_POST.findall(page)]


def telegram_rows(cfg: dict, since: datetime, errors: dict, outcomes: dict) -> list[dict]:
    out = []
    for channel in cfg["telegram"]["channels"]:
        source = "telegram:" + channel
        try:
            page = http_text(f"https://t.me/s/{quote(channel)}")
        except FetchError as error:
            errors[source] = str(error)
            outcomes[source] = str(error)
            continue
        posts = telegram_posts(page)
        if not posts:
            errors[source] = "no public posts parsed"
        outcomes[source] = errors.get(source)
        for post in posts:
            when = parse_time(post["when"])
            matched = keyword_hits(post["text"], cfg["keywords"])
            if when and when >= since and matched:
                out.append(row(f"telegram:{channel}", f"https://t.me/{post['post']}", post["text"], iso(when), matched))
    return out


def cmd_external(cfg: dict, hours: int = 6) -> dict:
    since = now() - timedelta(hours=hours)
    errors: dict = {}
    outcomes: dict[str, str | None] = {}
    rows = (hn_rows(cfg, since, errors, outcomes) + lobsters_rows(cfg, since, errors, outcomes)
            + telegram_rows(cfg, since, errors, outcomes))
    return {"generated_at": iso(now()), "since": iso(since), "rows": rows, "errors": errors,
            "source_failures": remember(outcomes)}


# ---------- 8. GitHub silent fixes ----------

def cmd_github(cfg: dict, hours: int = 24) -> dict:
    settings = cfg["github_silent_fix"]
    since = (now() - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    errors: dict = {}
    outcomes: dict[str, str | None] = {}
    found: list[dict] = []
    queries = {
        "security_pr": f"https://api.github.com/search/issues?q={quote('is:pr is:merged label:security merged:>' + since)}&sort=updated&per_page=30",
        "fix_cve_commit": f"https://api.github.com/search/commits?q={quote('\"fix CVE-\" committer-date:>' + since)}&sort=committer-date&per_page=30",
    }
    for name, url in queries.items():
        source = "github:" + name
        try:
            payload = http_json(url, github=True)
        except FetchError as error:
            errors[name] = str(error)
            outcomes[source] = str(error)
            continue
        outcomes[source] = None
        for item in payload.get("items", []):
            if name == "security_pr":
                repo = item["repository_url"].rsplit("repos/", 1)[-1]
                title, link, when = item.get("title", ""), item.get("html_url", ""), item.get("closed_at")
            else:
                repo = (item.get("repository") or {}).get("full_name", "")
                title = (item.get("commit") or {}).get("message", "").splitlines()[0] if item.get("commit") else ""
                link, when = item.get("html_url", ""), ((item.get("commit") or {}).get("committer") or {}).get("date")
            found.append(row("github:" + name, link, f"{repo}: {title}", when, [name], repo=repo))
    cache_path = state_dir() / "github-stars.json"
    cache = json.loads(cache_path.read_text()) if cache_path.is_file() else {}
    stars: dict[str, int] = {}
    kept = []
    star_error = None
    for entry in found:
        repo = entry["repo"]
        if repo not in stars and repo in cache:
            stars[repo] = cache[repo]
        if repo not in stars:
            if len(stars) >= settings["max_repos_checked"] or errors.get("rate_limited"):
                continue
            try:
                stars[repo] = cache[repo] = int(http_json(f"https://api.github.com/repos/{repo}", github=True).get("stargazers_count", 0))
            except FetchError as error:
                message = "GitHub rate limit; set GITHUB_TOKEN for 5,000 calls an hour" if "40" in str(error) else str(error)
                errors["rate_limited" if "403" in str(error) or "429" in str(error) else "repo:" + repo] = message
                star_error = star_error or message
                stars[repo] = -1
        entry["stars"] = stars[repo]
        if stars[repo] >= settings["min_stars"]:
            kept.append(entry)
    if star_error or errors.get("rate_limited"):
        outcomes["github:stars"] = errors.get("rate_limited") or star_error
    elif found:
        outcomes["github:stars"] = None
    cache_path.write_text(json.dumps(cache) + "\n")
    return {"generated_at": iso(now()), "rows": kept, "repos_checked": len(stars), "errors": errors,
            "source_failures": remember(outcomes),
            "note": "Draft GitHub security advisories are private and cannot be watched."}


# ---------- 9. CVE reservation and CNA spikes ----------

def cna_of(record: dict) -> str:
    meta = record.get("cveMetadata") or {}
    return meta.get("assignerShortName") or meta.get("assignerOrgId") or "unknown"


def cmd_cve_delta(cfg: dict) -> dict:
    settings = cfg["cve_delta"]
    errors: dict = {}
    try:
        delta = http_json("https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/delta.json")
    except FetchError as error:
        return {"generated_at": iso(now()), "errors": {"delta": str(error)}, "cnas": [], "spikes": [],
                "source_failures": remember({"cve-delta": str(error)})}
    new = delta.get("new") or []
    sampled: dict[str, list[str]] = {}
    for entry in new[: settings["fetch_records"]]:
        try:
            record = http_json(entry["githubLink"])
        except (FetchError, KeyError) as error:
            errors[entry.get("cveId", "?")] = str(error)
            continue
        sampled.setdefault(cna_of(record), []).append(entry["cveId"])
    cnas = sorted(({"cna": cna, "sampled_new": len(ids), "examples": ids[:5]} for cna, ids in sampled.items()),
                  key=lambda r: -r["sampled_new"])
    total = sum(len(v) for v in sampled.values())
    spikes = [f"{r['cna']} published {r['sampled_new']} of the {total} sampled new records"
              for r in cnas if r["sampled_new"] >= settings["cna_spike_min"] and r["cna"] not in settings.get("routine_cnas", [])]
    if len(new) >= settings["total_spike_min"]:
        spikes.append(f"{len(new)} new CVE records in one delta (threshold {settings['total_spike_min']})")
    return {"generated_at": iso(now()), "delta_fetched": delta.get("fetchTime"), "new_records": len(new),
            "updated_records": len(delta.get("updated") or []), "sampled": sum(len(v) for v in sampled.values()),
            "cnas": cnas[:10], "spikes": spikes, "errors": errors, "source_failures": remember({"cve-delta": None}),
            "note": "A CNA spike means a vendor is publishing or reserving many ids at once: look for an upcoming bulk disclosure. " + NOTE}


# ---------- 11. changelog watch ----------

def looks_security_only(title: str, text: str, words: list[str]) -> bool:
    low = f"{title} {text}".lower()
    if not any(w in low for w in words):
        return False
    if re.search(r"\b(security|vulnerabilit\w*|cve-\d+)\b[^.]{0,40}\b(release|fix|fixes|update|patch)", low) or "security release" in low:
        return True
    return len(text) < 400 and any(w in low for w in words)


def cmd_changelogs(cfg: dict, hours: int = 48) -> dict:
    since = now() - timedelta(hours=hours)
    errors: dict = {}
    outcomes: dict[str, str | None] = {}
    rows = []
    for feed in cfg["changelogs"]["feeds"]:
        source = "changelog:" + feed["name"]
        try:
            entries = atom_entries(http_text(feed["url"]))
        except (FetchError, ET.ParseError) as error:
            message = str(error) if isinstance(error, FetchError) else "bad XML"
            errors[feed["name"]] = message
            outcomes[source] = message
            continue
        outcomes[source] = None
        for entry in entries[:10]:
            when = parse_time(entry["when"])
            if when and when >= since and looks_security_only(entry["title"], entry["text"], cfg["changelogs"]["security_words"]):
                rows.append(row("changelog:" + feed["name"], entry["link"], f"{feed['name']} {entry['title']}", iso(when),
                                ["security-only wording"], product=feed["name"]))
    return {"generated_at": iso(now()), "since": iso(since), "rows": rows, "errors": errors,
            "source_failures": remember(outcomes)}


# ---------- 15. Bluesky starter packs ----------

def cmd_packs(cfg: dict, root: Path = ROOT) -> dict:
    settings = cfg["bluesky_starter_packs"]
    known = set()
    try:
        watch = json.loads((root / "social" / "watchlist.json").read_text(encoding="utf-8"))
        known = {a.get("handle", "").lower() for a in (watch.get("bluesky") or {}).get("accounts", [])}
    except (OSError, ValueError):
        pass
    errors: dict = {}
    outcomes: dict[str, str | None] = {}
    members: dict[str, dict] = {}
    list_error = None
    tried_lists = False
    base = "https://public.api.bsky.app/xrpc/"
    for query in settings["queries"]:
        source = "packs:" + query
        try:
            packs = http_json(f"{base}app.bsky.graph.searchStarterPacks?limit={settings['limit_per_query']}&q={quote(query)}").get("starterPacks", [])
        except FetchError as error:
            errors["search:" + query] = str(error)
            outcomes[source] = str(error)
            continue
        outcomes[source] = None
        for pack in packs:
            list_uri = (pack.get("record") or {}).get("list") or (pack.get("list") or {}).get("uri")
            if not list_uri:
                continue
            try:
                items = http_json(f"{base}app.bsky.graph.getList?limit=100&list={quote(list_uri, safe='')}").get("items", [])
            except FetchError as error:
                errors["list:" + list_uri] = str(error)
                list_error = list_error or str(error)
                continue
            tried_lists = True
            for item in items:
                profile = item.get("subject") or {}
                handle = (profile.get("handle") or "").lower()
                if handle and handle not in known:
                    entry = members.setdefault(handle, {"handle": handle, "name": profile.get("displayName"), "packs": 0})
                    entry["packs"] += 1
    if list_error:
        outcomes["packs:lists"] = list_error
    elif tried_lists:
        outcomes["packs:lists"] = None
    ranked = sorted(members.values(), key=lambda r: (-r["packs"], r["handle"]))[:40]
    return {"generated_at": iso(now()), "suggestions": ranked, "errors": errors,
            "source_failures": remember(outcomes),
            "note": "Suggestions only. Check an account with a real lookup and a first-hand security record before adding it to social/watchlist.json."}


# ---------- Feedly subscriber check (weekly, no account) ----------

FEEDS_TO_CHECK = ("feed.xml", "feeds/items.xml", "feeds/act-now.xml")


def cmd_feedly(cfg: dict, site: str = "https://jluethe.github.io/patch-these") -> dict:
    """Public Feedly feed lookup. No login: an unknown feed answers with an empty list or 404."""
    errors: dict = {}
    outcomes: dict[str, str | None] = {}
    feeds = []
    for path in FEEDS_TO_CHECK:
        source = "feedly:" + path
        url = f"{site}/{path}"
        try:
            payload = http_json("https://cloud.feedly.com/v3/feeds/" + quote("feed/" + url, safe=""))
        except FetchError as error:
            if "404" in str(error):
                feeds.append({"feed": url, "subscribers": None, "indexed": False})
                outcomes[source] = None  # an unknown feed is a normal answer, not a source failure
            else:
                errors[path] = str(error)
                outcomes[source] = str(error)
            continue
        info = payload[0] if isinstance(payload, list) and payload else payload if isinstance(payload, dict) else None
        feeds.append({"feed": url, "indexed": bool(info), "subscribers": (info or {}).get("subscribers")})
        outcomes[source] = None
    result = {"generated_at": iso(now()), "feeds": feeds, "errors": errors, "source_failures": remember(outcomes)}
    history = state_dir() / "feedly-history.jsonl"
    with history.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(result) + "\n")
    return result


COMMANDS = {"promote": ("early-promotion.json", cmd_promote), "external": ("extra-external.json", cmd_external),
            "github": ("extra-github.json", cmd_github), "cve-delta": ("extra-cve-delta.json", cmd_cve_delta),
            "changelogs": ("extra-changelogs.json", cmd_changelogs), "packs": ("extra-bsky-packs.json", cmd_packs),
            "feedly": ("extra-feedly.json", cmd_feedly)}
WEEKLY = {"feedly"}


def summary(name: str, result: dict) -> str:
    errors = result.get("errors") or {}
    if name == "promote":
        s = result["summary"]
        base = f"{s['promote_candidate']} promote candidates, {s['advisory_for_product']} with a same-product vendor advisory, {s['no_confirmation']} with no confirmation after {NO_CONFIRMATION_HOURS} h, {s['waiting']} waiting"
    elif name == "cve-delta":
        base = f"{result.get('new_records', 0)} new records, spikes: {result.get('spikes') or 'none'}"
    elif name == "feedly":
        base = "; ".join(f"{f['feed'].rsplit('/', 1)[-1]}: {'not indexed' if not f['indexed'] else str(f['subscribers']) + ' subscribers'}" for f in result["feeds"])
    elif name == "packs":
        base = f"{len(result['suggestions'])} watchlist suggestions"
    else:
        base = f"{len(result['rows'])} rows"
    fail = result.get("source_failures") or {}
    notes = []
    if fail.get("new"):
        notes.append("new failures: " + ", ".join(entry["source"] for entry in fail["new"]))
    if fail.get("resolved"):
        notes.append("resolved: " + ", ".join(entry["source"] for entry in fail["resolved"]))
    if fail.get("ongoing"):
        notes.append(f"{len(fail['ongoing'])} ongoing")
    suffix = f"; errors: {sorted(errors)}" if errors else ""
    if notes:
        suffix += "; " + "; ".join(notes)
    return f"{name}: {base}" + suffix


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=[*COMMANDS, "all"])
    args = parser.parse_args(argv)
    cfg = load_config()
    for name in ([n for n in COMMANDS if n not in WEEKLY] if args.command == "all" else [args.command]):
        filename, fn = COMMANDS[name]
        try:
            result = fn(cfg)
        except Exception as error:  # one source must never stop the rest
            message = f"{type(error).__name__}: {error}"
            result = {"generated_at": iso(now()), "rows": [], "errors": {"run": message},
                      "source_failures": remember({f"{name}:run": message})}
            print(f"{name}: failed ({message})")
            (state_dir() / filename).write_text(json.dumps(result, indent=1) + "\n")
            continue
        cleared = remember({f"{name}:run": None})
        if result.get("source_failures"):
            result["source_failures"] = source_failures.combine(result["source_failures"], cleared)
        else:
            result["source_failures"] = cleared
        (state_dir() / filename).write_text(json.dumps(result, indent=1) + "\n")
        print(summary(name, result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
