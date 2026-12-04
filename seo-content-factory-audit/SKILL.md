---
name: seo-content-factory-audit
description: Run a disciplined, file-based SEO & GEO content factory with deterministic CSV handoffs (brief.md -> inventory.csv -> technical.csv -> plan.csv -> links.csv), anti-cannibalization KEEP/IMPROVE/MERGE/CREATE/CUT/FROZEN_HOLD verdicts, a 7-check single-page gate, a Cross-Page Sameness Test against Scaled Content Abuse, and a 60-day edit cooldown.
version: 1.2.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# SEO & GEO Content Factory Pipeline (CSV Handoff + Sameness Test)

Use this skill to run an AI-assisted SEO & GEO content pipeline without hallucinated metrics, keyword cannibalization, or Google Scaled Content Abuse penalties.

**Core principle:** *Model = assembly line, MCP = ground-truth brain, Human = quality inspector.*
Why rankings come first: in our own panel (late 2026; 657 answers from 5 AI engines on 47 non-branded prompts, 46 of them with usable ChatGPT answers; data not published), 56% of ChatGPT's answers cited us on the 6 prompts where at least one of its search sub-queries had us in Google's top 20, and none did on the other 40 (permutation test `p = 0.0002`). Six prompts is a small base, so read it as a direction, not a rate. It is why this pipeline pushes existing striking-distance pages (average position 4.5–20) onto page 1 before it creates new ones.

---

## Cost & Thinking-Budget Routing (Prompt Caching Economics)
Long-context models with prompt caching charge much less for cached input than for fresh input (check your provider's current prices), so they only stay cheap when you keep a stable reusable prefix (`brief.md` + CSV handoff files) instead of restarting chats from zero.
- **Station 1a/1b (Inventory + Technical crawl):** `low` thinking budget.
- **Monday 1-hour GSC/GEO loop:** `medium` thinking budget.
- **Station 3a/3b (Improve / Create drafting):** `high` thinking budget.
- **Hard rule:** Always ask the agent for the estimated token/credit bill before running batches over 10 URLs.

---

## Station 0: Create `brief.md` (The Anti-Spam Firewall)
Before touching any URL, create `brief.md` in the project root with 5 short blocks:
1. **ICP & Buying Triggers:** Who buys, what breaks right before they search, and what makes them distrust generic advice.
2. **Original Proof Inventory (NON-NEGOTIABLE):** Concrete first-party data, live benchmarks, error logs, fee tables, code repos, or customer tear-downs that top-3 Google results do **not** have. *If Question #2 is empty, stop — a content factory without original proof only manufactures spam.*
3. **Entity & Author Ground Truth:** Canonical `@id` (`Person` + `Organization`), author bio, and verified external profiles.
4. **Frozen Pages & Cooldown Policy:** List all URLs under active controlled experiments or edited within the last **60 days** (re-editing weekly makes it impossible to tell which change caused a ranking or citation move).
5. **House Style & Forbidden Filler:** Exact tone rules and banned AI clichés.

---

## Station 1a & 1b: Ground-Truth Inventory (`inventory.csv` & `technical.csv`)
Never let the model guess traffic, rankings, or live SERPs. Pull ground truth from **OpenSEO MCP** (or GSC + crawler exports):
- `inventory.csv`: `url,title,word_count,status_code,is_indexable,in_sitemap,h1_count,has_schema,internal_links,crawl_depth,clicks_28d,impressions_28d,ctr,position,top_query` (`internal_links` = inbound internal links)
- `technical.csv`: flag stray `noindex`, broken `4xx/5xx`, redirect chains in sitemap, duplicate titles, missing JSON-LD, and orphan pages (`crawl_depth = null`).

---

## Station 2a & 2b: Verdict Engine (`inventory.csv` + planned topics -> `plan.csv`)
Assign **strictly ONE verdict per URL** in `plan.csv` (columns: `url, verdict, trigger, batch, thaw_date, action`). When a URL matches several triggers, the first match in this order wins: **FROZEN_HOLD > CUT > MERGE > IMPROVE > KEEP**.

| Verdict | Trigger Criteria | Execution Rule |
| :--- | :--- | :--- |
| **`FROZEN_HOLD`** | Matches active `frozen-pages` experiment guard OR edited `< 60 days` ago | **Hard lock.** Never edit until thaw date. |
| **`IMPROVE`** | Striking-distance (`pos 4.5–20`), high impressions / low CTR (`>=100 impr, CTR < 2.5%`), or, for pages with real demand (`>=20 impr`), an orphan page, missing schema/H1, or thin `<350w` | **Run FIRST** in batches of **10 URLs** (`IMPROVE-B1`, `IMPROVE-B2`...). |
| **`MERGE`** | Identical main content (same hash of the body text), shared `top_query`, or titles sharing the same multi-word stem for the same intent across `>=2` URLs (one shared word such as "pricing" does not count) | Keep the strongest URL (most clicks, then best position) as canonical; consolidate unique proof & `301` weaker siblings. In `plan.csv` the surviving URL stays `MERGE` (its `action` notes the follow-up); after the merge ships it gets any `IMPROVE` work its numbers call for. |
| **`CUT`** | `4xx/5xx`, `noindex` pages with no clicks and no inbound links, or `<150w` with `0 clicks` & `<20 impressions` | Remove from sitemap; `301` or drop cleanly. |
| **`CREATE`** | Net-new topic that passes **exact GSC/inventory cannibalization check** AND has Question #2 original proof | **Run SECOND** (after `IMPROVE`) in batches of **5 URLs** (`CREATE-B1`...). |
| **`KEEP`** | Passes all 7 structural checks with healthy CTR/rankings | Leave untouched. |

**Anti-Cannibalization Gate:** Before approving ANY `CREATE` row, search GSC and `inventory.csv` for the exact target query and significant token stem. If an existing URL already covers that **intent** (same question, not just shared words: "pricing page examples" and "pricing page teardown" are different intents), **block the `CREATE`** and route the brief to that URL: into `IMPROVE` if it is `KEEP` or `IMPROVE`, into the surviving URL if it is `MERGE`, and after the thaw date if it is `FROZEN_HOLD`. Record the blocked topic in `plan.csv` as `CREATE_BLOCKED`, with the URL it was routed to in `action`.

### OpenSEO MCP Automation (#19)
```text
Call OpenSEO MCP tool: generate_action_plan_csv
Args: {
  "projectId": "<PROJECT_ID>",
  "includeAuditPages": true,
  "cooldownDays": 60,
  "improveBatchSize": 10,
  "createBatchSize": 5,
  "plannedTopics": [
    {
      "targetQuery": "llms txt validator",
      "proposedUrl": "/en/skills/llms-txt-validator",
      "originalProof": "100 SaaS domain live crawl benchmark (Dec 2026)"
    }
  ]
}
```
`generate_action_plan_csv`, `manage_geo_frozen_pages` and `check_content_sameness` are tools in our self-hosted OpenSEO build, not stock OpenSEO; without them, do these steps by hand from GSC and crawler exports. The tool loads your latest crawl inventory + active `manage_geo_frozen_pages` locks, detects cannibalization clusters, blocks redundant `CREATE` topics, and outputs RFC-4180 `plan.csv`.

---

## Station 3a, 3b & `links.csv`: Execute in Strict Order
1. **Run `3a Improve` (batches of 10) BEFORE `3b Create` (batches of 5).**
2. Every edit/draft must inject at least **1 concrete piece of original proof** from `brief.md` that none of Google's top-3 results include.
3. Mark any unverified claim with `[CHECK]` — never fabricate numbers.
4. Generate `links.csv`: add **3–5 descriptive contextual internal links** per edited/new page and adopt at least **1 orphan page** per batch.

---

## Station 4a, 4b & 4c: Quality & Anti-Scaled-Content-Abuse Gates

### Station 4a — Single-Page 7-Check Gate (Re-run on Live URL After Publish)
Every page must pass all 7 checks before shipping:
1. Contains `>= 1` concrete original proof element (data table, live benchmark, primary error trace, or statistical test) absent from top-3 SERP competitors.
2. **Zero** `[CHECK]`, `[TODO]`, or `[TBD]` placeholders remaining.
3. Exactly **1 `<h1>`** matching primary search intent.
4. `<title>` length `<= 60` characters and unique across `inventory.csv`.
5. `>= 2` contextual inbound internal links (no orphans).
6. Valid Schema.org JSON-LD whose main node uses the page's canonical `@id` (we put each page in one `@graph`; that is our convention, not a validity rule).
7. Present in `/sitemap.xml` returning `HTTP 200` on publish day (+ ping IndexNow for Bing, Yandex, Naver, Seznam and other participating engines; Google doesn't use IndexNow).

### Station 4b — Cross-Page Sameness Test (Catches What Single-Page Gates Miss)
Thirty pages can each pass all 7 checks above yet read like a **swap-the-noun template** (*"Best CRM for Dentists"* vs. *"Best CRM for Plumbers"*). Google's scaled content abuse policy targets many pages made mainly to manipulate rankings, and near-identical templates are the easiest way to look like that, so compare pages with each other, not just one at a time.

Run **OpenSEO MCP `check_content_sameness`** on every batch of 5–25 live URLs or pre-publish drafts:
```text
Call OpenSEO MCP tool: check_content_sameness
Args: {
  "projectId": "<PROJECT_ID>",
  "urls": ["https://example.com/page-1", "https://example.com/page-2", "..."],
  "samenessThreshold": 0.55
}
```
- Computes **template-masked 3-gram skeleton similarity** (masking proper nouns, slugs, and numbers into `<ENT>` / `<NUM>`), **4-gram shingle Jaccard**, and **H2/H3 outline similarity**.
The two thresholds are our starting defaults, not calibrated against any public benchmark; check a few flagged pairs by eye and adjust.
- **`FAIL_TEMPLATE_RISK` (`composite >= 0.72`):** Stop scaling immediately. Merge the cluster into one authoritative category/hub page with distinct primary evidence.
- **`WARN_SIMILAR_PAGES` (`0.55 <= composite < 0.72`):** Rewrite H2 outlines and inject unique vertical-specific proof before publishing more pages.

### Station 4c — Human Sampling & 60-Day Cooldown
- Read **1 in every 5 drafts** end-to-end as a human editor. If you wouldn't bookmark it yourself, fix the prompt before running the next batch.
- Once published, register key test URLs in `manage_geo_frozen_pages` (or your own frozen-pages list) and enforce a **60-day edit cooldown** (our house rule, not a Google number) so one change has time to show before the next one starts.

---

## Monday 1-Hour Operating Loop (4 GSC + AI Checks)
Every Monday, run exactly 4 checks at `medium` thinking:
1. **Average position 4.5–20 (the same striking-distance range as `IMPROVE`):** Pick the top 5 pages one edit away from page 1.
2. **High Impressions / Low CTR:** Rewrite `<title>` on the top 5 under-clicked URLs.
3. **28-Day Click Drops:** Inspect pages losing clicks vs. prior 28 days for SERP intent drift or lost AI citations.
4. **Wrong-Page Impressions:** Queries showing impressions on an unintended URL go into next week's `IMPROVE` or `CREATE` queue (subject to the cannibalization gate).
