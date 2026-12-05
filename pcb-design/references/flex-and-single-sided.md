# Single-sided boards and flex circuits

Use this file when a board is single-sided (one copper layer, rigid) or flexible (polyimide, with or without stiffeners or rigid sections). Multilayer rigid stackups and general routing are in `stackups-and-routing.md`.

Markers: a name in brackets (Epec, Cadence, JLCPCB) is a published source; IPC-2223 figures are as quoted by fabricators and EDA vendors. **(common practice)** is widely used without an authoritative source. **(computed)** is simple arithmetic on the numbers given here. **(unverified: reason)** could not be confirmed on a primary page, for the reason given; check with the fab. **Sources disagree:** gives both values and the default to use.

## Part A: Single-sided (1-layer) rigid boards

### When to use them

- High-volume, cost-driven simple circuits.
- Aluminium-core or copper-core LED and power boards, which are inherently 1-layer.
- Holes are not plated. Non-plated holes are cheaper but give a less reliable electrical joint (Epec).
- At prototype quantities 1 and 2 layers usually cost about the same (unverified: JLCPCB's pages state only "from $2 for 5 pcs" across 1–32 layers, October 2026; check the online quote). For prototypes of a product that will not ship single-sided, use 2 layers (analysis).
- Avoid fine-pitch SMD (common practice). With no reference layer, return loops are large, so keep RF, USB and fast edges off single-sided boards (analysis).

### JLCPCB 1-layer limits

| Item | Value |
|---|---|
| Holes | NPTH only |
| Drill range | 0.3–6.3 mm; minimum NPTH 0.5 mm, so use ≥0.5 mm |
| NPTH pad annular ring | ≥0.45 mm recommended |
| Trace / space | 4 / 4 mil (0.10 mm) |
| Finish | No OSP on single-sided FR4 |
| Aluminium core | Minimum drill 0.65 mm, HASL only |

### Pads and holes

- The pad is the only mechanical anchor, because the hole is not plated. Use larger pads and annular rings than on a plated board (common practice).
- Holes are drilled to finished size, ±0.05 mm (Epec).
- IPC-7251 treats single-sided holes as unsupported: keep the land size of the plated equivalent and keep the hole-to-lead clearance tight.
- Make pads ≥2× the hole diameter (common practice) and keep the annular ring ≥0.45 mm (JLCPCB). Example (computed): a 1.0 mm hole needs a 2.0 mm pad by the 2× rule; the 0.45 mm ring alone would give 1.9 mm, so use 2.0 mm.
- No authoritative source gives unplated pad sizes; the 2× rule is practice only.
- Add generous teardrops on every pad (common practice). **KiCad:** Board Setup > Design Rules > Teardrops.

### Routing and jumpers

- Use wide traces (common practice).
- Plan jumpers (0 Ω resistors or wire links) on standard pitches where nets must cross (common practice). Put them in the schematic as parts so DRC and the BOM include them.
- Prioritise return connections between critical points, and use jumpers to stitch ground areas together (In Compliance).

### Ground and power layout

There is no reference layer, so return loops are large.
- Route ground directly beside power. Grid the ground (TI SZZA009).
- Never split ground. Reconnecting a split with jumpers or capacitors works worse than a solid connection (In Compliance).
- Tie any ground fill at two or more points; a fill tied at one point acts only as a shield (TI SZZA009).
- Decoupling location matters on boards without planes (LearnEMC). Trace inductance is about 5–7 nH/in, so put each capacitor at the pins with the shortest possible loop to both power and ground.

### THT on the non-copper side, and mixed assembly

- Put THT parts on the bare (non-copper) side, with their leads soldered on the copper side (common practice).
- Mixed assembly: SMD parts go on the copper side, glued and wave-soldered alongside the THT leads.
- Use wave-friendly packages: chips and SOICs aligned with the wave. No QFN, no BGA.
- Avoid shadowing by taller parts, add solder thieves at the trailing pins, and enlarge pads (Sierra).
- If the parts are not wave-compatible, use selective soldering.

**KiCad (single-sided):** put THT footprints on the front, route all copper on B.Cu and keep F.Cu empty; order a 1-layer board. In Board Setup > Design Rules > Constraints set minimum track and clearance 0.10 mm, minimum through hole 0.5 mm and minimum annular width 0.45 mm.

## Part B: Flex circuits

### Materials

| Material | Options | Notes |
|---|---|---|
| Polyimide (PI) core | ½ mil (12.5 µm), 1 mil (25 µm), 2 mil (50 µm) standard; range ½–5 mil | 1 and 2 mil are cheapest and most stocked. Over 2 mil mainly for impedance and cost; under 1 mil is most flexible but costs more (Epec, Altium) |
| Copper weight | ½ oz and 1 oz standard; 1/3 oz (12 µm) for fine pitch | ≥2 oz significantly reduces bend capability and needs design review; over 2 oz or under 1/3 oz needs specialised manufacturing (Epec) |
| RA (rolled-annealed) copper | Ductile | Required for dynamic flex |
| ED (electrodeposited) copper | Cheaper, more brittle | Fine for static flex |
| Adhesive-based laminate | Acrylic or epoxy, adds 1–2 mil per layer | Cheaper, higher peel strength |
| Adhesiveless laminate | About 2 mil thinner on 2-layer | Better bending, better PTH reliability (acrylic z-axis expansion cracks barrels), consistent impedance, higher temperature. Preferred for multilayer, rigid-flex and dynamic |

- IPC-2223 (cited by Epec, Cadence and Sierra) limits acrylic adhesive to ≤10% of total thickness through rigid sections.
- JLCPCB describes its base copper as "adhesiveless electro-deposited". Ask for RA before designing dynamic flex there.

### Constructions

- **1-layer** and **2-layer** (two-sided with PTH).
- **Multilayer flex.** For 3 or more flex layers use **air-gap** ("loose-leaf" or "bookbinder") construction: laminate independent unbonded pairs. Bookbinder makes each outer layer slightly longer. Laminate fully only when you need shielding or stripline.
- **Rigid-flex.** FR4 rigid sections laminated onto PI flex layers that run through. Put the flex layers at the centre of the stack, keep it symmetric, and give all rigid sections the same layer count (Cadence).
- **Pads-only ("button") plating** plates only pads and barrels, so brittle ED plating stays out of bend zones. It adds about 3 process steps compared with panel plating (Minco).
- Keep dynamic flex to 1–2 layers.

### Coverlay versus flexible solder mask

| | Coverlay | Flexible LPI solder mask |
|---|---|---|
| Build | PI film 0.5–1 mil (1 mil most common) plus 0.5–2 mil adhesive; 1 mil adhesive per 1 oz copper | ¾–1 mil, photo-imaged like rigid mask |
| Openings | Cut mechanically or by laser; minimum web about 0.015 in (0.38 mm), so gang fine-pitch openings; adhesive squeezes out into openings | Fine features, like rigid-board mask |
| Use in | Bend areas, under stiffeners or EMI film, high-reliability builds | Stiffened fine-pitch SMT areas |

Use coverlay in flex zones and mask in component zones, with the mask overlapping the coverlay (common practice). Keep the coverlay-to-mask boundary out of bends; it concentrates stress.

### Bend radius

The bend ratio is R/T: R is the inside bend radius and T the total flex thickness, coverlay included.

**Default minimum bend ratios:**

| Construction | Static (bend to install) | Dynamic (repeated flexing) |
|---|---|---|
| 1 layer | ≥6× T | ≥100× T, RA copper, adhesiveless |
| 2 layers | ≥12× T | ≥100× T, RA copper, adhesiveless |
| Multilayer (3+) | ≥24× T | Not recommended |

Add a 20–30% margin on top (JLCPCB blog). Example (computed): a 0.20 mm 2-layer flex at 12× needs R ≥2.4 mm, or about 2.9–3.1 mm with the margin.

**Sources disagree** (all citing IPC-2223 or their own practice). Default: the table above.

| Source | 1-layer static | 2-layer static | Multilayer static | Dynamic |
|---|---|---|---|---|
| NCAB, Altium, PICA | 3–6× | 6(7)–10× | 10–15× | 20–40× |
| Cadence checklist | 6× | 6× | 12× (3+ layers) | 100× / 150× / 200× (1 / 2 / multilayer) |
| MCL | 6× (up to 2 layers) | 6× | 12× | ~100× |
| Sierra (article A) | 6× | 12× | 24× | — |
| Sierra (article B) | 10× | 10× | 20× | 100× / 150× / not recommended |
| Würth (IPC-2223 "Use A", ≤90°) | — | 10× | 20× (over 2 layers) | — |
| Epec | 6–20× by layer count | | | ~100×, max 2 layers |
| JLCPCB blog | 6× | 12× | 12× | 100× (1-layer), 100–150× (2+ layers) |
| JLCPCB capability page | 6× | — | 10× | 10–15× (outlier; contradicts the JLCPCB blog; ignore) |

**Copper elongation. Sources disagree:** Altium gives allowable elongation Eb as 16% for a one-time crease with RA copper, 10% for flex-to-install and 0.3% for dynamic flexing; PCBOnline gives RA static 16%, ED static 11% and RA dynamic 10%. Default: Altium's values, which match the ~100× dynamic ratios. Check (computed): strain is about y/R with y ≈ T/2, so Eb = 10% gives R ≈ 5T and Eb = 0.3% gives R ≈ 170 × T/2, consistent with ~6× static and ~100× dynamic.

- **Crease.** A zero-radius crease is acceptable only for thin 1–2 layer flex folded once and never unfolded, often held with PSA (Epec).
- **Neutral axis.** In dynamic or crease designs the copper must sit on the neutral axis. For 1-layer, match coverlay thickness to base film thickness. For 2-layer, make the stack symmetric with balanced copper.

### Bend zones: vias, pads and parts

- No vias, PTHs, pads, components, slits or cutouts in a bend.
- Keep vias ≥1.27 mm from stiffener edges (Cadence) and use the rigid-flex transition defaults below for vias near rigid sections.
- Make pads larger than the coverlay openings and teardrop every pad and via joint (see Routing in flex areas).
- No plating in the bend (use button plating).
- No stiffener edges; keep stiffeners ≥0.5 mm from the bend line (JLCPCB).
- No coverlay-to-mask boundary.
- Start the bend ≥5 mm from the rigid edge (rule of thumb, Siemens and PCD&F).
- **KiCad:** draw a rule area over each bend zone that forbids vias, pads and footprints (tracks allowed), name it (for example `BEND`), and draw the bend line on a User layer.

### Routing in flex areas

- Run traces perpendicular to the bend axis. Use arcs, never 90° or 45° corners.
- Stagger top and bottom traces. Stacking them makes an "I-beam" that cracks.
- Taper width changes gradually and keep them outside the bend.
- Use the widest traces and spacing that fit. Width ≥5× copper thickness, for example ≥3 mil on ½ oz (Siemens, PCD&F).
- Put conductors narrower than 10 mil near the neutral axis (Sierra).
- Minimum in flex areas: trace 0.127 mm, space 0.152 mm (Cadence checklist), even where the fab allows less.
- Add teardrops to every pad and via joint in or near the flex; Cadence makes this mandatory for Class 3.
- Add anchoring spurs ("rabbit ears") and make pads larger than the coverlay openings so the coverlay captures them. Widen SMT pads against lifting.
- Slits and cutouts: inside corner radii ≥1.5 mm, and relief holes ≥3 mm (1/8 in) at slit ends (Altium).
- Würth adds outgassing openings in reference planes of about 0.3 mm per 1 mm of copper length.

**KiCad custom rule** for the bend area (Board Setup > Design Rules > Custom Rules; check syntax in that panel's help):

```
(version 1)
(rule "Flex bend geometry"
  (condition "A.intersectsArea('BEND')")
  (constraint track_width (min 0.127mm))
  (constraint clearance (min 0.152mm)))
```

### Hatched planes

Use hatched planes instead of solid copper in flexing areas (Cadence):

| Parameter | Value |
|---|---|
| Hatch line width | ≥0.25 mm |
| Openings | ≤1.27 mm |
| Angle | 45° to the bend |
| Copper removed | 60–70% for a real gain; removing about 30% barely helps |
| Pattern | Hexagonal or honeycomb spreads stress best (Altium, PCD&F) |

Example (computed): a square hatch of 0.25 mm lines with 1.0 mm openings removes about 64% of the copper. **KiCad:** set the zone fill to hatched, with hatch width, gap and a 45° orientation relative to the bend. KiCad's hatch is a square grid, not honeycomb.

### Stiffeners

| Type | Use | JLCPCB thickness | JLCPCB minimum width | PCBWay thickness |
|---|---|---|---|---|
| FR4 | Under components and connectors | 0.1–1.6 mm (prone to chipping) | 3 mm | 0.2–1.5 mm (also black FR4) |
| PI | ZIF tails; Epec makes ZIF stiffeners from PI only, thermally bonded | 0.1–0.25 mm | 2 mm | 0.05–0.25 mm |
| Stainless steel | Flat, good under SMD; slightly magnetic, so keep away from Hall sensors | 0.1, 0.2 or 0.3 mm | 1 mm | 0.1–0.5 mm |
| Aluminium | Heat spreading | Not listed | — | 0.2–1.5 mm |
| Adhesive tape | — | 3M 9077 (0.05 mm), 3M 468 (0.13 mm), tesa 8854 (0.1 mm) | — | — |

- **Attachment:** PSA is cheaper (>5 N/cm); thermal bonding is stronger (>10 N/cm, at 180–220 °C) (JLCPCB guide, Epec).
- Overlap the coverlay termination by ≥0.030 in (0.76 mm) (Epec, All Flex, Cadence).
- Extend the stiffener 1–2 mm beyond the pads; JLCPCB requires ≥1.0 mm.
- Keep ≥0.5 mm from the bend line (JLCPCB) and vias ≥1.27 mm from stiffener edges (Cadence). Round the corners.
- With THT parts, put the stiffener on the insertion side.
- Avoid stiffeners on both sides; it needs extra lamination cycles.
- **Sources disagree:** JLCPCB's flex assembly blog (updated 27 June 2026) has FR4 or thick PI stiffeners heat-bonded after reflow, while its stiffener guide (updated 24 June 2026) describes stiffeners supporting parts during pick-and-place and reflow, which needs them bonded first. The flex capabilities page lists 3M 468 as not heat-resistant and 3M 9077 and tesa 8854 as heat-resistant. Default: ask JLCPCB which order applies to the order, and choose a stiffener and adhesive that survive reflow so either order works (common practice).

### ZIF and FPC tails

- Total thickness at the contacts: 0.30 ± 0.05 mm, from pad top to stiffener bottom (All Flex, Würth). ±0.03 mm is possible with a PI stiffener (Würth) or on JLCPCB gold fingers.
- Adhesive thickness is the main control variable.
- Finish: ENIG (0.05–0.10 µm Au) as standard, hard gold (1–3 µm) for many insertions. Match the connector's contact metal.
- Cutline-to-image tolerance is about ±0.05 mm, so laser-cut the outline. JLCPCB's default is ±0.1 mm, or ±0.05 mm on request: request it.
- On JLCPCB keep fingers ≥0.2 mm from the edge, or they get trimmed.
- Always follow the connector datasheet's FPC drawing.

### Components on flex

- Place components only on stiffened areas, with the stiffener larger than the footprint.
- Keep them away from bends and transitions; Cadence asks ≥0.025 in (0.64 mm) from a transition.
- Put heavy or tall parts, test points and fiducials on rigid areas.
- Pre-bake PI before assembly (Epec: 120 °C for 2–10 h). Assemble on a carrier pallet. Reflow peak is typically below 235 °C (JLCPCB).

### Rigid-flex transition

**Sources disagree widely:**

| Feature | Value | Source |
|---|---|---|
| PTH/via to transition | 3.18 mm (0.125 in) IPC minimum | Epec citing IPC-2223 |
| | 3.18 mm + ½ pad diameter | Würth citing IPC-2223D |
| | 1.27 mm (0.050 in) standard, 1.0 mm possible | Epec quoting IPC-2223C §5.2.2.3 |
| | 1.27 mm minimum, 2.54 mm recommended | Cadence |
| | 1.5 mm (2 flex layers), 2.0 mm (over 2); advanced 1.0 / 1.5 mm | Würth |
| | 2.5 mm | PCD&F (Beers) |
| | 50–60 mil in one article, ≥20 mil (0.5 mm) in another | Sierra |
| | ≥20 mil (0.5 mm) | Altium |
| Outer copper / components to transition | 0.3 mm (Würth); 0.64 mm (Cadence; Epec gives 0.025 in and 0.050 in in the same article) | |
| Coverlay into rigid | ~0.64 mm (Epec, Cadence; Cadence elsewhere 0.5–1 mm); ~1.25 mm each side (Beers) | |

Defaults:
- PTH/via to transition: ≥1.5 mm with 2 flex layers, ≥2.0 mm with more, ideally ≥2.5–3.2 mm.
- Outer copper and components to transition: ≥0.64 mm (Cadence).
- Coverlay extending into rigid: ≥0.64 mm (Epec, Cadence).

Also:
- IPC-6013 inspects a ±3.0 mm zone around the transition.
- Optional strain-relief fillet at the transition: ≥0.010 in high, 0.040–0.100 in wide (Epec).

### Impedance on flex

- PI Dk is about 3.2–3.5 (JLCPCB: PI 3.3, coverlay 2.9).
- Typical targets: 50 Ω single-ended, 90–100 Ω differential. ±10% is realistic; ±5% is very hard.
- Cross-hatch raises impedance. A width-to-pitch ratio of about 0.293 removes about 50% of the copper (Sierra).
- Put a solid reference strip about 2× the trace width under impedance traces (Cadence). Use adhesiveless cores.
- Traces go from microstrip in the flex to stripline in the rigid; retune the geometry at the transition.
- Verify by TDR on coupons.
- **JLCPCB does not control impedance on flex.** Use another fab for impedance-critical flex.

### Fabricator capabilities

| Item | JLCPCB flex | PCBWay flex and rigid-flex |
|---|---|---|
| Layers | 1, 2, 4 | 1–16 |
| Rigid-flex | Capability page: not supported; a product-page FAQ suggests 6–8+ layers. Treat as unavailable | Yes |
| Base material | PI 25 or 50 µm; transparent PET 36 µm | PI, PET, high-frequency (Dk ≤3.6) |
| Copper | 12, 18, 35 µm | 9–88 µm |
| Finished thickness | 1L 0.07–0.12 mm; 2L 0.11–0.20 mm; 4L 0.20–0.45 mm | Quote |
| Trace / space | 12 µm Cu: 3/3 mil (absolute 2/2); 18 µm: 3.5/3.5 mil; 35 µm: 4/4 mil | 0.06 mm |
| Vias (hole / pad) | Regular 0.3 / 0.55 mm; extra cost 0.10 / 0.30 (2L), 0.15 / 0.35 (4L) | 0.15 / 0.35 mm |
| PTH annular ring | 0.25 mm recommended, 0.18 mm minimum | — |
| Coverlay | Yellow (recommended), black, white, transparent; PI 12.5 µm + 15 µm adhesive, or PI 25 µm + 25 µm adhesive | Yellow, white, black, transparent |
| Coverlay openings | +0.1 mm per side, ≥0.15 mm from traces; bridges under 0.5 mm removed | — |
| Finish | ENIG only; optional 18 µm EMI film | ENIG, OSP, hard gold (3–30 µin), ENEPIG and others |
| Outline | Laser-cut; max 234 × 490 mm; copper to edge ≥0.3 mm | — |
| Impedance control | No | — |
| Assembly | Standard PCBA supported | Turnkey or kitted, top, bottom or both |
| Lead time, price | 4–5 days; "from $15" at launch (Dec 2023, sponsored post), later a "from $2" promotion | Quote only |

Use PCBWay when you need rigid-flex or more than 4 flex layers. For controlled impedance on flex, use a fab that offers it (analysis).

### KiCad setup for flex

KiCad treats a flex outline as an ordinary board with a different stackup. Draw the outline on Edge.Cuts as usual, then:
- **Board Setup > Board Stackup > Physical Stackup:** set the copper layer count (for 1-layer flex, route on one copper layer and leave the other empty), copper thickness 12, 18 or 35 µm, and each dielectric as Polyimide, 25 or 50 µm, εr 3.3.
- **Coverlay:** KiCad has no coverlay layer type; enter it in the solder-mask rows with the coverlay build (PI 12.5 µm + 15 µm adhesive, or 25 µm + 25 µm) and εr 2.9.
- **Board thickness:** check that the stackup total falls inside JLCPCB's finished range (1L 0.07–0.12 mm, 2L 0.11–0.20 mm, 4L 0.20–0.45 mm). Leave "Impedance controlled" unticked for JLCPCB.
- **Board Setup > Design Rules > Constraints:** minimum track and clearance for your copper (3, 3.5 or 4 mil = 0.076, 0.089 or 0.102 mm), minimum via 0.3 / 0.55 mm, minimum annular width 0.25 mm, copper to edge 0.3 mm. Apply the 0.127 / 0.152 mm bend-area rule above.
- **Teardrops:** Board Setup > Design Rules > Teardrops, on for all pads and vias.
- **Stiffeners and bend lines:** draw them on named User layers (Board Setup > Board Editor Layers), dimension them, and send them to the fab as a drawing with material and thickness.

### Flex design checklist

1. Static or dynamic? Dynamic: 1–2 layers, RA copper, adhesiveless, ≥100× T.
2. Bend ratio meets the default table plus 20–30% margin, with T including coverlay.
3. Copper on the neutral axis for dynamic or crease designs.
4. No vias, pads, plating, components, slits, stiffener edges or coverlay-to-mask boundaries in any bend.
5. Bend starts ≥5 mm from rigid edges; stiffeners ≥0.5 mm from the bend line.
6. Traces perpendicular to the bend, arcs at corners, top and bottom staggered, width changes outside the bend.
7. Flex traces ≥0.127 mm with ≥0.152 mm space, and ≥5× copper thickness wide.
8. Teardrops on every pad and via in or near the flex; pads larger than coverlay openings, with anchoring spurs.
9. Planes in flexing areas hatched at 45°, ≥0.25 mm lines, ≤1.27 mm openings, 60–70% copper removed.
10. Slit corners ≥1.5 mm radius, relief holes ≥3 mm at slit ends.
11. Coverlay in flex areas; coverlay webs ≥0.38 mm, and ≥0.5 mm at JLCPCB (narrower bridges are removed); openings ≥0.15 mm from traces.
12. Stiffeners overlap coverlay ≥0.76 mm, extend ≥1.0 mm beyond pads, meet JLCPCB minimum widths (FR4 3 mm, PI 2 mm, steel 1 mm), vias ≥1.27 mm from their edges, one side only.
13. ZIF tail 0.30 ± 0.05 mm at the contacts, matching the connector drawing; ENIG or hard gold; outline tolerance ±0.05 mm requested; fingers ≥0.2 mm from the edge.
14. Components only on stiffened areas, ≥0.64 mm from transitions; heavy parts, test points and fiducials on rigid areas.
15. Rigid-flex: vias ≥1.5 mm (2 flex layers) or ≥2.0 mm (more) from the transition; flex layers centred and symmetric; all rigid sections with the same layer count.
16. Impedance-critical flex goes to a fab that controls impedance; solid reference strip about 2× trace width; TDR coupons.
17. Steel stiffeners away from Hall sensors.
18. Fab notes: copper type (RA or ED), stiffener materials and thicknesses, coverlay colour, finish, outline tolerance; confirm when JLCPCB bonds stiffeners.

## Sources

- https://jlcpcb.com/capabilities/flex-pcb-capabilities
- https://jlcpcb.com/blog/flexible-pcb-bend-radius
- https://jlcpcb.com/blog/pcb-stiffeners-guide
- https://jlcpcb.com/help/article/fpc-design-clearance
- https://jlcpcb.com/pcb-fabrication/flexible-pcb
- https://jlcpcb.com/blog/flex-pcb-assembly
- https://jlcpcb.com/blog/113-undefined
- https://jlcpcb.com/capabilities/pcb-capabilities
- https://jlcpcb.com/ (FR-4 "from $2.00 / 5 pcs" for 1–32 layers, October 2026)
- https://jlcpcb.com/pcb-fabrication/fr4-pcb (no per-layer price list, October 2026)
- https://www.cnx-software.com/2023/12/14/jlcpcb-flex-pcb-manufacturing-services/
- https://www.pcbway.com/flexible.aspx
- https://www.cnx-software.com/2024/03/25/pcbway-adds-new-parameters-to-its-flexible-pcb-manufacturing-services/
- https://www.we-online.com/files/pdf1/design-rules-rigidflex-xri-2f-xri-cbt-en.pdf
- https://www.we-online.com/files/pdf1/webinar-presentation-zif-contacts-rigidflex-we-cbt-en.pdf
- https://cdn.hackaday.io/files/1644617036299424/IPC-2223-Design-Standard-for-Flex-and-Rigid-Flex-Circuits.pdf (Epec white paper)
- https://blog.epectec.com/differences-between-coverlay-and-flexible-solder-mask
- https://blog.epectec.com/flexible-circuit-board-material-selection
- https://blog.epectec.com/rigid-flex-pcb-gerber-layout-requirements
- https://blog.epectec.com/plated-vs-non-plated-pcb-through-holes-in-pcb-designs
- https://www.epectec.com/flex/flex-circuit-stiffeners.html
- https://resources.altium.com/p/flexible-printed-circuit-design-best-practices
- https://resources.altium.com/p/flexible-circuit-base-materials
- https://resources.altium.com/p/common-flex-design-mistakes-and-how-fix-them
- https://resources.altium.com/p/pcb-size-and-pad-size-guidelines
- https://www5.cadence.com/rs/070-BII-206/images/Rigid_Flex_Checklist-web.pdf
- https://blogs.sw.siemens.com/electronic-systems-design/2022/10/18/top-5-rigid-flex-design-guidelines/
- https://www.protoexpress.com/blog/5-must-knows-for-your-first-flex-design/
- https://www.protoexpress.com/blog/avoiding-common-flex-pcb-errors/
- https://www.protoexpress.com/blog/ipc-2223-standards-and-design-violations-rigid-flex-boards/
- https://www.protoexpress.com/blog/how-to-build-a-flex-stack-up-with-controlled-impedance/
- https://www.protoexpress.com/kb/wave-soldering-design-considerations/
- https://www.ncabgroup.com/faq/calculate-length-of-flex-part/
- https://picamfg.com/understanding-copper-limits-bend-radius-in-flex-pcbs/
- https://www.mclpcb.com/blog/bend-capabilities/
- https://www.pcbonline.com/blog/flex-pcb-bend-radius.html
- https://iconnect007.com/article/106280/all-about-flex-using-zif-connectors-with-flexible-circuits/106283/pcb (All Flex, D. Becker)
- https://pcdandf.com/pcdesign/index.php/current-issue/241-designer-s-notebook/10471-designers-notebook-1512 (G. Beers)
- https://www.minco.com/advantages-of-pads-only-panel-plating-techniques/
- https://azitech.dk/wp-content/uploads/2023/05/IPC-7251-req-for-Through-Hole-Designs.pdf
- https://www.ti.com/lit/an/szza009/szza009.pdf
- https://incompliancemag.com/evaluation-of-emc-emissions-and-ground-techniques-on-1-and-2-layer-pcbs-with-power-converters-part6/
- https://learnemc.com/decoupling-for-boards-without-power-planes
