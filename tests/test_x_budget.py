"""X requests must be charged atomically before a caller can use the daily allowance."""

from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import multiprocessing

import pytest

import x_budget as xb


NOW = datetime(2026, 12, 3, 20, tzinfo=timezone.utc)


@pytest.fixture
def state(tmp_path, monkeypatch):
    monkeypatch.setenv("PT_STATE_DIR", str(tmp_path))
    return tmp_path / "x-usage.json"


def test_scan_reserve_and_absolute_cap_denials_do_not_change_ledger(state):
    xb.sync(1000, 1000, NOW)
    assert xb.reserve(739, "scan", NOW) == 739
    assert xb.reserve(1, "scan", NOW) == 740
    before = state.read_bytes()
    with pytest.raises(xb.BudgetExceeded):
        xb.reserve(1, "scan", NOW)
    assert state.read_bytes() == before
    assert xb.reserve(30, "lookup", NOW) == 770
    assert xb.reserve(30, "wake", NOW) == 800
    before = state.read_bytes()
    with pytest.raises(xb.BudgetExceeded):
        xb.reserve(1, "lookup", NOW)
    assert state.read_bytes() == before


def test_provider_sync_only_increases_usage_and_spend_keeps_actual_overage(state):
    xb.sync(1000, 1000, NOW)
    xb.reserve(100, "scan", NOW)
    assert xb.sync(700, 1000, NOW) == 300
    assert xb.sync(900, 1000, NOW) == 300
    assert xb.spend(501, "legacy external calls", NOW) == 801
    assert xb.sync(1000, 1000, NOW) == 801
    with pytest.raises(xb.BudgetExceeded):
        xb.reserve(1, "wake", NOW)
    assert xb.used_today(NOW) == 801


def test_midnight_utc_rollover_and_timezone_conversion(state):
    before_midnight = datetime(2026, 12, 3, 23, 59, tzinfo=timezone.utc)
    xb.sync(1000, 1000, before_midnight)
    xb.reserve(740, "scan", before_midnight)
    # 4 PM PST is midnight UTC; a local calendar-date bucket would be wrong.
    after_midnight = datetime(2026, 12, 3, 16, 1, tzinfo=timezone(timedelta(hours=-8)))
    assert xb.used_today(after_midnight) == 0
    assert xb.reserve(1, "scan", after_midnight) == 1
    assert xb.used_today(before_midnight) == 740
    assert set(json.loads(state.read_text())) == {"2026-12-03", "2026-12-04"}


@pytest.mark.parametrize("calls", [-1, 0, True, 1.5, "1"])
def test_invalid_reservations_do_not_create_usage(state, calls):
    with pytest.raises(ValueError):
        xb.reserve(calls, "scan", NOW)
    assert not state.exists()


def test_invalid_sync_and_corrupt_ledger_fail_closed(state):
    for remaining in [-1, 1001, True]:
        with pytest.raises(ValueError):
            xb.sync(remaining, 1000, NOW)
    with pytest.raises(ValueError):
        xb.reserve(1, "invalid", NOW)
    with pytest.raises(ValueError):
        xb.used_today(NOW.replace(tzinfo=None))
    assert not state.exists()
    state.write_text('{"2026-12-03":{"calls":-100,"by_reason":{}}}')
    before = state.read_bytes()
    with pytest.raises(xb.LedgerError):
        xb.reserve(1, "scan", NOW)
    assert state.read_bytes() == before


def _reserve_ten(_: int) -> bool:
    try:
        xb.reserve(10, "scan", NOW)
        return True
    except xb.BudgetExceeded:
        return False


def test_concurrent_processes_cannot_overspend_the_scan_allowance(state):
    xb.spend(700, "previous runs", NOW)
    with ProcessPoolExecutor(max_workers=8, mp_context=multiprocessing.get_context("fork")) as pool:
        outcomes = list(pool.map(_reserve_ten, range(12)))
    assert sum(outcomes) == 4
    assert xb.used_today(NOW) == 740
    assert json.loads(state.read_text())["2026-12-03"]["by_reason"]["scan"] == 40
    assert not list(state.parent.glob(".x-usage-*.tmp"))


def test_cli_reports_denial_and_retains_charged_reservations(state, capsys):
    xb.sync(1000, 1000)
    assert xb.main(["reserve", "--calls", "740", "--reason", "scan"]) == 0
    assert json.loads(capsys.readouterr().out)["reserved"] is True
    assert xb.main(["reserve", "--calls", "1", "--reason", "scan"]) == 1
    assert json.loads(capsys.readouterr().out)["reserved"] is False
    assert xb.used_today() == 740


def test_missing_or_deleted_ledger_requires_provider_reconciliation(state):
    with pytest.raises(xb.LedgerError, match="budget --remaining"):
        xb.reserve(1, "scan", NOW)
    assert not state.exists()
    assert xb.sync(999, 1000, NOW) == 1
    assert xb.reserve(1, "scan", NOW) == 2
    state.unlink()
    with pytest.raises(xb.LedgerError, match="budget --remaining"):
        xb.reserve(1, "lookup", NOW)
    assert not state.exists()
    # Reconciliation recovers actual usage, not a fresh allowance after deletion.
    assert xb.sync(200, 1000, NOW) == 800
    with pytest.raises(xb.BudgetExceeded):
        xb.reserve(1, "wake", NOW)
