# Recipes

Every recipe assumes you have already completed steps 1–3 of the main loop in SKILL.md: the page is open, the user is signed in, and **AI Agent Mode is off**. Every recipe ends the same way: read the cost chip, get the user's yes, click Send (`[data-tour="generate"]`), wait, and report.

When the user doesn't name a workflow, use this table to pick one, then suggest it in one sentence:

| The user wants… | Agent type → workflow |
|---|---|
| A picture from a description | AI Image → Standard |
| To change an existing picture ("make the sky purple", "put this product on a beach") | AI Image → Standard with the picture uploaded |
| Brush-level edits, layers or annotations on a picture | AI Image → Interactive Edit |
| A video from a description only | AI Video → Standard |
| A video featuring a specific person, product or style from images or clips | AI Video → Reference |
| A video that starts on one image and ends on another | AI Video → Start / End |
| A character in an image to copy the movement in a video | AI Video → Motion |
| To change something in an existing video clip | AI Video → Edit |
| A sharper or larger version of a video | AI Video → Upscale |
| A portrait that talks or lip-syncs to audio | AI Avatar |
| Spoken audio from text | AI Voice → Speech |
| A new voice track for a video | AI Voice → Video audio |
| Vocals, music and effects split apart | AI Voice → Stems |
| A video's speech translated into another language | AI Voice → Translate |
| A short drama, a multi-scene story, or several clips that must match | Plan first, then do **`ai-drama-and-characters.md`** (AI Image assets → AI Video Reference clips) |
| A consistent AI character or influencer (design set, then scenes) | **`ai-drama-and-characters.md`** §6 (anchor → views → voice), then Reference clips |

---

## AI Image

### Standard (text to image, or edit with a reference)
1. Agent type **AI Image** → tab **Standard**.
2. Optional reference: click **Upload** (`[data-tour="upload"]`), then **Upload from computer** or **Upload from My Stuff**. The counter on the button shows used / allowed, e.g. `1/8`. With an image attached, the prompt **edits** that image.
3. Click **Model & Settings** (`[data-tour="model"]`). In the dialog choose **AI Model**, **Aspect Ratio**, **Image Count** and **Resolution**, then click **Apply Settings**.
4. Type the prompt. If the user wants a palette, type `/` and pick from **Colour palettes**.
5. Optional: under **More** you'll find **Photography Studio** (camera body, lens, focal length), **3D Angle** (choose a viewpoint for an uploaded image), **Templates**, **Pose Studio** and **Saved prompts**. Open one only if the request needs it.
6. Cost → approval → Send. Images take about 15–60 s.

### Interactive Edit
1. AI Image → tab **Interactive Edit**. It needs sign-in.
2. A canvas opens with its own toolbar for layers, brush, annotations and **Save project** / **Projects**. Follow its on-screen labels. Saving a project is free; generating is not, so the approval rule still applies.

---

## AI Video

Open the video model button (`[data-tour="video-model"]`) in every workflow to check the **model, duration, aspect ratio, resolution and audio**. The settings dialog has the same workflow tabs: Video Generation / Start & End / Motion Control / Reference / Edit Video / Upscale.

### Standard (text to video)
1. AI Video → tab **Standard**.
2. Video model button → choose the model, **Duration**, **Aspect Ratio**, **Resolution**, audio on or off, and **Number of Videos** → close.
3. Write the prompt. `/` opens **Camera moves** (orbit, push in, crane, FPV drone…), which inserts a camera phrase.
4. Optional start image: the **Start frame** chip.
5. Cost → approval → Send. Video takes about 1–5 min.

### Reference (images, clips or audio drive the video)
1. AI Video → tab **Reference**.
2. Add references in the **Reference images**, **Reference Videos** and **Reference Audio** rows with **+ Add image / + Add video / + Add audio**, or via **Reference settings**. Each row shows its own count and seconds used, e.g. `12/15s`.
3. In the prompt, type `@` and pick the tags, so each reference has a role: "@Image1 is the main character; she walks through the street from @Video1; use @Audio1 as background music".
4. Video model button → check model, duration, ratio and resolution. Limits depend on the model (see `limits-and-troubleshooting.md`).
5. Cost → approval → Send.

### Start / End (first and last frame)
1. AI Video → tab **Start / End**.
2. Click **Start frame**, choose the first image, then **End frame**, choose the last image. Remove any other chat uploads first, because the page refuses frames while chat references are attached.
3. Prompt: describe what happens between the two frames.
4. Settings → cost → approval → Send.

### Motion (copy movement from a video)
1. AI Video → tab **Motion**.
2. Video model button → **Motion Control** tab. Add the **Reference Image** (the character) and the reference video (the movement). Pick **Character Orientation**: **Follow Image** (pose from the image, up to 10 s) or **Follow Video** (motion from the video, up to 30 s). Then pick **Generation Mode** (STANDARD / PRO).
3. Prompt: describe the scene. Cost → approval → Send.

### Edit (change an existing clip)
1. AI Video → tab **Edit**.
2. The composer shows a **Source video** section and a **References** section. Add the clip to Source video. Add reference images only if the edit needs them, for example "replace the jacket with @Image1".
3. Pick an edit preset; it writes the instruction for you. The prompt box stays hidden until you reveal it. Reveal it only to write a custom instruction.
4. Video model button → check the edit model. Each model accepts a different clip length (see limits).
5. Cost → approval → Send. When it finishes, the page may go to the video-edit result view.

### Upscale
1. AI Video → tab **Upscale**, or click **Upscale** on a video result.
2. **Upload clip (up to 60s)** if no clip is attached yet. No prompt is needed.
3. Choose the output resolution pill: **720p / 1080p / 2K / 4K**. Upscale is charged per second of source, so the chip only shows a cost after a clip is attached.
4. Cost → approval → Send.

---

## AI Avatar
1. Agent type **AI Avatar**.
2. **Char img** (`[data-tour="avatar-upload"]`): the portrait to animate. It changes to **Char ✓** when set.
3. **Audio**: the voice clip to lip-sync to, if the engine needs one.
4. **Avatar setup** (`[data-tour="avatar-settings"]`): choose the engine:
   - **OmniHuman**: a talking avatar from image + audio. Inside, you can also make a voice from a typed script.
   - **Kling**: image plus a reference video. Write the scene description in the chatbox.
   - **Seedance**: builds a video around character images, references and an audio track. To clone a voice, attach an audio reference and write "clone the @Audio1 voice" in the prompt.

   Set the resolution, duration and count, then close.
5. Cost → approval → Send. **Avatar Studio** opens the full avatar tool, which is a different page, so ask first.

---

## AI Voice
1. Agent type **AI Voice**. The prompt box becomes the **script**, up to 10,000 characters.
2. If pill tabs appear, pick the workflow. Without tabs, Speech with MiniMax is the only option.

### Speech
- Engine **MiniMax Speech**: open **Voice settings** (`[data-tour="voice-settings"]`) to pick the voice, language, speed, pitch and emotion. `/` in the script picks one emotion for the whole clip.
- Engine **Seed Audio 1.5**: optional language, gender and age selects above the script. A **Speed / Volume / Pitch** popover replaces Voice settings. In the script, `/` inserts inline tags: a tone such as `[happy]`, a pause `[stop]`, or a sound effect `[sound: …]`. If reference voices are attached, `@` inserts `@Audio1`…
- Seed Audio also has a single-speaker / multi-character dialogue switch. Dialogue mode gives a line editor with up to 6 characters and 40 lines. There is also a background music and effects field.

### Video audio (dub a video)
1. Tab **Video audio**. **Add the video to voice** (MP4/MOV, within the length shown).
2. Optional **Add reference voices**.
3. Write every spoken line in order. Use `/` for tone and pauses and `@` to choose a reference voice.
4. The cost is shown per second of video. Approval → Send. The result is audio plus a dubbed MP4.

### Stems (separate audio)
1. Tab **Stems**. **Add audio or a video**. For a video, its audio is extracted automatically.
2. Prompt is optional. Leave it empty to split vocals, sound effects and background music.
3. Cost (per second of audio) → approval → Send. Each stem arrives as its own feed item.

### Translate (translate a video's speech)
1. Tab **Translate**. Add the video. The source speech must be **Chinese or English**.
2. Choose **Translate into** (about 30 languages).
3. Cost (per second) → approval → Send. The result is translated audio plus video.

---

## After the result
- **Describe** what was made, the model (shown beside More info) and where it is saved (My Stuff, automatically).
- **Changes:** **Edit Prompt** or **Regenerate** restores the inputs. Adjust, then go through approval again before Send.
- **Video to video:** **Upscale**, **Add filter** (free colour looks), **Edit** (trim).
- **Image to video:** **Generate Video from Image**.
- **Keep a session:** **Save** in the top row saves the whole chat. Use **New chat** only when the user asks.
