"""social_collect.py: paging, states, checkpoints, candidates and the X record path, with mocked HTTP."""
from datetime import datetime, timedelta, timezone
import json
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

import pytest

import social_collect as sc

NOW = datetime(2026, 11, 27, 18, 0, tzinfo=timezone.utc)


def t(minutes_ago: float) -> str:
    return sc.iso(NOW - timedelta(minutes=minutes_ago))


def bsky(handle, rkey, minutes_ago, text="text"):
    return {"uri": f"at://did:plc:x/app.bsky.feed.post/{rkey}", "author": {"handle": handle},
            "indexedAt": t(minutes_ago), "record": {"text": text, "createdAt": t(minutes_ago)}}


def masto(host, user, sid, minutes_ago, text="text", bot=False):
    return {"id": str(sid), "url": f"https://{host}/@{user}/{sid}", "created_at": t(minutes_ago),
            "content": f"<p>{text}</p>", "account": {"acct": user, "bot": bot}}


def query(pages, max_pages=8, family="auth", keep=None):
    """A Query whose pages come from a list; an Exception in the list is raised."""
    def fetch(cursor):
        index = cursor or 0
        page = pages[index]
        if isinstance(page, Exception):
            raise page
        posts = [p for p in (sc.bluesky_post(item) for item in page) if p]
        return posts, index + 1 if index + 1 < len(pages) else None
    return sc.Query("bluesky:test", "bluesky", "search", "term", max_pages, fetch, family, keep)


SINCE = NOW - timedelta(hours=4)


def test_states_ok_empty_incomplete_and_failed():
    ok = sc.run_query(query([[bsky("a.b", "1", 10)]]), SINCE)
    assert ok.row["state"] == "ok" and ok.row["kept"] == 1
    empty = sc.run_query(query([[]]), SINCE)
    assert empty.row["state"] == "empty" and empty.row["pages"] == 1
    old_only = sc.run_query(query([[bsky("a.b", "1", 300)]]), SINCE)
    assert old_only.row["state"] == "empty", "a page reaching past the window covers it"
    budget = sc.run_query(query([[bsky("a.b", str(i), 10 + i)] for i in range(5)], max_pages=2), SINCE)
    assert budget.row["state"] == "incomplete" and budget.row["pages"] == 2 and budget.row["kept"] == 2
    assert budget.row["oldest_reached"] == t(11)
    failed = sc.run_query(query([sc.FetchError("HTTP 500")]), SINCE)
    assert failed.row["state"] == "failed" and failed.row["error"] == "HTTP 500"
    partial = sc.run_query(query([[bsky("a.b", "1", 10)], sc.FetchError("HTTP 403")]), SINCE)
    assert partial.row["state"] == "incomplete" and partial.row["error"] == "HTTP 403" and partial.row["kept"] == 1


def test_posts_older_than_the_window_and_bots_are_dropped():
    statuses = [masto("m.s", "human", 2, 5), masto("m.s", "robot", 1, 6, bot=True)]
    fetch = lambda cursor: ([sc.mastodon_post(s) for s in statuses], None)
    outcome = sc.run_query(sc.Query("m", "mastodon", "tag", "#cve", 2, fetch), SINCE)
    assert [post.author for post, _ in outcome.kept] == ["human"]


def test_contextual_family_needs_a_security_word():
    family = {"terms": ["unpatched", '"no CVE"'], "contextual": True, "context_terms": ["vulnerability", "exploit", "CVE"]}
    assert sc.matches_family("Unpatched router vulnerability under attack", family)
    assert not sc.matches_family("my unpatched jeans", family)
    assert sc.matches_family("RCE, no CVE yet, exploit is public", family)
    assert sc.term_pattern('"zero-day"').search("a zero day in the wild") and sc.term_pattern("SSRF").search("an SSRF bug")
    assert sc.term_pattern('"zero-day"').search("Zero-Day") and not sc.term_pattern("0day").search("10days")
    families = {"catchup": {"terms": ["CVE"]}, "auth": {"terms": ['"auth bypass"']}}
    assert sorted(sc.matching_families("Fix for CVE-2026-1234 auth bypass", families)) == ["auth", "catchup"]
    assert sc.matching_families("lunch", families) == []


def test_bluesky_search_pages_by_time_because_the_cursor_is_refused():
    calls = []

    def fake(url, token=None):
        params = parse_qs(urlsplit(url).query)
        calls.append(params)
        if "until" not in params:
            return {"posts": [bsky("a.b", "2", 10), bsky("a.b", "1", 20)], "cursor": "refused"}
        return {"posts": [bsky("a.b", "1", 20)]}

    sc.http_get, original = fake, sc.http_get
    try:
        outcome = sc.run_query(sc.Query("q", "bluesky", "search", "x", 8, sc.bluesky_search("x", SINCE, 2), "auth"), SINCE)
    finally:
        sc.http_get = original
    assert "cursor" not in calls[1] and calls[1]["until"] == [t(20)]
    assert calls[0]["sort"] == ["latest"] and calls[0]["since"] == [sc.iso(SINCE)]
    assert outcome.row["state"] == "ok" and outcome.row["pages"] == 2


class FakeNetwork:
    def __init__(self):
        self.calls = []

    def __call__(self, url, token=None):
        parts = urlsplit(url)
        self.calls.append((parts.hostname, token))
        params = parse_qs(parts.query)

        def timeline(rows):
            if params.get("max_id"):
                rows = [row for row in rows if int(row["id"]) < int(params["max_id"][0])]
            if params.get("since_id"):
                rows = [row for row in rows if int(row["id"]) > int(params["since_id"][0])]
            return rows[:int(params.get("limit", [40])[0])]
        if parts.hostname == "api.bsky.app":
            term = params["q"][0]
            if term == "SSRF":
                raise sc.FetchError("HTTP 500")
            if term == "unpatched":
                return {"posts": [bsky("c.d", "u1", 30, "unpatched phone"), bsky("c.d", "u2", 31, "unpatched VPN vulnerability")]}
            if term == '"auth bypass"':
                return {"posts": [bsky("a.b", "same", 15, "auth bypass in Foo CVE-2026-1")]}
            if term == "CVE":
                return {"posts": [bsky("a.b", "same", 15, "auth bypass in Foo CVE-2026-1")]}
            return {"posts": []}
        if parts.hostname == "public.api.bsky.app":
            return {"feed": [{"post": bsky(params["actor"][0], "w1", 50, "anything at all")},
                             {"post": bsky("other", "rp", 40), "reason": {"$type": "app.bsky.feed.defs#reasonRepost"}}]}
        if parts.path.endswith("/accounts/lookup"):
            return {"id": "77"}
        if "/accounts/77/statuses" in parts.path:
            return timeline([masto(parts.hostname, "watcher", 900, 25, "no keyword here")])
        if parts.path.startswith("/api/v1/timelines/public"):
            return timeline([masto(parts.hostname, "a", 3, 5, "lunch"), masto(parts.hostname, "b", 2, 6, "path traversal in Bar"),
                             masto(parts.hostname, "c", 1, 7, "see CVE-2026-55")])
        if parts.path.startswith("/api/v1/timelines/tag/"):
            return timeline([masto(parts.hostname, "t", 10, 8, "tagged"), masto(parts.hostname, "bot", 9, 9, "bot post", bot=True)])
        if parts.path == "/api/v2/search":
            return {"statuses": []}
        raise AssertionError(url)


@pytest.fixture()
def network(monkeypatch, tmp_path):
    fake = FakeNetwork()
    monkeypatch.setattr(sc, "http_get", fake)
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.setenv("MASTODON_TOKEN", "secret-token-value")
    return fake


def test_collect_writes_candidates_report_and_checkpoints(network, tmp_path, capsys):
    report = sc.collect({"bluesky", "mastodon"}, pause=0, now=NOW)
    candidates = json.loads((tmp_path / "social-candidates.json").read_text())
    urls = [row["url"] for row in candidates]
    assert len(urls) == len(set(urls))
    shared = next(row for row in candidates if row["url"].endswith("/post/same"))
    assert set(shared["families"]) == {"auth", "catchup"} and len(shared["queries"]) == 2
    assert not any(row["url"].endswith("/post/u1") for row in candidates), "contextual term without a security word"
    assert any(row["url"].endswith("/post/u2") for row in candidates)
    assert not any("/post/rp" in url for url in urls), "reposts in author feeds are skipped"
    watch = [row for row in candidates if row["watchlist"]]
    assert watch and all(row["families"] == [] for row in watch), "watchlist posts are kept without keywords"
    local = [row["url"] for row in candidates if "/@" in row["url"] and "infosec.exchange" in row["url"] and not row["watchlist"]]
    assert sorted(local) == ["https://infosec.exchange/@b/2", "https://infosec.exchange/@c/1"]
    assert not any("/@bot/" in url for url in urls)
    assert [row["created_at"] for row in candidates] == sorted((row["created_at"] for row in candidates), reverse=True)

    states = {row["id"]: row["state"] for row in report["queries"]}
    assert states["bluesky:file_request:ssrf"] == "failed"
    assert states["bluesky:auth:auth-bypass"] == "ok" and states["bluesky:privilege:container-escape"] == "empty"
    assert report["totals"]["failed"] == 1 and report["candidates"] == len(candidates)
    failed = report["source_failures"]["new"]
    assert [entry["source"] for entry in failed] == ["bluesky:file_request:ssrf"]
    assert failed[0]["last_error"] == "HTTP 500" and failed[0]["first_failed"] == sc.iso(NOW)
    ledger = json.loads((tmp_path / "failures.json").read_text())["failures"]
    assert ledger["bluesky:file_request:ssrf"]["last_error"] == "HTTP 500"
    saved = json.loads((tmp_path / "social-report.json").read_text())
    assert saved["totals"] == report["totals"]

    checkpoints = json.loads((tmp_path / "social-checkpoints.json").read_text())
    assert checkpoints["bluesky:auth:auth-bypass"]["checkpoint"] == sc.iso(NOW)
    assert "checkpoint" not in checkpoints["bluesky:file_request:ssrf"]
    assert checkpoints["bluesky:file_request:ssrf"]["last_state"] == "failed"

    later = NOW + timedelta(hours=4)
    rules = json.loads((sc.ROOT / "social" / "queries.json").read_text())["rules"]
    assert sc.window_start(checkpoints, "bluesky:auth:auth-bypass", later, rules) == NOW - timedelta(minutes=10)
    assert sc.window_start(checkpoints, "bluesky:file_request:ssrf", later, rules) == NOW - timedelta(hours=4), "a first failure pins the original unread start"


def test_the_mastodon_token_only_goes_to_mastodon_social_and_is_never_printed(network, tmp_path, capsys):
    sc.collect({"mastodon"}, pause=0, now=NOW)
    sent = {host for host, token in network.calls if token}
    assert sent == {"mastodon.social"}
    for path in tmp_path.iterdir():
        if path.name == sc.MASTODON_TOKEN_FILE:
            continue
        assert "secret-token-value" not in path.read_text()
    saved = tmp_path / sc.MASTODON_TOKEN_FILE
    assert saved.read_text().strip() == "secret-token-value"
    assert saved.stat().st_mode & 0o777 == 0o600
    out = capsys.readouterr()
    assert "secret-token-value" not in out.out + out.err


def test_saved_mastodon_token_is_used_when_the_environment_variable_is_missing(network, tmp_path, monkeypatch):
    token_file = tmp_path / sc.MASTODON_TOKEN_FILE
    token_file.write_text("saved-mastodon-token\n")
    token_file.chmod(0o600)
    monkeypatch.delenv("MASTODON_TOKEN")
    report = sc.collect({"mastodon"}, pause=0, now=NOW)
    states = {row["id"]: row["state"] for row in report["queries"]}
    assert "mastodon.social:search" not in states or states["mastodon.social:search"] != "failed"
    assert any(host == "mastodon.social" and token == "saved-mastodon-token" for host, token in network.calls)
    assert not any(host != "mastodon.social" and token for host, token in network.calls)


def test_without_a_token_search_is_reported_failed_and_tags_still_run(network, monkeypatch):
    monkeypatch.delenv("MASTODON_TOKEN")
    report = sc.collect({"mastodon"}, pause=0, now=NOW)
    states = {row["id"]: row["state"] for row in report["queries"]}
    assert states["mastodon.social:search"] == "failed"
    assert states["mastodon.social:tag:cve"] == "ok"
    assert not any(host == "mastodon.social" and token for host, token in network.calls)


def test_a_failed_query_is_new_and_a_later_success_resolves_it(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("MASTODON_TOKEN", raising=False)
    monkeypatch.setattr(sc, "load_config", lambda root: author_only_config())
    calls = {"n": 0}

    def fake(url, token=None):
        calls["n"] += 1
        if calls["n"] == 1:
            raise sc.FetchError("HTTP 503")
        return {"feed": [{"post": bsky("a.b", "lead", 10)}]}

    monkeypatch.setattr(sc, "http_get", fake)
    first = sc.collect({"bluesky"}, pause=0, now=NOW)
    assert first["source_failures"]["new"] == [{
        "source": "bluesky:watch:a.b", "first_failed": sc.iso(NOW), "last_seen": sc.iso(NOW), "last_error": "HTTP 503"}]
    second = sc.collect({"bluesky"}, pause=0, now=NOW + timedelta(hours=2))
    assert [entry["source"] for entry in second["source_failures"]["resolved"]] == ["bluesky:watch:a.b"]
    assert json.loads((tmp_path / "failures.json").read_text())["failures"] == {}


def test_dry_run_writes_no_state(network, tmp_path):
    sc.collect({"bluesky"}, pause=0, now=NOW, dry_run=True)
    assert list(tmp_path.iterdir()) == []


def record_args(**overrides):
    base = dict(id="x:auth", state="ok", pages=1, posts=3, kept=None, max_pages=2, query="(...)", family="auth",
                window_start=t(240), oldest=t(200), error=None, candidates=None)
    base.update(overrides)
    return SimpleNamespace(**base)


def test_x_plan_and_record_share_the_report_and_checkpoints(network, tmp_path):
    plan = sc.x_plan(now=NOW)
    assert [row["id"] for row in plan][-3:] == ["x:watchlist", "x:watchlist2", "x:watchlist3"]
    assert all(row["start_time"] == t(240) for row in plan)
    assert sum(row["max_pages"] for row in plan) <= 55
    sc.collect({"bluesky"}, pause=0, now=NOW)
    before = len(json.loads((tmp_path / "social-candidates.json").read_text()))
    urls = tmp_path / "x.txt"
    urls.write_text("https://x.com/a/status/1\nhttps://twitter.com/a/status/1\nhttps://x.com/b/status/2\n")
    sc.record(record_args(candidates=str(urls)), now=NOW + timedelta(minutes=5))
    sc.record(record_args(id="x:catchup", state="incomplete", pages=4, posts=100, family="catchup"), now=NOW + timedelta(minutes=6))
    sc.record(record_args(id="x:zero_day", state="failed", pages=0, posts=0, error="rate limited"), now=NOW + timedelta(minutes=7))
    report = json.loads((tmp_path / "social-report.json").read_text())
    states = {row["id"]: row["state"] for row in report["queries"]}
    assert states["x:auth"] == "ok" and states["x:catchup"] == "incomplete" and states["x:zero_day"] == "failed"
    failures = json.loads((tmp_path / "failures.json").read_text())["failures"]
    assert failures["x:zero_day"]["last_error"] == "rate limited"
    assert "x:auth" not in failures and "x:catchup" not in failures
    assert "bluesky:auth:auth-bypass" in states, "X rows join the collector's report"
    candidates = json.loads((tmp_path / "social-candidates.json").read_text())
    assert len(candidates) == before + 2
    x_row = next(row for row in candidates if row["url"] == "https://x.com/a/status/1")
    assert x_row["queries"] == ["x:auth"] and x_row["families"] == ["auth"] and x_row["platform"] == "x"
    checkpoints = json.loads((tmp_path / "social-checkpoints.json").read_text())
    assert checkpoints["x:auth"]["checkpoint"] == sc.iso(NOW), "the checkpoint is the run start"
    assert "checkpoint" not in checkpoints["x:zero_day"]
    replan = {row["id"]: row for row in sc.x_plan(now=NOW + timedelta(hours=4))}
    assert replan["x:auth"]["start_time"] == t(10) and replan["x:zero_day"]["start_time"] == t(240)
    gap = replan["x:catchup@backfill"]
    assert gap["start_time"] == t(240) and gap["end_time"] == t(200) and gap["backfill"], "the unread part of catchup is read back"
    sc.record(record_args(id="x:catchup@backfill", state="ok", pages=2, posts=30, family="catchup", end_time=t(200),
                          window_start=t(240)), now=NOW + timedelta(hours=4, minutes=1))
    assert "x:catchup@backfill" not in {row["id"] for row in sc.x_plan(now=NOW + timedelta(hours=4, minutes=2))}
    assert sc.x_used_today(NOW + timedelta(hours=4)) == 1 + 4 + 1 + 2, "record counts pages (a failed call counts one)"


def test_x_plan_is_trimmed_to_the_daily_ledger(network, tmp_path):
    full = sum(row["max_pages"] for row in sc.x_plan(now=NOW))
    sc.x_spend(800 - 60 - 10, "earlier runs", NOW)
    plan = sc.x_plan(now=NOW)
    assert sum(row["max_pages"] for row in plan) == 10 < full
    kept = {row["id"] for row in plan if row["max_pages"]}
    assert {"x:watchlist", "x:zero_day"} <= kept and "x:catchup" not in kept, "a tight budget drops catchup first, watchlists last"
    sc.x_spend(10, "wake", NOW)
    assert sum(row["max_pages"] for row in sc.x_plan(now=NOW)) == 0, "scans stop at daily_cap - daily_reserve"
    assert sc.x_used_today(NOW + timedelta(days=1)) == 0, "the ledger follows X's UTC day"
    assert sc.x_sync(remaining=900, daily_limit=1000, now=NOW) == 740, "a stale provider response cannot erase reserved usage"


def test_trim_pages_cuts_backfill_first_then_the_largest_budgets():
    plan = [{"id": "a", "max_pages": 12}, {"id": "b", "max_pages": 2}, {"id": "a@backfill", "max_pages": 2, "backfill": True}]
    assert [r["max_pages"] for r in sc.trim_pages(plan, 14)] == [12, 2, 0]
    assert [r["max_pages"] for r in sc.trim_pages(plan, 4)] == [2, 2, 0]
    assert [r["max_pages"] for r in sc.trim_pages(plan, 1)] == [1, 0, 0]


def test_every_x_family_excludes_denylisted_bots(network):
    plan = sc.x_plan(now=NOW)
    catchup = next(row for row in plan if row["id"] == "x:catchup")
    assert catchup["query"].startswith("CVE -is:retweet") and " -from:cvedotnew" in catchup["query"]
    for row in plan:
        if not row["id"].startswith("x:watchlist"):
            assert " -from:cvedotnew" in row["query"], row["id"]
            assert len(row["query"]) <= 512, row["id"]


def test_an_incomplete_query_keeps_its_unread_gap_and_backfills_it():
    started = sc.iso(NOW)
    row = {"id": "bluesky:catchup:cve", "state": "incomplete", "window_start": t(240), "oldest_reached": t(200)}
    cps = sc.update_checkpoints({}, [row], started)
    assert cps[row["id"]]["checkpoint"] == started
    assert cps[row["id"]]["gaps"] == [{"start": t(240), "end": t(200)}]
    later = NOW + timedelta(hours=2)
    rules = {"default_lookback_hours": 4, "overlap_minutes": 10, "gap_max_hours": 12}
    assert sc.pending_gaps(cps, row["id"], later, rules) == [{"start": t(240), "end": t(200)}]
    done = {"id": row["id"] + sc.BACKFILL, "state": "ok", "backfill": True, "window_start": t(240), "window_end": t(200),
            "oldest_reached": t(239)}
    assert not sc.update_checkpoints(cps, [done], sc.iso(later))[row["id"]].get("gaps")
    stale = sc.update_checkpoints(cps, [], sc.iso(NOW + timedelta(hours=20)), gap_max_hours=12)
    assert sc.pending_gaps(stale, row["id"], NOW + timedelta(hours=20), rules) == [{"start": t(240), "end": t(200)}], "old gaps remain recoverable"


def test_backfill_reads_only_inside_the_gap():
    seen = []
    def fetch(cursor):
        seen.append(cursor)
        return [sc.bluesky_post(bsky("a.b", "new", 100)), sc.bluesky_post(bsky("a.b", "in", 220))], None
    q = sc.Query("bluesky:x" + sc.BACKFILL, "bluesky", "search", "t", 2, fetch, "auth", None, False, None, True, NOW - timedelta(minutes=200))
    out = sc.run_query(q, NOW - timedelta(minutes=240))
    assert [post.url.rsplit("/", 1)[-1] for post, _ in out.kept] == ["in"]
    assert out.row["backfill"] and out.row["window_end"] == t(200)


def test_mastodon_search_only_asks_for_posts_after_the_checkpoint(monkeypatch):
    urls = []
    monkeypatch.setattr(sc, "http_get", lambda url, token=None: urls.append(url) or {"statuses": []})
    sc.mastodon_search("mastodon.social", "CVE", 20, "tok", NOW - timedelta(hours=2), NOW)(None)
    params = parse_qs(urlsplit(urls[0]).query)
    assert "min_id" not in params, "status IDs are opaque and server-local"
    assert params["q"] == ["CVE after:2026-11-26 before:2026-11-28"]


def test_mastodon_search_uses_utc_dates_and_the_local_window_trims(monkeypatch):
    urls = []
    since = NOW - timedelta(hours=2)

    def status(when, sid):
        return {"id": sid, "url": f"https://m.s/@u/{sid}", "created_at": sc.iso(when),
                "content": "<p>CVE</p>", "account": {"acct": "u", "bot": False}}

    def fake(url, token=None):
        urls.append(url)
        return {"statuses": [
            status(since - timedelta(seconds=1), "before"),
            status(since, "start"),
            status(NOW, "end"),
            status(NOW + timedelta(seconds=1), "after"),
        ]}

    monkeypatch.setattr(sc, "http_get", fake)
    fetch = sc.mastodon_search("mastodon.social", "CVE", 20, "tok", since, NOW)
    outcome = sc.run_query(sc.Query("mastodon.social:search:cve", "mastodon", "search", "CVE", 1, fetch,
                                    window_end=NOW, chronological=False), since)
    assert [post.url.rsplit("/", 1)[-1] for post, _ in outcome.kept] == ["start", "end"]
    pacific = timezone(timedelta(hours=-8))
    local_since = datetime(2026, 11, 27, 20, 0, tzinfo=pacific)  # 2026-11-28 04:00 UTC
    local_until = datetime(2026, 11, 27, 22, 0, tzinfo=pacific)  # 2026-11-28 06:00 UTC
    sc.mastodon_search("mastodon.social", "CVE", 20, "tok", local_since, local_until)(None)
    params = parse_qs(urlsplit(urls[-1]).query)
    assert params["q"] == ["CVE after:2026-11-27 before:2026-11-29"]


def test_filtered_empty_page_does_not_hide_later_posts():
    skipped = dict(bsky("a.b", "pin", 10), reason={"$type": "reasonPin"})
    result = sc.run_query(query([[skipped], [bsky("a.b", "lead", 20)]]), SINCE)
    assert result.row["pages"] == 2 and result.row["state"] == "ok"
    assert len(result.kept) == 1 and result.kept[0][0].url.endswith("/lead")


def test_short_author_feed_page_follows_the_server_cursor(monkeypatch):
    def fake(url, token=None):
        if "cursor=" not in url:
            return {"feed": [], "cursor": "next-page"}
        return {"feed": [{"post": bsky("a.b", "lead", 20)}]}
    monkeypatch.setattr(sc, "http_get", fake)
    q = sc.Query("watch", "bluesky", "watchlist", "a.b", 3, sc.bluesky_author("a.b", 100, "posts_no_replies"))
    out = sc.run_query(q, SINCE)
    assert out.row["pages"] == 2 and out.row["kept"] == 1


def test_relevance_search_does_not_claim_coverage_after_an_old_hit():
    q = query([[bsky("a.b", "old", 300)], [bsky("a.b", "new", 20)]])
    q.chronological = False
    q.window_end = NOW
    out = sc.run_query(q, SINCE)
    assert out.row["pages"] == 2 and out.row["kept"] == 1
    q.max_pages = 1
    partial = sc.run_query(q, SINCE)
    assert partial.row["state"] == "incomplete"
    checkpoint = sc.update_checkpoints({}, [partial.row], sc.iso(NOW))[q.id]
    assert checkpoint["gaps"] == [{"start": sc.iso(SINCE), "end": sc.iso(NOW), "cursor": 1}]
    q.initial_cursor = 1
    resumed = sc.run_query(q, SINCE)
    assert resumed.row["state"] == "ok" and resumed.row["kept"] == 1


def test_cursor_stall_keeps_window_incomplete():
    q = sc.Query("q", "bluesky", "watchlist", "a.b", 4, lambda cursor: ([], "same"), window_end=NOW)
    result = sc.run_query(q, SINCE)
    assert result.row["state"] == "incomplete"
    assert result.row["pages"] == 2
    assert result.row["error"] == "pagination cursor did not advance"
    assert sc.update_checkpoints({}, [result.row], sc.iso(NOW))["q"]["gaps"]


def test_first_failure_cannot_slide_away_the_initial_window():
    row = {"id": "new-query", "state": "failed", "window_start": t(240)}
    checkpoint = sc.update_checkpoints({}, [row], sc.iso(NOW))
    rules = {"default_lookback_hours": 4, "overlap_minutes": 10}
    assert sc.window_start(checkpoint, row["id"], NOW + timedelta(hours=20), rules) == SINCE
    assert checkpoint[row["id"]]["failed_window_start"] == t(240)


@pytest.mark.parametrize("minutes_ago", [20, 240])
def test_full_bluesky_timestamp_boundary_stays_incomplete(monkeypatch, minutes_ago):
    # Two posts sharing the cutoff may be only a subset of all posts at that
    # instant. Returning the same full page cannot prove that it is exhausted.
    raw = [bsky("a.b", "one", minutes_ago), bsky("a.b", "two", minutes_ago)]
    monkeypatch.setattr(sc, "http_get", lambda url, token=None: {"posts": raw})
    q = sc.Query("bluesky:auth", "bluesky", "search", "auth bypass", 4,
                 sc.bluesky_search("auth bypass", SINCE, 2), window_end=NOW)
    outcome = sc.run_query(q, SINCE)
    assert outcome.row["state"] == "incomplete"
    assert "time pagination did not advance" in outcome.row["error"]
    saved = sc.update_checkpoints({}, [outcome.row], sc.iso(NOW))[q.id]["gaps"]
    assert saved == [{"start": sc.iso(SINCE), "end": sc.iso(NOW)}]


def test_gap_boundaries_keep_subsecond_precision():
    boundary = NOW - timedelta(seconds=1, microseconds=123456)
    row = {"id": "bluesky:q", "state": "incomplete", "window_start": t(240),
           "oldest_reached": boundary.isoformat()}
    gap = sc.unread_gap(row)
    assert sc.parse_time(gap["end"]) == boundary


def test_native_mastodon_short_pages_and_late_arrivals_use_real_ids(monkeypatch):
    calls = []

    def fake(url, token=None):
        params = parse_qs(urlsplit(url).query)
        calls.append(params)
        assert params["since_id"] == ["saved-native-id"]
        cursor = params.get("max_id", [None])[0]
        if cursor is None:
            return [masto("m.s", "late", "opaque-new", 300, "late-federated RCE observation")]
        if cursor == "opaque-new":
            return [masto("m.s", "recent", "opaque-mid", 10, "new auth bypass")]
        assert cursor == "opaque-mid"
        return []

    monkeypatch.setattr(sc, "http_get", fake)
    q = sc.Query("m.s:tag:rce", "mastodon", "tag", "#rce", 3,
                 sc.mastodon_timeline("https://m.s/api/v1/timelines/tag/rce", 40, since_id="saved-native-id"),
                 window_end=NOW, chronological=False, resume_cursor=True,
                 native_timeline=True, native_since_id="saved-native-id")
    outcome = sc.run_query(q, SINCE)
    assert outcome.row["state"] == "ok" and outcome.row["pages"] == 3
    assert [post.author for post, _ in outcome.kept] == ["late", "recent"]
    assert outcome.row["high_water_id"] == "opaque-new"
    assert [call.get("max_id") for call in calls] == [None, ["opaque-new"], ["opaque-mid"]]


def test_native_gap_resumes_original_since_id_and_does_not_roll_back_high_water(monkeypatch):
    calls = []

    def fake(url, token=None):
        params = parse_qs(urlsplit(url).query)
        calls.append(params)
        cursor = params.get("max_id", [None])[0]
        if cursor is None:
            return [masto("m.s", "new", "head-id", 10)]
        if cursor == "head-id":
            return [masto("m.s", "missed", "middle-id", 20)]
        return []

    monkeypatch.setattr(sc, "http_get", fake)
    fetch = sc.mastodon_timeline("https://m.s/api/v1/timelines/tag/rce", 40, since_id="old-water-id")
    q = sc.Query("m.s:tag:rce", "mastodon", "tag", "#rce", 1, fetch,
                 window_end=NOW, chronological=False, resume_cursor=True,
                 native_timeline=True, native_since_id="old-water-id", fingerprint="original-query")
    first = sc.run_query(q, SINCE)
    checkpoints = sc.update_checkpoints({}, [first.row], sc.iso(NOW))
    gap, = checkpoints[q.id]["gaps"]
    assert checkpoints[q.id]["high_water_id"] == "head-id"
    assert gap["cursor"] == "head-id" and gap["since_id"] == "old-water-id"
    resumed = sc.Query(q.id + sc.BACKFILL, "mastodon", "tag", "#rce", 2,
                       sc.mastodon_timeline("https://m.s/api/v1/timelines/tag/rce", 40, since_id=gap["since_id"]),
                       backfill=True, window_end=NOW, chronological=False, initial_cursor=gap["cursor"],
                       resume_cursor=True, native_timeline=True, native_since_id=gap["since_id"],
                       fingerprint="original-query")
    outcome = sc.run_query(resumed, SINCE)
    assert outcome.row["state"] == "ok" and outcome.kept[0][0].author == "missed"
    updated = sc.update_checkpoints(checkpoints, [outcome.row], sc.iso(NOW + timedelta(hours=2)))[q.id]
    assert not updated.get("gaps") and updated["high_water_id"] == "head-id"
    assert all(call["since_id"] == ["old-water-id"] for call in calls)


def author_only_config():
    queries = {"rules": {"page_ceiling": 12, "default_lookback_hours": 4, "overlap_minutes": 10,
                         "backfill_pages": 2, "gap_max_hours": 12},
               "families": {}, "bluesky": {"families": [], "max_pages": {"default": 1}, "limit": 2},
               "mastodon": {"instances": {}, "skip_bot_accounts": True}}
    watchlist = {"bluesky": {"accounts": [{"handle": "a.b"}], "max_pages": 1, "limit": 2, "filter": "posts_no_replies"},
                 "mastodon": {"accounts": [], "max_pages": 1, "limit": 40}}
    return queries, watchlist


def test_watchlist_cursor_backfill_preserves_full_text_and_unknown_source_time(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("MASTODON_TOKEN", raising=False)
    config = author_only_config()
    monkeypatch.setattr(sc, "load_config", lambda root: config)
    calls = []
    long_text = "Detailed vulnerability observation. " * 25 + "No CVE assigned in this report."

    def fake(url, token=None):
        params = parse_qs(urlsplit(url).query)
        calls.append(params)
        if not params.get("cursor"):
            return {"feed": [{"post": bsky("a.b", "first", 10)}, {"post": bsky("a.b", "second", 15)}], "cursor": "opaque-author-cursor"}
        assert params["cursor"] == ["opaque-author-cursor"]
        missed = bsky("a.b", "missed", 200, long_text)
        del missed["record"]["createdAt"]
        return {"feed": [{"post": missed}]}

    monkeypatch.setattr(sc, "http_get", fake)
    first = sc.collect({"bluesky"}, pause=0, now=NOW)
    assert first["queries"][0]["state"] == "incomplete"
    second = sc.collect({"bluesky"}, pause=0, now=NOW + timedelta(hours=2))
    backfill, = [row for row in second["queries"] if row.get("backfill")]
    assert backfill["watchlist"] and backfill["state"] == "ok"
    missed, = [row for row in json.loads((tmp_path / "social-candidates.json").read_text()) if row["url"].endswith("/missed")]
    assert missed["text"] == long_text
    assert missed["source_created_at"] is None and missed["created_at"] == t(200)
    assert calls[-1]["cursor"] == ["opaque-author-cursor"]
    assert not json.loads((tmp_path / "social-checkpoints.json").read_text())["bluesky:watch:a.b"].get("gaps")


def test_changed_query_filter_replays_gap_instead_of_reusing_its_cursor(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("MASTODON_TOKEN", raising=False)
    config = author_only_config()
    monkeypatch.setattr(sc, "load_config", lambda root: config)
    calls = []

    def fake(url, token=None):
        params = parse_qs(urlsplit(url).query)
        calls.append(params)
        return {"feed": [{"post": bsky("a.b", "first", 10)}, {"post": bsky("a.b", "second", 15)}], "cursor": "old-cursor"}

    monkeypatch.setattr(sc, "http_get", fake)
    sc.collect({"bluesky"}, pause=0, now=NOW)
    config[1]["bluesky"]["filter"] = "posts_with_replies"
    sc.collect({"bluesky"}, pause=0, now=NOW + timedelta(hours=2))
    assert len(calls) == 3
    assert calls[-1]["filter"] == ["posts_with_replies"] and "cursor" not in calls[-1]


def test_backlog_age_is_reported_without_erasing_the_window():
    initial_gap = {"start": t(1500), "end": t(1450), "cursor": "opaque", "since_id": "baseline"}
    checkpoints = {"q": {"gaps": [initial_gap]}}
    updated = sc.update_checkpoints(checkpoints, [{"id": "q", "state": "empty", "window_start": t(240)}], sc.iso(NOW))["q"]
    assert updated["gaps"] == [initial_gap] and updated["stale_gap_count"] == 1


def test_more_than_three_unread_windows_are_retained_oldest_first():
    gaps = [{"start": t(100 + i * 10), "end": t(90 + i * 10)} for i in range(6)]
    saved = sc.prune_gaps(gaps, NOW, 12)
    assert len(saved) == 6
    assert saved[0] == gaps[-1]


def test_prepaid_x_record_does_not_double_charge(network, tmp_path):
    sc.budget_ledger.sync(1000, 1000, NOW)
    sc.budget_ledger.reserve(2, "scan", NOW)
    sc.record(record_args(pages=2, prepaid=True), now=NOW)
    assert sc.x_used_today(NOW) == 2


def test_denylisted_authors_are_dropped_from_every_family_but_watchlist_bots_are_kept(network, tmp_path):
    (tmp_path / "root").mkdir()
    statuses = [masto("m.s", "watcher", 2, 5, bot=True)]
    fetch = lambda cursor: ([sc.mastodon_post(s) for s in statuses], None)
    watch = sc.run_query(sc.Query("m:watch", "mastodon", "watchlist", "w", 1, fetch, None, None, True), SINCE)
    assert [post.author for post, _ in watch.kept] == ["watcher"], "a watchlist account flagged bot is still read"
    assert "cvedotnew" in sc.denied_authors(sc.load_denylist(), "x")


def test_candidates_feed_straight_into_seen_posts_filter(network, tmp_path):
    import seen_posts
    sc.collect({"bluesky"}, pause=0, now=NOW)
    entries, as_json = seen_posts.read_entries((tmp_path / "social-candidates.json").read_text())
    assert as_json and entries
    assert all(seen_posts.normalize(entry["url"]) for entry in entries)


def test_summary_lists_incomplete_and_failed_queries():
    report = {"run_started_at": t(0), "candidates": 2, "totals": {"ok": 1, "failed": 1},
              "queries": [{"id": "a", "state": "ok", "pages": 1, "max_pages": 1},
                          {"id": "b", "state": "failed", "pages": 0, "max_pages": 1, "error": "HTTP 500"}]}
    lines = sc.summary_lines(report)
    assert "candidates 2" in lines[0] and len(lines) == 2 and "HTTP 500" in lines[1]


def test_each_run_is_kept_in_the_report_history(network, tmp_path):
    sc.collect({"bluesky"}, pause=0, now=NOW)
    assert not (tmp_path / sc.HISTORY_FILE).exists(), "the first run is still the live report"
    sc.collect({"bluesky"}, pause=0, now=NOW + timedelta(hours=2))
    sc.record(record_args(), now=NOW + timedelta(hours=2, minutes=5))
    sc.collect({"bluesky"}, pause=0, now=NOW + timedelta(hours=4))
    runs = [json.loads(line) for line in (tmp_path / sc.HISTORY_FILE).read_text().splitlines()]
    assert [r["run_started_at"] for r in runs] == [sc.iso(NOW), sc.iso(NOW + timedelta(hours=2))]
    assert any(q["id"] == "x:auth" for q in runs[1]["queries"]), "X rows recorded later join their run"
    assert all(set(q) <= {"id", "platform", "state", "pages", "posts", "kept", "error"} for q in runs[0]["queries"])
    lines = sc.history_lines(tmp_path)
    assert lines[0].startswith("2 runs") and any("bluesky:auth:auth-bypass" in line for line in lines)


def test_apostrophe_terms_match_curly_apostrophes():
    pattern = sc.term_pattern("\"we're seeing\"")
    assert pattern.search("We’re seeing exploitation of the new Ivanti flaw")
    assert pattern.search("we're seeing scanning")
    families = {"firsthand": {"terms": ["\"we're seeing\""], "contextual": True, "context_terms": ["exploitation"]}}
    assert sc.matching_families("We’re seeing exploitation in our logs", families) == ["firsthand"]
    assert sc.matching_families("We’re seeing great weather", families) == []


def test_record_takes_the_window_start_from_the_saved_plan(network, tmp_path):
    plan = sc.x_plan(now=NOW)
    sc.save_plan(plan, now=NOW)
    args = record_args(window_start=None, query=None, family=None, state="incomplete", oldest=t(200))
    row = sc.record(args, now=NOW + timedelta(minutes=5))
    planned = next(r for r in plan if r["id"] == "x:auth")
    assert row["window_start"] == planned["start_time"] and row["family"] == "auth" and row["query"] == planned["query"]
    gaps = json.loads((tmp_path / "social-checkpoints.json").read_text())["x:auth"]["gaps"]
    assert gaps == [{"start": planned["start_time"], "end": t(200)}], "the unread part of the window is kept"


def test_record_refuses_to_drop_an_unread_window_without_a_start(network, tmp_path):
    with pytest.raises(sc.RecordError):
        sc.record(record_args(window_start=None, state="incomplete"), now=NOW)
    assert not (tmp_path / "social-checkpoints.json").exists(), "nothing advanced"
    row = sc.record(record_args(window_start=None, state="failed", pages=0, error="HTTP 503"), now=NOW)
    assert row["state"] == "failed"


def test_a_stale_plan_is_not_used(network, tmp_path):
    sc.save_plan(sc.x_plan(now=NOW), now=NOW - timedelta(hours=5))
    with pytest.raises(sc.RecordError):
        sc.record(record_args(window_start=None), now=NOW)
