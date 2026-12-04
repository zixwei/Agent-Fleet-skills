---
name: ukrainian-type
description: Curates, verifies, and integrates 148 Ukrainian (63) and curated international (85) web fonts—excluding Russian-origin typefaces, Russian Cyrillicizations, and Russian sources (Roboto, Montserrat, PT Sans, JetBrains Mono, Caveat, Manrope). Use whenever building or styling Ukrainian UI, websites, landing pages, brands, posters, documents, Tailwind/CSS typography, or selecting Cyrillic, monospace, or handwritten fonts for Ukrainian text with verified ґ, є, і, ї, ʼ, and ₴ glyphs.
license: MIT
compatibility: Requires Python 3.10+ with fonttools, brotli, and jsonschema (see requirements.txt) to verify real font binaries and validate the catalog. Network access is needed to fetch canonical font files from npm, GitHub, or official foundry pages.
metadata:
  author: getFrontend
  version: "2.4.0"
  catalog: data/fonts.json
---

# Ukrainian Type — Agent Skill

Teach your project to speak Ukrainian with authentic typography using a vetted catalog of **148 Ukrainian and international web fonts** (**63 Ukrainian** — 40 fully free + 23 with free individual weights — and **85 curated international** full-Cyrillic fonts), deliberately excluding Russian-origin typefaces, Russian Cyrillicization studios, and Russian sources.

This skill ships **metadata, verification scripts, and procedures only** — it never stores or redistributes font binaries. Fetch font files strictly from canonical sources and verify both their license and their real Ukrainian glyph coverage before integrating them.

> **Catalog snapshot (v2.4.0):** **137 of 148** entries are programmatically verified on real binaries (`status: "verified"`, all 33+33 Ukrainian letters). The remaining **11 `draft`** entries are `Propysy` (Ukrainian school handwriting — 32/33 upper + 33/33 lower, intentionally omits uppercase `Ь` `U+042C`) and **10 Google Fonts** where `check_glyphs.py` found missing `Є, І, Ї, Ґ` or Cyrillic subsets in Fontsource WOFF2 — skip those 10 by default.

---

## Quick-Pick Pairing Matrix (Zero-Token Start)

Use these verified pairings first before scanning the full catalog:

| Project / Mood | Primary Display / Heading | Body / UI | Code / Accent | Notes |
| --- | --- | --- | --- | --- |
| **SaaS, UI & Dashboards** | `Fixel` (Display) or `Road UI` | `Fixel` (Text) or `Road UI` | `IBM Plex Mono` / `Geist Mono` | `Fixel` v1.000 uses `’` (`U+2019`), lacks `U+02BC`; `Road UI` is `CC-BY-ND-4.0` (no subsetting) |
| **Modern Web / Direct CDN** | `Unbounded` or `Geologica` | `Commissioner`, `Onest`, or `Geist` | `Cascadia Code` / `IBM Plex Mono` | All OFL-1.1 via `@fontsource/*` |
| **Editorial, Media & Blogs** | `Arsenal` or `Nyght Serif` | `Source Serif 4`, `Bitter`, or `Spectral` | `Arsenal SC` (kickers) | `Brygada 1918` (PL) is also strong for literary/historical prose |
| **Official / Civic Document** | `Arsenal SC` or `Rutenia` | `Arsenal`, `Road UA`, or `Zakon Text` | `e-Ukraine` (UI/forms) | Only `Zakon Text` is open beta (`Zakon Decor`/`Letterpress` are closed); `Road UA` is `CC-BY-ND-4.0` |
| **Cultural Identity / Poster** | `Kyiv*Type Titling`, `Volja`, `NAMU Pro`, `Misto`, `KTF Metro`, `Ermilov`, `Kharkiv Tone`, `Mak` | `Fixel`, `Road UI`, or `Arsenal` | `IBM Plex Mono` | Check `CC-BY-ND-4.0` no-subsetting on `Kyiv*Type`, `NAMU`, `UAF Memory` |
| **Warm Artisan / Bakery / Café** | `Nyght Serif`, `Mak`, or `Kobzar KS` (UA) | `Arsenal` or `Road UI` | `Pacifico` (BG script, if handwritten accent needed) | `Nyght Serif` has `ґ є і ї ʼ ₴`; never use Caveat / Amatic SC / Bad Script |
| **Kids / School Notebook** | `Pangolin` or `Propysy` (UA) | `Andika` (SIL early-reader) | `Balsamiq Sans` | `Pangolin` + `Andika` both pass `ґ є і ї ʼ` + stress mark `U+0301`; never use Playpen Sans / Neucha |

---

## Honesty, Provenance & Safety Rules

- **Never fabricate verification.** Do not claim a font has full Ukrainian glyphs or a commercial license unless you actually inspected the license text and ran `scripts/check_glyphs.py` on the real font binary.
- **Exclude Russian authorship, Cyrillicizations, rightsholders, and sources.** Check `exclusions[]` in [data/fonts.json](data/fonts.json) before recommending any font outside the catalog. Excluded families include ParaType/CSTM (`PT Sans`, `PT Serif`, `Roboto`, `Golos Text`), Cyreal / Alexei Vanyashin (`Montserrat`, `Nunito`, `Raleway`, `Lora`, `Playfair Display`, `Merriweather`, `Caveat`, `Amatic SC`, `Bad Script`, `Shantell Sans`), and other Russian authors/Cyrillicizers (`Manrope`, `JetBrains Mono`, `Fira Code`, `Martian Mono`, `Playpen Sans`, `Neucha`, `Marck Script`). Live websites can be audited with [Шрифторіз](https://shryftoriz.online/).
- **Avoid lazy generic defaults.** Entries marked `avoid_as_generic_default: true` (`Inter`, `Open Sans`, `Arimo`, `Carlito`, `Tinos`, `Roboto Mono`, `Cousine`) are verified fallback workhorses, not creative first picks — prefer expressive Ukrainian or distinct international faces unless explicitly requested.
- **Never use mirrors or aggregators.** Forbidden: VK, Archive.org, `ffont.ru`, `ofont.ru`, `dafontfree.io`, `befonts.com`, or random download portals. Also note that `getFrontend/ua-fonts-cdn` is a gallery preview mirror for 20 open-license Ukrainian fonts — for production self-hosting, always fetch from each font's canonical `sources[]`.
- **Never set `verified_by_human: true`.** Only a human reviewer may set `verified_by_human: true` and `verified_date` in [data/fonts.json](data/fonts.json) after legal review.
- **If offline or blocked, state it plainly.** Ask the user to download the official archive and pass the local path to `scripts/check_glyphs.py`.

---

## Token-Efficient Catalog Lookup

`data/fonts.json` is ~477 KB — **do not read the entire file into context**. Filter it programmatically with Python:

```bash
# List verified Ukrainian fonts in a category (sans, serif, slab, display, handwriting, mono)
python3 -c "
import json
d = json.load(open('data/fonts.json'))
for f in d['fonts']:
    if f['status'] == 'verified' and f['country_of_origin'] == 'Ukraine' and f['category'] == 'sans':
        print(f['id'], '|', f['family'], '|', f['license']['spdx'], '| commercial:', f['license']['commercial_use'])
"

# Inspect full metadata for specific font IDs
python3 -c "
import json
ids = {'fixel', 'road-ui', 'ibm-plex-mono'}
d = json.load(open('data/fonts.json'))
print(json.dumps([f for f in d['fonts'] if f['id'] in ids], ensure_ascii=False, indent=2))
"
```

---

## Step-by-Step Procedure

Follow these nine steps in order whenever a Ukrainian typography task is triggered.

### 1. Trigger

Activate this skill when:
- Designing or coding a Ukrainian-language website, web app, UI, poster, landing page, brand, or official document.
- The user asks for Ukrainian fonts, Cyrillic pairings, monospace code fonts without Russian origin, or handwritten/script fonts in Ukrainian.
- You are about to choose `font-family` (in CSS, Tailwind, Next.js, Vite, HTML) for any project containing Ukrainian text.

### 2. Clarify Context

Identify:
- **Mood & voice** (e.g., SaaS/product UI, civic/official document, warm artisan bakery, school notebook, cultural identity poster).
- **Role** (display headline, body text, UI labels, monospace code/tables, handwritten accent).
- **Constraints** (commercial use allowed, self-hosted WOFF2 vs `@fontsource` / CDN, Ukrainian-designer-only preference, strict apostrophe `U+02BC`, stress mark `U+0301`, or `₴` needs).

Ask **at most one** concise clarifying question if critical constraints (such as commercial vs. personal use) are ambiguous. Otherwise, state your assumptions explicitly and proceed.

### 3. Select Candidates from the Catalog

Start from the **Quick-Pick Pairing Matrix** above or query [data/fonts.json](data/fonts.json) (`ukrainian_free`, `ukrainian_free_weights`, `global_non_russian`):

- Filter to `status == "verified"` by default (skip the 10 `draft` Google Fonts with missing `Є І Ї Ґ`; only consider `Propysy` for school-notebook contexts while noting its missing capital `Ь`).
- Skip `avoid_as_generic_default: true` unless explicitly requested.
- Pick **2–3 candidates** matching `category`, `moods`, and `best_for` (checking `avoid_for`), prioritizing Ukrainian-designed faces paired with verified international companions.
- Propose a concrete **font pairing** and explain each font in **one sentence**.

### 4. Fetch from Canonical Source Only

Resolve font binaries strictly from `sources[]` in [data/fonts.json](data/fonts.json), in this priority order:

1. **`npm`** (`@fontsource/<pkg>`): install via `npm install @fontsource/<pkg>` and copy the WOFF2 files from `node_modules/@fontsource/<pkg>/files/`.
2. **`github`** (pinned `repo`, `path`, and `ref`): fetch from the exact repository path:
   - `MacPaw/Fixel` has no GitHub Releases — fetch WOFF2 from `fonts/webfonts/` or variable TTF from `fonts/variable/FixelVariable.ttf`.
   - `agentyzmin/Road-UI-Font` ships ready WOFF2 in `Road UI/WEB/`; `agentyzmin/Road-UA-Font` ships WOFF2 in `Road UA/WOFF, WOFF2/`; `agentyzmin/Proba-Nav-Font` ships WOFF2 in `ProbaNav2/WOFF, WOFF2/` (non-commercial `CC-BY-NC-ND-4.0`).
   - If the GitHub API hits a rate limit, fall back to `https://raw.githubusercontent.com/<repo>/<ref>/<path>` or `git clone --depth 1`.
3. **`official_site`**: direct the user to download the official archive from the foundry / Rentafont / institution page. **Rentafont tip:** downloading free Ukrainian fonts on Rentafont is free, while Rentafont's hosted Web CDN is paid — always self-host the downloaded files locally as WOFF2.

### 5. Verify License

Before integrating a font:
- Open the actual `LICENSE`, `OFL.txt`, or EULA file from the **same canonical source** you fetched the font from.
- Compare it against `license.spdx`, `license.commercial_use`, and `license.notes` in [data/fonts.json](data/fonts.json).
- Respect special license rules:
  - **`CC-BY-ND-4.0` / `CC-BY-NC-ND-4.0`** (`Road UI`, `Road UA`, `Proba Nav2` [non-commercial only], `Kyiv*Type`, `NAMU`, `UAF Memory`, `DR Refunk FREE`): **do NOT modify or subset font files** — ship the original webfont binaries unchanged and include author attribution.
  - **`ukrainian_free_weights` / Demo cuts**: verify whether the free weight covers **Web (`@font-face`)** or Desktop-only (e.g., `Otoiwo Grotesk` Extra Light, `Epoch YP Demo`, `Vernyhora Demo`).
  - **`Zakon Text (2026 beta)`**: only `Zakon Text` is open beta (`Zakon Decor` and `Zakon Letterpress` are closed-license); confirm commercial web terms in the official archive.
- **Stop and ask for human confirmation** before commercial deployment if `status` is `"draft"`, `commercial_use` is `"verify"` / `false`, or the bundled EULA differs from the catalog.

### 6. Verify Glyphs on the Real Font File

Run [scripts/check_glyphs.py](scripts/check_glyphs.py) on every font binary you plan to ship:

```bash
python3 scripts/check_glyphs.py path/to/font.woff2
python3 scripts/check_glyphs.py --json path/to/font.woff2
```

Required coverage:
- All **33 uppercase** and **33 lowercase** Ukrainian letters, especially `Ґ/ґ`, `Є/є`, `І/і`, `Ї/ї`.
- Ukrainian apostrophe `ʼ` (`U+02BC`) and right single quotation mark `’` (`U+2019`).
- Quotes `«»` and `„“`, dashes `—` and `–`.
- Optional (reported in output; fails only with `--strict-optional`): combining acute stress mark (`U+0301`), hryvnia sign `₴` (`U+20B4`), non-breaking space (`U+00A0`).

**Known real-world finding:** Some verified fonts (`Fixel v1.000`, `Hack v3.003`, `Wix Madefor`, `Yanone Kaffeesatz`, `Ruda`, `Gabriela`) include all 33+33 Ukrainian letters and `’` (`U+2019`), but omit `ʼ` (`U+02BC`). Document this honestly and either pass `--allow-u2019-fallback` (using `’` `U+2019` consistently) or pick a font with full `U+02BC` support (`Road UI`, `Arsenal`, `IBM Plex Mono`, `Geist`, `Bitter`, `Pangolin`, `Pacifico`).

### 7. Integrate with Proper Ukrainian Web Typography

See [examples/ukrainian-typography.css](examples/ukrainian-typography.css). Always include:
1. **Self-hosted `@font-face` in WOFF2** with `font-display: swap;`.
2. **`<html lang="uk">`** in document markup.
3. **Fallback stack** from `fallback_stack` in [data/fonts.json](data/fonts.json).
4. **Ukrainian typography in copy:** apostrophe `ʼ` (`U+02BC`, or `’` `U+2019` where verified binary lacks `U+02BC`), guillemets `«…»` (nested `„…“`), non-breaking spaces `&nbsp;` after single-letter prepositions (`у`, `в`, `і`, `й`, `з`, `о`, `я`) and before `—`, en-dash `–` for ranges (`2026–2027`).

### 8. Render Test

Screenshot or inspect the rendered page in a browser with the Ukrainian pangram:

> «Чуєш їх, доцю, га? Кумедна ж ти, прощайся без ґольфів!»

Verify via `document.fonts` that every target family loaded cleanly with zero fallback to system fonts and zero tofu (`□`).

### 9. Deliver a Concise Report

Conclude with: selected fonts & pairing (1-line rationale each), verified license (and any `CC-BY-ND` / human-review note), canonical source + exact version (npm version, git commit SHA, or download date), `check_glyphs.py` summary, render test result, and production CSS.
