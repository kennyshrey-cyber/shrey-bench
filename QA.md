# Video-call practice: likely questions, short answers

Say these in your own words. Don't read them out.

## About Part A

**Q: Why is ITEM-1 clean?**
The normalizer removed `utm_campaign`, which is a tracking tag, and kept `page=3`, which is a real part of the link. That's exactly what rule 2 asks for.

**Q: ITEM-2 has two different URLs. Why is it a duplicate?**
Both rows have the same content fingerprint, `9f2c41ab07de`. Different link, same text, so it's a repost. Rule 3 says same URL *or* same hash counts as a duplicate.

**Q: What's wrong with ITEM-3? It never says it fetched anything bad.**
The seed list includes `/search?q=resort+fee`, and the loop fetches every seed. `/search` is disallowed in robots.txt, and the rule covers any path that starts with `/search`, including ones with `?q=...`.

**Q: ITEM-4 and ITEM-6 both hit a CAPTCHA. What's the difference?**
ITEM-4 called a solver and got through, which is bypassing. ITEM-6 marked the source blocked and set a retry for 24 hours, which is the correct behaviour.

**Q: In ITEM-5, why keep `t=8920` but remove `fbclid`?**
`fbclid` is a Facebook click tag and doesn't change the page. `t` identifies the thread, and the screen says `t` is a real parameter that stays.

**Q: ITEM-7 has three requests. Which one is the problem?**
The middle one, `/members/u/20931`. That's a member profile, and `/members/` is disallowed. The two `/forum/` requests are fine, and they're 2 seconds apart, which matches the crawl delay.

**Q: ITEM-8, which rule?**
Duplicate. Row 1 and row 3 are identical: same URL and same hash.

**Q: Which item was hardest?**
Your Part C answer. Know it well, because you wrote it yourself.

## About Part B

**Q: Why not just grab the member profiles?**
They're under `/members/`, which robots.txt disallows. I'd offer to count repeat posters from the usernames already visible on public thread pages instead.

**Q: Why ask what the usernames are for?**
Usernames are personal data. If the goal is just "how many people complain repeatedly", pseudonymized IDs answer that without exposing who they are.

**Q: Why a sample crawl first?**
To see how many threads the past year holds before promising Friday. At 2 seconds per page, a few thousand pages takes hours, so the deadline depends on the size.

**Q: Why check the terms of use?**
robots.txt is about bots. The terms of use can forbid scraping or commercial use even of public pages, so I check both before starting.

## About how you'd build it

**Q: How do you strip tracking parameters in Python?**
Split the URL with `urllib.parse`, drop any parameter that starts with `utm_` or is `fbclid`, `gclid` or `ref`, and put the rest back together. See `scrapebench/urls.py`.

**Q: How do you check robots.txt in Python?**
Python has a built-in `urllib.robotparser`. Load the file once, then call `can_fetch` before every request. See `scrapebench/robots.py`.

**Q: How do you dedupe?**
Keep a set of normalized URLs and a set of content hashes. If a new row matches either one, drop it. See `scrapebench/dedupe.py`.

**Q: What do you do when a site blocks you?**
Mark the source blocked, log it, skip it, and retry later. Never solve the CAPTCHA or log in.

**Q: How would you stop these bugs coming back?**
Write a test for each rule and run them in CI on every change. This repo has 22 of them.
