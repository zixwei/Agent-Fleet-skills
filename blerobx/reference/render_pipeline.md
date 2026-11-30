# BleRobx: render and edit pipeline

<!-- Sources: the BleRobx render tools (stills.py, render_shots.py, render_queue.py, jobs.py, make_edit.py,
  check_frames.py, encode_upload.py, lighting_kit.py setup_render); the older Toy Town render, edit and encode
  scripts and the final v12 assembly (not shipped); render times on the creator's MacBook M2 Max;
  examples/edit_v12.json (20 shots + 2 blacks + title = 1424 f = 59.333 s at 24 fps). -->

## Bottom line

1. **Stills first.** Render the first, middle and last frame of every shot (plus every swap ±1) at preview size, show them, and wait for an OK. Only then render the film.
2. **Preview = EEVEE 960×540, 16 samples, JPEG. Final = EEVEE 1920×1080, 64 samples, PNG.** Never 4K. Final takes ~8–15 s per frame on an M2 Max.
3. **Frames, not video.** Each shot renders into its own folder of PNG frames with the real Blender frame numbers. A crash loses one frame; run the same command again and it resumes.
4. **Long renders run as a separate background Blender, and you check on them.** Never inside the live Blender session (BlenderMCP calls time out after ~80 s).
5. **The edit list is the single truth.** `make_edit.py` glues shots + black + title with ffmpeg. Then check the frame count with `check_frames.py`: v12 must be **1424 frames**. An ffmpeg `-shortest` once cut 3 frames off the end.
6. **Tools take REAL Blender frames** (the scene timeline, 1–1989 in the starter), not video frames (0–1423 of the cut). Convert with `edit_map.py` or `stills.py --video-frames / --video-times`. v12 example (video frames from 0): video frame 785 = real 950 on S16; video 819–869 = S17 real 1484–1534.

## 0. The rulebook: number, why, tool

| # | rule | number | why (complaint or problem it fixed) | tool |
|---|---|---|---|---|
| 1 | stills before any final render | first / middle / last of each shot + every prop, face and light change ±1 | standing rule "show stills first"; the 2-minute version was rejected after the work was done ("I only like v12") | `stills.py` |
| 2 | 1080p, never 4K | 1920×1080, 24 fps | standing rule "1080p is enough"; 4K = 4× the time for no gain on YouTube/Shorts | `render_shots.py --mode final` |
| 3 | preview settings | EEVEE 50 % (960×540), 16 samples, JPEG 90, motion blur off | fast enough to check every shot (~1–3 s/frame) | `render_shots.py` (preview is the default), `stills.py` |
| 4 | final settings | EEVEE 100 %, **64 samples**, PNG 8-bit RGB, motion blur 0.5 | the approved v12 final (~8–15 s/frame on M2 Max) | `render_shots.py --mode final` (EEVEE 64 samples by default); `lighting_kit.py -- render final --save` for the full preset |
| 5 | one folder of frames per shot | `renders/<mode>/shotNN/f_####.png`, real Blender frame numbers | resume after a crash; the edit reads frames by number | `render_shots.py` |
| 6 | render only the frames the edit uses | v12: 1264 of the scene's 1989 frames (the other 160 are black + title) | saves ~35 % of the render time | `render_shots.py edit.json` |
| 7 | one shot = one batch = one setting | never mix frames from two presets in one shot | a visible seam inside shot 5 (src 264/265) from two render batches | `render_shots.py` per shot |
| 8 | camera locked per shot | marker camera bindings switched off in memory | stray markers switched cameras mid-shot (S17@984 …) | `render_shots.py`, `stills.py` |
| 9 | hero checked before rendering | render stops if the hero changed | "why u change the character" | `render_shots.py` reads `hero_lock.json` |
| 10 | long renders detached + polled | separate `blender -b` process; poll its log / frame count every few minutes | BlenderMCP calls time out after ~80 s and a render inside the live session freezes the window | `jobs.py`, `render_queue.py`, §4 |
| 11 | audio never shortens the picture | mux with `apad` + `-t <frames/fps>`, never `-shortest` | the v12 final lost 3 frames (1424 → 1421) because the audio ended early | `make_edit.py --audio` |
| 12 | check the frame count of every output | `ffprobe -count_frames` = edit list total (1424) | the 3 lost frames were only found by counting | `check_frames.py`, §5.4 |
| 13 | BT.709 colour on every encode | `out_color_matrix=bt709`, tags 1/1/1, limited range | ffmpeg defaults to BT.601 for RGB input = shifted, washed-out colours | `make_edit.py`; §6 for uploads |
| 14 | glitch scan before stills, rough and final | every JUMP / SPIKE / FLIP / FLICKER / CAMSWITCH line fixed | one-frame glitches at 0:07 / 0:08 / 0:29 | `check_glitches.py`, `glitch_checklist.md` |

## 1. Stills first (the review gate)

```
blender -b scene.blend -P tools/blerobx_tools/stills.py -- --frames 100,250,700
blender -b scene.blend -P tools/blerobx_tools/stills.py -- --shots 100:S03,250:S05,700:S14 --out //stills_v13
blender -b scene.blend -P tools/blerobx_tools/stills.py -- --frames 640,641,642 --camera S11 --percent 100 --samples 64
```

- Default: EEVEE, 50 % (960×540), JPEG, saved in `stills/` next to the .blend as `f_0100_S03.jpg`. The .blend is never saved.
- `--frames` / `--shots` are **real Blender frames**. For a frame or time of the finished video, use `--video-frames` / `--video-times` (it reads the edit list).
- **Which frames:** first, middle and last frame of every shot; every prop swap, face swap and light change −1 / 0 / +1; the last frame of every push (focus check).
- **Look at them small (phone size) AND big.** Events must read on a phone.
- For a look check (grain, bloom, fog), render 2–3 frames at 100 % and 64 samples. Preview size hides grain and halos.
- **Judge only real stills, never the viewport.** The viewport (Solid or Material Preview) does not show the compositor look, the volumes or the final light.
- Show them to the creator and **wait for an OK** before the rough or final render.

## 2. Preview vs final settings

| setting | draft (blocking) | **preview** (stills, rough cut) | **final** |
|---|---|---|---|
| engine | EEVEE | EEVEE | EEVEE (Cycles possible, below) |
| size | 25 % (480×270) | 50 % (960×540) | **100 % (1920×1080)** |
| samples | 4 | 16 | **64** |
| raytracing | off | on | on |
| volumes | tile 16, 16 samples | tile 16, 32 samples | tile 8, 32 samples |
| shadow resolution | 0.5 | 0.5 | 1.0 |
| motion blur | off | off | on, shutter 0.5 |
| file | JPEG 90 | JPEG 90 | PNG 8-bit RGB, compression 15 |
| speed on M2 Max | < 1 s/frame | ~1–3 s/frame | **~8–15 s/frame** (v12: ~1,300 frames in ~3 h at the fast end) |

- `lighting_kit.setup_render("draft" | "preview" | "final")` sets all of these at once.
- **Samples:** `render_shots.py --mode final` renders EEVEE at **64 samples** unless you give `--samples` (the v12 file itself is saved at 16 for fast previews). It keeps the .blend's other settings; run `lighting_kit.py -- render final --save` first if you want the whole final preset (volumes, shadows, motion blur).
- Slowest shots are the ones with the camera inside fog (volumes cost by screen area) and the red-flood shots.
- **Workbench** (`--engine WORKBENCH`): ~0.1–0.3 s/frame, solid grey. Good for an animatic or a timing check, useless for the look.

**Cycles alternative** (`setup_render("final", engine="CYCLES")`): 64 samples, adaptive threshold 0.03, OpenImageDenoise, persistent data on. ~45–60 s/frame on an M2 Max = one night for the film. The older pipeline also used: light tree on, animated seed on, bounces 8 / diffuse 3 / glossy 3 / transmission 8 / volume 0, clamp indirect 5; for dark, volume-heavy shots (v12 shots 9, 13, 16, 19) 128 samples at threshold 0.02 if noise flickers. Cycles has ~11 s of fixed overhead per frame (scene sync, textures, displacement), so persistent data matters. Risk: with persistent data on, a 1-frame face or decal swap can show the old texture; test-render a swap frame.

## 3. Rendering the shots

```
blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json --list
blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json
blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json --mode final
blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json --mode final --shots 5,6
```

- **Output:** `<folder of the .blend>/renders/<mode>/shot05/f_0230.png` (real Blender frame numbers).
- **Resume:** frames that exist are skipped (Blender "no overwrite" + placeholders). Empty 0-byte files left by a crash are deleted first. Just run the same command again. `--redo` renders again.
- **Camera:** the edit list's camera for each shot; marker bindings are switched off in memory so the camera cannot switch mid-shot.
- **Hero lock:** if `hero_lock.json` is next to the .blend, the hero is checked first and the render stops if he changed.
- **Handles:** `--handles 12` adds 12 frames before and after each shot (for re-timing in an editor). Keep 0 for the final.
- **Speed log:** `renders/<mode>/render_log.json` keeps seconds per frame per shot.
- Each shot renders as ONE animation job (EEVEE compiles shaders once per Blender start; ~3× faster than frame by frame).
- On a Mac it keeps the computer awake (`caffeinate`) while rendering.

## 4. Long renders: run detached, then poll

A final takes hours. Start it as its own background Blender, then check on it. **Easiest (Mac and Windows):**
```
python3 tools/blerobx_tools/jobs.py start --blend scene.blend -- render_queue.py scene.blend edit.json --mode final
python3 tools/blerobx_tools/jobs.py status          # frames done, s/frame, ETA (call again later)
```
`render_queue.py` runs one Blender per shot and restarts a crashed shot. `jobs.py tail`, `wait`, `stop` also work. By hand:

**Why:** a BlenderMCP call times out after ~80 s. A render started inside the live Blender session freezes the window and the MCP connection dies. In Claude Code, a terminal command also has a time limit.

**Before you start:** save the .blend. The background Blender reads the file on disk, not the open scene.

**Mac (Terminal):**
```
cd /path/to/MyStory
nohup caffeinate -i /Applications/Blender.app/Contents/MacOS/Blender -b scene.blend -P tools/blerobx_tools/render_shots.py -- edit.json --mode final --samples 64 > renders/final_log.txt 2>&1 &
tail -n 5 renders/final_log.txt                 # check (run again later)
ls renders/final/shot05 | wc -l                 # frames done in one shot
```

**Windows (PowerShell):**
```
cd C:\path\to\MyStory
Start-Process -FilePath "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -ArgumentList '-b','scene.blend','-P','tools\blerobx_tools\render_shots.py','--','edit.json','--mode','final','--samples','64' -RedirectStandardOutput renders\final_log.txt -RedirectStandardError renders\final_err.txt -WindowStyle Hidden
Get-Content renders\final_log.txt -Tail 5                       # check (run again later)
(Get-ChildItem renders\final\shot05\f_*.png).Count             # frames done in one shot
```
Stop sleep while it renders: `powercfg /change standby-timeout-ac 0` (set it back after, for example `powercfg /change standby-timeout-ac 30`). Laptops with two GPUs: Windows Settings → System → Display → Graphics → Blender → High performance.

**From inside Blender through BlenderMCP** (returns at once; works on Mac and Windows):
```python
import bpy, os, subprocess, sys
bpy.ops.wm.save_mainfile()                               # the background render reads the saved file
blend = bpy.data.filepath
root = os.path.dirname(blend)
tool = os.path.join(root, "tools", "blerobx_tools", "render_shots.py")   # change to where the tools are
edit = os.path.join(root, "edit.json")
os.makedirs(os.path.join(root, "renders"), exist_ok=True)
log = open(os.path.join(root, "renders", "final_log.txt"), "w")
kw = dict(stdout=log, stderr=subprocess.STDOUT)
if sys.platform == "win32":
    kw["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
else:
    kw["start_new_session"] = True
subprocess.Popen([bpy.app.binary_path, "-b", blend, "-P", tool, "--", edit, "--mode", "final", "--samples", "64"], **kw)
print("render started; log:", log.name)
```
Then poll with short calls: read the last lines of the log, or count the files in each shot folder. Each call stays well under the timeout.

**Rules for long renders**
- One shot per Blender run is the safest (a crash only kills one shot). `render_queue.py` does exactly this, retries a crashed shot twice (`--retries`) and warns when frames get 20 % slower than at the start (heat).
- Keep the computer on power, on a hard surface, other GPU apps closed (browser video, editors). Don't edit in Blender while it renders.
- Keep textures at 2K for toys (Mac unified memory is shared; big textures slow everything).

## 5. Edit, title card, sound, frame count

### 5.1 The edit list

```json
{ "fps": 24, "edit": [
    [1, 8, 46, "S01"],                       shot 1 = Blender frames 8..46 through camera S01 (39 frames)
    {"black": 40},                           40 frames of black
    {"title": "To be continued...", "frames": 72, "fade_in": 12},
    {"title": "", "image": "my_card.png", "frames": 48}
]}
```
- Frames are REAL Blender frame numbers, both ends included. v12 = 20 shots (1264 f) + black 40 + black 48 + title 72 = **1424 f = 59.333 s**.
- Render, edit, sound sync and QA all read the same file.

### 5.2 Glue it

```
python3 tools/blerobx_tools/make_edit.py edit.json --renders renders/preview --out MyStory_rough_v1.mp4
python3 tools/blerobx_tools/make_edit.py edit.json --renders renders/final --out MyStory_final_v1.mp4 --audio mix.wav
```
Windows: `py` instead of `python3`. No Python? `blender -b --factory-startup -P tools/blerobx_tools/make_edit.py -- edit.json --renders ...`.

- Each part (shot, black, title) is encoded the same way (H.264, CRF 16, yuv420p, BT.709 tags, 24 fps), then joined with the ffmpeg concat demuxer and `-c copy` (no second encode).
- It checks every frame first and stops on a missing frame (`--allow-missing` holds the previous frame instead).
- **Title card:** white text on black, text height 5.5 % of the picture height, centred (Pillow if installed, else ffmpeg draws it). v12 ends: black 48 f, then "To be continued..." 72 f. A slow fade-in (`fade_in`) reads better than a pop. Text must be readable on a phone. No small error-looking text in the corners.

### 5.3 Sound onto the picture (no re-render)

- The sound mix is made last, on the approved edit (`sound_design.md`). It is put onto the finished video without re-encoding the picture (`-c:v copy`).
- **Never use `-shortest`.** The v12 final assembly muxed with `-shortest`; the audio was a hair shorter than the picture, so ffmpeg cut the video to 1421 frames (3 lost). Fix used since: pad the audio and cut to the exact length:
  `-af apad -t 59.3333` (= 1424 / 24). `make_edit.py --audio` does this.

### 5.4 Check the frame count (every output)

```
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,width,height,r_frame_rate -of csv=p=0 MyStory_final_v1.mp4
```
Expect `1920,1080,24/1,1424` for v12 (your film: the total from `render_shots.py --list`). Also check: duration = frames / 24, audio 48 kHz present, colour tags bt709.
Or simply: `python3 tools/blerobx_tools/check_frames.py MyStory_final_v1.mp4 --edit edit.json` (needs ffprobe, which comes with ffmpeg).

## 6. Upload encodes (YouTube and Shorts)

The make_edit file is already a good upload. `encode_upload.py` makes the upload files below in one go (`--only 1080,short`). For a graded master from DaVinci Resolve / Premiere (ProRes), the same by hand (one line each, Mac and Windows):

```
ffmpeg -i MASTER.mov -vf "scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" -c:v libx264 -preset slow -profile:v high -pix_fmt yuv420p -crf 16 -maxrate 40M -bufsize 80M -g 12 -bf 2 -flags +cgop -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart UPLOAD_1080p.mp4
```
- **1440p upscale** (optional, costs no render time; YouTube then often uses its better VP9/AV1 tier, an unofficial trick): `scale=2560:1440`, `-crf 17 -maxrate 60M -bufsize 120M`.
- **Shorts / Reels 1080×1920:** from a 16:9 master, crop the centre `crop=ih*9/16:ih:(iw-ih*9/16)/2:0` then scale to 1080:1920 (softer). Better: frame for vertical from the start (camkit reads a 1080×1920 render size), or render a 1920×1920 square master (sensor fit Horizontal) and crop `crop=1080:1920:420:0`. Keep the action in the centre 56 % column; Shorts cover about the top 288 px and bottom 480–672 px with buttons and text.
- **Washed-out colours:** `out_color_matrix=bt709` is required (ffmpeg defaults to BT.601 for RGB input). ffmpeg 7.1+ also needs the `setparams` tags. Safari / QuickTime show BT.709 a bit lighter (player quirk): judge in Chrome or on YouTube.
- Install ffmpeg: Mac `brew install ffmpeg`; Windows `winget install Gyan.FFmpeg` (then open a new PowerShell window).

**Editing yourself in Resolve or Premiere (optional):** put the rough shot clips on track V1 with hard cuts at 100 % speed, black = gaps, titles and fades on V2. An older script made one ProRes clip per shot whose timecode = the Blender frame (frame 151 = 00:00:06:07), read the exported OTIO / EDL back into an edit list, and rendered only those frames ±1–2. The creator edits the rough himself before the final, so hand over the rough mp4 + the edit list + the cue list.

## 7. Render-time glitch checks

Full list: `glitch_checklist.md`. The render-side items:

1. `blender -b scene.blend -P tools/blerobx_tools/check_glitches.py -- --edit edit.json` → fix every JUMP / SPIKE / FLIP / FLICKER / CAMSWITCH line.
2. The first and last 3 frames of every shot: no 1-frame pop, no motion-blur smear (start the shot 2 f later if the first frames are blurred from the previous move), no leftover light, no red frame at the end (end the shot 1 f earlier or fix the key).
3. A teleport (hero jumps to z −50 for the black, a reset between shots) must be keyed CONSTANT on all channels, 1 f after the cut. A BEZIER teleport smears with motion blur (v10 src 1150–1152).
4. A multi-key LINEAR curve on a smooth move gives speed steps (v10 moon rise / S16 tilt). Use BEZIER auto-clamped.
5. Pink = missing textures. File → External Data → Report Missing Files; keep `textures/` next to the .blend or Pack Resources.
6. The tools set the output path themselves. A path left in the file can point at a folder on another computer.
7. Never mix render settings inside one shot. If you change samples, re-render the whole shot.
8. A script that changes the scene must refuse to run twice (guard flag, `workflow.md` §7): a timed-out MCP call can send the same code twice.
9. Re-render only the frames a fix touched, in ONE batch per shot (v10 fix list: src 184–248, 256–288, 607–686, 1023–1048, 1107–1151), preview stills first.

## 8. Mac and Windows quick table

| job | Mac | Windows |
|---|---|---|
| Blender path | `/Applications/Blender.app/Contents/MacOS/Blender` | `"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"` (in PowerShell put `&` in front) |
| Python for make_edit | `python3` | `py` |
| run detached | `nohup … > log.txt 2>&1 &` | `Start-Process … -RedirectStandardOutput log.txt -WindowStyle Hidden` |
| watch the log | `tail -n 5 log.txt` | `Get-Content log.txt -Tail 5` |
| keep awake | `caffeinate -i` (render_shots does it) | `powercfg /change standby-timeout-ac 0` |
| GPU | EEVEE uses Metal automatically; Cycles: Metal | EEVEE uses the GPU that runs Blender; force the NVIDIA/AMD card; Cycles: OptiX (RTX), CUDA, HIP (AMD), oneAPI (Intel Arc) |
| ffmpeg | `brew install ffmpeg` | `winget install Gyan.FFmpeg` |
| tool paths | `tools/blerobx_tools/x.py` | `tools\blerobx_tools\x.py` (forward slashes also work) |
