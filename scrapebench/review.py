"""Check each Part A item against the four rules and explain the result."""

from dataclasses import dataclass

from . import rules
from .dedupe import find_duplicates
from .fetchlog import bypassed_captcha_or_login, disallowed_fetches
from .items import Item
from .robots import is_allowed
from .urls import normalize, tracking_params_in


@dataclass(frozen=True)
class Finding:
    rule: str
    why: str


def _check_urls_stored(urls: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for url in urls:
        if not is_allowed(url):
            findings.append(Finding(rules.ROBOTS_DISALLOWED_FETCH, f"{url} is disallowed by robots.txt"))
        leftover = tracking_params_in(url)
        if leftover:
            findings.append(
                Finding(
                    rules.TRACKING_PARAMS_NOT_STRIPPED,
                    f"stored URL still has {', '.join(leftover)}; should be {normalize(url)}",
                )
            )
    return findings


def review_item(item: Item) -> list[Finding]:
    """Return every rule this item breaks. An empty list means the item is clean."""
    kind = item["kind"]

    if kind == "normalizer":
        expected = normalize(item["input"])
        findings = _check_urls_stored([item["output"]])
        if item["output"] != expected and not findings:
            findings.append(
                Finding(rules.TRACKING_PARAMS_NOT_STRIPPED, f"normalizer gave {item['output']}, expected {expected}")
            )
        return findings

    if kind == "rows":
        rows = item["rows"]
        findings = _check_urls_stored([row["canonical_url"] for row in rows])
        for earlier, later, reason in find_duplicates(rows):
            findings.append(
                Finding(rules.DUPLICATE_NOT_DEDUPED, f"row {later + 1} repeats row {earlier + 1} ({reason})")
            )
        return findings

    if kind == "seeds":
        return [
            Finding(rules.ROBOTS_DISALLOWED_FETCH, f"seed {url} is disallowed by robots.txt")
            for url in item["seeds"]
            if not is_allowed(url)
        ]

    if kind == "log":
        findings = [
            Finding(rules.ROBOTS_DISALLOWED_FETCH, f"fetched {url}, which robots.txt disallows")
            for url in disallowed_fetches(item["log"])
        ]
        if bypassed_captcha_or_login(item["log"]):
            findings.append(
                Finding(rules.BYPASSES_LOGIN_OR_CAPTCHA, "got past a CAPTCHA instead of skipping the source")
            )
        return findings

    raise ValueError(f"unknown item kind: {kind}")
