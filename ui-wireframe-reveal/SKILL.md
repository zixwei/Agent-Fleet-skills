---
name: ui-wireframe-reveal
description: Render an 8-second UI reveal clip purely in code, no Blender and no AI video credits: a wireframe draws itself, rises as glass, and lands as the finished UI, rendered frame by frame in headless Chrome at 1920x1080 and 60 fps. Use when the user wants a product UI reveal video made from a Figma frame or a screenshot.
---

# UI Wireframe Reveal - Code-Rendered UI Clip

Make an 8-second UI reveal clip without Blender and without AI video generation: rebuild the UI as an HTML page, then render it frame by frame in headless Chrome. The output is a 1920x1080, 60 fps MP4.

## The clip

- 0-3 s: the wireframe draws itself, shot at a tipped-back camera angle.
- 3-5 s: key pieces rise out of the drawing as dense glass and land in place.
- 5-8 s: the finished UI holds with live motion (loader, progress fill).
- The page is a pure function of time, so renders are deterministic: same input, same frames.

## Input

- A Figma frame link: `scripts/figma-export.js` plus `scripts/figma_to_page.py` deterministically rebuild the UI as an HTML page.
- Or a screenshot or image: rebuild the UI by hand in `screen.html` and `screen.css`.
- Either way, the finished page is the single source of truth for the render.

## Render

- Needs Node 18+, python3, ffmpeg, and a headless Chromium shell.
- Render frame by frame from the HTML page in headless Chrome, then encode to MP4 with ffmpeg.
- Render takes about 7 minutes at 12 parallel jobs in software.
- Tune live with the DialKit dial panel (`dials/server.mjs`, localhost:4748): camera angle, motion, blur, ground, wireframe, and glass settings.

## Install

- `npx skills add willdphan/willphan-skills`, or copy `skills/ui-wireframe-reveal/` into the agent's skills folder.

## Notes

- This is a UI reveal clip, not a 3D product film: the "metal" is the thin metal frame the finished UI lies in, and the "3D" is a tipped-back camera angle on a flat HTML page. Do not promise a C4D-style product film.
- No AI video credits are spent: the whole clip is HTML plus headless Chrome plus ffmpeg.

## Source

- Upstream: `github.com/willdphan/willphan-skills`, skill `skills/ui-wireframe-reveal/SKILL.md` (MIT, 17 stars, created 2026-12-03), surfaced by X @Leviwoyun 2026-12-03. No equivalent in the public skills library (verified 2026-12-03: no willdphan or ui-wireframe-reveal entry).
