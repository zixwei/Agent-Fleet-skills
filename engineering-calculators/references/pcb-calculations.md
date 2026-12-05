# PCB calculations: copper, vias and controlled impedance

Use this file when sizing a trace for a current, working out the voltage drop and heat in a copper run, sizing vias for current or for heat, or finding the width and gap of a 50 Ω, 90 Ω or 100 Ω line. Every number here comes from `scripts/trace_calc.py` or `scripts/impedance_calc.py`. The IPC-2152 tables, plane corrections and thermal-via practice live in `pcb-design/references/power-and-thermal.md`; stackup choice, routing rules and a field-solver table that includes solder mask in `pcb-design/references/stackups-and-routing.md`; JLCPCB process limits in `pcb-design/references/jlcpcb-dfm-assembly.md`; USB and Ethernet interface rules in `interfaces-and-protocols/references/usb-and-ethernet.md`; regulator and junction-temperature sums in `engineering-calculators/references/power-and-thermal-calculations.md`.

Markers: **(computed)** means calculated with the two scripts from the inputs shown; recalculate when yours differ. **(common practice)** means widespread practice without a primary source.

## Quick rules

- Give the calculators the real inputs: current, temperature rise, copper weight, layer, dielectric height and εr. They refuse to guess any of them.
- Most online calculators use the IPC-2221 formula; IPC-2152 replaced it. Above about 2 A on an outer layer without a nearby plane, IPC-2152 asks for a wider trace (up to about 2.6× at 10 A) (`pcb-design/references/power-and-thermal.md`, Tables A and B).
- `trace_calc.py width` prints a conservative width: the IPC-2221 internal-layer width used on any layer. It covers every IPC-2152 no-plane value in Table B from 1 to 10 A (computed). Use it when in doubt.
- Copper resistance: 1.7241 µΩ·cm at 20 °C, rising 0.393 %/°C (NBS Handbook 100). A trace at 60 °C has 16 % more resistance than at 20 °C.
- One ounce of copper is 1.378 mil, about 35 µm (Sierra Circuits). Sheet resistance of 1 oz copper is about 0.49 mΩ per square at 20 °C (computed).
- JLCPCB states an average hole plating of 18 µm, not 20–25 µm. `trace_calc.py via` uses 18 µm by default.
- Say whether a via diameter is the drill or the finished hole. With the drill size the copper sits inside it: area π × t × (d − t) (TI AN-2020). Treat a CAD value as the drill when unsure; that is the smaller, safer area.
- One 0.3 mm via (drilled, 18 µm, 1.6 mm board) carries about 1.8 A at 20 °C rise, has 1.7 mΩ and 250 °C/W (computed). Plan about 1 via per amp and cluster them at the pad (power-and-thermal.md section 3.2).
- Use the Hammerstad & Jensen numbers (`impedance_calc.py`), not the IPC-2141 `87/√(εr+1.41)` formula. The IPC form is a cross-check, good only near 50–100 Ω and w ≤ 2h (ADI MT-094, AN-905).
- On JLC04161H-7628, 50 Ω uncoated microstrip is 0.372 mm wide; on JLC04161H-3313 it is 0.175 mm (computed). Solder mask lowers both: JLCPCB's calculator and the mask-inclusive table in stackups-and-routing.md give slightly narrower traces.
- Zdiff is not 2 × Z0 of one trace. Coupling lowers it: a pair of 67.9 Ω traces 0.13 mm apart on 7628 is 100 Ω differential (computed).
- Use CPWG (ground on the same layer, stitched with vias) on 2-layer boards: 50 Ω microstrip on 1.6 mm FR-4 is 2.8 mm wide, CPWG with a 0.2 mm gap is about 1.0 mm (computed).
- Prepreg thickness tolerance moves impedance more than εr does: ±10 % on h moves a 50 Ω line by about ±6 %, ±0.2 on εr by about ±2 % (computed). This is why the fab tunes width.
- Order impedance control, state the target and the layer, and let the fab's field solver set the width; JLCPCB holds ±10 % (±5 % on request).
- εr falls with frequency (Isola 370HR: 4.24 at 100 MHz, 3.92 at 10 GHz) and depends on the glass style (JLCPCB: 3.91 for 1080 to 4.4 for 7628 prepreg). Use the value at your signal frequency.
- Keep high-speed traces on an outer layer next to an unbroken ground plane, at least 1.5 × W from plane voids and 90 mil (2.3 mm) from plane edges (TI SPRAAR7).

## 1. Which calculator for which question

| Question | Command | Inputs it needs |
|---|---|---|
| Width for a current | `trace_calc.py width` | current, temperature rise, copper, external/internal |
| Current a width can carry | `trace_calc.py current` | width, temperature rise, copper, layer; `--load` to check |
| Drop and loss of a run | `trace_calc.py resistance` | length, width, copper, temperature, current |
| Via current, R and θ | `trace_calc.py via` | drill or finished hole, board thickness, plating, rise, count |
| 50 Ω outer-layer trace | `impedance_calc.py microstrip` | h, εr, t (or `--stackup`), `--target` |
| 50 Ω with side grounds | `impedance_calc.py cpwg` | h, εr, t, gap, `--target` |
| USB / Ethernet pair | `impedance_calc.py diff-microstrip` | h, εr, t, gap or width, `--target` |
| Inner-layer trace | `impedance_calc.py stripline` / `offset-stripline` | h (or h1, h2), εr, t |
| Inner-layer pair | `impedance_calc.py diff-stripline` | h (or h1, h2), εr, t, gap or width |
| JLCPCB presets | `impedance_calc.py stackups` | none |

Both scripts print a readable report, or one JSON object with `--json`. Defaults can live in `boulder.toml` under `[trace_calc]` and `[impedance_calc]`. Exit code 1 means a check failed (a load above the allowed current, a via overloaded, an impedance outside tolerance or unreachable).

## 2. Trace width and current (IPC-2221)

### 2.1 The formula

**I = k × ΔT^0.44 × A^0.725**, with I in A, ΔT the rise above ambient in °C and A the cross-section in mil². k = 0.048 for external layers and 0.024 for internal layers (Sierra Circuits' IPC-2221 article). The width is W = A / (thickness in mil), with 1 oz = 1.378 mil. This is the formula and the constants of `pcb-design/references/power-and-thermal.md` section 2.1; `trace_calc.py` reproduces its Table A.

Copper thickness for an outer layer is the foil plus the plating from the through-hole process; for an inner layer it is the laminate foil (Sierra Circuits). Use the finished value.

### 2.2 What IPC-2152 changes, and what the script does about it

IPC-2152 is the current standard. IPC sells it, and it is a set of charts with corrections for planes, board thickness and material, not one formula. The script does not pretend to implement it. Its main effects (power-and-thermal.md sections 2.2–2.6):

- Internal and external traces need about the same width.
- IPC-2221 external widths are too narrow above a few amps on boards without a plane close under the trace.
- A solid plane about 0.5 mm below the trace lowers the required area to about 0.42 of the no-plane value.

`trace_calc.py width` therefore reports two widths:

| Output | Meaning | When to use |
|---|---|---|
| `width_mm` | IPC-2221 for the chosen layer | below about 2 A, or to compare with other calculators |
| `conservative_width_mm` | IPC-2221 internal-layer width, applied to any layer | default for power nets; at or above every IPC-2152 no-plane width in power-and-thermal.md Table B, 1–10 A (computed) |

Above 10 A the conservative width was not checked against IPC-2152; use Table B, the IPC-2152 charts or a thermal model. The script marks external results at 2 A and above as `warn`.

### 2.3 Worked examples (computed)

| Case | IPC-2221 | Conservative | IPC-2152 no plane (Table B) |
|---|---|---|---|
| 0.5 A, 1 oz, external, 10 °C | 0.12 mm | 0.30 mm | — |
| 3 A, 1 oz, external, 10 °C | 1.37 mm | 3.56 mm | 2.1 mm |
| 3 A, 1 oz, internal, 10 °C | 3.56 mm | 3.56 mm | 2.1 mm |
| 10 A, 2 oz, external, 20 °C | 2.36 mm | 6.14 mm | 4.7 mm |

Reverse direction: a 0.25 mm, 1 oz outer trace allows 0.88 A at 10 °C rise by IPC-2221, 0.44 A by the conservative rule (computed).

```
trace_calc.py width --current 3 --temp-rise 10 --copper 1oz --layer external
trace_calc.py current --width 0.25 --temp-rise 10 --copper 1oz --layer external --load 0.6
```

### 2.4 Limits

- No IPC chart includes derating. Add margin for small boards (under 76 × 76 mm), vacuum or altitude, where traces run hotter (power-and-thermal.md section 2.5).
- The rise is above the local ambient. A trace next to a hot regulator starts from the regulator's copper temperature (common practice).
- Check the narrowest neck of a pour, not its widest part.

## 3. DC resistance, voltage drop and loss

### 3.1 The formula

**R = ρ20 × (1 + α20 × (T − 20)) × L / (W × t)**

- ρ20 = 1.7241 µΩ·cm = 1.7241 × 10⁻⁸ Ω·m, the International Annealed Copper Standard (NBS Handbook 100).
- α20 = 0.00393 /°C at 20 °C, constant-mass coefficient. Resistance is proportional to (234.5 + T); the handbook calls the relation linear to 200 °C.
- Plated PCB copper can have a slightly higher resistivity than annealed wire; treat the result as a lower bound (common practice).
- This is DC resistance. At high frequency skin effect raises it (Steer sec. 3.5).

Sheet resistance makes quick estimates easy: R = Rs × (L / W), the number of squares. For 1 oz copper Rs is 0.49 mΩ/□ at 20 °C and 0.57 mΩ/□ at 60 °C (computed).

### 3.2 Worked examples (computed)

| Run | Temperature | R | Drop and loss |
|---|---|---|---|
| 120 mm × 0.4 mm, 1 oz (300 squares) | 60 °C | 171 mΩ (148 mΩ at 20 °C) | 2 A: 342 mV, 0.68 W |
| 50 mm × 2.8 mm, 1 oz | 40 °C | 9.5 mΩ | 5 A: 47 mV, 0.24 W |

The first case shows why thin traces on a 3.3 V rail matter: 342 mV is 10 % of the rail. Compute the drop at the copper's operating temperature, which is ambient plus the chosen rise.

```
trace_calc.py resistance --length 120 --width 0.4 --copper 1oz --temperature 60 --current 2
```

## 4. Vias: current, resistance and heat

### 4.1 Geometry

The plated barrel is a copper tube of wall thickness t.

| Diameter given | Copper annulus area | Source |
|---|---|---|
| Drilled hole d (plating grows inward) | A = π × t × (d − t) | TI AN-2020 (via thermal resistance) |
| Finished hole d (copper outside it) | A = π × t × (d + t) | NextPCB via calculator |

For a 0.3 mm hole with 18 µm plating the two readings give 24.7 mil² and 27.9 mil², a 13 % difference (computed). `trace_calc.py via` takes either `--drill` or `--finished-hole` and refuses to guess.

Plating: JLCPCB states an average hole plating of 18 µm on its capabilities page (read 11 October 2026). Other fabs differ; pass `--plating`.

### 4.2 Formulas

- Current per via: the IPC-2221 formula on the barrel area, k = 0.048 for a through via and 0.024 for a buried via (NextPCB).
- Resistance: R = ρ × L / A, with L the board thickness or the layer span of a blind via.
- Thermal resistance: θ = L / (k_Cu × A), k_Cu = 4 W/(cm·°C) = 400 W/(m·K) (TI AN-2020). The TI worked example (6 mil drill radius, 0.5 oz plating, 65 mil board) gives 261 °C/W; the script reproduces it.
- N vias in parallel divide R and θ by N. Current does not share evenly between them (NextPCB), so N × the single-via current is an upper bound.

### 4.3 Worked examples (computed, 1.6 mm board)

| Via | Area | R | θ | Current at 10 / 20 °C rise |
|---|---|---|---|---|
| 0.3 mm drill, 18 µm | 0.0160 mm² (24.7 mil²) | 1.73 mΩ | 251 °C/W | 1.35 / 1.83 A |
| 0.3 mm finished hole, 18 µm | 0.0180 mm² (27.9 mil²) | 1.53 mΩ | 222 °C/W | — / 2.00 A |
| 0.2 mm drill, 18 µm | 0.0103 mm² (16.0 mil²) | 2.68 mΩ | 389 °C/W | — / 1.34 A |
| 0.3 mm drill, 25 µm | 0.0216 mm² (33.5 mil²) | 1.28 mΩ | 185 °C/W | — |

- **10 A layer change:** 8 vias of 0.3 mm (drilled, 18 µm) carry 1.25 A each against a 1.83 A capacity at 20 °C; together 0.22 mΩ, 2.2 mV and 22 mW. The plugin's rule is 8–10 vias at 0.3 mm for 10 A (power-and-thermal.md section 3.2).
- **Thermal pad, 4 × 4 array:** 16 vias of 0.3 mm with 25 µm plating give 11.6 °C/W in parallel (computed), inside the 8–12 °C/W range of power-and-thermal.md section 5.3.

```
trace_calc.py via --drill 0.3 --board-thickness 1.6 --temp-rise 20 --count 8 --current 10
trace_calc.py via --drill 0.3 --plating 25um --board-thickness 1.6 --count 16
```

## 5. Controlled impedance: structures and models

### 5.1 Which model the script uses

| Structure | Model | Source | Accuracy |
|---|---|---|---|
| Surface microstrip | Hammerstad & Jensen Z0 and εeff, H&J thickness correction | Steer sec. 3.5; Qucs "Single microstrip line" | εeff 0.2 %, Z0 0.1 % (stated, t = 0); within 0.4 % of a field solve with 1 oz copper (computed) |
| Symmetric stripline | finite-thickness closed form | Steer sec. 3.7 | 1 % for w/(b − t) > 0.05, t/b < 0.025 (stated); 0.7 % up to t/b = 0.08 (computed) |
| Offset stripline | numerical electrostatic solution | own solver, checked against Cohn | within 0.2 % of exact results (tests) and 0.1 % of a finite-difference solve (computed) |
| Grounded CPW | conformal mapping, moduli k1 and k3; Gupta thickness correction on k1 | Qucs "Coplanar waveguides" | within about 3 % of a field solve for gap/h ≤ 1 (computed) |
| Edge-coupled microstrip | Hammerstad & Jensen even/odd modes, Jansen thickness correction | Steer sec. 5.6; Qucs "Parallel coupled microstrip lines" | 1 % (stated, t = 0); Zdiff within about 2 % of a field solve with 1 oz copper (computed) |
| Edge-coupled stripline | numerical solution including copper thickness | own solver; Cohn's exact formulas (Rogers) as check | within 0.2 % of exact results (tests); 0.1 % of a finite-difference solve with 1 oz copper (computed) |

Each result also prints the IPC-2141 closed forms (ADI MT-094; TI LVDS Owner's Manual; AN-905) as a check, and stripline results print Cohn's exact zero-thickness value. A large gap between the main value and a check is a reason to look closer, not to average them.

All elliptic integrals are computed exactly with the arithmetic-geometric mean (NIST DLMF 19.8.5).

### 5.2 Notes on the sources

- The two restatements of the Hammerstad & Jensen coupled-line formulas differ: Steer prints the odd-mode term with u^n(g) and the even-mode exponent with a(u); the Qucs papers print u^−n(g) and a(μ). The Qucs form matched a 2-D finite-difference solve within 0.1 % at w/h = 0.25 and 4; the Steer form was 6 % and 3 % low (computed). The script uses the Qucs form.
- Rogers' edgewise-coupler table lists the thickness of each laminate; the stripline is two laminates thick. With the plane spacing set to twice the listed value, Cohn's formulas reproduce all nine rows to 0.01 dB (computed).
- No primary source with a closed form for offset stripline could be read. The numerical solver replaces it. The common estimate 2 × Z1 × Z2 / (Z1 + Z2) from two symmetric striplines reads high: about +3 % at h2/h1 = 3 and +6 % at 5 (computed).
- Steer's stripline example 1 prints 42.77 Ω; its own formula gives 42.3 Ω for those inputs, and the exact value is 42.5 Ω (computed).

### 5.3 What the models leave out

- Solder mask (section 8.1).
- εr dispersion and loss: the models are quasi-static; give εr at your frequency.
- Stripline between a core and a prepreg of different εr: the models take one εr. Use the fab's solver for mixed builds (common practice).
- CPWG with narrow side grounds or without stitching vias: the model assumes wide grounds tied to the bottom plane.
- A trapezoidal etched cross-section (section 8.4).

## 6. Typical impedance targets

| Interface | Target | Tolerance | Source |
|---|---|---|---|
| USB 2.0 High Speed D+/D− | 90 Ω differential | 81–99 Ω | TI SPRAAR7 (device tables) |
| USB 3.x SuperSpeed | 90 Ω differential (95 Ω on some devices) | 83.7–96.3 Ω (90.25–99.75 Ω) | TI SPRAAR7 |
| PCIe, HDMI TMDS | 100 Ω differential | 90–110 Ω | TI SPRAAR7 |
| Ethernet MDI (PHY to magnetics) | 100 Ω differential | ±10 % | TI SNLA387 |
| Ethernet MII signals | 50 Ω single-ended | ±10 % | TI SNLA387 |
| ESP32 RF feed | 50 Ω | not stated | Espressif hardware design guidelines |
| JLCPCB controlled impedance | as ordered | ±10 % (±5 % on request) | JLCPCB capabilities page |

Take the target from the datasheet of the part you use when it differs; the TI tables above are per device.

## 7. Worked examples on JLCPCB stackups (computed)

Presets: `jlc04161h-7628` (7628 prepreg 0.2104 mm, εr 4.4), `jlc04161h-3313` (0.0994 mm, 4.1), `jlc04161h-2116` (0.1164 mm, 4.16), `jlc04161h-1080` (0.0764 mm, 3.91), all with 0.035 mm outer copper, from jlcpcb.com/impedance. `jlc-2layer-1.6` uses εr 4.5 from the capabilities page and h = 1.53 mm, which is computed (1.6 mm minus two copper layers; JLCPCB does not publish the core).

All values below are **uncoated**. JLCPCB's calculator and stackups-and-routing.md section 7 include mask and give slightly narrower traces.

| Target | Stackup | Structure | Result |
|---|---|---|---|
| 50 Ω | JLC04161H-7628 | microstrip | w 0.372 mm, εeff 3.19, 5.96 ps/mm |
| 50 Ω | JLC04161H-7628 | CPWG, gap 0.15 mm | w 0.307 mm |
| 50 Ω | JLC04161H-7628 | CPWG, gap 0.20 mm | w 0.341 mm |
| 50 Ω | JLC04161H-3313 | microstrip | w 0.175 mm |
| 50 Ω | 2-layer 1.6 mm | microstrip | w 2.83 mm |
| 50 Ω | 2-layer 1.6 mm | CPWG, gap 0.15 / 0.20 mm | w 0.74 / 1.02 mm |
| 90 Ω diff | JLC04161H-7628 | gap 0.15 mm | w 0.283 mm |
| 90 Ω diff | JLC04161H-3313 | gap 0.15 mm | w 0.159 mm |
| 100 Ω diff | JLC04161H-7628 | gap 0.20 mm | w 0.248 mm |
| 100 Ω diff | JLC04161H-3313 | gap 0.20 mm | w 0.135 mm |
| 100 Ω diff | JLC04161H-7628 | width 0.20 mm | gap 0.130 mm (warns: gap below 4 × t) |
| 50 Ω | stripline, h 0.2 mm each side, t 0.0152 mm, εr 4.3 | symmetric | w 0.163 mm |
| 50 Ω | stripline, h1 0.15, h2 0.45 mm, same copper and εr | offset | w 0.179 mm |
| 100 Ω diff | stripline, h 0.2 mm, gap 0.2 mm | edge-coupled | w 0.129 mm |

Comparing with the mask-inclusive table in stackups-and-routing.md: its 0.35 mm 7628 microstrip is 51.7 Ω uncoated here, its 0.30 / 0.20 mm CPWG 53.5 Ω, its 0.255 / 0.15 mm pair 94.0 Ω (computed). So the mask costs roughly 3 % on microstrip and 4–7 % on CPWG and tight pairs, where much of the field runs through the coating.

On a 2-layer 1.6 mm board a 90 Ω edge-coupled microstrip pair needs 0.64 mm traces 0.15 mm apart (computed) and couples strongly; use the coplanar pair in stackups-and-routing.md section 6 or move to 4 layers.

```
impedance_calc.py microstrip --stackup jlc04161h-7628 --target 50
impedance_calc.py cpwg --stackup jlc-2layer-1.6 --s 0.2 --target 50
impedance_calc.py diff-microstrip --stackup jlc04161h-3313 --s 0.15 --target 90
impedance_calc.py diff-microstrip --stackup jlc04161h-7628 --w 0.2 --target 100
impedance_calc.py offset-stripline --h1 0.15 --h2 0.45 --t 0.0152 --er 4.3 --target 50
```

### 7.1 Sensitivity of a 50 Ω line on JLC04161H-7628 (computed, w = 0.372 mm)

| Change | Z0 |
|---|---|
| nominal | 50.0 Ω |
| εr 4.2 / 4.6 | 51.0 / 49.0 Ω |
| h −10 % / +10 % | 46.9 / 52.9 Ω |
| w −10 % / +10 % | 53.0 / 47.4 Ω |

Prepreg thickness dominates. A ±10 % order tolerance is realistic; ±5 % needs the fab to tune width per panel.

## 8. Traps

### 8.1 Solder mask lowers the impedance

Mask (εr 3.8 at JLCPCB, about 0.6 mil over traces and 1.2 mil over laminate and between traces) replaces air above the trace, so microstrip, CPWG and coupled pairs all drop. Polar Instruments' field-solver note AP169 shows about 3 % change in differential impedance from the mask thickness between the traces alone. The scripts model uncoated lines; use them to size and compare, then confirm in the fab's calculator.

### 8.2 εr depends on frequency

Isola 370HR: Dk 4.24 at 100 MHz, 4.17 at 1 GHz, 4.04 at 2 GHz, 3.92 at 5 and 10 GHz. A stripline designed with the 100 MHz value runs about 4 % high at 10 GHz (computed, √(4.24/3.92)). JLCPCB gives no test frequency for its values.

### 8.3 εr depends on the glass style, and the weave causes skew

JLCPCB lists 3.91 for 1080, 4.1 for 3313, 4.16 for 2116, 4.4 for 7628 prepreg and 4.6 for core. Glass and resin have different dielectric constants, so a trace over a glass bundle and one over resin travel at different speeds; in a differential pair this becomes skew and common-mode noise. Intel recommends dense weaves (1078, 1035, 3313, 1067) over sparse ones (106, 1080), or two-ply constructions.

### 8.4 Etched traces are trapezoids

The etched trace is narrower at the top than at the foot (Polar AP123; Altium defines the etch factor as T / [0.5 × (W1 − W2)]). Less copper means a higher impedance than the rectangle the formulas assume. Entering the mean width is common practice; a mean width 17.5 µm narrower than 0.372 mm raises the 7628 line from 50.0 to 51.4 Ω (computed).

### 8.5 A ground pour next to a microstrip turns it into CPWG

A pour one dielectric height away lowers the 7628 microstrip from 50.0 to 48.1 Ω (computed with the CPWG model). Beyond a gap of about h the CPWG model loses accuracy and can even read above the plain microstrip; the script flags that. Keep pours at least 3h away from a microstrip, or design the line as CPWG from the start (stackups-and-routing.md).

### 8.6 Thick copper and tight gaps

Copper side walls add odd-mode capacitance. For 1 oz copper with 0.105 mm traces 0.105 mm apart between planes 0.455 mm apart, the odd-mode impedance is 24 % below Cohn's zero-thickness value (computed with the numerical solver and a finite-difference solve). This is why `diff-stripline` solves numerically. For microstrip pairs, keep the gap above about 4 × t, where Jansen's correction is stated.

### 8.7 Differential delay with thick copper

With 1 oz copper on tight microstrip pairs the script's odd-mode εeff reads high (up to about 18 % against a field solve on a 0.105 / 0.105 mm pair), so the printed differential delay is up to about 9 % long (computed). The impedance is the better-checked number. Length matching inside a pair is unaffected; absolute delay budgets need the fab's solver.

### 8.8 Via drill and finished hole

NextPCB's calculator asks for the "drilled/finished hole diameter" as if the two were the same; they differ by twice the plating. Check what your fab drills for a given finished size, and enter the drill size when unsure (section 4.1).

## 9. Layer-stack advice for controlled impedance

- Put the reference plane on the layer next to the signal and keep it complete under the whole line (Espressif; TI SPRAAR7).
- Route high-speed pairs on the top or bottom layer next to ground; TI does not recommend stripline for them on its processors and asks for at least six layers (SPRAAR7).
- Reference ground, not a power plane. If a split must be crossed, place a stitching capacitor of 1 µF or less at the crossing, and a ground via within 200 mil (5 mm) of every signal via that changes reference layer (SPRAAR7).
- Space pairs at least 5 × W from other pairs and 30 mil (0.76 mm) from other signals (SPRAAR7).
- For Ethernet MDI, keep same-layer ground at least 3 × w from the traces (5 × w preferred) and a continuous ground plane on the layer below (TI SNLA387).
- Choose a thin-prepreg stackup when traces must be narrow: 50 Ω is 0.175 mm on JLC04161H-3313 and 0.372 mm on JLC04161H-7628 (computed). Narrower lines fit BGA and QFN fan-out but lose more to resistance.
- On 2 layers, use CPWG with a row of ground vias along each side (common practice); 50 Ω microstrip on 1.6 mm is 2.8 mm wide.
- Inner layers of a 4-layer JLCPCB build sit on a 1.065–1.265 mm core: use them as planes, not as stripline layers (stackups-and-routing.md recommends SIG / GND / GND / SIG).
- Write the stackup, target impedances and layers into the fabrication notes, and enter the same build in KiCad Board Setup (stackups-and-routing.md).

## 10. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Measured Z0 3–7 % below the script | solder mask, or εr higher at the test frequency | use the fab's mask-inclusive calculator; take εr at your frequency |
| Measured Z0 above the script | over-etch (narrow top), thinner prepreg on the upper side of the tolerance | ask the fab for its etch compensation; order impedance control |
| Fab changed your trace width | normal: impedance control tunes width to the target | accept it; keep spacing rules wide enough for the change |
| `impedance_calc.py` says target not reachable | target outside the width range searched (0.01–20 × h) | change the stackup or structure; check units of h and t |
| CPWG warning "gap too wide" | gap well above h, the line acts as microstrip | use `microstrip`, or a gap below h |
| Differential pair skew at multi-Gb/s | glass weave under one trace | dense glass style or two-ply builds; ask the fab |
| Trace hotter than the IPC-2221 rise | external IPC-2221 value used above a few amps, no plane nearby | use the conservative width or IPC-2152 Table B |
| Rail sags under load | trace resistance at operating temperature | `trace_calc.py resistance` at ambient + rise; widen, add parallel copper, or sense remotely |
| Via group runs hot | too few vias, or current crowding in the first via | about 1 via per amp, clustered at the pad; check with `--current` |

## Corrections to common advice

- **"Internal traces need twice the width of external ones."** That comes from IPC-2221. IPC-2152 found internal and external traces need about the same width (power-and-thermal.md section 2.2).
- **"Any online trace-width calculator is safe for outer layers."** Most use IPC-2221. Above a few amps without a nearby plane the IPC-2152 width is wider, up to about 2.6× at 10 A (power-and-thermal.md Tables A and B).
- **"Z0 = 87/√(εr + 1.41) × ln(5.98h/(0.8w + t)) is good enough."** ADI MT-094 calls it most accurate only between 50 and 100 Ω; AN-905 gives about 3 % only for w ≤ 2h. At w/h = 2 (h 0.21 mm, εr 4.4, 1 oz) it reads 5 % low against a field solve (computed). Use Hammerstad & Jensen.
- **"FR-4 is εr 4.5."** JLCPCB's own materials range from 3.91 to 4.6 depending on glass style, and εr falls with frequency (Isola 370HR: 4.24 to 3.92 from 100 MHz to 10 GHz).
- **"Zdiff = 2 × Z0."** Only for uncoupled traces. On 7628 a 0.2 mm trace alone is 67.9 Ω, but two of them 0.13 mm apart are 100 Ω differential (computed).
- **"Via area is π × t × (d + t), with d the drill."** That form holds for the finished hole. With the drilled diameter the plating sits inside: π × t × (d − t) (TI AN-2020); for 0.3 mm and 18 µm the difference is 13 % (computed).
- **"JLCPCB plates vias to 20–25 µm."** Its capabilities page states an average hole plating of 18 µm (read 11 October 2026).
- **"Solder mask does not affect impedance."** It lowers microstrip and coupled-pair impedance; Polar AP169 shows about 3 % from mask thickness between the traces alone.
- **"Edge-coupled stripline formulas cover 1 oz copper."** Cohn's exact formulas and the IPC forms assume thin copper; with 1 oz copper on tight gaps the odd-mode impedance is much lower (section 8.6).
- **"50 Ω is impossible on a 2-layer board."** A 50 Ω CPWG on 1.6 mm FR-4 is about 1.0 mm wide with a 0.2 mm gap (computed).

## Sources

- https://protoexpress.com/blog/ipc-2221-circuit-board-design
- https://www.nextpcb.com/pcb-via-current-calculator
- https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf
- https://www.ti.com/lit/pdf/snva419
- https://jlcpcb.com/capabilities/pcb-capabilities
- https://jlcpcb.com/impedance
- https://www.analog.com/media/en/training-seminars/tutorials/MT-094.pdf
- https://www.ti.com/lit/pdf/snla187
- https://www.ti.com/lit/pdf/snla035
- https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_(Steer)/03%3A_Planar_Transmission_Lines/3.05%3A_Microstrip_Transmission_Lines
- https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_(Steer)/03%3A_Planar_Transmission_Lines/3.06%3A_Microstrip_Design_Formulas
- https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_(Steer)/03%3A_Planar_Transmission_Lines/3.07%3A_Stripline
- https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_(Steer)/03%3A_Planar_Transmission_Lines/3.08%3A_Co-Planar_Waveguide
- https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_(Steer)/05%3A_Coupled_Lines_and_Applications/5.06%3A_Formulas_for_Impedance_of_Coupled_Microstrip_Lines
- https://qucs.sourceforge.net/tech/node75.html
- https://qucs.sourceforge.net/tech/node77.html
- https://qucs.sourceforge.net/tech/node86.html
- https://www.rogerscorp.com/-/media/project/rogerscorp/documents/advanced-electronics-solutions/english/electrical-design-data/design-equations-for-broadside-and-edgewise-stripline.pdf
- https://www.rogerscorp.com/-/media/project/rogerscorp/documents/advanced-electronics-solutions/english/data-sheets/rt-duroid-5870---5880-data-sheet.pdf
- https://dlmf.nist.gov/19.8
- https://www.ti.com/lit/pdf/spraar7
- https://www.ti.com/lit/pdf/snla387
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/pcb-layout-design.html
- https://www.isola-group.com/wp-content/uploads/data-sheets/370hr.pdf
- https://www.intel.co.uk/content/www/us/en/docs/programmable/683864/current/fiber-weave.html
- https://www.polarinstruments.com/support/cits/AP169.html
- https://www.polarinstruments.com/support/cits/AP123.html
- https://www.altium.com/documentation/altium-designer/pcb-dlg-impedanceformulaeditorimpedance-formula-editor-ad?version=19
