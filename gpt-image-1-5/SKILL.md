---
name: gpt-image-1-5
description: Generate and edit images with OpenAI GPT Image 1.5 through the OpenAI Images API: text-to-image, edit with reference images, inpainting with a mask, multi-image compositing, and style transfer. Use when the user asks to generate, create, edit, modify, or update an image with GPT Image 1.5.
---

# GPT Image 1.5 - Image Generation and Editing

Generate new images or edit existing ones with OpenAI's GPT Image 1.5 model, through the OpenAI Images API. The model takes text and image input and returns image output, with strong instruction following and text rendering.

## Setup

- You need an OpenAI API key (`OPENAI_API_KEY`). This is a paid API: every call costs money, so confirm the size and quality with the user before a big batch.
- Call the Images API directly (curl or the OpenAI client). No extra service or proxy is needed.

## Generate a new image

- Endpoint: `POST /v1/images/generations`, `model: gpt-image-1.5`.
- Required: a `prompt` describing the image. Write the prompt like a brief: subject, composition, style, lighting, colors, and what to avoid.
- Size: `1024x1024`, `1024x1536`, `1536x1024`, or `auto`. Pick the size from the use: square for avatars and posts, portrait for posters, landscape for banners.
- Quality: `low`, `medium`, `high`, or `auto`. Use `low` for drafts and `high` for final art.
- Background: `transparent` for logos, icons, and cutouts; leave default otherwise.
- Output format: `png`, `webp`, or `jpeg`. Use `png` when transparency matters.
- Save the returned image where the user is working, and report the path and the size used.

## Edit an existing image

- Endpoint: `POST /v1/images/edits`, `model: gpt-image-1.5`, with the input image and a `prompt` describing the change.
- Do not read the image file first: pass it directly as the input image.
- Describe only the change ("change the background to a beach at sunset"), not the whole image. The model keeps everything else.
- Multi-image compositing: pass several input images and describe how to combine them ("put the product from image 1 on the table in image 2").
- Style transfer: pass a reference image and ask for the same style on a new subject.

## Inpainting with a mask

- Pass the input image plus a mask image (white = repaint this area, black = keep).
- The prompt describes only what goes inside the masked area ("a red coffee mug on the table").
- Keep the masked area tight: a smaller mask means fewer unwanted changes elsewhere.
- After each edit, inspect the result before the next edit. Fix one thing per call instead of stacking many changes into one prompt.

## Prompt tips

- Be concrete: name the subject, the action, the setting, and the style in one sentence each.
- For text inside the image, put the exact words in quotes and keep them short: long text renders badly.
- For consistent characters or products across images, reuse the same reference image in every call and say "keep the same character/product as the reference".
- If the result is wrong, change one thing in the prompt and retry. Do not rewrite the whole prompt each time.

## Cost control

- Draft at `low` quality and small size, then re-run the final pick at `high` quality.
- Batch variants in one session only when the user asked for options; otherwise generate one, show it, and ask before more.

## Source

- Method: OpenAI Images API with `gpt-image-1.5` (text-to-image, edit, inpainting, multi-image compositing). The X post that surfaced it named `github.com/Yihui-Li/gpt-image-1-5-skill`, which does not resolve (404, verified 2026-12-03); the method here follows the public OpenAI Images API behavior and equivalent public GPT Image 1.5 skills.
