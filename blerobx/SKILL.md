---
name: blerobx
description: "Makes Roblox, LEGO or toy-style cinematic story videos in Blender with the proven Toy Town workflow: characters, faces, camera, light, sound, render. Use for toy films or BleRobx."
---

# BleRobx: Blender + Roblox toy cinematics

## 0. Bottom line

- The proven example is **Toy Town v12**. It runs 59.333 s at 24 fps (1424 frames): 20 shots, a 40 f black, a 48 f black and a title card. It has one night street,
  one toy hero, one rule on a card ("DON'T LOOK UP") and one monster (a moon with an eye). The creator approved it, and every number here comes from it.
- It works because of **consistency and patience**. There is one locked hero, one framing per shot role, and the camera stays on his right.
  Faces change rarely, holds are slow, light tells the story, there are almost no words, and every sound lands on its frame.
- **The order never changes:** plan → **OK** → build → QA → stills → **OK** → rough + sound → **OK** → final 1080p.
- **Don't freestyle.** Use the numbers in §7 and the tools in `tools/`. They fixed real complaints: "too rushed",
  "camera not consistent", "faces changing a lot in 1 sec", "AI slop", "why u change the character", one-frame glitches,
  a red dot on the floor, voices nobody liked, and "sounds and video don't match".

## 1. Setup: what this skill expects, and what to do if something is missing

| expected | check | if missing |
|---|---|---|
| **Blender 5.2+** | Help → About, or `bpy.app.version` ≥ (5, 2) | Ask the viewer to install it from blender.org. Older versions lack layered actions, so the tools fail |
| **ffmpeg** | `ffmpeg -version` | Mac: `brew install ffmpeg`. Windows: `winget install Gyan.FFmpeg`, then reopen the terminal |
| **BlenderMCP** (live control) | the `execute_blender_code` / `get_scene_info` tools are listed | Give the viewer the steps below. Until then, work headless (§9) or write scripts they run |
| **starter project** | `~/Documents/BleRobx/BleRobx_Starter_Project/ToyTown_v12_starter.blend` | Run `tools/get_assets.py --yes` (§1.2) |
| **tools** | `tools/blerobx_tools/` next to the .blend | Copy this skill's `tools/` folder next to the .blend (the launchers expect it there) |
| quick check of all of the above | `python3 tools/blerobx_tools/check_setup.py` (Windows `py -3 tools\blerobx_tools\check_setup.py`; no Python: `blender -b --factory-startup -P tools/blerobx_tools/check_setup.py`), or double-click `tools/check_setup` | every line says `OK`, or `FIX` and what to do |
| GPU | Mac: Metal (Apple Silicon). Windows: OptiX (NVIDIA RTX) or HIP (AMD) | It still works on CPU, only slower. Keep the rough at 50% |
| sound files | **free by default**: free commercial-use sound sites (list in `reference/sound_design.md`), CC0, or the viewer's own recordings | Nothing to buy. Paid sources are only an optional upgrade (§8) |
| paid extras (never required) | Epidemic Sound, ElevenLabs, a Gemini key for an AI listen review | Skip them. The free path (§8) gives the full result; never ask the viewer to buy anything |

### 1.1 BlenderMCP steps to give the viewer (short form)

Full steps: `docs/INSTALL.md`, section "Connect Claude to Blender"
(https://github.com/Stupi9/blerobx/blob/main/docs/INSTALL.md#connect-claude-to-blender-blendermcp-free).

1. Install **uv**. Mac: `brew install uv`. Windows: `winget install --id=astral-sh.uv -e`, then open a new terminal.
2. Install the Blender add-on with `uvx mcp-for-blender install-addon` (the older package name is `blender-mcp`).
   In Blender, open Edit → Preferences → Add-ons and enable **MCP for Blender**.
3. Add the server to Claude. In **Claude Code**: `claude mcp add blender uvx mcp-for-blender`.
   In the **Claude desktop app**: Settings → Developer → Edit Config, add
   `"blender": {"command": "uvx", "args": ["mcp-for-blender"]}` under `"mcpServers"`.
4. In Blender, press **N** in the 3D view, open the MCP tab and click **Connect to Claude** (in some versions: **Start MCP Server**). Then fully quit and reopen Claude.
5. Only run one MCP client at a time. Save the .blend before any live code, because live code can change anything.

### 1.2 Starter project

- From this skill's folder (the one with this `SKILL.md`), run `python3 tools/get_assets.py --yes`
  (Windows: `py -3 tools\get_assets.py --yes`). No Python? Use Blender's own:
  `blender -b --factory-startup --python tools/get_assets.py -- --yes`.
  It downloads `blerobx-starter-project.zip` (about 320 MB) from the GitHub Release of `Stupi9/blerobx`
  (listed in `tools/assets_manifest.json`), checks its sha256, and unzips it to `~/Documents/BleRobx/BleRobx_Starter_Project/`
  (Windows: `%USERPROFILE%\Documents\BleRobx\...`). The same script is also in the repo at `install/get_assets.py`.
- Inside you get `ToyTown_v12_starter.blend` (Blender 5.2, textures packed; raw timeline frames 1–1989, with 37 cameras and 323 objects),
  `faces/` (20 PNGs), `CREDITS.txt`, and `ToyTown_v12_example_no_sound.mp4` (the target look).
- The approved cut is **not** the timeline. It is the edit list `examples/edit_v12.json`, which picks 20 shot ranges plus two blacks and the title (real frames → video frames: §9).
- **Windows:** Documents is often moved into OneDrive. If the folder is not found, look in `%USERPROFILE%\OneDrive\Documents\BleRobx\`.
  Build every path with `pathlib` / `os.path.expanduser("~")`, never a hard-coded user folder.

## 2. The first 10 minutes

1. **Check the setup.** Run `python3 tools/blerobx_tools/check_setup.py` from this skill's folder (Windows: `py -3 tools\blerobx_tools\check_setup.py`;
   no Python: `blender -b --factory-startup -P tools/blerobx_tools/check_setup.py`). Also check BlenderMCP (§1).
   Say in one line what works and what is missing. Only ask for what is missing.
2. **Open the starter through BlenderMCP:**
   ```python
   import bpy, os
   p = os.path.expanduser("~/Documents/BleRobx/BleRobx_Starter_Project/ToyTown_v12_starter.blend")
   bpy.ops.wm.open_mainfile(filepath=p)
   print(bpy.app.version_string, len(bpy.data.objects), len(bpy.data.cameras), bpy.context.scene.frame_end)
   ```
   You should see 323 objects and 37 cameras. Then run `get_scene_info`. Point the viewer to `ToyTown_v12_example_no_sound.mp4` for the target look.
3. **Make a new episode from the template.** Never work in the starter file.
   - Make `~/Documents/BleRobx/episodes/<Name>/` with the folders from `reference/workflow.md` §6.
   - Save the starter as `scene/<Name>_v1.blend` (`bpy.ops.wm.save_as_mainfile(filepath=...)`). Copy `tools/` next to it, and copy
     `examples/edit_v12.json` to `scene/edit.json`. The launchers look for `edit.json` next to the .blend; keep versioned copies in `edit/`.
   - Run `hero_lock.py -- save` once (§9).
4. **Show a still, not a render.** In the new episode file, render one 960×540 EEVEE still of the CU (real frame 620, camera `S11`) with `stills.py -- --shots 620:S11` (§9). Show it.
   This proves the GPU, the textures and the faces all work.
5. **Ask for the idea.** Ask for one line: who, where, the rule, the twist. Or offer three one-line ideas that keep the v12 spine.
   Then write the plan (step 1 in §4) and stop at **OK 1**.

## 3. Golden rules (the creator's lessons; each one cost a version)

1. **Never change the main character.** Keep the same colours, proportions, hair and faces in every shot and every episode.
   Run `hero_lock.py -- save` once and `-- check` before every render. A new person gets a new rig from `build_r6_character.py --prefix NAME`,
   never an edit or copy of the hero. Fix a light problem with light, not by changing him (`reference/characters.md`).
2. **Faces hold ≥ 48 f (2 s).** Change a face only on a story beat, and only on a move: 1–3 f after the body moves,
   or eyes-first 4–6 f before a look. One shock swap per hit is the only exception. A blink is 18 → 19 → 18 (one frame each),
   only in calm faces, every 72–96 f. Face keys are CONSTANT (`reference/faces.md`, `face_rules.py`).
3. **No rushed pacing.** Calm and dread shots run 48–100 f (aim for about 60). Walk steps are 15–16 f. Hold every reaction ≥ 15 f (big ones 24–36)
   before the cut. If it feels rushed, insert a hold of 12–24 f or retime the action 1.3–1.5×.
4. **No AI-slop moves.** Move eyes → head → chest → hips, each 1–5 f after the one before. Use small anticipation, small overshoot, then settle and hold.
   Nothing is ever fully frozen (breathe on every hold). Never use noise scale under 10 on the body. Props move with real physics.
   No one-frame pops. One action per close-up.
5. **One framing per role, reused.** Use one CU, one MCU, one insert, one master wide, and one OTS per target. The camera stays on the hero's
   RIGHT. Lenses are 28 / 35 / 50 / 85 only. No zoom: push by moving the rig, linear, still moving at the cut (`reference/camera.md`).
6. **Light is the story.** Every beat is a light change. Change lights 5–8 f inside a shot, never on the cut frame.
   The danger colour comes only from the threat's side, and only from the reveal on (`reference/lighting_look.md`).
7. **Stills before any animation render, and the rough before the final.** Show the stills and wait for the OK. The final is 1920×1080, never 4K.
8. **No narrator, no dialogue.** The creator disliked both. Pictures tell the story. Real, sharp, layered sounds make it real.
   A short real scream or gasp at the grab is fine. Music stays low and steps aside for the hits.
9. **Every sound lands on its frame.** Measure the picture first, then place each file by its real transient. No sound for something
   that is not on screen, and no silence where something big happens (`reference/sound_design.md`).
10. **Protect what works.** The approved version is frozen. Add, don't replace (insert new time). Make one change at a time and show it as a still
    next to the approved frame. No "while I'm here" fixes: list them and ask. The 2-minute rebuild was rejected ("I only like v12").
11. **Every script that changes the scene is safe to run twice.** It has a text-block guard flag, saves a backup .blend, and does a dry run first
    (`reference/workflow.md` §7). BlenderMCP can resend code, and a script once ran twice and doubled a retime.
12. **Free and safe.** Use CC0 assets (Poly Haven), your own drawings and your own sounds. The whole skill works with free tools only (Blender, BlenderMCP, ffmpeg, Python) and whatever Claude plan the viewer has. Paid services are optional upgrades; never spend money or paid credits without asking.
    Never put API keys, private paths, other people's videos, or licensed sound files in anything that gets shared.

## 4. The fixed order of work

| # | step | output | read | run | gate |
|---|---|---|---|---|---|
| 1 | **plan** | one line, beat sheet with seconds, shot list (`SHOT \| sec \| role \| text \| voice \| SFX \| music`) | `reference/story_template.md`, `workflow.md` §2–4, `examples/new_episode_plan.md` | — | **OK 1** |
| 2 | project | new episode folder, version copy, **hero locked** | `workflow.md` §6–8 | `hero_lock.py -- save` | — |
| 3 | characters | hero reused, extra people built with a prefix | `reference/characters.md` | `build_r6_character.py` | — |
| 4 | look + lights | AgX look, render preset, base light rig | `reference/lighting_look.md` | `lighting_kit.py` | — |
| 5 | cameras | one rig per role, one marker per shot | `reference/camera.md` | `camkit.py` | — |
| 6 | blocking | walks, key poses on beat frames | `characters.md` | `walk.py` | — |
| 7 | acting + faces | eyes → head → chest, faces held, breathing | `characters.md`, `reference/faces.md` | `acting.py`, `face_rules.py` | — |
| 8 | story lights + props | every change keyed with a reason | `lighting_look.md` | `lighting_kit.py` beats | — |
| 9 | **QA** | glitch, face, hero and on-cut lists, all fixed or explained | `reference/glitch_checklist.md` | `check_glitches.py`, `face_rules.py`, `hero_lock.py`, `sync_events.py` | fix all |
| 10 | **stills** | first / middle / last frame of every shot + every swap ±1, EEVEE 50% | `reference/render_pipeline.md` | `stills.py` | **OK 2** |
| 11 | rough | EEVEE 50% shots + edit, watched twice (story, then cuts) | `render_pipeline.md` | `run_preview` (= `render_shots.py` + `make_edit.py`); long runs via `jobs.py` | — |
| 12 | sound | measured event map → sounds by role → file analysis → plan → mix → checks → listen review | `reference/sound_design.md` | `tools/sound/measure_picture.py`, `analyze_sounds.py`, `plan_template.py`, `plan_to_blender.py`, `check_sync.py` | — |
| 13 | **rough + sound** | `<Name>_rough_vN_sound.mp4` + edit list + cue plan | `sound_design.md` | `plan_to_blender.py` (mix in Blender's Video Sequencer; optional: `tools/sound/mixer.py`) | **OK 3** |
| 14 | final | EEVEE 1920×1080, 64 samples, PNG per shot (resume-safe) | `render_pipeline.md` | `hero_lock.py -- check`, then `make_video` | — |
| 15 | final edit + file QA | `<Name>_final_vN.mp4` with the approved mix | `workflow.md` §9 | `make_edit.py --audio mix.wav`, `check_frames.py`, `encode_upload.py` | done |

The creator often edits the rough himself before the final. Always hand over the rough mp4, the edit list and the cue plan.
**Changing an approved film** is the most common job. Do only the one thing asked, in a new version, as inserted time or a swapped asset.
Show a still next to the approved frame. Nothing else moves.

## 5. Working with the viewer

- **Ask at every gate and wait.** At OK 1 show the plan, at OK 2 the stills, at OK 3 the rough with sound. Ask one short question:
  "OK to go on, or what should change?" Don't render animation before OK 2, and don't render the final before OK 3.
- **Between gates, just work.** Don't ask small questions. Pick the v12 value, write it in the log, and go on.
- **Show stills first.** Use EEVEE at 50% (960×540), 16 samples, JPEG. Give `stills.py` real Blender frames, not video frames (§9). Show the first, middle and last frame of each new shot, plus every swap ±1.
  Put a new shot next to the approved frame when one exists. Look at it at phone size too.
- **1080p by default.** Never 4K. For 9:16, crop the centre or build the cameras at 1080×1920 (camkit reads the frame shape).
- **Keep costs low.** Render on the viewer's own machine. Use stills before rough, and rough before final. Make one take per generated sound.
  Default to free sounds and free tools. Paid services (Epidemic Sound, ElevenLabs, Gemini) only if the viewer already has them and says to use them; ask before spending any credits. Reuse the starter's set, hero and cameras instead of building new ones.
- **Never redistribute licensed sounds.** Epidemic Sound files belong to the subscriber who downloaded them. They stay on that computer,
  never in a repo, a shared .blend, a zip, or a "pack". The same goes for ElevenLabs output from someone's account. Many free sites also forbid re-sharing their raw files. Share plans, cue lists and credits instead.
- **Writing:** scripts, on-screen text and messages are short, simple and human. No hype words. Bottom line first.
- **Report like this:** what you made, where it is (full path), what you checked, and what is still open. Keep it under ten lines.

## 6. Map: need X → read / run

| need | read | run |
|---|---|---|
| a story, beats, a new episode, other genres | `reference/story_template.md`, `workflow.md` §2 | — |
| the v12 shot list, story props, the monster eye controls | `story_template.md` (v12 shot list) | — |
| shot lengths, waves, cutting rules | `workflow.md` §4 | — |
| a new character or a second person | `reference/characters.md` | `build_r6_character.py --prefix NAME` |
| a walk, a stop, a run, turns, look-ups, catch, hit, struggle, lift | `characters.md` | `walk.py`, `acting.py` (`Rig`) |
| a prop in the hand, a falling card, a catch | `characters.md` §9 | `props.py` (`grip`, `flutter`, `catch`, `handoff`, `mute`) |
| a new card, poster or monster eye; new face drawings | `characters.md` §9, §11, `faces.md` §7 | `generators/build_paper_card.py`, `make_paper_textures.py`, `build_monster_eye.py`, `make_eye_textures.py`, `draw_faces.py` |
| faces, blinks, new face drawings | `reference/faces.md` | `face_rules.py` |
| more time on a beat | `characters.md` | `acting.insert_hold()` |
| a camera for a shot, matching an earlier one, the 180° rule | `reference/camera.md` | `camkit.py --role ...`, `camkit.py --measure` (`--max-dolly`, `--extrapolate`) |
| the look, night street, story lights (flicker, lamp death, windows, blackout, red flood, heartbeat, flash) | `reference/lighting_look.md` | `lighting_kit.py` |
| stills, rough, final, GPU setup, encode, Shorts | `reference/render_pipeline.md` | `stills.py`, `run_preview`, `make_video`, `make_edit.py`, `render_queue.py`, `encode_upload.py` |
| a long render or job in the background, with progress | `render_pipeline.md` §4 | `jobs.py start / status / tail / wait / stop` |
| a video frame or time → the real Blender frame | §9 below | `edit_map.py`, `stills.py --video-frames / --video-times` |
| frame count of a finished file | `render_pipeline.md` §5.4 | `check_frames.py` |
| sound: measure, pick, analyse, plan, mix, check | `reference/sound_design.md`, `examples/sync_events_example.json`, `examples/sound_plan_v4_example.py` | `tools/sound/measure_picture.py`, `analyze_sounds.py`, `plan_template.py`, `plan_to_blender.py`, `check_sync.py` (test the kit: `selftest.py`) |
| the simple v12 cue list (mix_sound format) | `examples/example_cues_v12.json` | `mix_sound.py` / `mix_sound` launcher |
| glitches before a render | `reference/glitch_checklist.md` | `check_glitches.py`, `fix_glitches.py`, `face_rules.py` |
| folders, versions, backups, guard flags, file QA | `reference/workflow.md` §6–9 | — |
| every tool's options | `tools/README.md`, the top comment of each tool | `TOOL.py -- --help` |

## 7. Key numbers (24 fps; details and sources in the reference files)

### 7.1 Shot roles (`camkit.py`, default `--style v12` = the approved framings)

θ is degrees off his facing (+ = his right, 180 = behind). Distance is flat, measured from his eyes.

| role | use | lens | f/ | θ | dist | height vs eyes | move |
|---|---|---|---|---|---|---|---|
| **CU** | every reaction (ONE setup per film) | 50 | 2.0 | 35° | 2.30 m | −0.12 | push at phase speed or locked |
| MCU | face + hands/prop, smirk | 35 | 2.8 | 54° | 2.80 m | −0.27 | push 3–3.5 %/s |
| M-LOW | stops, turns, waits | 35 | 2.8 | 30° | 3.40 m | −0.75 | push 3–4 %/s |
| ECU | eyes only, once at peak fear | 85 | 2.0 | 20° | 1.60 m | −0.05 | locked / slow push |
| OTS | over his RIGHT shoulder onto a target | 50 | 2.0 | 154° | 1.05 m | +0.13 (low: −0.20) | push 3 %/s |
| MS-BACK | his back + what he faces | 35 | 2.8 | 160° | 2.93 m | −0.44 | push 4 %/s |
| INSERT | card, note, key | 50 | 2.8 | 45° | 1.0 m from the object | object +0.15 m | locked or ≤ 3 %/s, **no tilt** |
| PRACTICAL | a lamp or window event, from HIS side | 50 | 2.8 | 60° | 1.8 m | 1 m below the light | locked |
| WIDE (master) | arrival, re-establish ~every 10 s, before and after the attack | 28 | 5.6 | 155° | 7.4 m | +4.2 m | locked or 3–4.5 %/s |
| GROUND / WALK-FRONT | feet / he walks toward the lens | 28 / 35 | 2.8 | 5° / 6° | 1.75 / 3.0 m | z 0.25 / 1.30 | locked / retreats less than he walks |
| THREAT / SKY-LONG | the monster frontal / tiny hero vs huge threat | 85 / 50 | 4.0 / 5.6 | on the line / 172° | `--dist` / 5.2 m | — / z 0.6 | locked, **no shake until the grab** / dolly 3.5 %/s |

- **Push (on screen):** calm 3.5 %/s, dread 4.0, scare 5.0, aftermath ≤ 3 or locked. Pan ≤ 12 px/s, tilt ≤ 10 px/s at 640 px wide,
  and roll drift ≤ 1° per shot. camkit caps a push at **0.5 m and 25 % of the distance** (`--max-dolly M`, `0` = no cap);
  `--extrapolate` keeps the rig moving past its last key (render handles, re-timed cuts).
- **Shake** (radians per lens mm): breath 1.01/lens at scale 40 plus roll 0.28/lens at scale 60 on every camera; body 1.69/lens at scale 25
  (walk, ground); attack 1.5/lens at scale 4 (attacks only). Every shot camera is a child of `RIG_<name>`: the rig holds the move, and the camera only shakes.

### 7.2 Movement and pacing

| action | frames |
|---|---|
| walk step | 15–16 (scared 18–20), 0.75 m per step |
| walk stop | 2 slow last steps, feet together, settle 6–8, hold 10–14 before the next move |
| glance / head turn / 90° body turn | 6–8 / 10–14 / 24–28 (v12: 27, the head leads by 2 f) |
| dread look-up | eyes 1.5–6 f first, head 15–24 f, starting 10–14 f after the stimulus |
| startle | 2–3 f after the stimulus, then hold ≥ 15 |
| card catch | dip 3°, reach 13.5 f, the hand **waits 12 f**, contact → settled 12 f (`props.py catch`) |
| hit / struggle | body 2–3 f, head 1–2 f later, decay 5–8 / 3 efforts of 6–10 f with 8–14 f holds, ONE face |
| breathing period | calm 72, tense 48, afraid 40, scared 32, caught 30; body rise 5–6 mm |
| shot lengths | calm/dread 48–100 (~60), text insert ≥ 56, reveal 85–135, final push on a prop 96–133, scare shots 50–60 |
| black | mid-film 16–40 (v12: 40); end 48 + "To be continued..." 72, slow fade, hard cuts only |

**Cutting:** something moves on the first frame of every shot. Cut 3–5 f into a turn, 6–7 f after a landing or catch, and on or 1 f after a flash.
The last 8–12 f before a scare are still and quiet. Escalate by shortening the gaps (v12 windows: 13 → 2 f).
A film of 60 s or less is one wave; about 2 min is 3 waves.

### 7.3 Faces (custom property `head["face"]`, CONSTANT keys; pictures in `faces/`)

0 neutral · 1 glance_r · 2 glance_l · 3 confused · 4 curious · 5 look_up · 6 read · 7 smirk · 8 smirk_side · 9 worried ·
10 worried_upright · 11 dread_up · 12 scared · 13 scared_l · 14 scared_r · 15 shock · 16 wince · 17 stare · 18 blink_half · 19 blink_closed.
Blinks are allowed only in calm faces: 0 1 2 3 4 6 7 8 9. Use look_up / dread_up only with the head ≥ 5° up. A hold under 6 f is a glitch; 6–47 f is a warning.

### 7.4 Light (v12 night street; `lighting_kit.py`)

| thing | value |
|---|---|
| look | AgX "Medium High Contrast", bloom 0.35, fog glow 0.25, chromatic 0.06, vignette 0.75, animated grain 0.6 |
| world / moon | (0.012, 0.018, 0.035) strength 1 / sun (0.55, 0.68, 1.0) at 0.12 (dread 0.07) |
| key | LampCone spot 95°, (1, 0.8, 0.6), 2200 W, behind his LEFT shoulder; LampPoint = 0.159 × cone |
| windows | die far → near, with gaps of 13, 11, 9, 6, 4, 4, 2 f |
| lamp death | on / dim / off / on / decay in 15 f (CONSTANT keys); the face turns scared 3 f after the first drop |
| blackout | world → 0.08 (not 0), then the other lights follow over ~11 f, then black for 16–40 f |
| red flood | spot (1, 0.05, 0.03), from the threat's side only; blip, ramp, settle, then a heartbeat of 6890 ↔ 8905 W every 36 f |
| picture targets | calm = warm (hue 27–35°); danger = one saturated colour; aftermath = darkest and greyest |

Scale lights by distance² so the watts per m² at the hero stay the same. Once a light dies, it stays dead until the story turns it on.

### 7.5 Render

| | stills | rough | final |
|---|---|---|---|
| engine / size | EEVEE, 960×540 | EEVEE, 960×540 | EEVEE **1920×1080**, never 4K (or Cycles 64 spp) |
| samples / blur | 16 / off | 16 / off | 64 / on, shutter 0.5 |
| files | JPEG | JPEG per shot | PNG per shot (resume-safe) |
| speed (M2 Max) | seconds | ~20–60 min | ~8–15 s/frame EEVEE (≈ 3 h for the film at the fast end) |

`render_shots.py --mode final` renders EEVEE at **64 samples** unless you pass `--samples` (the starter file is saved at 16 for fast previews).
Upload encode: H.264 High, yuv420p, BT.709 tags, CRF 16, AAC 48 kHz (`make_edit.py` does this; `encode_upload.py` makes 1080p / 1440p / Shorts files).

## 8. Sound: the v4 method (full method, tools and commands in `reference/sound_design.md`)

The creator asked for "deep scary, not playing" and "Netflix level", and said "sounds and video don't match, don't let that happen".
The v4 pass fixed all three. Do it on the approved rough, after OK 2:

1. **Measure the picture first.** Extract every frame of the rough and compute luma, redness and difference per frame. That gives the cuts and light changes.
   Make labeled contact sheets (every 4 f, every 2 f in action parts), and list every contact, hit, motion, cut and light event with its exact edit frame
   (`tools/sound/measure_picture.py`; result like `examples/sync_events_example.json`). Many "known" times were wrong by 0.2–0.8 s.
2. **One sound per on-screen thing.** Every step, hand move, head turn, creak, paper, window, flicker and camera move gets its own sound. No sound plays for anything not on screen.
3. **Pick sounds by role for each moment:** sub + body + detail + air. Keep a continuous bed under everything.
   Far = quieter, darker and wetter; close = dry and detailed. Real recorded screams beat AI screams.
4. **Analyse every file** with `tools/sound/analyze_sounds.py` (onset, peak, transients, loudness), then place it by its real transient: **onset** for small foley,
   **peak** for big impacts, **end** for reverse swells and inhales.
5. **Write the plan** as cues `a(file, at, ss, dur, db, pitch, lp, hp, fin, fout, align, rev, echo, pre, post)`, with a planned
   dead-silence gate right before the jump scare (`examples/sound_plan_v4_example.py`: 234 cues, one gate at 33.167–34.0 s).
6. **Mix for free inside Blender (the main path):** `tools/sound/plan_to_blender.py` places every cue as a sound strip in the Video Sequencer, one channel per layer
   (AMBIENCE, MUSIC, FOLEY, HITS, VOICE), with the plan's gains, fades and gate. It mixes down, masters to **−18 LUFS** (peak ≤ −1 dBFS)
   and can render or mux the result onto the rough. Optional: `tools/sound/mixer.py` (ffmpeg) does the same from the same plan.
7. **Verify by numbers** with `tools/sound/check_sync.py`: calm sections RMS −28 to −32 dB, scare / slam about −9 dB, the gate is digital zero,
   and every key event has a ≥ 3 dB transient within 0–60 ms after its frame.
8. **Listen at full speed twice** (sync, then feel). Optional upgrade: an AI listen review with the viewer's own Gemini key. Check every claim against the frames, because it has heard things that are not on screen.

**Sources (free by default):** free commercial-use sound sites and CC0 files (which sites, and how to check each licence: `reference/sound_design.md`), or the viewer's own recordings.
Keep a credits list of every file used. **Optional upgrade if the viewer already has them:** Epidemic Sound (download links expire within minutes and only
work on the viewer's machine, so download in small batches right after asking) and ElevenLabs (one take per sound). Never bundle or upload these files (§5).

## 9. Running the tools

`TOOLS` = `tools/blerobx_tools/` next to the .blend. Scripts that change the scene save only with `--save` / `--save-as`.
Read-only tools never save.

- **Frames: Blender tools take REAL Blender frames** (the scene timeline, 1–1989 in the starter), not video frames (0–1423 of the finished cut).
  Convert with the edit list: `tools/blerobx_tools/edit_map.py`, or `stills.py --video-frames / --video-times`. Example (v12, video frames counted from 0):
  video frame 785 = real frame 950 on camera S16 (the eye rising); video frames 819–869 = S17 real 1484–1534 (the jump-scare eye close-up).
- **Headless (any shell):** `blender -b scene.blend -P tools/blerobx_tools/TOOL.py -- OPTIONS`
  - Mac Blender: `/Applications/Blender.app/Contents/MacOS/Blender`
  - Windows Blender: `"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`, with `\` in paths and `py` instead of `python3`.
  - Double-click launchers: `check_setup`, `run_preview`, `make_video`, `mix_sound` (`.command` on Mac, `.bat` on Windows).
  - **Long work** (renders, a whole edit): `python3 tools/blerobx_tools/jobs.py start --blend scene.blend -- render_shots.py edit.json --mode final`,
    then `jobs.py status` (frames done, s/frame, ETA). A closed window or a BlenderMCP time-out (~80 s) does not stop it.
- **Live, through BlenderMCP:** import the helpers for small edits. Run the checks and renders as a separate background Blender
  (`jobs.run_tool(...)` for quick ones, `jobs.start(...)` + `jobs.status(...)` for long ones; `tools/README.md` §4),
  so the window and the MCP link don't freeze. **Save first**, because the background process reads the saved file.
  ```python
  import bpy, sys, subprocess
  from pathlib import Path
  bpy.ops.wm.save_mainfile()
  blend = Path(bpy.data.filepath); TOOLS = blend.parent / "tools" / "blerobx_tools"
  sys.path.append(str(TOOLS))                      # live helpers: from acting import Rig; import camkit, lighting_kit
  def tool(name, *args, wait=True):                 # same Blender binary on Mac and Windows
      cmd = [bpy.app.binary_path, "-b", str(blend), "-P", str(TOOLS / name), "--", *map(str, args)]
      if not wait:                                  # long renders: log to a file and poll it
          return subprocess.Popen(cmd, stdout=open(blend.parent / f"{name}.log", "w"), stderr=subprocess.STDOUT)
      r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout[-3000:], r.stderr[-1500:])
  tool("check_glitches.py", "--edit", blend.parent / "edit.json")
  tool("stills.py", "--shots", "620:S11")          # one CU still -> stills/ next to the .blend
  ```
- **Every changing snippet** checks a guard flag in `bpy.data.texts`, backs up, then writes the flag (`workflow.md` §7).
- **Blender 5.2 layered actions:** F-curves live in `action.layers[].strips[].channelbags[].fcurves`.
  Use the helpers in `_common.py` / `acting.py`, not `action.fcurves`.

## 10. The rig in one picture

```
HERO (empty on the floor, faces −Y; walk/turn/lift move THIS)
└─ P_body (lean, roll, breathing)
   ├─ P_neck (X − = look UP) ── head (custom prop "face" 0..19), hair, FaceProj; FaceFill light
   ├─ P_shL / P_shR (X − = arm forward/up) └ handL / handR (C-claws); handR └ CardGrip └ Card
   └─ P_hipL / P_hipR (X swing; location.z = telescoping leg, rest 0.72)
```
The hero is 1.90 m to the head top. A second character built with `--prefix MARK` gets the same rig (`MARK`, `MARK_P_body`, ...), so every tool works with `--hero MARK`.

## 11. Decisions made where the sources disagreed

| topic | decision | why |
|---|---|---|
| CU framing | v12 CU: 50 mm, 35°, 2.30 m, head ~55%. The reference-film CU (25°, 1.70 m, ~70%) only after stills + OK | the creator approved v12 and rejected the version that used the ref CU |
| calm/dread shot length | 48–100 f, aim ~60 | the refs measure 50–65 f; v12's 46–51 f was close to "too rushed" |
| scare shot length | keep v12's 50–60 f | approved; the refs' 12 f cuts were never tested with the creator |
| dread look-up | eyes first, head 15–24 f (v12: 15) | the measured v12 value; older notes said 20–30 |
| face rules | min hold 48 f, blink 18-19-18 | the creator's rule after v12 (an older draft said 6 f) |
| black + silence | mid-film black = near-silence (bed, breath, muffled heart); ONE dead-silence gate before the jump scare | an AI review heard dead silence on black as a broken track; the v4 gate before the scare was approved |
| loudness | −18 LUFS (v4), peak ≤ −1 dBFS; never hotter than −14 | v4 is the newest pass; the simpler v12 mix was −19 |
| voices | no narrator, no dialogue; a short real scream / gasp at the grab is OK | the creator rejected voices, then allowed the scream in v4 |
| sound tools | free by default: free sound sites + Blender's Video Sequencer mixdown; ffmpeg mixer, Epidemic, ElevenLabs, Gemini are optional upgrades | viewers may have no paid subscriptions; the creator's direction |
| sync times | measured from the rendered frames, not from scene keys or memory | v4 found errors of 0.2–0.8 s |
| noise scale < 10 | banned on the body and calm cameras; the camkit `attack` shake uses scale 4 on purpose | attack shake must be fast |

## 12. What is in this folder

| path | what |
|---|---|
| `SKILL.md` | this file |
| `reference/` | `story_template.md`, `workflow.md`, `glitch_checklist.md`, `characters.md`, `faces.md`, `camera.md`, `lighting_look.md`, `render_pipeline.md`, `sound_design.md` |
| `faces/` | the 20 face pictures (2048 px, free to share) + `order.json` |
| `tools/` | `blerobx_tools/` (all Blender + Python tools, incl. `props.py`, `fix_glitches.py`, `jobs.py`, `check_frames.py`, `encode_upload.py`, `check_setup.py` and `generators/`), the launchers (`check_setup`, `run_preview`, `make_video`, `mix_sound`), `sound/` (the v4 sound kit: `measure_picture.py`, `analyze_sounds.py`, `plan_template.py`, `plan_to_blender.py`, `check_sync.py`, `selftest.py`; optional `mixer.py`, `gemini_review.py`), `README.md` |
| `examples/` | `edit_v12.json` (the approved cut), `new_episode_plan.md` (a filled-in plan), `example_cues_v12.json` (the simple v12 mix), `sound_plan_v4_example.py` (the v4 layered plan), `sync_events_example.json` (a measured event map) |

The starter .blend is not in this folder (it is too big for git). It comes from `install/get_assets.py`.
Every tool also works on a scene you build yourself.
