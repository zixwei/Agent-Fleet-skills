# Footprints from datasheets

Use this file when a part has no footprint in KiCad's library (or the library one does not match the maker's drawing), when you turn a package drawing or a recommended land pattern into a `.kicad_mod`, when you size exposed pads, paste and thermal vias, when you size through-hole holes from lead dimensions, or when you check a footprint someone else drew. Symbols and pin tables are in `kicad-library/references/symbols-and-pin-tables.md`. Board-level DFM limits are in `pcb-design/references/jlcpcb-dfm-assembly.md`, thermal copper in `pcb-design/references/power-and-thermal.md`, footprint choice for assembly in `pcb-design/references/part-selection.md`, and custom footprints inside generated projects in `kicad-generator/references/project-config.md`.

Markers: **(computed)** derived here from the cited numbers; **(common practice)** practice that no cited source states; **(varies)** the sources disagree, follow the part's datasheet.

## Quick rules

- The datasheet's recommended land pattern wins. KLC F4.1 puts datasheet recommendations ahead of the library conventions; only when the datasheet has no land pattern do you compute one.
- A package drawing is not a land pattern. The package drawing gives the part (body, lead width b, foot length L, tip-to-tip E, all with tolerances); the land pattern gives the copper. Do not draw pads equal to the leads.
- Read which dimension is the row span. TI example layouts give the pad centre-to-centre span in parentheses (reference dimension); Silicon Labs calls it C1 / C2; some makers give the outer (Z) or inner (G) distance. C = Z − pad length = G + pad length.
- With only package dimensions, compute from a rule you can cite (TI SLUA271 for QFN / DFN / SON, NXP AN2388 for gull-wing leads), mark the footprint "computed from package dimensions – check against the maker's land pattern", and compare it with a land pattern from the same maker when one exists.
- Never type IPC-7351 table values from memory. The standard is not freely readable; KiCad's own generator uses it, this skill does not.
- Exposed pad copper = the nominal package pad (KLC F6.3, TI SLUA271), never below the package minimum, at least 0.2 mm from the lead pads.
- Exposed-pad paste goes in separate apertures, not on the copper pad. KLC F6.3: 50–80 % of the pad (target 65 %); TI SLUA271: 50–70 %; NXP AN10365 uses about 20 % on HVQFN parts **(varies)**: the part's stencil drawing wins.
- Thermal vias: 0.3 mm drill is the JLCPCB-friendly size (0.2 / 0.25 mm holes with a via diameter under 0.45 mm cost more), TI SLUA271's starting point, and inside KLC F4.4's 0.2–0.3 mm. Same pad number as the exposed pad, no paste over them.
- Through-hole hole = maximum lead diameter + 0.2 mm, finished size (KLC F7.6, from IPC-2222 class 2). For square or rectangular leads use the diagonal **(computed geometry)**.
- Annular ring at least 0.15 mm (KLC F7.5); JLCPCB recommends 0.25 mm on 2-layer 1 oz boards (absolute minimum 0.18 mm).
- Courtyard: 0.25 mm around body and pads, 0.15 mm when every body dimension is below 1.5 mm, 0.5 mm for connectors, canned capacitors and crystals, 1.0 mm for BGA; 0.05 mm lines on a 0.01 mm grid (KLC F5.3).
- Silkscreen 0.15 mm wide (inside KLC's 0.10–0.15 mm and at JLCPCB's 0.15 mm minimum), 0.2 mm from copper (KLC recommended; JLCPCB minimum 0.15 mm), never under an SMD body.
- Pin 1 at the top left (KLC F4.2). SMD ICs: a filled chevron on silk; THT: rectangular pin-1 pad; fab layer: a bevel of min(1 mm, 25 % of the body) at pin 1 (KLC F5.1, F5.2, F7.3).
- Anchor: body centre for SMD (KLC F6.2), pin 1 for THT (KLC F7.2).
- Write library files in KiCad 10's format (`fp_gen.py` does: footprint version 20260206, `generator_version "10.0"`). KiCad 10 also reads older footprints and `kicad-cli fp upgrade` converts them; a library saved by KiCad 10 does not open in older KiCad.
- Check every new footprint three ways: `scripts/lib_check.py` against the datasheet numbers, KiCad itself (load, DRC on a test board), and a 1:1 print with the real part on it.

## 1. Procedure

| Step | What to do | Tool |
|---|---|---|
| 1 | Get the maker's datasheet and its package drawing (often a separate PDF: TI "MPDS", "MSOI", "QFND" documents). Note the drawing number and revision. | browser, maker site |
| 2 | Look for "recommended land pattern", "example board layout", "PCB land pattern", "footprint". If present, use it (section 3). | – |
| 3 | If absent, take the package dimensions with min / max (section 2) and compute (section 4). | `fp_gen.py` with `package` |
| 4 | Decide the exposed pad, paste and vias (section 5) or the THT holes (section 6). | `fp_gen.py` `ep`, `lead` |
| 5 | Write the spec JSON with a `source` naming the document, figure and revision; generate. | `fp_gen.py --spec part.json --out Lib.pretty` |
| 6 | Write the datasheet numbers into an expect JSON and check. | `lib_check.py --fp ... --expect ... --kicad` |
| 7 | Make or attach a 3D body so renders and the JLCPCB preview are not empty. | `model_gen.py --fp ... --height ... --attach` |
| 8 | Load in KiCad 10 (`kicad-cli fp upgrade`, `fp export svg`), place on a test board, run DRC, print 1:1 (section 10). | `kicad-cli` |
| 9 | Pair it with the symbol: every pin number has a pad, every pad a pin. | `lib_check.py --sym ...` |

A spec, in the shape `fp_gen.py` reads (TI D0008A SOIC-8, numbers from the TI drawing listed in Sources):

```json
{
  "family": "soic", "pins": 8, "name": "SOIC-8_3.9x4.9mm_P1.27mm_TI-D0008A",
  "body": {"x": [3.81, 3.98], "y": [4.81, 5.00], "z": [1.75, 1.75]},
  "land": {"pad": [1.55, 0.6], "pitch": 1.27, "span": 5.4},
  "source": "TI D0008A example board layout, drawing 4214825/C 02/2019"
}
```

`body` takes [x, y] or min / max ranges (the nominal is used for the fab outline and courtyard, KLC F5.2 / F5.3). `land.pad` is [length across the row, width along the row]. The full key list is in the `fp_gen.py --help` text.

## 2. Reading a package drawing

| Symbol | Meaning (JEDEC-style letters, used by most makers) | Use in the footprint |
|---|---|---|
| D, E1 (or D, E for no-lead) | body length and width | fab outline (nominal), courtyard, 3D body |
| E (gull-wing) | lead tip to lead tip | toe position of the pads |
| e | pitch, usually "BSC" (basic, no tolerance) | pad pitch, exactly |
| b | lead or terminal width | pad width (must cover b max) |
| L | foot length (gull-wing) or terminal length (no-lead) | pad length and heel |
| D2, E2 | exposed pad size | exposed-pad copper (nominal) |
| A, A1 | height, stand-off | 3D model height (A max) |
| (x.xx) | reference dimension, not toleranced | informative only on package drawings; on TI land patterns these are the values to draw |

- **Nominal vs maximum material.** The fab outline and the courtyard use the nominal body (KLC F5.2, F5.3). Pads must still hold the largest part: SLUA271 extends the heel past the maximum terminal length; the AN2388 gull-wing rule works from the nominal foot and adds 0.5 mm each way. When a drawing gives only min / max, the nominal is their mean **(computed)**; `fp_gen.py` does that for `[min, max]` values.
- **Mold flash.** TI D0008A notes that the body length excludes mold flash and the width excludes interlead flash: the courtyard clearance absorbs it **(common practice)**.
- **Pull-back terminals.** Some QFN terminals stop short of the body edge (the drawing shows a gap at the side). SLUA271 does not cover this; use the maker's land pattern **(varies)**.
- **Pin 1 and view.** Check whether the pinout is a top view (usual) or a bottom view (common for THT connectors and modules). A bottom-view drawing mirrors the footprint.

### Worked example: TI D0008A (SOIC-8)

| Item | TI drawing 4214825/C | Footprint value |
|---|---|---|
| Body length D | 4.81–5.00 mm | 4.905 mm nominal (computed) |
| Body width E1 | 3.81–3.98 mm | 3.895 mm nominal (computed) |
| Tip to tip E | 5.80–6.19 mm | – |
| Lead width b | 0.31–0.51 mm | – |
| Foot length L | 0.41–1.27 mm | – |
| Height | 1.75 mm max | 3D height |
| Example layout | 8× (1.55) × 8× (0.6), 6× (1.27), (5.4) | pad 1.55 × 0.6, pitch 1.27, span 5.4 |
| Solder mask | 0.07 mm all round, non-solder-mask-defined | board-level setting |
| Stencil | 1:1 apertures, 0.125 mm thick | default paste |

The (5.4) is read as centre-to-centre: an outer-edge reading would put the pad edge at 2.7 mm from the centre while the lead tips reach 2.90–3.10 mm, off the copper **(computed)**. The drawing text does not label it; the geometry decides.

## 3. Reading a recommended land pattern

Makers name the same numbers differently. Convert them to pad length, pad width, pitch and centre-to-centre span:

| Maker style | Typical labels | fp_gen keys |
|---|---|---|
| TI "example board layout" | n× (length), n× (width), (pitch), (span between pad centres) | `land.pad`, `land.pitch`, `land.span` |
| Silicon Labs table | C1 / C2 centre-to-centre, X1 width, Y1 length, X2 / Y2 centre pad, E pitch | `span` = C1, `span_y` = C2, `pad` = [Y1, X1] |
| IPC-style | Z outer, G inner, X width, Y length, C centre | `outer` = Z or `inner` = G (fp_gen converts), `pad` = [Y, X] |
| Chip parts | pad length, width, gap or outer length | `land.pad`, `land.gap` or `land.outer` |

Worked example, Silicon Labs CP2102N QFN28 (data sheet table 6.2): C1 = C2 = 4.80, X1 = 0.30, Y1 = 0.95, X2 = Y2 = 3.35, E = 0.50. The pads run from 2.40 − 0.475 = 1.925 mm to 2.875 mm from the centre; the exposed pad edge is at 1.675 mm, so the clearance is 0.25 mm **(computed)**. Its notes ask for non-solder-mask-defined pads with at least 60 µm mask clearance, a 0.125 mm laser-cut stencil, 1:1 apertures on the perimeter pads and a 2 × 2 array of 1.2 mm squares on 1.5 mm pitch for the centre pad. That array covers 4 × 1.44 / 3.35² = 51 % of the pad **(computed)**.

Keep land patterns from the same maker as the part. The same "QFN-28 5 × 5" exists with exposed pads from 2.7 to 3.75 mm in KiCad's library (`QFN-28-1EP_5x5mm_P0.5mm_EP3.35x3.35mm` and its neighbours); the exposed pad size alone makes a footprint wrong for another maker's part.

## 4. When only the package is known: computed land patterns

`fp_gen.py` computes pads only with the two rules below and writes "computed from package dimensions – check against the maker's land pattern" into the description and the report.

### 4.1 QFN, DFN, SON: TI SLUA271

TI SLUA271C (QFN and SON PCB Attachment, section 3) gives:

| Item | Rule | fp_gen formula |
|---|---|---|
| Toe | outer pad edge 0.4 mm beyond the body (Zmax = body + 0.8 mm, a starting point); pad at least 0.1 mm longer than the terminal | outer = body/2 + 0.4 |
| Heel | 0.05 mm towards the centre beyond the terminal | inner = body/2 − L max − 0.05 |
| Width | terminal width + 0.05 mm; at 0.5 mm pitch 0.28 mm or less; at 0.4 mm pitch 0.2 mm | w = min(b max + 0.05, 0.28 or 0.20) |
| Exposed pad | equal to the package exposed pad | EP = D2 × E2 nominal |
| Pad to exposed pad (CPL) | at least 0.2 mm | heel shortened to keep 0.2 mm (KLC F6.3 allows it) |
| Corners | round the inner corners, 0.2 mm air gap | fp_gen warns below 0.2 mm |

Worked example from the CP2102N package table (body 5.00 BSC, L 0.45–0.65, b 0.20–0.30, D2 3.15–3.35): outer 2.9 mm, inner 1.80 mm moved to 1.625 + 0.2 = 1.825 mm, so pads 1.075 × 0.28 mm on a 4.725 mm span, exposed pad 3.25 mm **(computed)**.

| Land pattern for CP2102N QFN28 | Pad (L × W) | Span | Outer edge | Inner edge | Exposed pad |
|---|---|---|---|---|---|
| Silicon Labs data sheet | 0.95 × 0.30 | 4.80 | 2.875 | 1.925 | 3.35 |
| Computed, SLUA271 | 1.075 × 0.28 | 4.725 | 2.90 | 1.825 | 3.25 |
| KiCad 10 library `..._EP3.35x3.35mm` (observed, 10.0.6) | 0.80 × 0.25 | 4.90 | 2.85 | 2.05 | 3.35 |

All three are plausible; only the first is the maker's. The computed one also triggers the 0.2 mm corner warning (0.185 mm between pads 1 and 28).

### 4.2 Gull-wing leads (SOIC, SOP, TSSOP, MSOP, SOT-23, QFP): NXP AN2388

NXP AN2388 rev. 3 (HSOP and PQFP assembly guidelines, section 4.2) gives: the pad runs about 0.5 mm beyond the foot at the toe and at the heel; pads do not extend under the body; pad width about 60 % of the pitch, with a table of 0.45 mm at 0.65 mm pitch, 0.60 mm at 0.80 mm and 0.65 mm at 1.27 mm. It was written for HSOP and PQFP; for other gull-wing parts it is a starting point **(varies)**.

`fp_gen.py` uses the nominal foot (E nominal / 2 − L nominal to E nominal / 2), adds 0.5 mm each way, stops the heel at the maximum body width, and takes the table width or 60 % of the pitch.

| Part | Source of the land | Pad (L × W) | Span |
|---|---|---|---|
| TI D0008A SOIC-8 | TI example layout | 1.55 × 0.60 | 5.40 |
| TI D0008A SOIC-8 | computed, AN2388, from the TI package | 1.5075 × 0.65 | 5.4875 |
| TI DBV0005A SOT-23-5 | TI example layout | 1.10 × 0.60 | 2.60 |
| TI DBV0005A SOT-23-5 | computed, AN2388 (60 % width) | 1.025 × 0.57 | 2.775 |

The computed SOIC lands within 0.09 mm of TI's numbers **(computed)**; the SOT-23 differs more because the heel stops at the body edge.

### 4.3 Chip resistors and capacitors

There is no single rule: every maker publishes its own table, and reflow and wave patterns differ. `fp_gen.py` takes the land pattern you give, or the TT Electronics / IRC Welwyn TN006 resistor table as a preset:

| Size | Reflow: pad width A | Outer length B | Pad length C | Gap D | Wave: A / B / C / D |
|---|---|---|---|---|---|
| 0402 | 0.65 | 1.30 | 0.45 | 0.40 | 0.75 / 1.50 / 0.55 / 0.40 |
| 0603 | 1.00 | 2.10 | 0.70 | 0.70 | 1.10 / 2.30 / 0.80 / 0.70 |
| 0805 | 1.50 | 2.60 | 0.85 | 0.90 | 1.60 / 3.00 / 1.05 / 0.90 |
| 1206 | 2.00 | 4.00 | 1.25 | 1.50 | 2.10 / 4.40 / 1.45 / 1.50 |
| 2010 | 3.05 | 6.50 | 1.50 | 3.50 | 3.15 / 7.70 / 1.70 / 4.30 |
| 2512 | 3.70 | 7.75 | 1.50 | 4.75 | 3.80 / 8.35 / 1.70 / 4.95 |

All in mm. The note labels the dimensions only in a figure; B = 2C + D holds for every row, which fixes the meaning of the letters **(computed)**. For capacitors, inductors and LEDs use that maker's table; KiCad's standard chip footprints are fine for most reflow boards (`pcb-design/references/part-selection.md`).

## 5. Exposed pads, paste and thermal vias

### 5.1 Copper and mask

- Copper = nominal package pad (KLC F6.3, SLUA271); a maker land pattern may enlarge it (Silicon Labs uses the 3.35 mm maximum).
- Lead pads at least 0.2 mm from the exposed pad (KLC F6.3, SLUA271 CPL); NXP AN2388 asks 0.25 mm on HSOP / PQFP.
- Non-solder-mask-defined lead pads are the norm (TI, Silicon Labs, NXP). Mask clearance: TI drawings 0.07 mm, Silicon Labs at least 60 µm, NXP AN10365 50–75 µm, SLUA271 0.10–0.14 mm larger than the pad and 0.05 mm or less at 0.5 mm pitch **(varies)**. JLCPCB opens the mask 1:1 since its June 2025 LDI upgrade and needs 0.10 mm mask bridges in green (0.13 mm black or white): at 0.5 mm pitch a 0.28 mm pad leaves a 0.22 mm bridge **(computed)**.
- Give exposed-pad copper and its vias the heatsink pad property and solid zone connection (KLC F6.3); `fp_gen.py` does both.

### 5.2 Paste

| Source | Exposed-pad paste |
|---|---|
| KLC F6.3 | 50–80 % of the mask-free pad, target 65 %; apertures as separate paste-only pads without a number |
| TI SLUA271C | about 50–70 %; a 1:1 aperture is not recommended (the part can float) |
| TI RGE0024P drawing (VQFN-24) | four apertures, 78 % printed coverage |
| NXP AN10365 rev. 8 | about 20 % for HVQFN (35 % including the gaps), e.g. 3 × 3 squares of 0.76 mm on a 5.1 mm pad |
| NXP AN2388 rev. 3 | 50–80 % on HSOP / PQFP, segmented, at least 0.15 mm between segments |
| Silicon Labs CP2102N | 2 × 2 squares of 1.2 mm on 1.5 mm pitch (51 %, computed) |

The sources disagree by a factor of three **(varies)**: copy the part's stencil drawing when there is one (`ep.paste.apertures` in the spec); otherwise `fp_gen.py` uses 65 % in a grid of about 1.5 mm cells.

Stencil: 0.125 mm is the thickness in TI's and Silicon Labs' drawings; SLUA271 allows 0.100–0.150 mm and keeps the aperture area ratio above 0.66 (nickel-formed stencils print down to 0.57). The stencil is a board-level choice; footprints only set the apertures.

### 5.3 Thermal vias

- KLC F4.4: vias carry the exposed pad's number, the footprint name gets `_ThermalVias` and a version without vias stays available, holes 0.2–0.3 mm unless the datasheet says otherwise, no paste over vias of 0.3 mm or more, and a B.Cu pad that surrounds the vias by at least 0.5 mm.
- TI SLUA271: 0.3 mm drill as the starting point, about 1.0 mm pitch for demanding parts; plugging avoids solder loss, tenting helps (mask opening 0.1 mm larger than the hole).
- JLCPCB: 0.2 and 0.25 mm holes with a via diameter below 0.45 mm cost more; the via diameter should be at least 0.1 mm (preferably 0.15 mm) larger than the hole. Hence the 0.3 mm drill with a 0.6 mm pad that `fp_gen.py` uses (0.15 mm ring, KLC F7.5).
- `fp_gen.py` places vias on the streets between the paste apertures (every crossing, then at most one via pitch apart along each street) and keeps paste 0.1 mm away from the holes **(common practice)**. On the CP2102N computed footprint that gives five vias in a cross and 62 % paste.
- How many vias a part needs is a thermal question: `pcb-design/references/power-and-thermal.md`; the board-review exposed-pad detector is described in `board-review/references/automated-checks.md`.

## 6. Through-hole parts

| Item | Rule | Source |
|---|---|---|
| Hole (finished) | ≥ maximum lead diameter + 0.2 mm | KLC F7.6 (IPC-2222 class 2) |
| Square / rectangular lead | use the diagonal √(a² + t²) as the diameter | geometry (computed) |
| Annular ring | ≥ 0.15 mm | KLC F7.5 (IPC-2221) |
| Ring at JLCPCB | 2-layer 1 oz: 0.25 mm recommended, 0.18 mm minimum; multilayer: 0.20 / 0.15 mm | JLCPCB capabilities |
| Hole tolerance at JLCPCB | plated +0.13 / −0.08 mm | JLCPCB capabilities |
| Smallest component hole | JLCPCB recommends ≥ 0.5 mm (mask and tin clogging) | JLCPCB capabilities |
| Pad shapes | pin 1 rectangular or rounded rectangle (radius 25 %, max 0.25 mm), others round or oval; non-polarised parts all alike | KLC F7.3 |
| Layers | all copper, both masks, no paste | KLC F7.4 |
| Anchor | pin 1 | KLC F7.2 |

Worked example, Würth WR-PHD 61300821121 (2 × 4 header, 2.54 mm): the drawing gives a 0.64 ± 0.15 mm pin (marked as a square section) and a recommended hole of 1.10 ± 0.15 mm. KLC's rule on the nominal diagonal gives 0.64 × √2 + 0.2 = 1.105 mm, the same as Würth's value **(computed)**; on the maximum pin (0.79 mm) it would give 1.32 mm **(computed)**. Follow the maker (KLC F4.1) and record the choice. `fp_gen.py` takes `land.drill` from the datasheet, or computes it from `lead` and rounds up to 0.05 mm. Without a pad size it uses hole + 2 × 0.25 mm (1.6 mm here).

## 7. KLC essentials

| Layer / item | Rule | KLC |
|---|---|---|
| F.CrtYd | closed outline, 0.05 mm lines, 0.01 mm grid, clearance 0.25 / 0.15 / 0.5 / 1.0 mm (section on quick rules), nominal body | F5.3 |
| F.Fab | nominal body outline, 0.10 mm (0.10–0.15), pin-1 bevel min(1 mm, 25 %), `${REFERENCE}` centred on the body at 0.5–1.0 mm, value text below the outline | F5.2 |
| F.SilkS | 0.12 mm nominal (0.10–0.15), reference 1.0 mm / 0.15 mm, 0.2 mm from exposed copper (minimum: line width or mask expansion), not under SMD bodies, 0.5 mm from board edges, chevron near pin 1 inside the courtyard | F5.1 |
| SMD pads | F.Cu + F.Paste + F.Mask, rounded rectangle radius 25 % of the short side, max 0.25 mm; trimmed-heel pads plain rectangles | F6.3 |
| Exposed pads | nominal size, paste as unnumbered paste-only pads (50–80 %, target 65 %), 0.2 mm to lead pads, heatsink property, solid zone connection | F6.3 |
| Thermal vias | same number, no paste on vias ≥ 0.3 mm, B.Cu pad ≥ 0.5 mm around, `_ThermalVias` suffix | F4.4 |
| Orientation | pin 1 top left; 2-pad and single-row parts pin 1 left | F4.2 |
| Fields | reference `REF**`, value = footprint name, comma-separated description with datasheet URL, space-separated tags | F9.1 |
| 3D model | `.step`, scale 1, offset and rotation 0, path with the 3D model variable, a model reference on every non-virtual footprint | F9.3 |

The KLC governs KiCad's official library. For a project library the same rules make footprints that KiCad's DRC, the JLCPCB preview and other designers read without surprises.

## 8. Names

KLC F3.4 for SMD ICs: `[PKG]-[pins]-[n]EP_[X]x[Y]mm_P[pitch]mm`, e.g. `SOIC-16-1EP_3.9x9.9mm_P1.27mm`; KiCad's library adds the exposed pad size (`_EP3.35x3.35mm`) and `_ThermalVias`. Connectors (KLC F3.6): `PinHeader_2x04_P2.54mm_Vertical`, rows without a leading zero, pins per row with two digits. `fp_gen.py` builds these names and adds `name_suffix` for the maker (for example `_TI-D0008A`), so a maker-specific land pattern never hides behind a generic name.

## 9. JLCPCB limits that touch footprints

| Item | Limit (JLCPCB capabilities page) |
|---|---|
| Mechanical drill, 2+ layers | 0.15 mm minimum (0.1 mm at extra cost, thin boards, ENIG / OSP) |
| Via hole / diameter | 0.15 / 0.25 mm minimum; preferred via hole 0.2 mm; 0.2–0.25 mm holes with diameter < 0.45 mm cost more |
| SMD pad to pad (different nets) | 0.15 mm; smallest SMD pad 0.25 × 0.25 mm |
| Plated slot | 0.5 mm (2-layer), 0.35 mm (multilayer), length ≥ 2 × width |
| Via in pad | epoxy filled and capped, 0.15–0.55 mm vias |
| Castellated holes | ≥ 0.5 mm, ≥ 1 mm from the board edge, ≥ 0.5 mm apart |
| Legend | line ≥ 0.15 mm, text ≥ 1.0 mm high, 0.15 mm from pads |

## 10. Checking a footprint

1. **Datasheet numbers**: `lib_check.py --fp part.kicad_mod --expect part_expect.json` with `pin_count`, `pitch`, `pad_size`, `row_span`, `ep_size`, `drill` and a tolerance (the default 0.02 mm suits a footprint drawn from the same numbers; use 0.005 mm to catch typing errors).
2. **KLC subset**: the same run checks courtyard, fab, silk clearance, pin-1 mark, pad grid, exposed-pad paste and annular rings.
3. **KiCad 10 load**: `lib_check.py --kicad` loads the file with KiCad 10's `pcbnew.FootprintLoad` (`KICAD10_PYTHON`, or the running python when its `pcbnew` is KiCad 10), else with KiCad 10's `kicad-cli fp upgrade` of a copy (`KICAD_CLI`). An older `pcbnew` or `kicad-cli` is skipped, never used.
4. **Picture**: `kicad-cli fp export svg --output svg Lib.pretty` (create the `svg` folder first: kicad-cli 10.0.6 does not create it for footprints **(observed)**).
5. **Test board and DRC**: place the footprints on a small board with a project `fp-lib-table` and run DRC (`kicad-cli pcb drc`, KiCad 10). The library-parity check then also confirms the board copy matches the library.
6. **1:1 print**: `kicad-cli pcb export pdf --scale 1 --layers F.Cu,F.SilkS,F.Fab,F.CrtYd` on the test board, print at 100 %, measure a known distance with calipers, then lay the real part on the paper **(common practice)**. The SVG from `fp export svg` is also sized in millimetres.
7. **3D**: `kicad-cli pcb render` on the test board shows missing or misplaced models.

Results for the footprints made while building this skill (11 October 2026): the TI SOIC-8, TI SOT-23-5, Silicon Labs QFN-28, computed QFN-28 with vias and Würth 2 × 4 header load in KiCad 10.0.6 (`pcbnew.FootprintLoad` and `kicad-cli fp upgrade` / `fp export svg`) and give 0 DRC violations on a test board. Since 13 October 2026 `fp_gen.py` writes KiCad 10's format directly: KiCad 10's own resave of its output equals its resave of the earlier output apart from UUIDs (checked on the SOIC-8, the computed QFN-28 and the 2 × 4 header).

SOIC-8 compared with KiCad 10's `SOIC-8_3.9x4.9mm_P1.27mm` (observed, KiCad 10.0.6 library):

| Item | TI D0008A footprint | KiCad library | Difference |
|---|---|---|---|
| Pad size | 1.55 × 0.60 | 1.95 × 0.60 | 0.40 mm shorter |
| Pad centre x | ±2.700 | ±2.475 | 0.225 mm further out |
| Outer pad edge | ±3.475 | ±3.450 | 0.025 mm |
| Inner pad edge | ±1.925 | ±1.500 | TI stops at the body edge (1.95); KiCad runs 0.45 mm under the body |
| Pitch, y positions | 1.27, ±0.635 / ±1.905 | same | none |
| Courtyard | rectangle ±3.73 × ±2.71 | stepped: ±3.70 × ±2.46 round the pads, ±2.20 × ±2.70 round the body | 0.03 / 0.01 mm at the outer corners |

Either solders; they are not interchangeable when a design depends on the space between the rows (a via or track under the body).

## 11. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Part sits skewed or tombstones after reflow | pads too long at the heel, unequal pads, or paste on a large exposed pad floating the part | use the maker's land pattern; segment exposed-pad paste |
| Solder bridges between QFN pins | pads too wide for the mask bridge, or paste 1:1 at fine pitch | width ≤ 0.28 mm at 0.5 mm pitch (SLUA271); check JLCPCB's 0.10 mm bridge |
| Voids or a lifted QFN | paste over thermal vias, too much exposed-pad paste | no paste on vias, 50–70 % coverage, plugged or tented vias |
| THT part does not fit | hole from the nominal lead, or square lead treated as round | maximum lead + 0.2 mm, diagonal for square leads |
| DRC: courtyard overlap everywhere | courtyard drawn around silk or with a large margin | courtyard = body and pads + KLC clearance |
| JLCPCB preview shows the part rotated | CAD zero orientation differs from the tape | fix rotation in the CPL (`pcb-design/references/jlcpcb-dfm-assembly.md`), not in the footprint |
| Silk missing on the board | lines under 0.15 mm or on pads (clipped by the fab) | 0.15 mm lines, 0.2 mm from copper |
| Exposed pad has no net | the symbol has no pin with the exposed pad's number | add the pin (often GND) or map the pad (`lib_check.py --sym`) |
| Footprint does not open in an older KiCad | written in KiCad 10's format | expected: the plugin targets KiCad 10 only; use KiCad 10 |

## 12. Common mistakes

- Taking pad sizes from the package drawing (lead width, foot length) instead of the land pattern.
- Reading a row span as outer-to-outer when it is centre-to-centre, or the reverse; check that the lead tips land on copper.
- Using a "QFN-28 5 × 5" from the library without comparing the exposed pad size and terminal length.
- Paste on the whole exposed pad; paste over vias.
- Pin 1 in the wrong corner after mirroring a bottom-view drawing.
- A courtyard that leaves out the pads, or a THT footprint anchored at the body centre.
- Generic names on maker-specific land patterns.
- Not recording the drawing number and revision: makers revise drawings (TI DBV0005A is at revision K).

## Corrections to common advice

- "Draw the pads the size of the leads." Wrong: the pad extends past the foot at toe and heel (SLUA271, AN2388); the land pattern, not the lead, sets the pad.
- "Paste the exposed pad 1:1 so it solders well." Wrong: SLUA271 warns that a 1:1 aperture can float the part; KLC F6.3 asks 50–80 % in separate apertures.
- "Use 0.2 mm thermal vias like KiCad's library does." For JLCPCB, 0.2 mm holes with a via diameter under 0.45 mm cost more (JLCPCB capabilities); 0.3 mm is inside KLC F4.4's range and SLUA271's starting point.
- "A hole 0.1 mm over the lead is enough." KLC F7.6 asks the maximum lead plus 0.2 mm (finished), and square pins need the diagonal.
- "All exposed pads take 50 % paste." The makers disagree (NXP about 20 % on HVQFN, TI up to 78 % on RGE0024P): use the part's stencil drawing.
- "The KiCad library footprint equals the maker's land pattern." It follows KiCad's own IPC-based generator; the TI SOIC-8 above differs by 0.4 mm in pad length.

## Sources

- https://klc.kicad.org/
- https://klc.kicad.org/footprint/f4/f4.1/
- https://klc.kicad.org/footprint/f4/f4.2/
- https://klc.kicad.org/footprint/f4/f4.4/
- https://klc.kicad.org/footprint/f5/f5.1/
- https://klc.kicad.org/footprint/f5/f5.2/
- https://klc.kicad.org/footprint/f5/f5.3/
- https://klc.kicad.org/footprint/f6/f6.2/
- https://klc.kicad.org/footprint/f6/f6.3/
- https://klc.kicad.org/footprint/f7/f7.3/
- https://klc.kicad.org/footprint/f7/f7.4/
- https://klc.kicad.org/footprint/f7/f7.5/
- https://klc.kicad.org/footprint/f7/f7.6/
- https://klc.kicad.org/footprint/f9/f9.1/
- https://klc.kicad.org/footprint/f9/f9.3/
- https://klc.kicad.org/footprint/f3/f3.4/
- https://klc.kicad.org/footprint/f3/f3.6/
- https://www.ti.com/lit/pdf/slua271
- https://www.ti.com/lit/pdf/msoi002k
- https://www.ti.com/lit/pdf/mpds018t
- https://www.ti.com/lit/pdf/qfnd593
- https://www.silabs.com/documents/public/data-sheets/cp2102n-datasheet.pdf
- https://www.nxp.com/docs/en/application-note/AN2388.pdf
- https://www.nxp.com/docs/en/application-note/AN10365.pdf
- https://www.ttelectronics.com/TTElectronics/media/ProductFiles/Application-Note/TN006-Recommended-Layouts-for-SMD-Resistors.pdf
- https://www.we-online.com/components/products/datasheet/61300821121.pdf
- https://jlcpcb.com/capabilities/pcb-capabilities
- https://dev-docs.kicad.org/en/file-formats/sexpr-intro/index.html
