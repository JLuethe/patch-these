"""One editor at a time, safe synchronization, item-level recovery, and the feed-alert inbox."""
from datetime import datetime, timedelta, timezone
import json
import subprocess

import pytest

import editor_lock
import recover_pending
import safe_sync
import wake_inbox

NOW = datetime(2026, 12, 4, 10, 0, tzinfo=timezone.utc)


@pytest.fixture(autouse=True)
def state(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    return tmp_path / "state"


# ---------- editor lock ----------

def test_a_second_editor_waits_and_gives_up_while_the_lease_is_live():
    lock, holder = editor_lock.try_acquire("scheduled", timedelta(minutes=45), NOW)
    assert lock and holder is None
    again, holder = editor_lock.try_acquire("wake", timedelta(minutes=45), NOW + timedelta(minutes=10))
    assert again is None and holder["owner"] == "scheduled"


def test_an_expired_lease_is_taken_over_and_says_so(state):
    editor_lock.try_acquire("scheduled", timedelta(minutes=45), NOW)
    lock, _ = editor_lock.try_acquire("wake", timedelta(minutes=45), NOW + timedelta(minutes=46))
    assert lock["owner"] == "wake" and lock["took_over"]["owner"] == "scheduled"
    assert list(state.glob("editor.lock.expired-*")), "the old lease is kept for the record"


def test_only_the_holder_can_release_or_renew():
    lock, _ = editor_lock.try_acquire("scheduled", timedelta(minutes=45), NOW)
    with pytest.raises(PermissionError):
        editor_lock.release("not-the-token")
    renewed = editor_lock.renew(lock["token"], timedelta(minutes=45), NOW + timedelta(minutes=30))
    assert renewed["expires_at"] == "2026-12-04T11:15:00Z"
    editor_lock.release(lock["token"])
    assert editor_lock.read_lock() is None


def test_acquire_waits_for_a_release():
    first, _ = editor_lock.try_acquire("scheduled", timedelta(minutes=45), NOW)
    ticks = iter([NOW + timedelta(seconds=s) for s in range(0, 600, 20)])
    released = []

    def sleep(_):
        if not released:
            editor_lock.release(first["token"])
            released.append(True)

    lock, _ = editor_lock.acquire("wake", timedelta(minutes=45), timedelta(minutes=5), clock=lambda: next(ticks), sleep=sleep)
    assert lock["owner"] == "wake"


# ---------- item-level recovery ----------

def item(item_id, **fields):
    return {"id": item_id, "summary": "s", **fields}


def edition(items, corrections=(), updated="2026-12-04T10:00:00Z", **extra):
    return {"digest_date": "2026-12-04", "updated_at": updated, "items": items, "corrections": list(corrections), **extra}


def test_recovery_adds_new_items_and_never_drops_newer_work():
    base = edition([item("a")])
    ours = edition([item("a"), item("mine")], corrections=[{"at": "10:05", "note": "added mine"}], updated="2026-12-04T10:05:00Z")
    theirs = edition([item("a"), item("theirs")], corrections=[{"at": "10:03", "note": "added theirs"}],
                     updated="2026-12-04T10:03:00Z")
    merged, report = recover_pending.merge_edition(base, ours, theirs)
    assert [i["id"] for i in merged["items"]] == ["a", "theirs", "mine"]
    assert report["added"] == ["mine"] and not report["conflicts"]
    assert [c["note"] for c in merged["corrections"]] == ["added theirs", "added mine"]
    assert merged["updated_at"] == "2026-12-04T10:05:00Z"


def test_recovery_updates_only_items_main_left_alone_and_reports_conflicts():
    base = edition([item("a"), item("b"), item("c")])
    ours = edition([item("a", summary="ours"), item("b", summary="ours"), item("c")])
    theirs = edition([item("a"), item("b", summary="theirs"), item("c", summary="theirs")])
    merged, report = recover_pending.merge_edition(base, ours, theirs)
    by_id = {i["id"]: i["summary"] for i in merged["items"]}
    assert by_id == {"a": "ours", "b": "theirs", "c": "theirs"}
    assert report["updated"] == ["a"] and [c["id"] for c in report["conflicts"]] == ["b"]


def test_recovery_reports_but_does_not_apply_a_local_removal():
    base = edition([item("a"), item("b")])
    merged, report = recover_pending.merge_edition(base, edition([item("a")]), edition([item("a"), item("b")]))
    assert [i["id"] for i in merged["items"]] == ["a", "b"] and report["removed_locally"] == ["b"]


def test_a_day_file_that_never_reached_main_is_restored_whole():
    ours = edition([item("a")])
    merged, report = recover_pending.merge_edition(None, ours, None)
    assert merged == ours and report["new_edition"]


# ---------- safe sync on a real git repository ----------

def _git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def _write(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n")


@pytest.fixture
def repos(tmp_path):
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "--bare", "-b", "main", str(remote))
    work, other = tmp_path / "work", tmp_path / "other"
    for clone in (work, other):
        _git(tmp_path, "clone", "-q", str(remote), str(clone))
        _git(clone, "config", "user.name", "T")
        _git(clone, "config", "user.email", "t@example.invalid")
    _git(work, "checkout", "-q", "-b", "main")
    _write(work / "data" / "2026-12-04.json", edition([item("a")]))
    _git(work, "add", ".")
    _git(work, "commit", "-q", "-m", "seed")
    _git(work, "push", "-q", "origin", "HEAD:main")
    _git(other, "pull", "-q", "origin", "main")
    _git(other, "checkout", "-q", "main")
    return remote, work, other


def test_a_clean_checkout_fast_forwards(repos):
    remote, work, other = repos
    _write(other / "data" / "2026-12-04.json", edition([item("a"), item("theirs")]))
    _git(other, "commit", "-qam", "theirs")
    _git(other, "push", "-q", "origin", "main")
    code, result = safe_sync.sync(work)
    assert code == 0 and result["synced"] and "preserved" not in result
    assert _git(work, "rev-parse", "HEAD") == _git(other, "rev-parse", "HEAD")


def test_unpublished_edits_are_saved_then_merged_back_item_by_item(repos, state):
    remote, work, other = repos
    # Another run publishes "theirs" while this checkout has an unpublished commit and a dirty edit.
    _write(other / "data" / "2026-12-04.json", edition([item("a"), item("theirs")]))
    _git(other, "commit", "-qam", "theirs")
    _git(other, "push", "-q", "origin", "main")
    _write(work / "data" / "2026-12-04.json", edition([item("a"), item("mine")]))
    _git(work, "commit", "-qam", "mine, push failed")
    _write(work / "data" / "2026-12-05.json", edition([item("tomorrow")]))
    code, result = safe_sync.sync(work)
    assert code == 0 and result["synced"] and len(result["preserved"]) == 2 and result["patch"]
    assert _git(work, "rev-parse", "HEAD") == _git(other, "rev-parse", "HEAD")
    assert not (work / "data" / "2026-12-05.json").exists()
    results = recover_pending.merge_all(apply=True, root=work)
    on_disk = json.loads((work / "data" / "2026-12-04.json").read_text())
    assert [i["id"] for i in on_disk["items"]] == ["a", "theirs", "mine"]
    assert json.loads((work / "data" / "2026-12-05.json").read_text())["items"][0]["id"] == "tomorrow"
    assert not any(r["conflicts"] for r in results)


def test_archive_waits_until_recovered_items_are_on_main(repos, state):
    remote, work, other = repos
    _write(work / "data" / "2026-12-04.json", edition([item("a"), item("mine")]))
    safe_sync.sync(work)
    recover_pending.merge_all(apply=True, root=work)
    assert recover_pending.archive(work)[0]["archived"] is False
    _git(work, "commit", "-qam", "recovered")
    _git(work, "push", "-q", "origin", "main")
    assert recover_pending.archive(work)[0]["archived"] is True
    assert not recover_pending.snapshots(None) or all(m["status"] == "archived" for _, m in recover_pending.snapshots(None))


def test_other_local_changes_stop_the_sync_untouched(repos):
    remote, work, other = repos
    (work / "scripts").mkdir()
    (work / "scripts" / "local_hack.py").write_text("print('x')\n")
    code, result = safe_sync.sync(work)
    assert code == safe_sync.NEEDS_A_PERSON and result["other"] == ["scripts/local_hack.py"]
    assert (work / "scripts" / "local_hack.py").exists()


# ---------- feed-alert inbox ----------

def test_the_inbox_keeps_an_alert_until_it_is_marked_done():
    body = {"reason": "feed", "total": 30, "rows": [{"id": str(n)} for n in range(10)]}
    entry = wake_inbox.save(body, NOW)
    assert entry["truncated"] and entry["total"] == 30 and entry["rows_in_body"] == 10
    assert wake_inbox.save(body, NOW + timedelta(minutes=1))["id"] == entry["id"], "a redelivered body is not duplicated"
    assert [e["id"] for e in wake_inbox.entries()] == [entry["id"]]
    with pytest.raises(ValueError):
        wake_inbox.done(entry["id"], " ")
    wake_inbox.done(entry["id"], "published one item; skipped nine unrelated rows", NOW)
    assert wake_inbox.entries() == []
    assert wake_inbox.prune(14, NOW + timedelta(days=15)) == 1
