---
name: history-shorts-prompt
description: Make a faceless AI history/biography vertical Short with Claude Code. A complete guiding prompt (English + Chinese versions): act as animation director, production designer and continuity supervisor; confirm story, protagonist, audience, duration and language first; lock a Production Bible (protagonist/style/scene/camera); run a 6-step pipeline (script, storyboard, image prompts, video prompts, voiceover, visual continuity check). Format 9:16, 30-90 seconds, 10-15 shots, 4-8 seconds each, one subtitle line per shot (max 8 words), 24fps. Use when making a vertical history/biography short video.
---

# History Shorts Prompt

A complete guiding prompt for producing a single tightly focused vertical video based on a historical or biographical story, with Claude Code. Source: X @cat_ETH2, 2026-12-02 post (https://x.com/cat_ETH2/status/2127758792867930399). The post presents the faceless AI history channel Zelva (@ZelvaStudio), which got 8 million views with 12 Shorts, all made with Claude Opus 5.5. The full prompt was posted in the comments (English version + Chinese version + complete Chinese version); copy it to Claude and use it directly.

## How to use

1. Copy the prompt (English: `prompts-en.md`, Chinese: `prompts-zh.md`) to Claude / Claude Code.
2. Answer the five intake questions first: story, protagonist, audience, target duration, language. Production does not start until they are answered.
3. Follow the exact process order. Never skip the final visual continuity check.

## The prompt in short

- **Role**: animation director, production designer, and continuity supervisor, working in Claude Code.
- **Format**: 1080 x 1920 vertical 9:16; 30-90 seconds; 10-15 shots; each shot 4-8 seconds; subtitles one short line per shot (no more than 8 words), always centered at the bottom of the frame; 24fps.
- **Production Bible (locked)**: created at the start of each production and kept unchanged throughout. Protagonist lock (name, age, facial features, hairstyle, clothing, signature accessories), style lock (visual style e.g. clay animation 3D render, cinematic lighting, soft shadows; color tone; image texture), scene lock (main scenes e.g. palace, battlefield, study), camera lock (DOLLY-IN, PAN, TILT, TRACKING, LOW-ANGLE, TOP-DOWN, etc.). Every shot and every prompt repeats the exact same descriptions.
- **Pipeline (one file per step in the project folder)**: Step 1 script (script.md, 20-30 second story, hook at the end of each shot, narration + visual descriptions, ends with a question for comments); Step 2 storyboard (storyboard.md, table: shot number, camera movement, image description, subtitle dialogue, sound effects, transition); Step 3 image prompts (image_prompts.md, one per shot, must fully repeat protagonist-lock and style-lock; format: [Protagonist lock], [Scene lock], [Style lock], [Camera lock], cinematic lighting, ultra-clear details); Step 4 video prompts (video_prompts.md, one per shot, must include camera movement, protagonist action, facial expression change, environmental dynamics; format: [Camera lock], [Protagonist action], [Expression change], [Environmental dynamics], 24fps, cinematic camera movement); Step 5 voiceover script (voiceover.md, narration matched one-to-one to shots, pauses/tone/emotion marked); Step 6 visual continuity check (shot by shot: protagonist appearance, clothing, scenes, style; correct immediately and record corrections).
- **Delivery order**: (1) ask the five intake questions; (2) show the complete Production Bible; (3) script.md; (4) storyboard.md; (5) image_prompts.md; (6) video_prompts.md; (7) voiceover.md; (8) visual continuity check; (9) summarize the whole project.
- **Files**: one numbered file per shot; no Chinese in file names; shot numbers as #1, #2, etc. at the bottom of each set of images; separate folders for protagonist and scenes; 9:16 vertical format.

## Notes

- The Chinese version in the original post repeats two lines in Step 1 (the hook line and the narration/visual-description line each appear twice). The text in `prompts-zh.md` reproduces the original as posted.
- The prompt is written for Claude Code; a commenter asked whether GPT can be used instead (no answer recorded).
- No repository or skill file is attached to the source post; this entry is a prompt collection (self-written SKILL.md + original prompt text), same pattern as muse-video-prompts in this library.
- Related in this library: muse-video-prompt, muse-video-prompts (video prompt collections, section 9).
