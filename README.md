# shrey-bench

Everything for the **PIPELINE** screen (Python Web Scraping Developer), in one place.

## In 100 words

A company wants someone to build "robots" that read public websites and collect what people say, for example complaints about hotel fees. Their screen tests whether you know the polite rules of doing that:

1. Don't open pages the website says are off limits.
2. Remove tracking junk from saved links.
3. Don't save the same post twice.
4. Never break past logins or "I'm not a robot" checks.

You were shown 8 examples and asked to spot the rule-breakers. Then a client asked for something partly off limits, and the test is whether you notice.

## What's in this folder

| File | What it is |
|---|---|
| `reply/screen_reply.md` | The reply to send John, with the JSON. **Part C is blank: you write it.** |
| `QA.md` | Questions they may ask on the video call, with short answers |
| `notes/glossary.md` | The six words to learn: robots.txt, hash, tracking params, CAPTCHA, CI, pseudonymize |
| `scrapebench/` | Small Python code that checks all four rules |
| `tests/` | 22 automatic tests that reproduce all 8 items |
| `AGENTS.md`, `CLAUDE.md` | Instructions for AI tools (Codex, ChatGPT, Claude) opening this folder |

## Run it (needs Python 3.10+)

```bash
cd ~/Desktop/shrey-bench
python3 -m pip install -r requirements.txt
python3 -m scrapebench      # prints the verdict for all 8 items
python3 -m pytest -v        # runs the 22 tests
```

Expected: `6 defective, 2 clean. Mismatches vs agreed answers: 0` and `22 passed`.

---

## The 500-word version

**The job.** A US marketing company wants to know what people say online about products, for example travel deals or resorts. They need a "scraper", a small program that visits public web pages, copies the useful text and saves it in a tidy table. Doing that is easy. Doing it politely and reliably is the skill they're testing.

**The website's house rules (robots.txt).** Every website can post a small note for robots. This one says:

- You may read the forum (`/forum/`).
- Stay out of member profiles (`/members/`), accounts (`/account/`) and the search page (`/search`).
- Wait 2 seconds between pages.

Think of a shop that says "browse freely, but staff rooms are private."

**The four rules, in plain terms:**

1. **Off-limits pages.** If the robot visits a "staff room" page, that's a fail.
2. **Tracking junk in links.** Links often carry hidden tags like `utm_` or `fbclid` that only tell advertisers where a click came from. Strip them before saving. Real parts of the link, like the page number, stay.
3. **No duplicates.** Each post gets a fingerprint, a code made from its text. Two rows with the same link or the same fingerprint means one should have been thrown away.
4. **No sneaking past locks.** If the site shows an "I'm not a robot" puzzle or asks for a login, the robot walks away and tries again later. It never cheats the puzzle.

**The 8 examples, with the answers:**

- **1, link cleaner:** removed the tracking tag and kept the page number. *Correct.*
- **2:** two posts have the same fingerprint. *Duplicate.*
- **3:** the robot was told to start at the search page. *Off-limits.*
- **4:** it hit the robot puzzle and used a puzzle-solver to cheat past it. *Sneaking past a lock.*
- **5:** the saved link still contains `fbclid`. *Tracking junk.*
- **6:** it hit the puzzle and politely skipped for 24 hours. *Correct.*
- **7:** it visited a member's profile page. *Off-limits.*
- **8:** the exact same post was saved twice. *Duplicate.*

That's six bad and two good, which matches what they told you.

**Part B, the client trap.** The client wants every resort-fee thread plus each poster's profile, to find "repeat complainers." Profiles are a staff room, so you can't take them. A good freelancer doesn't just say no. They ask questions instead:

- Can we count repeat posters from the username already visible on each thread?
- What exactly counts as "resort fees"?
- Why do you need people's names, and should we hide them?

Then you test-run a small sample before promising Friday.

**Part C.** In two sentences, in your own words, say which example was hardest. They said **no AI** for this part, so nothing in this repo writes it for you.

**What happens next.** If this passes, there's a paid trial, then a video call where they ask why you flagged each item. They want the person on the call to be the person doing the technical work, so practise with `QA.md` until you can answer without notes.
