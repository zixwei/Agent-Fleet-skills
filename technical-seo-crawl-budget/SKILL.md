---
name: technical-seo-crawl-budget
description: Run an engineering-grade technical SEO and crawl-budget audit on Next.js, Astro, or programmatic SaaS sites. Catches canonical/hreflang mismatches, preview-domain indexing leaks, sitemap regressions, and zero-impression page bloat.
version: 1.2.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# Technical SEO & Crawl Budget Pre-Launch Audit

Use this skill before major releases or when Google Search Console shows rising *"Duplicate, Google chose different canonical"*, *"Crawled - currently not indexed"*, or flat impressions despite publishing new pages.

## 6 Engineering Gates

### Gate 1: Host & Preview Domain Consolidation
- Enforce a single permanent redirect (301 or 308; Google treats them the same) from `www.<domain>` -> `<domain>` (or vice versa).
- Redirect the production platform host (`<project>.vercel.app`, `*.pages.dev`) to the apex domain, and keep git preview deployments `noindex` (Vercel sends `X-Robots-Tag: noindex` on previews by default; check your host does too).
- Check that no production page's canonical, sitemap entry or internal link points at a preview or platform host; point any that do at the production URL.

### Gate 2: Multilingual `canonical` & `hreflang` Hygiene
- Never submit untranslated fallback pages (e.g., Chinese text copied verbatim onto `/en/...`) in `sitemap.xml`. Google may treat them as duplicates and choose another URL as canonical. Spot them by comparing each page's `<html lang>` and main-text language with the locale in its path.
- Every localized page must self-canonicalize (`/en/foo` -> `canonical: /en/foo`) and declare reciprocal alternates (`zh`, `en`, `x-default`) **for translations that exist**. A page with no translation needs only its self-canonical.
- Exception: an untranslated fallback (found above) must not be made self-canonical, because that declares a duplicate to be an original. Until it is translated, keep its canonical on the original-language page (or return 404), and remove it from the sitemap and from other pages' `hreflang` alternates.

### Gate 3: Sitemap Count Regression Guard
Silent sitemap bugs can freeze indexation for months without breaking builds. Add a CI/post-deploy assertion script:
- Fetch live `/sitemap.xml`, count `<loc>` entries, and fail if `actual < expected_content_floor` (for example, the last release's count minus 5%).
- Confirm every `<loc>` is a real, indexable page: `HTTP 200` with no redirect, not a soft 404 (200 with "not found" content), no `noindex` in the meta tag or the `X-Robots-Tag` header, and a canonical pointing to itself.
- Fix a failing `<loc>` by removing it from the sitemap (or fixing the page), not by swapping in its redirect target unless that target passes these same checks. When you turn a page into a `404` or `301`, also update the redirects and internal links that point to it.

### Gate 4: Prune Zero-Impression Programmatic Bloat
For directories or programmatic landing pages. Google's crawl-budget guide is written for very large sites (roughly 1M+ pages, or 10k+ pages that change daily); on smaller sites this gate is about index quality, not crawl budget.
- Audit 90-day GSC performance. Pages with `0 impressions` targeting generic head terms owned by official docs/apps are candidates.
- Retire them by deleting them and returning `404`/`410` (or `301` to a close equivalent), then remove them from the sitemap and from internal links. Do not use `noindex` to save crawl budget: Google still has to fetch a page to see the tag, and its crawl-budget guide says not to use `noindex` for this. `noindex` is for pages that must stay up for users but should not appear in search.

### Gate 5: Zero-JS SSR & Proper 404 Semantics
- Request one made-up URL per locale folder and verify each returns a real HTTP `404` (not 200 with a "not found" page). The fix is to make the server send the `404` status with the not-found page; in Next.js, call `notFound()` in dynamic routes such as `[lang]` (`experimental.globalNotFound` only covers routes that match nothing).
- Confirm core headings, tables, and structured data appear in `curl` raw HTML without JavaScript execution.

### Gate 6: Fast Indexation Loop
After every production deploy:
1. Verify live `HTTP 200` + a canonical pointing to itself on the routes this deploy added or changed (plus JSON-LD where that page type uses it; Google indexes pages without structured data).
2. Push changed sitemap URLs via **IndexNow** (Bing, Yandex and other participating engines; Google doesn't use IndexNow. ChatGPT Search has its own crawler, `OAI-SearchBot`, so make sure robots.txt allows it instead of counting on IndexNow).
3. Request Indexing in GSC for flagship new pillar/landing pages.
