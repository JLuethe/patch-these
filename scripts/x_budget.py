#!/usr/bin/env python3
"""Reserve X calls before making them, using one locked, durable UTC-day ledger.

All callers sharing PT_STATE_DIR must reserve first. A reservation is charged
immediately and is never refunded after a failed request or a crashed process.
``spend`` records unreserved calls already made; it does not authorize more calls.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import date, datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import tempfile


ROOT = Path(__file__).resolve().parents[1]
RESERVATION_REASONS = {"scan", "lookup", "wake"}


class BudgetExceeded(ValueError):
    """The requested calls would exceed the applicable daily ceiling."""


class LedgerError(ValueError):
    """An unreadable ledger must be repaired, never silently reset to zero."""


def _integer(value: int, name: str, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer of at least {minimum}")
    return value


def _reason(reason: str) -> str:
    if not isinstance(reason, str) or not reason.strip() or len(reason) > 80:
        raise ValueError("reason must be a nonempty string of at most 80 characters")
    return reason


def _utc(now: datetime | None) -> datetime:
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must include a timezone")
    return now.astimezone(timezone.utc)


def _path() -> Path:
    return Path(os.environ.get("PT_STATE_DIR", "/workspace/pt-state")) / "x-usage.json"


@contextmanager
def _locked():
    path = _path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Lock a separate stable inode: the ledger itself is replaced atomically.
    with path.with_suffix(".lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            yield path
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def _read(path: Path, *, require_existing: bool = False) -> dict:
    try:
        ledger = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        if require_existing:
            raise LedgerError(
                "X usage ledger is missing; reconcile the provider's current remaining count with "
                "social_collect.py budget --remaining N before reserving calls"
            ) from exc
        return {}
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise LedgerError("X usage ledger is unreadable; refusing to reset usage") from exc
    try:
        if not isinstance(ledger, dict):
            raise ValueError("ledger must be an object")
        for day, entry in ledger.items():
            if date.fromisoformat(day).isoformat() != day or not isinstance(entry, dict):
                raise ValueError("invalid day entry")
            _integer(entry["calls"], "recorded calls")
            reasons = entry.get("by_reason", {})
            if not isinstance(reasons, dict):
                raise ValueError("by_reason must be an object")
            for reason, count in reasons.items():
                _reason(reason)
                _integer(count, "recorded reason calls")
    except (ValueError, TypeError, KeyError) as exc:
        raise LedgerError("X usage ledger is invalid; refusing to reset usage") from exc
    return ledger


def _write(path: Path, ledger: dict) -> None:
    # Retain the existing two-week history contract.
    ledger = {day: ledger[day] for day in sorted(ledger)[-14:]}
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".x-usage-", suffix=".tmp", delete=False) as out:
            temporary = Path(out.name)
            json.dump(ledger, out, indent=2, sort_keys=True)
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(temporary, path)
        temporary = None
        descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _entry(ledger: dict, day: str) -> dict:
    entry = ledger.setdefault(day, {"calls": 0, "by_reason": {}})
    entry.setdefault("by_reason", {})
    return entry


def _limits(config_path: str | Path | None = None) -> tuple[int, int]:
    settings = json.loads(Path(config_path or ROOT / "social/queries.json").read_text(encoding="utf-8"))["x"]
    cap = _integer(settings["daily_cap"], "daily_cap", 1)
    reserve = _integer(settings.get("daily_reserve", 0), "daily_reserve")
    if reserve > cap:
        raise ValueError("daily_reserve cannot exceed daily_cap")
    return cap, reserve


def used_today(now: datetime | None = None) -> int:
    """Read today's charged calls, including reservations, in UTC."""
    day = _utc(now).date().isoformat()
    with _locked() as path:
        return _read(path).get(day, {}).get("calls", 0)


def reserve(calls: int, reason: str = "scan", now: datetime | None = None,
            *, config_path: str | Path | None = None) -> int:
    """Charge before the request; raise BudgetExceeded without modifying the ledger on denial."""
    _integer(calls, "calls", 1)
    if reason not in RESERVATION_REASONS:
        raise ValueError("reservation reason must be scan, lookup, or wake")
    day = _utc(now).date().isoformat()
    cap, reserved = _limits(config_path)
    ceiling = cap - reserved if reason == "scan" else cap
    with _locked() as path:
        ledger = _read(path, require_existing=True)
        current = ledger.get(day, {}).get("calls", 0)
        if current + calls > ceiling:
            raise BudgetExceeded(f"X {reason} budget denied: {current} charged + {calls} requested exceeds {ceiling}")
        entry = _entry(ledger, day)
        entry["calls"] += calls
        entry["by_reason"][reason] = entry["by_reason"].get(reason, 0) + calls
        _write(path, ledger)
        return entry["calls"]


def spend(calls: int, reason: str, now: datetime | None = None) -> int:
    """Record calls already made, even over the cap; this never grants permission to call X."""
    _integer(calls, "calls")
    _reason(reason)
    day = _utc(now).date().isoformat()
    with _locked() as path:
        ledger = _read(path)
        entry = _entry(ledger, day)
        entry["calls"] += calls
        entry["by_reason"][reason] = entry["by_reason"].get(reason, 0) + calls
        _write(path, ledger)
        return entry["calls"]


def sync(remaining: int, daily_limit: int, now: datetime | None = None) -> int:
    """Reconcile a provider counter without reclaiming already reserved local calls."""
    _integer(daily_limit, "daily_limit", 1)
    _integer(remaining, "remaining")
    if remaining > daily_limit:
        raise ValueError("remaining cannot exceed daily_limit")
    instant = _utc(now)
    day = instant.date().isoformat()
    with _locked() as path:
        ledger = _read(path)
        entry = _entry(ledger, day)
        observed = daily_limit - remaining
        increase = max(0, observed - entry["calls"])
        entry["calls"] += increase
        if increase:
            entry["by_reason"]["provider_sync"] = entry["by_reason"].get("provider_sync", 0) + increase
        entry["synced_at"] = instant.isoformat().replace("+00:00", "Z")
        _write(path, ledger)
        return entry["calls"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    reserve_parser = commands.add_parser("reserve", help="Reserve calls before making any X request.")
    reserve_parser.add_argument("--calls", type=int, required=True)
    reserve_parser.add_argument("--reason", choices=sorted(RESERVATION_REASONS), default="scan")
    args = parser.parse_args(argv)
    try:
        used = reserve(args.calls, args.reason)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"reserved": False, "error": str(exc)}))
        return 1
    print(json.dumps({"reserved": True, "calls": args.calls, "reason": args.reason, "used_today": used}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
