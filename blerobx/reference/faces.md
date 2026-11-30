# BleRobx reference: faces

How the 20 face pictures sit on the toy head, what each face means, and the rules that stop faces from "flickering".
Frames are 24 fps Blender frames. "v12" is the final Toy Town film (59.3 s). Movement, walking and acting are in `characters.md`.

---

## 0. Bottom line

| # | rule | number | why (what went wrong) | tool / function |
|---|---|---|---|---|
| 1 | Hold every face a long time | **≥ 48 f (2 s)**. Under 6 f = glitch pop | v12 median face hold was 14 f, 38 of 45 holds under 2 s. The creator: faces "weird, changing a lot in 1 sec" | `face_rules.py check` / `fix` |
| 2 | Change a face only on a story beat, and only on a move | swap 1-3 f after a body move starts, or 4-6 f before a head move (eyes first) | 9 v12 swaps happened on a still head; v8 had 18 | `face_rules.py check` (still-body WARN), `Rig.look_at(face=...)`, `Rig.jolt(face=...)` |
| 3 | Not more than 2 face changes in 12 f | blinks do not count | v12 shot 18 went 11→15→16→12→16→15 in 56 f | `face_rules.py` (`swap_window=12`, `max_swaps=2`) |
| 4 | Blink = **18 → 19 → 18**, one frame each, then back | 3 f | the creator's rule after v12 (the first-draft tool used a 4-frame 18-19-19-18 blink) | `Rig.blink(f)`, `face_rules.py fix` |
| 5 | Blink only in calm faces | calm = 0 1 2 3 4 6 7 8 9 | v12 blinked inside look_up (276) and dread_up (778); the blink pictures have neutral eyes, so they pop against a scared face | `Rig.blink` refuses non-calm faces; `fix` removes them |
| 6 | Blink every 3-4 s in calm stretches | every 72-96 f, never closer than 48 f; not within 6 f of a face change or 4 f of a cut | v8 had 1 blink in the whole film; v12 had calm stretches of 4.9 s and 9.1 s with none | `face_rules.py fix` adds them |
| 7 | Face keys are CONSTANT whole numbers 0-19 | | a BEZIER key from 3 to 12 shows faces 4…11 for one frame each = random faces | `Rig.face()` writes CONSTANT; `fix` converts |
| 8 | A look-up face needs a head that looks up | P_neck X at least 5° up (negative) | v12 showed look_up on a level head in shots 4/5 | `face_rules.py check` (look-up WARN) |
| 9 | One face for a whole struggle, one shock swap per hit | a 6-47 f hold is allowed ONCE, for the shock on a hit | the capture swapped faces on every jolt and read as frantic | `Rig.struggle(faces=("wince",))`, `Rig.jolt(face="shock")` |

---

## 1. How a face sits on the head

The face is **not** a UV texture. The `head_face` material projects one picture from the `FaceProj` empty (child of `head` at (0, 0, −0.045)) in Object coordinates. `build_r6_character.py` → `face_mat()` builds it.

* `u = 0.5 − 1.6129·x`, `v = 0.5 + 1.6129·z`. The picture is 0.62 m wide, centred 4.5 cm under the head centre.
* **Tested:** a camera straight in front of him sees the PNG exactly as drawn (not mirrored). So `glance_r` (pupils to the right of the picture) looks toward screen-right in a front shot, which is +X, the same way as a +Z neck turn (`P_neck` Z +). Pair `glance_r` with a +Z head turn and `glance_l` with a −Z head turn.
* Only the front half of the head gets ink: `front = y < −0.05`.
* For every picture i (0-19): `COMPARE(head["face"], i, 0.5) × picture alpha × front` mixes the picture over the skin. Only the picture whose number equals the property shows.
* Ink roughness: skin 0.38 → **0.20** under the ink (`MapRange` on the summed masks), so the ink looks printed and a little glossy.
* `face` is an **Object** property on `head` (Attribute node, type OBJECT, name `face`). Key `head["face"]`. A second character uses its own head: `MARK_head["face"]`.
* Pictures: 2048 × 2048 RGBA, transparent background, our own drawings (free to share). Across all 20 faces the ink stays inside x 558-1490, y 618-1471 px. Image extension is CLIP and interpolation Cubic, so nothing repeats at the edges.
* If a picture is missing, the builder draws a simple placeholder (dot eyes, line mouth) so the script still runs (`_draw_placeholder_face`).

---

## 2. The 20 faces

Files are in this skill's `faces/` folder: `face_<name>.png`, the order in `order.json`, and `sheet.jpg` (all 20 with their numbers). The builder finds the folder by itself (`default_faces_dir()`), or use `--faces DIR`.

| # | name | what you see | use it for | calm (blinks OK) |
|---|---|---|---|---|
| 0 | neutral | level brows, dot pupils, flat line mouth | walking, the default face, after a scare settles | yes |
| 1 | glance_r | pupils to picture-right, lids a little down | eyes-first look to screen-right (before a +Z head turn) | yes |
| 2 | glance_l | pupils to picture-left | eyes-first look to screen-left | yes |
| 3 | confused | one brow up, one flat, squiggle mouth | "huh?" at something odd (the card catch, the poster) | yes |
| 4 | curious | taller eyes, brows up, small "o" mouth | noticing something, interest | yes |
| 5 | look_up | pupils high, no lower lids, brows up | eyes-first look up, BEFORE the head rises | no |
| 6 | read | heavy lids, pupils down | reading the card or poster | yes |
| 7 | smirk | one brow down, half lids, one-sided smile | "it's a prank" disbelief | yes |
| 8 | smirk_side | smirk with pupils to the side | smirk while looking away / to camera | yes |
| 9 | worried | inner brows up, small pupils, wobbly mouth | unease building, worry after a scare | yes |
| 10 | worried_upright | worried, pupils up and to the right | worried look up-right (at a lamp, a sound) | no |
| 11 | dread_up | pupils high, brows pinched, wavy mouth | the slow dread look-up (mid-move) | no |
| 12 | scared | big round eyes, small pupils, open trapezoid mouth | terror, held | no |
| 13 | scared_l | scared, pupils left | terror looking screen-left | no |
| 14 | scared_r | scared, pupils right | terror looking screen-right | no |
| 15 | shock | round white eyes with dot pupils, huge open mouth with tongue | the hit / grab moment only | no |
| 16 | wince | ">  <" squeezed eyes, gritted teeth | pain, effort, being yanked | no |
| 17 | stare | flat brows, no eye shine, short line mouth | empty, frozen stare (the ending) | no |
| 18 | blink_half | half-closed lids (neutral eyes) | blink frames 1 and 3 only | - |
| 19 | blink_closed | closed lid lines | blink frame 2 only | - |

Calm set used by every tool: `{0, 1, 2, 3, 4, 6, 7, 8, 9}`. Blink frames: `{18, 19}`.

**Check your copy is the original.** `hero_lock.py` checks picture file *names*, not pixels. If a face looks different, compare these SHA-256 values (first 12 characters):

| # | sha256 | # | sha256 | # | sha256 | # | sha256 |
|---|---|---|---|---|---|---|---|
| 0 | 96266c0055ea | 5 | 219fc6feaed7 | 10 | 7580f2289990 | 15 | b0ec6e5581b9 |
| 1 | 8af267f41429 | 6 | bf0fa09f203e | 11 | 2b9391966e4f | 16 | be7f1be226e2 |
| 2 | 8244d419bcfe | 7 | 0a810c6d9987 | 12 | 48551195e26b | 17 | 4be2d7410503 |
| 3 | 6c48ac1b69c3 | 8 | 02738ef71b37 | 13 | 4cd5c4bf1655 | 18 | 202327103d61 |
| 4 | 9e805bd30f9b | 9 | a0e27be261ab | 14 | 057f5150abc4 | 19 | d06d4a9d9843 |

Mac/Linux: `shasum -a 256 faces/*.png`. Windows PowerShell: `Get-FileHash faces\*.png`.

---

## 3. The rules in detail (what `face_rules.py` enforces)

The numbers live in `RULES` at the top of `face_rules.py`:
`min_hold=48, pop_hold=6, swap_window=12, max_swaps=2, blink_part_max=3, blink_every=(72, 96), blink_gap_min=48, blink_gap_max=96, blink_margin=6, cut_margin=4`.

1. **Minimum hold 48 f.** A face that lasts under 6 f is an ERROR (a glitch pop, e.g. v12 had dread_up for 2 f at 1536 and wince for 4 f at 1583). 6-47 f is a WARN. A face that is only interrupted by a blink counts as one hold.
2. **Busy check.** More than 2 face changes inside 12 f = WARN (v12: 3 swaps in 12 f at 1583-1593).
3. **Blink shape** 18 → 19 → 18, then the face again. A blink part longer than 3 f is reported.
4. **Blinks only in calm faces.** `fix` removes blinks inside 5, 10-17.
5. **Blink rhythm.** A calm stretch longer than 96 f (4 s) on screen gets a blink. Two blinks closer than 48 f = WARN. `fix` places new blinks every 72-96 f, at least 6 f from a face change and 4 f from a cut.
6. **CONSTANT keys, whole numbers 0-19.**
7. **Body checks (inside Blender):**
   * *Face on a still body:* a face change where head and body move less than 3° from 2 f before to 6 f after. Faces must ride on moves.
   * *Look-up face on a level head:* face 5 or 11 while P_neck X does not reach −5° within 24 f.

**Where to put a face change** (from the v9 acting pass that v12 kept):

* **On a body move:** 1-3 f after the body starts to move (jolt: body at f, face at f + 2…3).
* **On a look:** the eyes-first face 4-6 f before the head starts (v12 shot 4: face 168.5, head 173), or at the end of the head move.
* **On a hit:** body first, head 1-2 f later, face 2-3 f after the body (v12 lamp: body 627.5, face 630.5).
* **Blinks:** at the start of a head move or at the end of a hold. A blink can hide a face change (v9: 159-161 blink, then face 5 at 162).

**How many faces?** The reference videos keep the lead on one main face most of the time and use about 5 faces in 12 minutes. A side character may change more. One face per beat; the body and the head do the acting.

---

## 4. v12 face beats (what worked, with frames)

v12 frames. These are good patterns to copy.

| beat | faces | timing |
|---|---|---|
| glance at the poster (shot 4) | 0 → 1 glance_r → 3 confused → blink → 5 look_up | face 168.5, head starts 173 (eyes 4.5 f first); the blink hides the swap to look_up |
| card falls + catch (shot 5) | 0 → 4 curious → 5 look_up (eyes first) → blink → 4 → 3 confused → 6 read | look_up only while the head is really up |
| read + smirk (shots 6-8) | 6 read → 7 smirk → 8 smirk_side | smirk rides a 2 f head anticipation |
| lamp death (shot 11) | 5 look_up → 9 worried → 12 scared | scared 3 f after the body jolt |
| red flood (shot 13) | 12 scared → 13 scared_l → 9 worried | flinch first, face 2 f later |
| dread look-up (shot 14) | 5 look_up → 11 dread_up | look_up 1.5 f before the head; dread_up mid-move |
| capture (shots 18-20) | 15 shock → 16 wince → held | v12 did 6 swaps here; the fix is ONE face after the shock |

---

## 5. What v12 got wrong (measured on the screen frames)

* 45 face holds, median **14 f**; **38 under 2 s**, 33 under 1 s.
* 4 blinks in 59 s (67, 194, 276, 778). 276 was inside look_up and 778 inside dread_up.
* Calm stretches of 4.9 s and 9.1 s had no blink.
* Glitch pops: 1536 (dread_up, 2 f) and 1583 (wince, 4 f). 3 swaps in 12 f at 1583-1593.
* 9 swaps on a still head (head moved under 3° from 2 f before to 6 f after): e.g. 168 glance, 320 read, 462 smirk_side, 695 scared.
* Earlier glitches fixed in v10: a 2-frame face-5 pop at source frame 186 (removed; face 4 moved 192 → 194) (v10 glitch fix #10).

---

## 6. Using `face_rules.py`

```
blender -b scene.blend -P face_rules.py -- check --edit edit.json          # only frames you see on screen
blender -b scene.blend -P face_rules.py -- fix --edit edit.json --save     # constant keys, pops, bad blinks, adds blinks
blender -b scene.blend -P face_rules.py -- fix --range 1-700 --no-add-blinks --save
blender -b scene.blend -P face_rules.py -- check --object MARK_head        # a second character
blender -b scene.blend -P face_rules.py -- list                            # print the face keys
```

* `--edit` uses the edit list (`editlist.py` format) so it only judges frames that reach the screen and never puts a blink across a cut.
* `fix` only deletes faces under 6 f. Holds of 6-47 f are reported: move the swap to a story beat yourself.
* Flags: `--min-hold`, `--no-drop-short`, `--no-drop-hot-blinks`, `--no-add-blinks`, `--no-body-check`, `--report FILE.json`.
* Goal: **no ERROR**, and WARN only where you meant it (one shock swap per hit).

From a script: `from acting import Rig; r = Rig("HERO"); r.face(120, "worried"); r.blink(200)`.

---

## 7. Make your own faces

You can redraw any face. Keep the same file name and size, and the builder and every tool keep working.

* **Draw them with code:** `python3 tools/blerobx_tools/generators/draw_faces.py --out my_faces` draws all 20 (Pillow); change its numbers, then build with `build_r6_character.py -- --faces my_faces`.
* **Format:** 2048 × 2048 RGBA PNG, transparent background, ink inside x 558-1490, y 618-1471. Same 20 names (`order.json`). The builder supports exactly 20 slots (`FACE_NAMES`); a 21st face means editing `FACE_NAMES` in `build_r6_character.py`, `acting.py` and `face_rules.py` together.
* **Style (our "thin ink" look, measured from the reference videos):** near-black ink #15110E; sclera #EDE6D6; no nose, no blush; colour only for teeth or tongue. In fractions of face width W: eye centres ±0.27 W; almond eyes 0.25 × 0.08 W; pupil one dark disc 0.08 W cut by both lids; highlight dot 0.02 W; brows tapered strokes 0.35 W long, 0.03 W thick; mouth line 0.009 W thick, 0.45-0.55 W wide. Big round white eyes only for shock.
* **Do not copy Roblox faces** (for example the "Man Face"). Draw your own signature face.
* **Blink pictures** (18, 19) have neutral eyes. If your main face is very different, redraw them to match, or blinks will pop.
* Check the result: build a test head (`build_r6_character.py -- --empty-scene --render test.png --engine CYCLES`) and key `head["face"]` to each number.

---

## 8. Stubble (beards) without new faces

`--stubble` (preset `mark`) adds a separate picture in the *same* projection, mixed over the skin **under** the face ink, so all 20 faces still work. The script draws it (beard band + moustache, speckled alpha). `--stubble-image file.png` uses your own (1024², same layout as the faces). Function: `make_stubble_image()`.

---

## 9. Face checklist (before stills)

- [ ] `face_rules.py check --edit edit.json`: no ERROR; every WARN is a planned shock swap.
- [ ] No face shorter than 48 f, except one shock per hit.
- [ ] Every face change sits on a head or body move.
- [ ] look_up / dread_up only with the head pitched up ≥ 5°.
- [ ] Blinks 18-19-18, calm faces only, every 3-4 s, not near cuts.
- [ ] All face keys CONSTANT.
- [ ] Second characters checked too (`--object NAME_head`).
- [ ] Face pictures unchanged (SHA-256 table above), or your own redraws on purpose.
