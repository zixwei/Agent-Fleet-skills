# Power, current capacity and thermal design

Reference data for sizing copper and vias, keeping parts inside their temperature limits, and laying out regulators and power distribution. Use it while placing, routing or reviewing any board that carries more than signal-level current.

Markers: **(computed)** means calculated from the formula given in the same section; recalculate if your inputs differ. **(common practice)** means widespread practice without a primary source; treat it as a default, not a hard rule. Unmarked values come from the sources at the end.

For fuses, TVS diodes, reverse-polarity protection, hot-plug and anything on 230 VAC, see `protection-and-mains-safety.md`.

---

## 1. Workflow

1. List every power net with its worst-case continuous current, copper weight, layer, and whether a solid plane sits directly below it.
2. Pick a temperature rise: 10 °C where space allows, 20 °C where it does not. No chart includes derating, so 10 °C is your margin.
3. Read widths from Table B (section 2.3); size vias at every layer change (section 3).
4. Check dissipation and junction temperature of every power part (section 5).
5. Route each switching regulator's hot loop before anything else (section 6).
6. Encode widths in KiCad net classes and custom rules (section 9), then run the checklist (section 11).

---

## 2. Trace width vs current

### 2.1 IPC-2221 formula (legacy)

**I = k × ΔT^0.44 × A^0.725**

| Symbol | Meaning |
|---|---|
| I | current, A |
| ΔT | temperature rise above ambient, °C |
| A | copper cross-section, mil² (1 mil = 0.0254 mm) |
| k | 0.048 for external layers, 0.024 for internal layers |

Solve for area, then width:

- A = (I / (k × ΔT^0.44))^(1/0.725)
- W (mil) = A / (oz × 1.378 mil). One ounce of copper is 1.378 mil thick (about 35 µm).

IPC-2152 supersedes this formula, but many calculators still use it.

**Table A: IPC-2221 widths in mm (computed)**

| Copper / layer | ΔT | 1 A | 2 A | 3 A | 5 A | 10 A |
|---|---|---|---|---|---|---|
| 1 oz external | 10 °C | 0.30 | 0.78 | 1.37 | 2.77 | 7.2 |
| 1 oz external | 20 °C | 0.20 | 0.51 | 0.90 | 1.82 | 4.7 |
| 1 oz internal | 10 °C | 0.78 | 2.03 | 3.56 | 7.2 | 18.7 |
| 1 oz internal | 20 °C | 0.51 | 1.33 | 2.33 | 4.7 | 12.3 |
| 2 oz external | 10 °C | 0.15 | 0.39 | 0.68 | 1.38 | 3.6 |
| 2 oz external | 20 °C | 0.10 | 0.26 | 0.45 | 0.91 | 2.4 |
| 2 oz internal | 10 °C | 0.39 | 1.02 | 1.78 | 3.6 | 9.4 |
| 2 oz internal | 20 °C | 0.26 | 0.67 | 1.17 | 2.4 | 6.1 |

### 2.2 What IPC-2152 changes

- **Internal layers are not half as good.** The old internal chart was not based on tests of internal traces. Internal traces run about the same as external ones, or a little cooler in still air (Jouppi).
- **Use the same copper width on every layer** for the same current.
- **IPC-2221 overrated external traces** on small boards without planes: its external widths are too narrow at higher currents.

### 2.3 IPC-2152 widths (Table B)

Fit to the IPC-2152 Fig. 5-2 "universal" chart (smps.us), with Ac in mil², ΔT in °C and I in A:

**Ac = (117.555 × ΔT^-0.913 + 1.15) × I^(0.84 × ΔT^-0.108 + 1.159)**

Then W (mil) = Ac / (oz × 1.378). The no-plane rows apply to internal and external layers alike.

**Table B: IPC-2152 widths in mm (computed)**

| Case | ΔT | 1 A | 2 A | 3 A | 5 A | 10 A |
|---|---|---|---|---|---|---|
| 1 oz, no plane | 10 °C | 0.29 | 1.0 | 2.1 | 5.3 | 18.6 |
| 1 oz, no plane | 20 °C | 0.16 | 0.55 | 1.13 | 2.8 | 9.5 |
| 2 oz, no plane | 10 °C | 0.14 | 0.50 | 1.05 | 2.65 | 9.3 |
| 2 oz, no plane | 20 °C | 0.08 | 0.28 | 0.56 | 1.39 | 4.7 |
| 1 oz, plane about 0.5 mm below (correction ≈0.42) | 10 °C | 0.14 | 0.48 | 0.97 | 2.4 | 8.0 |
| 1 oz, plane about 0.5 mm below (correction ≈0.42) | 20 °C | 0.08 | 0.28 | 0.56 | 1.34 | 4.4 |

### 2.4 Effect of nearby planes

A plane close to the trace spreads heat and reduces the required cross-section. Jack Olson's IPC-2152 worked example applies these multipliers:

| Condition | Multiplier on required cross-section |
|---|---|
| 1 oz copper | 0.84 |
| 1 oz plane 20 mil (0.5 mm) below the trace | 0.47 |
| 2 oz plane instead of 1 oz | further 0.96 |
| Plane larger than 20 in² (about 129 cm²) | further 0.96 |
| Board thinner than 0.070 in (1.78 mm) | 1.08 |
| FR-4 instead of polyimide | 1.02 |

One case (10 A, 1 oz external, 20 °C rise, 1.6 mm board, plane 20 mil away) gives three different widths:

| Method | Width |
|---|---|
| IPC-2152 with plane correction | 180 mil (4.6 mm) |
| Historical IPC-2221 chart | 250 mil (6.4 mm) |
| IPC-2152 "conservative" chart | 530 mil (13.5 mm) |

Use the plane row only when a solid plane sits about 0.5 mm under the trace for its whole length. On a 1.6 mm two-layer board the bottom copper is 1.6 mm away: use the no-plane rows.

### 2.5 Limits of every chart

- The universal chart is valid only for boards larger than 3 × 3 in (about 76 × 76 mm). Add margin on smaller boards.
- In vacuum or at high altitude, traces run 35–55% hotter.
- None of the charts include derating. Add your own margin.
- All the charts are conservative but poor predictors (Jouppi). For high-current paths that matter, model the design instead of trusting one chart.
- Mains copper usually has no plane underneath. Use the no-plane rows for it.

### 2.6 Choosing a table

**Sources disagree:** at 10 A the IPC-2221 formula, the IPC-2152 conservative chart and IPC-2152 with plane correction differ by up to 3×. Altium's table labelled "IPC-2152" (1 oz, 10 °C: 1/2/3/5/10 A → 10/30/50/110/300 mil, that is 0.25/0.76/1.27/2.79/7.62 mm) matches the IPC-2221 external formula, not IPC-2152.

**Default:** use the Table B no-plane rows on every layer. Use the plane row only under the condition in section 2.4.

- At 1 A the two methods agree (0.30 mm vs 0.29 mm at 1 oz, 10 °C). At 5 A the IPC-2221 external width is about half the IPC-2152 width (2.77 mm vs 5.3 mm). Never take an IPC-2221 external number above a few amps without checking Table B.
- IPC-2221 internal widths are wider than IPC-2152 requires. Using them is safe but wastes space.

---

## 3. Vias

### 3.1 Current per via

Treat the plated barrel as a conductor and apply the IPC-2221 formula to its cross-section. The area depends on which diameter you know: plating grows inward from the drilled wall, so **A = π × t × (d − t)** with d the drill diameter (TI AN-2020), or **A = π × t × (d + t)** with d the finished hole (NextPCB). Ask which one a via size means; for a 0.3 mm hole with 18 µm plating the two readings differ by about 13 %.

Plating thickness: IPC-6012 Class 2 about 20 µm, Class 3 about 25 µm; JLCPCB's capabilities page states an average hole plating of 18 µm.

**Single via, 0.3 mm drill, 1.6 mm board (computed with `engineering-calculators/scripts/trace_calc.py via`)**

| Plating | Area | 10 °C (k = 0.048) | 20 °C (k = 0.048) | Internal k (10 / 20 °C) | Resistance |
|---|---|---|---|---|---|
| 18 µm | 24.7 mil² | 1.35 A | 1.8 A | 0.68 / 0.92 A | 1.7 mΩ |
| 25 µm | 33.5 mil² | 1.7 A | 2.3 A | 0.84 / 1.1 A | 1.3 mΩ |

- Use the 18 µm row by default: it is JLCPCB's stated average.
- `trace_calc.py via` also gives the thermal resistance of one via and of N vias (about 250 °C/W for one 0.3 mm / 18 µm via through 1.6 mm, computed).

### 3.2 Via arrays

- Use about **1 via per amp**, more if space allows (TI SLYT614, TI SLVA773). For 10 A, use 8–10 vias at 0.3 mm.
- Current does not split evenly between paralleled vias (NextPCB). Put the vias right at the pad or plane, not strung out along a trace.
- Leave out thermal reliefs on high-current vias (ADI AN-136).
- Never put vias in a buck input hot loop (section 6.1). A via in the switch-node-to-inductor path is acceptable because it is in series with the inductor.

---

## 4. Copper areas for high current

When the Table B width is more than the route can take, use one or more of these:

1. **Order 2 oz copper.** The required width roughly halves (10 A, 20 °C, no plane: 9.5 mm at 1 oz, 4.7 mm at 2 oz).
2. **Run parallel tracks on top and bottom**, joined by via arrays (section 3.2) at both ends. Keep the runs short.
3. **Use a pour instead of a track** for the whole high-current path, sized at least to the Table B width at its narrowest neck.
4. **Put a solid plane directly below** on a 4-layer stackup. A 1 oz plane about 0.5 mm below reduces the required cross-section to about 0.42 of the no-plane value. A plane larger than 20 in² gives a further 0.96.

Rules for high-current copper:

- Check the narrowest point of a pour (connector pins, between mounting holes, around vias), not the widest.
- Keep high-current vias solidly connected to the pour.

---

## 5. Thermal design

### 5.1 Junction temperature

| Formula | Use |
|---|---|
| TJ = TA + P × θJA | junction temperature from dissipation |
| PDmax = (TJmax − TA) / θJA | maximum allowed dissipation |

- Datasheet θJA is measured on a JEDEC test board. Your board will differ, so correct for copper area and layer count (section 5.2).
- Example (TI SLVA462): θJA 44.5 °C/W allows 2.25 W at 25 °C ambient but only 0.9 W at 85 °C.

**Design ambient (TA):** 35–45 °C with a fan, 50–60 °C inside an enclosure (SLVA462). A sealed box in sun can be hotter (common practice).

### 5.2 Copper area and layer count

**SOT-223 θJA vs copper area (Richtek)**

| Copper area | θJA |
|---|---|
| 16 mm² | 135 °C/W |
| 100 mm² | 107 °C/W |
| 2500 mm² | 50 °C/W |

- Extra copper area gives diminishing returns: going from 100 mm² to 2500 mm² (25× the area) only roughly halves θJA (computed from the table).
- Layer count matters too: one test gave 43.4 °C/W on a 2-layer board and 25 °C/W on a 4-layer board with 2/1/1/2 oz copper (TI SNVA183).
- For regulators, use 2 oz outer layers (at least 1 oz) with thermal vias into inner GND planes (LM61440).

### 5.3 Thermal vias under exposed pads

**Size and pitch**

| Source | Drill | Pitch |
|---|---|---|
| TI SLUA271 | 0.3 mm as the starting point | about 1.0 mm for demanding designs |
| TI SNVA183 | 0.33 mm | as many as fit at 1.2 mm spacing |

**Sources disagree:** slightly, on drill (0.3 vs 0.33 mm) and pitch (1.0 vs 1.2 mm). **Default:** 0.3 mm drill at 1.0–1.2 mm pitch, as many as the pad holds. If the full array does not fit, place the vias on the pad periphery (SNVA183).

- Do not drop to 0.2 mm vias on small pads. With 4 vias or fewer, 0.2 mm vias raise θJA by 15–25%.

**Thermal resistance per via** (1.6 mm board, 0.3 mm drill, 25 µm plating)

| Via | θ per via |
|---|---|
| Unfilled | about 160–190 °C/W (computed, Atlas) |
| Copper-filled | about 58 °C/W |
| 16–25 unfilled vias in parallel | roughly 8–12 °C/W |

Vias add as parallel resistances, so count matters more than any single via.

**Fill and tenting**

| Option | Effect |
|---|---|
| Plugged (filled) vias | remove solder loss down the holes |
| Tented from the back side | can trap air and increase voiding |
| Tented from the top | make the mask opening 0.1 mm larger than the hole |
| Untented | works repeatably with OSP finish |

**Paste and voiding**

- Cover 50–70% of the exposed pad with paste. A 1:1 aperture floats the part.
- Keep voiding at or below 50% (TI SLUA271).

| Solder coverage of the pad | θJA increase (SNVA183) |
|---|---|
| 50% | about 4% |
| 20% | about 13% |
| 5% | about 34% |

### 5.4 Heat sinking with copper

- Treat the PCB as the heat sink for SMD power parts: exposed pad → thermal via array → inner GND planes → far-side copper.
- If copper alone cannot reach the θJA you need, cut dissipation (a buck instead of an LDO), choose a lower-θJA package, or add a heatsink sized from its own datasheet.
- Keep electrolytic and polymer capacitors away from hot parts. Electrolytic life doubles for every 10 °C cooler. Polymer life rises 10× for every 20 °C cooler (Würth SN008).

### 5.5 Derating

| Item | Rule |
|---|---|
| Junction temperature | design TJ 20–25 °C below TJmax (common practice) |
| Resistors | 50–60% of rated power (common practice) |
| Fuses | 75% of rating (Littelfuse) |
| Capacitors | keep cool; lifetime rules in section 5.4 |

---

## 6. Switching regulator layout

### 6.1 Buck: the hot loop

The only loop carrying fully switched current is **Cin → high-side switch → low-side switch or diode → back to Cin** (ADI). Lay it out first.

- Place the smallest, lowest-ESL ceramic (0.1–10 µF X5R or X7R, never Y5V) first and closest to the switch pins. Put the bulk capacitors behind it.
- Keep the loop on one layer with no vias.
- Run a solid GND plane on layer 2 directly under the loop (ADI AN-136, LM61440).
- Why it matters: 2.5 cm of trace is about 20 nH. At 5 A switched in 5 ns that gives about 20 V of spike; in 1 ns, about 100 V (ADI, Dostal).

### 6.2 Placement order (TI SLYT614)

1. Cin
2. Inductor (and optional RC snubber on SW)
3. Cout
4. Small-signal parts
5. Single-point ground

### 6.3 Switch node

- Keep the SW copper as small as possible while still carrying the current and cooling the FET.
- Route SW under Cin where you can.
- Put ground copper under the SW node as a shield (ADI AN-136).
- A via in the SW-to-inductor path is acceptable.

### 6.4 Feedback and current sense

- Place RFBT, RFBB and CFF at the FB pin. Keep the FB-to-AGND leg short; the VOUT leg can be longer.
- Take VOUT from the Cout pad as a Kelvin connection.
- Never run FB parallel to SW or the inductor (LM61440, TI SLVA773).
- Route SENSE+ and SENSE– as a tight Kelvin pair with the RC filter at the IC. These signals are below 100 mV (75 mV in the most sensitive case) (ADI AN-136).

### 6.5 Grounds, bootstrap, gate drive, spacing

| Item | Rule |
|---|---|
| Signal ground | separate SGND island tied to PGND at one point, at or under the exposed pad (SLYT614, AN-136) |
| Bootstrap | CBOOT right at the BOOT and SW pins, short and wide traces (LM61440) |
| Gate drive routing | route TG together with SW, and BG together with PGND |
| Gate drive and VCC width | at least 20 mil (0.5 mm) |
| Small-signal width | 10–15 mil (0.25–0.38 mm) |
| Controller spacing | 0.5–1 in (13–25 mm) from the FETs and inductor where possible (AN-136) |
| Copper | 2 oz outer layers (at least 1 oz), thermal vias into inner GND planes (LM61440) |

### 6.6 Boost: what changes

- The hot loop is **Cout → diode or high-side FET → low-side FET**. Place Cout first, then the inductor, then Cin (TI SLVA773).
- Input current is continuous, so the Cin-to-inductor distance is less critical than in a buck.
- The other buck rules (no vias in the hot loop, plane on layer 2, Kelvin feedback, single-point SGND) still apply.

---

## 7. LDO dissipation and layout

**Formulas**

- P = (Vin − Vout) × Iout + Vin × Iq
- TJ = TA + P × θJA
- PDmax = (TJmax − TA) / θJA

**Rules**

- Compute P at maximum Vin, Iout and TA. Use the θJA for your actual copper area (section 5.2), not the JEDEC figure.
- Give the thermal tab the largest copper area you can and stitch it with thermal vias to inner or bottom GND copper.
- If PDmax is exceeded, do not try to fix it with copper alone; returns diminish (135 → 50 °C/W from 16 to 2500 mm²). Pre-regulate with a buck.

Example (computed): 24 V → 5 V at 100 mA dissipates 1.9 W. Even on 2500 mm² of copper (50 °C/W) that is a 95 °C rise above ambient, so it fails. Pre-regulate with a buck. Section 10.2 works through the limits.

---

## 8. Power distribution

### 8.1 Ground: plane vs star

- **Default to a solid ground plane.** On a 4-layer board put it on layer 2, directly under all power stages, and never cut it under a hot loop.
- **Use a star or single-point connection only for a regulator's signal ground:** an SGND island tied to PGND at one point, at or under the exposed pad. This is the "single-point ground" at the end of the placement order in section 6.2.
- Shield SW nodes with ground copper underneath.
- Prefer 4 layers for power boards: the planes that carry the return current also cut θJA (section 5.2).

### 8.2 Bulk vs local decoupling

| Capacitor | Where | What |
|---|---|---|
| Local (high-frequency) | first and closest to the switching or supply pins | smallest, lowest-ESL ceramic, 0.1–10 µF X5R or X7R, never Y5V |
| Bulk | behind the local ceramic | larger ceramics or electrolytics |
| Input damping on a hot-plugged 24 V input | at the input connector | 47 µF / 35 V electrolytic with about 0.44 Ω ESR (ADI AN88) |

- Ceramics alone at a hot-plugged 24 V input ring up to 40.8–57.2 V; the damped electrolytic brings the peak to about 25 V. Details are in `protection-and-mains-safety.md`.
- Keep bulk electrolytics away from inductors, FETs and LDOs (section 5.4, lifetime rules).

### 8.3 Inrush and sequencing hints

- Inrush current: **I = C × dV/dt**. Example (computed): 100 µF charged to 24 V in 10 ms draws 0.24 A on top of the load.
- Limit inrush with an NTC, an eFuse or hot-swap controller, or a MOSFET dV/dt ramp.
- Back-to-back FET controllers (LM7480x class) add overvoltage cutoff and load disconnect, which can hold downstream rails off until the input is valid.
- Check fuse I²t against inrush (`protection-and-mains-safety.md`, fuse section).
- No general sequencing numbers apply. Take enable order and soft-start from the regulator and load datasheets, and note the order on the schematic.

---

## 9. KiCad 10 settings

**Net classes** (Board Setup → Design Rules → Net Classes)

- Create one class per current level, for example `PWR_2A`, `PWR_10A`, `GateDrive`, and set track width, via diameter and via drill for each. The router uses the class width as the default.
- Assign nets by pattern in the net class assignments, or with net class directives on the schematic.

**Custom rules** (Board Setup → Design Rules → Custom Rules) enforce minimums that the router default does not:

```
(version 1)

(rule "PWR_10A minimum width"
  (constraint track_width (min 4.7mm))
  (condition "A.NetClass == 'PWR_10A'"))

(rule "Gate drive minimum width"
  (constraint track_width (min 0.5mm))
  (condition "A.NetClass == 'GateDrive'"))

(rule "Solid pour connection on power pads"
  (constraint zone_connection solid)
  (condition "A.NetClass == 'PWR_10A'"))
```

The 4.7 mm figure assumes 2 oz external copper at 20 °C rise (Table B). Change it to match the copper weight you order.

**Zones**

- KiCad connects vias to zones solidly. For high-current pads in a pour, set Pad connections to Solid in the zone properties or use the `zone_connection` rule above.
- Draw the layer-2 GND zone first and confirm, after filling, that no other net cuts it under a hot loop.

Run DRC with the custom rules loaded. Treat a width violation on a power net as a thermal fault, not a cosmetic one.

---

## 10. Worked examples

### 10.1 10 A feed on a 24 V board

Board: 2 layers, 1.6 mm, no plane close to the trace. Load: 10 A continuous. Allowed rise: 20 °C.

| Option | Width per track | Source |
|---|---|---|
| 1 oz top only, no plane | 9.5 mm | Table B |
| 2 oz top only, no plane | 4.7 mm | Table B |
| 1 oz top and bottom in parallel, 5 A each | 2.8 mm on each layer | Table B (computed; assumes equal sharing, add margin) |
| 1 oz with plane row | 4.4 mm | not allowed here: the bottom copper is 1.6 mm away, not 0.5 mm |
| IPC-2221 external, 1 oz | 4.7 mm | Table A; overrates external traces, do not use |

Choose 2 oz copper with a 4.7 mm track (or wider), or 1 oz with parallel tracks if 2 oz is not ordered.

Vias at each layer change:

- Per-via capacity with 18 µm plating at 20 °C is about 2.0 A (computed), so 5 vias is the bare arithmetic minimum.
- Current does not share evenly, so use the rule of 8–10 vias at 0.3 mm for 10 A, clustered at the pad.
- Ten vias of about 1.1 mΩ each in parallel are about 0.11 mΩ, which dissipates about 11 mW at 10 A (computed).

At 60 °C enclosure ambient a 20 °C rise puts the copper near 80 °C. If nearby parts cannot take that, use the 10 °C rows (9.3 mm at 2 oz).

### 10.2 LDO or buck for a logic rail on a 24 V board

Assumptions:

- TJmax = 125 °C. This is the limit implied by the TI SLVA462 example: 25 + 2.25 × 44.5 ≈ 125 °C (computed).
- Design TJ = 100 °C, that is 25 °C below TJmax (common practice).
- TA = 60 °C inside an enclosure. Allowed rise: 40 °C.
- SOT-223 package; Iq ignored.

| Copper area | θJA | PDmax (computed) | Max Iout, 24 V → 5 V (computed) | Max Iout, 5 V → 3.3 V (computed) |
|---|---|---|---|---|
| 16 mm² | 135 °C/W | 0.30 W | about 16 mA | about 174 mA |
| 100 mm² | 107 °C/W | 0.37 W | about 20 mA | about 220 mA |
| 2500 mm² | 50 °C/W | 0.8 W | about 42 mA | about 470 mA |

Conclusion:

- An LDO straight from 24 V can supply only tens of milliamps, even with a large copper area.
- Use a buck from 24 V to an intermediate rail (for example 5 V), then an LDO to 3.3 V only where the 1.7 V drop and the current fit the table.
- Lay out the buck per section 6 and give the LDO tab its copper area per section 5.2.

### 10.3 Thermal via array under a regulator exposed pad

- A 4 × 4 array at 1.0 mm pitch, 0.3 mm drill: 16 vias. Unfilled (160–190 °C/W each, in parallel): about 10–12 °C/W. Copper-filled (58 °C/W each): about 3.6 °C/W (computed).
- Use 50–70% paste coverage and keep voiding at or below 50%; at 50% solder coverage θJA rises only about 4%.
- Tie the vias into inner GND planes; 4 layers at 2/1/1/2 oz gave 25 °C/W in the SNVA183 test.

---

## 11. Power-layout checklist

**Current capacity**

- [ ] Every power net has a worst-case continuous current and a chosen ΔT (10 °C or 20 °C).
- [ ] Widths come from Table B (IPC-2152). No IPC-2221 external value is used above a few amps.
- [ ] The plane row is used only where a solid plane sits about 0.5 mm below the trace.
- [ ] The narrowest neck of every pour meets the width.
- [ ] Margin added: no chart includes derating; board smaller than 76 × 76 mm or high altitude gets extra.
- [ ] Each layer change has about 1 via per amp (8–10 at 0.3 mm for 10 A), clustered at the pad, solidly connected.

**Thermal**

- [ ] Dissipation of every power part calculated at max input, load and ambient (50–60 °C in an enclosure).
- [ ] Design TJ 20–25 °C below TJmax; resistors at 50–60% of rated power (common practice).
- [ ] θJA corrected for actual copper area and layer count.
- [ ] Exposed pads: 0.3 mm thermal vias at 1.0–1.2 mm pitch (no 0.2 mm on small pads), paste 50–70%.
- [ ] Electrolytic and polymer capacitors kept away from hot parts.

**Switching regulators**

- [ ] Hot loop placed first, on one layer, no vias, solid GND on layer 2 under it.
- [ ] Smallest X5R/X7R input ceramic closest to the switch pins; no Y5V anywhere.
- [ ] Placement order: Cin, inductor, Cout, small-signal, single-point ground (buck); Cout first for a boost.
- [ ] SW copper minimal with ground copper under it; FB divider at the FB pin, VOUT sensed at Cout, FB never parallel to SW or the inductor.
- [ ] Current sense as a Kelvin pair, filter at the IC; SGND tied to PGND at one point at the exposed pad.
- [ ] CBOOT at the BOOT and SW pins; gate drive and VCC at least 0.5 mm wide.

**LDOs and distribution**

- [ ] LDO dissipation within PDmax for the real copper area; otherwise a buck pre-regulator.
- [ ] Solid ground plane; star connections only where a datasheet asks for a single-point tie.
- [ ] Hot-plugged 24 V inputs have a damping electrolytic, not ceramics alone.
- [ ] Inrush calculated (I = C × dV/dt) and limited where needed.
- [ ] Rail enable order taken from datasheets and noted on the schematic.

**KiCad**

- [ ] Net classes set for each current level; custom width rules loaded; DRC clean.

---

## Sources

- https://resources.altium.com/p/pcb-trace-width-vs-current-table-high-voltage-design
- https://protoexpress.com/blog/ipc-2221-circuit-board-design
- https://www.protoexpress.com/blog/how-to-design-via-with-current-carrying-capacity/
- https://sierraconnect.protoexpress.com/t/ask-me-anything-with-mike-jouppi/1291
- https://blog.mbedded.ninja/pdfs/JackOlson-HowTo2152.pdf
- https://pcdandf.com/pcdesign/index.php/2009-archive-articles/5305-the-new-ipc-2152
- https://smps.us/pcb-calculator.html
- https://www.nextpcb.com/pcb-via-current-calculator
- https://www.ti.com/lit/pdf/snva419 (TI AN-2020, via barrel area and thermal resistance)
- https://jlcpcb.com/capabilities/pcb-capabilities (average hole plating 18 µm)
- https://atlaspcb.com/blog/pcb-thermal-via-design
- https://www.ti.com/lit/pdf/slua271
- https://edgeworker.ti.com/lit/pdf/snva183
- https://edgeworker.ti.com/lit/pdf/slyt614
- https://ti.com/lit/slva773
- https://ti.com/document-viewer/LM61440/datasheet/GUID-B3BC1FF3-222C-4456-916C-6A98740CD6F4
- https://www.analog.com/en/resources/technical-articles/2017/09/14/04/06/layout-for-power-designs-1-hot-loops.html
- https://www.analog.com/en/resources/app-notes/an-136.html
- https://www.we-online.com/files/pdf1/pcb-board-layout-optimization-v3.pdf
- https://ti.com/lit/slva462
- https://www.richtek.com/~/media/AN PDF/AN044_EN.pdf
- https://www.diodes.com/assets/App-Note-Files/Understanding-Thermal-Resistance-in-the-Real-World.pdf
- https://www-cce.cldnet.analog.com/media/en/technical-documentation/application-notes/an88f.pdf
- https://www.ti.com/lit/pdf/slvae57
- https://www.ti.com/lit/pdf/slta021
- https://info.littelfuse.com/hubfs/Fuseology%20Design%20Guide.pdf
- https://www.we-online.com/components/media/o173043v410%20SN008a%20EN.pdf
