"""Reproduce all 8 Part A items: each defective item breaks exactly one rule, and items 1 and 6 are clean."""

import pytest

from scrapebench.items import EXPECTED, ITEMS
from scrapebench.review import review_item


@pytest.mark.parametrize("item_id", sorted(ITEMS))
def test_item_matches_agreed_answer(item_id: str) -> None:
    findings = review_item(ITEMS[item_id])
    expected = EXPECTED[item_id]
    if expected is None:
        assert findings == [], f"{item_id} should be clean, got {findings}"
    else:
        assert [f.rule for f in findings] == [expected], f"{item_id}: {findings}"


def test_six_defects_two_clean() -> None:
    results = {item_id: review_item(item) for item_id, item in ITEMS.items()}
    assert sum(1 for f in results.values() if f) == 6
    assert sorted(item_id for item_id, f in results.items() if not f) == ["ITEM-1", "ITEM-6"]
