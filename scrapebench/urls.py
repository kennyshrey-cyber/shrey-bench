"""Rule 2: stored URLs must drop tracking parameters.

Tracking params: anything starting with utm_, plus fbclid, gclid and ref.
Real params such as page and t must stay.
"""

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TRACKING_EXACT: frozenset[str] = frozenset({"fbclid", "gclid", "ref"})
TRACKING_PREFIXES: tuple[str, ...] = ("utm_",)


def is_tracking_param(name: str) -> bool:
    """True if a query parameter name is an ad/click tracking tag."""
    lowered = name.lower()
    return lowered in TRACKING_EXACT or lowered.startswith(TRACKING_PREFIXES)


def tracking_params_in(url: str) -> list[str]:
    """List the tracking parameter names still present in a URL."""
    query = urlsplit(url).query
    return [name for name, _ in parse_qsl(query, keep_blank_values=True) if is_tracking_param(name)]


def normalize(url: str) -> str:
    """Return the canonical form of a URL.

    - lowercases the scheme and host
    - removes tracking params, keeps every other param in its original order
    - drops the #fragment (it never reaches the server)
    """
    parts = urlsplit(url)
    kept = [
        (name, value)
        for name, value in parse_qsl(parts.query, keep_blank_values=True)
        if not is_tracking_param(name)
    ]
    return urlunsplit(
        (
            parts.scheme.lower(),
            parts.netloc.lower(),
            parts.path,
            urlencode(kept),
            "",
        )
    )
