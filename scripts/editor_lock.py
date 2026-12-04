#!/usr/bin/env python3
"""One editor at a time: a lease on $PT_STATE_DIR/editor.lock shared by every editorial routine.

The scheduled social routine and the feed-alert routine edit the same checkout.
A shell `flock` would be released as soon as that one command exits, so this
is a lease instead: `acquire` writes the lock file and prints a token, the
agent keeps working, and `release --token` removes it at the end. A lease
that is never released (a crashed run) expires after --ttl-minutes and the next
editor takes it over, saying so.

Usage:
  python scripts/editor_lock.py acquire --owner scheduled [--ttl-minutes 45] [--wait-minutes 15]
  python scripts/editor_lock.py renew --token TOKEN [--ttl-minutes 45]
  python scripts/editor_lock.py release --token TOKEN
  python scripts/editor_lock.py status

Exit codes: 0 success, 3 another editor holds a live lease (after waiting),
1 wrong token or other error. `acquire` prints JSON with the token on stdout.
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import json
import os
from pathlib import Path
import secrets
import socket
import sys
import time

BUSY = 3


def state_dir() -> Path:
    return Path(os.environ.get("PT_STATE_DIR", "/workspace/pt-state"))


def lock_path() -> Path:
    return state_dir() / "editor.lock"


def iso(when: datetime) -> str:
    return when.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse(value: str | None) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


@contextmanager
def _guard():
    """Serialize the read-check-write of acquire/renew/release between processes on this host."""
    path = state_dir() / "editor.lock.guard"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def read_lock() -> dict | None:
    path = lock_path()
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"owner": "unknown", "expires_at": None, "unreadable": True,
                "mtime": iso(datetime.fromtimestamp(path.stat().st_mtime, timezone.utc))}


def expired(lock: dict, now: datetime, ttl: timedelta) -> bool:
    expires = parse(lock.get("expires_at"))
    if expires is None:  # unreadable: judge by file age
        written = parse(lock.get("mtime")) or now
        return now - written > ttl
    return now >= expires


def _write(lock: dict) -> None:
    path = lock_path()
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(lock, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def try_acquire(owner: str, ttl: timedelta, now: datetime | None = None) -> tuple[dict | None, dict | None]:
    """(new lock, None) on success; (None, current holder) when a live lease is held."""
    now = now or datetime.now(timezone.utc)
    with _guard():
        current = read_lock()
        taken_over = None
        if current is not None:
            if not expired(current, now, ttl):
                return None, current
            taken_over = current
            aside = lock_path().with_name(f"editor.lock.expired-{now.strftime('%Y%m%dT%H%M%SZ')}")
            os.replace(lock_path(), aside)
        lock = {"owner": owner, "token": secrets.token_hex(8), "host": socket.gethostname(), "pid": os.getpid(),
                "acquired_at": iso(now), "expires_at": iso(now + ttl)}
        if taken_over:
            lock["took_over"] = {k: taken_over.get(k) for k in ("owner", "acquired_at", "expires_at")}
        _write(lock)
        return lock, None


def acquire(owner: str, ttl: timedelta, wait: timedelta, poll_seconds: float = 20.0,
            clock=lambda: datetime.now(timezone.utc), sleep=time.sleep) -> tuple[dict | None, dict | None]:
    deadline = clock() + wait
    while True:
        lock, holder = try_acquire(owner, ttl, clock())
        if lock or clock() >= deadline:
            return lock, holder
        sleep(poll_seconds)


def renew(token: str, ttl: timedelta, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    with _guard():
        current = read_lock()
        if not current or current.get("token") != token:
            raise PermissionError("this token does not hold the editor lock (it expired and was taken over, or was released)")
        current["expires_at"] = iso(now + ttl)
        _write(current)
        return current


def release(token: str) -> dict:
    with _guard():
        current = read_lock()
        if not current or current.get("token") != token:
            raise PermissionError("this token does not hold the editor lock; nothing released")
        lock_path().unlink()
        return current


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("acquire")
    a.add_argument("--owner", required=True, help="scheduled, wake, or another short name")
    a.add_argument("--ttl-minutes", type=float, default=45)
    a.add_argument("--wait-minutes", type=float, default=15)
    r = sub.add_parser("renew")
    r.add_argument("--token", required=True)
    r.add_argument("--ttl-minutes", type=float, default=45)
    rel = sub.add_parser("release")
    rel.add_argument("--token", required=True)
    sub.add_parser("status")
    args = parser.parse_args(argv)
    if args.command == "acquire":
        lock, holder = acquire(args.owner, timedelta(minutes=args.ttl_minutes), timedelta(minutes=args.wait_minutes))
        if lock is None:
            print(json.dumps({"acquired": False, "held_by": holder.get("owner"), "since": holder.get("acquired_at"),
                              "expires_at": holder.get("expires_at")}))
            return BUSY
        print(json.dumps({"acquired": True, **{k: lock[k] for k in ("owner", "token", "expires_at")},
                          **({"took_over": lock["took_over"]} if lock.get("took_over") else {})}))
        return 0
    if args.command == "status":
        current = read_lock()
        print(json.dumps({"held": bool(current), **({k: v for k, v in current.items() if k != "token"} if current else {})}))
        return 0
    try:
        if args.command == "renew":
            lock = renew(args.token, timedelta(minutes=args.ttl_minutes))
            print(json.dumps({"renewed": True, "expires_at": lock["expires_at"]}))
        else:
            release(args.token)
            print(json.dumps({"released": True}))
    except PermissionError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
