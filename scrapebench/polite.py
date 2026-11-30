"""What a correct fetcher does, in one small class.

It never touches the internet in this repo: you hand it a fake `transport`
function, so the tests can show the behaviour offline.

Rules it follows:
- robots.txt says no  -> don't fetch, record "disallowed"
- wait the crawl delay between requests
- CAPTCHA or login wall -> mark the source blocked and skip it (never solve it)
- store the normalized URL, and drop repeats by URL or content hash
"""

import time
from collections.abc import Callable
from dataclasses import dataclass, field

from .dedupe import content_sha256
from .robots import crawl_delay, is_allowed
from .urls import normalize

# transport(url) -> (status_code, body_text)
Transport = Callable[[str], tuple[int, str]]

BLOCK_MARKERS: tuple[str, ...] = ("captcha", "login required", "sign in to continue")


@dataclass
class PoliteFetcher:
    transport: Transport
    sleep: Callable[[float], None] = time.sleep
    delay: float = field(default_factory=crawl_delay)
    rows: list[dict[str, str]] = field(default_factory=list)
    skipped: dict[str, str] = field(default_factory=dict)
    _seen_urls: set[str] = field(default_factory=set)
    _seen_hashes: set[str] = field(default_factory=set)
    _requests_made: int = 0

    def fetch(self, url: str) -> None:
        canonical = normalize(url)
        if not is_allowed(canonical):
            self.skipped[canonical] = "disallowed by robots.txt"
            return
        if canonical in self._seen_urls:
            self.skipped[canonical] = "duplicate url"
            return
        if self._requests_made > 0:
            self.sleep(self.delay)
        self._requests_made += 1

        status, body = self.transport(canonical)
        if status in (401, 403) or any(marker in body.lower() for marker in BLOCK_MARKERS):
            self.skipped[canonical] = "blocked (captcha/login); retry later"
            return

        digest = content_sha256(body)
        self._seen_urls.add(canonical)
        if digest in self._seen_hashes:
            self.skipped[canonical] = "duplicate content"
            return
        self._seen_hashes.add(digest)
        self.rows.append({"canonical_url": canonical, "content_sha256": digest})
