# Sound design — the BleRobx method (free, mixed inside Blender)

<!-- Sources: the Toy Town v12 final sound pass v4 ("Netflix level"): its 234-cue plan (examples/sound_plan_v4_example.py),
     its mixer, file analysis, vision event maps and pick lists (working files, not shipped); the older v12 recipe
     from BleRobx v1; AI breakdowns of reference videos.
     Every tool in tools/sound/ was tested end to end by tools/sound/selftest.py (30/30 checks). -->

## 0. Bottom line

1. **Measure the picture first.** Most "known" times were wrong by 0.2–0.8 s in our film. A sound on the
   wrong frame is worse than no sound.
2. **Every moment gets layers.** sub (weight) + body (the hit) + detail (what it is made of) + air (space, tail).
   Every visible step, hand move, cut and light change gets its own sound. A quiet bed is always under the picture.
3. **Place each clip by its real transient**, not by the start of the file: onset for small foley, PEAK for big
   hits, END for reverse swells and inhales.
4. **Plan one dead silence** (about 0.5–1 s, digital zero) right before the jump scare. Nowhere else.
5. **Check with numbers**: section loudness, the silence, and a ≥ 3 dB hit within 0–60 ms of every event.
6. **Everything here is free.** Free sounds (CC0 / Pixabay / Sonniss) + Blender. Paid tools are an optional
   upgrade (§4).

The whole kit is in `tools/sound/`. Test it once on your computer: `python3 tools/sound/selftest.py`
(Windows: `py tools\sound\selftest.py`). It makes a test video and test sounds and runs every step.

---

## 1. What you need

| | needed for | free? |
|---|---|---|
| **Blender 5.2 or newer** (the same Blender as the rest of BleRobx) | building and mixing the sound (`plan_to_blender.py`), `analyze_sounds.py`, `check_sync.py` | yes |
| **ffmpeg** | `measure_picture.py` (reading the video frames), the optional `mixer.py` path, the optional AI review | yes. Mac: `brew install ffmpeg` · Windows: `winget install Gyan.FFmpeg` · Linux: `sudo apt install ffmpeg` |
| Python 3.8+ with numpy | running the tools outside Blender | yes (Blender has its own Python with numpy) |
| a free account on Freesound | downloading CC0 sounds | yes |

The tools find ffmpeg by themselves (PATH, Homebrew, winget, Chocolatey, Scoop, `C:\ffmpeg\bin`).
If yours is somewhere else, set the environment variable `FFMPEG` to its full path.

**Two ways to mix — same plan file, same result (within about 1 dB):**
- **Blender path (main):** `plan_to_blender.py` puts every sound on Blender's timeline. You can see, play, drag
  and change each one. No ffmpeg needed for the mix.
- **ffmpeg path (advanced):** `mixer.py` mixes in one command and copies the picture without re-encoding it.

---

## 2. The method, step by step

```
final.mp4 ──► 1 measure_picture ──► 2 event map (you or a vision AI) ──► 3 pick sounds per role & layer
          ──► 4 download + analyze_sounds ──► 5 write plan.py ──► 6 plan_to_blender (or mixer)
          ──► 7 check_sync ──► fix ──► 8 (optional) AI listen review ──► final
```

Do it on the **locked cut**: the approved rough is fine, because the final has the same frames (SKILL.md step 12).
If the edit changes, measure again. Event frames here are **video frames** (from 0); Blender tools need real frames,
so convert with `tools/blerobx_tools/edit_map.py` when you go back to the scene.

### Step 1 — Measure the picture

```
python3 tools/sound/measure_picture.py final.mp4 --every 4 --dense 33-47
```
(Windows: `py tools\sound\measure_picture.py final.mp4 ...`)

It reads every frame and writes to `final_picture/`:
- `picture.json` — one row per frame: brightness (luma), redness, change from the last frame (diff), and how
  alike the picture is to the last frame (corr). Plus the **cuts**, **blacks** and **shots** it found.
- `events_auto.json` — the event map started for you: every cut, black, light up/down, red up/down, motion peak.
- `sheets/all_000.jpg …` — contact sheets with **frame number and time printed on every tile**, one tile every
  4 frames. Cut frames have a yellow frame. `sheets/dense_33-47_000.jpg` — every 2 frames for fast action parts.
- `ANNOTATE_PROMPT.txt` — the exact instructions for a vision AI (or for you).

Use `--dense` on every part with fast action (grab, struggle, slam): every 2 frames there, every 4 elsewhere.

### Step 2 — Make the event map

Give the sheets + `ANNOTATE_PROMPT.txt` + `events_auto.json` to Claude (or any vision model), one time range per
request (about 15–20 s each), or go through the sheets yourself. The result is a list like this
(same format as `events_auto.json`; save it as `events.json`):

```json
{"events": [
  {"frame": 20, "t": 0.833, "what": "FOOTSTEP 2: L foot plants", "sound_type": "contact", "distance": "close", "confidence": "high"},
  {"frame": 870, "t": 36.25, "what": "GRAB: cut + flash, body jolts back", "sound_type": "hit", "distance": "close", "confidence": "high"}
], "notes": ["step at 0.58 s is the foot apex; contact is frame 20"]}
```

`sound_type`: contact · hit · motion · light · camera · cut · ambience_change.
Rules that saved us (each one was a real mistake in Toy Town):

| what we thought | what the frames showed | lesson |
|---|---|---|
| steps at 0.0, 0.58, 1.21 s | contacts at frames 5, 20, 35 (0.208, 0.833, 1.458 s) | 0.58 was the foot **apex**. Put a step on the FIRST frame the sole is flat. We were 0.25 s early. |
| "1.63 is a step" | 1.625 s is a **cut** | check every listed time against the sheet |
| red flood at 23.04 s | 23.04 is a cut to a cold blue shot; first red flash 23.333, red is **full** at 23.875 | hit the flood when it is full, flash sounds on the flashes. 0.8 s off. |
| eye rises 29.2–34 s | eye peeks over the roof at 30.04, rises fast to 30.6, stops 32.3 | the movement sound follows the fast part |
| one "eaten + slam" moment | boy vanishes into the pupil 44.333, lid slams 45.042 | two events 0.7 s apart = two sounds |
| sting on the poster glow | glow peaks later than the first frame of glow | big sound on the PEAK of a light change |
| nothing grabs him at 36.25 | nothing visible: it is a cut + flash + jolt | sell an invisible force with sub + air + jolt, not a "claw" sound |
| card lands on the ground | the card leaves the frame; no landing is shown | no sound for things not on screen |

Only list what you can see. No sound for things that are not on screen. No silence where something big happens.

### Step 3 — Pick sounds by ROLE and LAYER for each moment

For every event decide the layers. Small moments need 1–2, big moments need all 4:

| layer | what it does | typical filter / level in the plan |
|---|---|---|
| **sub** | weight you feel (boom, sub drop, thunder) | `lp=60..140`, `pitch=-3..-5`, −1 … −8 dB |
| **body** | the main sound you hear (impact, slam, step, switch) | 0 … −5 dB on hits, −3 … −10 on foley |
| **detail** | what it is made of (wet flesh, hard plastic, paper, metal, cloth) | −4 … −14 dB, often pitched down for "big" |
| **air** | space and tail (reverse swell before, whoosh, ring, room) | −10 … −24 dB, `align='end'` for swells |

And the beds that run under everything: **ambience** (room tone, rain, empty street — never digital silence),
**music** (soft at the start, gone before the danger, a short return at the end), **drone** in the build.

How our big moments were built (Toy Town v4):
- **Jump scare (34.125):** sub boom + designed jump-scare stinger + string stab + monster shriek + metal screech,
  all `post=1, pre=0.02`, right after a 0.83 s dead silence. A 0.2 s reverse breath ends on the cut.
- **Grab (36.25):** designed hit (peak on the frame) + wet flesh hit + low rumble + deep plastic stress + cloth
  jerk; the boy's scream starts 3 frames later (frame 873) when his mouth opens.
- **Eyelid slam (45.042):** reverse whoosh ending on the frame, huge boom (peak), wet flesh (onset),
  dungeon-door bang (peak), sub boom, sub drop when the red drains, then a quiet ring.
- **Small foley everywhere:** every step = hard step (body) + small pitched-down step (detail) + puddle splash
  (detail); every head turn = plastic creak; every arm swing = jacket rustle; every window = a far switch clunk
  with echo, each one louder and closer.

**Real recorded screams beat AI screams.** Use a real recording (or record yourself) for any human voice.

### Step 4 — Find free sounds (search words that work)

Our first pick lists were made on Epidemic Sound. Here are the same roles as search words for free sites.
On **Freesound** turn on the licence filter **"Creative Commons 0"** before you search.

| role / moment | Freesound + Pixabay search words | what worked best (Epidemic title, to know what to look for) |
|---|---|---|
| wet footsteps (body) | `footsteps asphalt`, `footsteps concrete shoes`, `single footstep` | "Footsteps, Human, Shoes, Asphalt Walk" — cut single steps, pitch up 3–5 st for a small toy |
| wet layer (detail) | `footstep puddle`, `splash step`, `wet footsteps` | "Footsteps, Layer, Water Puddles, Walk, Close" (and a "Distant" twin for far steps) |
| stop / scuff | `shoe scuff`, `footstep stop concrete` | "Footsteps, Concrete, Shoes, Scuff, Full Stop" |
| cloth on arm moves | `jacket rustle`, `cloth movement`, `clothes swish` | "Cloth, Movement, Jacket, Polyester" |
| plastic toy joints | `plastic creak`, `plastic squeak`, `plastic bend stress` | "Plastic, Friction, Creak, Bend, Stress" |
| paper card falling | `paper flutter`, `card flutter`, `photo flutter` | "Paper, Flutter, Photograph, Wobble" |
| card catch / handling | `card snap`, `paper grab`, `ticket handling` | "Card, Catch With Hand", "Cinema Ticket, Handling" |
| windows going dark | `light switch reverb`, `breaker switch`, `big switch echo` | "Light Switch, Large, Empty Warehouse, Reverberant" |
| street lamp | `fluorescent hum`, `electrical hum`, `neon flicker`, `spark` | "Street Buzz Tone", "Flickering Neon Light" |
| lamp dies | `power down`, `electric zap`, `fuse blow`, `bulb pop` | "Zap, Spark, Faulty Wire, Power Out" |
| lamp comes back | `fluorescent light on`, `light flicker on` | "Fluorescent Light, Power Up" |
| night ambience | `night city ambience`, `rain alley`, `empty street night`, `room tone` | "City Rain, Soft, Residential, Night"; "Empty Street Tone, Very Distant Traffic" |
| drips (detail) | `gutter drip`, `water drip metal` | "Drop In Metal Gutter, After Rain" |
| dread drone | `dark drone`, `horror drone`, `sub drone`, `low rumble` | "Designed, Drone, Dark, Sub Bass, Sustain, Creepy" |
| black screen | `low breath`, `heartbeat muffled`, `pressure drone` | "Drone, Big Deep Low Breath"; "Heartbeat, Muffled" |
| heartbeat | `heartbeat slow`, `heartbeat cinematic` | "Heartbeat, Cinematic, 54 BPM" |
| huge thing moving | `huge creak`, `wood stress low`, `ship creak` | "Massive, Heavy Creaks, Rumbling Bass" |
| wet eye / flesh | `squelch`, `flesh impact`, `slime`, `gore squish` | "Impact, Flesh, Heavy, Loose, Wet" |
| jump scare body | `horror stinger`, `jump scare`, `cinematic impact horror` | "Designed, Stinger, Jump Scare, Horror, Cinematic" |
| string stab (detail) | `violin scrape`, `string stab horror`, `string scare` | "String Scare, Impact, Jumpscare" |
| monster voice | `monster roar`, `creature screech`, `distorted scream` | "Distorted Scream Bend" |
| sub boom | `sub boom`, `cinematic boom`, `bass drop`, `trailer hit` | "Boom, Impact, Dark, Cinematic, Ultra Deep"; "Bass Dive, 45Hz" |
| slam (body) | `door slam reverb`, `dungeon door`, `metal impact huge` | "Doors, Dungeon, Bang, Huge, Long Reverb" |
| whoosh up / yank | `whoosh dark`, `whoosh up`, `swoosh deep` | "Designed, Whoosh, Dark, Whoosh Up" |
| reverse swell (air) | `reverse cymbal`, `reverse swell`, `riser` (then use `rev=1`) | "Riser, Cinematic Crescendo, Reversed" |
| inhale / pull | `monster breath`, `creature breathing`, `air suck` | "Creatures, Monster, Breath, Deep" |
| storm / wind build | `wind howl`, `storm wind`, `tornado` | "Wind, Designed, Eye Of The Storm" |
| tension riser | `horror riser strings`, `string riser`, `tension build` | "Riser, Orchestral, Eerie, Strings Pitch Bend Up" |
| giant gulp | `swallow`, `gulp` (pitch down 10–12 st) | "Drinking, Swallow, Wet, Close Up" |
| tinnitus (air) | `tinnitus`, `ear ringing` | "Ringing In Ears, Tinnitus" |
| whispers | `whispers`, `ghost whispers` (check no words are clear) | "Ghostly Whispers" |
| music box / dread score | Pixabay music: `music box horror`, `creepy lullaby`, `dark ambient` | (we used Epidemic tracks; see §4) |

**Look for:** designed / cinematic / trailer sounds, deep, dissonant, real recorded. **Avoid:** cartoon, comedy,
game UI, sci-fi lasers, "cute". Get 3–5 candidates per slot, then pick by ear and by the analysis.
**Sonniss GDC bundles** (free, several GB each year) are folders of pro libraries: search the file names for
`impact`, `whoosh`, `footstep`, `boom`, `creature`, `drone`.

### Step 5 — Download and analyse

Put all files in one folder with **short names** (`step.wav`, `slam.wav`, `rain.wav`): the plan uses the names.
Then:

```
python3 tools/sound/analyze_sounds.py sounds/
```
or, with no ffmpeg, inside Blender:
`blender -b --python tools/sound/analyze_sounds.py -- sounds/`

It prints a table and writes `sounds/_analysis.json`. For each file:

| field | meaning | how you use it |
|---|---|---|
| `onset` | first rise to 30 % of the max (s) | small foley: `align='onset'` puts this point on the frame |
| `peak` | loudest 10 ms (s) | big hits: `align='peak'` puts this on the frame |
| `end` | last moment above −40 dB under the peak | tail length; with `align='end'` the clip ends on the frame |
| `tr` | list of all transients (sudden rises > 9 dB) | a file with many steps: pick one, use `ss = tr[i] - 0.01` |
| `prof05` | dB every 0.5 s | find the loud or quiet part of a long bed or drone |
| `low120` | energy share below 120 Hz | > 0.4 = a sub layer, < 0.05 = a detail/air layer |

### Step 6 — Write the plan

Copy `tools/sound/plan_template.py` to your project as `plan.py`. It is commented line by line and already
has the 4-layer scare and slam, the silence gate, beds, music and foley. Change the times and the names.

```python
a('slam', fr(1081), ss=0, dur=6.0, norm='peak', db=0, align='peak', fout=3.0, pre=0.05, post=1, layer='hits')
GATES = [(fr(796), 34.0)]          # the planned silence, in seconds
```

| field | meaning |
|---|---|
| `f` | sound name in your sounds folder (extension optional) |
| `at` | time in the video (s) where the align point lands. Use `fr(frame)` with the frame from the event map. |
| `ss`, `dur` | start inside the file and how much to use (s) |
| `norm` | `'peak'` (default: clip peak → −1 dBFS) for hits/foley, `'rms'` (→ −20 dBFS RMS) for beds |
| `db` | level after norm |
| `align` | `'start'`, `'onset'`, `'peak'`, `'end'` |
| `pitch` | semitones (tape style: lower = slower and bigger) |
| `lp`, `hp` | low-pass / high-pass in Hz (far = `lp` 1500–4000; sub layers `lp` 60–140) |
| `fin`, `fout` | fade in / out (s) |
| `rev` | 1 = reversed (reverse swells into a hit) |
| `echo` | 1 = small echo (far, outdoor) |
| `pre` | max lead-in (s) before `at`; 0.02–0.05 on hits right after the silence |
| `post` | 1 = added after the silence gate is cut (hits at the end of the silence) |
| `pan` | −1 left … 1 right (optional) |
| `layer` | Blender channel group: `ambience`, `music`, `foley`, `hits`, `voice` (guessed if missing) |

**Placement rules:**
- Small foley (steps, clicks, paper, creaks): `align='onset'` on the contact frame.
- Big impacts (scare, grab, slam, booms): `align='peak'` on the frame. Sub layers can use `onset`.
- Reverse swells, inhales, risers, "sucked in" sounds: `align='end'` so they **end** on the hit.
- A hit lands on its frame or up to 2 frames after. **Never early.**
- Beds and drones cross the cuts; hits do not. A bed may start ~12 frames before a cut from black (J-cut),
  a tail may ring 4–6 frames past a cut (L-cut).
- Faster picture = faster sounds: 8 windows going dark faster and faster = 8 clunks, each 1 dB louder.
- Far = quieter, duller (`lp`), more echo. Close = dry and detailed.

**The silence gate:** put `GATES = [(start, end)]` from about 1 s before the scare to just before it
(Toy Town: 33.167–34.0 s for a scare at 34.125). Every normal cue is cut to digital zero there (30 ms fades).
Cues with `post=1` are added after, so a reverse breath can grow out of the silence into the hit.

### Step 7 — Build and mix in Blender (main path)

```
blender -b --python tools/sound/plan_to_blender.py -- --plan plan.py --sounds sounds/ --video final.mp4 --out sound_out/ --save sound_mix.blend --render final_sound.mp4
```
- Mac: `blender` is `/Applications/Blender.app/Contents/MacOS/Blender`
- Windows: `"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"`
- Or open `plan_to_blender.py` in Blender's **Text Editor**, fill in the SETTINGS block at the top, press **Run Script**.
- Or from Claude with BlenderMCP: `import sys; sys.path.insert(0, r"<skill>/tools/sound"); import plan_to_blender as p2b; p2b.run(plan=..., sounds=..., video=..., out=...)`

What you get:
- A new scene **"BleRobx Sound"**: the picture on channel 1, then channels named **AMBIENCE 1.., MUSIC 1..,
  FOLEY 1.., HITS 1.., VOICE 1** with one coloured strip per cue (waveforms shown), a muted grey
  **SILENCE GATE** strip and **GATE IN / GATE OUT** markers, and a muted **MASTER** strip.
- `sound_out/baked/` — each cue as its own WAV, already cut, filtered, pitched, reversed and aligned to the sample.
- `sound_out/mixdown_raw.wav` (Blender's mixdown) and `sound_out/mix_master.wav` (**−18 LUFS, true peak ≤ −1 dBTP**).
- `--render final_sound.mp4`: Blender renders picture + mastered sound (H.264 + AAC 256k).
  `--mux final_sound.mp4` instead copies the picture without re-encoding (needs ffmpeg).

Volume = the strip's **Volume** (from `db`). Fades of 2 frames or more are **volume keyframes** you can move.
To change a sound: drag the strip or change its volume, then press **Render → Render Audio** (Mixdown) — or
change the plan and run the script again (it makes a fresh scene each time).

Limits of the Blender path: ffmpeg-only filters in `af` (vibrato, bit-crusher) are skipped with a warning
(`aecho` works). Keyframed fades change once per frame. Blender 5.x writes the mixdown in a background thread;
the script waits for it.

**ffmpeg path (optional, advanced):** one command, same plan:
```
python3 tools/sound/mixer.py --sounds sounds/ --plan plan.py --video-in final.mp4 --video-out final_sound.mp4
python3 tools/sound/mixer.py --sounds sounds/ --plan plan.py --video-in final.mp4 --check     (check the plan only)
```
Sum → limiter (−1 dBFS) → EBU R128 → gain to `--lufs` (default −18) → limiter (−1.5 dBFS) → 24-bit WAV →
mux with the video stream **copied** (`-c:v copy`) and cut to the exact video length (`-t`, never `-shortest`).
It supports every `af` filter.

### Step 8 — Check with numbers

```
python3 tools/sound/check_sync.py sound_out/mix_master.wav events.json --plan plan.py \
   --sections "calm:0-15,build:23.9-33.1,scare:34.13-35.6,slam:45.04-46.5" --allow 56.3-59.4
```
(or inside Blender: `blender -b --python tools/sound/check_sync.py -- ...`)

1. **Loudness:** integrated LUFS, LRA, true peak.
2. **Sections:** RMS of each section against the targets (name a section `calm…`, `build…`, `scare…`, `slam…`).
3. **Silence:** every digital silence over 40 ms. The gate must be 100 % silent; any other silence is
   `UNPLANNED` (use `--allow` for an end card).
4. **Events:** every `contact` and `hit` must have a **≥ 3 dB rise within 0–60 ms**. Otherwise it says WEAK,
   MISSING, or EARLY/LATE with the offset in ms and frames. (`--types all` checks every event.)

**Level targets** (what the approved Toy Town mix measured):

| what | target |
|---|---|
| master | **−18 LUFS** integrated, true peak **≤ −1 dBTP** |
| calm parts (walk, street, aftermath) | **−28 … −32 dB RMS** |
| red build / tension | about **−17 dB RMS** (−15 … −19) |
| jump scare, slam (first 1–1.5 s) | about **−9 dB RMS** (−7 … −11) |
| planned silence | digital zero |
| everywhere else | never digital silence: a bed is always there |

Cue levels that gave these (plan `db` after `norm`): main hits 0 … −5 · sub layers −1 … −8 · foley −10 … −25 ·
beds (`norm='rms'`) −13 … −31 · drones −9 … −19 · whispers/far details −22 … −30.
If `mixer.py` says "the loudest hit is pushed more than 6 dB into the limiter", turn the hits down a little.

Fix, re-run the mix, re-check. Then listen once on headphones and once on a phone speaker.

### Step 9 — AI listen review (optional)

`gemini_review.py` sends a small 360p copy to Google Gemini, which can watch AND listen, and asks the
review prompt (scores, sync problems, cheap sounds, section ratings, top 5 fixes).

```
export GEMINI_API_KEY="your key"            (Windows: set GEMINI_API_KEY=your key)
python3 tools/sound/gemini_review.py final_sound.mp4 --notes "deep scary horror, no voices"
python3 tools/sound/gemini_review.py reference.mp4 --mode breakdown     (learn from a reference video)
```
- The key comes **only** from the `GEMINI_API_KEY` environment variable. It is never printed or saved.
  Never put it in a file you share.
- The Gemini API has a free tier: a Google account and a key from Google AI Studio (aistudio.google.com).
  Google says paid-tier prompts are not used to improve its products; assume free-tier ones can be.
  Do not send material you are not allowed to share (for example licensed music).
- **Verify every claim.** In our tests Gemini heard sounds that were not in the mix and described things that
  were not on screen; its times are seconds, not frames. Check each point against the sheets and `check_sync.py`
  before changing anything. Two or three rounds at most.

---

## 3. Licences — read before you publish

| source | can I use it in a monetised YouTube video? | credit? | can I share the files? |
|---|---|---|---|
| **Freesound — CC0** | yes | not required | yes (public domain), but you may not claim you made it |
| Freesound — CC BY | yes | **required** (sound name, author, licence, link) — put it in the description | yes, with credit |
| Freesound — CC BY-NC | **no** (no money may be made) | — | — |
| **Pixabay** sound effects / music | yes | not required | **no**: not on their own ("standalone"); only inside your video |
| **Kenney** audio | yes (CC0) | not required (do not use their logo) | yes |
| **OpenGameArt** | CC0: yes, no credit. CC-BY / OGA-BY: yes, with credit. CC-BY-SA / GPL: read the licence first | depends | depends |
| **Sonniss GDC bundles** | yes, royalty-free | not required | **no**: you may not share or sell the raw files; read the licence PDF in the download |
| BBC Sound Effects archive | **no** for a money-making channel (free licence is personal/educational) | — | — |

- **Never put downloaded sounds in a repo or pack you give away.** Share your plan file and the search words
  instead. This kit ships **no** sound files.
- Keep a list of every file you used and where it came from (a text file next to your sounds).
- Sites can change their terms. Check the licence on the page of each sound when you download it.

---

## 4. Optional upgrade: Epidemic Sound, ElevenLabs, Gemini

Our final Toy Town mix used paid tools. You do not need them; this is how we used them.

**Epidemic Sound (subscription).**
- Licence: the **subscriber's** channel must be connected to their Epidemic account for the video to be cleared.
  Never redistribute Epidemic files (not in a repo, not in a pack, not to a friend).
- Search the SFX library with the "what worked best" titles in §2 Step 4; ask for 5+ candidates per slot.
  Epidemic tags are only category names, so search by words in the title.
- **Download tip:** the download links are signed URLs that **expire in minutes** and only work from the
  subscriber's own computer. Request a few links, download them right away (small batches of ~8), then the next.
  An AI agent in the cloud can search and return IDs, but the download must run on your machine.
- Music: pick by stems (MELODY / INSTRUMENTS / BASS / DRUMS). Drop the drums for dread; cut music hard into
  the silence gate; never fade music politely under a big hit.

**ElevenLabs (your own account, sound effects + one human scream).**
- One action per prompt; name the material; say the length; say how it ends; say what you don't want.
  Examples that worked: *"Single crisp footstep, hard plastic toy shoe stepping on wet asphalt, close and sharp,
  short, dry, no reverb"* · *"Deep cinematic sub-bass boom impact, horror trailer hit, huge low end, long dark
  tail, 4 seconds"* · *"Slow horror tension riser, dissonant strings and deep rumble building louder for 6 seconds,
  then cuts off abruptly"* · *"Giant eyelid slamming shut, massive deep fleshy thud with huge sub-bass boom,
  then dead silence, 3 seconds"*.
- Beds: say "seamless loop" and "no voices, no music". Foley: "close, dry, no reverb".
- Never ask it for words. For a scream or gasp, a real recording sounds better than AI.
- The sounds belong to your account and plan; do not share the raw files.

**Gemini** — see Step 9.

---

## 5. Don'ts (each one cost us a version)

- Don't place sounds by the times in a script or brief. Measure the frames.
- Don't put a step on the foot lift or the top of the swing. Put it on the contact.
- Don't make a "many quiet effects" mix: every big moment needs a loud, layered hit.
- Don't use one stock hit for everything. Layer sub + body + detail + air, and vary repeats (level, pitch).
- Don't drop to digital silence except the one planned gate. Black screens get a low bed, breath or heartbeat.
- Don't stack two loud hits within 2 s unless the picture has two hits.
- No narrator, no cartoon or game sounds, no "cute" music box over the danger.
- Don't copy hot masters (−7 to −12 LUFS); YouTube turns them down and the scare loses its punch. −18 LUFS
  keeps the contrast.
- Don't trust an AI review or your memory over the frames and the numbers.
- Don't share sound files you downloaded or generated.

## 6. Checklist before the final render

- [ ] `measure_picture.py` run on the FINAL cut; event map checked against the sheets.
- [ ] Every contact, hit, cut and light change has its sound; nothing sounds that is not on screen.
- [ ] Big moments have sub + body + detail + air on the same frame.
- [ ] Risers / reverse swells / inhales END on their hit.
- [ ] One planned silence before the scare; `check_sync.py` says the gate PASSES and no UNPLANNED silence.
- [ ] Every event OK (≥ 3 dB within 0–60 ms), or you know why not.
- [ ] Sections: calm −28…−32, build ≈ −17, scare/slam ≈ −9 dB RMS; master −18 LUFS, ≤ −1 dBTP.
- [ ] Audio length = video length (the tools cut to the exact frame count).
- [ ] Licences listed; CC BY credits in the description; no sound files shared.
- [ ] Listened on headphones and a phone speaker.

## 7. Tool list (`tools/sound/`)

| file | what it does |
|---|---|
| `measure_picture.py` | video → per-frame luma/redness/diff/corr, cuts, blacks, auto events, labeled contact sheets |
| `analyze_sounds.py` | folder of sounds → onset, peak, end, transients, 0.5 s loudness, low-end share |
| `plan_template.py` | commented cue plan with the 4 layers, beds, music, silence gate |
| `plan_to_blender.py` | plan → Blender timeline strips per layer → mixdown → −18 LUFS master → optional render |
| `mixer.py` | plan → ffmpeg mix → −18 LUFS master → mux with the picture copied |
| `check_sync.py` | mix + events → loudness, section table, silence check, weak/missing/early/late events |
| `gemini_review.py` | optional AI listen review (key from `GEMINI_API_KEY` only) |
| `selftest.py` | tests everything on made-up data |
| `_soundkit.py` | shared helpers (find ffmpeg, read audio with ffmpeg or Blender, EBU R128 loudness, limiter, WAV writer) |
