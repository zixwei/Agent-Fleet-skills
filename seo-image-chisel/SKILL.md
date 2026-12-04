---
name: seo-image-chisel
description: Audit and upgrade technical blog posts and landing pages for maximum information gain per token (Content Chisel) and strict image SEO hygiene (real screenshots, deterministic SVG charts, <=220KB WebP, no image layout shift).
version: 1.2.0
author: Jason Zhu (Yansen Zhu) <https://jasonzhu.ai>
license: MIT
---

# SEO Blog Images & Content Chisel Spec

Use this skill before publishing any pillar guide, benchmark report, or product comparison page. It removes two things that waste readers' and crawlers' attention: **low-density AI filler prose** and **bloated, decorative AI stock imagery**.

## Part 1: Content Chisel (Information Gain per Token)
Search engines and RAG pipelines retrieve pages in passages. Filler dilutes each passage's relevance and makes the useful part harder to extract.

1. **Delete Throat-Clearing Intros:** Never open with *"In today's fast-paced digital landscape..."* or *"Whether you are a startup or enterprise..."*. The first sentence after the H1 must state the core finding, verdict, or scope.
2. **One Claim = One Evidence Unit:** Every H2 section must carry at least one concrete artifact: a measured number, a reproducible command, a comparison table, a primary-source citation, or a real error log.
3. **Kill Decorative E-E-A-T:** Do not add fake *"Reviewed by Dr. X"* badges or bloated author boxes without verifiable off-site credentials. Real experience shows up in edge cases, failure modes, and original screenshots.
4. **Answer-First H2 Structure:** Immediately below every question-shaped H2, write a direct answer paragraph that stands cleanly on its own when extracted out of context. Our house habit is roughly 40–70 words; a shorter answer that already carries the number passes, as long as the text or a caption nearby names its source. Never pad to reach a length.

## Part 2: Strict Blog & Docs Image SEO Checklist
Every image embedded in Markdown/MDX/HTML must pass all 7 gates:

1. **Zero Stock-Slop Rule:** Open each image and judge what it shows, not its filename. Never embed generic AI-generated "glowing brain / neon robot / smiling office team" banners. Allowed visual types only:
   - Real product / terminal / GSC / GA4 screenshots (annotated cleanly)
   - Deterministic SVG or plotted charts rendered from real CSV/JSON data
   - Crisp architecture / workflow diagrams with legible labels
2. **Format & Weight Budget** (check the real format from the file's first bytes, not the extension and not the `Content-Type` header; a header that disagrees with the bytes is a separate bug to report. 1 KB = 1,000 bytes; the budgets below are our house limits):
   - Photos/screenshots: `WebP` or `AVIF`, strictly `<= 220 KB` (hero `<= 180 KB`).
   - Diagrams/charts: inline or external minified `SVG` preferred; a crisp 2x `WebP` or lossless `PNG` `<= 120 KB` is also fine.
3. **Descriptive Filenames:** Use kebab-case matching the entity/topic (e.g. `gsc-branded-classification-delta-2026.webp`), never `IMG_4821.png` or `image-1.webp`.
4. **Alt Text:** An image is *informative* if it carries information the surrounding text doesn't (chart, annotated screenshot, diagram); it is *decorative* if removing it loses nothing. Informative images need alt text that says what the visual proves, including key metrics or entities (our house range: 80–160 characters). Decorative images get `alt=""`, or better, are removed. If the page doesn't tell you which it is, open the image; if that still doesn't settle it, ask the author instead of guessing. An uncaptioned image inside a content section is usually there to show something, so treat it as informative until the author says otherwise. Never stuff raw keyword lists.
5. **No Image Layout Shift:** Always declare explicit `width` and `height` attributes (or a fixed aspect-ratio wrapper), and check their ratio matches the file's real dimensions. Also check the file is at least as wide as its displayed width (ideally 2x for high-density screens); an upscaled image passes the ratio check but renders blurry.
6. **LCP Discipline:** Set `loading="eager"` + `fetchpriority="high"` on the hero visual (the first image in the main content that survives gate 1; if the hero is deleted, the next image takes its place); set `loading="lazy"` on every image below the fold (outside the first screen at a 1366×768 desktop and a 390×844 phone viewport).
7. **Caption & Source Line:** Every data chart must include a `<figcaption>` stating sample size `n`, capture date, and data source URL so journalists and AI agents can cite it accurately.
