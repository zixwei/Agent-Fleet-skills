# Glitch checklist — BleRobx

<!-- Sources: the team's glitch, critic, continuity and build reviews of each Toy Town version (not shipped), the render-risk
     notes, and our inspection of v12.blend (leftover markers, output path, external images, text-block flags).
     Section G = the BleRobx specialist reviews (characters.md, faces.md, camera.md, lighting_look.md).
     Section H = the v4 sound pass (sound_design.md). Section I = live work through BlenderMCP. -->

## Bottom line

Most "it looks off / AI-ish" moments in our versions came from a short list of mistakes that repeat.
Before every render:

1. Run `check_glitches.py` on the .blend.
2. Render the frames around every cut and every swap (prop swap, face swap, light change).
3. Look at them in order.

The viewer only needs one bad frame to feel it.

## The list (what went wrong → how to catch it → fix)

### A. One-frame pops
| # | what happened | catch it | fix |
|---|---|---|---|
| A1 | face popped for 1–2 frames (src 184–186 in v10; blink frames left in the wrong place) | `check_glitches.py` FACE / `face_rules.py -- check` | key the face CONSTANT; remove stray keys |
| A2 | head snapped up 0.315 rad in one frame (v10 src 191–192) | `check_glitches.py` JUMP/SPIKE (`--objects` add P_neck; `--turn-deg` threshold) | add in-between keys (anticipation → move → settle), or `fix_glitches.py slow` |
| A3 | a light from a dropped shot stayed keyed (CardWarm7, e223) → warm flash | list every light whose energy changes in a shot; each change needs a reason | key it 0 for the whole range it isn't used |
| A4 | hero snapped to front-lit for one frame (LiftBeam came on at the cut) | step through light energies frame by frame | fade lights over 8 f (e.g. 1091–1099), never on the cut frame (5–8 f in) |
| A5 | one red frame at the very end of a shot (v8 e693) | render the last 3 frames of every shot | end the shot 1 frame earlier, or fix the key |
| A6 | card glow on-off-on in 2 f (src 571–573) | — | keep only if the sputter is meant; then make it slower |

### B. Card / prop problems
| # | what happened | catch it | fix |
|---|---|---|---|
| B1 | falling card flipped ~150° per frame through the fingers at the catch (rot Z wrapped 6.72 → −0.756) | `check_glitches.py` FLIP (> 180° between keys) + JUMP | unwrap rotations / use quaternion slerp; pre-turn the card 1 f before contact |
| B2 | 1-frame stall at the swap (CardFall 1 f ahead of Card) | render the swap frame and the frames on each side | copy Card's world matrix onto CardFall on the swap frame(s) |
| B3 | card floated 46–52 mm beside the hand ("held like a cap") | stills of every card shot | grip spec in `characters.md` (card edge 50 mm into the claw) |
| B4 | a hidden Track-To constraint forced the card to face the head every frame, so its rotation keys did nothing | list the constraints on Card / CardGrip | mute it |
| B5 | card in the hand AND the card on the ground both visible (CardGround from 1086 in v10) | render the slip frame ±2; list hide_render keys of Card, CardFall, CardGround | key hide_render: Card off and CardGround on at the slip frame (v12: 1609) |
| B6 | card tilt and size differed between insert 6 and insert 15 | put the two inserts side by side | use ONE INSERT setup (`camkit.py --role INSERT`); hold the arm pose the same at both cut frames |

### C. Camera problems
| # | what happened | catch it | fix |
|---|---|---|---|
| C1 | **marker cameras**: old timeline markers stayed in the file and switched the camera (v12 still has S17@984, S18@996, S19@1056, S20@1164 next to the real N17@1484 …) | `check_glitches.py` CAMSWITCH (camera change mid-shot); also read the marker list | delete or move leftover markers; when rendering stills or overrides, set the camera explicitly (`render_shots.py` does) |
| C2 | 180° jumps: CUs 11 and 18 from the east side (v8); the lamp insert S10 from the east (v12) | `camera.md` (180° rule); `camkit.py` warns when a camera is on his LEFT | mirror the camera to the hero's right side |
| C3 | zoom inside a shot (lens keyed 44→46 mm, 23 %/s); pushes that stop mid-shot | look for lens keys inside a shot | dolly the rig instead; linear to the cut |
| C4 | an insert tilting 62 px/s (S15) | measure, or play at full speed | locked or ≤ 10 px/s |
| C5 | roll drift −4.6° in a calm reveal (S16) | check roll at the first and last frame | ≤ 1° |
| C6 | blurred opening frames on shot 6 (motion blur from the previous move) | look at the first 2 frames of each shot | start the shot 2 f later (handles) |
| C7 | the black shot showed the scene | — | v12 uses a camera named BLACK with clip start 900 m, so it renders pure black |

### D. Motion problems
| # | what happened | catch it | fix |
|---|---|---|---|
| D1 | motion-blur smear: the hero jumped to z −50 with BEZIER keys (src 1150–1152 in v10) | `check_glitches.py` JUMP / SPIKE | key teleports CONSTANT on all channels, 1 f after the cut |
| D2 | dead stop / speed steps (a SINE ease-in key; LINEAR keys on the moon rise) | look at the speed graph | BEZIER auto-clamped; remove stray keys (`fix_glitches.py smooth` / `unstick`) |
| D3 | eye locked on in 2 f then froze for 11 f | — | darts every 4–8 f, settle ~12 f, hold with a tiny tremor |
| D4 | eyelids slammed in 5 f with no weight | — | v12: 6 f accelerating close (1746–1752; 4 f in the older source frames) + crack glow pulse |
| D5 | "buzzing" bodies (noise scale < 10 on P_body/arms) | look at the F-curve modifiers of P_body, arms and cameras (Graph Editor ▸ Modifiers) | scale 30–60, strength = amplitude / 0.33 |
| D6 | frozen holds (chest 100% still for whole shots) | — | idle breathing layer (`acting.Rig.breathe`, `characters.md`) |
| D7 | struggle moving on every single frame (frantic) | — | 3 jolts of 6–10 f + holds of 8–14 f |

### E. Things in the frame that shouldn't be
| # | what happened | catch it | fix |
|---|---|---|---|
| E1 | **red dot on the floor**: the puddle-eye prop (PuddleEye) showed as a red blob in shot 1 | look at every wide and ground shot at PHONE size | it is hidden in v12 (hide_render on PuddleEye/PuddleEye2); hide any prop you are not using |
| E2 | a red light visible before the moon was (story leak) | — | red comes from the moon direction and starts with the red flood (v12 src 686) |
| E3 | the lamp post was in the way of the pull | check stills at the start, middle and end of the pull | move the path or the post |
| E4 | parts going through each other (cornea poking through the lid, arms through the hoodie, hair into the head) | stills at extreme poses | fix with a driver or offset; arm yaw small (walk ARM_ARC 0.02) |
| E5 | practical lights inconsistent (sconces missing in 21, the barrel fire light staying on in the blackout) | a light on/off table per shot | key them with the story |

### F. Pipeline problems
| # | what happened | catch it | fix |
|---|---|---|---|
| F1 | **a script ran twice** and doubled a retime | every script checks a text-block flag first (v12 has `retimeV12`, `captureV11_state`, `actingV9_base.json`) | guard + save a backup .blend before each phase; `DRY_RUN = True` first |
| F2 | a seam inside a shot: frames from two render batches with different settings (src 264/265) | — | render each shot in ONE batch with one preset |
| F3 | missing textures render pink (paths pointed at another computer) | File ▸ External Data ▸ Report Missing Files | Pack Resources, or Make Paths Relative + keep the textures folder next to the .blend |
| F4 | the output path pointed at a folder on the maker's own computer (v12 still has one) | look at Output properties | the tools always set the output path themselves |
| F5 | stale face texture with Persistent Data + 1-frame swaps (Cycles risk) | test-render a face swap frame | turn Persistent Data off if you see it |
| F6 | a whole-file retime pushed a later shot past its marker | after any time insert, re-check markers vs the edit list | insert time with the guarded helper (it shifts keys, modifier ranges and markers together) |

### G. Found in the BleRobx reviews of v12 (fix them in new films)
| # | what happened | catch it | fix |
|---|---|---|---|
| G1 | faces changed every 5–15 f (median hold 14 f, 38 of 45 holds under 2 s) → "weird, changing a lot in 1 sec" | `face_rules.py -- check --edit edit.json` (min hold 48 f by default) | one face per story beat, held ≥ 48 f; `face_rules.py -- fix` |
| G2 | a face swapped while the head was still (9 cases), or a look-up face on a level head | `face_rules.py check` (still-body and look-up checks) | swap 1–3 f after a body move starts; look_up/dread_up only with the head ≥ 5° up |
| G3 | blinks inside scared / look-up faces (v12 276, 778) and 4.9 s / 9.1 s calm stretches with no blink | `face_rules.py check` | blink 18-19-18 only in calm faces, every 72–96 f |
| G4 | the barrel fire froze (keys ran out at src ~390) | `lighting_kit.py -- report A B` | `fire_flicker()` noise that never runs out |
| G5 | a dead light came back with no story reason (SignLight back at 180 W from S13) | report the lights per shot | once a light dies, it stays dead until the story turns it on |
| G6 | the S10 lamp dip left the lamp at ~62% across the cut, S11 starts at 100% | report the last and first frame of each shot | `flicker(..., restore_at=<next shot start>)` so the cheat is on purpose |
| G7 | after a push the face drifts out of focus (camkit v1) | look at the last frame of each push at full size | `camkit.py` (v2) focus empty on the head |
| G8 | every camera had the same shake phase | — | `camkit.py` seeds the phase from the camera name |
| G9 | footsteps 5 and 6 in the v12 mix were 6 f and 4 f late | `sync_events.py --edit edit.json` | put each cue 0 to +2 f after its event (fixed in `examples/example_cues_v12.json`) |
| G10 | a light or visibility change exactly on a cut frame | `sync_events.py` `oncut` lines | move it 5–8 f into the shot, or make sure the cut hides it |
| G11 | the inserts S06/S15 sat 0.36 m above his eyes and tilted 2–3.3 °/s | `camkit.py -- --measure CAM` | INSERT role: 1.0 m, +0.15 m, no tilt |

### H. Sound out of sync (v4 sound pass, measured on the rendered frames)
| # | what happened | catch it | fix |
|---|---|---|---|
| H1 | the "known" event times were wrong: steps 0.25 s early, the red flood 0.8 s early, the swallow and the slam 0.7 s apart, the sting before the glow peak | measure the picture: per-frame luma / redness / difference + labeled contact sheets (every 4 f, every 2 f in action) | place every cue on the measured EDIT frame (`examples/sync_events_example.json`) |
| H2 | a cue placed by the file's start, so the real hit landed late | analyse every file (onset, peak, transient list) | align onset for small foley, PEAK for big impacts, END for reverse swells / inhales |
| H3 | a sound for something that is not on screen (a card landing that is never shown) | read the event map notes | no cue without a picture event; a quiet flutter only while it is on screen |
| H4 | silence where something big happens, or dead silence on a mid-film black | section RMS check; listen at full speed | keep a bed under everything; dead silence only in the one planned gate before the scare |
| H5 | the AI listen review "heard" things that are not in the film | compare each claim with the frames | only act on claims you can see and measure |
| H6 | the creator: "sounds and video don't match", "thin, game-like" from 36 s | the ≥ 3 dB transient test within 0–60 ms of every key event | layer big moments by role (sub + body + detail + air), real recorded screams, perspective (far = darker + echo) |

### I. Live work through BlenderMCP
| # | what happened | catch it | fix |
|---|---|---|---|
| I1 | the same code ran twice after a timeout | the guard flag in a text block (`workflow.md` §7) | check the flag first in every changing snippet |
| I2 | a headless tool ran on the OLD saved file, so it missed the live changes | — | save the live file (`bpy.ops.wm.save_mainfile()`) before running any `blender -b` tool on it |
| I3 | a long render froze the Blender window and the MCP connection timed out | — | start renders as a separate background Blender process, not inside the live session |
| I4 | a viewport screenshot looked fine but the render did not (EEVEE vs Solid view) | — | judge only real stills from `stills.py`, never the viewport |

## How to check (order)

1. `check_glitches.py -- --edit edit.json` → read the report. Fix every line (`fix_glitches.py` repairs the common ones: `smooth`, `slow`, `unstick`, `hold-cut`, `euler`, `unflicker`; it only prints until you add `--apply`).
2. `face_rules.py -- check --edit edit.json` (min hold 48 f is the default) → no face run under 48 f except blinks and one deliberate shock swap.
   Then `hero_lock.py -- check`.
3. `stills.py` → for every shot, render the first, middle and last frame, plus every prop swap / face swap / light-change frame ±1. Use EEVEE at 50%. Frames are real Blender frames (`--video-frames` for frames of the cut).
4. Look at the stills small (phone size) AND big.
5. Rough render, then watch it twice at full speed: once for picture, once only for cuts (first and last 3 frames of each shot).
