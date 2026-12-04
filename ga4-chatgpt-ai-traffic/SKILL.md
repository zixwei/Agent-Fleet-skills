---
name: ga4-chatgpt-ai-traffic
description: Set up accurate organic ChatGPT, Perplexity, Claude, Gemini, and Copilot referral tracking in GA4 via custom Channel Groups, Explorations, and BigQuery SQL—excluding paid traffic and vanity pageviews.
version: 1.1.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# Track Organic Traffic from ChatGPT & AI Search in GA4

By default, GA4 dumps ChatGPT, Perplexity, and Claude clicks into generic **Referral** (or **Direct** when links strip referrers), hiding your highest-intent buyers. Use this skill to isolate and benchmark AI organic traffic cleanly.

## Step 1: Canonical AI Search Source Regex (2026)
Use this regex for `Session source`. GA4's **matches regex** must match the whole value, so the pattern is anchored: it accepts subdomains (`chat.deepseek.com`) and rejects look-alike domains (`notchatgpt.com`). Referrer domains arrive in lowercase, but GA4 keeps the case of `utm_source` / `utm_medium`, so keep your own UTM tags lowercase (or add the capitalised variants).
```regex
^(.*\.)?(chatgpt\.com|chat\.openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|edgeservices\.bing\.com|you\.com|phind\.com|meta\.ai|deepseek\.com|grok\.com)$
```
Test it against your own source list before saving: every AI row should match and nothing else.
Note: ChatGPT automatically appends `?utm_source=chatgpt.com` on many outbound citation links—matching `Session source` captures **both** UTM-tagged clicks and referrer-only clicks.

## Step 2: Create a Custom GA4 Channel Group
1. Go to **GA4 Admin -> Data display -> Channel groups -> Create new channel group** (copy Default Channel Group).
2. Add a new channel named **`AI Search`** with two AND conditions:
   - `Source` **matches regex** (use the regex above)
   - `Medium` **does not match regex** `.*(cpc|ppc|paid|display|cpm|affiliate|sponsored).*` (the `.*` on both sides is needed because GA4 matches the whole value)
3. **CRITICAL:** Drag **`AI Search`** to the **top** of the channel order list (above `Organic Search` and `Referral`); GA4 assigns each session to the first channel that matches, so otherwise `Referral` claims these sessions and your new channel stays at zero.

## Step 3: Build a Conversion-First Exploration Report
Create a GA4 **Free-form Exploration** comparing your custom channel group's dimension (GA4 names it after the group, e.g. `Session <your group name>`) = `AI Search` vs `Organic Search`:
- **Rows:** `Landing page + query string`, `Session source`
- **Metrics:** `Sessions`, `Engaged sessions`, `Engagement rate`, `Key events`, `Session key event rate`
- **Why:** AI search sessions are usually a small share of Google organic, and their conversion rate can differ a lot from it. Measure the ratio on your own data instead of assuming one.

## Step 4: Optional BigQuery SQL Snippet
Use the session's own source. `traffic_source.*` in the export is the user's **first** acquisition source, not this session's. `session_traffic_source_last_click.cross_channel_campaign` (in exports since mid-2024) mirrors GA4's session source/medium. The regex and the paid exclusion are the same as in Steps 1–2, so the numbers match the UI channel.
```sql
SELECT
  CASE
    WHEN REGEXP_CONTAINS(LOWER(IFNULL(session_traffic_source_last_click.cross_channel_campaign.source, '')),
           r'^(.*\.)?(chatgpt\.com|chat\.openai\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|edgeservices\.bing\.com|you\.com|phind\.com|meta\.ai|deepseek\.com|grok\.com)$')
      AND NOT REGEXP_CONTAINS(LOWER(IFNULL(session_traffic_source_last_click.cross_channel_campaign.medium, '')),
           r'(cpc|ppc|paid|display|cpm|affiliate|sponsored)')
    THEN 'AI Search'
    ELSE 'Other'
  END AS ai_channel,
  session_traffic_source_last_click.cross_channel_campaign.source AS session_source,
  COUNT(DISTINCT CONCAT(user_pseudo_id, '-',
    CAST((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS STRING))) AS sessions
FROM `your_project.analytics_XXXX.events_*`
-- the last 28 complete days (today's table is still filling)
WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 28 DAY))
  AND FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 1 DAY))
GROUP BY 1, 2
ORDER BY sessions DESC;
```

## Step 5: Pair With Branded Search Halo
Always remind stakeholders that direct AI clicks undercount true AI impact (many users copy your brand name from ChatGPT into Google). Pair this report with **GSC `brandedClassification`** (`gsc-genai-branded-halo`) for the full attribution picture.
