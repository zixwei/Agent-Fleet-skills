# References, tags and helper menus

The page has its own system for references: files that guide a generation, and short tags that point at them in the prompt. Use that system. Do not describe a reference in words when the page can attach it, and do not paste image URLs into the prompt.

## Ways to attach a reference

| Way | Where | Notes |
|---|---|---|
| **Upload from computer** | Every Upload / + Add button opens a menu with this option | Needs a file on the user's machine. If your browser tool cannot choose files, ask the user to attach it, then continue |
| **Upload from My Stuff** | Same menu | Opens a picker of the user's saved media. Best choice for a cloud browser agent |
| **Drag and drop** | Drop onto the chatbox | The page sends images, videos and audio to the right slot itself |
| **Reuse a result** | **Edit** (image), **Generate Video from Image**, **Upscale** (video), **Change Angle (3D)** | Moves a feed result into the composer with no download or re-upload |
| **Templates / Prompt Studio** | **More → Templates**. Prompt Studio and Video Prompts are tabs inside it | Applying a template fills the prompt, and sometimes attaches a reference. Check what was added |
| **Effects slider** | Under the chatbox (AI Video) | Picking an effect makes the prompt optional. Pick one only if the user asked for that effect |

After attaching, check that the thumbnail is there and has finished uploading. Then check the counter, e.g. `2/9`, or `12/15s` for clips. If a limit message appears, see `limits-and-troubleshooting.md`.

## `@` tags: naming references in the prompt

In AI Video Reference and Edit, AI Avatar Seedance, and Seed Audio voice, the prompt box understands tags:

- Type `@` and a menu lists the attached references. Pick one, and the page inserts the tag as a chip.
- Tags follow upload order, per kind: `@Image1`, `@Image2`…, `@Video1`…, `@Audio1`…
- Give **every** reference a job in the prompt. A reference the prompt never names will probably be ignored. If its subject isn't in the shot, remove it instead.
- When you remove a reference, the later ones are renumbered. Check the tags in the prompt again afterwards.

Good: `@Image1 is the hero (red jacket). She walks through the market from @Video1 at dusk. Background music: @Audio1.`
Weak: `make a video with these files`.

## `/` menus: inserting helpers into the prompt

Type `/` in the prompt box. Use ↑ ↓ to move, Enter to insert and Esc to close.

| Agent type | `/` opens | Inserts |
|---|---|---|
| AI Image | **Colour palettes** | "use a {name} colour palette (…)" |
| AI Video (not Upscale) | **Camera moves**: orbit, push in, pull out, crane, spiral, pan, tilt, zoom, dolly zoom, tracking, handheld, whip pan, FPV drone, locked camera… | A camera-direction phrase |
| AI Voice, MiniMax | Emotions | Sets one emotion for the whole clip |
| AI Voice, Seed Audio | Voice tags | `[happy]`-style tone, `[stop]` pause, `[sound: …]` sound effect, placed inline |

In Seed Audio, `/` works straight after Chinese text, but not straight after a Latin letter or digit. Type a space first.

## The page's own help

- **Tutorial** (top right) walks through the real controls of the current agent type. It spends no credits.
- Hover hints: most toolbar buttons show a one-line explanation on hover. Read them when a label is unclear.
- `/ai-media-agent/intro` is the public explainer of what the tool can do.
