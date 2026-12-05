# JLCPCB DFM and assembly reference

Use this file when you set design rules for a board that JLCPCB will make and assemble, prepare its production files, or review an order before it is placed. Values are for rigid FR-4 from JLCPCB's capabilities and help pages. JLCPCB revises these pages often: every price below is as of October 2026, recheck before quoting.

Markers used below:

- **(varies)**: depends on an option, or JLCPCB's own pages contradict each other.
- **(common practice)**: general PCB practice that JLCPCB's pages do not state; treat it as practice.
- **(analysis)**: reasoning from the JLCPCB or datasheet text named in the same line.

## 1. Starting rule set for KiCad

Set these in Board Setup before routing. The minimums are JLCPCB's limits for a 2-layer, 1 oz board; the "use" column leaves margin.

| Rule | JLCPCB minimum | Use by default |
|---|---|---|
| Track width | 0.10 mm | 0.25 mm signal; neck down to 0.15 mm only at fine-pitch pads |
| Clearance | 0.10 mm | 0.2 mm |
| Via (hole / diameter) | 0.15 / 0.25 mm (extra cost) | 0.3 / 0.45 mm or larger (free) |
| Via-to-track | 0.2 mm | 0.2 mm |
| PTH component hole | 0.15 mm | ≥0.5 mm |
| NPTH | 0.50 mm | ≥0.50 mm |
| Annular ring, component PTH | 0.18 mm | 0.25 mm |
| Hole-to-hole | 0.2 mm (via), 0.45 mm (pad) | same |
| Copper to board edge | 0.2 mm routed, 0.4 mm V-cut | more for pours where room allows (common practice) |
| Silkscreen line / text height | 0.15 mm / 1.0 mm | same, stroke ≥ height / 6 |
| Silk to pad | 0.15 mm | 0.15 mm |
| Solder mask dam | 0.10 mm (green, 1 oz) | 0.13 mm if black or white |

The annular ring figures apply to plated component holes; vias follow the via diameter rule in section 3 (common practice).

Worked examples from the project boards:

| Board | Net classes (track / clearance, via) |
|---|---|
| ESP32-S3 template, 2 or 4 layers | Default 0.25 / 0.2; Power 0.8 mm, via 0.8 / 0.4; 3V3 and VBUS 0.5 mm, via 0.6 / 0.3; USB 0.2 / 0.2, via 0.6 / 0.3; 0.15 mm neck-down at fine-pitch pads |
| Mixed 5 V / 230 V controller, 2 layers, 190 × 95 mm | Default 0.3 / 0.2; vias 0.8 / 0.4; panel 5 V 2.0 mm; 230 V class 2.0 mm with 2.5 mm clearance plus an 8 mm fence around the mains copper |

The template sizes each class track to fit the pads it ends on: the USB-C VBUS pads are 0.6 mm wide with 0.2 mm gaps, so VBUS gets 0.5 mm, not the 0.8 mm power width.

## 2. Copper: trace and space

| Parameter | 1–2 layers | 4–6+ layers |
|---|---|---|
| Minimum trace / space, 1 oz | 0.10 / 0.10 mm (4 / 4 mil) | 0.09 / 0.09 mm (3.5 / 3.5 mil) |
| Minimum trace / space, 2 oz | 0.16 / 0.16 mm | 0.15 / 0.15 mm |
| Outer copper | 1, 2, 2.5, 3.5, 4.5 oz | 1 or 2 oz |
| Inner copper | not applicable | 0.5 oz (default), 1, 2 oz |
| Annular ring, 1 oz | 0.25 mm recommended, 0.18 mm absolute minimum | 0.20 mm recommended, 0.15 mm absolute minimum |

Heavier copper widens the minimum trace and space and needs a wider mask dam (section 6). Copper above 1 oz adds cost and lead time (common practice; check the quote).

## 3. Drills, vias and slots

| Parameter | Value |
|---|---|
| Via minimum hole / diameter | 0.15 / 0.25 mm |
| Via diameter | hole + 0.1 mm minimum, hole + 0.15 mm preferred |
| PTH range | 0.15–6.3 mm (1-layer boards from 0.3 mm) |
| PTH tolerance | +0.13 / −0.08 mm |
| Recommended PTH | ≥0.5 mm |
| NPTH minimum | 0.50 mm |
| Hole-to-hole | 0.2 mm (vias), 0.45 mm (pads) |
| Plated slot width | ≥0.5 mm (2-layer), ≥0.35 mm (multilayer); length ≥2× width |
| Non-plated slot width | ≥1.0 mm |

### Free and extra-cost vias (varies)

| Via | Cost |
|---|---|
| 0.1 mm hole (for example 0.1 / 0.2 mm) | extra; needs board ≤1 mm thick and ENIG or OSP finish |
| 0.15 mm hole | extra |
| 0.2–0.25 mm hole with diameter <0.45 mm | extra |
| 0.2 / 0.45 mm or 0.3 / 0.45 mm | free; the preferred minimum hole is 0.2 mm |

Footprints can carry hidden small vias. The KiCad `RF_Module` footprints for ESP32-S3-WROOM-1 and -1U have 0.2 mm drills in the ground pad; both project boards patch them to 0.3 mm drill with 0.6 mm pads. Check every footprint with thermal vias (modules, QFN, power ICs) for vias in the extra-cost range before you order.

PTH tolerance (+0.13 / −0.08 mm) means a finished hole can come out up to 0.08 mm smaller than drawn: size component holes from the lead's maximum diameter with margin (common practice).

## 4. Clearances

| Between | Minimum |
|---|---|
| Via and track | 0.2 mm |
| Pad and track | 0.1 mm |
| PTH and track | 0.28 mm (0.35 mm recommended) |
| SMD pad and SMD pad | 0.15 mm |
| Copper and routed edge | 0.2 mm |
| Copper and V-cut line | 0.4 mm |
| Mask opening and neighbouring trace | 0.09 mm |

## 5. Board thickness and finishes

| Parameter | Value |
|---|---|
| Standard thicknesses | 0.4, 0.6, 0.8, 1.0, 1.2, 1.6, 2.0 mm |
| Thickness tolerance | ±10 % (≥1 mm boards), ±0.1 mm (thinner) |
| Maximum thickness | Sources disagree: the capabilities page gives a 0.4–4.5 mm range, the FAQ says 3.2 mm. Default: stay on the standard list above; confirm on the order page before designing anything thicker. |

Default to 1.6 mm (common practice). The named JLC impedance stackups (section 8) are 1.6 mm, and Economic PCBA accepts only 0.8–1.6 mm.

Finishes: JLCPCB requires ENIG or OSP for 0.1 mm vias. General guidance (common practice): HASL (leaded or lead-free) is the cheapest; choose ENIG for flat pads under fine-pitch ICs, QFN and BGA. Check the quote for price and for any finish limits on Economic PCBA, whose quantity range depends on colour and finish (varies).

## 6. Solder mask and silkscreen

### Solder mask

- JLCPCB produces mask openings **1:1 from the Gerber**. It does not add expansion, so set the expansion you want in KiCad (Board Setup, Solder Mask/Paste, or per pad).
- Keep ≥0.09 mm from any mask opening to a neighbouring trace.
- Between two pads, a mask dam survives only if the pad gap is at least the dam width plus twice the expansion. Otherwise the two openings merge and the pads share one window (common practice). Check this on fine-pitch ICs.

| Mask colour / copper | Minimum dam |
|---|---|
| Green, red, yellow, blue, purple, 1 oz | 0.10 mm |
| Black, white | 0.13 mm |
| 2 oz copper | 0.20 mm |

Choose green when the board carries fine-pitch parts and the colour is not a product requirement (common practice; follows from the dam table).

### Silkscreen

| Parameter | Minimum |
|---|---|
| Line width | 0.15 mm |
| Text height | 1.0 mm |
| Stroke : height | 1 : 6 (1.0 mm text needs about 0.17 mm stroke) |
| Pad to silkscreen | 0.15 mm |

## 7. Via covering and via-in-pad

| Option | Limits | Typical use (common practice) |
|---|---|---|
| Untented | none | test access through a via |
| Tented | hole ≤0.4 mm ideal, ≤0.5 mm maximum; larger holes may not be fully covered | signal vias; JLCPCB calls tenting its general, most commonly used option, to keep solder off vias and splatter off pads |
| Ink-plugged | hole ≤0.5 mm; not in pads; not within 0.35 mm of a PTH pad | vias near SMD pads |
| Epoxy-filled and capped | | via-in-pad |
| Copper-paste-filled and capped | hole ≤0.5 mm | via-in-pad, thermal |

POFV (plated-over filled via) for via-in-pad:

| Layer count | POFV |
|---|---|
| 2 layers | not offered |
| 4 layers | charged |
| 6–20 layers | free |

POFV vias use a 0.2–0.5 mm hole (for example 0.3 / 0.45 mm) and must sit >0.45 mm from other through-holes.

Rules (from JLCPCB's via-covering page, updated 9 September 2026, unless marked):

- Tent signal vias (≤0.4 mm hole ideal, 0.5 mm at most).
- Never leave open vias in SMD pads: solder can flow into untented vias during assembly. For via-in-pad use epoxy-filled or copper-paste-filled and capped vias, which JLCPCB lists for vias in pads and under BGAs because the surface comes out flat. Otherwise keep vias off the pads with a mask web between them (common practice); a via closer than 0.35 mm to a through-hole pad cannot be ink-plugged.
- On 2-layer boards, where POFV is not offered, thermal vias inside a module or QFN ground pad are still common; tent them on the bottom side to limit solder wicking (common practice).

## 8. Impedance control and stackups

- Offered on 4+ layers at **no extra charge**. Tolerance ±10 % standard, ±5 % on request (varies).
- Named 1.6 mm stackups: JLC04161H-xxxx (4-layer) and JLC06161H-xxxx (6-layer).

| 4-layer stackup | L1–L2 prepreg thickness | Prepreg Er |
|---|---|---|
| JLC04161H-7628 (also the "no requirement" default) | 0.2104 mm | 4.4 |
| JLC04161H-2116 | 0.1164 mm | 4.16 |
| JLC04161H-3313 | 0.0994 mm | 4.1 |
| JLC04161H-1080 | 0.0764 mm | 3.91 |

JLC04161H-7628: core 1.065 mm (Er 4.6), 1 oz outer, 0.5 oz inner.

Thin-prepreg stackups put the reference plane closer, so 50 Ω single-ended and 90 Ω differential traces come out narrower and easier to route. Use JLCPCB's impedance calculator with the chosen stackup to get the track width and gap, and name the stackup in the order (common practice).

The ESP32-S3 template's 4-layer option uses JLC04161H-7628 with In1 and In2 both GND (signal / GND / GND / signal), power routed as tracks.

## 9. Castellated holes

| Parameter | Value |
|---|---|
| Hole diameter | ≥0.5 mm |
| Hole to hole | ≥0.5 mm |
| Hole to board edge | ≥1 mm |
| Board size / thickness | ≥10 × 10 mm, ≥0.6 mm thick |
| Economic PCBA | not available |

## 10. Outline and panelisation

| Parameter | Value |
|---|---|
| Routing tolerance | ±0.2 mm |
| V-cut panel size | 70 × 70 to 475 × 475 mm |
| V-cut tolerance / groove | ±0.4 mm, 25° groove |
| Mouse-bites: board spacing | 1.6 or 2 mm |
| Mouse-bites: holes | 0.5–0.8 mm diameter at 0.2–0.3 mm spacing |
| Tooling edge | ≥3 mm (5 mm for SMT) |
| Breakaway tab | ≥4 mm (5 mm with mouse bites) |
| PCBA panel size | ≤250 × 250 mm (both tiers) |

Rules:

- Panelise when ordering more than 30 boards.
- Economic PCBA accepts mouse-bite panels only. Standard accepts mouse-bites or V-cut.
- V-cuts run as straight lines across the whole panel, so boards with irregular outlines, slots open to the edge, or overhanging parts (module antennas, USB-C mouths, terminal blocks) need mouse-bites or a routed panel (common practice).
- Keep copper ≥0.4 mm from a V-cut line and ≥0.2 mm from a routed edge.

## 11. Assembly: Economic or Standard

| | Economic | Standard |
|---|---|---|
| Layers / thickness | 2, 4, 6 / 0.8–1.6 mm | 1–32 / any |
| Sides | single-sided only | single or double |
| Board size | 10 × 10 to 470 × 500 mm (panel ≤250 × 250 mm) | 70 × 70 to 460 × 500 mm (panel ≤250 × 250 mm) |
| Quantity | 2–50 pcs (varies by colour and finish) | 2–80,000 pcs |
| Smallest chip / IC pitch / BGA pitch | 0402 / 0.4 mm / 0.5 mm | 0201 / 0.35 mm / 0.3 mm |
| Reflow | 255 ±5 °C, fixed (varies) | 240 ±5 °C |
| Panels | mouse-bites only | mouse-bites or V-cut |
| Castellated holes, edge plating, gold fingers | no | yes |
| Edge rails / fiducials | not needed | required |
| Lead time | 1–3 days | ≥4 days |

Choose Economic for single-sided prototypes up to the quantity limit with nothing smaller than 0402 and no IC pitch below 0.4 mm. Choose Standard for double-sided SMT, castellated holes, V-cut panels, larger runs, 0201 or finer pitch, or boards outside 0.8–1.6 mm.

Sources disagree on the reflow peak for modules: the ESP32-S3 module datasheet allows 235–250 °C, while Economic lists 255 ±5 °C, probably an oven set-point rather than the board temperature (varies). Default: accept Economic for prototypes; for production runs with MSL 3 modules, ask JLCPCB to confirm the peak board temperature or use Standard (common practice).

### Fees (as of October 2026, recheck before quoting)

| Fee | Economic | Standard |
|---|---|---|
| Setup | $8.18 | $25.56 single-sided, $51.12 double-sided |
| Stencil | $1.53 | $8.21 single-sided, $16.42 double-sided |
| Feeder loading | $3.07 per unique Extended part; Basic and Preferred Extended free | $1.53 per feeder, Basic and Extended |

| Other fees | Price |
|---|---|
| SMT placement | about $0.0016 per joint |
| THT (wave or hand soldered, both tiers) | $3.58 labour per order + $0.0164 per joint |
| X-ray (BGA, QFN, leadless), 1–10 pcs | $1.64 per piece (falling with quantity, to $0.082 above 3,000 pcs) |
| "Confirm parts placement" option | $0.45 |
| Standard only | $0.48 per-board minimum, plus packing and fixtures |

Sources disagree: an older JLCPCB FAQ lists $8 setup, $1.50 stencil, $0.0017 per joint and $3 per Extended part. Default: use the price page values in the tables (as of October 2026, recheck before quoting).

Cost levers:

- On Economic, each unique Extended part type adds a feeder fee; Basic and Preferred Extended parts add none. Consolidate values (one 10 kΩ instead of 10 kΩ and 12 kΩ where either works) and pick Basic parts first (see `part-selection.md`).
- On Standard, every unique part type costs a feeder, Basic or Extended, so fewer part types is the lever.
- X-ray applies to BGA, QFN and other leadless packages whose joints are hidden after assembly (price page, updated 9 September 2026). The page does not say whether an ESP32 module, whose hidden joint is its ground pad, counts; check the quote (analysis).

### Parts not in stock

| Route | How it works |
|---|---|
| Pre-order | buys the part into your private library; final price confirmed within 48 h; usable only for JLCPCB assembly; no pickup |
| Global Sourcing | for parts not in the library: 1–3 business-day review, 9–20 business days purchasing, non-cancellable. Duties of 3–30 % apply to modules, relays and cables; $20 per part type inspection for connectors, switches, fuses and batteries (as of October 2026, recheck before quoting) |
| Consignment | send your own parts into JLCPCB stock |

- BOM lines that do not match a library part are left unpopulated. The order still goes through, so check the BOM match screen line by line.
- JLCPCB only assembles boards it fabricates.

### THT, hand-soldered and loose parts

- THT parts are wave or hand soldered in both tiers, charged as above.
- On planes, give THT pads thermal reliefs: 4 spokes about 0.25–0.4 mm wide, 0.25–0.3 mm gap. Remove reliefs only for high-current pins. Wave and hand soldering need the reliefs (common practice; JLCPCB's capabilities page gives no thermal-relief rule).
- Keep a separate loose-parts list for anything JLCPCB will not fit: mating plugs, coin cells, antenna leads, antennas. Typical entries: terminal plugs, a CR1220 cell, a u.FL-to-SMA lead and an external antenna; note which items LCSC does not stock.

### Double-sided assembly

- Standard PCBA only, with the double-sided setup and stencil fees.
- Put an MSL 3 module that must see a single reflow on the side reflowed last (common practice; follows from the single reflow the ESP32-S3-WROOM-1 datasheet allows, and neither that datasheet nor JLCPCB's pages address double-sided boards).
- Put fine-pitch and heavy parts on one side and only small passives on the other where the design allows (common practice).

## 12. DFA geometry

### Rails, tooling holes, fiducials

| Item | Value |
|---|---|
| Edge rails | 5 mm |
| Tooling holes | 2 mm |
| Fiducial | 1 mm copper dot, 2 mm mask opening |
| Fiducial count | 3–4 |
| Fiducial distance from the edge | Sources disagree: ≥3.35 mm (rails and fiducials article) vs 3.85 mm (process-edge article). Default: 3.85 mm, which satisfies both. |

JLCPCB delivers with rails by default, and its FAQ says it adds fiducials. Standard PCBA still requires rails and fiducials, so place 3 fiducials on the board or its rails when there is room (common practice).

### Minimum component spacing

| Between | Spacing |
|---|---|
| Chip and chip (0201–0805) | 0.15–0.18 mm |
| 1206 and 1206 | 0.35 mm |
| Chip and SOT | 0.2 mm |
| Chip and SOIC | 0.4 mm |
| Chip and QFP | 0.5 mm |
| Chip and QFN or BGA | 1.0 mm |
| SOIC and SOIC | 0.5 mm |
| QFN and anything | 1.0 mm |
| QFP and QFP | 1.25 mm |
| BGA and others | 1.0–1.5 mm |
| BGA and BGA | 2.0 mm |

Leave more room around parts that may need hand rework (common practice).

### Footprint density (IPC-7351)

| Level | Use | Courtyard excess | Gull-wing toe / heel | QFN toe |
|---|---|---|---|---|
| A, Most | hand or wave soldering; largest pads | 0.5 mm | 0.55 / 0.45 mm | 0.4 mm |
| B, Nominal | default | 0.25 mm | 0.35 / 0.35 mm | 0.3 mm |
| C, Least | high density | 0.1 mm | 0.15 / 0.25 mm | 0.2 mm |

KiCad's standard SMD footprints are nominal (B). Keep them for reflow; use level A pads only where parts will be hand soldered.

### Test points (common practice; JLCPCB's capabilities page gives no test-point rule)

- Round pads ≥1 mm (1.5 mm for pogo pins) on a 2.54 mm grid, all on one side.
- On an ESP32 board, expose 3V3, GND, EN, GPIO0, TX/RX and USB D± for bring-up and bed-of-nails flashing.

## 13. Production files

### Gerbers and drill files (common practice)

| KiCad layer | Purpose |
|---|---|
| F.Cu, B.Cu (+ In1.Cu, In2.Cu ... on multilayer) | copper |
| F.Mask, B.Mask | solder mask (produced 1:1) |
| F.Silkscreen, B.Silkscreen | legend |
| F.Paste, B.Paste | stencil (needed for assembly) |
| Edge.Cuts | board outline, slots, cut-outs |
| Drill files (Excellon, mm) | PTH and NPTH, as separate files or merged |

Before plotting: run DRC with the JLCPCB rule set, refill all zones, and check that Edge.Cuts is one closed outline. Zip the Gerbers and drill files together and check them in a Gerber viewer or in JLCPCB's upload preview.

### BOM

- Formats: .csv, .xls or .xlsx.
- Columns: `Comment`, `Designator`, `Footprint`, `LCSC Part #`. JLCPCB also writes the last column as "JLCPCB Part #"; use `LCSC Part #`.
- Designators are upper-cased on import, so never rely on case to tell two parts apart.
- One row per unique part, designators comma-separated (common practice).

| Comment | Designator | Footprint | LCSC Part # |
|---|---|---|---|
| 10k | R1,R2,R5 | R_0805_2012Metric | (C-number from LCSC) |
| 100nF | C3,C11 | C_0805_2012Metric | (C-number from LCSC) |

Leave DNP parts, loose parts (plugs, cells, cables) and anything JLCPCB does not place out of the upload BOM entirely, so its designators match the CPL exactly; list them in a separate parts-not-assembled file. Every BOM line needs an LCSC number.

### CPL (pick and place)

| JLCPCB column | Source | Notes |
|---|---|---|
| Designator | Ref | must match the BOM |
| Mid X, Mid Y | centre of the part body (fab outline), mm from the drill / place origin | not KiCad's PosX / PosY |
| Layer | Side | Top or Bottom |
| Rotation | Rot plus any per-footprint offset | degrees, positive = counter-clockwise |

JLCPCB centres its own part model on Mid X / Mid Y. KiCad's position file gives the footprint anchor, which is pin 1 on most through-hole footprints (connectors, electrolytics, TO-220, switches), so those parts land off their pads in the preview. Use body centres: the generator's `make_cpl.py` writes them; with a plain KiCad export, correct the through-hole parts by hand.

### Rotation offsets

CAD zero orientation (IPC-7351 style, used by KiCad) often differs from JLCPCB's tape-based reference. SOT-23, SOIC, QFN, diodes and connectors commonly need +90° or 180°.

1. Generate the CPL with a tool that applies a correction table: the KiCad Fabrication Toolkit ("automatic component translations") or kicad-jlcpcb-tools.
2. Upload, then inspect every polarised or asymmetric part in JLCPCB's placement preview: pin 1 of ICs, diode and LED cathodes, electrolytic polarity, connector orientation, the module.
3. Where a part is wrong, add the needed 90°, 180° or 270° to its Rotation (or set a per-part override in the tool) and re-upload.
4. For a first order, or a board with many polarised parts, buy the paid placement confirmation ($0.45, as of October 2026, recheck before quoting).

## 14. Pre-order checklist

Fabrication:

- [ ] DRC clean against the JLCPCB rule set; zones refilled.
- [ ] Track / space within the minimum for the layer count and copper weight, with margin.
- [ ] Vias 0.3 / 0.45 mm or larger, or the extra cost accepted; no extra-cost vias hidden in footprints.
- [ ] PTH ≥0.5 mm where possible; NPTH ≥0.50 mm; hole-to-hole 0.2 mm (via) and 0.45 mm (pad).
- [ ] Copper ≥0.2 mm from routed edges, ≥0.4 mm from V-cuts.
- [ ] Mask expansion set in CAD; dams ≥0.10 mm (≥0.13 mm black or white, 0.20 mm for 2 oz).
- [ ] Silkscreen ≥0.15 mm lines, ≥1.0 mm text, 0.15 mm off pads.
- [ ] No open vias in SMD pads; via covering option chosen.
- [ ] Thickness, copper weight, colour and finish chosen; impedance stackup named if needed.
- [ ] Castellated holes and slots meet their minimums.
- [ ] Gerbers and drill files checked in a viewer.

Assembly:

- [ ] Economic or Standard chosen against the capability table (sides, size, quantity, smallest package, panels).
- [ ] BOM columns `Comment`, `Designator`, `Footprint`, `LCSC Part #`; every line matched; DNP parts excluded.
- [ ] Basic parts used where possible; unique Extended part count checked against the feeder fees.
- [ ] Stock checked for every line; pre-order or Global Sourcing started early for missing parts.
- [ ] CPL headers renamed; rotations corrected; placement preview checked part by part.
- [ ] Component spacing meets the table; fiducials and rails present for Standard.
- [ ] THT parts and loose parts listed; thermal reliefs on THT pads in planes.
- [ ] MSL 3 module on the last-reflowed side; reflow peak question settled for production.
- [ ] Prices rechecked on the JLCPCB price page before quoting a customer.

## Sources

- JLCPCB PCB capabilities (no thermal-relief or test-point rule, checked October 2026): https://jlcpcb.com/capabilities/pcb-capabilities
- JLCPCB impedance and stackups: https://jlcpcb.com/impedance
- JLCPCB PCBA capabilities: https://jlcpcb.com/capabilities/pcb-assembly-capabilities
- JLCPCB PCBA price (fees, X-ray tiers and the parts X-ray applies to; updated 9 September 2026, read October 2026): https://jlcpcb.com/help/article/pcb-assembly-price
- JLCPCB PCBA FAQs: https://jlcpcb.com/help/article/pcb-assembly-faqs
- JLCPCB BOM requirements: https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly
- JLCPCB pick-and-place file: https://jlcpcb.com/help/article/46-pick-place-file-for-pcb-assembly
- JLCPCB KiCad BOM and CPL guide: https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad
- JLCPCB edge rails and fiducials: https://api.jlcpcb.com/help/article/How-to-add-edge-rails/fiducials-for-PCB-assembly-order
- JLCPCB process edges and positioning holes: https://jlcpcb.com/help/article/specifications-for-adding-process-edges-and-positioning-holes
- JLCPCB minimum SMD spacing: https://jlcpcb.com/help/article/minimum-spacing-for-smd-components
- JLCPCB via covering (limits, typical uses, via-in-pad; updated 9 September 2026, read October 2026): https://jlcpcb.com/help/article/pcb-via-covering
- JLCPCB free POFV on 6–20 layers: https://jlcpcb.com/blog/Free-Via-in-Pad-on-6-20-Layer-PCBs-with-POFV
- JLCPCB parts pre-order: https://jlcpcb.com/help/article/what-is-jlcpcb-parts-pre-order-service
- JLCPCB Global Sourcing: https://jlcpcb.com/help/article/60-how-to-use-jlcpcb-global-sourcing-parts-service
- kicad-jlcpcb-tools: https://github.com/Bouni/kicad-jlcpcb-tools
- IPC-7351B fillet goals (KiCad footprint generator): https://raw.githubusercontent.com/pointhi/kicad-footprint-generator/master/scripts/Packages/ipc_definitions.yaml
- ESP32-S3-WROOM-1/1U datasheet (module reflow profile): https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
