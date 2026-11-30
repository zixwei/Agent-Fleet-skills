# Project workflow: brand kit, asset lockfile, placeholders, gallery, spending

Read this when a project gets more than one or two images: a website, an app, a series with one style.

## Contents

1. Brand kit (`.nano-banana.json`)
2. Asset lockfile (`nano-banana.lock.json`)
3. Placeholders in code
4. Icons and social images
5. Gallery of everything generated
6. Spending ledger and daily limit

## 1. Brand kit (`.nano-banana.json`)

An optional file in the project (usually its root) that keeps every image of the project in one visual identity. `generate.py` looks for it from the current folder upwards, up to the root of the git repository.

```json
{
  "style": "minimalist flat vector illustration, warm earthy tones, clean geometric shapes, soft grain",
  "palette": ["#2f3e46", "#cad2c5", "#e76f51"],
  "rules": [
    "the mascot always wears a green scarf",
    "text is set in a bold rounded sans-serif",
    "backgrounds are a single flat color from the palette"
  ],
  "references": ["brand/mascot.jpg", "brand/style-sample.jpg"],
  "model": "2.1",
  "size": "2K",
  "aspect": "16:9",
  "assets_dir": "public/images"
}
```

| Field | Used by | Meaning |
|---|---|---|
| `style` | you | one or two sentences of visual style; goes into every prompt |
| `palette` | you | HEX colors (or a description); name them in the prompt ("deep slate #2f3e46") |
| `rules` | you | positive consistency rules ("always...", "...is set in..."); Gemini has no negative prompt |
| `references` | you | approved images (mascot, style sample), relative to the kit; pass them with `-i` and name them in the prompt |
| `model`, `size` | script | defaults when the command line does not set them |
| `aspect` | script | default for new images only; edits keep their input's shape |
| `assets_dir` | you | where finished assets go (with `finish.py -o ... --lock`); raw results stay in `.cache/nano-banana` |

- The script itself only takes `model`, `size` and `aspect`, prints `Brand kit: <path>` and records the kit in each sidecar. It never changes the prompt: you write the style, palette and rules into it, so the prompt in the sidecar and the lockfile is exactly what was sent.
- `max_cost`, `daily_limit` and `currency` are refused in a kit (the run stops with the reason). They are personal settings, and a cloned repository must not raise anyone's limits.
- `--no-brand` ignores the kit for one run, for an image that deliberately breaks the style.
- Unknown fields (notes, `$schema`) are allowed and left to you.

**When to offer one.** The user makes a series (several illustrations for a site, a mascot in scenes, a set of icons) and there is no kit yet: after the first image they approve, offer to save its style, palette and the image itself as a reference into `.nano-banana.json`. Write it only after they agree.

## 2. Asset lockfile (`nano-banana.lock.json`)

Raw results in `.cache/nano-banana` are ignored by git, so a finished image in the project loses its sidecar. `finish.py --lock` keeps the record: it writes an entry for each output into `nano-banana.lock.json`, next to the brand kit if there is one, otherwise in the root of the git repository, otherwise in the current folder.

```bash
uv run --script <skill-dir>/scripts/finish.py .cache/nano-banana/20261128-101500-hero-1.jpg \
  --size 1920x1080 --format webp -o public/images/hero.webp --lock
```

```json
{
  "assets": {
    "public/images/hero.webp": {
      "aspect": "16:9",
      "brand": ".nano-banana.json",
      "created": "2026-11-28",
      "finish": {"format": "webp", "keep": "center", "quality": 82, "size": "1920x1080"},
      "inputs": ["brand/mascot.jpg"],
      "interaction_id": "v1_...",
      "model": "2.1",
      "prompt": "A flat vector hero illustration of ...",
      "sha256": "...",
      "size": "2K",
      "source": "20261128-101500-hero-1.jpg",
      "source_cost_usd": 0.0512
    }
  },
  "version": 1
}
```

- Keys are paths relative to the lockfile's folder. Input and brand paths are made relative to the project too; a file outside it is recorded by name only. No absolute paths from anyone's disk end up in the repository.
- `source_cost_usd` is the cost of generating the source image; files finished from one source (an icon set) repeat it.
- `sha256` shows whether somebody edited the file by hand since.
- Recording the same output again replaces its entry; other entries stay. Without a sidecar next to the input only the finishing steps are recorded (with a warning).
- **Regenerating after a rebrand:** read the entries, update the brand kit, and rerun each prompt with its model, size and aspect (and the new style). It gives a new image in the same spirit, not the same pixels.

## 3. Placeholders in code

When the user builds a page first and wants the images afterwards, mark the spots in the code. Two forms, both easy to find with a text search:

```html
<img data-nano-banana="A barista pouring latte art, warm morning light" data-aspect="4:3"
     src="" alt="" width="" height="">
```

```jsx
{/* @nano-banana: out=public/images/team.webp aspect=16:9 size=2K | The team around a workshop table, soft daylight */}
```

Steps:

1. Search the project for `data-nano-banana` and `@nano-banana:`.
2. Show one table: file and line, target path, aspect ratio, size, the prompt you will send (with the brand kit's style), and the estimated price per image from `generate.py --estimate`. Add the total.
3. Wait for one go-ahead for the whole table (the cost rules still apply: a single run above `--max-cost` or the daily limit needs its own agreement).
4. Generate each image, look at it, and redo the ones that miss.
5. Finish each one to its target with `finish.py ... -o <target> --lock`.
6. Replace the placeholder in the code: `src`, `width` and `height` of the finished file, and a real `alt` text. Remove the marker.

## 4. Icons and social images

- `finish.py master.jpg --preset icons -o public/` writes `favicon.ico` (16, 32 and 48 px), `apple-touch-icon.png` (180 px), `icon-192.png` and `icon-512.png`, and prints the `<link>` tags and the manifest `icons` entry. A non-square master is center-cropped; a master under 512 px is scaled up (with a warning), so generate it with `-a 1:1` at 1K or more. iOS paints transparency black, so `apple-touch-icon.png` gets `--background` (default white). Combine with `--transparent` for a logo on a flat background.
- `finish.py hero.jpg --preset og` writes a 1200 x 630 WebP (or `--format png`). Generate it with `-a 16:9 -s 2K`; keep text away from the edges, as some apps crop the image further.

## 5. Gallery of everything generated

```bash
uv run --script <skill-dir>/scripts/gallery.py [.cache/nano-banana] [--open]
```

Writes `index.html` into the folder (git ignores it there): one file with inline CSS and JavaScript and no outside requests. It shows the images newest first with prompt, model, size, cost, duration and pixel size, filters by text, model and size, links each follow-up to the image it continued, lists batch jobs that are not collected yet, and copies the prompt or a command that repeats the run. Offer it when the user loses track of many variants.

## 6. Spending ledger and daily limit

Every billed call is appended to a per-user ledger outside all projects: `%LOCALAPPDATA%\nano-banana\ledger.jsonl` on Windows, `$XDG_STATE_HOME/nano-banana/ledger.jsonl` or `~/.local/state/nano-banana/ledger.jsonl` elsewhere (`NANO_BANANA_STATE_DIR` overrides). One line per call: time, model, size, images, batch, search, the real cost in USD, and the project folder.

- After each run (and with `--estimate`) the script prints `Spent with nano-banana: today ..., this month ...` and the number of search-grounded calls this month (5,000 are free per month). It only sees calls made through this script; other use of the same API key is not in it.
- A failed call that may have been billed (server error, timeout, interrupted) is counted at its estimate and marked uncertain, so the daily limit errs on the safe side. A rejected request (4xx) is not counted.
- A batch job is counted at its estimate when submitted and at its real cost when collected; it is never counted twice.
- `--daily-limit 2` (or `NANO_BANANA_DAILY_LIMIT`, or `"daily_limit": 2` in `~/.config/nano-banana/config.json`) stops a run before the API call when today's spending plus the estimate would go above it. Like `--max-cost`: tell the user and raise it only after they agree.
