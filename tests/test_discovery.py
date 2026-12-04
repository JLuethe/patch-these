"""The optional discovery record: what kind of early an early signal is, and when its original report appeared."""
import pytest

import editions as fx
from patchthese.common import verification_labels
from patchthese.validation import ValidationError, validate_payload

POST = "https://x.com/example/status/1234567890"


def validate(item):
    validate_payload(fx.edition(items=[item]), fx.DAY_ONE)


def test_discovery_is_optional():
    validate(fx.early_signal())


def test_a_new_report_is_labeled_and_validates():
    item = fx.early_signal(discovery={"type": "new_flaw", "original_url": POST, "original_published_at": "2030-03-01T08:00:00Z",
                                      "first_seen_at": "2030-03-01T08:40:00Z", "detected_via": "x:firsthand"})
    validate(item)
    assert verification_labels(item)[-1] == "New report"


def test_an_echo_of_a_published_cve_says_so():
    item = fx.early_signal(discovery={"type": "advisory_echo"})
    validate(item)
    assert "Published CVE, not yet checked" in verification_labels(item)


@pytest.mark.parametrize("discovery", [
    {"type": "early"},
    {"original_url": POST},
    {"type": "new_flaw", "original_url": "https://elsewhere.example/post"},
    {"type": "new_flaw", "original_published_at": "2030-03-01T09:00:00Z", "first_seen_at": "2030-03-01T08:00:00Z"},
    {"type": "new_flaw", "extra": True},
])
def test_bad_discovery_records_are_rejected(discovery):
    with pytest.raises(ValidationError):
        validate(fx.early_signal(discovery=discovery))


def test_verified_items_can_record_discovery_without_a_label():
    item = fx.item(discovery={"type": "exploitation"})
    validate(item)
    assert verification_labels(item) == []
