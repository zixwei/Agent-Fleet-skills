# Workflow — from idea to final 1080p (BleRobx)

<!-- Source tags used below:
  [EDIT]  examples/edit_v12.json (20 shots, 1424 f = 59.333 s at 24 fps)
  [NORMS] shot lengths and motion measured in the 3 reference films and v12
  [BEATS] story beats of the reference films, with % of runtime
  [P5] measured cut rules   [MP] the pacing summary   [M2] the 2-minute expansion notes (all team analysis, not shipped)
  [DRAFT] the first draft of this skill   [FB] the creator's feedback history   [BUILD] the v12 sound + render sessions
  [MEAS]  measured for this file (v12.blend text blocks, guard test, sync_events / mix_sound tests) -->

## 0. Bottom line

1. **Words before pictures, stills before renders.** Script → beat sheet → shot list → stills → OK → rough → sound → OK → final 1080p.
   Never skip a gate. "Show stills before the final render; 1080p, not 4K" is a standing rule [FB].
2. **Protect what works.** When a version is approved, freeze it. Change one thing at a time, and only with an OK.
   The 2-minute expansion was rejected ("I only like v12"), and a changed hero got "why u change the character" [FB].
3. **Every script is safe to run twice:** a guard flag, a backup and a dry run (§7). An earlier script was run twice and doubled a retime [M2].
4. **Slow is real, fast is fake.** Hold reactions, hold faces for 2 s, and use 15–16 f walk steps. "Too rushed" was the biggest complaint [FB].
5. **QA every time:** glitch scan, face rules, hero lock, stills at every swap, sound sync (§9). One bad frame is enough to read as "AI slop" [FB].

---

## 1. The pipeline and its gates

| # | step | what you make | tools | gate |
|---|---|---|---|---|
| 1 | idea + rule | one line: who, where, the rule, the twist | — | — |
| 2 | **beat sheet** | 8–12 beats with seconds (§2 templates) | — | **OK from the creator** |
| 3 | shot list | one line per shot (§3), named camera setups, lengths from §4 | — | — |
| 4 | build / reuse set + hero | location, props, hero. **Lock the hero** | `hero_lock.py -- save` | — |
| 5 | cameras | one rig per role, reused on every return | `camkit.py`, `lighting_kit.py` (look + lights) | — |
| 6 | blocking | walks, key poses, timing | `walk.py` | — |
| 7 | acting | faces, idle breathing, anticipation / overshoot | `face_rules.py -- check` | — |
| 8 | story lights + props | every light change and prop swap keyed with a reason | — | — |
| 9 | QA scan | glitch list, face list, hero check (§9) | `check_glitches.py`, `face_rules.py`, `hero_lock.py -- check` | fix all |
| 10 | **preview stills** | first / middle / last frame of every shot + every swap ±1 (real Blender frames; convert video frames with `edit_map.py` or `stills.py --video-frames`) | `stills.py` (EEVEE 960×540) | **OK from the creator** |
| 11 | rough render + edit | EEVEE preview of every shot, cut with black / titles | `render_shots.py`, `make_edit.py` | — |
| 12 | sound | measure the picture → event map → sounds picked by role → analyse every file → plan → mix → numeric checks → AI listen review → fix | `tools/sound/` (measure, analyse, `plan_to_blender.py` for a free mix in Blender's Video Sequencer, `check_sync.py`); optional: `mixer.py`, `gemini_review.py` | — |
| 13 | **rough cut with sound** | `rough_vN_sound.mp4` | Video Sequencer mixdown on the rough (optional: `mixer.py` muxes without re-render) | **OK from the creator** |
| 14 | final render | EEVEE 1920×1080, 64 samples (the default), PNG frames per shot | `render_shots.py --mode final` (or `render_queue.py` via `jobs.py`) | — |
| 15 | final edit + mux + file QA | `Name_final_vN.mp4` | `make_edit.py --audio mix.wav`, `check_frames.py` | done |

- **Time:** v12 final is EEVEE 64 samples at ~8–15 s per frame on an M2 Max. The 1,264 shot frames took ~3 hours at the fast end [BUILD].
  The renders resume when stopped: run the same command again.
- **The creator edits the rough himself** before the final render [FB]. Hand over the rough mp4 + the edit list + the cue list. Don't hand over only a final.

## 2. Story beat templates

### 2a. Horror (the tested one): v12, 59.3 s [EDIT, DRAFT]

| # | beat | v12 time | % of film | what must happen |
|---|---|---|---|---|
| 1 | calm walk | 0–3.3 s | 0–6 % | something moves on frame 1; normal night |
| 2 | clue | 3.3–7.8 | 6–13 % | MISSING poster "LAST SEEN LOOKING UP". The mystery points at the rule |
| 3 | the rule on a prop | 7.8–15.6 | 13–26 % | card flutters down, caught, "DON'T LOOK UP" (≤ 4 words), hero smirks |
| 4 | escalation | 15.6–21.4 | 26–36 % | 8 windows die, faster each time; the lamp dies on his face |
| 5 | black | 21.4–23.0 | 36–39 % | 40 f black + near-silence |
| 6 | the threat by light | 23.0–27.1 | 39–46 % | red floods in, the card glows. The monster is not seen yet |
| 7 | the choice | 27.1–29.2 | 46–49 % | slow dread look-up: he breaks the rule |
| 8 | reveal in 2 steps | 29.2–36.2 | 49–61 % | eye-moon rises (wide), then the ECU locks on at 34.1 s = the scare |
| 9 | consequence | 36.2–46.0 | 61–78 % | grab, struggle, yanked up, card falls, pulled in, the lids slam |
| 10 | aftermath + end | 46.0–59.3 | 78–100 % | empty street, the lamp back, push onto a poster with HIS face, eyes go red, black, "To be continued..." |

### 2b. Thriller / game of nerves: like Liar's Bar (66 s) [BEATS]
hook already moving (0 %) → a clue poster on the way in (4 %) → enter the place, cast intros (8–11 %) → **the stakes shown as props** (26 %) →
round 1 (29 %) → accusation "LIAR!" (41 %) → black 16 f (54 %) → an emotional prop reveal (watch with a photo, 58 %) → **first death, 1-frame flash** (63 %) →
rounds montage (69–71 %) → second accusation (76 %) → hold on the aftermath (78 %) → the truth (81 %) → final twist (94–96 %) → the winner's smirk, held (96 %) → end.
*Shape: the same scene repeats with a fixed insert (the card flip), and each round is shorter than the last.*

### 2c. Crime / drama: like Fugitive (111 s) [BEATS]
hook: police lights + a slow crane push (0 %) → a comic beat (6 %) → the character revealed in silhouette (8 %) → **first event** (26 %) →
a clue that "they know him" (38 %) → mid title slam (47 %) → the threat builds: boss yells, knife, gun (59–73 %) → **the emotional turn**, rain (78 %) →
the motive revealed by a prop (medical bill, 86–89 %) → the smirk returns (92 %) → cliffhanger: a slow push onto a card on the floor (92 %) → "To Be Continued" (97 %).
*Shape: action first, the WHY at the end. The last reveal is a prop, not words.*

### 2d. Action / dark comedy: like Ink Game "Red Light Green Light" (161 s) [BEATS]
chapter card (0 %) → normal world (2 %) → **first strange thing**, a slow 50 f doll head turn (11 %) → someone breaks the rule (17 %) → the rule's machine shown (19–20 %) →
**the rule demonstrated on SOMEONE ELSE** (24 %) → the death shown again, panic, black (26–37 %) → calm before, the hero's smirk (41 %) → escalation intercut every 2–3 f (57 %) →
the hero runs (59 %) → the rule strikes many (71 %) → near miss (89 %) → countdown climax (91 %) → saved at the last second (95 %) → 1-frame flash, aftermath portraits (96–100 %).

### 2e. Comedy (no measured ref, so this is a guide only)
normal world → the hero wants one small thing → a rule or obstacle on a prop → try 1 fails → try 2 fails bigger → **the reversal** (the obstacle wins in a surprising way) → a reaction held 1–2 s → a tag joke on the last frame.
Sound for comedy: the music STOPS for the joke and ONE exaggerated close sound lands it (the Fugitive donut bite).

### What all the refs share (use these in any genre) [BEATS, M2]
- Start **mid-action, with something wrong** in a normal place. The hook is in the first second.
- Show the rule **working on someone else** early, around 24 % in (Ink Game). In 60 s, a poster can do that job (v12).
- **Scare → relief → the real scare.** Escalations every 10–15 s, then every 3–5 s near the climax.
- Reveal the monster or the threat **in two steps** (far / partial, then close / frontal).
- Hold a death or the consequence for **2–10 s**. Don't cut away fast.
- End on a **slow push onto a prop** → black → "To be continued...". The last image rhymes with an early one (the v12 poster).

## 3. Shot planning

One line per shot:
```
SHOT | sec | picture (named camera setup) | in-world text | voice (if any) | SFX | music state
05 | 4.0 | MCU low 32 mm: card flutters down through the lamp cone, he catches it | — | — | flutter L→C, snap into hand | bed only
```
- **Name every camera setup by role** (camkit roles: CU, MCU, M-LOW, OTS, WIDE, INSERT, GROUND, THREAT ...) and **reuse the same setup** every time that role comes back.
  "Scene by scene not consistent" was a v8 complaint [FB]. `camkit.py --list` shows the roles.
- The camera stays on one side of the hero, so screen direction never flips. Lamp insert S10 was on the wrong side once [DRAFT].
- **One action per shot** in close-ups. **Something moves on the first frame** of every shot [P5].
- **The edit list is the single truth.** Shots are in REAL Blender frames: `[shot, first, last, camera]`, `{"black": n}`, `{"title": "...", "frames": n}`.
  Render, edit, sound sync and QA all read the same file.
- New beats are made by **inserting time** into the timeline (every light / prop / pose state holds automatically), never by rebuilding a shot [M2].

## 4. Pacing targets

### Shot length by beat type: measured in the refs [NORMS]

| beat type | median | middle half (IQR) | v12 example [EDIT] |
|---|---|---|---|
| calm | 53 f (2.2 s) | 41–85 f | shot 1 walk 39 f, shot 2 41 f |
| tense / dread | 50 f (2.1 s) | 29–74 f | shot 13 red flood 62 f, shot 14 look-up 50 f |
| scare / action | **12 f** (0.5 s) | 5–30 f | (v12 used 51–61 f scare shots: slower, approved) |
| aftermath | 42 f (1.75 s) | 24–64 f | shot 21 66 f |
| reveal | 85–135 f (3.5–5.6 s) | — | shot 16 moon rises 119 f |
| final push on a prop | — | — | shot 22 133 f |
| black mid-film | 16–34 f | — | 40 f (approved; use 16–40) |
| black at the end + title | 60–86 f + 84–108 f | — | 48 f + 72 f |

**Decision (shot length):** calm and dread shots 48–100 f, aim for about 60 f. Two measurements of the same refs disagree (pacing norms: calm 53, tense 50; camera bible: 61 / 65), and v12 (46 / 51) was called a bit rushed one version earlier, so we aim at the upper one. Scare shots: keep v12's slower 50–60 f scare shots unless the creator asks for fast attack cuts; never rush.

v12 overall: 20 shots, median 54.5 f, 59.3 s [EDIT]. The refs: Liar's Bar median 22 f, Fugitive 52 f, Ink Game first 2 min 51 f [NORMS].

### Waves: calm → tense → scare → aftermath [NORMS]
- The refs run **3–6 waves per 2 minutes**: calm 100–230 f → tense 140–370 f → scare 35–145 f → aftermath 50–220 f.
- Time share in the refs: calm 29–66 %, tense 27–42 %, scare 0–18 %, aftermath 0–14 %.
- v12 has **one wave** with 6 % calm, 49 % tense, 20 % scare, 14 % aftermath and 11 % black or title. It was approved as a 59 s Short.
- So: **≤ 60 s → one wave is fine. ~2 min → 3 waves**, about 30 % calm, 40 % tense, 15 % scare, 15 % aftermath, around 35 shots [NORMS].
- Before the big scare: 4–6 tense shots (300–450 f) of build, then the scare shot or a burst, then 1–3 aftermath holds of 46–123 f [NORMS].

### Motion timing (24 fps) [NORMS, DRAFT, FB]

| action | frames |
|---|---|
| walk step | 15–16 (18–20 when scared) |
| walk stop | 2 slow last steps (r8: ~18 then ~20 f), settle 6–8, hold 10–14 (v8 stopped in 4 f = "hit a wall") |
| glance / normal head turn / 45° body turn / 90° body turn | 6–8 / 10–14 / 14–18 / 24–28 (v12: 27) |
| dread look-up | 15–24 (v12: 15), eyes first 1.5–6 f, starts 10–14 f after the stimulus |
| startle | 2–3 f after the stimulus, then hold ≥ 15 f |
| reaction hold before a cut | ≥ 15 f (big ones 24–36) |
| face hold | **≥ 48 f (2 s)**, change only on a story beat (creator's rule) |
| blink | every 3–4 s, calm faces only |
| card catch | dip 3°, reach 13.5 f, the hand waits 12 f, contact → settled 12 f (v12 shot 5, `characters.md` §9.4) |
| struggle | 3 jolts of 6–10 f with holds of 8–14 f (not motion on every frame) |
| "too rushed" fix | retime the action 1.3–1.5× (v11 → v12) |

### Cutting rules [P5]
- The first action comes within 4 f of the cut.
- Cut **3–5 f into** a turn or an exit, **6–7 f after** a landing or catch, **on or 1 f after** a flash, and **before** a fall lands.
- **Never freeze mid-film.** Every hold has a slow push or drift plus a small event at least every 24 f. Full stills are allowed only at the end.
- **Escalate by speeding up.** v12 window gaps go 13 → 2 f (13, 11, 9, 6, 4, 4, 2). Shots shorten toward the scare (36 → 28 → 20 f).
- Make the shot before a scare **still and quiet for its last 8–12 f**, then cut on the hit.
- Events must read at **phone size**: the change must be at least twice the shot's normal motion.

## 5. Build order inside Blender

1. **Set:** reuse the location. Free assets only (Poly Haven, CC0) [FB].
2. **Hero:** build or reuse, then `hero_lock.py -- save`. From now on the hero's look never changes. Posing is free.
3. **Cameras:** `camkit.py` per role, with the handheld noise on. Push by moving the rig (never zoom the lens), keep moving at the cut [MP].
4. **Blocking:** `walk.py` for walks. Key poses at the beat frames. Faces later.
5. **Acting:** in order eyes → head → chest → hips, each 1–5 f after the one before. Idle breathing on every hold. Faces with CONSTANT keys.
6. **Story lights and props:** each change has a reason. Fade over ~8 f, never on the cut frame. Hide every prop you don't use (the "red dot on the floor" was an unused prop) [FB].
7. **QA scan** (§9) → **stills** → **OK** → rough render.
8. **Sound** last, on the approved rough edit (`sound_design.md`). Sync times are MEASURED from the rendered rough video, frame by frame, not guessed from the scene: in v4, "known" times were wrong by 0.2–0.8 s.

## 6. Versions, folders, backups

```
MyStory/
  scene/      MyStory_v12.blend            (the working file)    backups/  MyStory_v12_bak_<phase>_<date>.blend
  approved/   MyStory_v12_APPROVED.blend   (read-only copy of what the creator OK'd)
  edit/       edit_v12.json
  renders/    preview/shot05/f_0230.jpg ...   final/shot05/f_0230.png ...
  stills/     stills_v12/
  sound/      files/ (your own .wav files, never shared)   events_v12.json (measured)   analysis.json   plan_v4.py   mix_v4.wav
  review/     rough_v12_sound_gemini_review.md
  out/        MyStory_rough_v12.mp4   MyStory_rough_v12_sound.mp4   MyStory_final_v12.mp4
```
- **Version numbers only go up.** Picture (v12) and sound (cues v2) are versioned separately. The file name says both: `rough_v12_sound2.mp4`.
- **The approved file is never edited.** Copy it to `approved/` and make it read-only. New work happens in v13.
- **Back up before every phase script** (the guard below does it). Keep the last 3–5 backups.
- **Write one line per version** of what changed and why. That is how "what did v11 change?" gets answered in 5 seconds.
- **Paths are relative** (`//textures/...`). Make Paths Relative or Pack Resources before you move or share a .blend. Missing textures render pink [DRAFT].
- **Never put keys, private paths or other creators' videos** in a project you share (API key files, reference mp4s).
- **Never share licensed sounds.** Epidemic Sound files (and other paid library files) stay on the computer of the person who downloaded them. Share the plan and the cue list, not the audio files. The same for ElevenLabs files made on someone's account.

## 7. Guard flags: scripts that cannot run twice

An AI bridge (BlenderMCP) or a double click can send the same script twice. A script that shifts keys then does it twice: that is how a retime got doubled [M2].
v12 still carries its flags as text blocks: `retimeV12`, `captureV11_state`, `actingV9_base.json` [MEAS].
Every script that **changes** the scene follows this pattern (tested on a copy of v12.blend: dry run → apply with backup → a second run refuses) [MEAS]:

```python
import bpy, json, sys, time
from pathlib import Path
FLAG = "phase_walk_v13"                      # one unique name per script / phase
DRY_RUN = "--apply" not in sys.argv          # default = only print what would change

if FLAG in bpy.data.texts:                   # already done -> do nothing
    print(f"[guard] {FLAG} already applied:", bpy.data.texts[FLAG].as_string()[:80]); raise SystemExit(0)
if DRY_RUN:
    print("[guard] DRY RUN - would change ...  (run again with --apply)"); raise SystemExit(0)
blend = Path(bpy.data.filepath)
bak = blend.with_name(f"{blend.stem}_bak_{FLAG}_{time.strftime('%Y%m%d_%H%M')}.blend")
bpy.ops.wm.save_as_mainfile(filepath=str(bak), copy=True)   # backup BEFORE the change
# ... the change ...
bpy.data.texts.new(FLAG).write(json.dumps({"when": time.strftime("%Y-%m-%d %H:%M"), "what": "walk retime x1.4"}))
bpy.ops.wm.save_mainfile()
```
- **BlenderMCP can send the same code twice** (a retry after a timeout). Live code sent through `execute_blender_code` follows the same guard: check the flag first, change, then write the flag.
- **Read-only tools need no guard.** stills, check_glitches, face_rules check, hero_lock check, sync_events, mix_sound and gemini_review never save the .blend.
- To undo a phase, open its backup. Don't write a script that "reverses" another script.
- A flag goes with the file. If you copy the .blend, the copy knows what was done to it.

## 8. Protect what works (the rule behind every rejection)

- **The approved version is the base.** v12 is the base. The 2-minute version that rebuilt around it was stopped: "I only like v12" [FB].
- **Never change the main character.** Lock him (hero_lock). Check before every render [FB].
- **Add, don't replace.** New beats are inserted as new time. Approved shots keep their frames, cameras and acting.
- **One change at a time, shown as stills next to the approved frame.** The creator says yes or no per change.
- **No "while I'm here" fixes.** If you see a problem outside the task, list it and ask.
- **Keep what the creator liked even when the analysis says otherwise.** v12 has longer scare shots and less calm than the refs, and it was approved [NORMS, FB]. Measurements guide new work. They don't overrule an OK.

## 9. QA checklist (run before stills, before the rough, before the final)

**Picture**
- [ ] `blender -b scene.blend -P check_glitches.py -- --edit edit.json`: every JUMP / SPIKE / FLIP / FLICKER / CAMSWITCH line is fixed or explained.
- [ ] `face_rules.py -- check --edit edit.json --min-hold 48`: no face run under 2 s except blinks and one deliberate shock swap. Blinks only in calm faces.
- [ ] `hero_lock.py -- check`: PASS (the hero is unchanged).
- [ ] Stills of the first, middle and last frame of every shot + every prop swap, face swap and light change ±1 frame (real Blender frames). Look at them **small (phone) and big**.
- [ ] The first and last 3 frames of every shot: no 1-frame pop, no motion-blur smear, no leftover light.
- [ ] `sync_events.py`: read the `oncut` lines. A light or visibility change exactly on a cut frame is fine only if the cut hides it.
- [ ] Nothing goes through anything (arms, hair, the card, the cornea through the lid). Unused props are hidden. The camera stays on its side.
- [ ] Every hold is alive (breathing, drift). Nothing is fully frozen mid-film. No "buzzing" noise (noise scale ≥ 10).

**Sound** (details: `sound_design.md`)
- [ ] The event map comes from the locked edit (the approved rough or the final; same frames), measured on the rendered frames (cuts, light changes, contacts, hits, motion), each event with its edit frame.
- [ ] Every cue is placed by the file's real transient: onset for small foley, peak for big impacts, end for reverse swells and inhales.
- [ ] Nothing makes a sound that is not on screen (the card landing is never shown, so no landing hit). Nothing big happens in silence.
- [ ] Section levels: calm RMS −28 to −32 dB, scare / slam about −9 dB. The one planned silence gate is digital zero. Every key event has a ≥ 3 dB transient within 0–60 ms after its frame.
- [ ] Loudness −18 LUFS integrated (v4), peak ≤ −1 dBFS. (The simpler v12 mix was approved at −19; never hotter than −14.)
- [ ] The mix was built free in Blender (`plan_to_blender.py`); `mixer.py` (ffmpeg) is the optional route.
- [ ] Watch with sound at full speed twice: once for sync, once for feel. Optional (needs the viewer's own key): an AI listen review; check every claim against the picture (it has invented things that are not on screen).
- [ ] Every sound file is free for commercial use (or the viewer's own), and its source is in the credits list. No paid service was required.

**Final file**
- [ ] 1920×1080 (not 4K), 24 fps, H.264 yuv420p BT.709, AAC 48 kHz. The length equals the edit list (v12: 1424 f = 59.333 s).
- [ ] No missing frames (make_edit.py stops on holes unless `--allow-missing`; `check_frames.py` counts the output). No pink textures. No frames from two different render settings in one shot.
- [ ] The title card text is readable on a phone. No error-looking small text in the corners [FB].
- [ ] Played once on a phone, once on a big screen.
