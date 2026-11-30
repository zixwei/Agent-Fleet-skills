# BleRobx tools (Mac + Windows)

**Bottom line:** put this `tools` folder next to your `.blend` (or keep the skill where it is and give full paths).
Double-click **check_setup** once. Double-click **run_preview** for a fast preview video of your edit. When the stills
and the preview look right, double-click **make_video** for the final 1080p video. A stopped or crashed render
continues where it stopped: finished frames are kept.

| You are on | Check this computer | Preview video (960x540) | Final video (1920x1080) | Sound mix |
|---|---|---|---|---|
| Mac | `check_setup.command` | `run_preview.command` | `make_video.command` | `mix_sound.command` |
| Windows | `check_setup.bat` | `run_preview.bat` | `make_video.bat` | `mix_sound.bat` |

- The video is saved next to your `.blend` as `<name>_preview.mp4` or `<name>_final.mp4`. Frames go to `renders/preview/` or `renders/final/`.
- The launchers use `edit.json` next to your `.blend`. If there is none, they use `blerobx_tools/edit_v12.json` (the Toy Town v12 cut).
- `mix_sound` mixes `sound/cues.json` with the files in `sound/sfx/` into `sound/mix.wav`, and puts it under `<name>_preview.mp4` (or `_final.mp4`) if that is there.
- The newer v4 sound pass (measure the picture, pick by role, align by transient) lives in `tools/sound/` (see `reference/sound_design.md`; run `python3 tools/sound/selftest.py` to test it).

---

## 1. Install these first (one time)

1. **Blender 5.2 or newer** from blender.org.
   - Mac: drag it into **Applications**.
   - Windows: the normal installer (`C:\Program Files\Blender Foundation\Blender 5.2\`).
2. **ffmpeg** (joins frames into a video, mixes sound).
   - Mac: install Homebrew from brew.sh, then in Terminal: `brew install ffmpeg`
   - Windows: in PowerShell: `winget install Gyan.FFmpeg`, then close and reopen the window.
3. **Python is not needed** for the launchers (they use Blender's own Python). With Python 3 installed you can run the
   plain-Python tools directly. Optional extras: `pip install pillow` (nicer title cards), `pip install numpy opencv-python scipy`
   (only for the texture generators).

Then double-click **check_setup**. Every line says `OK`, or `FIX` and what to do.

**First time on a Mac:** if a `.command` file "cannot be opened", right-click it, choose **Open**, then **Open** again.
If it says "permission denied": type `chmod +x ` in Terminal (with a space), drag the file in, press Enter.

**Where the tools look for Blender:** the `BLENDER` setting, then `/Applications/Blender.app` (also `Blender 5.x.app`,
`~/Applications`), `blender` on PATH, `C:\Program Files\Blender Foundation\Blender 5.x\blender.exe` (newest first), Steam,
Microsoft Store. **For ffmpeg:** the `FFMPEG` setting, PATH, your login shell (Mac apps started from Finder do not see
Homebrew's PATH), Homebrew/MacPorts folders, winget, Chocolatey, Scoop, `C:\ffmpeg\bin`.
Somewhere else? Set `BLENDER` / `FFMPEG` to the full path.

---

## 2. How to run a tool by hand

Blender tools run like this (Blender opens the file without a window, runs the tool, closes):

```
blender -b YOUR_SCENE.blend -P tools/blerobx_tools/TOOL.py -- OPTIONS
```

| | type this once in the window, then use `blender` / `%B%` as below |
|---|---|
| **Mac** (Terminal) | `alias blender="/Applications/Blender.app/Contents/MacOS/Blender"` |
| **Windows** (Command Prompt) | `set B="C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"` |
| **Windows** (PowerShell) | `$B = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"` then `& $B -b ...` |

- Everything after `--` belongs to the tool. `--help` lists every option. Each file's top comment explains it in plain words.
- Plain-Python tools: Mac `python3 tools/blerobx_tools/TOOL.py ...`, Windows `py tools\blerobx_tools\TOOL.py ...`.
  No Python? `blender -b --factory-startup -P tools/blerobx_tools/TOOL.py -- ...` works for them too.
- Tools that change the scene **never save unless you add `--save`** (Blender keeps the old file as `.blend1`) or `--save-as new.blend`.
- `//renders` means "next to the .blend", like in Blender. On Windows write `\` instead of `/` in paths.

---

## 3. The tools

`scene.blend` and `edit.json` stand for your own files. **Mac** line first, **Windows** (Command Prompt, after `set B=...`) second.

### Build and animate

**`build_r6_character.py`** - a Roblox-size R6 toy with the full rig, 20 faces and plastic/cloth materials. A 2nd person gets a prefix (`KID_P_body` ...) and never touches the hero.
```
blender -b -P tools/blerobx_tools/build_r6_character.py -- --empty-scene --save-as hero.blend --render hero.png
%B% -b -P tools\blerobx_tools\build_r6_character.py -- --empty-scene --save-as hero.blend --render hero.png
blender -b scene.blend -P tools/blerobx_tools/build_r6_character.py -- --preset kid --prefix KID --at 3,5 --save
%B% -b scene.blend -P tools\blerobx_tools\build_r6_character.py -- --preset kid --prefix KID --at 3,5 --save
```

**`walk.py`** - walk + slow stop, 15-16 f steps, feet stay planted (prints PASS).
```
blender -b scene.blend -P tools/blerobx_tools/walk.py -- --from 2,24 --to 2,6.2 --start-frame 1 --verify 1-120 --save
%B% -b scene.blend -P tools\blerobx_tools\walk.py -- --from 2,24 --to 2,6.2 --start-frame 1 --verify 1-120 --save
```

**`acting.py`** - helpers for your own beat script: `look_at`, `turn`, `look_up_dread`, `jolt`, `struggle`, `lift` (`swing_every=7.8` f pendulum, the v12 value), `reach_catch` (hand waits 12 f), `breathe`, `blink`, `run`, `insert_hold`.
```
# my_beats.py (next to the .blend):
import sys; sys.path.append("tools/blerobx_tools")
from acting import Rig
r = Rig("HERO"); r.turn(160, 90, dur=27); r.look_up_dread(650, dur=22)
```
```
blender -b scene.blend -P my_beats.py
%B% -b scene.blend -P my_beats.py
```

**`face_rules.py`** - checks faces: hold >= 48 f (2 s), blink 18-19-18 only in calm faces, no swap on a still body. `fix` repairs pops and blinks. Face names match `faces/order.json` (`glance_r`, `glance_l`; the old names `glance`/`glance2` still work).
```
blender -b scene.blend -P tools/blerobx_tools/face_rules.py -- check --edit edit.json
%B% -b scene.blend -P tools\blerobx_tools\face_rules.py -- fix --edit edit.json --save
```

**`props.py`** - props in the claw hand. `grip` (a grip empty that cancels the hand's 1/1.7/1 scale, no slipping), `flutter` (falling-leaf fall that lands exactly on the held copy), `catch` (flutter + arm with the hand waiting 12 f + visibility swap + Pinch), `handoff`, `mute`.
```
blender -b scene.blend -P tools/blerobx_tools/props.py -- grip --prop Card --hand handR --frame 240 --save
%B% -b scene.blend -P tools\blerobx_tools\props.py -- catch --falling CardFall --held Card --from 182 --contact 230 --save
```

**`camkit.py`** - a shot camera by role (CU, MCU, M-LOW, OTS, WIDE, INSERT, THREAT ...) on the hero's right side, focus on his face, push + shake, marker. Pushes are capped at **0.5 m and 25 % of the distance** (a far target once dollied 14 m): `--max-dolly 2` to allow more, `--max-dolly 0` for no cap. `--extrapolate` keeps the push moving past its keys (handles, re-timed cuts).
```
blender -b scene.blend -P tools/blerobx_tools/camkit.py -- --role CU --hero HERO --start 650 --end 699 --phase dread --marker --save
%B% -b scene.blend -P tools\blerobx_tools\camkit.py -- --role CU --hero HERO --start 650 --end 699 --phase dread --marker --save
blender -b scene.blend -P tools/blerobx_tools/camkit.py -- --list
%B% -b scene.blend -P tools\blerobx_tools\camkit.py -- --measure S11 --hero HERO --start 595 --end 647
```

**`lighting_kit.py`** - the v12 look (AgX + bloom + grain + vignette), render presets, the night-street rig, story-light beats (flicker, lamp death, windows out, blackout, red flood, heartbeat, flash).
```
blender -b scene.blend -P tools/blerobx_tools/lighting_kit.py -- look --save
%B% -b scene.blend -P tools\blerobx_tools\lighting_kit.py -- street --hero HERO --save
```

### Check and fix (checks never save)

**`hero_lock.py`** - `save` fingerprints the hero once; `check` fails if anything about his look changed (posing is free).
```
blender -b scene.blend -P tools/blerobx_tools/hero_lock.py -- save
%B% -b scene.blend -P tools\blerobx_tools\hero_lock.py -- check
```

**`check_glitches.py`** - finds 1-2 frame pops, flips, flickers, mid-shot camera switches, 2-frame faces.
```
blender -b scene.blend -P tools/blerobx_tools/check_glitches.py -- --edit edit.json --report glitches.json
%B% -b scene.blend -P tools\blerobx_tools\check_glitches.py -- --edit edit.json --video-frames 770-830
```
(`--video-frames` = a stretch of the finished video, counted from 0; it is mapped to the real frames of each shot.)

**`fix_glitches.py`** - repairs what check_glitches finds. Only prints until you add `--apply`. `smooth` (speed steps), `slow` (a 2-frame snap becomes an eased move), `unstick` (dead stop inside a move), `hold-cut` (smear on a shot's last frame), `euler` (360 deg flips), `unflicker`.
```
blender -b scene.blend -P tools/blerobx_tools/fix_glitches.py -- slow --object P_neck --path rotation_euler --from 188 --to 192 --new-to 198 --apply --save
%B% -b scene.blend -P tools\blerobx_tools\fix_glitches.py -- smooth --objects RIG_S16,S16 --frames 595-700 --apply --save
```

**`sync_events.py`** - every footstep, light change, prop swap, eyelid and head turn in EDIT seconds; writes a draft cue list.
```
blender -b scene.blend -P tools/blerobx_tools/sync_events.py -- --edit edit.json --out events.json --cues-out draft_cues.json
%B% -b scene.blend -P tools\blerobx_tools\sync_events.py -- --edit edit.json --out events.json --cues-out draft_cues.json
```

**`check_frames.py`** - counts the real frames of a finished video and compares with the edit list (catches ffmpeg's `-shortest` dropping the last frames, 1424 -> 1421). Needs ffprobe (comes with ffmpeg).
```
python3 tools/blerobx_tools/check_frames.py MyStory_final_sound.mp4 --edit edit.json
py tools\blerobx_tools\check_frames.py MyStory_final_sound.mp4 --edit edit.json
```

**`check_setup.py`** - Blender, ffmpeg, Python, disk space, the skill's files. Same as double-clicking check_setup.
```
python3 tools/blerobx_tools/check_setup.py
py tools\blerobx_tools\check_setup.py
```

### Render and edit

**`stills.py`** - preview stills of chosen frames through chosen cameras (EEVEE 960x540 JPEG) into `stills/`. Always show stills before a full render.
`--frames` / `--shots` take **real Blender frames** (the .blend's timeline). Thinking in **video time** (what the player shows)?
Use `--video-frames` (counted from 0) or `--video-times` (seconds) with `--edit edit.json` (default: the bundled `edit_v12.json`):
each one is mapped to its real frame + camera and printed; black and title frames are skipped with a note.
```
blender -b scene.blend -P tools/blerobx_tools/stills.py -- --shots 100:S03,250:S05,700:S14
%B% -b scene.blend -P tools\blerobx_tools\stills.py -- --frames 100,250,700 --camera S04
blender -b scene.blend -P tools/blerobx_tools/stills.py -- --video-frames 60,785,1290 --edit edit.json
%B% -b scene.blend -P tools\blerobx_tools\stills.py -- --video-times 2.5,32.7 --edit edit.json
```

**`edit_map.py`** - video frame / time <-> real Blender frame + camera, both ways, through the edit list. Plain Python.
Example (v12): video frame 819 (34.125 s) = shot 17, real frame 1484, camera S17.
```
python3 tools/blerobx_tools/edit_map.py --video-frames 60,785 --video-times 32.7 --edit edit.json
py tools\blerobx_tools\edit_map.py --real-frames 1484 --edit edit.json
python3 tools/blerobx_tools/edit_map.py --table
```

**`render_shots.py`** - renders each shot of the edit through its own camera; resumes; stops if the hero lock fails. `--mode final` = 1920x1080 PNG (never 4K), **EEVEE at 64 samples** unless you give `--samples` (the v12 file is saved at 16 for fast previews).
```
blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json --mode preview --handles 12
%B% -b scene.blend -P tools\blerobx_tools\render_shots.py -- edit.json --mode final
```

**`render_queue.py`** - overnight-safe: one Blender per shot, restarts a crashed shot, prints s/frame and time left, can build the mp4 at the end. Plain Python.
```
python3 tools/blerobx_tools/render_queue.py scene.blend edit.json --mode final --video MyStory_final.mp4
py tools\blerobx_tools\render_queue.py scene.blend edit.json --mode final --video MyStory_final.mp4
```

**`make_edit.py`** - frames + black + title cards (+ sound) -> one H.264 mp4 (BT.709).
```
python3 tools/blerobx_tools/make_edit.py edit.json --renders renders/preview --out MyStory_preview.mp4
py tools\blerobx_tools\make_edit.py edit.json --renders renders\final --out MyStory_final.mp4 --audio sound\mix.wav
```

**`encode_upload.py`** - upload files: YouTube 1080p, 1440p (upscale = better YouTube codec), Shorts/Reels 1080x1920, correct BT.709 colour tags.
```
python3 tools/blerobx_tools/encode_upload.py MyStory_final_sound.mp4
py tools\blerobx_tools\encode_upload.py MyStory_final_sound.mp4 --only 1080,short
```

**`jobs.py`** - runs any long tool **in the background** with a progress log (`blerobx_jobs/<job>/log.txt`, `progress.json`: frames done, s/frame, ETA). Closing the window or a BlenderMCP time-out does not stop it.
```
python3 tools/blerobx_tools/jobs.py start --blend scene.blend -- render_shots.py edit.json --mode final
python3 tools/blerobx_tools/jobs.py status
py tools\blerobx_tools\jobs.py start -- render_queue.py scene.blend edit.json --mode final
py tools\blerobx_tools\jobs.py wait --timeout 60
```
Also: `jobs.py tail -n 40`, `jobs.py list`, `jobs.py stop` (finished frames stay; run again to continue).

### Sound

**`mix_sound.py`** - the v12 mixer: cue list + sound folder -> one WAV, optional mux under a video (exact length, no dropped frames). `--check` prints warnings only. For the v4 method use `tools/sound/`.
```
python3 tools/blerobx_tools/mix_sound.py sound/cues.json --sounds sound/sfx --video MyStory_preview.mp4 --video-out MyStory_preview_sound.mp4
py tools\blerobx_tools\mix_sound.py sound\cues.json --sounds sound\sfx --video MyStory_preview.mp4 --video-out MyStory_preview_sound.mp4
```

**`gemini_review.py`** (optional) - forwards to `tools/sound/gemini_review.py`. Gemini watches + listens to your video and writes a review. Needs your own free key in the environment variable `GEMINI_API_KEY` (never paste it into a file you share). Check its claims against the picture: it can invent things.
```
python3 tools/blerobx_tools/gemini_review.py MyStory_preview_sound.mp4 --rules rules.txt
py tools\blerobx_tools\gemini_review.py MyStory_preview_sound.mp4 --rules rules.txt
```

### Optional generators (`blerobx_tools/generators/`)

**`build_paper_card.py`** - a real paper card / note / poster: curl, fold, dog-ear, 2.5 mm edge, sheen, light through the paper, Flutter/CurlMore/Pinch shape keys, optional glow (`glowmul` node).
```
blender -b scene.blend -P tools/blerobx_tools/generators/build_paper_card.py -- --name Card --tex-dir tex --glow --save
%B% -b scene.blend -P tools\blerobx_tools\generators\build_paper_card.py -- --name Note --front note.png --at 1,2,0.9 --save
```

**`make_paper_textures.py`** - paints the Toy Town card ("DON'T LOOK UP") and MISSING poster pictures. Plain Python + `pip install numpy opencv-python pillow`.
```
python3 tools/blerobx_tools/generators/make_paper_textures.py --out tex
py tools\blerobx_tools\generators\make_paper_textures.py --out tex
```

**`build_monster_eye.py`** - the monster eye: eyeball, slit iris with ember glow, glass cornea, lids with `narrow`/`closed` keys, used as instances in front of a camera (`--camera`) and/or in a moon (`--moon`). `--open-at` / `--lock-at` key the v12 performance. Missing pictures are painted by the script.
```
blender -b scene.blend -P tools/blerobx_tools/generators/build_monster_eye.py -- --camera S17 --lock-at 1484 --moon EyeMoon --open-at 865 --save
%B% -b scene.blend -P tools\blerobx_tools\generators\build_monster_eye.py -- --camera S17 --tex-dir tex_eye --save
```

**`make_eye_textures.py`** - the full 2048 px eye pictures (`pip install numpy opencv-python scipy`).
```
python3 tools/blerobx_tools/generators/make_eye_textures.py tex_eye
py tools\blerobx_tools\generators\make_eye_textures.py tex_eye
```

**`draw_faces.py`** - draws the 20 toy faces (Pillow). Change the numbers in it to make your own set, then `build_r6_character.py --faces my_faces`.
```
python3 tools/blerobx_tools/generators/draw_faces.py --out my_faces
py tools\blerobx_tools\generators\draw_faces.py --out my_faces
```

Helpers used by the others (do not run them): `_common.py`, `_render.py`, `editlist.py`, `launch.sh`, `launch.bat`.

---

## 4. Via BlenderMCP (Claude drives your open Blender)

A BlenderMCP "execute code" call stops after about **80 seconds**. Quick things run inside Blender; anything long
(renders, a whole edit) goes to a background job, and Claude checks it with short calls.

```python
import sys
TOOLS = r"/full/path/to/blerobx/tools/blerobx_tools"     # Windows: r"C:\...\tools\blerobx_tools"
if TOOLS not in sys.path: sys.path.insert(0, TOOLS)
import jobs

# quick (seconds): runs on the OPEN scene, exactly like the command line after "--"
jobs.run_tool("camkit.py", "--role CU --hero HERO --start 650 --end 699 --phase dread --marker")
jobs.run_tool("check_glitches.py", "--frames 600-700")
jobs.run_tool("stills.py", "--shots 650:CU_650 --percent 50")          # a few stills: fine inside 80 s
jobs.run_tool("stills.py", "--video-times 32.7 --edit edit.json")      # what the VIDEO shows at 32.7 s

# long: a second Blender in the background (unsaved changes are saved to a copy next to the file first)
job = jobs.start("render_shots.py", "edit.json --mode preview")
jobs.status(job)      # call again in later MCP calls: frames done, s/frame, ETA, last line
jobs.tail(job, 20)    # last log lines
# jobs.wait(job, timeout=60) waits up to 60 s in one call; jobs.stop(job) stops it
```
Python modules can also be used directly: `import camkit; camkit.make_shot("CU", 650, 699, hero="HERO", phase="dread")`,
`import fix_glitches as fg; fg.smooth_range(["RIG_S16"], 595, 700, apply=True)`, `import props; props.make_grip("Card", "handR", frame=240)`.

---

## 5. The edit list (`edit.json`)

```json
{
 "fps": 24,
 "edit": [
  [1, 8, 46, "S01"],
  [2, 52, 92, "S02"],
  {"black": 40},
  {"title": "To be continued...", "frames": 72}
 ]
}
```
- `[shot, first frame, last frame, camera]` uses **real Blender frames**, both ends included. The finished video counts its
  own frames from 0 (time = frame / fps). `edit_map.py` converts between the two; `stills.py --video-frames` uses it. Leave out the camera to use the one the timeline markers pick.
- `{"black": n}` = n black frames. `{"title": "...", "frames": n}` = a white-on-black title (`"fade_in"`, `"fade_out"`, `"size"`, `"image"` optional).
- `blerobx_tools/edit_v12.json` is the real v12 cut: 20 shots, a 40 f black, a 48 f black and the title = 1424 frames = 59.33 s.
- The same file drives the render, the edit, the face check, the glitch check, the sound sync and check_frames.

---

## 6. Launcher settings (optional)

| setting | example |
|---|---|
| `BLENDER` / `FFMPEG` | full path, if they are installed somewhere unusual |
| `BLEROBX_RENDER_ARGS` | `--engine CYCLES --samples 32` or `--shots 5,6` |
| `BLEROBX_EDIT` / `BLEROBX_BLEND` / `BLEROBX_AUDIO` | another edit list / .blend / sound file |
| `BLEROBX_CUES` / `BLEROBX_SOUNDS` / `BLEROBX_VIDEO` / `BLEROBX_LOUDNESS` | for `mix_sound` (loudness e.g. `-16`) |

Mac: `BLEROBX_RENDER_ARGS="--shots 5,6" ./run_preview.command` - Windows: `set BLEROBX_RENDER_ARGS=--shots 5,6` then `run_preview.bat`.
You can also drag a `.blend` onto a launcher, or give `scene.blend edit.json sound.wav` after it. (The old `TOYTOWN_*` names still work.)

---

## 7. When something goes wrong

| message | what to do |
|---|---|
| `Blender not found` | install Blender 5.2+, or set `BLENDER` to its full path |
| `ffmpeg was not found` | Mac: `brew install ffmpeg`. Windows: `winget install Gyan.FFmpeg`, then open a **new** window |
| `missing frames` | run the render again; it continues where it stopped |
| `hero lock FAIL` | something on the hero changed. Undo it. Only run `hero_lock.py -- save` again if you want the change |
| pink surfaces | a texture is missing: File > External Data > Find Missing Files (or Pack Resources before you move the .blend) |
| `CHECK - feet slide` | another layer moves the body; run `walk.py -- --verify A-B` and look at the frames it names |
| `NOTE ... capped to 0.50 m` | camkit limited a push on a far subject. Fine for most shots; `--max-dolly` to change |
| `PROBLEM: 1421 frames, expected 1424` | the sound was muxed with `-shortest`; mux again with `mix_sound.py --video-out` (exact length) |
| a still is black or shows the wrong moment | you gave a VIDEO frame where a REAL frame was wanted. Use `--video-frames` / `--video-times`, or check with `edit_map.py` |
| BlenderMCP call "timed out" | the work may still be running inside Blender. Long work: `jobs.start(...)`, then `jobs.status()` |
| `LESSON:` lines from `mix_sound` | a known mistake (many quiet effects, no music, voices). Fix it, or know why you keep it |

## 8. Known limits

- `walk.py`: flat ground, straight lines, R6 toy sizes. `acting.run()` is a cycle, not foot IK: use it in wide or medium shots.
- `camkit.py`: GROUND / WALK-FRONT / SKY-LONG measure height from his feet, so build them while he stands.
- `check_glitches.py` watches object origins, not every vertex.
- Building a character links the face pictures from the skill's `faces/` folder. Use File > External Data > Pack Resources before you move the .blend.
- Windows: the launchers do not stop the PC from sleeping. Set Sleep to "Never" for long renders.
- Tested headless with Blender 5.2.2 (the `bpy` module) on Linux, WORKBENCH renders, plus the real v12 file. The `.bat`
  launchers were checked by the tests (paths, line ends) but not run on a real Windows PC.

## 9. Tests

From the skill folder: `python3 -m pytest tests -q`. Tests that need Blender run when `import bpy` works
(`pip install bpy==5.2.*`); they start Blender through `tests/blender_shim.py`, like the launchers do.
`BLEROBX_V12_BLEND=/path/to/toy_v12_rough.blend` also runs the tools on the real v12 file.
