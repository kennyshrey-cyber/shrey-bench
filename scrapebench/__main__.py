"""Run `python -m scrapebench` to print the verdict for all 8 items."""

from .items import EXPECTED, ITEMS
from .review import review_item


def main() -> int:
    mismatches = 0
    for item_id, item in ITEMS.items():
        findings = review_item(item)
        if findings:
            print(f"{item_id}: DEFECT")
            for finding in findings:
                print(f"    {finding.rule}: {finding.why}")
        else:
            print(f"{item_id}: clean")
        got = findings[0].rule if findings else None
        if got != EXPECTED[item_id]:
            mismatches += 1
            print(f"    !! expected {EXPECTED[item_id]}")
    defects = sum(1 for value in EXPECTED.values() if value)
    print(f"\n{defects} defective, {len(EXPECTED) - defects} clean. Mismatches vs agreed answers: {mismatches}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    raise SystemExit(main())
