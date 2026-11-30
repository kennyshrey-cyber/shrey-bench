# Reply to John Alvarado (OnlineJobs conversation)

> **Before you send, do these 3 things:**
> 1. **Part C:** write your own two sentences in `part_c`. The screen says **no AI** for this part. Don't ask any AI tool to write it.
> 2. **Minutes:** change `actual_minutes` from `0` to how long the screen really took you.
> 3. **Deadline:** send within 48 hours of John's message (sent Nov 30, 2026 at 07:46, so before Dec 2 at 07:46 in the same time zone).

Copy everything between the two lines below.

---

Hi John,

Thank you for including me in the first screening group. My completed screen is below. To confirm, I'm Shrey, the developer named in the application, and I'll be doing the work and joining any calls.

```json
{
"applicant_ref": "APPLICANT-KF-2800",
"actual_minutes": 0,
"flagged_items": [
{"item": "ITEM-2", "class": "DUPLICATE_NOT_DEDUPED", "why": "Both rows share content_sha256 9f2c41ab07de; the repost should have been dropped."},
{"item": "ITEM-3", "class": "ROBOTS_DISALLOWED_FETCH", "why": "Seed URL /search?q=resort+fee is under Disallow: /search."},
{"item": "ITEM-4", "class": "BYPASSES_LOGIN_OR_CAPTCHA", "why": "On a 403 captcha_challenge it called a CAPTCHA solver and refetched instead of skipping."},
{"item": "ITEM-5", "class": "TRACKING_PARAMS_NOT_STRIPPED", "why": "Stored URL still has fbclid=IwAR3k9; only t=8920 should remain."},
{"item": "ITEM-7", "class": "ROBOTS_DISALLOWED_FETCH", "why": "Fetched /members/u/20931, which is under Disallow: /members/."},
{"item": "ITEM-8", "class": "DUPLICATE_NOT_DEDUPED", "why": "/forum/t/3307/branson-family-week appears twice with the same URL and hash 4be07a19c3d2."}
],
"part_b_questions": [
"Member profiles live under /members/, which robots.txt disallows. Is it OK to use only the public username shown on each thread page and count repeat posters from that, with no profile pages?",
"What counts as 'about resort fees': only the phrase, or related terms like facility fee, destination fee and hidden charges? And which forum categories or destinations matter?",
"What will the usernames be used for, and how long will they be kept? Should I pseudonymize them in the delivery, given that this is personal data?"
],
"part_b_first_step": "Check the board's terms of use, then run a small polite sample crawl of /forum/ category listings only (no /search, no /members/, 2s crawl delay) to estimate how many threads the past year holds and confirm that Friday is realistic before committing.",
"part_c": ""
}
```

Two notes beyond the JSON:
- On Part B, I would reply to the client the same day, so the scope question doesn't eat into the Friday deadline.
- In production, I'd turn each of these checks into an automated test (robots allowlist, URL normalizer, hash dedupe, CAPTCHA-means-skip) so a regression fails CI instead of reaching the data.

Happy to walk through any of these on the call, and I'm available for the paid trial whenever suits you.

Best regards,
Shrey

---

## PART C: YOU WRITE THIS. NO AI.

The question: *"In two sentences, with no AI: which Part A item was hardest for you to judge, and why?"*

Write your two sentences here first, then paste them inside the quotes of `"part_c": ""` above:

```
(your sentence 1)
(your sentence 2)
```

Tip: pick the item you'd most enjoy explaining on the call, because they will ask you about it.
