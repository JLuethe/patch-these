#!/usr/bin/env python3
"""POST the pending wake rows to the editorial routine's webhook and acknowledge them only on success.

Run by the Discovery feeds workflow after fetch_feeds.py and before the cache is
pushed. Reads the body fetch_feeds.py wrote (--body), POSTs it with
"Authorization: Bearer $PATCH_THESE_WAKE_SECRET" to $PATCH_THESE_WAKE_URL, and on
an HTTP 2xx moves exactly the rows in that body from wake-pending.json to
woken.json. On any failure, or when the secrets are missing, the rows stay
pending and go out with the next fetch. The secret is never printed.

Usage:
  python scripts/send_wake.py --cache DIR --body wake-body.json
"""
# SPDX-License-Identifier: MIT
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent))

from patchthese.wake import acknowledge  # noqa: E402


def _read(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def _write(path: Path, payload) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def post(url: str, secret: str, body: bytes, timeout: float = 20.0) -> int:
    request = Request(url, data=body, method="POST",
                      headers={"Content-Type": "application/json", "Authorization": f"Bearer {secret}"})
    try:
        with urlopen(request, timeout=timeout) as response:  # noqa: S310 - fixed https webhook from a secret
            return response.status
    except HTTPError as error:
        return error.code
    except (URLError, OSError):
        return 0


def _record_delivery(cache: Path, delivery: dict, remaining: list[dict] | None = None) -> None:
    """Keep the last delivery outcome in wake-pending.json and wake.json, so a failure is visible in the cache."""
    pending_path = cache / "wake-pending.json"
    pending_file = _read(pending_path, {"rows": []})
    if remaining is not None:
        pending_file["rows"] = remaining
    pending_file["delivery"] = delivery
    _write(pending_path, pending_file)
    wake = _read(cache / "wake.json", {})
    rows = pending_file.get("rows") or []
    wake.update(total=len(rows), rows=rows, delivery=delivery,
                oldest_pending_since=rows[0].get("selected_at") if rows else None)
    _write(cache / "wake.json", wake)


def send(cache: Path, body_path: Path, url: str, secret: str, now: datetime | None = None, poster=post,
         sleep=time.sleep, backoff: tuple[float, ...] = (5.0, 15.0)) -> dict:
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    if not body_path.is_file():
        return {"sent": False, "reason": "no pending rows"}
    body = json.loads(body_path.read_text(encoding="utf-8"))
    keys = {row["key"] for row in body.get("rows") or [] if row.get("key")}
    previous = _read(cache / "wake-pending.json", {}).get("delivery") or {}
    failures = int(previous.get("consecutive_failures") or 0)
    if not url or not secret:
        reason = "PATCH_THESE_WAKE_URL or PATCH_THESE_WAKE_SECRET is not set"
        _record_delivery(cache, {**previous, "last_attempt_at": stamp, "last_error": reason, "consecutive_failures": failures + 1})
        return {"sent": False, "reason": reason, "pending": body.get("total"), "consecutive_failures": failures + 1}
    status = 0
    for attempt in range(len(backoff) + 1):
        status = poster(url, secret, json.dumps(body).encode("utf-8"))
        if 200 <= status < 300:
            break
        if attempt < len(backoff):
            sleep(backoff[attempt])
    if not 200 <= status < 300:
        reason = f"HTTP {status or 'none'}"
        _record_delivery(cache, {**previous, "last_attempt_at": stamp, "last_error": reason, "consecutive_failures": failures + 1})
        return {"sent": False, "reason": reason, "pending": body.get("total"), "consecutive_failures": failures + 1}
    pending = _read(cache / "wake-pending.json", {"rows": []}).get("rows") or []
    woken = _read(cache / "woken.json", {"ids": {}}).get("ids") or {}
    remaining, woken = acknowledge(pending, woken, keys, stamp, now)
    _write(cache / "woken.json", {"ids": woken})
    _record_delivery(cache, {"last_attempt_at": stamp, "last_delivered_at": stamp, "last_error": None,
                             "consecutive_failures": 0, "last_delivered_rows": len(keys)}, remaining)
    return {"sent": True, "status": status, "delivered": len(keys), "still_pending": len(remaining)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--body", type=Path, required=True)
    args = parser.parse_args(argv)
    result = send(args.cache, args.body, os.environ.get("PATCH_THESE_WAKE_URL", ""), os.environ.get("PATCH_THESE_WAKE_SECRET", ""))
    print(json.dumps(result))
    if not result["sent"] and result.get("reason") != "no pending rows" and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning title=Wake not delivered::{result['reason']}; {result.get('pending')} row(s) stay pending for the next fetch "
              f"({result.get('consecutive_failures')} failed delivery attempt(s) in a row).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
