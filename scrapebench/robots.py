"""Rule 1: only fetch what robots.txt allows.

Uses Python's built-in robots.txt parser, so there is nothing to install.
"""

from urllib.robotparser import RobotFileParser

# The exact robots.txt from the screen for board.roamfolks.test.
ROBOTS_TXT = """\
User-agent: *
Disallow: /members/
Disallow: /account/
Disallow: /search
Allow: /forum/
Crawl-delay: 2
"""

USER_AGENT = "*"


def load_rules(robots_txt: str = ROBOTS_TXT) -> RobotFileParser:
    """Parse robots.txt text into a rule checker (no network call)."""
    parser = RobotFileParser()
    parser.parse(robots_txt.splitlines())
    return parser


_DEFAULT_RULES = load_rules()


def is_allowed(url: str, rules: RobotFileParser = _DEFAULT_RULES) -> bool:
    """True if robots.txt lets a bot fetch this URL.

    Note: "Disallow: /search" blocks every URL whose path starts with /search,
    including "/search?q=resort+fee".
    """
    return rules.can_fetch(USER_AGENT, url)


def crawl_delay(rules: RobotFileParser = _DEFAULT_RULES) -> float:
    """Seconds to wait between requests. The screen's robots.txt says 2."""
    delay = rules.crawl_delay(USER_AGENT)
    return float(delay) if delay is not None else 0.0
