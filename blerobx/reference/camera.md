# BleRobx: camera reference

<!-- Sources: measured from the approved v12 .blend and the v12 rough video with examples/edit_v12.json;
  the older Toy Town camera scripts (v9 camera rulebook, round-4 rebuild, v10 glitch fixes; not shipped);
  a camera "bible" measured on 160 shots of three reference films (Ink Game, Liar's Bar, Fugitive);
  the creator's feedback history. Tool: tools/blerobx_tools/camkit.py (camkit v2, 40/40 headless checks).
Units: Blender metres, Z up, 24 fps, 36 mm sensor. θ = degrees off the hero's facing, + = HIS RIGHT, 180 = behind him.
Screen positions are (x from left, y from top), 0..1. "px" = pixels at 640 px wide (the tracker's scale). -->

## Bottom line (read this if nothing else)

1. **One framing per role, reused.** One CU, one MCU, one insert, one master wide, one OTS per target. Cut back to exactly that framing every time.
2. **Stay on the hero's RIGHT side.** He looks, walks and gets pulled toward screen-RIGHT.
3. **Four lenses: 28 / 35 / 50 / 85 mm.** No zoom inside a shot. To push in, move the rig.
4. **Always slightly alive.** A slow linear push that is still moving on the cut frame, plus the "breath" wobble. Lock only for the threat and the aftermath.
5. **Hits shake the camera.** A 1–3 f jolt of 18–25 px, then ~4 px/f attack shake, then straight back to breath.
6. **The v12 framings are the approved baseline** (`--style v12`, the default). Show stills and get an OK before changing them.

## 0. The rulebook: number, why, tool

"Why" names the creator complaint (or measured problem) the rule fixed. Quotes are from the feedback history.

| # | rule | number | why (complaint it fixed) | tool |
|---|---|---|---|---|
| 1 | one framing per role, reused | eyes match within 0.03, head % within 5, θ within 5° between returns | v8 5/10: "scene by scene not consistent, esp. when holding the card"; v8–v10 close-ups used 5 lenses (55–95 mm) and head sizes 57–94 % | `camkit.py --role X` builds it; `camkit.py --measure CAM` checks it |
| 2 | lens set | 28 / 35 / 50 / 85 mm only | v8: "camera not like refs"; S05 used 32 mm, old CUs 55–95 mm | `camkit.py` roles carry the lens |
| 3 | no zoom inside a shot | lens constant per shot | v8/v9 zooms 44→46 mm (23 %/s) read as "AI"; the rulebook made the lens constant on every shot | `camkit.py` keys the rig, never the lens |
| 4 | camera on the hero's right | θ > 0 for every hero shot; neutral shots only on the line | v12 S10 lamp insert sat on his LEFT (θ −132°): the only 180° break | `camkit.py` side check warns; PRACTICAL role lands on his side |
| 5 | push by moving the rig | calm 3.5 %/s, dread 4.0 %/s on ≥ half the shots, scare 5.0, aftermath ≤ 3 or locked | v11 "too rushed": tension must come from pushes, not fast cuts | `camkit.py --phase calm/dread/scare/aftermath` or `--push N` |
| 6 | still moving at the cut | 2 LINEAR keys, first key = shot start, last key = the edit's last frame (or later) | refs never ease to a stop; a push that stops mid-shot reads as a freeze | `camkit.py` (`--ease lin`); `--extrapolate` keeps it moving past the last key (§5) |
| 7 | judge the push on screen | seen push ≥ the phase target | v12 S11: camera push 4.1 %/s but the viewer sees 1.4 %/s because he leans back | `camkit.py --measure` prints `push_pct_s` (seen) and `push_cam_pct_s` (rig) |
| 8 | breath wobble on every camera | X = Y = 1.01/lens rad at noise scale 40; roll 0.28/lens at scale 60 | dead-still cameras look like a game engine; same wobble in every shot looked fake | `camkit.add_shake(cam, "breath")` (phase seeded from the camera name) |
| 9 | hits shake the camera | jolt 18–25 px in 1–3 f, decay 3–12 f; attack shake ~4 px/f for ~30 f | v10: "the eye catch was really quick, I want some motion" | `camkit.jolt(cam, frame, px=22, decay=8)`; `--shake attack` |
| 10 | focus follows the face | `FOCUS_<cam>` empty 0.22 m in front of the head centre | camkit v1: face 0.18–0.31 m out of focus at the end of a push at f/2–2.8 | `camkit.focus_on_face()` (automatic for hero roles) |
| 11 | inserts flat and still | 1.0 m from the prop, camera +0.15 m above it, no tilt, locked or ≤ 3 %/s | v12 S06/S15 sat 0.36 m above his eyes and tilted 2.0 / 3.3 °/s (29 / 62 px/s, refs 4 px/s): "card read looks shaky" | `camkit.py --role INSERT --target Card` |
| 12 | pan / tilt limits | pan ≤ 12 px/s, tilt ≤ 10 px/s (50 mm ≈ 0.75 / 0.64 °/s); follow-tilt on a moving object ≤ 20 px/s (≈ 1.3 °/s) | v12 S16 eye reveal tilted 1.6 °/s and drifted; refs median 4 px/s | `camkit.py --measure` prints pan/tilt °/s |
| 13 | no keyed roll in calm shots | real roll 0.2–1.1° all film (from the breath roll noise) | v12 S16 read as −4.6° "roll" on the tracker | `camkit.py --roll 0` (default) |
| 14 | shot lengths | calm/dread 48–100 f, aim ~60; text inserts ≥ 56 f; scare 50–60 f in a v12-style film | v11 "too rushed"; v12 calm 46 f / dread 51 f was still short vs refs 61 / 65 | edit list (`examples/edit_v12.json`); see `workflow.md` §4 |
| 15 | re-establish | the SAME master wide at each section start, about every 10 s, right before and right after the attack | v12 had no wide for 15.6 s and then 25 s: the viewer loses the place | `camkit.py --role WIDE` once, then reuse the rig |
| 16 | one marker per shot | marker on the first frame; no stray markers inside the shot; render with the camera set explicitly | v12 still has stray S17@984, S18@996, S19@1056, S20@1164 → camera switches mid-shot | `camkit.py --marker` deletes strays; `render_shots.py` locks the camera |
| 17 | stills before animation | first, middle, last frame of every new setup | "show stills first", and the 2-minute version that changed framings was rejected ("I only like v12") | `stills.py` |

## 1. Shot roles: the numbers

`camkit.py` builds every row of this table (`--role NAME`).

- "v12" values are measured from `v12.blend`. "ref" is the camera-bible target measured on the GibbsonTV refs.
- *Eyes* = where his eyes sit on screen. *Head %* = head plus hair as a share of the frame height.

| role | use | lens | f/ | θ | distance (flat, from his eyes) | height | eyes (x, y) / head % | move | shake |
|---|---|---|---|---|---|---|---|---|---|
| **WIDE** (master) | arrival, re-establish, before and after the attack, aftermath | 28 | 5.6 | 155° (behind his right shoulder) | 7.4 m | eyes +4.2 m | (0.45, 0.53) / 7% | locked, or push 3–4.5 %/s to isolate him | breath |
| **WIDE-EYE** | eye-level along his path: arrival, empty street at the end | 28 | 5.6 | on the line | 3 m ahead, looking back along the path | z 1.56 | he is small, centre | locked or 1.5 %/s creep | breath |
| **M-LOW** | the refs' main hero size: stops, turns, waits, looks up | 35 | 2.8 | 30° | 3.4 m | eyes −0.75 (about 12° up) | (0.47, 0.25) / 25% | push 3–4 %/s | breath |
| **MCU** | face plus hands or prop, smirk | 35 | 2.8 | v12 54° · ref 40° | v12 2.80 · ref 2.60 | v12 −0.27 · ref −0.30 | v12 (0.44, 0.31) 32% · ref (0.45, 0.30) | push 3–3.5 %/s | breath |
| **CU** | every reaction. **Exactly ONE CU setup per film** | 50 | 2.0 | v12 35° · ref 25° | v12 2.30 · ref 1.70 | v12 −0.12 · ref −0.15 | v12 (0.38, 0.44) 55% · ref (0.45, 0.42) 74% | push at phase speed, or locked | breath |
| **ECU** | eyes only, once, at peak fear | 85 | 2.0 | 20° | 1.6 m | −0.05 | (0.50, 0.45) | locked or slow push | breath |
| **OTS** | over HIS RIGHT shoulder onto the target (poster, moon, other character) | 50 | 2.0 | 154° to the look line | 1.05 m | +0.13 (S03); low version −0.20 (S16) | his head soft at the left edge, target at (0.62, 0.45) | push 3 %/s | breath |
| **MS-BACK** | his back plus what he faces (the red flood) | 35 | 2.8 | 160° | 2.9 m | −0.44 | back of head (0.38, 0.35) / 30% | push 4 %/s | breath |
| **INSERT** | card, note, button, key | 50 | 2.8 | 45° toward his front-right | 1.0 m from the object | object +0.15 m (pitch about −8°) | object (0.55, 0.45), about 35% tall | locked or ≤ 3 %/s, **no tilt** | breath |
| **PRACTICAL** | lamp, window or sign event | 50 | 2.8 | from HIS side | 1.8 m from the light | about 1 m below it | light (0.62, 0.35) | locked | breath |
| **GROUND** (LOW) | feet, toes, things on the floor | 28 | 2.8 | 5° | 1.75 m | z 0.25 | feet (0.5, 0.55) | locked or slow retreat | body |
| **GROUND-BACK** | ground level behind him, looking at the threat | 28 | 2.8 | 178° | 3.5 m | z 0.25 | | attack shake when he is lifted | body/attack |
| **WALK-FRONT** | he walks toward the lens | 35 | 2.8 | 6° | starts 3.0–3.4 m | z 1.30 | (0.52, 0.36) | the camera retreats less than he walks: −1.6 %/s camera, +33 %/s seen (S02) | body |
| **WALK-FOLLOW** | behind him, push past his head to reveal | 35 | 2.8 | 170° | 1.9 m | −0.15 | target appears right of his head | travel with him + 4 %/s | body |
| **TOP** | straight down: falls, bodies, a map of the space | 28 | 5.6 | — | above him | z 9 | centre | locked | breath |
| **POV** | his eyes to the target, **once per film** | 28 | 4.0 | from his eyes | — | — | target centred | tilt ≤ 8 px/s | breath ×1.5 |
| **THREAT** | the monster: frontal, centred | 85 | 4.0 | on the hero→threat line | fill the frame | — | pupil dead centre (0.51, 0.52) | locked, or push 4–5 %/s (S17 4.9) | **none until the grab** |
| **SKY-LONG** | tiny hero vs the huge threat (the only long-lens wide) | 50 | 2.0–5.6 | 172° | 5.2 m | z 0.6 | threat (0.57, 0.46) | dolly 3.5 %/s; attack shake during the pull | breath/attack |

**Depth of field.**
- CU and OTS: f/2.0. MCU, M, walk, ground and inserts: f/2.8. Threat: f/4. Wides: f/5.6.
- At f/2.0 with a 50 mm lens at 2.3 m, the sharp zone is only about 0.25 m deep. So focus must follow the face (`FOCUS_` empty on the head).
- The face (eye decals) is 0.22 m in front of the head centre on a Roblox-size head (v12 head is 0.47 m wide; eye height 1.72 m).

## 2. How a v12 camera is built (the rig rule)

This is how every v12 shot camera is made (from the v9 camera rulebook script). `camkit.py` builds the same thing.

1. **Two objects.** An empty `RIG_xx` carries the whole move (location + rotation keys, roll 0). The camera `Sxx` is its child.
2. **Camera local transform = 0.** The camera's own `rotation_euler` carries ONLY the noise (wobble). So the move and the wobble never fight.
3. **Mute aim constraints.** Track To / Damped Track / Child Of / Follow Path on the rig or camera are muted. They fight the keys.
4. **Lens constant per shot.** Sensor 36 mm, fit AUTO, no lens shift, clip 0.02–500 m (1000 m for the long moon shots).
5. **DOF on**, f-stop per role. Focus keyed every 4–6 frames, or (camkit) a `FOCUS_<cam>` empty on the head.
6. **Interpolation.** 2 LINEAR keys for a push. EASE_OUT only for the walk-in (S02: the camera backs off and slows as he arrives). The v9 rulebook also set **LINEAR extrapolation**, so the rig keeps moving through the cut and into render handles.
7. **Never a LINEAR curve with 3+ keys on a smooth move.** The moon rise and the S16 tilt had LINEAR keys at 623, 638, 644, 653, 668, 671, which gave visible speed steps. Fix: BEZIER auto-clamped (v10 glitch fix #7; `fix_glitches.py smooth` does this now). A push with 2 keys is fine.

### Shake values by lens (exact v12 numbers, radians on the camera's rotation)

| profile | used for | X and Y strength | noise scale | roll strength | roll scale | 28 mm | 35 mm | 50 mm | 85 mm |
|---|---|---|---|---|---|---|---|---|---|
| **breath** | every calm/dread shot | 1.01 / lens | 40 | 0.28 / lens | 60 | 0.0362 | 0.0289 | 0.0202 | 0.0119 |
| **body** | ground and walk shots | 1.69 / lens | 25 | 0.45 / lens | 40 | 0.0603 | 0.0482 | — | — |
| **attack** | grab, struggle, pull | 1.5 / lens | 4 | 0.7 / lens | 6 | ≈ 4 px/f camera-local | | | |

- The X/Y numbers in the four lens columns are what the rulebook keyed (S01 body 0.0603, S02 body 0.0482, S03 breath 0.0202, S17 breath 0.0119).
- v12 used noise phase 1 / 7 / 13 on EVERY camera, so every shot had the identical wobble. camkit seeds the phase from the camera name.
- The attack shake uses noise scale 4 on purpose. The "never noise scale < 10" rule is for character idle layers and calm cameras ("buzzing" bodies).
- v12's keyed capture shake measured 3.6 (S17), 4.3 (N18), 3.9 (N19), 3.4 (N20) px/f. The refs read 6.9 px/f on the 2D tracker.

## 3. What v12 really shot (measured from `v12.blend`)

- **Push seen** = how fast the subject grows on screen. **Cam push** = the camera move alone (relative to his eyes).
- **Breath** = frame-to-frame motion from the noise, px/f at 640 px wide.

| shot | cam | len f | lens | f/ | dist m | cam z | cam−eye | θ | eyes | head % | push seen %/s | cam push %/s | pan / tilt °/s | breath px/f |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 ground legs | S01 | 39 | 28 | 2.8 | 2.25 | 0.25 | −1.42 | 6 | — | — | feet +116 (he walks in) | −2.7 | −0.3 / 1.4 | 0.57 |
| 2 walk-in | S02 | 41 | 35 | 2.8 | 2.40 | 1.30 | −0.37 | 6 | (0.53, 0.39) | 36 | +33 | −1.6 | −1.3 / **4.0** | 0.51 |
| 3 OTS poster | S03 | 62 | 50 | 2.0 | 1.08 | 1.85 | +0.13 | 150 | — | — | poster 2.0 | | −0.4 / 0 | 0.19 |
| 4 CU glance | S04 | 44 | 50 | 2.0 | 2.32 | 1.60 | −0.13 | 38 | (0.43, 0.43) | 54 | 1.8 | 2.0 | −0.3 / 0 | 0.25 |
| 5 card catch | S05 | 97 | **32** | 2.8 | 1.99 | 1.26 | −0.46 | 45 | (0.27, 0.54) | 41 | 2.3 | 1.2 | −0.2 / **−4.5** | 0.31 |
| 6 card insert | S06 | 46 | 50 | 2.8 | 1.09 | 2.08 | **+0.36** | 82 | — | — | card 1.1 | | 0.7 / **−2.0** | 0.37 |
| 8 MCU card | S08 | 46 | 35 | 2.8 | 2.81 | 1.46 | −0.27 | 52 | (0.44, 0.31) | 32 | 4.5 | 3.0 | −0.6 / 0 | 0.27 |
| 9 high wide | S09 | 59 | 28 | 5.6 | 8.49 | 5.95 | +4.22 | 165 | (0.45, 0.53) | 7 | 0.9 | 0.6 | 0.1 / 0.1 | 0.19 |
| 10 lamp insert | S10 | 26 | 50 | 2.8 | 1.8 to lamp | 2.47 | | **−132 (his LEFT)** | — | — | lamp 4.0 | | 0 / 0 | 0.28 |
| 11 CU lamp dies | S11 | 53 | 50 | 2.0 | 2.29 | 1.61 | −0.13 | 36 | (0.39, 0.43) | 55 | 1.4 | **4.1** | −0.3 / 0.2 | 0.28 |
| 13 back, red flood | S13 | 62 | 35 | 2.8 | 2.96 | 1.32 | −0.44 | 159 | (0.38, 0.35) | 30 | 2.2 | 3.1 | −1.0 / −0.1 | 0.35 |
| 15 card glows | S15 | 35 | 50 | 2.8 | 1.01 | 2.10 | **+0.36** | 82 | — | — | card 5.1 | | 1.1 / **−3.3** | 0.15 |
| 14 CU looks up | S14 | 50 | 50 | 2.0 | 2.40 | 1.63 | −0.11 | 33 | (0.34, 0.45) | 53 | 0.9 | 4.0 | 0.5 / −0.3 | 0.25 |
| 16 low OTS moon | S16 | 119 | 50 | 2.0 | 1.05 | 1.50 | −0.20 | 156 | — | — | moon −1.1 (tilt only) | 0 | −0.1 / **1.6** | 0.27 |
| 17 eye ECU | S17 | 51 | 85 | 4.0 | 2.6–2.9 to the ECU eye | | | frontal | eye (0.51, 0.52) | | 4.9 | | 0 / 0 | keyed shake 3.6 |
| 18 CU caught | N18 | 56 | 50 | 2.0 | 2.05 | 1.56 | −0.21 | 37 | (0.40, 0.37) | 61 | 6.6 | 5.0 | −0.5 / 0.6 | keyed 4.3 |
| 19 ground toes | N19 | 61 | 28 | 2.8 | 4.02 | 0.25 | −1.97 | 180 | (0.74, 0.36) | 16 | −14 (he is lifted away) | 0 | 0 / 1.8 | keyed 3.9 |
| 20 sky pull | N20 | 118 | 50 | 2.0 | 15.4 | 1.08 | | behind | | 8 | moon 0.8 | dolly 3.3 m | 0 / 0.3 | keyed 3.4 |
| 21 empty street | N21 | 66 | 28 | 5.6 | — | 1.56 | | | — | | 0.7 | | −0.7 / 0 | 0.27 |
| 22 poster push | N22 | 133 | 50 | 2.8 | 3.4 → 2.9 to the poster | 1.88 | | | — | | poster 3.3 | | −0.2 / 0 | 0.33 |

**Scene facts.**
- The film switches cameras with timeline markers. A `BLACK` camera at z −50 (clip start 900 m) renders the black frames.
- The CU setups S11, S14 and N18 match (50 mm, 33–37°, 2.3 m, head 53–61 %). S04 is the odd one at 38° / 54 %.

## 4. Special moves (exact recipes)

### 4.1 Push-in by moving the rig
- `%/s` = growth of the subject on screen per second. camkit turns it into a dolly: `d1 = d0 / (1 + push/100 × seconds)`.
- Example: CU at 2.30 m, 50 f (2.08 s), dread 4 %/s → growth 1.083 → the rig dollies 0.18 m.
- **A far target needs a small push or a tilt.** 3.5 %/s on a moon 90 m away = a 9.7 m dolly. v12 N20 dollied 3.3 m.
- **camkit caps every push at 0.5 m and 25 % of the distance** (it prints `NOTE ... capped to 0.50 m`). `--max-dolly 2` allows up to 2 m, `--max-dolly 0` removes the cap (for an N20-style 3.3 m sky dolly).
- If the actor leans away during the push, push 1.5–2× harder, or keep his root still during the push (S11 lesson).

### 4.2 The walker toward the lens (S02)
- 35 mm, camera z 1.30, θ 6°. Start 3.0–3.4 m from him. The camera backs off with an EASE_OUT, but less than he walks: −1.6 %/s camera, +33 %/s seen. He grows from knees-up to MCU.
- Round-4 version: the camera booms 35 % of his body bob, 4 f late, so it feels hand-carried.

### 4.3 Hits and kicks (shake on contact)
- **Big hit** (grab, slam): `camkit.jolt(cam, frame, px=22, decay=8)` = a 1 f kick of 18–25 px, a damped bounce back over 3–12 f. Add a 1-frame light flash (`lighting_look.md` §6.7), then ~30 f of `attack` shake, then back to breath (or locked) on the first aftermath frame.
- **Small contact** (the card lands in his hand, a foot plant): the v9 rulebook keyed a +0.8° tilt kick on the camera's local X at the catch (S05: 0 at f213 → +0.8° at f216 → 0 at f224), on top of the breath noise. With camkit: `ck.jolt(cam, 216, px=7, decay=8, axis=0)` (0.8° at 28 mm ≈ 7 px; jolt rises in 1 f instead of 3, close enough).
- An older camera plan: a foot plant = a 0.4° bump over 6 f (shot 1).

### 4.4 The eye lock-on (S17, THREAT role)
- 85 mm f/4, frontal, the pupil dead centre (0.51, 0.52). Locked or a slow push (S17 seen 4.9 %/s).
- The far monster is cheated: a second copy of the eye (`EyeHeroInst`) sits 2.87 m in front of the S17 camera (frame = 2.1 eye radii wide at 85 mm, iris ~60 % of the width).
- **The lock-on takes time.** v10 locked in 2 f and then froze for 11 f ("the eye catch was really quick, I want some motion"). Fix: the lock-on runs over 14 f (src 1032–1046): widen 0.17 → squint 0.93 (overshoot) → settle 0.85; a tiny gaze overshoot; and the rig pushes 0.30 m closer (~10 %) during the shot. Darts every 4–8 f, a 16–24 f stillness, then the hit.
- No shake on the THREAT until the grab. Then jolt + attack shake.

### 4.5 The eye reveal tilt (S16, low OTS onto the moon)
- OTS low version: 50 mm f/2.0, θ 156°, 1.05 m behind his right shoulder, camera z 1.50 (0.20 m BELOW his eyes), so we look up past his head at the sky.
- The camera tilts up to follow the rising eye-moon **3 f late** (it reacts, it does not lead). In the round-4 build the look-up angle was held between 15.5° and 25.5°.
- v12 tilted 8° → 16° over 119 f (1.6 °/s, 25 px/s): too fast for a calm reveal, and its LINEAR multi-key curve had speed steps. **Rule:** a calm reveal tilt ≤ 0.6 °/s at 50 mm (10 px/s); a follow-tilt on a rising object ≤ 1.3 °/s (20 px/s); BEZIER auto-clamped curve; no keyed roll (real roll stayed 0.24°).
- **Use `--push 0`** for this shot (v12 S16 camera push = 0, tilt only). Without the cap, camkit's default 3.5 %/s on a moon 90 m away dollied about 14 m (tested); the 0.5 m / 25 % cap now stops that, but a tilt-only shot still wants `--push 0`. Then key the follow-tilt on the RIG rotation by hand (2–3 BEZIER keys, trailing the moon by 3 f), not with an aim constraint.
- Reveal in 2 steps: this far/partial view first (100–130 f), then the THREAT frontal.

### 4.6 POV and OTS
- **OTS**: over his RIGHT shoulder onto the target. His head is a soft shape at the left edge (f/2.0 keeps it soft), the target at (0.62, 0.45). camkit builds it around the eyes→target look line, so a shot taken while he is still turning lands on the right shoulder (tested: v12 S03 at (1.02, 5.81), camkit (0.99, 6.06)).
- **POV**: from his eyes to the target, 28 mm f/4, target centred, tilt ≤ 8 px/s, breath shake × 1.5. **Once per film.** In a chase, a POV sprint = jump cuts every 3–5 f, ±4° roll per step, very strong shake, short.

## 5. Movement rules (from 160 ref shots)

| | calm | dread | scare/attack | aftermath |
|---|---|---|---|---|
| push (on screen) | 3.5 %/s | 4.0 %/s on ≥ half the shots | 5.0 | ≤ 3 or locked (44 % locked) |
| median shot length | 61 f | 65 f | 11 f | 60 f |
| jitter (tracker, px/f) | 0.6–1.1 | 0.9 | 6.9 | 0.5 (the stillest part) |

- **One move per shot.** Linear (or a soft ease-out), still moving at the cut. Never ease to a stop.
- **Key the push to the cut.** camkit keys the rig from `--start` to `--end`. Give `--end` = the shot's last frame in the edit list (or the last render handle). Without `--extrapolate` the rig holds still after the last key, so a too-early `--end` makes a dead stop. With `--extrapolate` (LINEAR extrapolation, like the v9 rulebook) it keeps moving into handles and re-timed cuts.
- camkit takes **real Blender frames** (`--start`/`--end`), not video frames. Convert with the edit list (`edit_map.py`, SKILL.md §9).
- **Pan ≤ 12 px/s, tilt ≤ 10 px/s** (50 mm ≈ 0.75 / 0.64 °/s; 28 mm ≈ 1.1 °/s).
- **Roll:** never key a dutch angle in calm shots. Dutch 15–30° only for fights and "he's alive" beats.
- **Reveals happen by moving the camera** (push past his head, orbit, crane), not by cutting.
- **Hold a few frames of empty frame after an event** (6–13 f) before the cut.

## 6. The 180° rule (how to keep it in any set)

1. Draw the **line of action** for each section: his walking path, or the line from his eyes to what he looks at.
2. The camera stays on **his right side** of that line all section. The threat is screen-right.
3. **Neutral (on-the-line) shots are allowed only for:** WALK-FRONT, GROUND (θ 5°), THREAT frontal, WIDE-EYE, TOP and one POV (camkit's side check allows these). Use them to move to a new line.
4. **Turns between two targets:** shoot from the quadrant that is on his right for both lines. In v12 that is south-west of his stop mark (x < 2.0, y < 6.2).
5. **Cutaways (lamp, window, sign) still sit on his side.** v12 fix for S10: PRACTICAL from (1.45, 6.0, 2.3) aimed at the lamp head (2.85, 7.0, 3.4).
6. **Dialogue:** the table line is never crossed; every character keeps the same screen side all film.

## 7. Coverage templates per scene type

Lengths in frames at 24 fps.

### Horror reveal (the Toy Town spine)

| beat | setups in order | lengths | camera |
|---|---|---|---|
| arrival | WIDE-EYE → GROUND (feet) → WALK-FRONT → WALK-FOLLOW onto the goal | 72–96 / 36–48 / 72–96 / 60–90 | wide locked or 1.5 %/s; walk = body shake |
| discovery | WALK-FOLLOW → OTS (target) → CU → WIDE | 60–90 / 60–90 / 36–48 / 60 | pushes 3–4 %/s |
| read a prop | MCU (prop arrives) → INSERT → CU or MCU (reaction) → the same INSERT again | 48–60 / 56–72 / 36–60 | insert locked or ≤ 3 %/s, never re-framed |
| dread build | WIDE push → PRACTICAL (light dies) → CU push → MS-BACK push → M-LOW → black 16–40 f | 60–100; events 30–48 | 4 %/s push on half |
| reveal | OTS-low onto the threat (tilt or push) → THREAT locked → CU → SKY-LONG | 100–130 / 48 / 36–48 / 72+ | threat frontal, locked |
| attack | THREAT jolt → CU attack shake → GROUND-BACK → M-LOW → SKY-LONG pull | 6–26 each (median 11); a long take is fine if the shake never stops | jolt + attack shake; threat screen-right |
| aftermath | WIDE-EYE locked (rhymes the arrival) → OTS position without him, push 2.5–3 %/s → black 48–86 f → title | 60–85 / 96–133 | the stillest part of the film |

### Dialogue / standoff (Liar's Bar)
- One master wide or top-down of the table; return to it to reset the space (Liar's Bar: top-down 3 times).
- Each character gets ONE MCU, same side of the line, same lens, height and size. OTS-A / OTS-B mirror each other; the foreground shoulder is soft in the outer 25 %.
- A subtitle line = one shot, 50–90 f (long lines 80–160 f with a very slow push). Listener reactions 26–35 f. A whip-pan (4–8 f, full blur) can join two reactions.
- The repeated action (the card flip) keeps the same insert angle every round, shorter as tension rises (36 → 22 → 7 f).

### Chase / run (Fugitive, Ink Game)
- WALK-FRONT at run speed, camera tracks back at his speed, strides 5–8 f. Handheld follow, low, heavy motion blur.
- Ground profile at floor level, 20–45 f. Whip-pans of 2–4 f to change direction; foreground objects wipe the lens to hide cuts.
- Action shots 20–46 f; a one-take action 80–100 f if it never stops. After the chase: a scale wide or top-down, then a 60–100 f still hold.

### Comedy beat
- Deadpan: a static frontal medium with flat even light, one face held 30–50 f.
- The gag lands on a cut; hold 12–24 f after the punchline. The camera never moves to "help" the joke.

## 8. Continuity checks

1. Build each role once with camkit, then reuse that rig (or rebuild with the same role and hero mark). Never hand-place a one-off camera.
2. After building: `camkit.py -- --measure CAM --hero HERO --start A --end B` on the new shot AND the earlier shot of the same role. Eyes within 0.03, head % within 5, θ within 5°.
3. Same lens, f-stop and height for a role all film. If the character's size changes (child, giant), keep the same *framing*, not the same metres.
4. Shake phases: calm = breath only; attack = attack shake + jolts; the first aftermath frame drops straight back to breath or locked.
5. Hard cuts only. Biggest beat: black 16–40 f (v12 40 f, approved). The end: black 48–86 f, then a slow "To be continued...".
6. Camera glitches to look for in stills (see `glitch_checklist.md` §C): a mid-shot camera switch (stray marker), a lens key inside a shot, motion-blur smear on the first 2 frames of a shot (start the shot 2 f later), an insert that tilts, roll drift > 1°.

## 9. Quick commands

Mac: `blender` = `/Applications/Blender.app/Contents/MacOS/Blender`. Windows (PowerShell): `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"` (change 5.2 to your version).

```
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --list
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role WIDE --hero HERO --start 1 --end 80 --phase calm --marker --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role CU --hero HERO --start 650 --end 699 --phase dread --marker --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role OTS --hero HERO --target Poster --start 80 --end 141 --marker --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role OTS --hero HERO --target EyeMoon --dz -0.20 --push 0 --start 865 --end 983 --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role INSERT --hero HERO --target Card --start 283 --end 340 --push 2 --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --role THREAT --hero HERO --target Monster --dist 3 --start 819 --end 869 --push 4.5 --save
blender -b ep.blend -P tools/blerobx_tools/camkit.py -- --measure CU_650 --hero HERO --start 650 --end 699
```

Inside Blender (Scripting tab, or through BlenderMCP):
```python
import camkit as ck
cam = ck.make_shot("CU", 650, 699, hero="HERO", phase="dread", marker=True)
ck.jolt(cam, 1536, px=22, decay=8)          # the grab
ck.add_shake(cam, "attack")                 # heavy shake for the struggle shot
```
Through BlenderMCP, save the live file first (`bpy.ops.wm.save_mainfile()`) before running any `blender -b` tool on it, or the tool reads the old file.

## 10. camkit v2: what it fixed, and its limits

| problem in camkit v1 | measured | fix in v2 |
|---|---|---|
| MCU and M-LOW aimed at the chest/hips | eyes at y 0.15 (MCU) and y 0.06 (M-LOW, head nearly cut) instead of 0.30 / 0.25 | every hero role aims at the EYES; CU, MCU, M-LOW, MS-BACK, WIDE, ECU land within 0.01 of the target |
| focus set once at the first frame | after a push the face was 0.18–0.31 m out of focus at f/2–2.8 | `FOCUS_<cam>` empty on the head, or focus keyed at both ends |
| 16:9 only | Shorts framed wrong | reads the render size and sensor fit (tested at 1080×1920) |
| Toy Town street coordinates for wide, threat, lamp | did not carry to another set | THREAT, OTS, INSERT, PRACTICAL, POV, TOP, SKY-LONG are placed from the hero and a `--target` |
| CU = the ref CU (25°, 1.70 m) | v12 never used it | `--style v12` (default) = 35°, 2.30 m, −0.12; `--style ref` = the bible CU |
| shake phase 1/7/13 on every camera | the same wobble in every shot | phase seeded from the camera name; new `attack` shake and `jolt()` |

**Known limits.**
- GROUND, WALK-FRONT and SKY-LONG use a height above his feet. Build them while he stands on the ground.
- THREAT's default distance is 6 % of the hero→threat distance (min 2 m). Use `--dist` for a set creature size. For an ECU of a far monster, a close second copy (v12 `EyeHeroInst`) is still the cleanest cheat.
- LINEAR extrapolation on the rig is off by default (the v9 rulebook had it on). With render handles past `--end`, add `--extrapolate`, or key to the last frame you will use.
- Tested on data and keys only (no EEVEE in the test machine). Check framing on real stills.
