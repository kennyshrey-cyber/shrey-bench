# Instructions for AI coding tools (Codex, ChatGPT, Claude, Cursor)

## What this repo is
A study and demo bench for Shrey's answer to a job screen: "Python Web Scraping Developer" (code ref PIPELINE). The screen reviews a forum scraper against four rules:

1. `ROBOTS_DISALLOWED_FETCH`: only fetch what robots.txt allows (`/forum/` yes; `/members/`, `/account/`, `/search` no; crawl delay 2s).
2. `TRACKING_PARAMS_NOT_STRIPPED`: drop `utm_*`, `fbclid`, `gclid`, `ref`; keep `page` and `t`.
3. `DUPLICATE_NOT_DEDUPED`: the same canonical URL or the same `content_sha256` appears only once.
4. `BYPASSES_LOGIN_OR_CAPTCHA`: never log in, reuse cookies, or solve a CAPTCHA. Skip instead.

Agreed answers: defective ITEM-2, 3, 4, 5, 7, 8; clean ITEM-1 and ITEM-6.

## The user
Shrey is not technical. Explain things in plain English, keep answers short (2 or 3 points), and show the exact command to run.

## Hard rule: Part C
`reply/screen_reply.md` has a `part_c` field that must stay empty until Shrey writes it. The screen says "with no AI". **Never write, draft, suggest wording for, or "improve" Part C.** If asked, say it must be in Shrey's own words.

## Layout
- `scrapebench/robots.py`: robots.txt rules (`is_allowed`, `crawl_delay`)
- `scrapebench/urls.py`: URL normalizer (`normalize`, `tracking_params_in`)
- `scrapebench/dedupe.py`: hashing and duplicate detection
- `scrapebench/fetchlog.py`: reads fetch logs, spots robots and CAPTCHA problems
- `scrapebench/polite.py`: a correct offline fetcher that follows all four rules
- `scrapebench/items.py`: the 8 screen items as data, plus the expected answers
- `scrapebench/review.py`: checks one item and explains the verdict
- `tests/`: pytest tests reproducing every item

## Commands
```bash
python3 -m pip install -r requirements.txt
python3 -m scrapebench   # verdict for all 8 items
python3 -m pytest -v     # 22 tests, all should pass
```

## Constraints
- No network calls. Everything runs offline on the data in `items.py`.
- Standard library only, plus pytest for tests.
- Don't put Shrey's email or phone number in any file.
