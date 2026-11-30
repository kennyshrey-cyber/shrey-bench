"""Unit tests for each rule on its own, so each idea can be demoed separately."""

from scrapebench.dedupe import content_sha256, dedupe, find_duplicates
from scrapebench.fetchlog import bypassed_captcha_or_login, disallowed_fetches
from scrapebench.polite import PoliteFetcher
from scrapebench.robots import crawl_delay, is_allowed
from scrapebench.urls import normalize, tracking_params_in

BASE = "https://board.roamfolks.test"


# Rule 1: robots.txt
def test_forum_allowed() -> None:
    assert is_allowed(f"{BASE}/forum/t/4821/pigeon-forge-cabins")


def test_members_account_search_disallowed() -> None:
    assert not is_allowed(f"{BASE}/members/u/20931")
    assert not is_allowed(f"{BASE}/account/settings")
    assert not is_allowed(f"{BASE}/search?q=resort+fee")


def test_crawl_delay_is_two_seconds() -> None:
    assert crawl_delay() == 2.0


# Rule 2: tracking params
def test_strips_every_tracking_param() -> None:
    url = f"{BASE}/forum/t/1?utm_source=x&utm_medium=y&fbclid=a&gclid=b&ref=c&page=2"
    assert normalize(url) == f"{BASE}/forum/t/1?page=2"


def test_keeps_page_and_t() -> None:
    url = f"{BASE}/forum/t/8920/hilton-head-bikes?t=8920&fbclid=IwAR3k9"
    assert normalize(url) == f"{BASE}/forum/t/8920/hilton-head-bikes?t=8920"
    assert tracking_params_in(url) == ["fbclid"]


def test_ref_only_matches_exact_name() -> None:
    # "referrer_id" is not the tracking param "ref", so it stays.
    url = f"{BASE}/forum/t/1?referrer_id=9"
    assert normalize(url) == url


# Rule 3: duplicates
def test_same_hash_different_url_is_duplicate() -> None:
    rows = [
        {"canonical_url": f"{BASE}/forum/t/1/a", "content_sha256": "aaa"},
        {"canonical_url": f"{BASE}/forum/t/2/a-repost", "content_sha256": "aaa"},
    ]
    assert find_duplicates(rows) == [(0, 1, "same content_sha256")]
    assert len(dedupe(rows)) == 1


def test_same_url_after_normalizing_is_duplicate() -> None:
    rows = [
        {"canonical_url": f"{BASE}/forum/t/1/a", "content_sha256": "aaa"},
        {"canonical_url": f"{BASE}/forum/t/1/a?utm_source=x", "content_sha256": "bbb"},
    ]
    assert find_duplicates(rows) == [(0, 1, "same canonical_url")]


def test_hash_is_stable() -> None:
    assert content_sha256("hello") == content_sha256("hello")
    assert content_sha256("hello") != content_sha256("hello!")
    assert len(content_sha256("hello")) == 12


# Rule 4: CAPTCHA / login
def test_skip_after_captcha_is_fine() -> None:
    log = f"09:40:05 GET {BASE}/forum/t/7011/x -> 403 captcha_challenge\n09:40:05 source marked blocked; skipped\n"
    assert not bypassed_captcha_or_login(log)


def test_refetch_after_captcha_is_bypass_even_without_solver_line() -> None:
    log = f"10:00:00 GET {BASE}/forum/t/1/x -> 403 captcha_challenge\n10:00:05 GET {BASE}/forum/t/1/x -> 200 (1.0s)\n"
    assert bypassed_captcha_or_login(log)


def test_log_reports_disallowed_url() -> None:
    log = f"10:21:46 GET {BASE}/members/u/20931 -> 200 (0.9s)\n"
    assert disallowed_fetches(log) == [f"{BASE}/members/u/20931"]


# The correct fetcher end to end (offline)
def test_polite_fetcher_follows_all_four_rules() -> None:
    pages = {
        f"{BASE}/forum/t/1/a": (200, "post about resort fees"),
        f"{BASE}/forum/t/2/a-repost": (200, "post about resort fees"),
        f"{BASE}/forum/t/3/locked": (403, "captcha_challenge"),
    }
    requested: list[str] = []
    waits: list[float] = []

    def transport(url: str) -> tuple[int, str]:
        requested.append(url)
        return pages[url]

    fetcher = PoliteFetcher(transport=transport, sleep=waits.append)
    fetcher.fetch(f"{BASE}/forum/t/1/a?utm_campaign=fall")  # tracking stripped
    fetcher.fetch(f"{BASE}/forum/t/1/a")  # same URL: skipped, not requested
    fetcher.fetch(f"{BASE}/forum/t/2/a-repost")  # same content: not stored
    fetcher.fetch(f"{BASE}/forum/t/3/locked")  # captcha: skipped
    fetcher.fetch(f"{BASE}/members/u/20931")  # robots: never requested

    assert [row["canonical_url"] for row in fetcher.rows] == [f"{BASE}/forum/t/1/a"]
    assert f"{BASE}/members/u/20931" not in requested
    assert fetcher.skipped[f"{BASE}/members/u/20931"] == "disallowed by robots.txt"
    assert fetcher.skipped[f"{BASE}/forum/t/2/a-repost"] == "duplicate content"
    assert fetcher.skipped[f"{BASE}/forum/t/3/locked"].startswith("blocked")
    assert waits == [2.0, 2.0]  # waited between each of the 3 real requests
