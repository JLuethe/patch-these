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
