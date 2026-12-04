"""Direct-publish decisions that do not touch the network or git."""

from datetime import datetime, timezone

from publish_direct import blocking_dead, commit_message, reported_new_dead


def test_commit_message_uses_pacific_time():
    when = datetime(2026, 11, 26, 23, 15, tzinfo=timezone.utc)
    assert commit_message([__import__("pathlib").Path("data/2026-11-26.json")], when) == "Update 2026-11-26 edition (15:15 PT run)"


def test_new_nonsocial_dead_links_are_reported_and_do_not_block():
    results = [
        {"target": "https://vendor.example/new", "status": "dead", "kind": "external", "detail": "HTTP 404"},
        {"target": "https://vendor.example/old", "status": "dead", "kind": "external", "detail": "HTTP 404"},
        {"target": "https://x.com/example/status/1", "status": "inconclusive", "kind": "external", "detail": "login"},
        {"target": "README.md", "status": "dead", "kind": "local", "detail": "missing"},
    ]
    new_urls = {"https://vendor.example/new"}
    assert [item["target"] for item in reported_new_dead(results, new_urls)] == ["https://vendor.example/new"]
    assert [item["target"] for item in blocking_dead(results, new_urls)] == ["https://vendor.example/old", "README.md"]


def _git(cwd, *args):
    import subprocess
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def _repo_with_remote(tmp_path):
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "--bare", "-b", "main", str(remote))
    work = tmp_path / "work"
    _git(tmp_path, "clone", str(remote), str(work))
    _git(work, "config", "user.name", "Test")
    _git(work, "config", "user.email", "test@example.invalid")
    _git(work, "checkout", "-b", "main")
    (work / "data").mkdir()
    (work / "data" / "edition.json").write_text("{}\n")
    _git(work, "add", ".")
    _git(work, "commit", "-m", "seed")
    _git(work, "push", "origin", "HEAD:main")
    return remote, work


def test_a_failed_push_is_retried_even_when_the_tree_is_clean(tmp_path, capsys):
    from publish_direct import commit_and_push
    remote, work = _repo_with_remote(tmp_path)
    (work / "data" / "edition.json").write_text('{"changed": true}\n')
    # First attempt: the push fails (unreachable remote), but the commit is made.
    missing = str(tmp_path / "missing.git")
    assert commit_and_push(work, ["data/edition.json"], "Update edition", missing) != 0
    assert _git(work, "status", "--porcelain") == ""
    assert _git(remote, "log", "-1", "--format=%s", "main") == "seed"
    # Second attempt: the tree is clean, but the waiting commit must still be pushed.
    assert commit_and_push(work, ["data/edition.json"], "Update edition", str(remote)) == 0
    assert _git(remote, "log", "-1", "--format=%s", "main") == "Update edition"
    assert "have not reached main yet" in capsys.readouterr().out


def test_nothing_to_publish_only_when_main_has_every_commit(tmp_path, capsys):
    from publish_direct import commit_and_push
    remote, work = _repo_with_remote(tmp_path)
    assert commit_and_push(work, ["data/edition.json"], "Update edition", str(remote)) == 0
    assert "Nothing to publish" in capsys.readouterr().out
    assert _git(remote, "log", "-1", "--format=%s", "main") == "seed"


def test_an_unreachable_remote_with_a_clean_tree_is_not_success(tmp_path):
    from publish_direct import commit_and_push
    _remote, work = _repo_with_remote(tmp_path)
    assert commit_and_push(work, ["data/edition.json"], "Update edition", str(tmp_path / "missing.git")) != 0


# Fast path detection and the no-change exit.

import copy
import json
import subprocess
import sys
from pathlib import Path

import editions as fx
from publish_direct import editions_changed, fast_path_check, fast_path_reason

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "publish_direct.py"


def _base():
    return fx.edition(fx.DAY_TWO, [fx.item("new-server", "New Server", cve="CVE-2030-20001"), fx.early_signal()])


def _lead(item_id="second-lead"):
    lead = fx.early_signal()
    lead["id"] = item_id
    return lead


def test_adding_or_editing_early_signals_is_fast_path_eligible():
    old = _base()
    new = copy.deepcopy(old)
    new["items"].append(_lead())
    new["items"][1]["summary"] += " A second post repeats the claim."
    new["updated_at"] = "2030-03-02T20:00:00Z"
    new["corrections"] = [{"at": "2030-03-02T20:00:00Z", "summary": "Reworded the lead."}]
    assert fast_path_reason(old, new) is None


def test_verified_changes_promotions_and_removals_need_the_full_path():
    old = _base()
    changed = copy.deepcopy(old)
    changed["items"][0]["action"] = "Upgrade now."
    assert "not an early signal" in fast_path_reason(old, changed)
    promoted = copy.deepcopy(old)
    promoted["items"][1]["verification"] = "verified"
    assert "not an early signal" in fast_path_reason(old, promoted)
    demoted = copy.deepcopy(old)
    demoted["items"][0] = {**demoted["items"][0], "verification": "early_signal"}
    assert "was verified before" in fast_path_reason(old, demoted)
    removed = copy.deepcopy(old)
    removed["items"].pop()
    assert "removed" in fast_path_reason(old, removed)
    featured = copy.deepcopy(old)
    featured["featured_item_ids"] = []
    assert "featured_item_ids" in fast_path_reason(old, featured)
    added_verified = copy.deepcopy(old)
    added_verified["items"].append(fx.item("other", "Other", cve="CVE-2030-20009"))
    assert "not an early signal" in fast_path_reason(old, added_verified)
    assert "new on main" in fast_path_reason(None, old)


def _seed_repo(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "data").mkdir()
    path = repo / "data" / f"{fx.DAY_TWO}.json"
    path.write_text(json.dumps(_base(), indent=2) + "\n")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    return repo, path


def test_fast_path_check_compares_with_origin_main(tmp_path):
    repo, path = _seed_repo(tmp_path)
    edition = json.loads(path.read_text())
    edition["items"].append(_lead())
    path.write_text(json.dumps(edition, indent=2) + "\n")
    (repo / "README.md").write_text("generated\n")
    assert fast_path_check(repo) is None
    (repo / "scripts.py").write_text("print()\n")
    assert "outside data" in fast_path_check(repo)
    (repo / "scripts.py").unlink()
    edition["items"][0]["action"] = "Upgrade now."
    path.write_text(json.dumps(edition, indent=2) + "\n")
    assert "not an early signal" in fast_path_check(repo)


def test_unchanged_editions_are_detected(tmp_path):
    repo, path = _seed_repo(tmp_path)
    assert not editions_changed(repo, [path])
    path.write_text(path.read_text().replace("New Server", "Newer Server"))
    assert editions_changed(repo, [path])


def test_a_run_with_no_edition_change_exits_cleanly_without_a_commit(tmp_path):
    """Runs against this checkout: the committed editions match HEAD only when untouched."""
    root = SCRIPT.parents[1]
    latest = sorted((root / "data").glob("????-??-??.json"))[-1]
    if editions_changed(root, [latest]):
        import pytest
        pytest.skip("the working copy has an edited edition")
    head = _git(root, "rev-parse", "HEAD")
    completed = subprocess.run([sys.executable, str(SCRIPT), "--dry-run", str(latest)], cwd=root, capture_output=True, text=True)
    assert completed.returncode == 0
    assert "Nothing to publish" in completed.stdout and "pytest" not in completed.stdout
    assert _git(root, "rev-parse", "HEAD") == head


def test_the_published_editions_own_site_urls_do_not_block_but_other_dead_links_do():
    from publish_direct import undeployed_prefixes
    site = "https://jluethe.github.io/patch-these"
    undeployed = undeployed_prefixes([Path("data/2026-11-27.json")], site)
    dead = lambda target: {"target": target, "status": "dead", "kind": "external", "detail": "HTTP 404"}
    results = [
        dead(f"{site}/digests/2026-11-27/"),
        dead(f"{site}/digests/2026-11-27/#item-example"),
        dead(f"{site}/digests/2026-11-27.md"),
        dead(f"{site}/data/2026-11-27.json"),
        dead(f"{site}/digests/2026-11-26/"),          # an already-published day still blocks
        dead(f"{site}/digests/2026-11-270/"),         # not the same date
        dead("https://vendor.example/old"),
        {"target": "digests/2026-11-27.md", "status": "dead", "kind": "local", "detail": "missing"},
    ]
    assert [item["target"] for item in blocking_dead(results, set(), undeployed)] == [
        f"{site}/digests/2026-11-26/",
        f"{site}/digests/2026-11-270/",
        "https://vendor.example/old",
        "digests/2026-11-27.md",
    ]
    assert len(blocking_dead(results, set())) == len(results)


def test_push_token_falls_back_to_the_origin_url_when_the_environment_has_none(tmp_path, monkeypatch):
    from publish_direct import push_token
    repo = tmp_path / "clone"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", "https://x-access-token:abc123@github.com/JLuethe/patch-these.git"], check=True)
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    assert push_token(repo) == "abc123"
    monkeypatch.setenv("GITHUB_TOKEN", "fromenv")
    assert push_token(repo) == "fromenv"
    subprocess.run(["git", "-C", str(repo), "remote", "set-url", "origin", "https://github.com/JLuethe/patch-these.git"], check=True)
    monkeypatch.delenv("GITHUB_TOKEN")
    assert push_token(repo) == ""


def test_a_failed_publish_keeps_a_copy_of_the_edition(tmp_path, monkeypatch):
    from datetime import datetime, timezone
    from publish_direct import save_pending
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    edition = tmp_path / "2026-11-30.json"
    edition.write_text('{"digest_date": "2026-11-30"}')
    saved = save_pending([edition], datetime(2026, 12, 2, 8, 0, tzinfo=timezone.utc))
    assert saved == [tmp_path / "state" / "pending" / "2026-11-30-20261202T080000Z.json"]
    assert saved[0].read_text() == edition.read_text()


def test_a_saved_copy_records_its_base_commit(tmp_path, monkeypatch):
    import json
    from publish_direct import save_pending
    remote, work = _repo_with_remote(tmp_path)
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    edition = work / "data" / "edition.json"
    edition.write_text('{"edited": true}\n')
    saved = save_pending([edition], reason="validation or build failed", root=work)
    meta = json.loads(saved[0].with_suffix(".meta.json").read_text())
    assert meta["base_commit"] == _git(work, "rev-parse", "HEAD")
    assert meta["edition"] == "data/edition.json" and meta["reason"] == "validation or build failed"
    assert meta["status"] == "pending"


def test_a_build_or_validation_failure_also_keeps_a_copy(tmp_path, monkeypatch):
    """Before 2026-12-04 only commit and push failures saved the edition; a reset then lost the rest."""
    import subprocess
    import publish_direct as pd
    remote, work = _repo_with_remote(tmp_path)
    edition = work / "data" / "2026-12-01.json"
    edition.write_text('{"digest_date": "2026-12-01"}\n')
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setattr(pd, "ROOT", work)
    monkeypatch.setattr(pd, "editions_changed", lambda root, paths: True)
    monkeypatch.setattr(pd, "_run", lambda command, cwd, token="": subprocess.CompletedProcess(command, 1, "", "boom"))
    assert pd.main(["data/2026-12-01.json"]) == 1
    saved = sorted((tmp_path / "state" / "pending").glob("2026-12-01-*.json"))
    copies = [path for path in saved if not path.name.endswith(".meta.json")]
    assert len(copies) == 1 and copies[0].read_text() == edition.read_text()
    assert "validation or build failed" in copies[0].with_suffix(".meta.json").read_text()


def test_a_dry_run_failure_saves_nothing(tmp_path, monkeypatch):
    import subprocess
    import publish_direct as pd
    remote, work = _repo_with_remote(tmp_path)
    (work / "data" / "2026-12-01.json").write_text("{}\n")
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path / "state"))
    monkeypatch.setattr(pd, "ROOT", work)
    monkeypatch.setattr(pd, "editions_changed", lambda root, paths: True)
    monkeypatch.setattr(pd, "_run", lambda command, cwd, token="": subprocess.CompletedProcess(command, 1, "", ""))
    assert pd.main(["--dry-run", "data/2026-12-01.json"]) == 1
    assert not (tmp_path / "state" / "pending").exists()
