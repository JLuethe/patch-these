"""scripts/detection_report.py summarizes how early the early signals were."""
from datetime import date
import json
import shutil

import editions as fx
import detection_report


def test_report_counts_types_bots_and_lead_time(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "social").mkdir()
    shutil.copy(fx.ROOT / "social" / "denylist.json", tmp_path / "social" / "denylist.json")
    bot = fx.source("bot", kind="social_report", url="https://x.com/cvedotnew/status/1", supports=["summary"])
    new = fx.early_signal("new-lead", discovery={"type": "new_flaw", "original_url": "https://x.com/example/status/1234567890",
                                                 "original_published_at": "2030-03-01T08:00:00Z", "first_seen_at": "2030-03-01T10:00:00Z"})
    echo = fx.early_signal("echo", cves=["CVE-2030-1"], sources=[bot], discovery={"type": "advisory_echo"})
    day_one = fx.edition(fx.DAY_ONE, [new, echo])
    day_two = fx.edition(fx.DAY_TWO, [fx.item("new-lead")])
    for payload in (day_one, day_two):
        (tmp_path / "data" / f"{payload['digest_date']}.json").write_text(json.dumps(payload))
    result = detection_report.report(tmp_path, days=7, today=date(2030, 3, 2))
    assert result["early_signals"] == 2 and result["no_cve"] == 1
    assert result["by_discovery_type"] == {"new_flaw": 1, "advisory_echo": 1}
    assert result["bot_only"] == ["2030-03-01 echo"]
    assert result["lead_hours_median"] == 2.0
    assert result["promoted"] == [{"id": "new-lead", "days": 1}]
    assert {"account": "x:cvedotnew", "citations": 1, "denylisted": True} in result["top_accounts"]
    assert "Found only through repost-bot posts: 1" in detection_report.markdown(result)


def test_search_quality_counts_pages_per_published_lead(tmp_path):
    state = tmp_path / "state"
    (state / "wake-inbox").mkdir(parents=True)
    runs = [{"run_started_at": "2030-03-02T10:00:00Z", "queries": [
        {"id": "x:firsthand", "state": "ok", "pages": 2, "posts": 40},
        {"id": "x:catchup", "state": "incomplete", "pages": 4, "posts": 100},
        {"id": "bluesky:firsthand:we-re-seeing", "state": "ok", "pages": 1, "posts": 3},
        {"id": "x:watchlist2", "state": "ok", "pages": 3, "posts": 60}]}]
    (state / "social-report-history.jsonl").write_text("\n".join(json.dumps(run) for run in runs) + "\n")
    (state / "social-checkpoints.json").write_text(json.dumps({"x:catchup": {"gaps": [{"start": "2030-03-02T08:00:00Z", "end": "2030-03-02T09:00:00Z"}]}}))
    (state / "early-signals.json").write_text(json.dumps([{"id": "early-1", "queue_status": "deferred", "first_queued_at": "2030-03-01T00:00:00Z"},
                                                          {"id": "early-2", "queue_status": "published"}]))
    (state / "wake-inbox" / "a.json").write_text(json.dumps({"id": "a", "status": "open", "received_at": "2030-03-02T01:00:00Z"}))
    result = {"detected_via_families": {"firsthand": 1}}
    quality = detection_report.search_quality(state, result, tmp_path, 7, date(2030, 3, 2))
    assert quality["families"]["firsthand"] == {"queries_run": 2, "pages": 3, "posts": 43, "x_pages": 2,
                                                "incomplete_or_failed": 0, "published_leads": 1, "x_pages_per_published_lead": 2.0}
    assert quality["families"]["catchup"]["x_pages_per_published_lead"] is None
    assert quality["families"]["watchlist"]["x_pages"] == 3
    assert quality["oldest_gap"] == ("2030-03-02T08:00:00Z", "x:catchup")
    assert quality["open_no_cve_leads"] == 1 and quality["open_inbox_entries"] == 1
    summary = {"window": "w", "editions": 0, "early_signals": 0, "no_cve": 0, "named_a_cve": 0, "by_discovery_type": {},
               "bot_only": [], "lead_hours_median": None, "lead_hours_samples": 0, "promoted": [],
               "promotion_days_median": None, "top_accounts": [], "search_quality": quality}
    text = detection_report.markdown(summary)
    assert "## Search quality" in text and "| firsthand | 2 | 3 | 43 | 2 | 0 | 1 | 2.0 |" in text
