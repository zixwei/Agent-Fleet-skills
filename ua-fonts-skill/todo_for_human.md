# Human Verification Checklist (`todo_for_human.md`)

> **Policy:** An AI agent MUST NEVER set `license.verified_by_human: true` on its own.
> Catalog v2.4.0 contains **148 Ukrainian and international fonts** (`63` Ukrainian + `85` curated international) with **100% (148/148) gallery preview coverage** (`86` Fontsource CDN + `5` official GitHub jsDelivr + `20` open-license `getFrontend/ua-fonts-cdn` WOFF2 + `37` vector SVG specimens): **137 programmatically verified** on real font binaries (`status: "verified"`) and **11 `draft`** entries (`propysy` [missing uppercase `Ь` U+042C as Ukrainian school handwriting omits capital soft sign] + 10 Google Fonts where `check_glyphs.py` detected missing Ukrainian glyphs in Fontsource WOFF2).

---

## 1. Priority Binary Findings — 10 Google Fonts Missing Ukrainian Glyphs in Fontsource WOFF2

During our automated WOFF2 audit of all 86 Fontsource packages, `scripts/check_glyphs.py` discovered **10 fonts from Google Fonts that lack `Є, І, Ї, Ґ` or Cyrillic in their Fontsource WOFF2 binaries**. They remain in `data/fonts.json` as `status: "draft"` with explicit warning badges so humans can decide whether to replace them, check newer upstream TTF releases, or remove them:

| ID | Family | Missing in Fontsource WOFF2 | Action Needed |
| --- | --- | --- | --- |
| `ibm-plex-sans-condensed` | IBM Plex Sans Condensed | No `cyrillic` subset in Fontsource package | Check upstream `IBM/plex` GitHub release for Cyrillic Condensed WOFF2 |
| `azeret-mono` | Azeret Mono | No `cyrillic` subset in Fontsource package | Check upstream Displaay GitHub release for Cyrillic support |
| `pixelify-sans` | Pixelify Sans | Missing uppercase `І`, `О`, `П` | Verify full Google Fonts TTF; remove or report upstream if broken |
| `bellota-text` | Bellota Text | Missing `Є є І і Ї ї Ґ ґ` (Russian Cyrillic only) | Consider removing from Ukrainian web catalog |
| `bellota` | Bellota | Missing `Є є І і Ї ї Ґ ґ` (Russian Cyrillic only) | Consider removing from Ukrainian web catalog |
| `dotgothic16` | DotGothic16 | Missing `Є є І і Ї ї Ґ ґ` | Consider removing from Ukrainian web catalog |
| `rampart-one` | Rampart One | Missing `Є є І і Ї ї Ґ ґ` | Consider removing from Ukrainian web catalog |
| `train-one` | Train One | Missing `Є є І і Ї ї Ґ ґ` | Consider removing from Ukrainian web catalog |
| `reggae-one` | Reggae One | Missing `Є є І і Ї ї Ґ ґ` | Consider removing from Ukrainian web catalog |
| `hachi-maru-pop` | Hachi Maru Pop | Missing `Є є І і Ї ї Ґ ґ` | Consider removing from Ukrainian web catalog |

---

## 2. Human License Sign-Off for 137 Programmatically Verified Fonts

All **137 `status: "verified"`** entries passed 33/33 uppercase + 33/33 lowercase Ukrainian letter checks on real binaries (**62 of 63 Ukrainian fonts** + `Hack` + **74 Fontsource Google Fonts**). The sole Ukrainian `draft` is `Propysy v1.6`, which has an SVG specimen and passes 32/33 upper + 33/33 lower (`ҐЄІЇ/ґєії` 8/8, `₴`), omitting only uppercase `Ь` (`U+042C`) as standard in Ukrainian school handwriting.

- [ ] Review `OFL.txt` / `LICENSE` / `CC-BY-ND-4.0` / `CC-BY-NC-ND-4.0` (`Proba Nav2` is **non-commercial only**) and bundled Rentafont EULAs, then flip `license.verified_by_human: true` + `verified_date: "YYYY-MM-DD"`.
- [ ] Pay special attention to commercial web rights on `ukrainian_free_weights` / Demo cuts (`Otoiwo Grotesk`, `Epoch YP Demo`, `Vernyhora Demo`) and `Zakon Text` 2026 public beta.
- [ ] All `U+02BC` (`ʼ`) caveats are recorded honestly in `glyph_check` inside `data/fonts.json` (fonts without `U+02BC` still pass full 33+33 Ukrainian letters and include `’` `U+2019`).

---

## 3. Completed: All 57 Ukrainian Gallery Previews Built (Variant A)

- [x] **20 open-license Ukrainian fonts** (`OFL-1.1`, `CC-BY-4.0`, `CC-BY-SA-4.0`, `CC-BY-ND-4.0` unmodified) published to [`getFrontend/ua-fonts-cdn`](https://github.com/getFrontend/ua-fonts-cdn) and live on jsDelivr (`gallery_cdn`).
- [x] **37 custom-freeware / freemium / demo Ukrainian fonts** rendered as theme-aware vector SVG specimens in `assets/specimens/*.svg` (`static_specimen`, zero font binaries stored in this repo).
- [ ] **Charity candidate (optional note):** `Цибулька` by Anna Maslik (open license via 500 UAH donation — decide whether to add a `charity` license tier).
