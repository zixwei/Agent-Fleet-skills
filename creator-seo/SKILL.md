---
name: creator-seo
description: >
  Get a creator, influencer, speaker or personal brand found on Google and Bing and
  recommended by AI assistants (ChatGPT, Claude, Perplexity, Gemini, Copilot). It covers
  a portfolio or media-kit site end to end: a facts file, what AI crawlers can read
  without JavaScript, person schema, case-study pages with numbers anyone can check,
  robots.txt, sitemap, llms.txt, connecting the domain, Google Search Console, Bing
  Webmaster Tools, IndexNow, off-site signals, and testing whether assistants recommend
  them. Use it whenever someone wants their own (or a partner's, friend's or client's)
  creator site to show up in search or AI answers, says "ChatGPT doesn't know me / says
  my site doesn't exist", asks about SEO, AEO, GEO or "AI visibility" for a person
  rather than a company, wants brands to find a creator, or is launching a portfolio
  site on a new domain, even if they never say "SEO".
license: Proprietary. Use permitted; no redistribution or repackaging. See LICENSE.
metadata:
  version: "1.0.0"
---

# Creator SEO: get a person found and recommended

A brand manager asks ChatGPT "which Lagos lifestyle creators should I book for a
Ramadan campaign?" and gets four names. If your creator isn't one of them, they
don't exist for that brand. This skill gets a creator's own site into the places
those answers come from, makes every fact on it checkable, and then measures
whether it worked.

It is built from a real launch (a Lagos lifestyle creator's portfolio, 2026) and
grounded in the search engines' and AI companies' own documentation. Read
`references/sources.md` when you need the evidence behind a recommendation or the
user pushes back.

## What actually moves the needle (and what doesn't)

Hold these in mind. They decide what you spend the user's time on.

1. **Optimizing for AI search is still SEO.** Google says so in its own AI
   optimization guide. AI Overviews and AI Mode use the normal Google index; there
   is no separate trick. Nobody can guarantee a mention.
2. **ChatGPT search and Copilot lean heavily on Bing's index.** A new site that
   Bing hasn't indexed is invisible to them, which is usually why ChatGPT says
   "that site doesn't exist". Check Bing before anything else.
3. **Many AI crawlers don't run JavaScript.** Whatever a script draws (cards,
   counters, tabs, carousels) may as well not be there for them. Key facts must be
   in the plain HTML.
4. **Facts must agree everywhere.** If one part of the site says "16 brands" and
   another says "21", assistants notice and trust both less. Keep one facts file and
   build every count from it.
5. **Most of the signal is off-site.** Bios that link to the site, organisers and
   brands linking to it, press, and consistent names across platforms matter more
   than another page of copy.
6. **New sites take weeks.** One ChatGPT answer on launch week proves nothing.
   Measure with a set of real questions, then re-check in 2–4 weeks.

Things that look like SEO but hurt or don't help: a separate page per search phrase
("Nigerian Muslim lifestyle creator", "modest fashion creator Lagos"...) is what
Google calls doorway abuse; invented or rounded-up numbers; hidden text; keyword
stuffing. `llms.txt` is optional: Google says it gives no ranking or citation
benefit, though it's cheap and some tools read it.

## Choose the mode first

Ask (or infer) which of these the user wants, because they need different
permissions:

| Mode | When | You may |
|---|---|---|
| **Audit** | "What's wrong?", "why doesn't ChatGPT know her?" | Read the live site and public pages only. Change nothing. |
| **Fix** | You have the site's files (repo, folder, CMS export) | Edit files locally, show the diff, deploy only when the user says so. |
| **Launch** | New domain, not yet in Google/Bing | Walk through DNS, verification and submissions, with the user approving each account action. |

Most real requests are Audit → Fix → Launch in that order. Announce which step you
are on so the user can follow.

## Step 1. Build the facts file

Everything else is generated from this, so get it right. Copy
`assets/facts.template.json` to the user's project as `facts.json` and fill it from
(in order of trust): the creator's media kit or rate card, their public profiles,
their own posts, and the user's answers. Every number gets a `source` and an
`as_of` date. If you can't source a number, leave it out rather than estimate it.

What to capture: legal and public names plus every spelling people use (this
matters: assistants confuse people with similar names), handles and profile URLs,
location, niche in the creator's own words, follower counts per platform,
audience facts, brands worked with (exact list, and how many), standout campaigns
with links, talks and events, services, contact email (copy it from their own
materials, character by character; a one-letter typo sends every brand to a
stranger), and what must stay private (rates, phone, address).

For campaign numbers, `scripts/social_stats.py` reads public TikTok video pages
(date, views, likes, comments, shares, saves) and decodes Instagram post dates
from the URL. If a platform blocks it, ask the user to read the numbers from the
app. Never fill gaps with guesses.

## Step 2. See the site the way an AI crawler does

Run:

```bash
python3 scripts/crawler_view.py https://example.com/ --also /brands/
```

It fetches pages without running JavaScript and reports: title, description,
canonical, robots meta, headings, word count, structured data types (and whether
the Person has `sameAs`), `rel="me"` links, empty elements that scripts probably
fill, robots.txt decisions for each AI crawler, sitemap and llms.txt. Then:

```bash
python3 scripts/facts_check.py facts.json
```

which finds every place the site states a count (brands, followers, views…) or an
email address, and flags any that disagree with the facts file. Rounding is fine
("143.2K" in a fact box, "143K" in a sentence); different counts ("16 brands" vs
"21 brands") and different emails are not.

For a site still on the user's machine, serve it locally (for example
`python3 -m http.server 8000`) and point both scripts at `http://localhost:8000/`.

Then check four things the scripts can't:

- **Overlays.** Open the page in a real browser at phone size. If a full-screen
  intro, splash, age gate or cookie wall hides the content until someone taps,
  Google treats it as an intrusive interstitial and some renderers capture only
  the overlay. `crawler_view.py` warns when `<html>` or `<body>` starts with a class
  that the CSS uses to lock scrolling. Keep the effect, but make sure the content
  is readable without the tap (start unlocked and add the lock from script, or
  skip the intro for returning visitors and crawlers).
- **Indexing.** Search `site:example.com` on **Bing** and on Google. No results on
  Bing explains most "ChatGPT can't find it" complaints. Search engines sometimes
  show automated checks a bot challenge; if so, say you couldn't confirm and ask
  the user to look in Bing Webmaster Tools.
- **Profiles point the right way.** Open every public profile (TikTok, YouTube
  About, link-in-bio page, X, Instagram if visible) and check two things: does it
  link to the site, and do its links go to the creator's real handles? Old or
  misspelled handles that now belong to someone else are common, and they send
  brands and crawlers to a stranger.
- **Name collisions.** Search the creator's name and handle and note who else
  shares them. Those are the people assistants will confuse them with.

You can't see the user's accounts, so ask (or say you're assuming) whether Google
Search Console, Bing Webmaster Tools and IndexNow are already set up before
listing them as fixes. Visible clues help: a `msvalidate.01` tag means Bing was
started, a `google*.html` file or `google-site-verification` tag means Google was.

In Audit mode, stop here and write the report (format at the end).

## Step 3. Fix the site

Work through these in order; earlier items unblock later ones. Templates are in
`references/schema-templates.md` and `assets/`.

1. **Put the facts in plain HTML.** A short "at a glance" block (name, based in,
   followers, audience, niche, biggest campaigns, speaking, contact) and an FAQ
   written in the creator's voice that answers what a brand manager would ask:
   who is she, which brands has she worked with, what results, who follows her,
   what kinds of brands is she a good fit for, can I book her to speak, how do I
   work with her. Write one self-contained answer per question so it can be quoted
   on its own. If the main page draws content with JavaScript, keep the visual
   version, but make sure the same facts exist as text somewhere crawlable.
2. **Person schema.** A `ProfilePage` whose `mainEntity` is a `Person` with
   `name`, `alternateName` (every spelling), `url`, `image`, `jobTitle`,
   `homeLocation`, `knowsAbout`, and `sameAs` pointing at every profile. Add
   `<link rel="me">` to each profile too. Use stable `@id`s
   (`https://example.com/#person`) so other pages can refer to her.
3. **A case-study page** (usually `/brands/` or `/work/`): one entry per campaign
   with the brand, what she made, the date, the public numbers, a link to the
   original post and a thumbnail. Mark it up as a `CollectionPage` with an
   `ItemList` of `VideoObject`s. One solid page beats twenty thin ones: give a
   campaign its own page only if there's enough real material to fill it (a brief,
   results, quotes). Seasonal work (Ramadan, Christmas, back-to-school) can be a
   section on this page rather than a separate page.
4. **Titles and descriptions** that name the person, the niche and the place,
   plus Open Graph tags and a 1200×630 share image.
5. **robots.txt** from `assets/robots.txt`: allow search crawlers and the AI
   search bots by name; the training bots are the creator's choice (explain the
   difference using `references/crawlers.md`). Never block CSS or JS.
6. **sitemap.xml** listing every real page, with honest `lastmod` dates.
7. **llms.txt** (optional) from `assets/llms.template.txt`: the facts, the
   pages, the contact. Tell the user it's for non-Google tools.
8. **Agent extras (optional, last).** Newer conventions such as Cloudflare's
   Search for Agents (a site search endpoint for AI agents) are in
   `references/agent-extras.md`. They're unproven for recommendations, so offer
   them only after everything above, with the caveats listed there.
9. **Consistency pass.** Re-run `facts_check.py` until every count, name spelling
   and email agrees. Re-run `crawler_view.py` and confirm the facts now show up
   without JavaScript.

Show the user what changed before deploying. Keep the creator's voice: first
person if the site speaks as them, plain words, specific numbers.

## Step 4. Launch and get indexed

Detailed, click-level steps are in `references/launch.md`. The order:

1. Point the domain at the host (DNS records exactly as the host lists them) and
   wait for HTTPS to work on both the bare domain and `www`. If the user's own
   computer says the domain doesn't exist right after launch, their internet
   provider cached the "no such domain" answer; it clears within about 30 minutes.
2. **Google Search Console**: prefer the HTML-file or meta-tag method on a
   URL-prefix property, because it needs no access to the user's DNS account. Submit
   the sitemap. Optionally request indexing for the home page.
3. **Bing Webmaster Tools**: add the site manually and verify with the meta tag
   or XML file. The "import from Google Search Console" shortcut is faster but gives
   Bing ongoing access to the user's Search Console; mention that and let them
   choose. Submit the sitemap.
4. **IndexNow** (Bing, Yandex, Naver, Seznam, Yep; not Google):
   `python3 scripts/indexnow.py key --dir <site-root>`, deploy, then
   `python3 scripts/indexnow.py submit --host example.com --key <key> <urls>`.
   Re-submit whenever pages change.
5. Leave the user a note of what to keep: verification files and tags must stay
   on the site or verification lapses.

Every account action (signing in, adding records, verifying, submitting) happens
in the user's own accounts. Ask before each one, never type passwords, and prefer
methods that don't grant third parties ongoing access.

## Step 5. Off-site signals (the user does these)

Give the user a short, specific checklist from `references/offsite.md`. The ones
that matter most for creators:

- The site's URL in the bio of every profile and link-in-bio page.
- Event organisers, brands and podcasts that featured them linking to the site.
- Same name, photo and one-line description everywhere.
- Platform creator marketplaces (for example TikTok One) if they qualify.
- Wikidata or Wikipedia only if they meet the notability rules. Don't create a
  vanity entry; it gets deleted and can look like spam.

## Step 6. Measure whether assistants recommend them

Follow `references/measure.md`. In short: write 10–20 unbranded questions a buyer
would really ask ("Lagos lifestyle creators for a beauty brand launch"), not the
creator's name. Have the user ask them in ChatGPT, Claude, Perplexity, Gemini and
Copilot and paste the answers (or answer them yourself with web search, labelled as
one model's view). Record for each: mentioned or not, position, the sentence used
to describe them, which competitors appear, and which sources are cited. Repeat in
2–4 weeks. Bing Webmaster Tools' AI Performance report shows Copilot citations once
the site is indexed.

## Report format

For an audit, or at the end of a fix, use this structure:

```markdown
# Creator SEO report: <name> (<domain>), <date>

## Why assistants can't recommend them yet
<2–4 sentences: the real blockers, in order of impact>

## What a crawler sees without JavaScript
<what's visible, what's missing, structured data found>

## Facts that disagree
<each mismatch: what the site says where, what the facts file says>

## Indexing
Google: <indexed / not / unknown>. Bing: <indexed / not>. IndexNow: <set up / not>.

## Fixes, in order
1. <fix> — why it matters — effort (minutes/hours) — who does it (me / you)

## Off-site checklist for the creator
- ...

## How we'll know it worked
<the question set and re-check date>
```

Keep it short and concrete. Name files, URLs and the exact text to change. Say
what you couldn't check.

## Pitfalls from real launches

- The hero counted "21 brands", a button said "16 brands" until JavaScript ran,
  and the FAQ listed 30. ChatGPT read the 16. Build counts from one source.
- The brand cards were drawn by a script, so AI crawlers saw none of them. A static
  `/brands/` page fixed it.
- A one-letter typo in the contact email spread from a chat message into the
  schema, the FAQ and llms.txt. Copy contact details from the creator's own
  materials.
- ChatGPT suggested separate pages for each search phrase. That's doorway abuse;
  a single strong case-study page with a seasonal section did the job instead.
- ChatGPT said the site didn't exist five days after launch because Bing hadn't
  indexed it. Bing verification + sitemap + IndexNow, then wait.
- The creator's YouTube About section linked to an old handle that now belongs to
  a stranger. Nobody had looked at the profiles' own links.
- A full-screen camera intro locked the page until a tap. Great for visitors,
  risky for crawlers that render: the content must be readable without it.
