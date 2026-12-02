"""lead_signals.py: per-CVE ranking of social leads and the KEV cross-check."""
from datetime import date
import json

import lead_signals as ls


def post(platform, author, text, families=("catchup",), watchlist=False, url=None):
    return {"platform": platform, "author": author, "text": text, "families": list(families), "watchlist": watchlist,
            "url": url or f"https://{platform}.example/{author}"}


def test_cross_platform_watchlist_and_kev_raise_the_score():
    candidates = [
        post("x", "alice", "CVE-2026-1111 exploited", families=("exploitation",)),
        post("bluesky", "bob.bsky.social", "patch CVE-2026-1111 now"),
        post("mastodon", "carol@infosec.exchange", "CVE-2026-1111", watchlist=True),
        post("x", "dave", "CVE-2026-2222 is out"),
    ]
    rows = ls.rank(candidates, kev={"CVE-2026-1111"}, covered=set(), denylist={})
    top, other = rows
    assert top["cve"] == "CVE-2026-1111" and top["score"] == 2 * 3 + 3 + 3 + 5 + 1
    assert top["kev"] and top["watchlist"] and top["platforms"] == ["bluesky", "mastodon", "x"]
    assert other["score"] == 2 + 1


def test_denylisted_bots_count_for_nothing():
    candidates = [post("x", "cvedotnew", "CVE-2026-3333"), post("x", "everycve", "CVE-2026-3333")]
    assert ls.rank(candidates, set(), set(), {"x": {"cvedotnew", "everycve"}}) == []


def test_kev_command_lists_only_uncovered_kev_hits(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    (tmp_path / "social-candidates.json").write_text(json.dumps([
        post("x", "a", "CVE-2026-1 and CVE-2026-0002"), post("x", "b", "CVE-2026-0003")]))
    kev = tmp_path / "kev.json"
    kev.write_text(json.dumps({"ids": ["CVE-2026-0002", "CVE-2026-0003"]}))
    monkeypatch.setattr(ls, "covered_cves", lambda days: {"CVE-2026-0003"})
    assert ls.main(["kev", "--kev", str(kev)]) == 0
    out = capsys.readouterr().out
    assert "CVE-2026-0002" in out and "CVE-2026-0003" not in out
    assert json.loads((tmp_path / "lead-signals.json").read_text())


def test_covered_cves_reads_recent_editions(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "2026-11-30.json").write_text(json.dumps({"items": [{"cves": ["CVE-2026-9"]}]}))
    (tmp_path / "data" / "2026-11-01.json").write_text(json.dumps({"items": [{"cves": ["CVE-2026-8"]}]}))
    assert ls.covered_cves(tmp_path, 7, date(2026, 12, 2)) == {"CVE-2026-9"}


def test_cve_ids_are_normalized():
    assert ls.cve_ids("cve-2026-12345, CVE-2026-1234567 and CVE-26-1") == {"CVE-2026-12345", "CVE-2026-1234567"}


def test_one_person_cross_posting_is_not_a_cluster():
    candidates = [post("bluesky", "hugo.bsky.social", "CVE-2026-4444"), post("mastodon", "hugo@mastodon.social", "CVE-2026-4444")]
    assert ls.rank(candidates, set(), set(), {})[0]["score"] == 2 + 1
