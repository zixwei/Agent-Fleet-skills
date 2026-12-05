# Stackups, placement and routing (rigid boards, 1 to 8 layers)

Use this file to choose a layer count or stackup, floor-plan, route or review a rigid board. Single-sided boards and flex circuits are in `flex-and-single-sided.md`.

Markers: a name in brackets (Espressif, TI, Altium, LearnEMC) is a published source. **(computed)** is a 2D field-solver result, checked against Hammerstad-Jensen to about 2%; verify it in the JLCPCB impedance calculator before ordering. **(common practice)** is widely used without an authoritative source. **(analysis)** is derived from numbers in this file. **Sources disagree:** gives both values and the default to use. **(unverified: reason)** could not be confirmed on a primary page, for the reason given.

## Default rules

1. Use 2 layers for low-speed boards without controlled-impedance nets. Use 4 layers for controlled impedance, USB High Speed, or when emissions margin matters (4 layers radiate roughly 20 dB less than 2).
2. On JLCPCB 4-layer, use the default JLC04161H-7628 build as SIG / GND / GND / SIG, with power routed or poured on the outer layers.
3. Give every signal layer an adjacent, unbroken ground plane. Never route across a split, slot or gap in the reference plane.
4. Use one ground plane. Separate analog and digital by placement, not by cutting the plane.
5. When a signal via changes reference plane, put a ground via within 5 mm (200 mil). Use a pair at each USB layer change.
6. Place connectors and mechanical parts first, on one edge or corner. Keep I/O drivers within 2 cm of their connector.
7. Switching regulators: input capacitor first; shortest, widest hot loop with no vias; small SW node; feedback divider at the IC, away from SW and the inductor.
8. Decouple with the largest value available in the smallest package. Vias right beside the pads, no trace between pad and via, never shared with the IC.
9. Fit at least one bulk capacitor (10–100 µF) per rail where it enters the board.
10. Put the crystal next to the MCU over solid ground, with no vias on the clock traces and no signals under it.
11. Put a 2.4 GHz module at the board edge, antenna overhanging or board cut away around it; no copper on any layer under the antenna (common practice).
12. Power traces: main 3.3 V ≥25 mil (0.64 mm), other rails ≥10 mil (0.25 mm), at least 2 vias per layer change (Espressif).
13. JLC04161H-7628 outer layer: 50 Ω = 0.35 mm microstrip or 0.30 mm CPWG with 0.20 mm gap; 90 Ω differential = 0.22 mm / 0.127 mm gap (computed).
14. USB 2.0: 90 Ω differential ±10%, skew ≤1.27 mm (50 mil), ≤4 vias per line with equal counts, no stubs, no test points. Full Speed on a small board needs no impedance control.
15. Space aggressors (clocks, switch nodes, fast edges) from victims by ≥5H, where H is height above the plane.
16. 90° corners are electrically harmless; still use 135° bends or arcs on USB and RF.
17. No guard traces on outer layers. Any guard trace or ring must be grounded at both ends.
18. Ground every pour; never leave copper floating. Stitch top and bottom pours with vias. Keep pours ≥3H from a 50 Ω microstrip unless it is designed as CPWG.
19. Stitching vias at ≤λ/20: about 7–9 mm for 1 GHz, 3–3.5 mm for 2.4 GHz (computed).
20. Exposed thermal pads: via drill ≤0.3 mm at 1 mm pitch, solid plane connection, vias not tented.
21. Critical nets ≥2X from the board edge (X = height to the return plane); no noisy traces along the edge; ≥3 mm between different planes on one layer.
22. JLCPCB minimums: trace/space 0.10/0.10 mm (1–2 layers), 0.09/0.09 mm (multilayer); via 0.15 mm drill / 0.25 mm pad; copper to routed edge ≥0.2 mm, to V-cut ≥0.4 mm.

## 1. Choosing a layer count

| Layers | Use for | Not for |
|---|---|---|
| 1 | High-volume, cost-driven simple THT circuits; aluminium-core LED and power boards | Fine-pitch SMD, RF, USB, fast edges |
| 2 | Low-speed MCU boards; ESP32 boards with Full Speed USB; simple power boards | 50 Ω microstrip (about 2.8 mm wide on 1.6 mm, impractical; CPWG is the fallback); USB High Speed |
| 4 | Emissions margin, controlled impedance, RF feeds, USB High Speed | — |
| 6 | Three or more routing layers each next to ground; a tight power/ground pair for a low-impedance PDN | — |
| 8 | Dense designs that still need every signal layer next to ground | — |

- **Sources disagree:** All About Circuits gives roughly 20 dB less radiation for 4 layers than 2; TI SZZA009, an old app note, claims a gridded 2-layer board reaches about 95% of 4-layer effectiveness. Default: treat 4 layers as substantially better.
- At prototype quantities 1 and 2 layers usually cost about the same (unverified: JLCPCB's pages state only "from $2 for 5 pcs" across 1–32 layers, October 2026; check the online quote).

## 2. Stackups

General rules:
- Put every signal and power layer next to a closely coupled ground reference (Altium).
- Put power and ground planes together when you want plane capacitance, which needs close spacing: about 0.885·εr/d pF/cm² (d in mm), so 0.25 mm gives about 16 pF/cm² (LearnEMC). Planes more than 0.5 mm apart are "widely spaced".
- No stackup is best for every board (LearnEMC, Hubing).

### 1 layer

No reference layer, so return loops are large. See `flex-and-single-sided.md`.

### 2 layers

| Layer | Contents |
|---|---|
| L1 top | Components, signals, power traces, ground pour stitched to L2 |
| L2 bottom | Solid ground plane; only short jumper traces, never under other signals |

- JLCPCB 2-layer is 1.6 mm FR4; the computed values below assume εr 4.5.
- No splits or gaps in the bottom plane (Altium EMC). Never split it and bridge with a ferrite bead (Altium).
- Keep the bottom ground complete under the MCU, RF section and crystal (Espressif).

### 4 layers

| Layer | A: SIG/GND/GND/SIG (default) | B: SIG/GND/PWR/SIG | C: GND/SIG/SIG/GND |
|---|---|---|---|
| L1 | Components, signals, power pours | Components, signals | Ground (broken by SMD pads), components |
| L2 | GND | GND | Signals |
| L3 | GND | Power plane, power traces, a few signals | Signals |
| L4 | Signals, power pours | Signals (referenced to PWR) | Ground |

**Sources disagree:** Altium calls A "the most popular" and its EMC article prefers it; Espressif recommends B for ESP32-S3; PCBWay calls C "best for EMI". Default: A on JLCPCB's default build.

- **A.** Every signal references ground, so one ground via beside each signal via carries the return. Power pours next to ground planes add HF capacitance; Hartley's measurements favour this (All About Circuits). Altium: a dedicated power plane is "not recommended for EMC… common-mode voltage noise". On JLC04161H-7628 the L2–L3 capacitance is only about 3.8 pF/cm² (computed), so an L3 power plane adds almost nothing.
- **B.** Use when following Espressif's reference layout or distributing several rails on L3. L4 signals reference PWR, so an L1-to-L4 via forces the return to change nets: put a PWR-GND capacitor beside such vias, or keep fast signals on L1 (analysis).
- **C.** Best shielding, but SMD pads break up the outer planes; suits boards with few SMD parts (analysis). Increase the L2–L3 spacing to limit inner-layer crosstalk.

### 6 layers

| Layer | JLC default dielectric below | Default: S-G-S-P-G-S | On JLC default build: S-G-S-G-P-S |
|---|---|---|---|
| L1 | 3313 prepreg 0.0994 mm | SIG | SIG |
| L2 | core 0.55 mm | GND | GND |
| L3 | 2116 prepreg 0.1164 mm | SIG | SIG |
| L4 | core 0.55 mm | PWR | GND |
| L5 | 3313 prepreg 0.0994 mm | GND | PWR |
| L6 | — | SIG | SIG |

**Sources disagree:** there is no consensus on 6 layers.
- Default: S-G-S-P-G-S (PCBWay's preference, Altium "Stackup Basics").
- On the JLC default build L3–L4 are tightly coupled and the planes either side are 0.55 mm away. Use L3/L4 as a PWR/GND pair or reference an L3 signal to GND on L4; never put signals on both (computed analysis). S-G-S-G-P-S, a LearnEMC variant, does this; keep the fastest signals on L1 and L3, since L6 references power (analysis).
- S-G-P-S-G-S (Altium 6-layer guide) needs outer dielectrics ≤10 mil and L3 power close to L2 ground; the JLC default build has 0.55 mm there (analysis).
- Altium's EMC article: S-G-S-S-G-S with power routed, or S-G-P-P-G-S for a low-impedance PDN.
- Never use S-P-S-S-G-S ("the worst", Altium).

### 8 layers

Default S-G-S-P-G-S-G-S (Altium; PCBWay calls it "the best stack-up method"):

| L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 |
|---|---|---|---|---|---|---|---|
| SIG | GND | SIG | PWR | GND | SIG | GND | SIG |

Never use S-S-G-S-S-P-S-S. JLCPCB 8-layer dielectric thicknesses are not listed here; read them from the JLCPCB impedance calculator.

### JLCPCB standard stackups

JLC04161H builds are 1.6 mm 4-layer boards with the same prepreg either side of a central core. The default build has 35 µm (1 oz) outer and 15.2 µm (0.5 oz) inner copper; 0.5 oz is the JLCPCB inner-layer default.

| Build | Prepreg each side (Dk) | Core (Dk) |
|---|---|---|
| JLC04161H-7628 (default) | 0.2104 mm (4.4) | 1.065 mm (4.6) |
| JLC04161H-3313 | 0.0994 mm (4.1) | 1.265 mm (not listed) |
| JLC04161H-2116 | 0.1164 mm (4.16) | not listed |
| JLC04161H-1080 | 0.0764 mm (3.91) | not listed |

The JLC default 6-layer build is, top to bottom: 0.0994 mm (3313) / 0.55 mm core / 0.1164 mm (2116) / 0.55 mm core / 0.0994 mm (3313). Choose a thinner-prepreg 4-layer build when you need narrower controlled-impedance traces (section 7).

**KiCad:** enter the build in Board Setup > Board Stackup > Physical Stackup (copper layer count, dielectric thickness and εr, copper thickness, board thickness 1.6 mm). Tick "Impedance controlled" when ordering it.

## 3. Ground and return paths

- **Splits.** Never route over a plane split or gap. If unavoidable, put stitching capacitors of ≤1 µF across the split at the crossing (TI SPRAAR7).
- **Voids and edges.** Keep high-speed traces ≥1.5× trace width from plane voids and ≥90 mil (2.3 mm) from the plane edge (TI SPRAAR7).
- **Layer changes.** Put ground stitching vias symmetrically within 200 mil (5 mm) of the signal via (TI); Espressif uses a pair of ground return vias at each USB transition. On SIG/GND/GND/SIG one ground via suffices. When the reference changes from GND to PWR, put a PWR-GND capacitor next to the via.
- **Analog and digital.** "Always preferable to use only one ground plane", partitioned into analog and digital sections, with each signal over its own section (TI SLYT512). If you must split, join the planes at one bridge and route only across it. Tie an ADC's AGND and DGND pins to analog ground, never overlap split planes, keep the inter-plane voltage under 300 mV, and with several converters join the planes under all of them (ADI, "Staying Well Grounded").
- **Stitching spacing. Sources disagree:** Altium's documentation gives at most λ/10 and also "preferably λ/20" of the highest significant frequency. Default: λ/20, which in FR4 is about 7–9 mm at 1 GHz and 3–3.5 mm at 2.4 GHz (computed). Via fences shield well only at spacing well under λ/2; wide spacing can resonate (Altium).
- **Board edges.** Route critical nets ≥2X from the edge, X being the trace-to-return distance. Leave ≥3 mm between planes on the same layer. Never run noisy traces along the edge (LearnEMC, TI SZZA009). Edge stitching plus outer ground planes forms a Faraday cage (All About Circuits).

## 4. Placement and floor planning

Place in this order.

1. **Outline and connectors.** Fix the outline, mounting holes and connectors from the enclosure. Put connectors on one edge or corner and keep high-frequency circuits out of the area between them. Keep I/O drivers within 2 cm of their connector and other parts ≥2 cm from I/O nets (LearnEMC). Put ESD protection at the input (Espressif).
2. **RF module.** Put the PCB antenna outside the board edge, or its feed at the edge with the board cut away on both sides and below; never put the module mid-board. Put dense ground and stitching vias around the module. Keep UART, test points and headers away from the antenna. Allow ≥15 mm enclosure clearance all round; Espressif gives no numeric base-board keep-out, only a figure (Espressif). **KiCad:** a rule area on all copper layers forbidding tracks, vias and zones under the antenna.
3. **Critical parts.** Keep parts that talk only to each other close together (LearnEMC).
   - **Crystal:** as close as possible to the MCU (ST AN2867) but ≥2.0 mm from the chip's clock pins; complete ground under it, no signals under it, ground copper on both sides (Espressif). TI SZZA009 (old) keeps unrelated parts ≥1 in away. **Sources disagree:** ST wants a dedicated oscillator ground island tied to the nearest MCU ground; Espressif wants a solid plane. Default: solid plane; use the island only when following ST's layout for an STM32.
   - **Switching regulator** (TI SLYT614, LM61495, ADI RAQ-164): input capacitor first, closest to VIN and PGND; short, wide hot loop with no vias in power connections; small SW node copper; inductor close; feedback divider at the IC, away from SW and the inductor; one thermal via per amp under the IC. **Sources disagree:** ADI wants solid ground even under the inductor and LM61495 a solid L2 ground; TI SLYT614 separates PGND and AGND, joined at the exposed pad. Default: solid ground unless the regulator datasheet says otherwise.
4. **Decoupling.** Place each IC's capacitors right after the IC, before routing (section 5).
5. **Analog and digital zones.** Separate areas over the one ground plane (section 3).
6. **Thermal parts.** Exposed pads: via drill ≤0.3 mm at 1 mm pitch, solid plane connection with no relief spokes, no mask tenting on those vias (TI SLOA120). **KiCad:** pad or zone connection "Solid".
7. **Assembly, test and DFM:**

| Item | Rule | Source |
|---|---|---|
| Fiducials | 1.0 mm pad, 2.0 mm mask opening, ≥3.35 mm from edge, 3 in an L | JLCPCB |
| Rails | Standard PCBA needs rails and fiducials; Economic PCBA does not | JLCPCB |
| SMD to edge, no rails | ≥125 mil (3.2 mm), fab-dependent | Altium DFA |
| Copper to edge | ≥10 mil (Altium); JLCPCB ≥0.2 mm routed, ≥0.4 mm V-cut | Altium, JLCPCB |
| Orientation | Consistent part orientation and pin-1 position | Altium DFA |
| Test points | 1.0 mm pad (0.9 mm acceptable); 2.54 mm pitch (1.27 mm possible); ≥5 mm from parts taller than 5 mm; none on high-speed pairs | PCBCart, TI |
| Silkscreen | ≥0.15 mm line, ≥1.0 mm text height | JLCPCB |

## 5. Decoupling

- **Values.** Classic: 0.01–0.1 µF X7R at the pins plus 10–100 µF bulk within about 2 in (ADI MT-101). Bulk 1–10× the total HF capacitance, at least one per rail where it enters the board (LearnEMC). Use the largest value in the smallest package; two equal capacitors beat one of double value.
- **Sources disagree:** TI datasheets (for example LM61495) still say "100 nF + 10 nF + 1 nF, smallest closest"; Bogatin, Smith and Sandler ("Myth of Three Capacitor Values") and LearnEMC show HF performance is set by mounting inductance, and mixed values create anti-resonance peaks. Default: one value per rail, smallest package (lowest ESL) closest.
- **Mounting.** "Never use traces." Put a via right next to each pad, the two vias close together; four vias give almost half the inductance of two. Mount on the face nearest the planes. Never share vias with the IC (LearnEMC). Alternating power/ground via patterns cut the capacitor count by about 3× (In Compliance, Archambeault).
- **Location.** Not critical with planes under about 10 mil apart (LearnEMC, Hubing). It matters with routed power traces or widely spaced planes, which every JLCPCB 4-layer build has; then put the local capacitor at the pins that connect to the more distant plane.
- **Numbers.** Trace inductance about 5–7 nH/in. Plane spreading inductance about 32 pH per square per mil of spacing.
- **Sources disagree:** Altium gives MLCC mounting inductance as about 3–3.5 nH; Bogatin shows under 1 nH (0.62 nH measured) with good mounting. Default: assume 3–3.5 nH unless vias sit beside the pads over close planes.
- **Power entry.** Pi filter: ferrite bead on +V only (not ground), 0.01–0.1 µF inside, about 1000 pF outside (TI SZZA009). Cable I/O filter capacitors around 470 pF.

## 6. Trace routing

### Widths by purpose

| Purpose | Width | Source |
|---|---|---|
| Main 3.3 V | ≥25 mil (0.64 mm) | Espressif |
| Other rails | ≥10 mil (0.25 mm) | Espressif |
| Switcher hot loop / SW node | Short and wide, no vias / as small as possible | TI |
| General signals | ≥ JLCPCB minimum (0.10 mm on 1–2 layers, 0.09 mm multilayer); no sourced preferred width | JLCPCB |
| 50 Ω, 90 Ω differential | Section 7 | computed |
| Higher current | KiCad Calculator Tools > Track Width; no vetted table here | — |

**KiCad:** define net classes (Default, Power, USB, RF50) in Board Setup > Design Rules > Net Classes with track width, clearance, via size and differential pair width/gap, and assign nets by pattern.

### Spacing, corners, guard traces

- **Sources disagree:** the 3W rule is challenged; LearnEMC scales spacing with height to the plane (H). NXP uses ≥4h, TI 5W between pairs and 30 mil (50 mil for clocks), the JLCPCB blog ≥5H from aggressors. Default: ≥5H aggressor to victim, TI's numbers for high-speed pairs. Spacing alone can get near-end crosstalk under 1% (Signal Integrity Journal).
- 90° corners matter only above about 50 Gbps (LearnEMC); a 20-mil trace is "transparent below 25 GHz" (Signal Integrity Journal). **Sources disagree:** TI, NXP and Espressif still require ≥135° bends or arcs on USB and RF. Default: do it on USB and RF, since it costs nothing.
- Guard traces are almost useless in microstrip and worse if open; they help only in stripline with both ends shorted to the return (Signal Integrity Journal, LearnEMC). A thin pour finger beside a trace is a guard trace: remove it or stitch both ends (analysis). A grounded crystal guard ring is fine (ST AN2867).

### Length matching and timing

| Item | Value | Source |
|---|---|---|
| Delay, microstrip / stripline | About 150 ps/in (5.9 ps/mm) / 171 ps/in (6.7 ps/mm) | Altium |
| Delay, JLC04161H-7628 outer | 6.1 ps/mm | computed |
| Terminate when | Line delay > half the edge time | LearnEMC |
| Length for a 2 ns edge | About 165 mm | computed |

Bus rules (common practice, computed timing):
- I2C: no matching.
- SPI to 80 MHz, HUB75 or parallel buses to about 25 MHz: 1 ns of skew is about 165 mm of trace, so no matching on small boards. Group the clock with its data and fit 22–33 Ω source series resistors. For HUB75 add buffers at the connector and plenty of ribbon ground pins.
- Never apply DDR matching rules to these buses.

### Differential pairs and USB 2.0

- Name nets with matching suffixes (`USB_D+`/`USB_D-` or `_P`/`_N`) so KiCad pairs them; route with Route > Differential Pair.
- Keep pairs over unbroken ground, ≥1.5× width from voids and ≥2.3 mm from plane edges, 5W between pairs (TI).

| USB 2.0 rule | Value | Source |
|---|---|---|
| Impedance | 90 Ω differential, ±10% (81–99 Ω) | TI, Espressif |
| Intra-pair skew | ≤50 mil (1.27 mm) | TI |
| Vias | ≤4 per line, same count on both; stubs under 15 mil | TI |
| Stubs, test points | None | TI |
| Length | TI guidance 4–12 in | TI |
| Layer change | Pair of ground return vias | Espressif |
| eUSB2 compatibility | 85 Ω | NXP |
| 2-layer coplanar pair | 9.5 mil trace, 5 mil gap, 5 mil to ground ≈ 90 Ω | Altium |

- **Sources disagree:** NXP and the JLCPCB blog allow ±15%. Default: ±10%.
- **Sources disagree:** NXP gives both 50 and 20 mil skew; Altium's 100 ps budget allows about 0.6 in. Default: 1.27 mm, 0.5 mm (20 mil) when easy.
- **Full Speed (12 Mbps):** critical length about 2.4–6 in, so impedance control is optional on small boards. ESP32-S2/S3 native USB is Full Speed only (not source-checked).
- **High Speed (480 Mbps):** apply the whole table with controlled impedance and 135° bends or arcs.

### RF feed and crystals

- RF trace: 50 Ω on the outer layer, no vias, 135° bends or arcs, dense ground vias alongside, π (CLC) matching network at the pin, all layers cleared under the u.FL/IPEX connector (Espressif).
- Crystal traces: short, no vias, ground copper beside and solid ground below (Espressif, ST AN2867).
- Minimise vias on high-speed nets; each layer change loses energy and complicates the return (LearnEMC).

**KiCad custom rules** (Board Setup > Design Rules > Custom Rules; check syntax in that panel's help):

```
(version 1)
(rule "USB skew" (condition "A.hasNetclass('USB')") (constraint skew (max 1.27mm)))
(rule "USB vias" (condition "A.hasNetclass('USB')") (constraint via_count (max 4)))
```

## 7. Impedance-controlled trace dimensions (JLCPCB)

All values **computed** for outer layers: 1 oz copper, 15 µm solder mask at εr 3.8, rectangular trace. JLCPCB tolerance is ±10%. Verify in the JLCPCB impedance calculator and use its result if it differs.

| Stackup | 50 Ω microstrip | 50 Ω CPWG (trace / gap) | 90 Ω differential (width / gap) |
|---|---|---|---|
| JLC04161H-7628 | 0.35 mm (0.37 without mask) | 0.30 / 0.20 mm | 0.22 / 0.127, 0.255 / 0.15, 0.295 / 0.20 mm |
| JLC04161H-3313 | 0.16 mm | — | 0.12 / 0.10, 0.134 / 0.127, 0.147 / 0.15 mm |
| JLC04161H-2116 | 0.19 mm | — | 0.15 / 0.127 mm |
| JLC04161H-1080 | 0.12 mm | — | 0.11 / 0.127 mm |
| 2-layer 1.6 mm (εr 4.5 assumed) | About 2.8 mm (impractical) | 0.90 / 0.20, 1.1 / 0.25, 0.66 / 0.15 mm | Use the Altium coplanar pair (section 6) |

- Cross-checks on 7628: LibreCAL used CPWG 0.30 / 0.18 mm (0.34 / 0.20 proposed); EEVblog measured 0.33 mm trace / 0.508 mm gap as 50 Ω.
- A ground pour 1H from a 50 Ω microstrip on 7628 drops it to about 46 Ω, 2H to about 49 Ω, and ≥3H changes it by under 1% (computed).
- JLC default 6-layer outer layers sit on 3313 prepreg; start from the 3313 row and verify (analysis).
- No stripline values here: use the JLCPCB calculator or KiCad Calculator Tools > Transmission Lines.

## 8. Vias

| Item | Value | Source |
|---|---|---|
| JLCPCB minimum | 0.15 mm drill / 0.25 mm pad | JLCPCB |
| Thermal pad | Drill ≤0.3 mm at 1 mm pitch, not tented | TI SLOA120 |
| Switcher thermal | One per amp under the IC | TI |
| Power layer change | At least 2 | Espressif |
| Decoupling | Beside each pad; 4 vias ≈ half the inductance of 2 | LearnEMC |
| High-speed | Minimum count; stub under 15 mil | LearnEMC, TI |
| Return at layer change | Ground via within 5 mm (200 mil) | TI |

- **Size.** No sourced default beyond the minimum; check the JLCPCB capability page for small-via pricing.
- **Inductance.** A 1.6 mm through-via is about 1.2 nH (a reader's calculation on Johnson's site). Never use per-length rules such as "2.5 pH/mil": Cadence calls it incorrect, and Johnson notes it depends on where the return current flows.
- **Via-in-pad.** Sourced only for thermal pads. For fine-pitch signal pads, ask the fab about filled and capped vias.
- **Tenting.** Never tent thermal-pad vias; otherwise follow the fab default. **KiCad:** Board Setup > Solder Mask/Paste, per-via overrides in via properties.
- **Current.** No vetted figure here; use KiCad Calculator Tools > Via Size and parallel vias.

## 9. Copper pours

- **Ground them.** Never leave a pour floating (Altium).
- **2-layer boards.** Solid ground on the bottom, ground pour on top, tied with vias. Never route across a gap between pour sections (Altium).
- **Islands and fingers.** Tie each ground fill at two or more points; a fill tied at one point is only a shield (TI SZZA009). Remove islands you cannot stitch and thin fingers (they act as guard traces). **KiCad:** zone "Remove islands" = Always or Below area limit.
- **Impedance lines.** Keep pours ≥3H from 50 Ω microstrip unless designed as CPWG (section 7).
- **Thermal reliefs.** Exposed thermal pads connect solid (TI SLOA120). No sourced rule for ordinary pads; keep KiCad's zone default (thermal reliefs).
- **Spacing.** ≥3 mm between different pours on one layer; stitching vias at ≤λ/20 (section 3).
- **Thieving.** Not covered by these sources; ask the fab before adding thieving or balancing copper.
- **Antenna.** Never pour under a PCB antenna (common practice).

## 10. EMC rules of thumb

Most EMC rules are above: continuous returns (section 3), connectors on one edge and small switcher loops (section 4), entry and cable filtering (section 5). Also:
- Prefer ground planes with power pours over a dedicated power plane (Altium EMC).
- The 20H rule is unsupported by evidence (one measured study, Hubing and Shim 2001, found slightly higher radiation); do not pull power planes back for it. Details in `pcb-design/references/emc-design-and-precompliance.md` section 3.1.
- Stitch the board edge when outer ground planes are present (All About Circuits).
- Terminate lines whose delay exceeds half the edge time; 22–33 Ω source resistors on fast clocks and parallel buses (common practice).

## Sources

- https://resources.altium.com/p/how-to-choose-stackup-for-emc-design
- https://resources.altium.com/p/siggndsig-pwrgnd-stackups-will-work-4-layer-pcbs
- https://resources.altium.com/p/pcb-stackup-basics
- https://resources.altium.com/p/6-layer-pcb-design-guidelines-pcb-design
- https://resources.altium.com/pcb-design-blog/understanding-ground-planes-in-your-two-layer-pcb
- https://resources.altium.com/p/when-does-decoupling-capacitor-location-matter-pcb
- https://resources.altium.com/p/copper-pour-and-stitching-do-you-need-them-pcb-layout
- https://resources.altium.com/p/routing-requirements-usb-20-2-layer-pcb
- https://resources.altium.com/p/what-is-propagation-delay
- https://resources.altium.com/p/dfa-guidelines-efficient-pcb-design
- https://altium.com/documentation/altium-nexus/via-stitching-via-shielding-pcb
- https://www.allaboutcircuits.com/technical-articles/common-layer-stack-ups-for-a-four-layer-board/
- https://www.pcbway.com/blog/PCB_Design_Layout/Stack_up_Design_in_PCB.html
- https://learnemc.com/qotw-200713
- https://learnemc.com/qotw-231225
- https://learnemc.com/emc-design-myths
- https://scholarsmine.mst.edu/faculty_work/1604 (Hubing and Shim, 20-H Rule Modeling and Measurements, 2001)
- https://learnemc.com/other-good-emc-design-guidelines
- https://learnemc.com/decoupling-for-boards-with-widely-spaced-planes
- https://learnemc.com/decoupling-for-boards-with-closely-spaces-power-planes
- https://learnemc.com/decoupling-for-boards-without-power-planes
- https://www.ti.com/lit/an/spraar7j/spraar7j.pdf
- https://www.ti.com/lit/an/szza009/szza009.pdf
- https://ti.com/lit/pdf/SLYT512
- https://www.ti.com/lit/an/slyt614/slyt614.pdf
- https://ti.com/document-viewer/LM61495/datasheet/GUID-72D0C9F1-92AA-4080-A349-82027E96E79B
- https://ti.com/lit/pdf/sloa120
- https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf
- https://www-cce.cldnet.analog.com/media/en/analog-dialogue/volume-46/number-2/articles/staying_well_grounded.pdf
- https://www.analog.com/en/resources/analog-dialogue/raqs/raq-issue-164.html
- https://nxp.com.cn/docs/en/application-note/AN13462.pdf
- https://www.raltron.com/webproducts/technical/technical_notes/Oscillator-design-guide-for-STM8S-STM8A-and-STM32-microcontrollers-ST-MICRO-1.pdf (ST AN2867, older revision)
- https://signalintegrityjournal.com/articles/1589-the-myth-of-three-capacitor-values
- https://www.signalintegrityjournal.com/articles/2104-should-worry-about-90-degree-bends-in-circuit-board-traces
- https://www.signalintegrityjournal.com/articles/1341-guard-traces-love-them-or-leave-them
- https://incompliancemag.com/decoupling-capacitor-design-on-pcbs-to-minimize-inductance-and-maximize-emi-performance/
- https://incompliancemag.com/evaluation-of-emc-emissions-and-ground-techniques-on-1-and-2-layer-pcbs-with-power-converters-part6/
- https://www.sigcon.com/Pubs/news/6_04.htm
- https://resources.system-analysis.cadence.com/blog/msa2021-is-there-a-via-inductance-rule-of-thumb
- https://jlcpcb.com/impedance
- https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator
- https://jlcpcb.com/capabilities/pcb-capabilities
- https://jlcpcb.com/ (FR-4 "from $2.00 / 5 pcs" for 1–32 layers, October 2026)
- https://jlcpcb.com/pcb-fabrication/fr4-pcb (no per-layer price list, October 2026)
- https://jlcpcb.com/capabilities/pcb-assembly-capabilities
- https://jlcpcb.com/blog/fiducial-marks
- https://jlcpcb.com/blog/differential-pairs-pcb-practices
- https://www.eevblog.com/forum/manufacture/jlc-pcb-stackup-layer-spacing
- https://github.com/jankae/LibreCAL/pull/8
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html
- https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
- https://www.pcbcart.com/article/content/test-point-design-ict-fp.html
