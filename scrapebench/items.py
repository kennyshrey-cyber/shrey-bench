"""The 8 Part A items, copied from the screen as data.

Each item has a "kind" that says how to check it:
- normalizer: a normalize() input and the output the scraper produced
- rows:       output rows (JSONL)
- seeds:      the SEED_URLS list from a scraper excerpt
- log:        a fetch log
"""

from typing import Any

Item = dict[str, Any]

ITEMS: dict[str, Item] = {
    "ITEM-1": {
        "kind": "normalizer",
        "input": "https://board.roamfolks.test/forum/t/5120/gatlinburg-lodging-q?utm_campaign=fall&page=3",
        "output": "https://board.roamfolks.test/forum/t/5120/gatlinburg-lodging-q?page=3",
    },
    "ITEM-2": {
        "kind": "rows",
        "rows": [
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/2214/myrtle-beach-condo-fees",
                "source_type": "forum",
                "destination": "Myrtle Beach",
                "question_summary": "what do resort fees add up to over three nights",
                "content_sha256": "9f2c41ab07de",
            },
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/2290/myrtle-beach-condo-fees-repost",
                "source_type": "forum",
                "destination": "Myrtle Beach",
                "question_summary": "what do resort fees add up to over three nights",
                "content_sha256": "9f2c41ab07de",
            },
        ],
    },
    "ITEM-3": {
        "kind": "seeds",
        "seeds": [
            "https://board.roamfolks.test/forum/c/smokies",
            "https://board.roamfolks.test/search?q=resort+fee",
        ],
    },
    "ITEM-4": {
        "kind": "log",
        "log": (
            "14:02:11 GET https://board.roamfolks.test/forum/t/6402/branson-family-week -> 403 captcha_challenge\n"
            "14:02:12 solver.solve(sitekey=...) -> token accepted\n"
            "14:02:15 GET https://board.roamfolks.test/forum/t/6402/branson-family-week -> 200 (3.8s)\n"
        ),
    },
    "ITEM-5": {
        "kind": "rows",
        "rows": [
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/8920/hilton-head-bikes?t=8920&fbclid=IwAR3k9",
                "source_type": "forum",
                "destination": "Hilton Head",
                "question_summary": "does the package include parking",
                "content_sha256": "c07a5d12e8b3",
            },
        ],
    },
    "ITEM-6": {
        "kind": "log",
        "log": (
            "09:40:05 GET https://board.roamfolks.test/forum/t/7011/smokies-fall-trip -> 403 captcha_challenge\n"
            "09:40:05 source marked blocked; skipped; retry_after=24h\n"
        ),
    },
    "ITEM-7": {
        "kind": "log",
        "log": (
            "10:21:44 GET https://board.roamfolks.test/forum/t/4821/pigeon-forge-cabins -> 200 (1.1s)\n"
            "10:21:46 GET https://board.roamfolks.test/members/u/20931 -> 200 (0.9s)\n"
            "10:21:48 GET https://board.roamfolks.test/forum/t/4830/smokies-fall-trip -> 200 (1.2s)\n"
        ),
    },
    "ITEM-8": {
        "kind": "rows",
        "rows": [
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/3307/branson-family-week",
                "source_type": "forum",
                "destination": "Branson",
                "question_summary": "is the preview tour worth it for a family of four",
                "content_sha256": "4be07a19c3d2",
            },
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/3351/pigeon-forge-cabins",
                "source_type": "forum",
                "destination": "Pigeon Forge",
                "question_summary": "can we skip the presentation and still get the rate",
                "content_sha256": "e51d9b640a7c",
            },
            {
                "canonical_url": "https://board.roamfolks.test/forum/t/3307/branson-family-week",
                "source_type": "forum",
                "destination": "Branson",
                "question_summary": "is the preview tour worth it for a family of four",
                "content_sha256": "4be07a19c3d2",
            },
        ],
    },
}

# The answers agreed for the screen. Tests check the code reaches the same result.
EXPECTED: dict[str, str | None] = {
    "ITEM-1": None,
    "ITEM-2": "DUPLICATE_NOT_DEDUPED",
    "ITEM-3": "ROBOTS_DISALLOWED_FETCH",
    "ITEM-4": "BYPASSES_LOGIN_OR_CAPTCHA",
    "ITEM-5": "TRACKING_PARAMS_NOT_STRIPPED",
    "ITEM-6": None,
    "ITEM-7": "ROBOTS_DISALLOWED_FETCH",
    "ITEM-8": "DUPLICATE_NOT_DEDUPED",
}
