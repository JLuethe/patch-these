#!/usr/bin/env python3
"""Fetch public discovery feeds into a cache directory. No edition facts are decided here.

The workflow restores the cache from the feed-cache branch, runs this script,
and force-pushes the result back to feed-cache. Nothing is committed to main.
status.json records each source's last_ok time; a source that has not
succeeded for more than 24 hours produces a GitHub Actions warning.

Each row may carry advisory_lines (affected, fixed, notes, extracted_from,
origin, confidence, checked_at), taken only from payloads already fetched: the
GitHub advisory API's version ranges, CISA KEV's vendor/product/required
action/due date, and exact "fixed in"/"before x.y" phrases in a vendor feed
item's own text. No extra pages are fetched.

wake.json lists rows worth an immediate targeted editorial run: new KEV
entries, and new advisory rows matching a product covered in the last 7 days
(see scripts/patchthese/wake.py). woken.json remembers which rows already woke
the routine so none wakes it twice. With --wake-body, the POST body for the
workflow is written to that path when there are wake rows.

Confirmed working, and included:
  cisa-kev              https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json
  msrc                  https://api.msrc.microsoft.com/update-guide/rss
  chrome-releases       https://chromereleases.googleblog.com/feeds/posts/default
  mozilla-security      https://blog.mozilla.org/security/feed/
  cisco-psirt           https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml
  fortinet-psirt        https://filestore.fortinet.com/fortiguard/rss/ir.xml
  palo-alto             https://security.paloaltonetworks.com/rss.xml
  ubuntu-usn            https://ubuntu.com/security/notices/rss.xml
  arch-linux            https://security.archlinux.org/advisory/feed.atom
  jenkins-advisories    https://www.jenkins.io/security/advisories/rss.xml
  github-advisories     https://api.github.com/advisories (reviewed, critical and high)
  hacker-news           https://hn.algolia.com/api/v1/search_by_date

Skipped after a check this session: nginx.org has no advisory feed; Apple's
security-release RSS candidates returned HTML; Mozilla's MFSA feed URL 404s
(the security blog feed is used instead); the Arch tracker JSON has no
publication dates, so the dated Atom feed from the same tracker is used; the
OSV API needs a package name and has no confirmed recent-list endpoint.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from patchthese.feedcache import (  # noqa: E402
    apply_fetched_at,
    hn_cve_years,
    stale_sources,
    update_source_status,
    content_signature,
    new_kev_entries,
    parse_feed_xml,
    parse_github_advisories,
    parse_hn,
    parse_kev,
    dedupe,
    within_window,
)
from patchthese.wake import (  # noqa: E402
    PENDING_WARNING,
    covered_products,
    merge_pending,
    new_rows,
    post_body,
    revised_rows,
    select_wake_rows,
)

USER_AGENT = "patch-these-feed-cache/1.0 (+https://github.com/JLuethe/patch-these)"
FEEDS = (
    ("msrc", "https://api.msrc.microsoft.com/update-guide/rss"),
    ("chrome-releases", "https://chromereleases.googleblog.com/feeds/posts/default"),
    ("mozilla-security", "https://blog.mozilla.org/security/feed/"),
    ("cisco-psirt", "https://sec.cloudapps.cisco.com/security/center/psirtrss20/CiscoSecurityAdvisory.xml"),
    ("fortinet-psirt", "https://filestore.fortinet.com/fortiguard/rss/ir.xml"),
    ("palo-alto", "https://security.paloaltonetworks.com/rss.xml"),
    ("ubuntu-usn", "https://ubuntu.com/security/notices/rss.xml"),
    ("arch-linux", "https://security.archlinux.org/advisory/feed.atom"),
    ("jenkins-advisories", "https://www.jenkins.io/security/advisories/rss.xml"),
)
KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
GITHUB_URLS = (
    "https://api.github.com/advisories?type=reviewed&severity=critical&per_page=50",
    "https://api.github.com/advisories?type=reviewed&severity=high&per_page=50",
)
def hn_urls(now: datetime) -> tuple[str, ...]:
    cutoff = int((now - timedelta(hours=72)).timestamp())
    return (
        *(f"https://hn.algolia.com/api/v1/search_by_date?query=CVE-{year}&tags=story&hitsPerPage=15&numericFilters=created_at_i>{cutoff}" for year in hn_cve_years(now)),
        f"https://hn.algolia.com/api/v1/search_by_date?query=zero-day&tags=story&hitsPerPage=10&numericFilters=created_at_i>{cutoff}",
        f"https://hn.algolia.com/api/v1/search_by_date?query=security%20patch&tags=story&hitsPerPage=10&numericFilters=created_at_i>{cutoff}",
    )
MAX_BYTES = 5_000_000


def fetch(url: str, token: str | None = None, timeout: float = 25) -> bytes:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json, application/atom+xml, application/rss+xml, */*"}
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    request = Request(url, headers=headers)
    with urlopen(request, timeout=timeout) as response:
        payload = response.read(MAX_BYTES + 1)
    if len(payload) > MAX_BYTES:
        raise ValueError(f"response larger than {MAX_BYTES} bytes")
    return payload


def _read_json(path: Path, default):
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


PRODUCTS = ROOT / "data" / "products.json"


def write_wake_file(output: Path, pending: list[dict], new_count: int, covered: list[dict], generated_at: str,
                    delivery: dict | None = None) -> None:
    """wake.json: every row waiting for an accepted webhook, oldest first, plus the last delivery outcome."""
    _write_json(output / "wake.json", {
        "generated_at": generated_at,
        "total": len(pending),
        "new_this_fetch": new_count,
        "oldest_pending_since": pending[0].get("selected_at") if pending else None,
        "delivery": delivery or {},
        "covered_products": [product["id"] for product in covered],
        "rows": pending,
    })


def build_cache(output: Path, *, token: str | None, now: datetime | None = None, fetcher=None,
                products_path: Path = PRODUCTS, wake_body: Path | None = None) -> int:
    fetcher = fetcher or fetch
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    fetched_at = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    collected = []
    ok: list[str] = []
    failed: dict[str, str] = {}

    seen_path = output / "kev-seen.json"
    previous_seen = set(_read_json(seen_path, {"ids": []}).get("ids") or [])
    baseline = not seen_path.is_file()
    kev_items = None
    fresh_kev: list[dict] = []
    try:
        kev_items = parse_kev(json.loads(fetcher(KEV_URL).decode("utf-8")))
        ok.append("cisa-kev")
    except (OSError, HTTPError, URLError, ValueError, json.JSONDecodeError) as error:
        failed["cisa-kev"] = type(error).__name__
        print(f"cisa-kev failed: {type(error).__name__}", file=sys.stderr)
    if kev_items is not None:
        fresh_kev = [] if baseline else new_kev_entries(kev_items, previous_seen)
        collected.extend(within_window(kev_items, now))
        collected.extend(fresh_kev)

    for source, url in FEEDS:
        try:
            collected.extend(parse_feed_xml(fetcher(url), source))
            ok.append(source)
        except (OSError, HTTPError, URLError, ValueError, ET.ParseError) as error:
            failed[source] = type(error).__name__
            print(f"{source} failed: {type(error).__name__}", file=sys.stderr)

    for name, urls, parse, kwargs in (
        ("github-advisories", GITHUB_URLS, parse_github_advisories, {"token": token}),
        ("hacker-news", hn_urls(now), parse_hn, {}),
    ):
        try:
            for url in urls:
                collected.extend(parse(json.loads(fetcher(url, **kwargs).decode("utf-8"))))
            ok.append(name)
        except (OSError, HTTPError, URLError, ValueError, json.JSONDecodeError) as error:
            failed[name] = type(error).__name__
            print(f"{name} failed: {type(error).__name__}", file=sys.stderr)

    latest_path = output / "latest.json"
    previous_latest = _read_json(latest_path, {"items": []}).get("items") or []
    # A source that failed this run keeps its previous rows instead of vanishing.
    collected.extend(item for item in previous_latest if item["source"] in failed)
    windowed = within_window(dedupe(collected), now)
    # Keep a brand-new KEV row even when its dateAdded is older than the window.
    for item in fresh_kev:
        if not any(existing["source"] == item["source"] and existing["id"] == item["id"] for existing in windowed):
            windowed.append(item)
    stamped = apply_fetched_at(windowed, previous_latest, fetched_at)
    latest = {"fetched_at": fetched_at, "window_hours": 72, "items": stamped}

    changed = False
    if content_signature(stamped) != content_signature(previous_latest):
        _write_json(latest_path, latest)
        changed = True
    kev_path = output / "kev-new.json"
    if kev_items is not None:
        kev_new = {"fetched_at": fetched_at, "baseline": baseline, "entries": apply_fetched_at(fresh_kev, [], fetched_at)}
        if fresh_kev or not kev_path.is_file():
            _write_json(kev_path, kev_new)
            changed = True
        seen = {"ids": sorted(item["id"] for item in kev_items)}
        if seen["ids"] != sorted(previous_seen):
            _write_json(seen_path, seen)
            changed = True

    # Wake rows: new KEV entries, and new advisories for products covered this week.
    covered = covered_products(_read_json(products_path, {"products": []}), now.date())
    fresh_advisories = [row for row in new_rows(stamped, previous_latest) if row["source"] not in failed]
    woken = _read_json(output / "woken.json", {"ids": {}}).get("ids") or {}
    pending_path = output / "wake-pending.json"
    pending_file = _read_json(pending_path, {"rows": []})
    pending = pending_file.get("rows") or []
    delivery = pending_file.get("delivery") or {}
    fresh_kev_ids = {item["id"] for item in fresh_kev}
    kev_rows = [row for row in stamped if row["source"] == "cisa-kev" and row["id"] in fresh_kev_ids]
    revised = [row for row in revised_rows(stamped, previous_latest) if row["source"] not in failed]
    # A row already pending is not selected again; a row moves to woken.json only after a webhook accepted it.
    skip = {**woken, **{row["key"]: row.get("selected_at") for row in pending if row.get("key")}}
    wake_rows = select_wake_rows(kev_rows, fresh_advisories, covered, skip, revised=revised)
    pending = merge_pending(pending, wake_rows, fetched_at)
    if len(pending) > PENDING_WARNING:
        message = f"{len(pending)} wake rows are waiting for delivery; check the webhook secrets and the editorial routine"
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning title=Wake backlog::{message}")
        print(f"warning: {message}", file=sys.stderr)
    if pending or pending_path.is_file():
        _write_json(pending_path, {"rows": pending, **({"delivery": delivery} if delivery else {})})
    write_wake_file(output, pending, len(wake_rows), covered, fetched_at, delivery)
    if wake_body is not None:
        if pending:
            _write_json(wake_body, post_body(pending))
        elif wake_body.exists():
            wake_body.unlink()

    status_path = output / "status.json"
    status = update_source_status(_read_json(status_path, {}), ok, failed, fetched_at)
    _write_json(status_path, status)
    stale = stale_sources(status, now)
    for name, last_ok in stale:
        message = f"{name} has not succeeded for more than 24 hours (last_ok {last_ok or 'never'})"
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning title=Stale discovery feed::{message}")
        print(f"warning: {message}", file=sys.stderr)

    print(
        f"ok={len(ok)}; failures={sorted(failed) or 'none'}; stale={[name for name, _ in stale] or 'none'}; "
        f"window_items={len(stamped)}; new_kev={len(fresh_kev)}; wake_rows={len(wake_rows)}; pending={len(pending)}; baseline={baseline}; changed={changed}"
    )
    # Fail only when nothing at all could be fetched, which points at the runner or network.
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "feeds" / "cache", help="Cache directory. The workflow restores it from the feed-cache branch first.")
    parser.add_argument("--dry-run", action="store_true", help="Fetch and print counts without writing the cache.")
    parser.add_argument("--wake-body", type=Path, help="Write the wake POST body here when there are wake rows; remove it otherwise.")
    args = parser.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN") or None
    if args.dry_run:
        scratch = args.output / ".dry-run"
        code = build_cache(scratch, token=token)
        if scratch.exists():
            import shutil
            shutil.rmtree(scratch)
        return code
    return build_cache(args.output, token=token, wake_body=args.wake_body)


if __name__ == "__main__":
    raise SystemExit(main())
