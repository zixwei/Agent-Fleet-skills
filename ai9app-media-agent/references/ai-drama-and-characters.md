# AI drama, story videos and recurring characters

Read this when the user wants more than one clip: a short drama or series, a multi-scene story video, a recurring AI character or influencer, a storyboard, or a character or location design set.

The work has two halves:
- **Planning.** You do it in your own conversation with the user, as text. Do **not** turn on the page's AI Agent Mode to plan, even though it has a planner of its own.
- **Production.** You do it on the page with the manual controls, as in `workflows.md`.

If the companion skill **`ai-drama-studio`** is installed, use it for the planning stages: story, script, visual bible, shot plan and Seedance prompts. This file contains the essentials of that method plus everything specific to AI9app.

```
Brief → Story / script → Visual bible + asset manifest → Shot plan + clip prompts
      → PRODUCTION PLAN & BUDGET (user approves)
      → Build assets (AI Image) → Generate clips (AI Video) → Review / revise → Assemble
```

Start at the stage the user asks for. "Write me a drama idea" ends with a plan, so don't generate anything. "Make this scene" with a usable script can go straight to assets and clips. A one-clip fix keeps the approved dialogue, canon and neighbouring clips.

---

## 1. Brief

Settle these points, or state a short working assumption for each one that can be changed later:
- genre, tone and audience
- visual medium (live-action look, anime, 3D…)
- episode count and runtime
- **aspect ratio** (short drama defaults to 9:16)
- prompt language and **spoken language / accent**, which are separate choices
- whether dialogue should be generated speech or added later

For a clip with no stated length, plan **15 s**. That fits every Seedance model on the page; Seedance 2.5 allows up to 30 s.

Keep a small **canon record** with stable IDs: `C01` for a character, `L01` for a location, `P01` for a prop. When the look changes (clothes, injury, night), add a variant such as `C01-v2`. Keep one master copy of each dialogue line and copy it word for word into the clip prompts.

## 2. Story and script (text only, no credits)

- **Story.** Name the protagonist's immediate goal, the need underneath it, the opposing force, what failure costs, and one concrete rule that makes this premise different. Phrase the hook as something that can happen on screen.
  - A standalone short runs: disturbance → escalating response → decisive choice → consequence.
  - For a series, outline the ending first. Build each episode around one choice that changes knowledge, leverage, a relationship or the physical situation. Give a payoff before opening the next question.
- **Episode table** (when useful): `Episode / duration | Opening event | Protagonist's choice | Turn and payoff | Ending / next question`.
- **Script.** Label each scene with ID, location, time, characters and purpose. Write action as observable beats and dialogue word for word, with the speaker named at every change. Mark off-screen speech, voice-over and on-screen text. Time every line at a natural pace for its language. If a line doesn't fit, simplify the action, extend or split the clip, or propose a shorter line.
- **Continuity note** at the end of each scene or episode: who knows what, changed relationships, location and time, who holds the key props, open setups.

## 3. Visual bible and asset manifest

**Design cards.** Write a card only for the assets the scenes need.

| Asset | Record |
|---|---|
| Character | Role, silhouette and height, face features, wardrobe colours and materials, signature accessory, movement, voice or accent, expression range. Keep identity anchors separate from wardrobe and state variants |
| Location | Layout, entrances, fixed landmarks, light sources and their direction, good camera angles, time, weather and damage variants |
| Prop | Owner, why viewers must recognise it, scale, materials, a distinguishing detail, state changes |

Choose one shared look for the project: medium, palette, texture and lighting logic.

**Asset manifest.** It drives the upload order later.

```
ID / variant | source (supplied / AI9app result / My Stuff name) | purpose | status (supplied · pending · generated · optional) | used in clips
C01          | pending                                          | identity: face, hair, coat | pending | EP01-C01..C04
L01          | pending                                          | waiting-room layout + light | pending | EP01-C01..C03
```

## 4. Shot plan and one prompt per clip

- Split each scene into **generation clips** around complete dramatic beats. Each clip lasts at most the model's limit (Seedance 2.5 ≤ 30 s, Seedance 2.0 family ≤ 15 s). Give each shot a clip-local time range from `00:00`.
- For each shot, choose size, camera height, framing, and **one** readable move or a locked frame. Describe what physically changes. Leave room for reactions. Keep screen direction, eyelines, hands and prop state steady across shots.
- Decide how each clip ends and the next begins: a match cut (name the shared pose, prop or composition) or a hard cut.

**Clip handoff format.** The header goes outside the code block; the prompt goes inside it.

**EP01 · C02 · 00:12–00:24**. Settings: Seedance 2.5, 12 s, 9:16, 720p, audio on. Upload order: `@Image1` = C01 courier portrait, `@Image2` = L01 waiting-room master, `@Image3` = P01 brass key.

```text
Late night in a station waiting room. Grounded live-action drama, warm ticket-window light from screen right, blue street wash. The courier stands screen left beside a wooden bench.

Use @Image1 for the courier's face, cropped hair and navy raincoat. Use @Image2 for the bench and ticket-window layout. Use @Image3 for the brass key's size and chipped round bow.

Shot 1. Locked waist-height medium shot. She spots a brass glint between two bench slats, bends, and lifts the key into her right palm.
Shot 2. Close-up, slow push in. She recognises the key, glances at the window and whispers in natural English, "You came back." Lips match the line. Hold on her reaction.
Shot 3. Locked overhead insert. She lowers her open right palm over the bench. End with the key centred, bow pointing screen right.

Sound: fluorescent hum, one scrape of metal on wood, close whispered dialogue. No score. No text or captions.
```

AI9app-specific rules for prompts:
- **Tags are `@Image1`, `@Video1`, `@Audio1`** in every site language. Do not use `@圖片1`. They count in upload order, separately for each kind.
- Give each tag **one** job: identity, location, prop, continuity or composition. Say what to keep from it. Don't let an identity reference dictate layout or lighting.
- Use **ordered shots** ("Shot 1… Shot 2…"). Keep exact seconds in your production notes; the model may place the cuts a little differently.
- Dialogue goes inside the shot where it is heard, with speaker, language or accent, delivery, and whether the lips should sync. Turn audio **on** in the video settings for generated speech.
- If the prompt box stops accepting text, the model's length limit has been reached. Tighten the prose rather than drop the shots.

---

## 5. Production plan and budget: get one approval

Before any credits are spent, show the user a numbered list of every generation:

```
#  | Stage   | What                              | Agent type → workflow       | Model · settings          | Est. credits
1  | Asset   | C01 courier anchor portrait       | AI Image → Standard         | <model> · 3:4 · 1 image   | (from chip)
2  | Asset   | L01 waiting room master           | AI Image → Standard         | <model> · 9:16 · 1 image  | (from chip)
3  | Clip    | EP01-C01 (15 s)                   | AI Video → Reference        | Seedance 2.5 · 720p · 9:16 · audio | (from chip)
…  |         |                                   |                             | Total                     | ≈ N
```

Get the estimates from the page's cost chip, not from memory. Set up a representative item (same model, duration, resolution and references), read the chip, and **don't** click Send. Attaching reference **videos** to Seedance adds a per-second charge, so read the chip with the clips attached. Then ask the user to approve the list and a **total ceiling**.

That approval covers exactly the listed items (see SKILL.md rule 4). Stop and ask again before:
- any item whose chip is above its estimate,
- any extra item or retry,
- anything that would pass the ceiling,
- any High Credit Cost dialog.

Keep a running log in the chat: `# | status (pending · sent · done · failed) | result | credits used`.

## 6. Build the assets (AI Image)

- **Character anchor.** AI Image → Standard, Image Count 1. Prompt: one clear subject, stable proportions, unobstructed face, the wardrobe details from the card, plain background, the project's medium and lighting. Show the user. Once they accept it, it is the canon for `C01`.
- **More views of the same character.** Use the page's references so the identity carries over. Do not re-describe the character from scratch.
  - Click **Edit** on the accepted anchor (it loads as the reference) and prompt "same character, full-body side view, same outfit, plain background". Make front, side and back as **separate single-view images**. A combined sheet can be read as several people in video.
  - Or use **Change Angle (3D)** on the anchor to get new viewpoints.
  - Expressions or variants (`C01-v2`): Edit the anchor with the change.
- **Location master.** AI Image in the project's aspect ratio. Show the doors, windows and landmarks the blocking uses. Ask for an empty set when it should guide geography or light. Derive other angles or relights by **Edit**-ing the master.
- **Prop.** A clean isolated view, plus a scale view when size matters.
- **Character voice (optional, for the same voice in every clip).** AI Voice → Speech → Seed Audio 1.5. Make a short sample in the character's voice. Later, attach it to clips as `@Audio1` and write "C01 speaks in the voice of @Audio1".
- Every result auto-saves to **My Stuff**, so assets can be re-attached in later sessions with **Upload from My Stuff**. In the manifest, update each item's status to *generated* and note its name.

## 7. Generate the clips (AI Video)

1. AI Video → **Reference**. Choose **Seedance 2.5** for final clips (up to 30 s, 30 images). **Seedance 2.0 Fast or Mini** are cheaper for test takes (≤ 15 s, 9 images). Set duration, 9:16 (or the project ratio), resolution, and audio **on**.
2. Attach the references **in the exact manifest upload order**: + Add image → Upload from My Stuff → pick C01, then L01, then P01… Open the `@` menu and check that `@Image1`, `@Image2`… are the assets you expect.
3. Paste the clip prompt and check that every tag in it points to the asset assigned in this clip. A reused asset can have a different number in the next clip.
4. Read the chip, compare it with the plan, and Send. You can run up to 4 clips at once when no clip depends on another.
5. **Continuity into the next clip:**
   - **Previous clip as reference.** Stay in Reference. On the previous clip's result, click **Edit**, trim to its last 2–4 seconds, then click **Save & insert as reference**. It becomes `@Video1`. Prompt: "Continue directly from the final moment of @Video1…". Seedance 2.0 allows ≤ 15 s of reference video in total; 2.5 allows ≤ 30 s.
   - **A still as the opening frame.** Start / End takes images only, and the page has no frame grabber. Use this only when the user supplies the still.
   - **Hard cut.** No continuity reference is needed. Repeat the opening arrangement in words instead.
6. **Dialogue-heavy close-ups:** AI Avatar with the **Seedance** engine builds a talking performance around character images plus an audio track. It is an alternative when lip-sync matters more than camera work.

## 8. Review and revise

Describe each finished clip against its plan: beats in order, dialogue heard, identity held, end frame usable for the next cut. Diagnose before you change anything:

| Problem | Likely cause | Smallest fix |
|---|---|---|
| Face or outfit drifts | Ambiguous or competing references, two similar subjects | Fewer references, a clearer job for each tag, a distinguishing descriptor per character |
| Reaction or beat missed | Too many simultaneous actions, or a line that fills the whole shot | Remove an action, split the clip, give the reaction its own shot |
| Wrong person speaks | Speaker unclear | Name the speaker, and state "mouth still" for the listener |
| Jump between clips | End and start don't match | Trim-and-insert the previous clip's ending as `@Video1` |

Click **Regenerate** to restore a clip's inputs, change only what the diagnosis says, and get approval for the retry. Keep the approved clips around it unchanged.

## 9. Assemble

The manual composer has no "combine" button; that button exists only in Agent Mode, which stays off. On a desktop-size window, the top row of the chatbox has **Insert media into Video Editor**:
1. Click it.
2. Select the clips **in story order**; they are numbered 1, 2, 3…
3. Click **Insert selected into Video Editor**.

The Video Editor opens in a new tab. It is a separate tool, so ask before you go there. Otherwise give the user the ordered clip list; everything is in My Stuff.

## Final check before you report

- The clip durations add up to the episode target.
- Every scripted beat and line appears in order.
- Every tag matches its upload order.
- Adjacent clips agree on who is visible, which way they face, which hand holds the prop, and where light and sound come from.
- Each asset is marked supplied, generated, pending or optional.
- The credits used are within the approved ceiling.

---
*Planning method adapted from the `ai-drama-studio` skill, whose story and storyboard workflows draw on [Hao0321/ai-short-drama](https://github.com/Hao0321/ai-short-drama) and [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills).*
