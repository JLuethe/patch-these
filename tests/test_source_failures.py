"""Failure ledger: one entry per failing source, under PT_STATE_DIR, never the repo."""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from source_failures import apply, combine, list_lines

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "source_failures.py"


def test_a_new_failure_is_stored_and_a_repeat_keeps_first_failed(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    first = apply({"lobsters:security": "HTTP 500"}, NOW)
    assert first["resolved"] == [] and first["ongoing"] == []
    assert first["new"] == [{
        "source": "lobsters:security",
        "first_failed": "2026-12-05T12:00:00Z",
        "last_seen": "2026-12-05T12:00:00Z",
        "last_error": "HTTP 500",
    }]
    stored = json.loads((tmp_path / "failures.json").read_text())["failures"]
    assert list(stored) == ["lobsters:security"]
    later = apply({"lobsters:security": "HTTP 503"}, NOW + timedelta(hours=2))
    assert later["new"] == [] and [e["source"] for e in later["resolved"]] == []
    assert later["ongoing"] == [{
        "source": "lobsters:security",
        "first_failed": "2026-12-05T12:00:00Z",
        "last_seen": "2026-12-05T14:00:00Z",
        "last_error": "HTTP 503",
    }]


def test_a_success_clears_the_entry_and_an_unchecked_source_stays(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    apply({"lobsters:security": "HTTP 500", "telegram:chan": "HTTP 404"}, NOW)
    result = apply({"lobsters:security": None}, NOW + timedelta(hours=2))
    assert [e["source"] for e in result["resolved"]] == ["lobsters:security"]
    assert result["resolved"][0]["last_error"] == "HTTP 500"
    assert result["resolved"][0]["first_failed"] == "2026-12-05T12:00:00Z"
    assert [e["source"] for e in result["ongoing"]] == ["telegram:chan"]
    assert [e["source"] for e in result["new"]] == []
    quiet = apply({"hacker-news:CVE": None}, NOW + timedelta(hours=4))
    assert quiet["resolved"] == [] and [e["source"] for e in quiet["ongoing"]] == ["telegram:chan"]
    assert list(json.loads((tmp_path / "failures.json").read_text())["failures"]) == ["telegram:chan"]


def test_combine_keeps_this_runs_new_failure_out_of_ongoing():
    entry = lambda source, error: {"source": source, "first_failed": "t", "last_seen": "t", "last_error": error}
    first = {"new": [entry("a", "HTTP 500")], "resolved": [], "ongoing": [entry("b", "old")]}
    second = {"new": [], "resolved": [entry("c", "was")], "ongoing": [entry("a", "HTTP 500"), entry("b", "old")]}
    result = combine(first, second)
    assert [e["source"] for e in result["new"]] == ["a"]
    assert [e["source"] for e in result["resolved"]] == ["c"]
    assert [e["source"] for e in result["ongoing"]] == ["b"]


def test_list_prints_open_failures_and_stays_outside_the_repo(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    apply({"bluesky:file_request:ssrf": "HTTP 500"}, NOW)
    lines = list_lines()
    assert lines[0] == "1 open source failure"
    assert lines[1].startswith("  bluesky:file_request:ssrf  since 2026-12-05T12:00:00Z  last 2026-12-05T12:00:00Z  HTTP 500")
    assert (tmp_path / "state" / "failures.json").is_file()
    repo = Path(__file__).resolve().parents[1]
    assert not (repo / "failures.json").exists()
    assert list_lines({}) == ["no open source failures"]


def test_command_line_list_uses_pt_state_dir(tmp_path):
    env = {"PT_STATE_DIR": str(tmp_path / "state"), "PATH": "/usr/bin:/bin"}
    run = lambda *args: subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=env, check=True)
    assert run("list").stdout.strip() == "no open source failures"
    path = tmp_path / "state" / "failures.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"failures": {"mastodon.social:search": {
        "source": "mastodon.social:search", "first_failed": "2026-12-05T12:00:00Z",
        "last_seen": "2026-12-05T12:00:00Z", "last_error": "HTTP 422"}}}) + "\n")
    out = run("list").stdout
    assert "mastodon.social:search" in out and "HTTP 422" in out
