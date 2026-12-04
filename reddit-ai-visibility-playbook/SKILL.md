---
name: reddit-ai-visibility-playbook
description: Execute a rule-respecting, non-spammy Reddit co-citation strategy to increase brand mentions in ChatGPT, Perplexity, and Google AI Overviews using verifiable buyer evidence and high-ranking thread discovery.
version: 1.1.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# Reddit Strategy for AI Search Visibility (GEO)

Reddit is often among the most-cited domains in Google AI Overviews, Perplexity and ChatGPT Search answers for software comparisons and buyer advice; check this for your own category in your own AI answer panel. Astroturfing gets banned fast and destroys trust—use this skill to earn durable, high-signal co-citations legitimately.

## Step 0: Relevance & Rules Gate (Before Every Reply)
1. **Is your product a real answer to this question?** If not, answer helpfully and don't mention your product at all. Co-citation earned by forcing your brand into unrelated threads is shilling.
2. **Read the subreddit rules** on self-promotion, links and AI-generated content. Many subreddits ban AI-written posts: use any draft from this skill as notes and write the reply yourself.
3. Never post from several accounts or ask others to upvote.

## Step 1: Map Threads Already Cited by Search & AI
Do not guess subreddits blindly. Run targeted discovery queries for your top 10 buyer-intent terms:
1. Google query: `site:reddit.com "<category> vs" OR "best <category>" OR "alternative to <incumbent>"`
2. Perplexity / ChatGPT probe: Ask your 5 core buyer questions and extract every `reddit.com/r/...` URL appearing in the citations panel.
3. Rank target subreddits by: (a) citation frequency in AI answers, (b) whether their rules allow your kind of contribution (never pick a subreddit because enforcement is lax), and (c) ICP match.

## Step 2: The Evidence-First Comment Structure (Zero Shilling)
When replying to a buyer comparison thread that passed Step 0:
1. **Disclose Affiliation Upfront** whenever you mention your product: *"Full disclosure: I built / work on <Product>, so take my bias into account—here's the real trade-off breakdown..."*
2. **Name 2–3 Competitors Fairly:** Explicitly state when a competitor is a **better** fit than your product; readers trust balanced comparisons.
3. **Drop Concrete Numbers or Failure Modes:** Share real pricing edge cases, latency numbers, fee tables, or migration gotchas—never generic marketing adjectives.
4. **Links Follow the Subreddit's Rules:** Mention your brand by name only when it is relevant (Step 0); a plain mention can be cited without a link. Where links to your own site are banned, post no link at all, not even to a benchmark. If your reply uses your own company's data without naming the product, still say where it comes from ("from a fee table my company publishes"); if someone asks for it, name or link it only where the rules allow.

## Step 3: Publish Original Linkable Benchmarks (1x/Month)
High-upvote original posts in technical subreddits (`r/SaaS`, `r/ClaudeAI`, `r/TechSEO`, `r/webdev`, `r/Entrepreneur`) follow one template:
- **Title:** `I audited [N] [category sites/tools] for [specific measurable thing] — here's the raw data`
- **Body:** Put the top 5 findings + summary table **directly inside the Reddit post** so readers get 100% value without leaving Reddit. Put the full CSV / methodology link at the bottom only where the subreddit allows links to your own site; otherwise post the data in full. Check the self-promotion rule first: in some subreddits an "I audited N tools" post from a vendor counts as promotion even without links.

## Step 4: Measure Real Impact
Track monthly across 20 fixed buyer prompts:
- How many cited Reddit threads mention your brand accurately?
- Did branded impressions in GSC (`BRANDED`) and AI referral sessions in GA4 (the AI Search channel from the ga4-chatgpt-ai-traffic skill) rise in the weeks after high-engagement threads? Treat it as a correlation, not proof.
