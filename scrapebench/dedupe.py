"""Rule 3: the same canonical URL, or the same content hash, may appear only once."""

import hashlib
from typing import Any

from .urls import normalize

Row = dict[str, Any]


def content_sha256(text: str, length: int = 12) -> str:
    """Fingerprint of a post's text. The screen shows the first 12 hex characters."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:length]


def find_duplicates(rows: list[Row]) -> list[tuple[int, int, str]]:
    """Find rows that repeat an earlier row.

    Returns (earlier_index, later_index, reason) for each repeat, where reason
    is "same canonical_url" or "same content_sha256".
    """
    seen_urls: dict[str, int] = {}
    seen_hashes: dict[str, int] = {}
    repeats: list[tuple[int, int, str]] = []
    for index, row in enumerate(rows):
        url = normalize(row["canonical_url"])
        digest = row["content_sha256"]
        if url in seen_urls:
            repeats.append((seen_urls[url], index, "same canonical_url"))
        elif digest in seen_hashes:
            repeats.append((seen_hashes[digest], index, "same content_sha256"))
        else:
            seen_urls[url] = index
            seen_hashes[digest] = index
    return repeats


def dedupe(rows: list[Row]) -> list[Row]:
    """Keep the first copy of each post and drop every later repeat."""
    dropped = {later for _, later, _ in find_duplicates(rows)}
    return [row for index, row in enumerate(rows) if index not in dropped]
