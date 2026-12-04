---
name: photo-to-pixel-art
description: Convert any image into retro 8-bit pixel art with palette control, then optionally animate it into a short MP4 or GIF with era-appropriate effects. Use when the user asks for pixel art, a retro game look, or an 8-bit version of a photo or illustration.
---

# Photo to Pixel Art - 8-bit Retro

Turn any image into retro pixel art: shrink it to a small grid, snap every pixel to a limited palette, and keep it readable at tiny sizes. Optionally animate the result into a short clip with era effects.

## When to use

- The user asks for pixel art, an 8-bit version, or a retro game style image.
- A logo, icon, or sprite needs to read clearly at 32x32 pixels or smaller.
- A still image should become a short looping clip (rain, fireflies, snow, embers).

## Convert a photo to pixel art

- Pick the target grid first: 32x32 for icons, 64x64 for small sprites, 128x128 for scenes. Smaller grids read more "8-bit" but lose detail.
- Downscale the image to the grid with nearest-neighbor sampling, so edges stay hard instead of blurry.
- Snap colors to a palette: either a fixed era palette (for example the classic 16-color or 32-color game palettes) or a custom palette the user picks.
- Apply Floyd-Steinberg dithering when the palette is small: it trades a little noise for much smoother gradients, and it keeps faces and skies from banding.
- Check readability at the final size: shrink the result to its real display size and look at it. If the subject is unreadable, raise the grid one step or simplify the palette instead of adding detail.

## Palette control

- Custom palette: let the user name 4-16 colors, or pull them from a reference image or brand palette.
- Keep the palette small on purpose: 8-16 colors is the retro look. More colors drift back toward a normal photo.
- One accent color is enough: a single bright color on a muted palette reads stronger than five bright ones.
- For sprites that sit on varied backgrounds, keep one transparent color in the palette.

## Animate it (optional)

- Start from the finished pixel-art PNG, not from the original photo.
- Pick one era effect and keep it subtle: rain, fireflies, snow, or embers. One effect per clip.
- Export as MP4 for sharing and GIF for chat and posts. Keep clips short (2-4 seconds) and looping.
- If the animation is for a game, export frames or a sprite sheet instead of a video file.

## Tools

- Any image tool that does nearest-neighbor downscaling plus palette quantization works. In Python, Pillow covers the whole flow: `resize` with `NEAREST`, `quantize` with a palette, and `convert` for the final PNG.
- No AI image model is needed: this is a deterministic transform, so the same input always gives the same output.

## Source

- Method: photo to 8-bit pixel art (downscale, palette quantization, Floyd-Steinberg dithering) with optional MP4/GIF animation. The X post that surfaced it named `github.com/mikebolt/pixel-art-skill`, which does not resolve (404, verified 2026-12-03); the method follows the documented photo-to-pixel-art workflow used by equivalent public skills.
