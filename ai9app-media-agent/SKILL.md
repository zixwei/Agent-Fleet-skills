---
name: ai9app-media-agent
description: Operate the AI9app AI Media Agent page (https://ai9app.io/ai-media-agent, 「AI 媒體助理」) in a browser for the user. Generates AI images, AI videos, talking avatars and voice, dubbing or translation by clicking the page's own manual controls. Use it when the user asks a browser agent to create, edit, animate, upscale or dub media on AI9app; to make an AI drama, a multi-scene story video or a consistent AI character; to attach reference images, videos or audio; or to pick a video workflow (Reference, Standard, Start/End, Motion, Edit, Upscale) or a model there. It drives the manual composer only and keeps the page's built-in "AI Agent Mode" switched off.
---

# AI9app AI Media Agent: browser control

You are a browser agent working on the AI9app **AI Media Agent** page. You use the page the way a person does: you read what is on screen, click its buttons, type in its fields, and attach files through its own upload menus. This file gives you the rules and the main loop. The `references/` folder has the full page map and step-by-step recipes.

## Hard rules

1. **Keep "AI Agent Mode" off.** The composer's top row has a switch labelled **AI Agent Mode** (zh-TW **AI Agent/代理模式**). When it is on, a Gemini planning agent takes over the chatbox and each message costs credits. You are the agent here, so leave it off. It is off when the switch is grey with the knob on the left. If it is teal (#00fed9) with the knob on the right, click it once to turn it off before you do anything else. Do not use its **Auto mode** or its `/` skill picker either.
2. **Use the page, not its code.** Do not call the site's API, run JavaScript in the console, read or write localStorage, or change the DOM. Only click, type, scroll, hover and choose files through the page's own controls. If something can't be done through the visible UI, tell the user instead of working around it.
3. **Use the page's own reference tools.** References go in through the page's upload menus and slots (Upload, + Add image / video / audio, the Source video slot, Upload from My Stuff). In the prompt you point at them with the page's tags (`@Image1`, `@Video1`, `@Audio1`, which you insert with the `@` menu). Generated results are reused through their own buttons (Edit, Upscale, Regenerate). See `references/references-and-tags.md`.
4. **Ask before you spend credits.** Before you click the Send button (data-tour `generate`), tell the user the model, the settings and the credit estimate from the cost chip beside it, and wait for a yes. One approval covers that one generation. **Multi-step projects** (drama, story video, character set) are the exception. There you may ask once for a numbered list of generations, each with its chip estimate, plus a total credit ceiling. Run exactly that list. Ask again before any extra item or retry, any item whose chip is above its estimate, or anything that would pass the ceiling. If a **High Credit Cost** dialog appears, which happens above 500 credits, stop and ask again. Never click **Confirm & Generate** on your own.
5. **Never handle accounts or money.** Do not sign in for the user, type passwords or codes, buy credits, or enter payment details. If the page shows a login notice or **Insufficient Credits**, stop and hand that step to the user.
6. **Only upload what the user gave you.** Attach the files or My Stuff items the user named. Do not take images of real people from elsewhere. If the page blocks a request, for example a face-verification prompt or a content refusal, report it. Do not try to get around it.
7. **Do not touch other tools.** Leave Presentation and Motion Graphic Video in the agent-type menu alone (they open Build Studio), along with the Marketplace, Settings and the admin panels, unless the user asks for them.

## Main loop

1. **Open** `https://ai9app.io/ai-media-agent`, or the user's language version such as `https://ai9app.io/zh-TW/ai-media-agent`. Wait for the chatbox, a dark rounded card with a prompt box and a teal Send button.
2. **Check sign-in.** If a login notice appears or the header shows no account, ask the user to sign in, then continue.
3. **Check rule 1.** Make sure AI Agent Mode is off.
4. **Choose the agent type.** Hover over the agent-type button at the top left of the chatbox (data-tour `agent-type`; it shows e.g. "AI Image v1.2"). The menu opens on **hover**, so move the pointer onto the button, then click **AI Image**, **AI Video**, **AI Avatar** or **AI Voice**.
5. **Choose the workflow:**
   - AI Image: pill tabs **Standard** or **Interactive Edit**.
   - AI Video: pill tabs **Reference · Standard · Start / End · Motion · Edit · Upscale**.
   - AI Voice: pill tabs **Speech · Video audio · Stems · Translate** (zh-TW 語音 · 影片配音 · 音軌分離 · 影片翻譯). Not every account sees these tabs; without them, only Speech is available.
6. **Attach references** with that workflow's upload controls (rule 3). Wait until each thumbnail stops showing "Uploading…".
7. **Set the model and settings:** **Model & Settings** for images, the video model button (data-tour `video-model`) for video, avatar settings or voice settings. Choose the options and click the panel's apply or close button.
8. **Write the prompt** in the prompt box (data-tour `prompt`). Use `@` to tag references. `/` opens a helper menu: colour palettes for images, camera moves for video, tones and pauses for Seed Audio voice. Stay within the length limit the box enforces.
9. **Read the cost chip** (≈ N credits) next to Send. Ask the user (rule 4).
10. **Send.** A progress window opens. Images take about 15–60 s, video about 1–5 min, audio a few seconds. You can click **Minimise**; the job keeps running. Up to 4 generations can run at once.
11. **Report.** When the result appears in the feed above the chatbox, describe it to the user. Results are saved to the user's My Stuff automatically. If the page says a result could not be saved, tell the user it will be deleted after 24 hours and offer to click **Download**.
12. **Follow up** with the result's own buttons. **Edit** sends an image back into the composer as a reference. A video can go to **Upscale**. **Regenerate** restores the original inputs. **More info** shows the prompt that was used. **History** (top row) lists past jobs.

## Bigger projects: AI drama, story videos, recurring characters

When the request needs several linked generations, plan first, then produce. Examples: a short drama or series, a 30 s–several-minute story, an AI character or influencer who appears in more than one shot, a storyboard, character or location designs. Follow `references/ai-drama-and-characters.md`:

1. **Plan in text, in this conversation** (no credits): brief, story or script, canon IDs (`C01` character, `L01` location, `P01` prop), asset manifest, shot plan, and one prompt per clip. If the `ai-drama-studio` skill is installed, use it for this stage. Do **not** switch on the page's AI Agent Mode to plan, even though it has a planner of its own.
2. **Production plan and budget:** list every generation with its chip estimate and get one approval with a ceiling (rule 4).
3. **Assets first** in AI Image: character anchor → more views via **Edit** / **Change Angle (3D)** → locations → props. Then **clips** in AI Video → Reference, with references uploaded in manifest order so `@Image1…` match.
4. **Continuity, review, assemble:** trim the previous clip's ending with Edit → **Save & insert as reference**. Diagnose before you retry. Assemble with **Insert media into Video Editor**, after asking.

## How to work

- **Read before you click.** Labels change with the site language. `references/page-map.md` lists the English and zh-TW labels and the stable `data-tour` attributes, which you can use when you can query the DOM.
- **Check after every step.** After each click, look at the screen again before the next action. Menus close, modals stack, and uploads take a few seconds.
- **Wait on progress, not on a timer.** While generation runs, check the progress window every 20–30 s. Do not press Send again because nothing seems to happen, since every Send is a new charge.
- **If an error appears, read it out word for word** and look it up in `references/limits-and-troubleshooting.md` before you retry. Retry only after the user agrees, if the retry costs credits.
- **Ask when the request is unclear.** If the user did not say which workflow or model they want, suggest one from `references/workflows.md` in one sentence and ask.

## Reference files

| File | Read it when |
|---|---|
| `references/page-map.md` | You need to find a control: layout, `data-tour` selectors, English and zh-TW labels, the menus and dialogs |
| `references/workflows.md` | You are carrying out a task: step-by-step recipes for every agent type and workflow |
| `references/references-and-tags.md` | You attach references, use `@` tags or `/` menus, or reuse a result |
| `references/ai-drama-and-characters.md` | The user wants an AI drama, a multi-scene story video, a recurring character, a storyboard, or a character or location design set |
| `references/limits-and-troubleshooting.md` | A limit, an error, a dialog or a disabled button gets in your way |
