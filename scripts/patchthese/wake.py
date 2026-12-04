"""Pick feed-cache rows worth waking the editorial routine for. No network.

Two kinds of row wake the routine:

1. kev_new: a CVE that was not in CISA's KEV catalog on the previous fetch.
2. covered_advisory: an advisory row that was not in the previous cache
   snapshot and matches a product covered in an edition from the last
   COVERED_DAYS days (data/products.json appearances).

Matching is deliberately simple, case-insensitive whole-word matching:

- Product match: the first segment of the stable product id (for example
  "nginx" from "nginx-http2") or the full product name appears in the row's
  title or id. Segments shorter than three characters, and generic segments
  such as "apache", "java" or "git" (GENERIC_WORDS), are ignored.
- Vendor match: the row comes from a vendor's own feed (VENDOR_TERMS), and one
  of that vendor's terms appears in the covered product's name or id. A new
  Palo Alto advisory therefore wakes the routine whenever any Palo Alto product
  was covered this week.

Exception: MSRC and Ubuntu publish so many advisories that the vendor match
woke the routine for unrelated rows (a Linux kernel CVE because Visio was
covered). For those sources (NAME_ONLY_SOURCES) there is no vendor match and
no id-segment match: a row wakes the routine only when its title or id names a
covered product. That means one of the product name's distinctive words
(three or more letters, not the vendor's own name and not a generic word such
as "linux", "kernel", "server" or "office") appears as a whole word, or, when
the name has no distinctive word, the whole name without the vendor appears.

3. advisory_revised (since 2026-12-04): a covered-product advisory already in the
   previous snapshot whose content changed under the same id: its title, CVE list
   or advisory lines (for example a new fixed release). Each revision wakes once.

Hacker News rows never wake the routine.

Delivery (since 2026-12-04): selected rows go into wake-pending.json and stay
there until a webhook POST that carried them is accepted (scripts/send_wake.py);
only then do their keys move to woken.json, kept for WOKEN_DAYS days. A failed or
skipped POST leaves them pending for the next fetch, so an alert is not lost by
being marked woken before delivery.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

from datetime import date, datetime, timedelta
import hashlib
import json
import re

COVERED_DAYS = 7
WOKEN_DAYS = 30
WAKE_FILE_LIMIT = 200  # every pending row is listed in wake.json (oldest first); beyond this the oldest are dropped
POST_LIMIT = 25
NO_WAKE_SOURCES = frozenset({"hacker-news", "cisa-kev"})
NAME_ONLY_SOURCES = frozenset({"msrc", "ubuntu-usn"})
GENERIC_WORDS = frozenset({
    "and", "the", "for", "with", "linux", "kernel", "server", "servers", "client", "desktop", "office", "windows",
    "api", "management", "classic", "core", "open", "source", "plus", "security", "cloud", "web", "app", "apps",
    "service", "services", "enterprise", "edition", "update", "http", "https", "plugin", "plugins", "images",
    "image", "system", "systems", "platform", "manager", "agent", "tools", "library", "framework", "online",
    "series", "group", "check", "point", "associates", "software", "products", "devices",
    # Id heads and name words that are also everyday words in advisory titles (added 2026-12-02, after
    # "apache-..." and "java-..." ids woke the routine for unrelated Apache and Java rows).
    "apache", "tls", "type", "cross", "git", "node", "java", "react", "php", "magic", "eye", "hex", "digit", "usa",
    "llama", "gpt", "net", "data", "file", "mail", "auth", "sql", "router", "mcp", "server", "remote", "network",
})
VENDOR_TERMS = {
    "msrc": ("microsoft", "windows", "azure", "exchange", "sharepoint", "office", "outlook"),
    "chrome-releases": ("chrome", "chromium"),
    "mozilla-security": ("mozilla", "firefox", "thunderbird"),
    "cisco-psirt": ("cisco",),
    "fortinet-psirt": ("fortinet", "fortios", "fortigate", "fortiweb", "fortimanager", "fortianalyzer", "forticlient"),
    "palo-alto": ("palo alto", "pan-os", "globalprotect", "prisma"),
    "ubuntu-usn": ("ubuntu", "canonical"),
    "arch-linux": ("arch linux",),
    "jenkins-advisories": ("jenkins",),
}


def row_key(row: dict) -> str:
    return f"{row['source']}:{row['id']}"


def content_fingerprint(row: dict) -> str:
    """What a reader would act on: title, CVEs and advisory lines (their check time excluded)."""
    lines = {key: value for key, value in (row.get("advisory_lines") or {}).items() if key != "checked_at"}
    payload = json.dumps([row.get("title"), sorted(row.get("cves") or []), lines], sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:12]


def wake_key(row: dict) -> str:
    """The woken.json / wake-pending.json key: the row, plus the revision for advisory_revised rows."""
    if row.get("key"):
        return row["key"]
    if row.get("reason") == "advisory_revised":
        return f"{row_key(row)}#rev-{content_fingerprint(row)}"
    return row_key(row)


def _has_word(haystack: str, term: str) -> bool:
    return re.search(rf"(?<![a-z0-9]){re.escape(term)}(?![a-z0-9])", haystack) is not None


def covered_products(index: dict, today: date, *, days: int = COVERED_DAYS) -> list[dict]:
    """Products with an appearance in an edition dated within `days` days of today."""
    cutoff = today - timedelta(days=days)
    covered = []
    for product in index.get("products") or []:
        dates = []
        for appearance in product.get("appearances") or []:
            try:
                dates.append(date.fromisoformat(appearance.get("digest_date") or ""))
            except ValueError:
                continue
        if any(cutoff <= day <= today + timedelta(days=1) for day in dates):
            covered.append({"id": product["id"], "product": product.get("product") or product["id"]})
    return covered


def product_terms(product: dict) -> list[str]:
    """The full product name, plus the id's first segment unless it is short or a generic word."""
    terms = [product["product"].lower()]
    head = product["id"].split("-", 1)[0].lower()
    if len(head) >= 3 and head not in GENERIC_WORDS:
        terms.append(head)
    return list(dict.fromkeys(terms))


def product_name_terms(product: dict, source: str) -> list[str]:
    """Terms that name this product for a NAME_ONLY_SOURCES row."""
    vendor_words = {word for term in VENDOR_TERMS.get(source, ()) for word in term.split()}
    words = re.findall(r"[a-z0-9][a-z0-9.+-]*[a-z0-9]|[a-z0-9]", product["product"].lower())
    distinctive = [word for word in words if len(word) >= 3 and word not in GENERIC_WORDS and word not in vendor_words]
    if distinctive:
        return list(dict.fromkeys(distinctive))
    remainder = " ".join(word for word in words if word not in vendor_words)
    return [remainder] if remainder else []


def match_products(row: dict, covered: list[dict]) -> list[str]:
    """Covered product ids this advisory row matches."""
    text = f"{row.get('title') or ''} {row.get('id') or ''}".lower()
    source = row.get("source") or ""
    if source in NAME_ONLY_SOURCES:
        return [product["id"] for product in covered
                if any(_has_word(text, term) for term in product_name_terms(product, source))]
    vendor_terms = VENDOR_TERMS.get(source, ())
    matched = []
    for product in covered:
        name = f"{product['product']} {product['id'].replace('-', ' ')} {product['id']}".lower()
        if any(_has_word(text, term) for term in product_terms(product)) or any(_has_word(name, term) for term in vendor_terms):
            matched.append(product["id"])
    return matched


def new_rows(current: list[dict], previous: list[dict]) -> list[dict]:
    """Rows not in the previous snapshot. An empty previous snapshot is a baseline: nothing is new."""
    if not previous:
        return []
    seen = {row_key(row) for row in previous}
    return [row for row in current if row_key(row) not in seen]


def revised_rows(current: list[dict], previous: list[dict]) -> list[dict]:
    """Rows present before whose content changed under the same id (a new fixed release, new CVEs, a new title)."""
    before = {row_key(row): content_fingerprint(row) for row in previous}
    return [row for row in current if row_key(row) in before and before[row_key(row)] != content_fingerprint(row)]


def _wake_row(row: dict, reason: str, matched: list[str]) -> dict:
    record = {
        "reason": reason,
        "key": None,
        "source": row["source"],
        "id": row["id"],
        "title": row["title"],
        "url": row["url"],
        "cves": list(row.get("cves") or []),
        "matched_products": matched,
    }
    if row.get("advisory_lines"):
        record["advisory_lines"] = row["advisory_lines"]
    record["key"] = wake_key(record)
    return record


def select_wake_rows(kev_new: list[dict], fresh_advisories: list[dict], covered: list[dict], woken: dict,
                     revised: list[dict] | None = None) -> list[dict]:
    """Wake-worthy rows that have not woken the routine (or are not already pending). KEV rows come first."""
    rows, keys = [], set()
    for row in kev_new:
        key = row_key(row)
        if key not in woken and key not in keys:
            keys.add(key)
            rows.append(_wake_row(row, "kev_new", match_products({**row, "source": ""}, covered)))
    for row in fresh_advisories:
        key = row_key(row)
        if row.get("source") in NO_WAKE_SOURCES or key in woken or key in keys:
            continue
        matched = match_products(row, covered)
        if matched:
            keys.add(key)
            rows.append(_wake_row(row, "covered_advisory", matched))
    for row in revised or []:
        if row.get("source") in NO_WAKE_SOURCES:
            continue
        candidate = _wake_row(row, "advisory_revised", match_products(row, covered))
        key = wake_key(candidate)
        if candidate["matched_products"] and key not in woken and key not in keys:
            keys.add(key)
            rows.append(candidate)
    return rows


def record_woken(woken: dict, rows: list[dict], stamp: str, now: datetime, *, days: int = WOKEN_DAYS) -> dict:
    """Add these rows to woken.json's ids and drop entries older than `days`."""
    cutoff = now - timedelta(days=days)
    kept = {}
    for key, when in (woken or {}).items():
        try:
            if datetime.fromisoformat(when.replace("Z", "+00:00")) >= cutoff:
                kept[key] = when
        except (AttributeError, ValueError):
            continue
    for row in rows:
        kept.setdefault(wake_key(row), stamp)
    return {key: kept[key] for key in sorted(kept)}


def post_body(rows: list[dict], *, limit: int = POST_LIMIT) -> dict:
    """The JSON body the workflow POSTs: short fields, at most `limit` rows, oldest pending first.

    `total` is every pending row; when it is larger than the rows sent, the routine reads
    the rest from wake.json on the feed-cache branch.
    """
    short = lambda value, size: value if value is None or len(value) <= size else value[: size - 1] + "…"
    return {
        "reason": "feed",
        "total": len(rows),
        "rows": [
            {
                "key": wake_key(row),
                "reason": row["reason"],
                "source": row["source"],
                "id": short(row["id"], 120),
                "title": short(row["title"], 160),
                "url": row["url"],
                "cves": row["cves"][:5],
                "matched_products": row["matched_products"][:5],
            }
            for row in rows[:limit]
        ],
    }


def merge_pending(pending: list[dict], new: list[dict], selected_at: str, *, limit: int = WAKE_FILE_LIMIT) -> tuple[list[dict], list[dict]]:
    """Append newly selected rows to the pending queue (oldest first). Returns (pending, dropped beyond `limit`)."""
    keys = {wake_key(row) for row in pending}
    merged = list(pending)
    for row in new:
        key = wake_key(row)
        if key not in keys:
            keys.add(key)
            merged.append({**row, "key": key, "selected_at": selected_at})
    dropped = merged[:-limit] if len(merged) > limit else []
    return merged[-limit:], dropped


def acknowledge(pending: list[dict], woken: dict, delivered_keys: set[str], stamp: str, now: datetime) -> tuple[list[dict], dict]:
    """Move rows a webhook accepted from pending to woken."""
    delivered = [row for row in pending if wake_key(row) in delivered_keys]
    remaining = [row for row in pending if wake_key(row) not in delivered_keys]
    return remaining, record_woken(woken, delivered, stamp, now)
