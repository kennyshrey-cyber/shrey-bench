# Glossary: the six words to learn

Each entry: what it means in plain words, then where it shows up in this screen.

## robots.txt
A small text file every website can publish at `/robots.txt`. It tells bots which parts of the site they may and may not visit, and how long to wait between pages.
- **In the screen:** `/forum/` is allowed. `/members/`, `/account/` and `/search` are not. Wait 2 seconds between pages (`Crawl-delay: 2`).
- **Items:** 3 (started at `/search`) and 7 (visited `/members/`).
- **In the code:** `scrapebench/robots.py`

## Hash (content_sha256)
A fingerprint made from text. The same text always gives the same fingerprint. Change one letter and the fingerprint changes completely. `sha256` is the recipe used; the screen shows only the first 12 characters.
- **Why it matters:** two posts with different links but the same fingerprint are the same post (for example a repost). Keep one.
- **Items:** 2 (same fingerprint, different link) and 8 (same link and same fingerprint).
- **In the code:** `scrapebench/dedupe.py`

## Tracking params
Extra bits at the end of a link, after the `?`, that only tell advertisers where a click came from. They don't change the page.
- **Junk (remove):** anything starting with `utm_`, plus `fbclid` (Facebook), `gclid` (Google Ads) and `ref`.
- **Real (keep):** `page` (which page of a thread) and `t` (which thread or post).
- **Why it matters:** if you keep the junk, the same page gets saved under many different links, which breaks duplicate checks.
- **Items:** 1 (cleaned correctly) and 5 (`fbclid` left in).
- **In the code:** `scrapebench/urls.py`

## CAPTCHA
The "I'm not a robot" test. A site uses it to keep bots out.
- **The rule:** never solve it, never pay a service to solve it, never log in or reuse someone's cookies. Skip the page and try again later.
- **Items:** 4 (used a solver, a defect) and 6 (skipped and set retry after 24h, correct).
- **In the code:** `scrapebench/fetchlog.py` and `scrapebench/polite.py`

## CI (Continuous Integration)
A robot that runs all your tests automatically every time code changes, usually on GitHub. If a test fails, you find out before the bad code reaches real data.
- **In this repo:** the 22 tests in `tests/` are what CI would run. Run them yourself with `python3 -m pytest -v`.

## Pseudonymize
Replace real names or usernames with codes (for example `user_17` instead of `beachdad42`), so you can still count "this person posted 5 times" without showing who they are.
- **Why it matters:** usernames are personal data. The client in Part B wants "repeat complainers", so you ask what the names are for and offer to pseudonymize them.
