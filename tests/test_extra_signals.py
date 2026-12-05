"""extra_signals.py: promotion check and read-only extra sources. No network."""
from datetime import datetime, timedelta, timezone
import json

import pytest

import extra_signals as ex

NOW = datetime(2026, 12, 3, 12, 0, tzinfo=timezone.utc)
CFG = ex.load_config()


@pytest.fixture(autouse=True)
def state(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    return tmp_path


def edition(day, items):
    return {"digest_date": day, "published_at": f"{day}T10:00:00Z", "items": items}


def item(item_id, product, cves, verification="early_signal"):
    return {"id": item_id, "product": product, "cves": cves, "verification": verification}


def write_editions(root, editions):
    (root / "data").mkdir()
    for e in editions:
        (root / "data" / f"{e['digest_date']}.json").write_text(json.dumps(e))


def test_early_signals_drop_out_once_verified_later(tmp_path):
    write_editions(tmp_path, [edition("2026-12-01", [item("a", "A", ["CVE-1-1111"]), item("b", "B", [])]),
                              edition("2026-12-02", [item("a", "A", ["CVE-1-1111"], "verified")])])
    found = ex.edition_early_signals(tmp_path, 14, NOW.date())
    assert [s["id"] for s in found] == ["b"]
    assert found[0]["published_at"] == "2026-12-01T10:00:00Z"


def test_promotion_report_statuses():
    signals = [{"id": "kevhit", "product": "Kev Thing", "cves": ["CVE-2026-1"], "published_at": "2026-12-03T10:00:00Z"},
               {"id": "advised", "product": "Cisco Widget", "cves": ["CVE-2026-2"], "published_at": "2026-12-03T10:00:00Z"},
               {"id": "oldquiet", "product": "Quiet Tool", "cves": ["CVE-2026-3"], "published_at": "2026-11-29T10:00:00Z"},
               {"id": "fresh", "product": "Fresh Tool", "cves": ["CVE-2026-4"], "published_at": "2026-12-03T10:00:00Z"}]
    rows = [{"source": "cisco-psirt", "id": "x", "title": "Cisco Widget fixes bug", "url": "https://cisco.example/1", "cves": []},
            {"source": "hacker-news", "id": "h", "title": "CVE-2026-4 discussed", "url": "https://hn.example", "cves": ["CVE-2026-4"]}]
    report = {r["id"]: r for r in ex.promotion_report(signals, {"CVE-2026-1"}, rows, {}, NOW)}
    assert report["kevhit"]["status"] == "promote_candidate"
    assert report["advised"]["status"] == "advisory_for_product", "a product-name match alone is only a pointer"
    assert report["oldquiet"]["status"] == "no_confirmation" and report["oldquiet"]["age_hours"] > 72
    assert report["fresh"]["status"] == "waiting", "Hacker News rows never confirm"


def test_a_cve_in_a_vendor_advisory_row_promotes():
    signals = [{"id": "s", "product": "Zed", "cves": ["CVE-2026-9"], "published_at": "2026-12-03T10:00:00Z"}]
    rows = [{"source": "github-advisories", "id": "g", "title": "unrelated title", "url": "u", "cves": ["CVE-2026-9"]}]
    assert ex.promotion_report(signals, set(), rows, {}, NOW)[0]["status"] == "promote_candidate"


def fake_http(monkeypatch, routes):
    def get(url, github=False):
        for needle, body in routes.items():
            if needle in url:
                if isinstance(body, Exception):
                    raise body
                return body if isinstance(body, str) else json.dumps(body)
        raise ex.FetchError("HTTP 404")
    monkeypatch.setattr(ex, "http_text", get)


def test_external_sources_match_keywords_and_survive_failures(monkeypatch):
    since = ex.now() - timedelta(hours=1)
    fresh = ex.iso(since + timedelta(minutes=30))
    old = ex.iso(since - timedelta(hours=5))
    tg = (f'<div data-post="chan/5"><div class="tgme_widget_message_text js-message_text" dir="auto">Actively exploited <b>zero-day</b> in Foo</div>'
          f'<a><time datetime="{fresh}"></time></a></div>'
          f'<div data-post="chan/4"><div class="tgme_widget_message_text" dir="auto">lunch</div><time datetime="{fresh}"></time></div>'
          f'<div data-post="chan/3"><div class="tgme_widget_message_text" dir="auto">old 0day</div><time datetime="{old}"></time></div>')
    fake_http(monkeypatch, {
        "hn.algolia.com": {"hits": [{"objectID": "1", "title": "CVE-2026-1111 in Foo", "points": 50, "created_at": fresh},
                                    {"objectID": "2", "title": "Low points zero-day", "points": 1, "created_at": fresh},
                                    {"objectID": "3", "title": "Cooking tips", "points": 99, "created_at": fresh}]},
        "lobste.rs/t/security": [{"title": "Auth bypass in Bar", "created_at": fresh, "comments_url": "https://lobste.rs/s/x", "score": 3},
                                 {"title": "Old", "created_at": old}],
        "lobste.rs/t/missing": ex.FetchError("HTTP 404"),
        "t.me/s/": tg,
    })
    cfg = json.loads(json.dumps(CFG))
    cfg["hacker_news"]["queries"] = ["CVE"]
    cfg["lobsters"]["tags"] = ["security", "missing"]
    cfg["telegram"]["channels"] = ["chan"]
    result = ex.cmd_external(cfg, hours=1)
    sources = sorted(r["source"] for r in result["rows"])
    assert sources == ["hacker-news", "lobsters", "telegram:chan"]
    assert result["rows"][0]["cves"] == ["CVE-2026-1111"] or any(r["cves"] == ["CVE-2026-1111"] for r in result["rows"])
    assert set(result["errors"]) == {"lobsters:missing"}
    assert [entry["source"] for entry in result["source_failures"]["new"]] == ["lobsters:missing"]
    assert all("not yet verified" in r["note"] for r in result["rows"])
    assert "reddit" not in cfg


def test_cve_delta_flags_a_cna_spike_but_not_routine_cnas(monkeypatch):
    new = [{"cveId": f"CVE-2026-{i}", "githubLink": f"https://raw.example/{i}.json"} for i in range(20)]
    routes = {"delta.json": {"fetchTime": "t", "new": new, "updated": []}}
    for i in range(20):
        cna = "Linux" if i < 10 else "AcmeCNA"
        routes[f"raw.example/{i}.json"] = {"cveMetadata": {"assignerShortName": cna}}
    fake_http(monkeypatch, routes)
    cfg = json.loads(json.dumps(CFG))
    cfg["cve_delta"].update(fetch_records=20, cna_spike_min=8)
    result = ex.cmd_cve_delta(cfg)
    assert [s.split(" published")[0] for s in result["spikes"]] == ["AcmeCNA"] or len(result["spikes"]) == 1
    assert "AcmeCNA" in result["spikes"][0] and not any("Linux" in s for s in result["spikes"])


def test_github_silent_fix_keeps_only_popular_repos(monkeypatch, tmp_path):
    fresh = ex.iso(ex.now())
    fake_http(monkeypatch, {
        "search/issues": {"items": [{"repository_url": "https://api.github.com/repos/big/repo", "title": "security: harden parser",
                                     "html_url": "https://github.com/big/repo/pull/1", "closed_at": fresh},
                                    {"repository_url": "https://api.github.com/repos/tiny/repo", "title": "security fix",
                                     "html_url": "https://github.com/tiny/repo/pull/2", "closed_at": fresh}]},
        "search/commits": {"items": []},
        "repos/big/repo": {"stargazers_count": 9000},
        "repos/tiny/repo": {"stargazers_count": 3},
    })
    result = ex.cmd_github(CFG)
    assert [r["repo"] for r in result["rows"]] == ["big/repo"]
    assert json.loads((tmp_path / "github-stars.json").read_text())["big/repo"] == 9000


def test_github_rate_limit_is_reported_not_fatal(monkeypatch):
    fresh = ex.iso(ex.now())
    fake_http(monkeypatch, {
        "search/issues": {"items": [{"repository_url": "https://api.github.com/repos/a/b", "title": "t", "html_url": "u", "closed_at": fresh}]},
        "search/commits": {"items": []}, "repos/a/b": ex.FetchError("HTTP 403")})
    result = ex.cmd_github(CFG)
    assert result["rows"] == [] and "rate_limited" in result["errors"]


def test_changelog_watch_wants_security_wording(monkeypatch):
    fresh = ex.iso(ex.now() - timedelta(hours=1))
    atom = lambda title, body: (f'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>{title}</title><link href="https://x/r"/>'
                                f'<updated>{fresh}</updated><content>{body}</content></entry></feed>')
    cfg = json.loads(json.dumps(CFG))
    cfg["changelogs"]["feeds"] = [{"name": "Sec", "url": "https://x/sec"}, {"name": "Feat", "url": "https://x/feat"}]
    fake_http(monkeypatch, {"x/sec": atom("1.2.3", "Security release: fixes CVE-2026-5."),
                            "x/feat": atom("2.0.0", "New dashboard, faster builds, and a redesigned settings page. " * 20)})
    rows = ex.cmd_changelogs(cfg)["rows"]
    assert [r["product"] for r in rows] == ["Sec"]


def test_starter_pack_suggestions_skip_watchlisted_accounts(monkeypatch):
    routes = {"searchStarterPacks": {"starterPacks": [{"record": {"list": "at://did:plc:x/app.bsky.graph.list/1"}}]},
              "getList": {"items": [{"subject": {"handle": "newperson.bsky.social", "displayName": "New"}},
                                    {"subject": {"handle": "doublepulsar.com", "displayName": "Kevin"}}]}}
    fake_http(monkeypatch, routes)
    cfg = json.loads(json.dumps(CFG))
    cfg["bluesky_starter_packs"]["queries"] = ["security"]
    result = ex.cmd_packs(cfg)
    assert [s["handle"] for s in result["suggestions"]] == ["newperson.bsky.social"]


def test_main_writes_state_files_and_never_fails_on_a_broken_source(monkeypatch, state, capsys):
    fake_http(monkeypatch, {})
    assert ex.main(["cve-delta"]) == 0
    assert (state / "extra-cve-delta.json").is_file()
    assert "cve-delta" in capsys.readouterr().out


def test_feedly_check_needs_no_account_and_records_history(monkeypatch, state):
    fake_http(monkeypatch, {"feed%2Fhttps%3A%2F%2Fexample.test%2Ffeed.xml": [{"subscribers": 12}],
                            "act-now": ex.FetchError("HTTP 404")})
    result = ex.cmd_feedly(CFG, site="https://example.test")
    by_feed = {f["feed"].rsplit("/", 1)[-1]: f for f in result["feeds"]}
    assert by_feed["feed.xml"]["subscribers"] == 12 and by_feed["act-now.xml"]["indexed"] is False
    assert len((state / "feedly-history.jsonl").read_text().splitlines()) == 1
