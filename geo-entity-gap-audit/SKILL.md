---
name: geo-entity-gap-audit
description: Audit a brand or founder's Knowledge Graph footprint, Schema.org @id graph, disambiguation risks, and off-site co-citation gaps. Outputs a prioritized entity-home repair checklist and clean JSON-LD patch.
version: 1.1.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# GEO & Knowledge Graph Entity Gap Audit

Use this skill when auditing why a B2B SaaS brand, developer tool, or founder is missing from Google Knowledge Graph, misattributed by ChatGPT/Perplexity/Gemini, or suffering from same-name entity collisions.

## When to Trigger
- A brand or founder shares a common name and AI search confuses them with unrelated entities.
- Search Console's branded-query filter shows little branded demand, or brand searches stay flat.
- You are shipping a new Entity Home (`/about`, `/company`, or homepage `@graph`) and want zero schema contamination.

## Audit Workflow (5 Steps)

### Step 1: Resolve Entity Home & Canonical `@id`
1. Fetch every URL in the sitemap as raw HTML without JavaScript (not only the homepage and the about page; its path varies). Collect every JSON-LD node: each `@id` defined, each `@id` referenced, and each page's `rel=canonical`.
2. Verify there is **exactly one** canonical Entity Home URL per entity:
   - Founder: `https://<domain>/#person` declared on `/about` with `ProfilePage` + `mainEntity`.
   - Company / Product: `https://<domain>/#organization` or `#software` linked via `founder` / `publisher` — **never** merge a Person and a Company into one `@id`.
   - Flag any `@id` that is referenced but defined on no page, any `@id` used with two different `@type`s, the same person or company declared under two different `@id`s, and any page whose canonical does not point to itself.
3. Inspect `alternateName`: if the primary name has heavy global collisions, add a unique disambiguation bridge (e.g., legal/native romanization, handle, or maiden/full name) consistently across the first paragraph, `<title>`, and top 3 external bios.

### Step 2: Enforce Strict `sameAs` Hygiene
Check every URL inside `Person.sameAs` and `Organization.sameAs`:
- **PASS:** Canonical profile pages that unambiguously represent *the exact same entity* (ORCID, LinkedIn, GitHub, X, YouTube, Crunchbase, Wikidata Q-ID, official registry record).
- **FAIL (remove immediately):** URLs on your own domain, any URL that returns 4xx/5xx, and papers, DOIs, PyPI packages, GitHub repos, or separate product domains. Those belong in `ScholarlyArticle`, `Dataset`, `SoftwareSourceCode`, or a separate `WebSite` node whose `author` / `founder` references `{"@id": ".../#person"}`.

### Step 3: Check External Corroboration & Bidirectional Bio Links
Verify that at least 4 high-authority third-party profiles link **back** to the exact Entity Home URL using the identical disambiguated name string:
- GitHub profile (`name`, `bio`, `blog`)
- LinkedIn headline + About + Featured URL
- X / Twitter bio + website field
- Domain-specific authority profile (ORCID, Google Scholar, Crunchbase, Product Hunt, or Hugging Face)

### Step 4: Probe Multi-Engine Entity Recall & Co-Citation Gaps
Run 4 standardized probes in the AI engines you care about, plus a crawler-access check:
1. `"Who is <Name>?"` (checks disambiguation accuracy)
2. `"What is <Brand>?"` (checks category framing and factual drift)
3. `"<Category> best tools <Year>"` (checks unbranded commercial recall)
4. `"<Brand> vs <Top Competitor>"` (checks comparative grounding)
5. Fetch `/robots.txt`: `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot` and `Claude-SearchBot` must not be disallowed (`Google-Extended` is a control token, not a crawler, and does not affect AI Overviews). robots.txt can say yes while a firewall says no, so also request a page with each search bot's user agent and flag any 403 (see the robots-ai-crawler-audit skill).

### Step 5: Output Deliverable Format
Always return a compact, engineering-ready report with:
1. **Entity Health Scorecard (0–100):** Entity Home, `sameAs` Hygiene, External Reciprocity, AI Crawler Access, Unbranded Recall.
2. **Collision Risk Table:** Conflicting entities found + exact disambiguation string to standardize.
3. **Copy-Paste JSON-LD Patch:** Valid Schema.org `@graph` ready to drop into `<head>`.
4. **30-Day Off-Site Co-Citation Sprint:** Top 5 missing third-party citations (original dataset/DOI, Reddit/HN technical threads, industry directories, podcast/newsletter appearances) ordered by effort vs. authority.

## Optional MCP Acceleration
If you run OpenSEO with its MCP server, use its entity, crawler-access and branded-demand tools instead of manual lookups (in our build: `check_entity_association_gaps`, `check_ai_crawler_access`, `get_gsc_branded_demand`). Tool names vary between versions, so list the available tools first. Report what you could not measure instead of guessing a score.
