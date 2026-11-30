# Story template — BleRobx (Toy Town horror = the tested example)

<!-- Sources: the v12 edit (examples/edit_v12.json + the video itself) and the team's notes on story, script and ending
     patterns in the reference films (not shipped). Other genres: workflow.md §2b-2e. -->

## Bottom line

Every BleRobx story is one simple rule or want, shown on a prop, that the hero breaks or chases, told with pictures and almost no words.
The horror spine below is the only one the creator has approved on screen (v12). For thriller, drama, action and comedy beat sheets, see `workflow.md` §2.

A Toy Town episode is one simple rule ("DON'T LOOK UP") that the hero laughs off and then breaks. It has ten beats:

**calm walk → clue (poster) → warning card → lights die → black → red flood → he looks up → the monster →
capture → aftermath poster → "To be continued..."**

Keep it to one location, one hero, one monster and one prop that carries the rule. Tell it with pictures.
Use almost no words.

## The 10 beats (v12 timing; total 59.3 s at 24 fps)

| # | beat | v12 shots | v12 time | what must happen | purpose |
|---|---|---|---|---|---|
| 1 | **calm walk** | 1, 2 | 0:00–0:03.3 | normal night, hero walking, the street readable behind him | hook in the first second: something is moving on frame 1 |
| 2 | **clue** | 3, 4 | 0:03.3–0:07.8 | he notices a MISSING poster: "LAST SEEN LOOKING UP" | the mystery points at the rule before the rule exists |
| 3 | **warning card** | 5, 6, 8 | 0:07.8–0:15.6 | a card flutters down, he catches it, reads "DON'T LOOK UP", smirks | the rule on a prop (≤ 4 words); the hero's attitude (cocky) |
| 4 | **lights die** | 9, 10, 11 | 0:15.6–0:21.4 | windows go dark one by one, the lamp flickers and dies on his face | escalation in steps, each one kills a light or a sound |
| 5 | **black** | 12 | 0:21.4–0:23.0 | 40 f of black (refs: 16–32 f) + near-silence (bed at −38 dB) | the breath before the hit |
| 6 | **red flood** | 13, 15 | 0:23.0–0:27.1 | red light floods from behind him; the card in his hand glows red | the threat is shown by light, not yet seen |
| 7 | **he looks up** | 14 | 0:27.1–0:29.2 | slow dread look-up, eyes first | he breaks the rule (the choice) |
| 8 | **the monster** | 16, 17 | 0:29.2–0:36.2 | a moon with an eye rises over the roofs, opens, locks onto him | reveal in two steps: wide/OTS, then a frontal close-up |
| 9 | **capture** | 18, 19, 20 | 0:36.2–0:46.0 | shock, struggle, yanked up, card falls, pulled into the eye, the eye slams shut | consequence shown, not explained |
| 10 | **aftermath + end** | 21, 22, black, title | 0:46.0–0:59.3 | empty street, the lamp comes back; slow push onto a new MISSING poster with HIS face, its eyes turn red; black; "To be continued..." | the last image rhymes with the first clue; cliffhanger |

## Rules that make it work (from the reference films)

1. **Hook in about 1 s.** Show one wrong detail in a normal place, with its own sound. No setup.
2. **The rule fits on a prop in ≤ 4 words.** It must read in one look: card, sign, poster.
3. **Personal link.** The mystery points at the hero: the poster's "last seen looking up", and at the end his face on the poster.
4. **Show the attitude.** A smirk or a scoff shows he doesn't believe it, and that makes the fall worse.
5. **Escalate in 3 steps, each faster.** Windows → lamp → black. Shorter gaps every time.
6. **Silence before the reveal.** Use 16–40 f of pure black (v12: 40 f) with near-silence: a low bed, a breath, a muffled heartbeat, never dead digital silence (an AI listen test heard dead silence on black as a broken track). The ONE planned dead silence is right before the main jump scare (v4: 33.167–34.0 s, then the scare at 34.125 s). Details: `sound_design.md`.
7. **Reveal by camera or light, never by explaining.** The red light comes first and the monster later.
   Reveal the monster in two steps (rising in the distance, then a frontal close-up).
8. **Scare → hold.** The hit is fast (a 1-frame swap, a jolt), then hold the consequence for 2–4 s.
9. **End on a prop.** A slow push (1.5–5% over the shot) onto the final poster, a hard cut to black, then the title.
   Never put a loud sting on the end card.
10. **Callback.** The last image rhymes with an early one: shot 21 repeats the arrival view, and shot 22 repeats the poster OTS.

**Words:** none in v12 except on props and the end title. **Default = no narrator and no character voices** (the creator rejected both).
A short real scream or gasp at the grab is allowed (v4 sound pass). If a spoken line is really needed: 1–3 words, a real human voice, raw.
Subtitles: small white sans, no box, danger word in red.

## How to make a NEW episode from this template

Keep the street, the hero rig, the camera setups and the timing. Change these, one at a time:

| change | easy option | where |
|---|---|---|
| the rule | a new card texture ("DON'T TURN AROUND", "DON'T BLINK", "DON'T ANSWER") | card image + the poster line |
| the clue | the poster's "LAST SEEN ..." line matches the new rule | poster texture |
| what he does wrong | turns around, blinks, answers a knock... | acting beats 7–8 |
| the threat's light | red is the series colour; keep it (EyeRed light) | lights |
| the monster | keep the eye (EYE_ASSET), or swap the moon for something else using the same reveal pattern | shots 16–20 |
| the victim | a different toy: build a second rig with `build_r6_character.py --preset kid --prefix KID` (never duplicate-and-edit the hero) | rig |
| the ending | same aftermath: empty street + a new poster with the victim's face | shot 22 poster texture |

**Story options the team tested** (the 2-minute plan; the creator kept the 59 s v12):
- A cold open where the rule takes someone else first.
- A false scare (a trash-can lid falls) followed by relief.
- A near miss: he starts to look up and forces his head down.
- A first reveal in a puddle reflection.
- The card changing from "DON'T LOOK UP" to "LOOK UP".

These stretch the film to ~2 min. **The creator rejected the 2-minute version ("I only like v12").** Protect what works: add a beat only as new inserted time, show stills of it, and get an OK first.

## Script / shot-list format (one line per shot)

```
SHOT | sec | picture (camkit role name: CU, MCU, OTS, WIDE, INSERT ...) | in-world text | voice (if any) | SFX | music state
```

Example (v12 shot 5):
```
05 | 4.0 | MCU low (v12 used 32 mm; use 35 mm), card flutters down through the lamp cone, he follows it, catches it | — | — | paper flutter L→C, snap into hand | bed only
```

## The v12 shot list inside the starter project

The starter file `ToyTown_v12_starter.blend` holds the raw timeline (frames 1–1989). The approved 59.333 s cut is
`examples/edit_v12.json`: it picks the frames below, in this order. Src = frames in the .blend; len in frames (24 fps).
Shot 7 was cut from the film. Shot 15 plays before shot 14 on purpose.

| # | src frames | len | edit start | camera | role | what happens |
|---|---|---|---|---|---|---|
| 1 | 8–46 | 39 | 0:00.0 | S01 (28) | GROUND, z 0.25 | legs walk toward the lens on wet asphalt |
| 2 | 52–92 | 41 | 0:01.6 | S02 (35) | WALK-FRONT | walks in, stops, glances |
| 3 | 94–155 | 62 | 0:03.3 | S03 (50) | OTS (poster) | MISSING poster "LAST SEEN LOOKING UP" |
| 4 | 164–207 | 44 | 0:05.9 | S04 (50) | CU | glance, confused |
| 5 | 230–326 | 97 | 0:07.8 | S05 (32) | low MCU | card flutters down through the lamp cone, caught at src 301 |
| 6 | 341–386 | 46 | 0:11.8 | S06 (50) | INSERT | "DON'T LOOK UP" in his hand |
| 8 | 446–491 | 46 | 0:13.7 | S08 (35) | MCU | smirk, card held |
| 9 | 493–551 | 59 | 0:15.6 | S09 (28) | WIDE (master) | windows go dark |
| 10 | 559–584 | 26 | 0:18.1 | S10 (50) | PRACTICAL (lamp) | lamp flickers |
| 11 | 595–647 | 53 | 0:19.2 | S11 (50) | CU | lamp dies on his face (628–643), scared at 631 |
| 12 | black | 40 | 0:21.4 | — | — | black, near-silence |
| 13 | 679–740 | 62 | 0:23.0 | S13 (35) | MS-BACK | red floods behind him (686), he turns |
| 15 | 806–840 | 35 | 0:25.6 | S15 (50) | INSERT | card glows red |
| 14 | 745–794 | 50 | 0:27.1 | S14 (50) | CU | dread look-up (face 11 at 755) |
| 16 | 865–983 | 119 | 0:29.2 | S16 (50) | OTS (sky), low | the moon-eye rises over the roofs, lids open 929–945 |
| 17 | 1484–1534 | 51 | 0:34.1 | S17 (85) | THREAT | the eye locks on (1511–1517), grabs (1529) — the jump scare |
| 18 | 1536–1591 | 56 | 0:36.3 | N18 (50) | CU, attack shake | shock, struggle |
| 19 | 1594–1654 | 61 | 0:38.6 | N19 (28) | GROUND | toes drag, yanked up (1606), card falls (1609) |
| 20 | 1656–1773 | 118 | 0:41.1 | N20 (50) | SKY-LONG | hangs, pulled into the eye (1692–1734), the eye slams (1746–1752) |
| 21 | 1776–1841 | 66 | 0:46.0 | N21 (28) | WIDE-EYE | empty street, the lamp comes back (1784–1791) |
| 22 | 1843–1975 | 133 | 0:48.8 | N22 (50) | OTS (poster) position | push on the posters, his photo's eyes turn red (1926–1953) |
| — | black | 48 | 0:54.3 | — | — | black |
| — | title | 72 | 0:56.3 | — | — | "To be continued..." (white sans, slow fade) |

Picture = 1264 f (20 shots) + black 40 + black 48 + title 72 = 1424 f = 59.333 s. "Edit start" is video time; "src frames" are the real Blender frames every tool takes (convert with `edit_map.py`). The file also holds old cameras and markers from dropped versions
(37 cameras in all): always render through the edit list, which names the camera of every shot.

**Story props in the starter file** (swap their images to change the rule):

| object | what | note |
|---|---|---|
| `Card` | the card in his hand (0.196 × 0.28 m, curl, fold, dog-ear) | visible src 301–1608 |
| `CardFall` | the falling copy in shot 5 | visible src 230–300 |
| `CardGround` | the copy on the street | visible from src 1609 |
| `Poster`, `PosterHero` | MISSING poster and the ending poster with his face | east wall |
| `EYE_ASSET` (`EyeMoonInst`, `EyeHeroInst`) | the moon-eye monster: gaze `EYE_Rot`, lid shape keys `closed` / `narrow`, values `SLIT`, `GLOW`, `CRACK_GLOW` | the close-up copy is hidden outside shot 17 |

Only one of the three cards is visible on any frame. Check the swap frames ±2 after any change (`glitch_checklist.md` B5).

**Known weak spots in v12** (fix them in new films, but never in the approved film without an OK):
calm shots median 46 f and dread 51 f (a little rushed) · S11 pulls out instead of pushing in · the S10 lamp insert is on the
wrong side · the S06/S15 inserts sit too high and tilt · S16 rolls −4.6° · faces swap every 5–15 f in shots 4, 5, 8 and 18.
