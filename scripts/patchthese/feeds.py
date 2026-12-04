"""Atom feeds with stable entry IDs and real correction timestamps."""
# SPDX-License-Identifier: MIT
from __future__ import annotations

from html import escape
import json
import xml.etree.ElementTree as ET

from .common import ACTIONS, DESCRIPTION, PRIORITIES, exploitation_label, human_date, is_early_signal, ordered_items, social_platform, timestamp, verification_labels

ATOM = "http://www.w3.org/2005/Atom"
ET.register_namespace("", ATOM)


def source_label(source: dict) -> str:
    platform = social_platform(source["url"]) if source["kind"] == "social_report" else None
    return f"{platform} · {source['label']}" if platform else source["label"]


def item_html(item: dict, link: str) -> str:
    """One item as feed HTML: status, summary, action, scope, sources, CVEs and fixes."""
    primary = [source for source in item["sources"] if source["kind"] != "social_report"]
    # Early signals keep their discovery posts; they may be the only source.
    cited = item["sources"] if is_early_signal(item) or not primary else primary
    sources = " · ".join(f'<a href="{escape(source["url"])}">{escape(source_label(source))}</a>' for source in cited)
    status = " · ".join(verification_labels(item)) if is_early_signal(item) else f"{PRIORITIES[item['priority']]} · {ACTIONS[item['action_type']]}"
    evidence = exploitation_label(item)
    if evidence:
        status += f" · {evidence}"
    steps = item.get("steps") or []
    steps_html = ("<ol>" + "".join(f"<li>{escape(step)}</li>" for step in steps) + "</ol>") if steps else ""
    parts = [f'<h2><a href="{escape(link + "#item-" + item["id"])}">{escape(item["product"])}</a></h2><p><strong>{escape(status)}</strong></p><p>{escape(item["summary"])}</p><p><strong>What to do:</strong> {escape(item["action"])}</p>{steps_html}<p><strong>Applies to:</strong> {escape(item["affected"] or "Affected versions not confirmed; check the advisory.")}</p><p><strong>Why:</strong> {escape(item["priority_reason"])}</p><p>{sources}</p>']
    if item["cves"]:
        parts.append('<p><strong>CVEs:</strong> ' + escape(", ".join(item["cves"])) + '</p>')
    if item["fixes"]:
        fixes = []
        for fix in item["fixes"]:
            scope = " / ".join(value for value in [fix["component"], fix["platform"], fix["branch"]] if value)
            identity = f' ({escape(", ".join(fix["cves"]))})' if fix["cves"] else ""
            fixes.append(f'<li>{escape(scope)}: <code>{escape(fix["version"])}</code>{identity}</li>')
        parts.append('<p><strong>Fixed releases:</strong></p><ul>' + "".join(fixes) + '</ul>')
    return "".join(parts)


def build_feed(editions: list[dict], site_url: str, *, audience: str | None = None, feed_path: str = "feed.xml") -> str:
    feed = ET.Element(f"{{{ATOM}}}feed", {"{http://www.w3.org/XML/1998/namespace}lang": "en"})
    def add(parent, name: str, text: str | None = None, **attrs):
        node = ET.SubElement(parent, f"{{{ATOM}}}{name}", attrs)
        node.text = text
        return node
    title = "patch-these" + ({"end_users": " — for everyone", "applications_and_servers": " — apps & servers"}.get(audience, ""))
    add(feed, "id", site_url + "/" + feed_path)
    add(feed, "title", title)
    add(feed, "subtitle", DESCRIPTION)
    add(feed, "updated", max(editions, key=lambda edition: timestamp(edition["updated_at"]))["updated_at"])
    add(feed, "link", rel="self", type="application/atom+xml", href=site_url + "/" + feed_path)
    add(feed, "link", rel="alternate", type="text/html", href=site_url + "/")
    author = add(feed, "author")
    add(author, "name", "patch-these")
    add(feed, "rights", "Creative Commons Attribution 4.0 International")
    for edition in reversed(editions):
        # Early signals first, matching the site; the rest keep urgency order.
        ordered = ordered_items(edition, audience)
        items = [item for item in ordered if is_early_signal(item)] + [item for item in ordered if not is_early_signal(item)]
        if edition["items"] and not items:
            continue
        link = f"{site_url}/digests/{edition['digest_date']}/"
        if audience:
            link += f"?audience={audience}"
        entry = add(feed, "entry")
        add(entry, "id", link)
        add(entry, "title", f"{title} — {human_date(edition['digest_date'])}")
        add(entry, "published", edition["published_at"])
        add(entry, "updated", edition["updated_at"])
        add(entry, "link", rel="alternate", type="text/html", href=link)
        summary = "; ".join(
            f"{item['product']}: {'Not yet verified' if is_early_signal(item) else PRIORITIES[item['priority']] + ' / ' + ACTIONS[item['action_type']]}"
            for item in items
        ) or "No new verified items in this edition."
        add(entry, "summary", summary, type="text")
        blocks = []
        if edition["corrections"]:
            blocks.append("<h2>Corrections</h2><ul>" + "".join(f'<li>{escape(row["summary"])}</li>' for row in edition["corrections"]) + "</ul>")
        early = [item for item in items if is_early_signal(item)]
        if early:
            blocks.append("<h2>Early signals: not yet verified</h2><p>These leads are not confirmed. Do not patch from them.</p>")
        for index, item in enumerate(items):
            if early and index == len(early) and index < len(items):
                blocks.append("<h2>Verified items</h2>")
            blocks.append(item_html(item, link))
        if not items:
            blocks.append("<p>No new verified items in this edition. This does not establish that your software has no outstanding updates.</p>")
        add(entry, "content", "".join(blocks), type="html")
    return ET.tostring(feed, encoding="unicode", xml_declaration=True)


ITEM_FEED_LIMIT = 100


def item_updated_at(edition: dict, item: dict) -> str:
    """Use recorded item corrections, not another item's change, to date an update.

    An edition-wide correction applies to all its items. Older editions may
    have an updated_at with no matching correction; retain that conservative
    fallback rather than inventing an earlier item change time.
    """
    changes = edition.get("corrections", [])
    dates = [edition["published_at"]] + [
        row["at"] for row in changes
        if not row["item_ids"] or item["id"] in row["item_ids"]
    ]
    if not any(timestamp(row["at"]) == timestamp(edition["updated_at"]) for row in changes):
        dates.append(edition["updated_at"])
    return max(dates, key=timestamp)


def item_fingerprint(item: dict) -> str:
    """Reference recheck times alone do not make the finding new again."""
    content = {**item, "sources": [
        {key: value for key, value in source.items() if key != "checked_at"}
        for source in item["sources"]
    ]}
    return json.dumps(content, sort_keys=True, ensure_ascii=False)


def item_feed_records(editions: list[dict]) -> list[dict]:
    """One current finding per stable item id, ordered by its recorded change.

    Keep the first edition's existing entry ID for feed-reader continuity.
    Publication dates are edition publication times; they are not claims about
    when the source post appeared or when the vulnerability was disclosed.
    """
    records: dict[str, dict] = {}
    for edition in sorted(editions, key=lambda row: row["digest_date"]):
        for item in ordered_items(edition):
            key = item["id"]
            fingerprint = item_fingerprint(item)
            record = records.get(key)
            if record is None:
                records[key] = {
                    "id_date": edition["digest_date"],
                    "published_at": edition["published_at"],
                    "updated_at": item_updated_at(edition, item),
                    "edition": edition, "item": item, "fingerprint": fingerprint,
                }
            else:
                if record["fingerprint"] != fingerprint:
                    record["updated_at"] = max(
                        (record["updated_at"], item_updated_at(edition, item)), key=timestamp
                    )
                record.update(edition=edition, item=item, fingerprint=fingerprint)
    return sorted(records.values(), key=lambda record: timestamp(record["updated_at"]), reverse=True)


def build_item_feed(editions: list[dict], site_url: str, *, act_now_only: bool = False, early_signals_only: bool = False, feed_path: str = "feeds/items.xml") -> str:
    """One current Atom entry per item, with stable IDs across daily editions."""
    if act_now_only and early_signals_only:
        raise ValueError("An item feed cannot be both verified Act now and early signals only")
    feed = ET.Element(f"{{{ATOM}}}feed", {"{http://www.w3.org/XML/1998/namespace}lang": "en"})
    def add(parent, name: str, text: str | None = None, **attrs):
        node = ET.SubElement(parent, f"{{{ATOM}}}{name}", attrs)
        node.text = text
        return node
    title = "patch-these — Act now only" if act_now_only else "patch-these — early signals" if early_signals_only else "patch-these — every item"
    add(feed, "id", site_url + "/" + feed_path)
    add(feed, "title", title)
    add(feed, "subtitle", DESCRIPTION)
    add(feed, "updated", max(editions, key=lambda edition: timestamp(edition["updated_at"]))["updated_at"])
    add(feed, "link", rel="self", type="application/atom+xml", href=site_url + "/" + feed_path)
    add(feed, "link", rel="alternate", type="text/html", href=site_url + "/")
    author = add(feed, "author")
    add(author, "name", "patch-these")
    add(feed, "rights", "Creative Commons Attribution 4.0 International")
    records = [record for record in item_feed_records(editions)
               if (not act_now_only or (not is_early_signal(record["item"]) and record["item"]["priority"] == "act_now"))
               and (not early_signals_only or is_early_signal(record["item"]))][:ITEM_FEED_LIMIT]
    for record in records:
        edition, item = record["edition"], record["item"]
        link = f"{site_url}/digests/{edition['digest_date']}/"
        label = "Not yet verified" if is_early_signal(item) else f"{PRIORITIES[item['priority']]} · {ACTIONS[item['action_type']]}"
        permalink = f"{site_url}/digests/{record['id_date']}/#item-{item['id']}"
        entry = add(feed, "entry")
        add(entry, "id", permalink)
        add(entry, "title", f"{label}: {item['product']}")
        add(entry, "published", record["published_at"])
        add(entry, "updated", record["updated_at"])
        add(entry, "link", rel="alternate", type="text/html", href=f"{site_url}/items/{item['id']}/")
        add(entry, "summary", item["action"], type="text")
        note = "<p><strong>Not yet verified.</strong> Do not patch from this lead.</p>" if is_early_signal(item) else ""
        add(entry, "content", note + item_html(item, link), type="html")
    return ET.tostring(feed, encoding="unicode", xml_declaration=True)


def build_json_feed(editions: list[dict], site_url: str, *, feed_path: str = "feed.json") -> str:
    """JSON Feed 1.1 with the same entries as feeds/items.xml. `id` matches the Atom entry id; `url` is the item page."""
    items = []
    for record in item_feed_records(editions)[:ITEM_FEED_LIMIT]:
        edition, item = record["edition"], record["item"]
        link = f"{site_url}/digests/{edition['digest_date']}/"
        early = is_early_signal(item)
        label = "Not yet verified" if early else f"{PRIORITIES[item['priority']]} · {ACTIONS[item['action_type']]}"
        note = "<p><strong>Not yet verified.</strong> Do not patch from this lead.</p>" if early else ""
        items.append({
            "id": f"{site_url}/digests/{record['id_date']}/#item-{item['id']}",
            "url": f"{site_url}/items/{item['id']}/",
            "title": f"{label}: {item['product']}",
            "summary": item["action"],
            "content_html": note + item_html(item, link),
            "date_published": record["published_at"],
            "date_modified": record["updated_at"],
            "tags": [PRIORITIES[item["priority"]]] + (["not-yet-verified"] if early else []) + list(item["cves"]),
        })
    feed = {"version": "https://jsonfeed.org/version/1.1", "title": "patch-these — every item", "description": DESCRIPTION,
            "home_page_url": site_url + "/", "feed_url": site_url + "/" + feed_path, "language": "en",
            "authors": [{"name": "patch-these"}], "items": items}
    return json.dumps(feed, ensure_ascii=False, indent=2) + "\n"
