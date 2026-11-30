---
name: persian-video
description: Edit Persian (Farsi) videos with HyperFrames - a channel brand built once by interview, right-to-left text that joins, captions synced to the voice with the right spelling, no diacritics on screen, and every note from the owner saved as a dated rule. Use for any Persian video, explainer, Short, caption or title made with HyperFrames, in Antigravity, Claude Code, Codex or any agent that reads skills.
---

# Persian video with HyperFrames

This skill sits on top of the official HyperFrames skill. HyperFrames turns HTML into video: every title,
caption, zoom and sound is code with an exact time, rendered frame by frame into an mp4 on this computer.
This skill adds what a Persian channel needs and what generic video skills get wrong.

## 0. Before anything: is the ground ready?

Check, do not assume. Run these and read the answers:

```
node --version        # 22 or newer
ffmpeg -version       # any recent build
npx hyperframes --version
```

- If Node.js or FFmpeg is missing, **stop and tell the owner to install them by hand** (nodejs.org, ffmpeg.org or
  `winget install Gyan.FFmpeg`). Installing system software through the agent burns the free quota of agents such as
  Antigravity on work a 2-minute manual install does.
- If the official HyperFrames skill is not installed: `npx skills add heygen-com/hyperframes`. Read its `hyperframes`
  skill and follow its routing for composition rules. Where it and this skill differ on Persian text, this skill wins.

## 1. The brand comes first, once

Look for `brand.md` in the project (or its parent folder).

- **Missing:** do not edit yet. Run the interview in `references/brand-interview.md`: short rounds of choices, each with
  a recommended answer, written to `brand.md` from `templates/brand.md`. If the owner has a channel, ask for 2-3 of their
  videos and match them; if not, ask for 2-3 videos from channels whose style they like.
- **Present:** read it in full before every job. It overrides any default in any skill.

Also read `RULES.md` if it exists (section 5). Those rules are the owner's own notes and override everything.

## 2. Inputs of an edit

The owner puts files in the project, usually:

| File | What |
|---|---|
| `voice.*` | the narration (their voice or a voice take) |
| `script.txt` | the text that was read, with the right spelling |
| `assets/` | pictures, clips, logos, music they chose |

No word timings? Transcribe the voice with word timestamps (local Whisper, `--language fa`, never auto-detect: it takes
Persian for Arabic or Urdu). **Transcription spelling is not trusted.** Take the timing from the transcript and the
spelling from `script.txt`; see `references/captions.md`.

If something needed is unclear (length, frame size, where it will be posted), **ask; never guess**. One round of
questions saves a round of re-edits. If told not to ask, decide, and list every decision at the end.

## 3. Persian text: the non-negotiables

Full detail and the reasons: `references/persian-text.md`. In short:

1. Every Persian element: `lang="fa" dir="rtl"`.
2. The font file is **inside the project** with an `@font-face` rule (`fonts/Vazirmatn-Variable.woff2` ships with this
   skill). A font the renderer cannot load is silently replaced by another, so the video's look changes from one computer to the next.
3. `letter-spacing: 0` on Persian. Any spacing breaks the joins.
4. **No diacritics on screen** (fatha, kasra, damma, tanvin, sukun, shadda, the small hamza of «ـهٔ»): strip them,
   even if the script has them. `scripts/check-persian.mjs` finds any left.
5. Half-space (ZWNJ, U+200C) kept: «ربات‌ها», «می‌گیرن».
6. Numbers in Persian digits (۰-۹) on screen, except product names and versions (Gemini 4, v1.4).
7. English product names stay English and isolated: wrap them in `<bdi>` so «Claude Code» does not flip the line.

## 4. Build, check, render

- Plan the screens against the words first (one idea per screen, each landing on the word that names it), then build.
- `npx hyperframes check` must pass. Then `node <this skill>/scripts/check-persian.mjs <project>`.
- Render to `out/` and look at a frame from every screen yourself: letters joined, reading right to left, nothing off
  the frame, nothing under the captions.
- **Never leave a preview or studio server running.** If you started one, stop it (`npx hyperframes preview --stop`).
- Music is the owner's choice: use a track from `assets/`. If there is none, say so; do not sign up anywhere to get one.
- Loudness: a voice file is often too quiet for YouTube. Measure it (`ffmpeg -af loudnorm=print_format=summary`) and bring the
  finished video to about −14 LUFS; keep music 16–20 dB under the voice. Never overwrite the owner's original voice file.
- Pictures in `assets/` (illustrations, photos, clips) are the scenes: use them in story order, frame them in the brand's
  style, and move them slowly (push-in, pan). Do not draw a character in code when a picture of it exists.
- 9:16 Shorts: 1080×1920, captions above the bottom 20 %, nothing important in the right edge where the app's buttons sit.
- Report: the file, its length, every decision made without asking, and what you could not judge (you see frames,
  not motion, and you cannot hear).

## 5. Notes become rules

The first cut is almost never the final one. Ask for notes **against a time** («۰:۱۴ متن کوچیکه»), not general
feelings. Then:

1. Fix only what the note names; change nothing else. Because everything is code, only those shots change.
2. Save each note as a dated rule in `RULES.md` (template `templates/RULES.md`, format in `references/notes-to-rules.md`),
   so the same mistake is never made twice, in this video or the next.

## Examples

`examples/shahnameh/` is a real, tested job: a 30-second Shahnameh story (Rostam and Sohrab) with its brand file, script and the
exact one-shot prompt. Antigravity and Claude Code both turned it into a correct Persian video in about 15–20 minutes.
`examples/dark-tech-brand.md` is a second brand file, for a dark tech channel.
