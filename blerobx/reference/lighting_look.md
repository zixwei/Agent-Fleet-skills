# BleRobx: lighting and look reference

<!-- Sources: lights, world, volumes, EEVEE, colour and compositor read from the approved v12 .blend (bpy 5.2.2);
  per-frame picture stats of the v12 video; the card and eye builders (now tools/blerobx_tools/generators/);
  the look-dev review of an earlier version; notes on three reference films (Ink Game, Liar's Bar, Fugitive).
  Kit: tools/blerobx_tools/lighting_kit.py (34/34 headless checks).
Frames below are SOURCE frames in v12.blend (the edit uses them via examples/edit_v12.json). Watts = Blender light power. -->

## Bottom line

1. **Night = dark blue world + one warm practical (the street lamp) + warm windows + a hero-only rim.** Everything else is a story event.
2. **Light IS the story.** Windows go out one by one → the lamp flickers, then dies → black → red floods in from the monster → the red beats like a heart (36 f) → a flash at the swallow → the lamp comes back on an empty street.
3. **Hard steps for practicals.** Flicker keys are CONSTANT (one value per frame). Ramps are LINEAR. Pulses are smooth.
4. **Light events start 5–8 frames inside a shot, never on the cut frame.**
5. **Red only from the threat's side.** Never red from the front before the attack.
6. **The look:** AgX + "Medium High Contrast" + a soft S-curve + bloom + fog glow + a little chromatic aberration + vignette + animated film grain. One call: `lighting_kit.setup_look()`.
7. **Wet street:** puddle mask on the asphalt (roughness 0.03 in puddles, flat normal, base × 0.35). Reflections only work if lamps, windows or neon are in frame.

## 0. The rulebook: number, why, tool

| # | rule | number | why (complaint or measured problem it fixed) | tool |
|---|---|---|---|---|
| 1 | one warm key, from behind/side | LampCone 2200 W, θ −133°, 1.2 m, 3.33 m up | the look-dev review: flat front light = "CG preview"; refs key:fill 6–8:1 | `night_street_rig()` |
| 2 | lamp colour warm-white, not orange | (1.0, 0.8, 0.6) | old ~2200 K lights (1, 0.62, 0.32) + AgX Punchy made "everything orange", skin 20° too red | `WARM_LAMP` in the kit |
| 3 | hero-only rim + face fill | rim 45 W light-linked; face fill 18 W warm parented to the neck | the hero must separate from the dark set; faces never fall to black | `night_street_rig(hero=..., hero_collection="RimRecv")` |
| 4 | light change 5–8 f inside the shot | S11 warning blip 6 f in, red flood 7 f in | one-frame pops at 0:07 / 0:08 / 0:29; LiftBeam came on AT the cut = 1-frame front light | `flicker()`, `red_flood()` start frames; `sync_events.py` `oncut` lines |
| 5 | windows go out far → near, faster | gaps 13, 11, 9, 6, 4, 4, 2 f (each ≈ 0.78 × the last) | escalation must speed up (v12 approved) | `windows_out()` |
| 6 | a dying light: on / dim / off / on / decay | 16-frame `lamp_death` pattern, then hold black | refs: about 7 f of flicker, then 18 f of black; a smooth fade reads as a dimmer, not a death | `flicker(..., "lamp_death")` |
| 7 | followers keep the cheat invisible | LampPoint 0.159 × cone, HeroRim 0.0205 × cone, bulb emission follows | when the lamp dies, everything "from it" dies too | `flicker(..., followers={...})` |
| 8 | dead lights stay dead | — | v12 SignLight came back at 180 W from S13 with no story reason | `blackout()`; `report()` per shot |
| 9 | red only from the threat side | EyeRed from (1.5, −30, 16), 38.9 m away; back/side light on camera | "red dot on the floor"; red visible before the moon = story leak | `red_flood()`; the eye spot is placed at the monster |
| 10 | danger = one saturated colour | red (1.0, 0.05, 0.03); saturation 0.59–0.81 in the red part | each threat owns its colour (refs: blue for #108, gold for 001) | `RED` in the kit |
| 11 | aftermath = darkest, greyest | luma median 0.08–0.095, saturation 0.20–0.35 | the stillest part of the refs | grade target (measure stills) |
| 12 | fog in light cones and low, not the sky | haze ≈ 0.009 at the ground → 0.002 at 9 m; lamp fog 0.035 | look-dev: "fog global and milky" | `volume_box()` in `night_street_rig()` |
| 13 | practicals the camera sees must glow | bulb emission 40, windows 7 | refs: every frame has one near-white element; ours had none (99th pct 31–51 vs 72–81) | `night_street_rig()` |
| 14 | the look chain | see §1 | no grain, no bloom = "waxy", "CG" | `setup_look()` |
| 15 | per-shot cheat lights named by shot | CardKey6, EyeKey17, W9L_*; `hide_render` keyed 1–2 f outside the shot | a light from a dropped shot stayed keyed (CardWarm7) → warm flash | `make_light()` + `hide_render` keys |
| 16 | background fire never freezes | noise base 78 W, strength 34, scale 2 | v12 fire keys ran out at src ~390 → constant 63.6 W | `fire_flicker()` |

## 1. The render look (exact v12 values)

### 1.1 Colour management

| setting | v12 value |
|---|---|
| display | sRGB |
| view transform | **AgX** |
| look | **AgX - Medium High Contrast** (not Punchy: Punchy + orange lights = "everything orange") |
| exposure / gamma | 0.0 / 1.0 |
| curve (combined C channel) | ON: (0, 0.003) · (0.18, 0.15) · (0.65, 0.70) · (1.0, 0.97). Lifts black a hair (no crushed digital black), sinks the mids (darker night), lifts the upper mids (faces and lamp pools pop), rolls the whites off at 0.97 |
| white balance | off |
| sequencer colourspace | sRGB |

- Under AgX, an emission strength above ~10 turns white. Keep coloured glows (eye cracks, red card) at 2.5–8 and let the glare nodes carry the glow.

### 1.2 Compositor chain (`TT_Look` in v12, rebuilt by `setup_look()` as `BR_Look`)

```
Render Layers
 → Glare  Bloom     threshold 1.0  smoothness 0.25  strength 0.35  size 0.7  quality High
 → Glare  Fog Glow  threshold 4.0  smoothness 0.10  strength 0.25  size 0.35 quality High
 → Chromatic Aberration (bundled asset)  Type Scale, Axis Horizontal, Factor 0.06, Samples 3, Fit on
 → Vignette (bundled asset)              Factor 0.75, Feather 0.6, Corner Roundness 1.0, Scale 0.8 x 0.8
 → Film Grain (bundled asset)            Factor 0.6, Preset Super 35 mm, Gauge 16 mm, Style Studio Broadcast,
                                         Animated ON, ISO 400
 → Group Output
```

- **Bundled assets.** The three groups ship with Blender 5.x in `datafiles/assets/nodes/compositing_nodes_essentials.blend`. The kit appends them from there on Mac and Windows. No download, no add-on. BleRobx needs Blender 5.2+ (on an older Blender the kit skips the missing groups and says so).
- **Why two glares.** Bloom (threshold 1) gives every lit window and bulb a soft halo. Fog Glow (threshold 4) only catches the hottest things (bulb, red eye, flash).
- **Grain is animated.** Still grain reads as dirt on the lens.
- **Dead ends** (look-dev report): lens distortion > 0.03, heavy Ghosts/Streaks glare, fixing orange in the grade instead of fixing the light colours.

### 1.3 What the finished frames measure (v12 video, per phase)

| phase (shots) | hue | saturation | luma median | luma 99.5 % | corner ÷ centre |
|---|---|---|---|---|---|
| calm, warm night (1–9) | 27–35° (amber) | 0.27–0.45 | 0.11–0.31 | 0.77–0.93 | 0.24–0.49 |
| lamp events (10–11) | 257° when the lamp is off (blue) | 0.34–0.42 | 0.08–0.20 | up to 0.99 | 0.2–0.56; the lamp death drops frame luma by 0.236 in one frame |
| red flood + dread (13–16) | 358–12° (red) | **0.59–0.81** | 0.075–0.215 | 0.49–0.84 | 0.3–0.45 |
| eye ECU (17) | 15° | 0.56 | 0.09 | 0.84 | 0.31 |
| attack (18–20) | 3–13° | 0.68–0.83 | 0.11–0.27 | 0.64–0.81 | 0.32–0.41 |
| aftermath (21–22) | 19–29° | **0.20–0.35** | **0.08–0.095** | 0.32–0.79 | 0.37–0.45 |
| black holds | — | — | 0.000 | — | — |

Use these as targets when you light a new film: calm is warm and medium-dark; danger is one saturated colour; the aftermath is the darkest and greyest part; only practicals touch white.

### 1.4 Fog and volumes

| volume | size / place | material |
|---|---|---|
| **LampFog** | box 4.6 × 4.6 × 3.25 m under the lamp, centre (2.85, 7.0, 1.78) | Principled Volume, density **0.035**, anisotropy **0.55**, colour 0.9 grey. Makes the visible lamp cone |
| **Haze** | box 8.2 × 100 × 9 m over the street, centre (0, 5, 4.5) | density = MapRange(object Z −0.5→0.5 ⇒ 0.010→0.0025) × Noise(scale 0.6, detail 2) × 1.8 ≈ **0.009 at the ground → 0.002 at 9 m**, anisotropy 0.6, colour (0.86, 0.89, 0.92) |

- **Rule:** haze belongs in light cones and low over the ground. Ground density ≈ 4× the top.
- **Keep volume boxes tight.** Volumes cost by screen area; a camera inside fog pays the most.
- **EEVEE volume settings (v12):** tile 8 px (final), 32 samples, distribution 0.8, start 0.1 m, end 100 m, volumetric shadows OFF, light clamp 0, ray depth 16.
- **EEVEE note:** volumes are single-scatter, and a spot's radius does not soften the cone. Judge fog on real stills, not the viewport.

## 2. EEVEE settings (v12, the look side)

The speed side (preview vs final, times, presets) is in `render_pipeline.md` §2.

| setting | v12 value | why |
|---|---|---|
| engine | EEVEE (Blender 5.2: `BLENDER_EEVEE`) | ~8 s/frame final on an M2 Max vs 45–60 s for Cycles |
| raytracing | ON, method Screen, resolution ½, denoise on, max roughness 0.5, screen-trace quality 0.25, thickness 0.1 | wet-street and window reflections; the eye cornea needs it for refraction |
| fast GI | ON, Global Illumination, quality 0.25, 8 steps, 2 rays, resolution ½, bias 0.05 | bounce light in the street without baking |
| shadows | ON, 1 ray, 6 steps, resolution scale 1.0, pool 512 MB, light threshold 0.01 | |
| clamp | surface indirect 10, direct 0 | stops fireflies from the hot practicals |
| motion blur | ON, shutter 0.5, centre, 1 step, max 32 | hands and the card read as real motion |
| film filter | 1.5 px | |
| bokeh | max size 100 px, threshold 1 | round bokeh on the lamp behind CUs |

## 3. Night street rig (`night_street_rig(hero=...)`)

All positions are relative to the hero's stop mark and his facing. θ = degrees off his facing, + = his right. v12 hero at (2.0, 6.2), facing south.

| light | type / shape | colour | power | where (v12 world → hero-relative) | special |
|---|---|---|---|---|---|
| **World** | background | (0.012, 0.018, 0.035) | strength 1.0 | — | this dark blue IS the night ambient. No HDRI in v12 |
| **MoonLight** | sun, angle 2° | (0.55, 0.68, 1.0) | **0.12** (dread 0.07, black 0) | rot (−58°, 0, 160°): from behind-left, high | cool edge on roofs and the ground |
| **LampCone** (the sodium-style street lamp) | spot 95°, blend 0.6, radius 0.25 | (1.0, 0.8, 0.6) | **2200 W** | (2.85, 7.0, 3.33) → θ −133°, 1.2 m, 3.33 m up: **behind his LEFT shoulder** | the key. A top/back light, so the camera on his right sees modelling plus a rim |
| **LampPoint** | point, radius 0.06 | same | **350 W = 0.159 × cone** | 0.15 m above the cone | lights the lamp head and glass; always follows the cone |
| bulb emission | Principled Emission Strength | (1, 0.8, 0.6) | **40** (follows the lamp: 18 → 2.7 → 0) | material `street_lamp_01_bulb` | the visible filament |
| **HeroRim** | area 0.35 m square | (1.0, 0.87, 0.76) | **45 W** (driver: LampPoint ÷ 350 × 45) | (2.35, 7.55, 2.7) → θ −165°, 1.4 m, z 2.7 | **light-linked to the hero only** (collection `RimRecv`) |
| **FaceFill** | area 0.5 m, parented to the neck | warm (1, 0.85, 0.7) 18 W; **cool (0.55, 0.7, 1.0) 15 W from the red flood on** | 18 / 15 W | neck-local (0.35, −1.2, 0.3) = 1.25 m in front, a little to his left, eye height | moves with his head, so faces never go black |
| **CoolFill** | area 1.5 × 0.25 m | (0.55, 0.68, 1.0) | **0 in calm**, 0 → 22 W over 13 f at the red flood (src 679–692) | (3.6, 3.2, 2.6) → θ −28°, 3.4 m, z 2.6 | **hero only** (RimRecv). Blue shadow side against the red |
| **WinL0–11** | area 1.0 × 1.4 m, facing the street | (1.0, 0.72, 0.45) | **40 W** each | on the facades at z 2.2 / 5.2 | window materials emit strength **7** (`window_warm_*`) |
| W9L (S09 only) | area 1.2 m | (1.0, 0.72, 0.42) | 70 W | only rendered 492–552 | per-shot cheat so the high wide reads the windows |
| **FireLight** | point, radius 0.15 | (1.0, 0.45, 0.15) | **60–95 W**, random every 2 f | barrel (−0.85, 3.15, 1.0) | warm movement in the background |
| SignLight | area 1.4 m | (1.0, 0.15, 0.08) | 180 W | shop sign (−3.95, 1.0, 3.0) | red neon accent, planted before the red flood |
| WallLamp | point, radius 0.06 | (1, 0.8, 0.6) | 160 W | far down the street (−3.5, −10, 2.5) | depth: a second warm pool far away |
| WalkFill | area 1.2 m, parented to the HERO root | (1, 0.86, 0.72) | 60 W, off at src 94 | 1.4 m left-front of him | lifts the hoodie while he walks in |
| LampFog / Haze | volumes | | | see §1.4 | |

**The general recipe for any night set**
- One warm practical as the key, from behind or the side. Never in front of him; the camera side gets a darker, modelled face.
- A cool dim ambient from the world (strength 1, very dark blue), plus a weak cool moon. Warm against cool is the base of every ref frame.
- Hero-only rim and fill through light linking: he separates from the background without lifting the set out of darkness.
- Warm windows at 40 W give depth and "people live here".
- Plant the danger colour early but small (the red neon sign), then flood with it at the reveal.

**Scaling to another set:** keep power per distance². The lamp is 2200 W at about 2 m from his head. The red eye spot is 7695 W at 38.9 m ≈ 5.1 W/m² at the hero, so a red spot 10 m away needs about 510 W.

## 4. Wet night street and textures

### 4.1 The wet asphalt (read from `v12.blend`, material `asphalt_02`)

Poly Haven `asphalt_02` (CC0), 2K maps, on the Ground (10 × 110 m) and both sidewalks.

```
Texture Coordinate (Object) → Mapping scale 0.333 (one tile = 3 m) → asphalt_02 Diffuse (sRGB), Rough, Normal (nor_gl), Displacement (Non-Color)
Texture Coordinate (Object) → Noise 3D fBM  scale 0.35, detail 6, roughness 0.6
   → Color Ramp  black at 0.48, white at 0.56            = PUDDLE MASK (white = puddle)
   → Map Range 0..1 → 1..0                               = 1 on dry asphalt, 0 in a puddle
        × asphalt Rough map → Maximum 0.03 → Principled Roughness   (puddles = mirror 0.03, dry = the map)
        → Normal Map Strength                             (puddles are flat, dry asphalt keeps its bumps)
   Puddle mask → Mix (Multiply) factor: Diffuse × (0.35, 0.35, 0.38) → Base Color   (puddles are darker, a hair blue)
Displacement: height map, scale 0.1, midlevel 0.5, material displacement "Both"
Principled: IOR 1.5, Specular IOR Level 0.5, metallic 0, coat 0
```

- **Why:** the plan's first look pass asked for "puddle shader so the street looks wet". The lamp pool and windows then reflect in the puddles, which sells "night after rain".
- **Rule:** reflections need lamps, windows or neon IN the frame. A wet street with nothing bright to reflect just looks dark.
- Raytracing must be ON in EEVEE (§2), or the puddles show only the world colour.
- Free assets in the set include Poly Haven `asphalt_02` and the street lamps (2K textures). See `CREDITS.md` for the full list and licences.
- The kit has no one-call wet-street helper yet. Build the nodes above by hand, or ask Claude to build them with bpy from this list.

### 4.2 Card and MISSING poster (`generators/build_paper_card.py`, textures from `generators/make_paper_textures.py`)

| part | value | why |
|---|---|---|
| maps | `card_front_color` (sRGB), `card_rough`, `card_normal`, `card_alpha` (Non-Color), back: `card_back_color`, `card_back_rough`, `card_back_normal`; poster: `poster_v3_color/rough/normal/alpha` | real paper detail at insert distance (1.0 m) |
| interpolation | Cubic | no blocky texels in the 50 mm insert |
| paper shader | Specular IOR Level 0.35, Sheen 0.25 (roughness 0.6, tint (1, 0.97, 0.9)), a Translucent BSDF mixed in, the back print showing through mirrored | paper glows when the lamp is behind it (S05) |
| thickness | 2.5 mm (was 4 mm: "reads as a tile"), EEVEE thickness mode SLAB, render method DITHERED | thick card stock, not a plastic tile |
| alpha | cut-out corners and torn poster tabs through a Transparent BSDF | |
| card glow | `card_glow_mask.png` channels: R = eye × 1.00, G = "DON'T LOOK UP" × 0.45, B = border × 0.25; `card_glow_halo.png` × 0.30; × `glowmul` × gain 0.6 → Emission (1.0, 0.045, 0.02) | the red writing wakes up; keys in §6.6 |
| card edge | base (0.50, 0.45, 0.36), roughness 0.92, sheen 0.4 | grimy card core |
| poster face | the poster photo in colour, +22 % brightness, +18 % contrast, light halftone 12 % (was a dark grey square at preview size) | must read at phone size |

### 4.3 The monster eye (`generators/build_monster_eye.py`, textures from `generators/make_eye_textures.py`)

All maps 2048 px. Colour maps sRGB, masks/heights Non-Color.

| part | maps | key values |
|---|---|---|
| sclera | `sclera_color`, `sclera_vein_mask` (bump 0.15, distance 0.002) | roughness 0.35, coat 1.0 (wet tear film), coat roughness 0.04, coat IOR 1.376, subsurface 0.15 radius (1, 0.35, 0.25) scale 0.02, limbal dark ring 55 % |
| iris | `iris_color`, `iris_height` (bump 0.6, distance 0.004), `iris_emit` | albedo × 0.45; ember emission × 8 (start value; tune on stills); `SLIT` value 0.085 and `GLOW` value 1.0 are the animated knobs |
| cornea | — | transmission 1.0, roughness 0.02, IOR 1.376, raytraced refraction ON (scene raytracing must be on) |
| lid skin | `lid_flesh_color`, `lid_flesh_height` (bump 0.5), `socket_crack_emit` | wet margin roughness 0.06, dry 0.6; crack emission (1.0, 0.025, 0) × 2.5 × `CRACK_GLOW` ("> 10 turns white under AgX") |

- The eye is one asset used twice: `EyeMoonInst` in the moon (S16) and `EyeHeroInst` close to the S17 camera, so gaze, lids and slit match in both shots.
- Textures ship in the starter .blend under `//textures/` (135 image paths were made relative when the giveaway file was cleaned). If anything renders pink: File → External Data → Find Missing Files, or keep the `textures` folder next to the .blend.

## 5. Lighting keyed to story beats (v12, source frames)

| beat | shots | what the lights do | frames |
|---|---|---|---|
| arrival, walk | S01–S02 | full night rig. WalkFill 60 W while walking. Fire flickers | 1–94 |
| poster, card falls, catch | S03–S05 | same. FaceFill warm 18 W | 94–326 |
| card insert | S06 | **cheat lights for one shot:** CardKey6 spot 30° warm (1, 0.78, 0.52) 18 W + CardRim6 spot cool (0.62, 0.75, 1.0) 6 W, only 334–362 | 332–364 |
| smirk, high wide | S08–S09 | windows go out one by one, far → near, shrinking gaps (§6.2) | 496–546 |
| lamp flicker | S10 | lamp dip pattern; FaceFill follows | 552–584 |
| lamp death | S11 | 1-frame dip at 601, then the death curve 628–643. Sign, wall lamp, fire, world and rim die with it | 601, 628–643 |
| black | — | black hold 40 f (world 0.08, moon 0) | 648–677 |
| red flood | S13 | red blip pattern from the monster's direction. CoolFill comes in. FaceFill turns cool. Moon 0.07 | 678–744 |
| card glows | S15 | card emission blip then ramp; CardGlowSpill red area 0 → 6 W | 809–840 |
| dread, moon eye rises | S14, S16 | **red heartbeat 6890 ↔ 8905 W, period 36 f** | 745–983 |
| eye ECU | S17 | EyeKey17 (area, cool white) + EyeRim17 (spot, red) 120 → 150 → 240 → 200 W, **only this shot**. Eye material FARLIT = 0 here (ECU-only shading) | 1484–1535 |
| caught, lifted | N18–N19 | EyeRed hit **13,885 W** on the impact cut. LiftBeam red-pink spot 18° from 7 m above: **4500 W hit**, wobbles 2400–2800, ramps to 4000. Yank peak 15,730 W | 1536–1654 |
| swallowed | N20 | EyeRed ramps to 17,851, then a **26,538 W flash at 1734**, decays to 0 by 1761 (27 f) as the eye closes. LiftBeam off at 1735 | 1656–1773 |
| empty street | N21 | the lamp comes back with the recovery flicker; moon 0.12 again | 1776–1791 |
| poster push | N22 | the MISSING poster's eyes glow: PosterRed spot 0 → 350 W (1925–1942), pulse to 525 at 1953, settle 360. Poster eye emission 0 → 6 | 1924–1975 |

**Rules seen in v12 and the refs**
- Key events **5–8 f inside a shot**, never on the cut. In v12: the S11 warning blip is 6 f in, the red flood 7 f in. The S10 drop is only 3 f in, which is too early (the first frames already show a dimmed lamp).
- Faces react **3 f after** the first drop.
- **Light tells you what is off-screen.** The red arrives before we see the monster.
- After a light event, hold 6–13 f of the changed frame before the cut.
- A light that must fade, fades over ~8 f (e.g. LiftBeam 1091–1099 in v10 numbering), never on the cut frame.

## 6. Horror beat recipes (exact numbers; `lighting_kit` helpers)

Multipliers are fractions of the light's normal power, one value per frame, CONSTANT keys.

### 6.1 Lamp flicker and death

```
lamp_dip (S10, start 7 f into the shot):
  0.70 x10 | 0.60 0.40 0.20 0.07 0.0 | 0.0 x7 | 0.07 0.21 0.35 0.49 0.63 | hum 0.60-0.65 to the cut
  (real: 1540 W hold, linear to 0 in 4 f, 8 f dark, linear back to ~1386 W in 4 f, ±5 % hum)
blip (warning, ~27 f before the death): 0.5 for 1 frame
lamp_death (S11, src 628-643):
  0.78 0.88 0.88 0.67 0.10 0.10 0.52 0.27 0.27 0.21 0.11 0.11 0.05 0.02 0.02 0.0
  = on / dim / OFF / on / decay to black in 15 f
lamp_recover (N21): 0 x8 | 1 1 1 | 0 | 1 1 | 0.30 | 1
```

- `flicker("LampCone", 628, "lamp_death", followers={"LampPoint": 0.159, "HeroRim": 0.0205})` reproduces v12 exactly (tested: 0.0 W error against the real LampPoint keys).
- `flicker_emission("street_lamp_01_bulb", "Principled BSDF", 628, "lamp_death")` does the same for the bulb glow.
- The S10 dip left the lamp at ~62 % across the cut while S11 starts at full 2200 W. Use `flicker(..., restore_at=<next shot start>)` so that cheat is on purpose.

### 6.2 Windows going out (S09)

- Off times: 497, 510, 521, 530, 536, 540, 544, 546. **Gaps 13, 11, 9, 6, 4, 4, 2 f.** Far windows first, near ones last.
- Turn off the area light AND the window emission (7 → 0) on the same frame.
- `windows_out([...], 497, 546, ref_point=hero)`. Sound: one breaker clunk per window, each 1 dB louder (sound_design.md).

### 6.3 Blackout

With the lamp death, every other source drops along `sign_die`: 1.0 0.30 0.30 0.60 0.35 0.25 0.25 0.15 0.15 0.10 0.08, starting 2 f after the lamp's first drop.

| source | normal | at the end |
|---|---|---|
| World | strength 1.0 | **0.08** (not 0: keep a hint of shape) |
| SignLight | 180 W | 14.4 W |
| FireLight | ~64 W | 5.1 W |
| WallLamp | 160 W | 0 (at 632) |
| MoonLight | 0.12 | 0 for the black hold |

Then a **black hold of 16–40 f** (v12 used 40 and it was approved; the refs use 16–32). `blackout(630, lights=[...], world_to=0.08)` also stops a noise-driven fire.

### 6.4 Red flood (S13) — from the threat side only

- **Source:** EyeRed spot 25°, blend 0.85, **radius 4 m** (very soft), colour **(1.0, 0.05, 0.03)**, from the monster's direction (1.5, −30, 16), 38.9 m from his eyes.
- **Pattern** (fraction of the settle level 7695 W, frame offset from the start): 0: 0.37 · 2: 0.11 · 5: 0.58 · 8: 0.42 · linear ramp 9→14 to 1.21 · 15: 0.89 · 16: 1.05 · 18: 1.0 · stutter 0.80 then 1.40 every ~8 f (22/24, 30/32, 39/40) · settle 1.0.
- **Companions:** RedCheat (area 3 m, same red, at (−0.6, 2.6, 3.3)) = **0.062 × EyeRed**, wraps the red onto the near walls. CoolFill 0 → 22 W over 13 f. FaceFill turns cool on the first frame. World back to 1.0.
- `red_flood("EyeRed", 686, peak=7695, followers={"RedCheat": 0.062}, cool_fill="CoolFill", face_fill="FaceFill")`.
- **On camera it is a back or side light.** MS-BACK sees his silhouette against it. The hero's camera-side face gets the cool fill. Never red from the front before the attack.

### 6.5 Heartbeat pulse (S14–S16)

- EyeRed **6890 ↔ 8905 W (mean 7898 ± 13 %), period 36 f**, smooth (BEZIER). Peaks at 780, 816, 888, 924, 960. RedCheat follows at 0.062.
- `pulse("EyeRed", 780, 983, period=36, low=6890, high=8905)` reproduces the v12 peaks exactly. `shape="lubdub"` gives a two-bump heartbeat for close-ups.
- 36 f = 40 bpm: slow dread. Use 24 f (60 bpm) for panic.

### 6.6 Eye glow, card glow, poster glow (material values)

| thing | node / value | keys |
|---|---|---|
| card glow (S15) | `card` material, `glowmul` input 1 | 0 → **3 for 1 f** (810) → 0 → 2 (814) → linear to **10** (820). CardGlowSpill area light 0 → 6 W |
| moon eye iris | `EYE_Iris` Value GLOW | 0.8 → 1.0 → **1.8** at lock-on (1516) → 1.6 → **3.2** at the grab (1529) |
| pupil slit | Value SLIT | 0.10 → 0.065 → 0.022 → 0.018 (narrows as it locks on) |
| lid cracks | `EYE_LidSkin` CRACK_GLOW | 0.6 → 1.4 → 2.0 → **3.5** at the grab |
| poster eyes (N22) | `PosterHero_mat` eyeglow | 0 → 6 at 1924 (+ PosterRed spot 0 → 350 W) |

Use `key_socket(material, node, keys)` or `glow_up(...)`. Rule: blip first (1 f), a short rest, then the real ramp. It reads as "something woke up", not as a fade. An unwanted on-off-on in 2 f (v10 card glow 571–573) reads as a glitch: delete the middle keys.

### 6.7 Hit flash and swallow flash

- **Impact cut:** EyeRed 13,885 W on the first frame of the shot, then about 8,700 W within 9 f.
- **Swallow:** 26,538 W for 1 frame (1734), then an ease-out to 0 over 27 f. `flash("EyeRed", 1734, 26538, 0, decay=27)`.
- Pair every flash with the camera jolt (camera.md §4.3). Refs: a hit = a 1-frame white flash.

## 7. Other recipes (starting values, not measured in v12 — tune with stills)

| scene | recipe | ref |
|---|---|---|
| **interior night, warm (bar, study)** | amber tungsten practicals (point/area (1, 0.7, 0.4), 30–150 W, visible bulbs emission 20–40); dark world (0.01); one cool source (monitor/window (0.6, 0.8, 1.0)); haze low (0.01–0.02) | Liar's Bar, Fugitive study |
| **interior day (dorm, office)** | world (0.25, 0.35, 0.40) at 0.5–1; sun through the window 2–4 (warm 1, 0.9, 0.75) for one hard patch; rows of area "tube" lights 50–150 W cool white (0.85, 0.95, 1.0); one warm contrast thing | Ink Game dorm: lights snap on in 1 frame as the wake-up beat |
| **day exterior** | sun 3–5, angle 0.5–1°, warm (1, 0.95, 0.85); Sky Texture or blue world 0.8–1.0; exposure −0.5 to 0 with AgX; vignette and grain as usual | Ink Game Red Light field |
| **"island of light" arena** | one hard warm top spot (30–45°) on the play area; world 0.005; small orange wall lamps 20–40 W for depth | Ink Game tower room |
| **chase at night** | moving light passes over a static subject; red/blue strobes every 1–6 f; headlights in fog white out the frame as a transition | Fugitive |

**Location colour plan.** Each location gets one saturated hero colour against near-black or teal, warm vs cool in every frame. The grade can shift with the act (warm amber → cold teal → blue).

## 8. Lighting continuity problems found in v12 (fix them in new films)

1. **The fire freezes.** FireLight keys stop at src ~390; from S08 on it is a constant 63.6 W. Fix: `fire_flicker()` (noise never runs out).
2. **The sign comes back.** SignLight dies with the lamp (180 → 14.4 W) but is back at 180 W from S13. Fix: once a light dies, it stays dead until the story turns it on.
3. **The lamp insert is on the wrong side.** S10 is shot from his left (camera.md §6).
4. **Per-shot cheat lights:** name them by shot and key `hide_render` on/off 1–2 f outside the shot. v12 does this right.
5. **FaceFill is parented to the neck,** so a flying hero still has a face light. Fine for horror; check it for realism.
6. **The S10 dip leaves the lamp at ~62 %** until the cut. Use `restore_at`.
7. **FARLIT** on the moon material must go back to 1 when the moon is a far object again (v10 fix: 1049).

## 9. Kit quick reference (`lighting_kit.py`)

```python
import lighting_kit as lk
lk.setup_look()                                   # AgX + MHC + curve + bloom/fog glow/CA/vignette/grain
lk.setup_render("preview")                        # draft | preview | final ; engine="CYCLES" ok
rig = lk.night_street_rig(hero="HERO", hero_collection="RimRecv",
                          windows=[(-3.92, 4.0, 2.2), (3.92, 24.0, 5.2)])
lk.fire_flicker("FireLight")
lk.windows_out(["WinL4", "WinL11", "WinL10", "WinL3"], 497, 546, ref_point=(2, 6.2, 0))
lk.flicker("LampCone", 552, "lamp_dip", followers={"LampPoint": 0.159}, restore_at=595)
lk.flicker("LampCone", 601, "blip", followers={"LampPoint": 0.159})
lk.flicker("LampCone", 628, "lamp_death", followers={"LampPoint": 0.159, "HeroRim": 0.0205})
lk.blackout(630, lights=["SignLight", "WallLamp", "FireLight"], world_to=0.08)
lk.red_flood("EyeRed", 686, peak=7695, followers={"RedCheat": 0.062}, cool_fill="CoolFill", face_fill="FaceFill")
lk.pulse("EyeRed", 780, 983, period=36, low=6890, high=8905, followers={"RedCheat": 0.062})
lk.flash("EyeRed", 1734, 26538, 0, decay=27)
lk.flicker("LampCone", 1776, "lamp_recover", base=2200)
lk.report(620, 650)                               # print energies per frame to check
```

- **Command line** (Mac Terminal or Windows PowerShell, `blender` = the path to your Blender): `blender -b ep.blend -P tools/blerobx_tools/lighting_kit.py -- look --save`. Other commands: `render final`, `street --hero HERO`, `flicker LampCone 628 lamp_death --followers LampPoint:0.159`, `pulse EyeRed 780 983 --period 36`, `report 620 650`. Nothing is saved without `--save`.
- **Tested headless with bpy 5.2.2** (34/34 checks): the rig, light linking, the full compositor chain, colour management, every beat helper, a WORKBENCH render through the compositor, and an exact match to the v12 lamp death, lamp dip and heartbeat keys. EEVEE itself could not run in the test machine, so check the look on real stills.
