"""social/queries.json: the early-signal scan's families, budgets and per-platform queries."""
import json
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
QUERIES = json.loads((ROOT / "social" / "queries.json").read_text(encoding="utf-8"))
WATCHLIST = json.loads((ROOT / "social" / "watchlist.json").read_text(encoding="utf-8"))
FAMILIES = QUERIES["families"]
REQUIRED_FAMILIES = {
    "zero_day": {"0day", '"0-day"', '"zero-day"', "zeroday"},
    "auth": {'"auth bypass"', '"authentication bypass"', '"authorization bypass"', '"account takeover"'},
    "execution": {'"remote code execution"', '"unauthenticated RCE"', '"command injection"', '"SQL injection"'},
    "file_request": {'"arbitrary file read"', '"arbitrary file write"', '"path traversal"', "SSRF"},
    "privilege": {'"privilege escalation"', '"sandbox escape"', '"container escape"'},
    "exploitation": {'"suspected exploitation"', '"exploitation attempts"', '"actively exploited"', '"in the wild"',
                     '"exploited in the wild"', '"mass exploitation"'},
    "new_exploitability": {'"exploit released"', '"public exploit"', '"patch bypass"', '"PoC released"', '"proof of concept"'},
    "early_disclosure": {'"CVE pending"', '"no CVE"', "unpatched", '"vendor notified"'},
    "advisory_allowance": {'"security advisory"'},
    "teaser": {'"details soon"', '"writeup soon"', '"coordinated disclosure"', '"responsible disclosure"', '"disclosure timeline"',
               '"pre-auth"', "preauth"},
    "scanning": {'"scanning activity"', '"mass scanning"', '"exploitation activity"', "honeypot", '"started scanning"'},
    "pre_cve_ids": {'"ZDI-CAN"', "GHSA", "EUVD", '"CVE requested"'},
    "firsthand": {"\"we're seeing\"", '"we are seeing"', '"our honeypots"', '"in our logs"', '"IR engagement"',
                  '"observed exploitation"', '"seeing exploitation"'},
    "silent_fix": {'"silently patched"', '"silent fix"', '"quietly patched"', '"out-of-band"', '"emergency patch"',
                   '"emergency update"', "hotfix"},
    "edge_exploitation": {"Ivanti", "NetScaler", "Citrix", "FortiGate", "FortiOS", '"PAN-OS"', "GlobalProtect", "SonicWall",
                          '"Cisco ASA"', '"BIG-IP"', "Juniper", '"Check Point"', "MOVEit", "Confluence", "ScreenConnect",
                          "CrushFTP", "Zimbra", "Veeam"},
    "catchup": {"CVE"},
}


def all_terms():
    return {term for family in FAMILIES.values() for term in family["terms"]}


def test_every_planned_family_and_term_is_present():
    assert set(FAMILIES) == set(REQUIRED_FAMILIES)
    for name, terms in REQUIRED_FAMILIES.items():
        assert set(FAMILIES[name]["terms"]) == terms, name
        assert FAMILIES[name]["label"]


def test_noisy_terms_are_out_of_the_core_scan():
    assert not {"breach", "KEV", '"patch now"'} & all_terms()
    for query in QUERIES["x"]["queries"]:
        assert not re.search(r"\bbreach\b|\bKEV\b|patch now", query["query"], re.I), query["id"]
    assert set(QUERIES["rules"]["removed_from_core_scan"]) == {"breach", "KEV", '"patch now"'}


def test_no_engagement_minimum_no_cve_year_filter_and_latest_ordering():
    rules = QUERIES["rules"]
    assert rules["engagement_minimum"] is None and rules["cve_year_filter"] is None
    assert rules["ordering"] == "latest" and QUERIES["bluesky"]["sort"] == "latest"
    assert QUERIES["x"]["mode"] == "Latest" and QUERIES["x"]["sort_order"] == "recency"
    text = json.dumps(QUERIES)
    assert not re.search(r"CVE-20\d\d", text)
    assert "min_faves" not in text and "min_retweets" not in text and "min_replies" not in text


@pytest.mark.parametrize("name", ["early_disclosure", "zero_day", "new_exploitability", "teaser", "scanning",
                                  "firsthand", "silent_fix", "edge_exploitation", "pre_cve_ids"])
def test_ambiguous_families_are_contextual(name):
    family = FAMILIES[name]
    assert family["contextual"] is True and family["context_terms"] and family["note"]
    query = next(q for q in QUERIES["x"]["queries"] if q["family"] == name)["query"]
    assert all(term in query for term in family["context_terms"])


def test_x_has_one_or_query_per_family_and_stays_in_budget():
    x = QUERIES["x"]
    queries = x["queries"]
    assert [q["family"] for q in queries] == list(FAMILIES)
    assert len({q["id"] for q in queries}) == len(queries)
    for query in queries:
        omitted = set(query.get("omit_terms", []))
        assert not omitted or query["omit_reason"]
        for term in set(FAMILIES[query["family"]]["terms"]) - omitted:
            assert term in query["query"], (query["id"], term)
        assert 1 <= query["max_pages"] <= QUERIES["rules"]["page_ceiling"]
        assert len(query["query"]) <= 512
    watch = WATCHLIST["x"]["max_pages"] * len(WATCHLIST["x"]["queries"])
    assert sum(q["max_pages"] for q in queries) + watch + x["backfill_pages_per_run"] <= x["max_calls_per_run"] <= 60


def test_x_daily_worst_case_stays_under_800_with_headroom():
    """12 runs a day (every 2 hours) at the per-run cap, and the ledger stops scans at daily_cap - daily_reserve."""
    x = QUERIES["x"]
    assert 12 * x["max_calls_per_run"] <= x["daily_cap"] - x["daily_reserve"]
    assert x["daily_cap"] <= 800 <= x["x_daily_limit"] - 200


def test_noisy_x_families_skip_replies_and_every_family_drops_repost_bots():
    by_family = {q["family"]: q for q in QUERIES["x"]["queries"]}
    for name in ("zero_day", "exploitation", "privilege", "new_exploitability", "teaser", "scanning",
                 "firsthand", "silent_fix", "edge_exploitation"):
        assert "-is:reply" in by_family[name]["query"], name
    assert '"in the wild"' in by_family["exploitation"]["omit_terms"]
    assert all(query.get("apply_denylist") is True for query in QUERIES["x"]["queries"])
    assert by_family["catchup"]["query"].split()[0] == "CVE"


def test_catchup_no_longer_takes_the_largest_share_of_x_calls():
    """Catchup returns CVEs that are already published; researcher watchlists and early-language families get the calls."""
    by_family = {q["family"]: q for q in QUERIES["x"]["queries"]}
    watch = WATCHLIST["x"]["max_pages"] * len(WATCHLIST["x"]["queries"])
    assert by_family["catchup"]["max_pages"] <= 4 < watch


def test_catchup_has_its_own_budget_on_every_platform():
    assert "catchup" in QUERIES["bluesky"]["max_pages"]
    masto = QUERIES["mastodon"]["instances"]["mastodon.social"]["search"]["max_pages"]
    assert "catchup" in masto


def test_bluesky_and_mastodon_use_known_families_and_tight_tags():
    assert set(QUERIES["bluesky"]["families"]) <= set(FAMILIES)
    for key in QUERIES["bluesky"]["max_pages"]:
        assert key == "default" or key in FAMILIES
    instances = QUERIES["mastodon"]["instances"]
    assert {"mastodon.social", "infosec.exchange"} <= set(instances)
    social = instances["mastodon.social"]
    assert set(social["search"]["families"]) <= set(FAMILIES)
    assert "infosec" not in social["tags"] and "cybersecurity" not in social["tags"]
    assert {"cve", "zeroday", "0day"} <= set(social["tags"])
    for tag in social["tags"]:
        assert re.fullmatch(r"[a-z0-9]+", tag)
    assert instances["infosec.exchange"]["local_timeline"]["max_pages"] <= QUERIES["rules"]["page_ceiling"]
