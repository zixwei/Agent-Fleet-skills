---
name: aeo-answer-index
description: Build a reproducible monthly AI Answer Index across ChatGPT, Perplexity, Gemini, and Claude. Produces prompt panels, normalized scoring scripts, CSV exports, and Schema.org Dataset landing pages that earn natural backlinks and B2B leads.
version: 1.1.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# AEO Answer Index & Multi-Engine Citation Benchmark

Use this skill to turn opaque AI search opinions into a citable, recurring **Monthly Answer Index**—one of the highest-leverage linkable assets and B2B lead magnets in GEO/AEO.

## Core Principles
- **Reproducible beats anecdotal:** Fix a stable 20-prompt buyer panel, run it cleanly without personalized chat history, and timestamp every capture (`YYYY-MM`).
- **Open data earns citations:** Publish the raw anonymized CSV under **CC BY 4.0** and attach a valid `Schema.org/Dataset` JSON-LD block pointing directly to `DataDownload.contentUrl`.
- **Separate market reality from AI perception:** Whenever possible, overlay an independent empirical baseline (e.g., public checkout links, GitHub stars, HTTP crawl checks, or G2/pricing specs) to highlight where LLMs hallucinate or lag behind reality.

## Build Workflow

### 1. Construct a Balanced 20-Prompt Buyer Panel
Divide prompts across 4 commercial stages (5 prompts each):
1. **Category Discovery:** *"Best <category> for <ICP> in <year>"*
2. **Constraint-Led Selection:** *"Which <category> handles <hard requirement: VAT/MoR/SOC2/self-hosting>?"*
3. **Head-to-Head Comparison:** *"<Incumbent> vs <Challenger> for <use case>"*
4. **Migration / Switching:** *"Alternatives to <Incumbent> when <pain point>"*

Rules:
- Never inject your own brand name into discovery prompts.
- Keep prompt wording frozen across monthly waves so month-over-month deltas are statistically meaningful.

### 2. Score Every Response Consistently
For each `(prompt_id, engine, run_date)` record:
- `recommended_brands`: ordered list of brands recommended as actionable picks (ignore passing disclaimers).
- `top_pick`: first or explicitly favored recommendation (weight = 2.0 vs mention = 1.0).
- `cited_urls`: exact domains/URLs cited by web-grounded engines (Perplexity, ChatGPT Search, Gemini).
- `factual_errors`: outdated pricing, dead tiers, or wrong geographic limits.

### 3. Publish the Answer Index Landing Page
Structure the page for both human B2B buyers and RAG retrieval:
1. **Executive Summary Box (first 120 words):** Issue date, prompt count, engine count, top 3 findings with exact percentages.
2. **Interactive / Sortable Leaderboard Table:** Brand, Overall Visibility %, Top-Pick Rate %, Per-Engine Breakdown, Empirical Reality Delta.
3. **Source Domain Citation Breakdown:** Which third-party domains (docs, Reddit, benchmarks, review sites) actually fed the AI answers.
4. **Methodology & Raw CSV Download:** Exact prompt list, capture date, model versions, CC BY 4.0 license.
5. **Conversion Bridge:** Directly below the leaderboard table, place a contextual *"Run Your Free AEO & Entity Gap Audit"* CTA so SaaS teams checking their rank convert into pipeline.

### 4. Ship Valid `Dataset` + `BreadcrumbList` JSON-LD
These Dataset checks apply to any data page you publish (the rest of section 3 is specific to an Answer Index): ensure `Dataset.creator` references your canonical `@id` (`Person` or `Organization`), `datePublished` / `dateModified` match the latest wave, `distribution.contentUrl` (a single `DataDownload`, or the first in a list) returns HTTP 200 `text/csv`, and a DOI, if you have one, is in `Dataset.identifier`.
