# BleRobx reference: characters, movement, acting, props and the monster

Everything we learned making the Toy Town toy move and act, with the exact numbers, why each number exists (which complaint it fixed) and which tool does it.
Faces have their own file: `faces.md`. Cameras: `camera.md`. Light and look: `lighting_look.md`.

**Frames.** All frames are 24 fps. "v12" = the final Toy Town file (59.3 s, 1424 edit frames, scene 1-1989).
Old pipeline scripts (`apply_*`, `catch_v10`, `hold_fix`) used **source frames** from before the v12 retime. v12 kept the walk at 1.0×, played the rest about **1.5×** slower (plus inserted holds) and the capture **1.3×** slower. So "8 f" in a v10 script is about 12 f on the v12 screen. This file gives v12 frames unless it says "source".

---

## 0. Bottom line (the 12 rules)

| # | rule | the number | why (the complaint it fixed) | tool / function |
|---|---|---|---|---|
| 1 | Never change the main character | lock file must PASS before every render | "why u change the character" | `hero_lock.py save` / `check` |
| 2 | New people = a new rig with a prefix, never an edited copy of the hero | `--prefix MARK` | the r8 kid was a copy of the hero and carried his keys, constraints and hidden objects | `build_r6_character.py --preset --prefix` |
| 3 | One rig and one size for everyone | 1.90 m to the head top, same pivots | so walk, acting, face and lock tools work on every character | `build_r6_character.build()` |
| 4 | Move in order: eyes → head → chest → hips | each 1-5 f after the one before | v8: "everything moved at once" (catch arm 90° in 2 f) | `Rig.look_at`, `Rig.turn` |
| 5 | Big moves get a small anticipation, a small overshoot, then a settle | anticipation ~10 % (head) / 1.7 % (body), overshoot 11-17 %, settle 35 % of the move | v8 head whips: 46° in 4 f, then dead | `ao_keys()` |
| 6 | Slow is good | walk steps 15-16 f; 90° turn 27 f; dread look-up 15-24 f; reaction holds ≥ 15 f (big 24-36 f) | v11 6/10: "character way too rushed, make it smoother" | `walk.py --step`, `Rig.turn(dur=)`, `insert_hold()` |
| 7 | No hold is ever frozen | every hold gets breathing + slow sway | v8: rig 100 % still on long holds | `Rig.breathe()` |
| 8 | Never use NOISE scale under 10 on the body | v12 uses 28-70 | scale < 10 reads as an "electronic" buzz | `Rig.breathe` (clamps to ≥ 10); v9 `FIX_BUZZ` |
| 9 | Feet never slide or sink | slide < 4 mm, sink < 4 mm (tested 2.1 / 0.8 mm) | v5/v6 feet sank 11 cm and skated 36 cm per step | `walk.py`, `walk.py --verify` |
| 10 | Faces change rarely | hold ≥ 48 f, blink 18-19-18 | "faces weird, changing a lot in 1 sec" | `face_rules.py`, see `faces.md` |
| 11 | The held card is in the same place in every shot | CardGrip numbers (§9.3), 3 arm poses | v8: "not consistent, esp. when holding the card" | `build_r6_character --card`, `CardGrip` |
| 12 | Stills first, final render only after OK | EEVEE 50 % stills, final 1080p (never 4K) | the 2-minute version was rejected: "I only like v12" | `stills.py`, `render_shots.py` |

---

## 1. Creator feedback → rule → tool (the "why" list)

Every rule below came from a real comment on a real version.

| version | what the creator said | what we measured | the fix (v12 number) | tool |
|---|---|---|---|---|
| v5/v6 | (walk looked fake) | feet sank up to 11 cm (108 of 138 foot-frames > 1 cm under the floor); planted foot skated 36 cm/step; 25 % of frames frozen by 3-frame holds; arms swung 65° | rigid-foot solver (slide 77 → 3 mm/f), cosine speed, no flat keys | `walk.py` |
| v8 5/10 | "walk too flat" | head locked to the torso (head-vs-chest motion 7 % vs refs 20-48 %, face roll 2.6° vs 5-12°); arms nearly invisible (hand speed 0.41 vs 0.70-0.92 heights/s); no weight drop (chest bob 4.9 % vs 10-11 %); swing foot scraped (±7 mm); steps 14 f vs refs 15-17 | 15 f steps, 5° roll onto the standing leg, 2.4 cm dip 5 f after each contact, swing foot lifted 7 cm, arms +25/−19° with 2.5 f drag, head nod 4.3° and roll 3 f late | `walk.py` |
| v8 | "pacing too fast", "scene by scene not consistent, esp. when holding the card" | card 46-52 mm outside the claw in shots 5-7 and 83-86 mm in shot 15; a hidden Track-To turned the card to face the head; card at the belly (65-68 cm under the eyes) | CardGrip empty under the hand, Track-To muted, same arm poses at every cut | `CardGrip`, §9 |
| v8-v9 | card fall + catch "AI slop" | card spun ~150°/frame at the swap (rotation wrapped 6.72 → −0.756), caught 14 cm from the claw, 1-frame stall | damped flutter, unwrapped rotation, hand waits 12 f, swap keyed onto the exact in-hand pose | `Rig.reach_catch`, §9.4 |
| v8 | (head moves) | shot 2 head 46° in 4 f; shot 13 60° in 9 f, then dead; zig-zag ±8° every 3-6 f | head turns 10-18 f with anticipation, overshoot, settle; chest follows 4-14 f later at 20-40 % | `Rig.look_at`, `Rig.turn` |
| v8-v10 | one-frame glitches at 0:07, 0:08, 0:29 | head snap 0.315 rad/f (src 191-192); a 1-frame motion-blur streak at 1150 (BEZIER into a reset to z −50); a dead stop at 1140 | neck keys re-spaced; CONSTANT keys on resets; one ease through | `check_glitches.py` |
| v8-v10 | lift = "stiff figure on a string"; eye grab "too quick", wanted motion | HERO still 1023-1076, then a steady weightless rise; eye locked on in 2 f | jolt, struggle, anticipation drop, yank, pendulum ±22° ×0.75, legs kick; capture got 4 s longer | `Rig.jolt/struggle/lift`, §10 |
| v11 6/10 | "character way too rushed, make it smoother" | calm shots median 46 f and dread 51 f vs refs 61-65; turn 22 f; look-up 10 f | v12 retime: walk ×1.0, after the walk ×1.5, capture ×1.3, ending ×1.4; turn 27 f, look-up 15 f, catch contact→settled 12 f | `insert_hold()` |
| v11 | "why u change the character" | his look changed between versions | never edit the hero; new people with `--prefix`; lock before every render | `hero_lock.py` |
| v12 | faces "weird, changing a lot in 1 sec" | median face hold 14 f; 38 of 45 holds under 2 s | hold ≥ 48 f, blinks 18-19-18 in calm faces only | `face_rules.py` |
| r8 (2-min) | "I only like v12" | the extension changed what worked | protect what works; extend only with the creator's OK; stills first | process |

---

## 2. The R6 rig (measured in v12)

```
HERO              empty on the floor between the feet; faces −Y. Walk / turn / lift / pull move THIS.
└─ P_body         (0, 0, 0)          pivot at floor level: lean, roll, twist, bob of the whole upper body
   ├─ P_hipL      (−0.18, 0, 0.72)   leg hangs DOWN from the pivot (leg mesh z −0.72..0)
   ├─ P_hipR      ( 0.18, 0, 0.72)   location.z = "telescoping leg" (rest 0.72; walk tucks up 4-7 cm)
   ├─ P_shL       (−0.545, 0, 1.36)  arm z −0.64..+0.08 around the pivot; handL (CardGripL for left-hand props)
   ├─ P_shR       ( 0.545, 0, 1.36)  the card arm
   │   └─ handR   (0, 0, −0.725) rot X 25°, scale Y 1.7     (C-claw)
   │       └─ CardGrip (−0.0211, 0, −0.0453) rot (−61.99°, 0, 90°) scale (0.5882, 1, 1)   = 1/1.7 undoes the hand scale
   │           └─ Card (0.0392, 0.140, −0.0166) scale (0.196, 0.28, 1), 2.5 mm thick
   └─ P_neck      (0, 0, 1.45)
       ├─ neckstub  cylinder r 0.11, h 0.08 (flat shaded)
       ├─ head      (0, 0, 0.24): cylinder r 0.235, h 0.42, bevel 0.11 × 8 segments (angle 30°)
       │   ├─ FaceProj (0, 0, −0.045)  the face picture projects from here (faces.md)
       │   └─ Hair2 / Cap
       └─ FaceFill  AREA 15 W, colour (0.55, 0.70, 1.0), at (0.35, −1.2, 0.3), Track-To head, NOT seen by the camera
```

All parent-inverse matrices are identity, every object uses XYZ Euler. Meshes sit at (0,0,0) under their pivot with the vertices already placed, so a pivot rotation is a clean toy joint. Blender 5.2 keeps keys in layered actions (`action.layers[].strips[].channelbags[].fcurves`); every BleRobx tool reads and writes both these and old-style actions (`acting.fcurve`, `acting.write_window`).

**Sign rules (checked in the file; `acting.py` uses degrees):**

| channel | + means | − means |
|---|---|---|
| HERO rot Z | turns to face +X (counter-clockwise from the top) | turns to face −X |
| P_neck X | chin down | **look up** |
| P_neck Z | head turns the same way as HERO Z + | other way |
| P_body X | lean forward | lean back |
| P_body Y | roll onto the +X leg | roll onto the −X leg |
| P_shL/R X | arm back | **arm forward / up** (−74° reaching out, −102…−126° card up to read) |
| P_hipL/R X | foot goes back | foot goes forward |

**Note:** P_shR is on +X: screen-right in a front shot, but anatomically the toy's *left* arm. We keep the v12 names because every tool uses them.

**Telescoping legs.** An R6 toy has no knees. `walk.py` and `acting.run()` slide `P_hipL/R location.z` up (the leg goes into the torso, up to 4-7 cm). The planted sole stays exactly on the floor while the body dips, and the swing foot lifts.

**Hands.** The C-claw is a torus piece (`claw_mesh()`): tube radius 0.032, centre radius 0.070 (outer 0.102, inner 0.038), a 60° gap pointing down and toward −X, object scale Y 1.7, subsurf 1 (render 2). In v12 `handR` also has wrist keys 209-851 (the card-read twist).

---

## 3. Build a character: `build_r6_character.py`

```
blender -b -P build_r6_character.py -- --empty-scene --save-as hero.blend --render hero.png
blender -b scene.blend -P build_r6_character.py -- --preset mark --prefix MARK --at 2,5.4 --save-as scene_mark.blend
blender -b -P build_r6_character.py -- --preset kid --prefix KID --hair spiky --no-cap --render kid.png --engine CYCLES
```
Mac: `/Applications/Blender.app/Contents/MacOS/Blender`. Windows: `"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`. Or open the script in Blender's Text Editor, edit `OPTIONS` at the top, press Run.

Options: `--preset hero|mark|kid --prefix --at X,Y --yaw DEG --skin R,G,B --top hoodie|jacket --top-color --pants --shoes --hair swoop|spiky|none --hair-color --cap/--no-cap --cap-color --stubble --stubble-image --faces DIR --textures DIR --card --no-face-light --cover-shoulders --render PNG --engine WORKBENCH|CYCLES --save-as --empty-scene`. Colours are linear RGB (Blender's colour picker, RGB tab).

### 3.1 Proportions (metres, in the pivot's space; built to v12 sizes, 0.0 mm off)

| part | parent | x | y (− = front) | z | bevel / subsurf | material |
|---|---|---|---|---|---|---|
| torso | P_body | ±0.36 | ±0.18 | 0.72…1.44 | 0.035 ×4 / – | skin |
| hoodie_torso | P_body | ±0.385 | ±0.205 | 0.69…1.45 | 0.06 ×3 / 2 | top |
| hoodie_hood | P_body | ±0.25 | 0.12…0.28 | 1.33…1.53 | 0.07 ×3 / 2 | top |
| hoodie_pocket | P_body | ±0.23 | −0.23…−0.20 | 0.76…0.96 | 0.015 ×3 / 1 | top |
| hoodie_collar | P_body | ±0.25 | ±0.21 | 1.425…1.485 | 0.025 ×3 / 2 | top |
| drawstring-1 / drawstring1 | P_body | x ∓0.07 | −0.215 | 1.33 ± 0.11 (r 0.012) | flat | string |
| leg | P_hip | ±0.1775 | ±0.1775 | −0.72…0 | 0.03 ×4 | skin |
| jeans | P_hip | ±0.19 | ±0.19 | −0.60…0.02 | 0.04 ×3 / 2 | denim |
| cuff | P_hip | ±0.195 | ±0.195 | −0.61…−0.55 | 0.02 ×3 / 1 | denim |
| shoe | P_hip | ±0.185 | −0.235…0.185 | −0.72…−0.60 | 0.04 ×3 / 1 | shoe |
| sole | P_hip | ±0.19 | −0.245…0.195 | −0.72…−0.68 | 0.015 ×2 | sole |
| arm | P_sh | ±0.175 | ±0.175 | −0.64…0.08 | 0.035 ×4 | skin |
| sleeve | P_sh | ±0.195 | ±0.195 | −0.475…0.075 | 0.05 ×3 / 2 | top |
| sleevecuff | P_sh | ±0.1975 | ±0.1975 | −0.50…−0.44 | 0.02 ×3 / 1 | top |
| hand | P_sh | claw at z −0.725 | | | subsurf 1 (render 2) | skin |
| head | P_neck | r 0.235 | | 0.24 ± 0.21 | 0.11 ×8, angle 30° | head_face |

Sole bottom z 0 (hip 0.72 − leg 0.72). Head top 1.45 + 0.24 + 0.21 = **1.90 m**; with the v12 hair 2.03 m. The ratios follow Roblox R6 (head 2×1×1, torso 2×2×1, limbs 1×2×1 studs).

**Known v12 flaw (kept for the hero):** the arm top (+0.08) pokes 5 mm above the sleeve top (+0.075), so a yellow patch can show at the shoulder. Mark and the kid use `--cover-shoulders` (sleeve top +0.095). The hero preset keeps v12 exactly, so the lock still matches.

### 3.2 Materials ("plastic toy + real cloth")

| material | recipe (Principled BSDF) | why |
|---|---|---|
| plastic_skin | base (0.91, 0.61, 0.03) = Roblox Bright yellow, roughness 0.38, coat 0, subsurface 0.15 (radius 0.6/0.35/0.2, scale 0.02) | the old (0.89, 0.54, 0.03) read too orange; a 0.15 coat gave a double highlight |
| fabric_hoodie | knit texture → RGB to BW → Map Range 0.05…0.45 → 0.55…1.25 → **Multiply** (factor 0.6) with tint (0.55, 0.29, 0.034); roughness 0.75…0.95; normal 0.6; **sheen 0.6**; Object coords, BOX projection, scale 8.333 | real cloth next to plastic = "toy realism" |
| fabric_denim | same chain, tint (0.10, 0.15, 0.30), factor 0.8, roughness 0.8…1.0, normal 0.8, sheen 0.3, scale 7.143 | |
| shoe / sole / string | (0.013, 0.013, 0.016) r 0.6 / (0.807, 0.776, 0.701) r 0.7 / (0.85, 0.82, 0.75) r 0.5 | |
| plastic_hair2 | base (0.12, 0.07, 0.04) → (0.20, 0.125, 0.075) by object Z 0.20…0.34 (darker roots), roughness 0.5, coat 0, subsurface 0.08, wave-band bump 0.35 (scale 9, distortion 4) + fine noise bump 0.05 (scale 300) | a glossy coat (0.2) and a cyan glint made the old hair look like CG |

v12 used CC0 Poly Haven `knitted_fleece` and `denim_fabric_06` (2k). Pass `--textures FOLDER` to use them. Without them the builder makes a procedural knit/twill that feeds the same Multiply chain (`fabric_mat()`).

### 3.3 Hair (and the hair-swap lessons)

**What v12 has:** three hair meshes under `head`: `Hair2` (14,660 vertices, sculpted, visible), plus the older `hair` (481 v) and `bangs` (64 v), both hidden. `Hair2` is private and is **not** shipped with BleRobx.

**What BleRobx gives you instead** (`hair_mesh()`; blobs on a skull cap, voxel Remesh 0.009 m + Smooth):
* `--hair swoop` (hero default): front quiff swept up and back, crown waves, side sweeps behind the temples, back volume. Top at 2.005 m (Hair2: 2.032).
* `--hair spiky`: 3 rows of cones (fringe, top, crown) joined into clumps.
* `--hair none`: the default when `--cap` is on.

**Lessons:**
1. **Never swap the hair on the hero in your working film.** Hair is part of "the character". Swap only in a *copy* you give away, or build a new character.
2. **A swap must fail the lock.** `hero_lock.py` fingerprints every hair mesh, hidden ones too (the v12 lock lists `Hair2`, `hair` and `bangs`). After a planned swap in a give-away copy, run `hero_lock.py save` once in that copy and keep the old lock with your own film.
3. **Safe hair = hair you made.** No free CC0 Roblox-style hair with a clear licence was found (Poly Haven and ambientCG have none; Fab packs had no clear price or licence). Use the builder hair, or sculpt your own (8-12 big tapered clumps, rounded tips, swept up and back, side pieces to eye level, back covers ~65 % of head height, 0.06-0.12 m above the head top; 30-45 min).
4. **Do not let side hair come down at the temples.** In a close-up it reads as "ear muffs". Keep side volume behind y = +0.03.
5. **Cones read as a crown or claws**; one sculpted piece reads as toy hair.
6. **Hair changes framing.** At 1.70 m (the reference-film CU) the close-up cut the hair off (head + hair is 0.62 m tall). An older build moved the CU to 1.95 m; the approved v12 CU is 50 mm at **2.30 m** (head + hair ≈ 55 % of frame height, measured in `camera.md` §1). When he looks up 40-50° the eye anchor goes up to z 1.80 so the hair is not cut.
7. **Hide, don't delete, an old hair** inside a working file, so you can go back. Hidden meshes stay in the lock.

### 3.4 Caps, jackets, stubble (second characters)

| | hero | Mark (grown man) | Kid |
|---|---|---|---|
| command | (default) | `--preset mark --prefix MARK` | `--preset kid --prefix KID` |
| top | hoodie, mustard (0.55, 0.29, 0.034) | **jacket** dark brown (0.16, 0.09, 0.05): fold-down collar ring, metal zip line, 2 flap pockets, no hood or strings | hoodie, teal (0.03, 0.62, 0.58) |
| head | swoop hair | **cap** (0.035, 0.035, 0.04), no hair, **stubble** | red cap (0.55, 0.015, 0.012) |
| legs | denim (0.10, 0.15, 0.30) | darker denim (0.07, 0.09, 0.16), brown shoes (0.06, 0.035, 0.02) | dark denim (0.035, 0.05, 0.11), white shoes (0.75, 0.75, 0.72) |
| names | HERO, P_body, head… | MARK, MARK_P_body, MARK_head… | KID, KID_… |

* **Cap** (`cap_mesh()`): 0.255 m dome (0.15 high), 7.5 cm band, a button, brim toward −Y; parented to the head at (0, 0, 0.16), rot X −4.6°. The brim starts *inside* the crown: the r8 kid cap "read as two shapes in CU", this fixes it.
* **Stubble:** a separate picture in the face projection, under the face ink (`faces.md` §8).
* **Why not copy the hero (what r8 did):** `kid1.py` copied every hero object and material with a `KID_` name and re-tinted with Multiply nodes. It works, but it carries every hero key, constraint and hidden object, and someone must remember to strip them. The builder starts clean.
* **Proven:** MARK and KID were built into a copy of v12. The hero fingerprint was identical before and after, no hero material was renamed or lost, and building a name that already exists stops with an error.

---

## 4. Lock the hero: `hero_lock.py`

```
blender -b scene.blend -P hero_lock.py -- save                       # once, when he looks right -> hero_lock.json next to the .blend
blender -b scene.blend -P hero_lock.py -- check                      # before every render: PASS, or the list of changes (exit code 1)
blender -b scene.blend -P hero_lock.py -- check --root MARK          # a second character (save one lock per character)
blender -b scene.blend -P hero_lock.py -- save --exclude "Card*,*Glow*,CardFall,CardGround"
```

**What it fingerprints** (every MESH under the root, children of children too, plus meshes in a collection of the same name; default exclude `Card*,*Glow*` because the card moves and glows on purpose): vertex and face counts; a hash of vertex positions rounded to 0.1 mm; the material list; modifiers; per material a hash of the node setup (node types, links, numbers and colours on the nodes, recursing into node groups, texture **file names** not folders, so the lock still matches on another computer). **Animation is not locked**, so posing and acting stay free.

**What it does not see:** pixel changes inside a face picture with the same name (use the SHA-256 table in `faces.md`), light changes, camera changes.

**History.** The first lock (an older pipeline script) fingerprinted the 30 hero meshes (drawstrings, hoodie ×4, legs/jeans/cuffs/shoes/soles ×2, head, bangs, hair, Hair2, neckstub, arms/hands/sleeves/cuffs ×2, torso) with mesh hash, vertex count, materials, modifiers and scale. It hashed full texture paths, so it failed on another computer. The BleRobx tool hashes file names only.

---

## 5. Walk, stop, turn, run

### 5.1 Walk: `walk.py` (from `apply_walk_v8.py`)

```
blender -b scene.blend -P walk.py -- --from 2,24 --to 2,6.2 --start-frame 1 --save
blender -b scene.blend -P walk.py -- --from 2,24 --to 2,6.2 --stop-frame 85 --step 16 --save
blender -b scene.blend -P walk.py -- --from 4,24 --to 4,6.2 --start-frame 1 --hero MARK --save     # second character
blender -b scene.blend -P walk.py -- --verify 1-92                                               # foot check
```
Options: `--step 14…18` (default 15), `--step-len` (default 0.75 m), `--hero NAME`, `--keep-rotation`, `--strings` (drawstring swing), `--keep-noise`, `--dry-run`, `--save-as`. It starts at full speed on the first frame (he walks into the shot): start it before the shot cuts in. Flat floor only (floor = HERO z at the first frame).

| item | value (parameter in `walk.py` P) | why |
|---|---|---|
| step | **15 f** (`STEP_F`), 0.75 m (`STEP_LEN`) = 0.050 m/f = 1.2 m/s | refs 15-17 f, 0.72-0.77 m; v8 had 14 f ("too fast") |
| slower steps | `--step 16`-`18` (scared, tired). r8 stretched the last two steps to ~18 and ~20 f with a time ramp before the stop | the tool accepts 14-18 only |
| v12 contacts | R 8, L 23, R 38 (puddle), L 53, R 67, L 77 (slow step), closing step lands 85, rest 87, settled 92 | |
| HERO path | y 10.864 at f1, then 0.05 m/f; a hidden cheat of 0.764 m at the cut 48→49 | |
| roll onto the standing leg | 5.0° (`ROLL` 0.088 rad); right 1.0, left 0.86 (a slight limp); peak at 42 % of stance (`ROLL_PEAK`) | v8 head-vs-body motion 7 % vs refs 20-48 % |
| chest twist with the arms | about ±4° (`TWIST_K` 0.19) | v6 had 1.4° |
| lean | 2.0° (`LEAN0` 0.035) + 1.0° pulse 2.5 f after each contact (`LEAN_PULSE`) | |
| body dip | 2.4 cm, deepest 5 f after contact (`DIP`, `DIP_AT`) | "down" pose = weight lands; v8 chest bob 4.9 % vs refs 10-11 % |
| swing foot lift | 7 cm at passing (`LIFT` 0.070) via telescoping legs; tuck 4 cm (`TUCK`) | v6 lift 0-7 mm = scraping |
| arms | +25° forward / −19° back (`ARM_FWD` 0.44, `ARM_BACK` 0.33), 2.5 f drag, right arm ×0.86 and 1.5 f later, splay 4° ± 1.7°, swing yaw only 0.02 rad | bigger yaw pushes the arm corners into the hoodie |
| head | nod 4.3° (`HEAD_NOD` 0.075) 5 f after contact, 40 % recoil; rolls with the body 3 f late (`HEAD_LAG`), 1.7° tilt | v6 counter-rolled the head = stiff |
| stop | last 2 steps slow (cosine speed from 71, rest 87); feet together at 85; body settles 2.2 cm at 86 and is back up by 92 (`STOP_DIP`); arms 3 decaying swings (×0.5, gaps 6/7/7 f) | v8 stop "hit a wall" (4 f to stop at 86) |
| drawstrings | damped pendulum, period 12 f, damping 0.40, max 0.12 rad (`--strings`) | |
| idle noise in the walk | NOISE / generator layers on body and hips are muted inside the walk (unless `--keep-noise`) | they rock the planted feet |
| feet | planted slide < 4 mm, sink < 4 mm = PASS (`verify`). Tested on the new rig: 2.1 mm / 0.8 mm | |

### 5.2 Turn (head leads): `Rig.turn(f, angle, dur=27)`

v12 turn to the poster (90°):

| f | 87 | 88 | 89 | 90 | 91 | 93.5 | 95 | 98 | 99.5 | 102.5 | 104 | 107 | 108.5 | 111.5 | 113 | 116 | 117.5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| neck Z° | 0 | **−3** | | | 18 | | **30** | | 26 | | 12 | | 1 | | −1.5 | | 0 |
| HERO Z° | | | 0 | **−1.5** | | 12 | | 34 | | 60 | | 80 | | **91.5** | | 90 | |

* The head starts **2 f before** the body with a 3° anticipation the other way, runs up to 30° ahead (1/3 of the turn), then gives it back as the body arrives.
* Body: 1.5° anticipation, +1.5° overshoot at 83 % of the time, settled at 27 f.
* Order: head starts at f − 2, chest (P_body Z) at f − 1 (about 20 % of the head's lead), body (HERO Z) at f.
* `Rig.turn(89, 90, dur=27)` rebuilds this within 0.1° (neck) and 2.1° (body).

| turn size | frames to settle |
|---|---|
| glance (eyes + head only) | 6-8 (v12 shot 4: 9 f to 86 %, peak at 12 f, settled 16.5 f) |
| normal head turn | 10-14 (refs 13-18) |
| 45° body turn | 14-18 |
| 90° body turn | 24-28 (v12: 27) |
| dread turn | 18-24, starting 10-14 f **after** the stimulus (r8 red flood: starts 10.5 f after, 18 f long) |

### 5.3 Stop → notice → turn
The v12 stop is two slow steps (77 and 85), feet together, a 2.2 cm settle, then a 6-8 f settle before anything new starts, then a **10-14 f hold**, then the eyes swap first (glance face) 4 f before the head turns.

### 5.4 Run: `acting.run(rig, f0, f1, start_xy, end_xy)` (not used in v12)
Defaults from reference run shots: 7 f/step, body lean 10°, arms ±55°, bob 3 cm in the flight phase, leg swing sized from the speed. Telescoping legs keep every sole above the floor (tested: deepest sink 5 mm). It is a cycle, not foot IK: worst planted slide 82 mm/f at touchdown. **Use it in wide/medium shots with motion blur; use `walk.py` when the feet are in the shot.**

---

## 6. Acting beats (eyes first, head leads, weight)

### 6.1 How every helper works
`acting.py` writes every move inside a **window**: keys strictly inside the window are replaced, and the curve value just outside is pinned with a key, so the new move blends into what was there (`write_window()`). Base values are read with F-modifiers muted, so breathing is never baked into keys (`base_value()`). Rotations are in degrees. Keys are BEZIER with AUTO_CLAMPED handles (no overshoot from the handles themselves); faces and visibility are CONSTANT.

`ao_keys(v0, v1, f0, f1, anticipation=0.10, overshoot=0.12, ant_frames=2)` makes the v12 move shape: start → anticipation (−10 % at f0+2) → 86 % at 75 % of the time → overshoot (+12 %) on f1 → settle to the target 35 % of the move later (at least 3 f).

```python
import sys; sys.path.append(r"/path/to/blerobx/tools/blerobx_tools")
from acting import Rig, insert_hold, run
r = Rig("HERO")                     # or Rig("MARK")
r.look_at(120, target=(4, 6, 1.7), face="glance_r")
r.turn(160, 90, dur=27)
r.look_up_dread(300, pitch=-19, dur=15)
r.jolt(400, face="shock")
r.breathe(96, 182, mood="calm")
r.save()
```

### 6.2 Timing table (v12, 24 fps)

| beat | frames | v12 frames / source | helper |
|---|---|---|---|
| eyes lead the head | face 4-6 f before | glance: face 168.5, head starts 173 | `look_at(eyes_lead=4)` |
| glance | 6-8 | shot 4: neck Z 173:0 → 182:9 → 185:10.5 → 189.5:9.5 | `look_at(dur=6…8)` |
| normal look | 10-14 | | `look_at(dur=12)` (default) |
| chest follows a look | 20-40 % of the head angle, 4-14 f later | | `look_at(body_share=0.25, body_lag=4)` |
| startle after a stimulus | 2-3 f, then hold ≥ 15 f | lamp drops 628, face scared 630.5 | `jolt()` |
| dread look-up | eyes 1.5-6 f first, head 15-24 f (v12: 15 f; r8 big one 24 f), starts 10-14 f after the stimulus | §6.3 | `look_up_dread()` |
| look-and-return | 19.5 f out, hold 4.5 f, 6 f back | red flood: neck Z 708.5:−3 716:25 722:50 728:55 732.5:48 738.5:8 743:0 | `look_at(return_after=)` |
| flinch | 2-3 f, 2 cm duck | red flood: body z 690.5 .051 → 693.5 .030; body X 0 → 4°; neck X −9.2 → −13 | `jolt(up=False)` |
| card catch | reach 13.5 f, hand waits 12 f, contact → settled 12 f | 273.5 … 311 (§9.4) | `reach_catch()` |
| raise a card to read | 9-10 f fast + 10-12 f ease-out; card rotation settles 6° → 0 in 4-5 f | | `key()` |
| reading hold | 22-77 f, NO tremble; lower the card in 8-9 f | | `breathe(mood="reading")` |
| hit / jolt | body 2-3 f, head 1-2 f later, face +2-3 f, decay 5-8 f to a NEW pose | §6.4 | `jolt()` |
| struggle | 3 efforts of 6-10 f with 8-14 f holds, ONE face | §6.4 | `struggle()` |
| reaction hold before a cut | ≥ 15 f (big 24-36) | v11 calm shots were 46 f vs refs 61-65 | `insert_hold()` |
| blink | 18-19-18 every 72-96 f, calm faces only | faces.md | `blink()` |

### 6.3 Dread look-up (eyes first), v12 shot 14: `Rig.look_up_dread(746, pitch=-19, dur=15)`

| f | 744.5 | 746 | 747.5 | 752 | 755 | 756.5 | 759.5 | 765.5 | 776 | 786.5 | 794 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| neck X° | 0 | | **+2** (chin dips) | −8 | | −17 | **−19** (overshoot) | −16 (settle) | −16.5 | −17.5 | −18 (keeps creeping) |
| face | | **look_up** (eyes first) | | | **dread_up** | | | | | | |
| P_body X° | | | | 0 | | −2.5 | | −3 | | | −3 (leans back) |

Shoulders rise 1.5 cm with the move. The moon shot (16) keeps creeping for 47 f (891.5: −15 → 938: −31), then flinches back when the eye opens. The helper rebuilds v12 within 1.8°. Slower is scarier: 15 f is the v12 move; 20-28 f for the big one.

### 6.4 Hits and struggle (v12 shots 11 and 18)

* **Lamp death (jolt):** body z 627.5 0.038 → 630.5 0.053 (+15 mm in 3 f), body X 0 → −3°, neck X 629 −10.5 → 632 −15 (head 1.5 f after the body), face scared at 630.5. `Rig.jolt(f, strength=1.0)`: body +15 mm and −3° in 2 f; neck starts 1 f after the body and reaches −4.5° at f+3; shoulders +2.5 cm; face at f+3; decays over 8 f to a new held pose (never exactly back).
* **Grab impact:** HERO z 1535.9 0 → 1538.5 **0.07** (2.6 f) → 1543.7 0.03; body X −7 → −11.5 → −16.6 (1539.8); neck X −35 → −47; face shock 1538.5. The body whiplashes 2 f after the HERO jolt (`apply_capture_v11.py`).
* **Struggle, v12 (too busy):** body X jolts at 1537, 1540, 1545, 1553, 1562, 1570, 1584, 1589, 1601, 1609 = every 5-9 f with no rest; it moved on 100 % of frames; 6 face swaps. **Fix:** `Rig.struggle(f0, f1, efforts=3, effort_len=(6,10), hold_len=(8,14), faces=("wince",), lean_back=-8)`: each effort leans back 8°, rolls ±4°, twists ±8°, arms −35° / −28°, then a real hold.

### 6.5 Weight and anticipation sizes (v12)

| thing | size |
|---|---|
| head turn anticipation | ~10 % of the move, 1-2 f (−3° before a 30° head lead) |
| body turn anticipation / overshoot | 1.5° / 1.5° on 90° (≈1.7 %) |
| glance overshoot | +1.5° on 9° (17 %), settle 4.5 f |
| look-up overshoot | −19 → −16 (16 %), settle 6 f, then creep −2° over 30-36 f |
| chin dip before a look-up | +2°, 1.5 f |
| catch impact | +6° arm dip, body −2.2 cm, 2-3 f after contact |
| fix for a 36° look-up in 2 f (src 190-192) | spread over 188-201 with 10 % anticipation and 3 % overshoot (`fix_glitches_v10.py` #1) |

---

## 7. Idle: never frozen (`Rig.breathe`)

Every hold gets an **additive** F-modifier layer, restricted to the hold, with a 6 f blend in and out. `Rig.clear_idle(f0, f1)` removes it.

| layer | value |
|---|---|
| breathing | FNGENERATOR SIN, additive: P_body loc Z 5-6 mm, chest rot X −0.6…−0.8°; shoulders ×1.3, 3-4 f late; neck counter-bob 8 f late |
| sway | NOISE (blend ADD, strength = amp / 0.33, offset = −0.5·strength, so it is centred): body roll ±1.4-1.6°, twist ×0.8, side shift ±7 mm; neck ±1.4-2.2°; free arm ±1°; card arm ±0.3-0.6° |
| noise scale | 35-60 f in the helper (v12 file: 73 noise layers, scale 28-70). **Never < 10** (clamped in the code) |

| mood (`MOODS`) | breath period | rise | chest | noise scale | body / neck / card arm sway |
|---|---|---|---|---|---|
| calm | 72 f | 5 mm | 0.6° | 50 | 1.5 / 2.2 / 0.6° |
| tense | 48 | 6 mm | 0.7° | 45 | 1.6 / 1.6 / 0.6° |
| afraid | 40 | 5 mm | 0.7° | 40 | 1.4 / 1.4 / 0.6° |
| scared | 32 | 5 mm | 0.7° | 40 | 1.4 / 1.6 / 0.6° |
| caught | 30 | 5 mm | 0.7° | 35 | 1.4 / 1.6 / 0.6° |
| reading | 72 | 5 mm | 0.6° | 50 | 1.4 / 2.0 / 0.4° (card drift ≤ 2 px/f) |

v12 breathing holds (measured in the file): 98-227 72 f · 228-332 48 · 334-491 72 · 492-587 48 · 594-654 40 · 678-804 32 · 806-850 32 · 864-986 40 · 1484-1536 30.

* **Why:** before the fix, head drift was a median 0.1 % of frame height per frame against 0.85 % in the refs; the chest was 100 % frozen in shots 4, 6, 8 and 15.
* **No tremble while reading.** An early fix (`hold_fix.py`) added a scared tremble on the card arm with noise scale 1.6-3 f; it read as buzz ("hand tremble still busy"), and the v9 pass (`FIX_BUZZ`) set every body noise under scale 10 to 30. Only a slow settle wobble after the catch.
* **The neck already animated? No neck sway** (v9 catch hold used 0 neck sway).
* Walk windows get no body or hip noise (`walk.py` mutes it).
* Tested: `breathe(tense)` gives P_body z 12 mm peak-to-peak (2 × 6 mm), as designed.

---

## 8. More time without re-animating: `insert_hold(frame, n)`

Inserts n frames of hold at `frame` into everything animated: keys, handles, restricted modifier ranges, markers and the scene end at or after the frame move n later, and the state at frame − 0.55 is held (CONSTANT curves stay CONSTANT).

* Tested on v12: `insert_hold(250, 18)` shifted 397 curves, scene end 1989 → 2007, marker S06 330 → 348, the card swap 300.5 → 318.5; the pose was flat during the hold.
* Then put `breathe()` on the new hold.
* **Run it ONCE per beat.** In r8 a script ran twice and doubled a retime. Every run is logged in the text block `blerobx_holds`.
* The capture used the same idea: `apply_capture_v11.py` inserted 96 f (4 s) from source 1023, piecewise per shot (17: 1023-1048 → 1023-1062, 18 → 1063-1106, 19 → 1107-1154, 20 → 1155-1246, the rest +96), guarded by a text-block flag so it never ran twice.

---

## 9. The card (and other held props)

### 9.1 Build the card: `generators/build_paper_card.py` + `generators/make_paper_textures.py` (textures)

```
python3 tools/blerobx_tools/generators/make_paper_textures.py --out tex
blender -b scene.blend -P tools/blerobx_tools/generators/build_paper_card.py -- --name Card --tex-dir tex --glow --save
```

| item | value | why |
|---|---|---|
| size | 0.196 × 0.28 m | |
| thickness | **2.5 mm** (Solidify, offset −1, rim on) | 4 mm read as a tile, not card stock |
| mesh | 24 × 34 grid; fold on row 18 of 34 (sharp edge) | a crisp crease highlight |
| shape | curl z = 0.42·x² (long edges 4 mm toward the print); each half tilts 6° (valley fold); top-right dog-ear 20° with the hinge 32.8 mm from the corner | flat planes look fake |
| edge | bevel 0.6 mm, 2 segments, angle 60°; edge material (0.50, 0.45, 0.36) rough 0.92 sheen 0.4 | the edge catches a highlight |
| shape keys | Flutter (12 mm S-wave along the long side, −1…1), CurlMore (+10 mm at the long edges), Pinch (bottom 14 % bends 10 mm toward the palm) | falling-leaf flutter, impact, grip |
| paper material | colour, roughness, normal (0.8) maps; translucency mix 0.18; the back print shows through mirrored; EEVEE thickness mode SLAB; render method DITHERED | real paper |
| glow | emission (1.0, 0.045, 0.02) × mask: eye 1.0, "DON'T LOOK UP" 0.45, border 0.25, halo 0.30; × `glowmul` × gain 0.6 | |
| glow on (shot 15) | glowmul 0 → 0.6 → 0.1 → 1.0 → 0.75 → 1.0 over 5 f, then breathes 0.9/1.1 every 6 f (`glow_keys()`) | a power-on sputter |
| glow spill | area light 0.15 × 0.21 m, red (1.0, 0.05, 0.02), 3 cm off the print, energy driven = 3 × glowmul | red light on the hand and face |
| card key lights | grazing spots 65-72° from the card normal: shot 6 warm (1.0, 0.78, 0.52) 18 W at 0.6 m from 68°, cool rim 6 W from 80°; shot 7 warm 22 W from 70° on the side away from camera | grazing light shows the crumple and fold |
| poster | same paper material (normal 1.0, translucency 0.25), subdivided 20 cuts, bottom-right corner lifted 15 mm off the wall | a poster "unstuck" at one corner |

Textures (`make_paper_textures.py`, our own, fonts Anton / Archivo Black are free Google fonts): `card_front_color/back_color/rough/back_rough/height/normal/back_normal/alpha/glow_mask/glow_halo.png` at 1434 × 2048, poster maps at 1200 × 1640.

### 9.2 `Card`, `CardFall`, `CardGround`: one prop, three objects
* `CardFall` = the falling card (same mesh and materials, own shape-key copy).
* `Card` = the card in the hand, child of `CardGrip`.
* `CardGround` = the card lying on the street after he drops it.
Only one is visible at a time: `hide_render` **and** `hide_viewport` keyed CONSTANT.

### 9.3 The grip (`CardGrip`): the same hold in every shot
* `CardGrip` is an empty under `handR`; its parent scale (1, 1.7, 1) is cancelled by scale (0.5882, 1, 1). v12 numbers in §2. `build_r6_character.py --card` builds it (and `CardGripL` on the left hand).
* The card's bottom edge sits **50 mm** into the claw from the ring centre (inner wall 38 mm, tips 84 mm), bitten at 30 % along the bottom edge (the side near the arm, so the card never cuts into the arm block and the claw stays below the text). It leans 3° on one jaw (reads as pinched, not floating). About 30 % of the card is hidden; the claw hole never faces the lens.
* Pinch shape key 0.45 while held, squeeze 0.9 on the catch frame.
* **Mute any Track-To on the card.** In v8-v10 a hidden Track-To aimed the card at the head and overrode every rotation key.
* Hold position: card centre 0.8-1.2 head heights below the head centre, about an arm's length out (READ: 0.59 m forward, 0.14 m right, 0.14 m below the eye), face pointing at the eyes (±10°), tilted up 20-35°. One hand reads, the other hangs.
* **Arm poses (P_shR X, Y, Z degrees):** READ (−103.8, 36.5, −47.3); CARRY (−30, 0, −6) with P_shL (0, 0, −3); INSERT (−24.9, 43.6, −2.3); LIFT (−40.6, 0, 4) / (−25.2, 0, −8). Change pose only on screen, over 8-10 f. Key the same pose CONSTANT on both sides of a cut (the "cut cheat").
* If the arm covers the card for a camera, orbit the camera a few degrees (the hold fix ray-tested this), do not move the card.

### 9.4 The catch (v12 shot 5; `props.py catch`, `Rig.reach_catch(contact, wait=12, lead=26)`)

```
blender -b scene.blend -P tools/blerobx_tools/props.py -- catch --falling CardFall --held Card --from 227 --contact 299 --period 33 --save
```

| f (v12) | 227 | 273.5 | 287 | 293 | 299 | 300.5 | 302 | 306.5 | 311 | 329 | 341 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| what | card starts falling (CardFall shows) | **dip** +3° (anticipation) | hand up and **waiting** (−74°) | tracks −76° | contact −74° | **swap**: CardFall hides, Card shows | **impact** +6° (−68°) | rebound −73° | settled −74° | raise to read −126° | read −102.7° |

* Reach 13.5 f; the hand **waits 12 f** under the card (line it up 6-10 f before contact); contact → settled ~12 f. Catch pose P_shR (−74, 0, −12).
* Free-arm sympathy: P_shL −8° → −13° → −4°. The body dips 2.2 cm 3 f after contact; body X −3.5 → −2 → +1.5 → +2 → +0.5°.
* The head follows the falling card **3 f late**: neck X = −0.85 × the card's elevation angle (clamped −34…+22°), neck Z = 0.6 × its side angle (clamped −12…+18°); then looks down at it (+16 → +9°).
* **Flutter path (script numbers, source frames; ×1.5 on the v12 screen):** starts 3.3 m up and 0.30 m to the side; sways ±0.20 m sideways with a 22 f period (33 f on screen; `props.py` defaults to 22, use `--period 33` for the v12 screen speed); the fall speed follows w = 0.35 + 0.65·cos² (slow at each turn-around, fast in between, like a leaf); tilt 0.55 rad × the sway; slow yaw 0.5 ± 0.35 rad over 55 f; the sway dies over the last 12 f; for the last 9 f it blends (position lerp + rotation slerp) into the exact in-hand pose. Keys every frame, LINEAR, quaternion rotation with the sign kept continuous (no flips).
* **Swap rule:** on the swap frame the falling card must sit exactly on the in-hand pose. A 1-frame stall or a big rotation jump there reads as a glitch (v10: 177° flip, fixed by spreading it over 18 f and using euler-compatible rotations).
* `Rig.reach_catch()` does the arm, the free arm and the body only. `props.py flutter` (`flutter_fall()`) builds the card's falling-leaf path onto the exact in-hand pose, and `props.py catch` (`catch()`) does both plus the visibility swap and the Pinch key.

### 9.5 Dropping it (capture)
At the yank the card slips out: `Card` hides and `CardGround` shows on the same frame (v12 1608.7), then CardGround flutters to the ground in 14 f (source 1119 → 1133: z 1.1 → 0.006, rotation settling, last key CONSTANT).

---

## 10. Capture: lock-on, grab, struggle, lift-off, pull-in (v12 shots 17-20)

From `apply_capture_v11.py` (source frames there; v12 plays it 1.3× slower). v12 frames below come from the v12 file.

1. **Eye lock-on (refs):** darts every 4-8 f, a scanner settle of 12 f, lock at about 16 f, then **16-24 f of stillness before the hit**. The sound comes 2-3 f after the motion. v10 locked on in 2 f then held dead ("too quick"); fix: lock over 14 f plus a slow push-in (`fix_glitches_v10.py` #6).
2. **Grab = the eye squeezes then snaps wide.** Lids narrow 0.25 → 0.85 (lock), a 1-frame squeeze to 0.92, then snap to 0 (wide) on the grab frame; slit 0.065 → 0.022 (lock) → 0.15 (grab) → 0.22 (pull) → 0.04 (gulp); glow 1.0 → 1.8, a 1-frame inhale dip to 1.6, then flash 4.0. The lift beam light **snaps** on with the jolt (it was a soft 13 f ramp).
3. **Hit:** HERO z +7 cm in 2.6 f (v12 1535.9 → 1538.5), face shock, body whiplash 2 f later (§6.4).
4. **Struggle:** 3 efforts with holds (`Rig.struggle`). The neck snaps up to the eye on each yank and looks down for the ground between.
5. **Yank / lift:** HERO z 1606.1 0.08 → 1608.7 0.25 → 1610 0.42 → 1611.3 0.55 → 1613.9 0.62 (+0.54 m in 7.8 f), a small drop to 0.52 at 1617.8, then rising to 2.2 m by 1671. Toes drag before the yank.
   * Pendulum roll (HERO Y): 1616.5 +21.8°, 1624.3 −18.3, 1632.1 +14.9, 1639.9 −10.3, 1647.7 +6.9 = a half-swing every 7.8 f, each ×0.75 (refs ~23°).
   * Legs kick every ~7.8 f, alternating (P_hipL 1611 20°, 1615 31.5°, 1623 5.7°, 1631 28.6°…). Arms flail and claw back at the ground every 3-4 f, the free arm 2-3 f out of phase.
   * Every yank: red eye-light flash and a camera jolt (a few frames of damped shake).
   * `Rig.lift(f0, f1, height=2.1, roll=22, kick_every=6)` makes this pattern with source-speed defaults (half-swing every 7 f ×0.72, kicks every 6 f). For the v12 feel use `kick_every=8`.
6. **Pull into the eye:** v12 1690.6 → 1733.5, accelerating (y 5.18 → −55 m, z 2.1 → 21.7 m, keys every 2 f LINEAR along a power curve), tumbling (HERO X 17° → 52°, Y 11° → −34°, Z 20° → 92°, head first toward the eye), scale 1 → 0.6 → 0 at 1728-1733 (CONSTANT: he is gone and stays gone). Focus racks from him to the eye over the last 10 f.
7. **Swallow + lid slam:** glow flash 8.0 on the swallow; upper lid slams in **4 source frames, accelerating** (0 → 0.35 → 0.75 → 1.0; about 6 f on the v12 screen, 1746-1752), lower lid 1 f later, cracks blaze (6.0) on the slam, then the red light leaks and dies. A slow lid close at the end of a shot needs ~16 f (v10 closed "visibly in 5 frames" and looked like a glitch).
8. **No dead stops, no smears:** one ease-in-out through the pull (v10 had a dead stop at 1141); hold the last pose CONSTANT and move resets off the visible frame (v10 had a motion-blur smear at 1150).

---

## 11. The monster eye: `generators/build_monster_eye.py` + `generators/make_eye_textures.py`

```
python3 tools/blerobx_tools/generators/make_eye_textures.py tex_eye
blender -b scene.blend -P tools/blerobx_tools/generators/build_monster_eye.py -- --camera S17 --lock-at 1484 --moon EyeMoon --open-at 865 --tex-dir tex_eye --save
```

One eye asset (collection `EYE_ASSET`) used twice as collection instances: `EyeMoonInst` set into the 80 m moon sphere, and `EyeHeroInst` 2.87 m in front of the shot-17 camera. Both show the same objects, so gaze, lids and slit match in both shots.

| part | value | why |
|---|---|---|
| eyeball | radius 0.5 m (asset), sclera roughness 0.35, coat 1.0 / 0.04 IOR 1.376 (wet), subsurface 0.15; dark limbal ring (−55 %, width 0.045) at the iris edge | wet, alive |
| iris | radius 0.62 of the eyeball; concave bowl 0.10 deep (parallax under the cornea); albedo ×0.45; bump 0.6 | depth |
| pupil | vertical slit made in the shader: `SLIT` value node (default 0.085 of iris radius), ember glow hugging the slit (`GLOW` node), emission ×8 (Cycles start value) | animate two numbers, not geometry |
| cornea | sphere centre 0.3788, radius 0.7412 (meets the limbus exactly, apex 1.12); transmission 1, roughness 0.02, IOR 1.376; EEVEE raytraced refraction | |
| lids | opening half-width 0.92, upper apex 0.50, lower 0.36, outer-corner lift 0.08; close on a line 0.12 below centre (upper lid travels most); shape keys `narrow` and `closed`; rounded margin 0.07 | |
| lid skin | dark flesh near the eye (×0.55) → moon rock at the patch edge (×3.0); wet margin roughness 0.6 → 0.06 with coat; wrinkles parallel to the margin; lava cracks emission (1, 0.025, 0) ×2.5 via `CRACK_GLOW` (above 10 turns white under AgX) | |
| in the moon | eye opening half-width 0.60 of the moon radius (the old painted eye was ~0.70); skin patch 0.2 % above the sphere (no z-fighting); a 42° hole cut in the moon material | |
| hero CU | 85 mm, eye 2.87 m away: frame = 2.1 eye radii wide, iris ~60 % of the width; lights EyeKey17 area 120 W (0.85, 0.9, 1.0) and EyeRim17 red spot 120 W, on only in shot 17 | |
| cornea vs lid | drive cornea scale Z = 1 − 0.2·min(1, 1.6·closed) | the cornea bulge poked through the closing lid |

**Animation (shot 16 open, shot 17 lock-on):**
* Closed while the moon rises; opens when it clears the roofs: a 2 f crack-open, then a 6 f fast open; cracks 0.6 → 1.4.
* Saccades: 2 f darts with a small overshoot (0.02-0.03 rad) and settle, **LINEAR** keys (no easing between darts); holds between darts; the final lock-on is a 4 f+ BEZIER ease into the lens.
* Optional slow blink: close 2 f, hold 1, open 3.
* Micro-tremor on the gaze: NOISE scale 3, strength 0.008 (~0.003 rad). This is the only place a noise under scale 10 is allowed: a real eye trembles; a toy body must not.
* The creator **hated a red eye puddle on the floor** (v8). The eye lives in the sky; r8 turned the puddle into plain water that only *reflects* the moon eye.

Textures (`make_eye_textures.py`, procedural, our own, 2048 px; `build_monster_eye.py` paints simple ones itself if they are missing): `sclera_color`, `sclera_vein_mask`, `iris_color`, `iris_height`, `iris_emit`, `lid_flesh_color`, `lid_flesh_height`, `socket_crack_emit`.

---

## 12. Recipe: make a new character

1. **Decide who it is** in one line (story role), then pick a preset close to it: `hero` (hoodie), `mark` (jacket, cap, stubble), `kid` (hoodie, cap).
2. **Build it with a prefix** into your scene. Never duplicate the hero:
   `blender -b scene.blend -P build_r6_character.py -- --preset mark --prefix MARK --at 3,5 --yaw 30 --top-color 0.2,0.1,0.05 --save-as scene_mark.blend`
3. **Change only colours, outfit, hair/cap, stubble.** Keep the rig numbers (height 1.90 m, pivots, claws), so every tool works. Use `--cover-shoulders` on new people.
4. **Make it read as a different person from far away:** a different top colour and a different head shape (cap vs hair). Test a WORKBENCH still: `--render mark.png`.
5. **Faces:** it uses the same 20 faces. To give it its own look, add stubble or redraw its faces (faces.md §7) and point `--faces` to that folder.
6. **Light:** it gets its own FaceFill (15 W, cool, Track-To its head, invisible to camera). Keep it the same in every shot.
7. **Lock it:** `hero_lock.py -- save --root MARK --lock mark_lock.json`, and check the hero's lock still PASSES.
8. **Animate it with the same tools:** `walk.py --hero MARK`, `Rig("MARK")`, `face_rules.py check --object MARK_head`.
9. **Stills first** (`stills.py`), show the creator, then render.

## 13. Recipe: make a new monster or prop

1. **One asset, many instances.** Build it once in its own collection and place collection instances (moon eye + close-up eye were one asset). Then every shot matches.
2. **Animate a few named numbers**, not geometry: value nodes (`SLIT`, `GLOW`, `CRACK_GLOW`, `glowmul`) and shape keys (`narrow`, `closed`, `Flutter`, `Pinch`). Name them so scripts can key them.
3. **Real-world scale and thickness.** Card 2.5 mm, not 4 mm; check the size against the 1.90 m hero.
4. **Never constrain a prop that has keys** (no hidden Track-To); parent it to a grip empty (`CardGrip`) that cancels the hand's scale.
5. **Swap objects for state changes** (CardFall → Card → CardGround) on one frame, with the falling one keyed onto the exact next pose. Key `hide_render` and `hide_viewport` CONSTANT.
6. **Organic motion:** darts LINEAR 2 f, eases BEZIER; flutter = damped sway + uneven fall speed; slams accelerate over 4 f; slow closes ~16 f. A monster gets stillness before it strikes (16-24 f).
7. **Light the prop on purpose:** grazing key 65-72° to show its surface, a spill light driven by its glow.
8. **Use free CC0 parts when they fit** (Poly Haven, ambientCG; record the licence). Make your own when no clear licence exists.
9. **Do not put the monster where the creator said no** (the floor puddle eye).
10. **Stills first**, then render.

---

## 14. Checklist (before stills, and again before the final render)

**Character**
- [ ] `hero_lock.py check` PASSES for the hero (and every other character's lock).
- [ ] Nobody was duplicated from the hero; new people use a prefix.
- [ ] Nothing goes through anything at extreme poses (arms into the hoodie, hair into the head, the card into the claw, the cornea through the lid).
- [ ] Hair not cut at the top of close-ups (v12 CU 2.30 m; anchor raised when he looks up).

**Movement**
- [ ] `walk.py --verify` on every walk: slide and sink under 4 mm.
- [ ] Every big move goes eyes → head → chest → hips, with anticipation, overshoot and settle.
- [ ] No move is faster than the table (no 36° head move in 2 f; turns 24-28 f for 90°).
- [ ] Every hold has `breathe()`; no body noise under scale 10; no tremble while reading.
- [ ] Reaction holds ≥ 15 f (big 24-36 f). `insert_hold` ran once per beat.
- [ ] `check_glitches.py --edit edit.json`: no one-frame snaps, smears or dead stops.

**Props and capture**
- [ ] The card sits in the claw the same way in every shot (CardGrip, READ/CARRY/INSERT poses, same pose on both sides of a cut).
- [ ] No Track-To or other constraint fighting keys.
- [ ] Prop swaps happen on one frame, onto the exact pose, with CONSTANT visibility keys.
- [ ] The monster is still for 16-24 f before it strikes; darts LINEAR, lock eased.

**Faces** — see `faces.md` §9.

**Render**
- [ ] Stills (EEVEE, 50 %) shown and approved. Final 1080p, never 4K.

---

## 15. Tools and functions used in this file

All in `tools/blerobx_tools/` unless marked "pipeline script".

| file | functions / modes used here |
|---|---|
| `build_r6_character.py` | `build()`, `preview()`, `claw_mesh()`, `fabric_mat()`, `hair_mat()`, `hair_mesh()`, `cap_mesh()`, `face_mat()`, `make_stubble_image()`, `default_faces_dir()` |
| `acting.py` | `Rig.face`, `blink`, `look_at`, `turn`, `look_up_dread`, `jolt`, `struggle`, `lift`, `reach_catch`, `breathe`, `clear_idle`, `key`, `save`; `ao_keys`, `run`, `insert_hold`, `write_window`, `base_value`, `fcurve` |
| `walk.py` | `apply()`, `plan()`, `verify()` (`--verify`) |
| `face_rules.py` | `check`, `fix`, `list` |
| `hero_lock.py` | `save`, `check`, `show` |
| `props.py` | `grip` (`make_grip()`), `flutter` (`flutter_fall()`), `catch` (`catch()`), `handoff`, `mute` / `unmute` |
| `generators/` | `build_paper_card.py` + `make_paper_textures.py` (card, poster), `build_monster_eye.py` + `make_eye_textures.py` (monster eye), `draw_faces.py` (face pictures) |
| `check_glitches.py`, `fix_glitches.py`, `stills.py`, `camkit.py` | glitch scan and repair, preview stills, camera roles |
| older pipeline scripts (not shipped) | `catch_v10.py`, `apply_capture_v11.py`, `hold_fix_ours.py` and the others named in this file. Every number they used is written above, so you can rebuild by hand. |

Tested (bpy 5.2.2, headless): 23 of 25 non-hair body meshes 0.0 mm from v12 (handL 0.5 mm; handR differs only because v12 keys its wrist); head top 1.900 m; MARK into v12 with the hero lock PASS; turn within 0.1°/2.1°, look-up 1.8°, glance 2.2°; walk slide 2.1 mm, sink 0.8 mm; run sink 5 mm; a front render shows the face pictures unmirrored.

**Sources:** measured in the approved v12 .blend, the older Toy Town pipeline scripts and build notes (not shipped), the BleRobx character tests, and the creator's feedback history.
