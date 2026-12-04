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


def send(cache: Path, body_path: Path, url: str, secret: str, now: datetime | None = None, poster=post) -> dict:
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    if not body_path.is_file():
        return {"sent": False, "reason": "no pending rows"}
    body = json.loads(body_path.read_text(encoding="utf-8"))
    keys = {row["key"] for row in body.get("rows") or [] if row.get("key")}
    if not url or not secret:
        return {"sent": False, "reason": "PATCH_THESE_WAKE_URL or PATCH_THESE_WAKE_SECRET is not set", "pending": body.get("total")}
    status = 0
    for _attempt in range(3):
        status = poster(url, secret, json.dumps(body).encode("utf-8"))
        if 200 <= status < 300:
            break
    if not 200 <= status < 300:
        return {"sent": False, "reason": f"HTTP {status or 'none'}", "pending": body.get("total")}
    pending_path, woken_path = cache / "wake-pending.json", cache / "woken.json"
    pending = _read(pending_path, {"rows": []}).get("rows") or []
    woken = _read(woken_path, {"ids": {}}).get("ids") or {}
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    remaining, woken = acknowledge(pending, woken, keys, stamp, now)
    _write(pending_path, {"rows": remaining})
    _write(woken_path, {"ids": woken})
    wake = _read(cache / "wake.json", {})
    wake.update(total=len(remaining), rows=remaining,
                oldest_pending_since=remaining[0].get("selected_at") if remaining else None, last_delivered_at=stamp)
    _write(cache / "wake.json", wake)
    return {"sent": True, "status": status, "delivered": len(keys), "still_pending": len(remaining)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--body", type=Path, required=True)
    args = parser.parse_args(argv)
    result = send(args.cache, args.body, os.environ.get("PATCH_THESE_WAKE_URL", ""), os.environ.get("PATCH_THESE_WAKE_SECRET", ""))
    print(json.dumps(result))
    if not result["sent"] and result.get("reason") != "no pending rows" and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning title=Wake not delivered::{result['reason']}; {result.get('pending')} row(s) stay pending for the next fetch.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
