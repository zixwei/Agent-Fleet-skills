---
name: qwen21-nsfw-pose-skill
description: "NSFW (18+ only): local adult image generation with ComfyUI and Qwen-Image 2.1, with pose control from text, existing images, 3D-mannequin renders, or a 136-pose library. Use only for adult subjects with consent, on local hardware."
---

# Qwen21 NSFW Pose Skill - Local Adult Image Generation with Pose Control

Local adult (18+) image generation built on ComfyUI plus Qwen-Image 2.1. It packages a reproducible recipe (fixed sampler, settings, seed, and a structured prompt format) together with adult LoRAs and pose control. Everything runs locally; a capable GPU is required.

## Adults-only rules

- Adults only, 18+. No minors, no sexualized minors, no exceptions.
- Only fictional adult characters, or real adults with their consent. Never generate a real person without consent, and never use a real person's likeness.
- Keep generations private unless everyone depicted consented to sharing.
- If a request breaks these rules, refuse it and say why in one line. Do not work around the refusal.

## Setup

- Install ComfyUI and the Qwen-Image 2.1 int8 model (about 16 GB). Check the environment first with the read-only `scripts/doctor.py` self-check.
- Adult LoRAs and pose-control assets come from the skill's own directories; third-party sample images, pose libraries, models, and LoRAs keep their own licenses.

## Four routes

- Text-to-image: write a structured prompt (subject, pose, setting, style, LoRA) and generate with the fixed sampler, settings, and seed from the recipe.
- Edit an existing character image: keep the character and change only the pose, using the same recipe.
- Script-based pose transfer: render a pose from a 3D mannequin, then transfer that pose onto the character.
- Exact pose selection: pick a pose from the 136-pose VNCCS PoseStudio 3D library, or browse the 288-group online pose reference atlas and the 12-library character-reference directory for the right reference.

## Workflow

- Pick the route first, then the pose, then the prompt. Do not start generating before the pose is fixed.
- Use the fixed sampler, settings, and seed so results are reproducible. Change one variable at a time when iterating.
- Check the pose against the reference before upscaling or detailing: a wrong pose is cheaper to fix early.
- Keep the prompt structured: subject first, then pose, then setting, then style, then LoRA. Do not mix them into one long sentence.

## Source

- Upstream: `github.com/Arekejoker/qwen21-nsfw-pose-skill`, `SKILL.md` at repo root (Apache License 2.0, 5,027 stars, created 2026-10-13), surfaced by X @shenxiankk 2026-12-03. NSFW content: flagged as adult-only in this report and in the skill itself; included per the user's correction to push everything unless it duplicates by meaning. No equivalent in the public skills library (verified 2026-12-03: no qwen21 or nsfw-pose entry; the library's `ai-photo-poses` covers SFW portrait poses and `nsfw-ai-spicyapi` covers adult generation through a paid API, both different methods).
