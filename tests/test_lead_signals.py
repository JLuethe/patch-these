"""CVE ranking, KEV checks, and the separate durable queue for early leads."""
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


def test_discover_surfaces_no_cve_research_without_losing_source_evidence():
    lead = post("x", "researcher", "We found an authentication bypass in ExampleApp; vendor notified, no CVE yet.",
                families=("early_disclosure", "auth"), watchlist=True, url="https://x.com/researcher/status/123")
    lead.update(created_at="2026-12-03T09:14:00Z", source_created_at="2026-12-03T09:12:00Z",
                observed_at="2026-12-03T09:20:00Z")
    row, = ls.discover([lead], {})
    assert row["verification"] == "unverified"
    assert row["queue_status"] == "pending"
    assert "assignment not checked" in row["cve_status"]
    assert row["sources"] == [lead]
    assert row["priority_score"] > 0
    assert "credibility" not in row and "independent_sources" not in row
    assert ls.rank([lead], set(), set(), {}) == []  # the CVE queue stays separate


def test_discover_rejects_nonsecurity_watchlist_and_context_free_teasers():
    candidates = [
        post("x", "researcher", "Lunch was great. Details soon!", ("teaser",), True),
        post("x", "researcher", "Our next proof of concept is a new coffee machine.", ("new_exploitability",), True),
        post("x", "researcher", "I work in security and am attending a conference.", (), True),
        post("x", "random", "CVE pending, details soon", ("early_disclosure",)),
    ]
    assert ls.discover(candidates, {}) == []


def test_discover_skips_cve_identified_items_and_bots_even_if_watchlisted():
    text = "We found an unpatched vulnerability in ExampleApp"
    candidates = [
        post("x", "feedbot", text, ("early_disclosure",), True),
        {**post("bluesky", "bot.bsky.social", text, ("early_disclosure",), True), "bot": True},
        post("x", "alice", text + "; CVE-2026-12345", ("early_disclosure",)),
        {**post("x", "bob", text, ("early_disclosure",)), "cves": ["CVE-2026-54321"]},
        {**post("x", "carol", text, ("early_disclosure",)), "cves": "CVE-2026-54322"},
    ]
    assert ls.discover(candidates, {"x": {"feedbot"}}) == []


def test_reposts_do_not_create_early_leads():
    original = post("x", "alice", "We found an unpatched RCE in ExampleApp", ("early_disclosure",))
    candidates = [
        {**original, "is_retweet": True},
        {**original, "is_repost": True},
        {**original, "reblog": {"url": "https://example.com/original"}},
        {**original, "text": "RT @alice: " + original["text"]},
    ]
    assert ls.discover(candidates, {}) == []


def test_canonical_original_url_groups_amplification_without_a_score_bonus():
    original = post("x", "alice", "Unpatched RCE in ExampleApp; vendor notified", ("early_disclosure",),
                    url="https://twitter.com/alice/status/123?utm_source=test")
    alone, = ls.discover([original], {})
    copies = [
        {**post("bluesky", f"person{i}.bsky.social", original["text"], ("early_disclosure",)),
         "original_url": "https://x.com/alice/status/123"}
        for i in range(20)
    ]
    amplified, = ls.discover([original, *copies], {})
    assert amplified["id"] == alone["id"]
    assert amplified["priority_score"] == alone["priority_score"]
    assert amplified["canonical_source_url"] == "https://x.com/i/status/123"
    assert len(amplified["sources"]) == 21


def test_same_handle_across_platforms_does_not_merge_unrelated_leads():
    candidates = [
        post("bluesky", "alice.bsky.social", "Unpatched authentication bypass in ExampleApp", ("auth",)),
        post("mastodon", "alice@mastodon.social", "Unpatched RCE in AnotherApp", ("execution",)),
    ]
    rows = ls.discover(candidates, {})
    assert len(rows) == 2
    assert all(len(row["sources"]) == 1 for row in rows)


def test_canonical_url_removes_tracking_but_preserves_meaningful_queries():
    assert ls.canonical_url("https://example.com/advisory?id=123&utm_campaign=news#details") == "https://example.com/advisory?id=123"
    assert ls.canonical_url("https://example.com/advisory?id=456") != ls.canonical_url("https://example.com/advisory?id=123")
    assert ls.canonical_url("https://x.com/i/web/status/123") == "https://x.com/i/status/123"
    assert ls.canonical_url("javascript:alert(1)") is None


def test_queue_keeps_unresolved_leads_when_the_next_collection_is_empty():
    lead = post("x", "alice", "We found an unpatched vulnerability in ExampleApp", ("early_disclosure",))
    first = ls.merge_early_queue([], ls.discover([lead], {}), "2026-12-03T10:00:00+00:00")
    assert ls.merge_early_queue(first, [], "2026-12-03T12:00:00+00:00") == first
    assert first[0]["first_queued_at"] == first[0]["last_queued_at"]


def test_discover_and_review_commands_preserve_disposition_and_do_not_load_kev(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.setattr(ls, "load_kev", lambda **kwargs: (_ for _ in ()).throw(AssertionError("No KEV needed")))
    lead = post("x", "alice", "We found an unpatched vulnerability in ExampleApp", ("early_disclosure",))
    candidate_file = tmp_path / "social-candidates.json"
    candidate_file.write_text(json.dumps([lead]))
    assert ls.main(["discover", "--top", "1"]) == 0
    queue_path = tmp_path / "early-signals.json"
    queued, = json.loads(queue_path.read_text())
    assert queued["id"] in capsys.readouterr().out
    assert not (tmp_path / "lead-signals.json").exists()
    assert ls.main(["review", "--id", queued["id"], "--status", "published", "--note", "Published with uncertainty labels."]) == 0
    capsys.readouterr()
    assert ls.main(["discover"]) == 0
    saved, = json.loads(queue_path.read_text())
    assert saved["queue_status"] == "published"
    assert saved["reviews"][0]["note"] == "Published with uncertainty labels."
    assert saved["first_queued_at"] == queued["first_queued_at"]
    assert len(saved["sources"]) == 1
    assert queued["id"] not in capsys.readouterr().out
    candidate_file.write_text("[]")
    assert ls.main(["discover"]) == 0
    assert json.loads(queue_path.read_text())[0]["id"] == queued["id"]
