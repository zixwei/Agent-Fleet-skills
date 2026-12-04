---
name: gsc-genai-branded-halo
description: Measure AI search attribution without vanity metrics by combining Google Search Console native brandedClassification, the Search Console Generative AI performance report, and GA4 AI referral channel groups.
version: 1.2.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# GSC Branded Classification & AI Search Halo Tracker

Most AI search traffic does **not** arrive via a clean referrer click—users read an AI answer in ChatGPT, Perplexity, or Gemini, then open Google and search your brand name directly. Use this skill to track both **direct AI referrals** and the **branded search halo**.

## 3-Layer Measurement Stack

### Layer 1: Direct AI Organic Referrals in GA4
Create a custom GA4 Channel Group (or Explore free-form segment) matching `Session source` via regex:
```regex
^(.*\.)?(chatgpt\.com|chat\.openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|edgeservices\.bing\.com|you\.com|phind\.com|meta\.ai|deepseek\.com|grok\.com)$
```
(Anchored because GA4's "matches regex" must match the whole value; same list as the ga4-chatgpt-ai-traffic skill.)
Rules:
- Exclude paid media (`Medium` does not match `.*(cpc|ppc|paid|display|cpm|affiliate|sponsored).*`) so paid placements do not contaminate organic AI traffic.
- Track **engaged sessions**, **landing page**, and **key events (demo/signup/checkout)**—not raw pageviews. AI referral sessions are usually low volume; compare their conversion rate with organic on your own data.

### Layer 2: Google Search Console Native `brandedClassification`
Query the Search Analytics API using Google's native `brandedClassification` (values `BRANDED` / `NON_BRANDED`) as a dimension or as a filter (only `equals` is supported). It cannot be combined with a `query` filter in the same request. API data starts on 2026-02-21, only for top-level properties with enough volume, and Google calls the classification approximate (Google Search Central blog, 2025-11).
- **Why native beats regex:** Google's classifier catches brand misspellings, spacing variants and person-name queries that a simple brand regex misses. Note that rows grouped by `query` never include anonymized queries, so a query-level sum is usually below the property total (equal only when nothing was anonymized).
- **Graceful fallback for smaller domains:** Google only activates `brandedClassification` once a domain property crosses Google's internal query/impression confidence threshold. If the API returns unsupported or zero native rows, automatically fall back to an explicit brand regex list (brand, misspellings and spaced variants, `domain.tld`, founder name; exclude known homonyms, e.g. a famous sample database with your brand's name) and label the metric `regex_fallback`. While native data is available, run both side by side for a few weeks to calibrate the regex, so dashboards never silently break or conflate methodologies.

### Layer 3: Search Console Generative AI Performance Report
Search Console's **Performance on Search generative AI features** report (Search Console Help, answer 16984139) exports a zip with one CSV per tab: chart (by date), pages, countries, devices and filters. The pages file has only page, clicks, impressions and CTR (no query, no position), and column names follow your UI language.
1. Normalize the pages file to `page, clicks, impressions, ctr` and tag `surface = "google_genai"`.
2. Join on the page URL (normalize trailing slashes and locale prefixes) against your 28-day standard GSC pages table to isolate pages earning **high impressions + low CTR**, e.g. at least 500 impressions and CTR below half your site-wide CTR for the same 28 days (total clicks ÷ total impressions from the standard pages table; if you don't have that table, from the Generative AI pages file). This is the classic zero-click AI citation pattern. Don't use a median: with a handful of pages it swings so much that the same data gives zero pages or several.
3. Compare those pages with 28-day `BRANDED` growth. Without page-level branded data and a control group, this shows that the two happened together, not that one caused the other.

## Weekly Reporting Output
Always output a 4-row summary table comparing the current 28 days with the previous 28 days (GSC data lags 2–3 days):
1. Direct AI Referral Sessions & Conversions (GA4 regex)
2. Branded Search Clicks & Impressions (GSC `google_native` or `regex_fallback`)
3. Non-Branded Discovery Clicks & Impressions (GSC)
4. Top 5 rising landing pages by AI referral sessions (needs GA4) or by Generative AI report impressions (export the previous 28 days too; with only one period, rank by impressions and say it is not a trend); write "no data" when a source is missing

When a branded query appears only in the current period (a new misspelling, the founder's name), it may have been anonymized or below the threshold before rather than truly zero. Report growth both with and without those new rows.
