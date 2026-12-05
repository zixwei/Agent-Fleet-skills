# Automated board checks

Use this file to run the board-review scripts on a KiCad project, read what they report, tune or suppress their rules, gate datasheet claims before they reach a review, and run KiCad 10's own ERC and DRC locally or in CI. The scripts live in `board-review/scripts/` (`kicad_review.py`, `review_gate.py`, `datasheets.py`, and the parser `kisexp.py`), the CI example in `board-review/examples/ci/kicad-checks.yml`. Elsewhere: the review procedure in `board-review/SKILL.md`; the manual checklist in `pcb-design/references/design-review-checklist.md`; the numbers behind the thresholds in `pcb-design/references/stackups-and-routing.md` (decoupling, USB pairs), `pcb-design/references/power-and-thermal.md` (track width, thermal vias), `pcb-design/references/protection-and-mains-safety.md` (ESD and TVS), `pcb-design/references/jlcpcb-dfm-assembly.md` (edge clearance, fiducials, silkscreen) and `pcb-design/references/esp32-hardware.md` (USB-C CC resistors); installing KiCad 10's `kicad-cli` in `kicad-generator/references/tooling-setup.md`; production files in `kicad-generator/references/production-files.md`.

## Quick rules

- Treat every script finding as a candidate. Open the file, look at the location, read the datasheet, then report it or drop it.
- Run `kicad_review.py <project dir>` first, then `--kicad-cli` for KiCad's ERC and DRC; KiCad's report is the authority on clearances, shorts, unrouted nets and schematic parity.
- Do not use KiCad 7's `pcbnew` Python module on KiCad 10 files: it refuses them. The scripts parse the files themselves and call `kicad-cli` 10 for ERC / DRC.
- Run the checks on the routed copy with zones filled; a placement-only board gives "board looks unrouted" and little else.
- Give power nets their real currents (`--current NET=A` or `[board_review.currents]`); without them the track check only compares tracks with their net class.
- Change a threshold in `boulder.toml`, not in the script, and write why next to it.
- Suppress a false positive with `# review: ignore <rule> <ref>` in `boulder.toml`; never delete the finding from the report by hand.
- Every datasheet claim in a review cites file, page and an exact quote; run `review_gate.py` before the report goes out.
- A quarantined finding (quote not on the cited page) never goes into the final list without its `QUARANTINED` flag; fix the citation or drop the claim.
- Keep the PDFs you cite in a `datasheets.json` manifest with SHA-256 hashes; `datasheets.py verify` tells you when a file changed.
- Download a datasheet only from a URL you chose (`datasheets.py add --url ... --fetch`); the tools never search distributor sites or call their APIs.
- In CI, fail the job on ERC / DRC errors, not on `kicad_review.py` candidates.
- Record the command line, tool versions (`kicad-cli version`) and settings with the findings, so the review can be repeated.

## 1. What the tools do and do not do

| Script | Input | Output | Needs |
|---|---|---|---|
| `kicad_review.py` | project folder, `.kicad_pcb`, `.kicad_sch`, `.kicad_pro`; optional netlist and BOM CSV | findings JSON (or text) with severity, rule, refs, nets, measured evidence, fix, confidence | Python 3.9+, standard library; `kicad-cli` 10 only for `--kicad-cli` |
| `review_gate.py` | findings JSON with datasheet citations | gated report: verified / quarantined / unverifiable / uncited | `pdftotext` (Poppler) |
| `datasheets.py` | KiCad schematic / board or JLCPCB BOM CSV; PDFs | `datasheets.json` manifest; missing-datasheet list; hash check | standard library |
| `kisexp.py` | any KiCad S-expression file | parsed tree and models; used by the other three | standard library |

What the detectors cannot know:

- Intent. A pin tied to 3.3 V may be a strap, not a supply; a header may be internal and never see ESD; a "regulator" may be a load switch.
- Datasheet values. The scripts compare against general defaults (3 mm decoupling, 5.1 kΩ Rd, 1.27 mm skew). The datasheet of the part wins when it says otherwise.
- Physics the files do not hold: copper actually connected through a zone (KiCad's DRC knows; the scripts do not compute zone connectivity), return paths, thermal resistance, real currents.

Distances are straight lines between pad centres in the board plane (top and bottom parts alike). Track lengths are sums of segment and arc lengths; pad-internal length and via barrels are not included. Pads use their rectangle (rounded rectangles as rectangles, ovals as stadiums, custom pads as their anchor size). These are good enough to find candidates, not to sign off a board.

### 1.1 Why not `pcbnew`

KiCad's SWIG Python bindings are deprecated as of KiCad 9.0 and the current plan is to remove them in KiCad 11.0; KiCad points new tools at the IPC API (KiCad developer documentation, "PCB Python Bindings"). The workspace also has KiCad 7.0.11's `pcbnew`, and loading a KiCad 10 board with it fails with `Unknown token 'generator_version'` (tested October 2026 on a board saved by KiCad 10.0.6). So `kisexp.py` reads the S-expression text directly: it handles KiCad 10's `(net "GND")` pads and the older `(net 3 "GND")` syntax with its net table, footprints on both sides with any rotation, three-point arcs, zones with filled polygons, hierarchical schematics with per-instance references, `.kicad_sym` libraries (including `extends`) and KiCad netlists. Pad positions were checked against KiCad's own IPC-D-356 export on four KiCad 10 boards (all 0, 90, 180, 270 and -90 degree footprints, about 1,250 pads, 0 position mismatches) and against KiCad 7 `pcbnew` on a board with flipped parts at -30 and -90 degrees.

### 1.2 Severity and confidence

Severities follow `pcb-design/references/design-review-checklist.md`:

| Severity | Used by the scripts for |
|---|---|
| Blocker | KiCad DRC shorts, crossing tracks, unconnected items, net conflicts and missing / extra / duplicate footprints; ERC pin-to-pin conflicts |
| Major | missing decoupling or regulator capacitor, decoupling more than twice the limit, missing I2C pull-up, wrong or shared USB-C CC resistor, unprotected USB data lines, missing crystal load capacitor, track too narrow for its configured current, copper too close to the edge, near-duplicate net names, missing LCSC number, other ERC / DRC errors |
| Minor | distances over the limit, missing MPN, silkscreen on pads, thermal vias fewer than the grid allows, track narrower than its net class, KiCad warnings |
| Note | observations: fiducials, crystal load estimate, headers without ESD, parallel pull-ups, KiCad exclusions |

Confidence: `high` means measured in the file with no interpretation (a distance, a width, a missing field); `medium` means a classification heuristic was involved (which net is power, which part is a regulator or a connector); `low` means only the datasheet can decide (for example, whether a reset pin has an internal pull-up). Report `low` findings as questions, not defects.

## 2. Running `kicad_review.py`

```sh
cd board-review/scripts
python3 kicad_review.py ~/work/board/                      # project folder: finds <name>.kicad_pro/.kicad_pcb/.kicad_sch
python3 kicad_review.py board.kicad_pcb --json -o findings.json
python3 kicad_review.py ~/work/board --rules decoupling,usbc,esd --min-severity Minor
python3 kicad_review.py ~/work/board --current +5V=2 --current VBUS=1.5 --temp-rise 10
python3 kicad_review.py ~/work/board --bom production/board_BOM.csv
python3 kicad_review.py --sch board.kicad_sch --netlist board.net    # schematic only (no geometry checks)
python3 kicad_review.py --list-rules
```

Inputs: a folder with one `.kicad_pro` (or a `.kicad_pcb` / `.kicad_sch` path) gives the board, the root schematic and the project file with its net classes. The schematic adds pin names, LCSC and MPN fields and power-symbol net names; the board adds geometry and connectivity. Without a board, export a netlist (`kicad-cli sch export netlist -o board.net board.kicad_sch`) and pass `--netlist` so the circuit checks have connectivity; the geometry checks are then listed under `skipped_rules`.

Output: JSON mode prints one object, `{"status", "action", "summary", "details", "error"}`. `details.findings` holds the findings, each with `id` (F001...), `rule`, `severity`, `title`, `refs`, `nets`, `evidence` (measured values such as `distance_mm`, `limit_mm`, pad coordinates and a `location` {x, y}), `fix`, `confidence`, `source` and `tool`; `details` also lists `counts`, `rules_run`, `skipped_rules`, `suppressed`, `warnings`, `kicad_cli` and the effective `settings`. `-o findings.json` writes the same object to a file in either mode (that file is the input of `review_gate.py`).

Coordinates are KiCad board coordinates in millimetres (X right, Y down), the same numbers KiCad shows in the status bar when the origin is the page origin. Exit codes: 0 when nothing at or above `--fail-on` (default Major) remains, 1 when something does, 2 for usage or parse errors (`error.code` = `MISSING_PARAMETER`, `BAD_PARAMETER`, `PARSE_ERROR` or `KICAD_CLI_FAILED`). A detector that crashes is reported in `detector_errors` and the others still run.

## 3. Configuration

Precedence, highest first: command-line flags (`--set key=value` for any key, plus named flags), then `[board_review]` in `boulder.toml` (searched in the project folder and its parents, then the current folder and its parents; `--config` names one), then environment variables for the `kicad-cli` command only (`BOULDER_KICAD_CLI`, `BOULDER_KICAD_PATH_MAP`, or the kicad-generator's `KICAD_CLI`, or the older `KICAD10_CLI` / `KICAD10_PATHMAP`), then built-in defaults. `tomllib` is in Python 3.11+; on 3.9 / 3.10 install `tomli` or the settings are ignored with a warning (suppression comments still work).

```toml
[board_review]
decoupling_max_mm = 3.0          # 100 nF to IC power pin, centre to centre
decoupling_hf_max_uf = 1.0       # capacitors up to this value count as local decoupling
esd_max_mm = 8.0                 # tighter than the default 10 mm for this enclosure
edge_clearance_mm = 0.4          # V-cut panel: JLCPCB asks 0.4 mm
esd_exempt_refs = ["J4"]         # internal programming header
require_mpn = false
ignore = ["regulator.caps U7"]   # same effect as the comment form below

[board_review.currents]          # amps per net (glob patterns allowed) for the track-width check
"+5V" = 2.0
"VBUS" = 1.5
"+12V*" = 3.0

# review: ignore decoupling.distance U5     (module with internal decoupling, checked against its datasheet 2026-10-10)
# review: ignore esd.missing J3
```

Every key and its default is printed by `python3 kicad_review.py --list-rules --json` (`details.defaults`); the thresholds are also in the detector table in section 4. Lists (`esd_exempt_refs`, `edge_exempt_refs`, `decoupling_skip_refs`, `power_nets`, `ground_nets`, `rules`, `disable`, `ignore`) take TOML arrays, or comma lists with `--set`.

Suppression matches the finding's rule id (exact, glob such as `thermal.*`, or a group such as `decoupling`) and, when given, one of its refs or nets (glob). Suppressed findings are listed under `details.suppressed` with the line that suppressed them, so a reviewer can still see them. Write the reason after the comment.

Net classification decides most results, so check it first on a new board. Power nets: names such as `+3V3`, `3V3`, `+5V`, `12V`, `5V_DEV`, `VBUS`, `VCC*`, `VDD*`, `AVDD`, `VBAT`, `VIN`, any name starting with `+`, and the values of schematic power symbols. Ground nets: `GND*`, `*_GND`, `AGND`, `DGND`, `PGND`, `SGND`, `VSS*`, `0V`. `Earth` and `PE` are deliberately not ground. Add your own with `power_nets` / `ground_nets`.

## 4. Detectors

`--list-rules` prints the same table with each rule's source string. Detector ids select rules (`--rules`); finding ids are what you suppress.

| Detector | Finding ids | Checks | Default | Threshold source |
|---|---|---|---|---|
| `decoupling.distance` | `decoupling.distance`, `decoupling.missing` | each IC power pin has a capacitor to ground on its net, ≤ 1 µF, within the limit | 3 mm (modules 10 mm) | common practice; vendors say "close to the pin" (Espressif) |
| `thermal.exposed_pad_vias` | same | vias inside exposed / heatsink pads | grid at 1.2 mm pitch, at least 1 | TI SLUA271 |
| `i2c.pullup` | `i2c.pullup_missing`, `i2c.pullup_value` | SDA / SCL nets have a resistor to a supply; value against Rp(min) | Rp(min) = (V − 0.4 V) / 3 mA; Note above 10 kΩ | NXP UM10204 |
| `usbc.cc` | `usbc.cc_rd`, `usbc.cc_shared` | CC1 / CC2 each with their own 5.1 kΩ to GND unless a CC controller is on the net | 5.1 kΩ ± 10 % | Infineon USB-C termination note; ST AN5225 Table 6 (± 10 % for a sink that reads the current advertisement, ± 20 % otherwise); plugin `esp32-hardware.md` |
| `esd.connector` | `esd.missing`, `esd.distance` | ESD / TVS part on each connector net (directly or one series part away), near the connector and nearer than the protected IC | 10 mm | TI SLVA680A for placement; distance is common practice |
| `crystal.load_caps` | `crystal.load_caps`, `crystal.load_value`, `crystal.distance` | a capacitor to GND on each crystal pin, near the crystal; crystal near its IC; CL estimate | 5 mm caps, 10 mm IC, 3 pF stray | ST AN2867 |
| `reset.pullup` | `reset.pullup` | reset nets (`NRST`, `RESET`, `RUN`, `MCLR`, ...) have a pull-up or RC; Espressif `EN` has both | presence | Espressif schematic checklist; datasheet |
| `regulator.caps` | `regulator.caps` | each regulator input / output net has a capacitor to GND, near the pins | 5 mm | datasheet; common practice |
| `net.connectivity` | `net.single_pad`, `net.near_duplicate`, `net.unrouted` | one-pin nets, `+3V3` vs `3V3`, nets with pads but no copper | — | design-review checklist; KiCad DRC |
| `power.track_width` | `power.track_width_netclass`, `power.track_width_current` | power tracks narrower than their net class; tracks narrower than the IPC-2221 width for the configured current | 10 °C rise, 1 oz outer, 0.5 oz inner | IPC-2221 formula |
| `usb.pair_skew` | `usb.pair_skew`, `usb.pair_vias` | length difference of D+ / D− (through series resistors), via counts | 1.27 mm | TI SPRAAR7 |
| `fab.edge_clearance` | `fab.edge_clearance`, `fab.no_outline` | pads, tracks, vias and zone fills against Edge.Cuts | 0.2 mm | JLCPCB capabilities |
| `silk.over_pads` | same | silkscreen lines / shapes over pads (text not checked) | overlap | JLCPCB capabilities; KiCad DRC |
| `assembly.fiducials` | same | fiducial count when SMD parts exist; NPTH count in evidence | 2 | JLCPCB rails and fiducials article |
| `emc.pour_stitching` | `emc.pour_island`, `emc.stitching_sparse` | pours and planes of one net tied together: outer-layer pour islands with no via or plated hole of the net; share of the two-layer overlap far from any via | islands from 4 mm², 10 mm to the nearest via | `emc-design-and-precompliance.md` (λ/20: about 7 mm for 1 GHz in FR-4); design-review checklist |
| `emc.plane_gap` | same | length of each fast net (USB, clocks, crystal, RF, Ethernet, pairs) that runs over gaps in the ground / power copper of the adjacent layer | Minor from a 2 mm gap, Note below | TI SPRAAR7 (return current under the trace) |
| `emc.return_via` | same | vias of fast nets with no ground via or plated ground hole nearby | 5 mm | TI SPRAAR7 (ground via within 200 mil of a signal via that changes reference layer) |
| `bom.fields` | `bom.missing_lcsc`, `bom.missing_mpn`, `bom.bad_lcsc`, `bom.sch_pcb_mismatch`, `bom.csv_*` | assembled parts have LCSC and MPN; schematic and board agree; BOM CSV matches the design | required | design-review checklist; JLCPCB BOM rules |

### 4.1 Decoupling distance

For every IC (reference `U`, `IC`, ...; regulators and ESD arrays are handled by their own rules) the detector groups the pads on power nets. When pin names are known (pad `pinfunction`, schematic symbol or netlist), only pins whose names look like supplies (`VDD`, `VCC`, `AVDD`, `IOVDD`, `VBAT`, `VIN`, `3V3`, `VREG`, ...) or have type `power_in` count; a pin with a known non-supply name on a power net (an address strap, an optocoupler collector) is skipped. For each power pin it measures the centre-to-centre distance to the nearest capacitor pad on the same net whose other pad is on ground, preferring capacitors of 1 µF or less. Over the limit is Minor; over twice the limit (on a non-module with named power pins) is Major. No capacitor at all is Major.

The 3 mm default is a screening value. Espressif's ESP32-C3 checklist asks for 0.1 µF "close to the pin(s)" without a number, and LearnEMC (summarised in `pcb-design/references/stackups-and-routing.md` section 5) shows location matters little between closely spaced planes and a lot with routed power or distant planes: a 4 mm capacitor over close planes is fine, the same capacitor fed by a 0.25 mm track on a 2-layer board is not.

False positives: modules with internal decoupling (the 10 mm module limit and Minor severity apply when value or footprint matches `module_regex`), one capacitor shared by two pins (the worse pin is reported), bulk-only rails the datasheet allows. Suppress per IC: `# review: ignore decoupling.distance U5`.

### 4.2 Exposed-pad thermal vias

A pad is an exposed pad when KiCad marks it as a heatsink pad (`pad_prop_heatsink`) or it is at least 1 mm² and four times the median pad area of its footprint. The detector counts board vias and plated footprint holes whose centres lie inside it. TI SLUA271 starts from 0.3 mm drills at about 1.0 mm pitch for demanding designs; `power-and-thermal.md` settles on 1.0-1.2 mm. The expected count is the number of 1.2 mm grid cells that fit in the pad, at least one. Worked example (computed): a 2.95 × 4.90 mm pad holds floor(2.95 / 1.2) × floor(4.90 / 1.2) = 2 × 4 = 8; six vias give a Minor finding. Zero vias under a regulator, driver or charger is Major. The land pattern in the part's datasheet wins: some MCU exposed pads only need a ground via or two, a 3 A buck needs as many as fit.

Pads that share one number inside a footprint (the 3 × 3 ground pads under an ESP32-C6-MINI-1) are one exposed pad: the detector reports once, counts the vias in and between the pads, and expects one via per crossing between them (four for a 3 × 3 field). The tab of a discrete transistor or diode (reference Q, D or T) without vias is a Note with low confidence: vias matter there only when the part dissipates, and the file cannot tell. Both rules came out of reviewing the generator's own templates in 0.13.0 (nine identical findings on one module, five on DPAK switches that lose a few milliwatts).

### 4.3 I2C pull-ups

I2C nets are found by name (`SDA`, `SCL`, `I2C1_SDA`, `PC1_SDA`; `SCLK` and `SDATA` do not match) and, for auto-named nets only, by two or more pins named SDA / SCL. UM10204 (Rev. 7.0, 2021, section 3.1.1) says both lines connect to the positive supply through a current source or pull-up resistor; MCU internal pull-ups (tens of kΩ) are too weak, so a missing pull-up is Major with medium confidence (a plug-in module may carry them). With pull-ups present the detector combines parallel resistors and compares the result with Rp(min) = (VDD − VOL) / IOL, VOL = 0.4 V at 3 mA. Worked example: at 3.3 V, Rp(min) = (3.3 − 0.4) / 0.003 = 967 Ω, so two 1.5 kΩ pull-ups in parallel (750 Ω) are reported. Above 10 kΩ it adds a Note to check Rp(max) = tr / (0.8473 × Cb) for the bus speed (`electronics-fundamentals/references/passives-and-rlc.md`).

### 4.4 USB-C CC resistors

USB-C receptacles are recognised by footprint or value (`USB_C`, `Type-C`); CC pads are `A5` / `B5` or pins named `CC1` / `CC2`. A sink presents Rd = 5.1 kΩ on each CC pin (Infineon's USB-C termination article: the UFP's Rd "is fixed at 5.1 kΩ"); one shared resistor is a known reason a C-to-C charger supplies no 5 V (`pcb-design/references/esp32-hardware.md`). Findings: CC1 and CC2 on one net (Major), CC unconnected (Major), pull-down outside 5.1 kΩ ± 10 % (Major), no pull-down (Major), a pull-up instead (Note: the port is a source). If an IC sits on the CC net (a PD or CC controller), the detector leaves the net to that IC's datasheet. The ± 10 % window is a setting. The Type-C specification, as tabulated in ST AN5225 Rev 7 (Table 6), allows Rd = 5.1 kΩ ± 20 % for a sink that does not read the source's current advertisement and requires ± 10 % for a sink that does (a 1.1 V ± 20 % clamp is the third option), so the default window flags the stricter case; use 1 % or 5 % 5.1 kΩ parts.

### 4.5 ESD near external connectors

For each connector the detector walks its non-ground nets (USB-C CC and SBU excluded) and looks for a pad of an ESD / TVS part (`esd_part_regex`: USBLC6, TPD*, PESD*, SMAJ*, SMBJ*, PRTR5V0*, SRV05, ...) on the same net, or one series part away (fuse, ferrite, diode, or resistor up to 1 kΩ), which covers the common connector → fuse → TVS order. TI SLVA680A (ESD Protection Layout Guide) asks to "place the TVS as near to the connector as design rules allow" and the protected IC "much further from the TVS than the TVS is to the connector", with no number; the detector reports a TVS more than 10 mm from the connector pad, or farther from it than the nearest IC pad on the same net.

Severity of a missing ESD part: Major for USB data lines, Minor for other lines of external connectors (USB, terminal blocks, barrel jacks, RJ45, SMA), Note for pin headers. Nets that only reach relay contacts, fuses, varistors or other connectors are skipped (they need surge parts, see `protection-and-mains-safety.md`), and so are power rails that leave through several connectors once a TVS is on the rail. List internal connectors in `esd_exempt_refs`; list a header that does leave the box in `esd_external_refs`.

### 4.6 Crystal load capacitors

Crystals are `Y` / `X` parts with a crystal footprint or a Hz value; oscillators (footprint `Oscillator`) are skipped. Each signal pin needs a capacitor to ground (Major when missing, medium confidence: some MCUs integrate load capacitors). Load capacitors more than 5 mm from the crystal or a crystal more than 10 mm from its IC are Minor; the IC search follows a series resistor on the oscillator output. With two capacitors found it adds a Note with the load estimate from ST AN2867, CL = C1 × C2 / (C1 + C2) + Cstray. Worked example: 15 pF and 15 pF with 3 pF stray give 7.5 + 3 = 10.5 pF; compare with the CL on the crystal datasheet (C1 = C2 = 2 × (CL − Cstray)).

### 4.7 Reset and enable pins

Reset nets are found by name (`NRST`, `RESET`, `RST_N`, `~{RESET}`, `MCLR`, `XRES`, `RUN`, `CHIP_EN`, `CHIP_PU`) or by pin name on auto-named nets. With neither a pull-up nor a capacitor the finding is Minor with low confidence, because many MCUs have an internal reset pull-up: check the datasheet. For Espressif parts (value or footprint matching ESP32 / ESP8266 / WROOM / WROVER) the `EN` pin is checked against Espressif's ESP32-C3 schematic checklist: CHIP_EN "must not be left floating", and the RC delay is "usually R = 10 kΩ and C = 1 μF". Missing both is Major; missing one is Minor.

### 4.8 Regulator capacitors

Regulators are recognised by value or MPN (`regulator_part_regex`: AMS1117, AP2112, LM1117, XC6206, ME6211, TLV75*, MP1584, TPS5*, TPS6*, ...) or by pins named VIN / VOUT (or IN / OUT) on parts with up to eight pads. Every input or output net (pins named like VIN / VOUT, or power nets) needs a capacitor to ground: missing is Major, more than 5 mm away is Minor. The value, dielectric and voltage rating come from the datasheet; the detector only lists what it found. For switching regulators read `power-and-thermal.md` section 6: the input capacitor closes the hot loop and belongs at the pins, before anything else.

### 4.9 Net connectivity

- `net.single_pad`: a named net on one pin (Minor; Note for KiCad's auto-names). KiCad's own `unconnected-(...)` nets for unused pins are ignored.
- `net.near_duplicate`: names that are equal after removing case, `+`, `_`, `-` and spaces, with voltage spellings unified (`+3V3`, `3V3`, `3.3V`). Differently named labels are different nets; Major.
- `net.unrouted`: nets with two or more pads but no track, via or zone. When more than half the nets have no copper the board is treated as unrouted and one Note is reported instead. KiCad's DRC (`unconnected_items`) is the authority because it understands zone connectivity.

### 4.10 Track width for power nets

Two checks. First, every power-net segment longer than the neck-down length (1 mm, or any segment that does not touch a pad) must be at least its net class track width from the `.kicad_pro` (net class patterns and assignments are read; the comparison only runs when the class is wider than Default). Second, for nets with a configured current the narrowest segment must reach the IPC-2221 width:

- I = k × ΔT^0.44 × A^0.725, k = 0.048 (outer layers) or 0.024 (inner), ΔT in °C, A in mil², I in A.
- A = (I / (k × ΔT^0.44))^(1/0.725); W [mil] = A / t [mil], t = 1.378 mil per ounce (35 µm).

Worked example: 1.5 A, 10 °C, 1 oz outer: A = (1.5 / (0.048 × 10^0.44))^1.379 = 28.5 mil², W = 28.5 / 1.378 = 20.7 mil = 0.525 mm. A 0.2 mm VBUS track is reported as Major. Check: 1 A gives 0.30 mm, matching Table A of `power-and-thermal.md`.

Copper thickness comes from the board's stackup when it has one, otherwise from `copper_oz_outer` / `copper_oz_inner` (1 oz and 0.5 oz, the usual JLCPCB 4-layer build). `power-and-thermal.md` warns that IPC-2221 overrates external traces above a few amps; set `width_method = "ipc2152"` to use the IPC-2152 universal-chart fit from that file (Ac = (117.555 × ΔT^-0.913 + 1.15) × I^(0.84 × ΔT^-0.108 + 1.159), 1 A at 10 °C → 0.29 mm). If a zone carries the net, confidence drops to medium: a pour may carry most of the current.

### 4.11 USB pair skew

Pairs are found by suffix (`+`/`-`, `_P`/`_N`, `DP`/`DM`, `DP`/`DN`) on names that look like USB (`pair_regex`). Each line's length is followed through up to two series resistors, so `USB_DP` + `RP_DP` is compared with `USB_DN` + `RP_DM`. TI SPRAAR7 limits intra-pair skew to 50 mil (1.27 mm), the plugin's default; more is Minor (full-speed USB tolerates far more, high-speed does not). Equal lengths with unequal via counts give a Note. Worked example from the RP2040 template: 11.92 + 4.62 = 16.54 mm against 10.88 + 4.76 = 15.65 mm, 0.89 mm, inside the limit.

### 4.12 Copper to board edge

The outline is every Edge.Cuts line, arc, circle, rectangle and polygon (board and footprint graphics). Pads (by outline), tracks (minus half width), vias (minus half diameter) and every vertex of filled zone polygons are measured to the nearest outline segment through a 2 mm spatial grid. JLCPCB asks for 0.2 mm to a routed edge and 0.4 mm to a V-cut (`jlcpcb-dfm-assembly.md`). Findings are grouped per footprint, net or zone layer, with the closest point as the location. Connectors are Minor (edge-mounted USB receptacles and card-edge pads overhang on purpose; confirm with the fab or list them in `edge_exempt_refs`); everything else is Major. No outline at all is Major (`fab.no_outline`).

### 4.13 Silkscreen over pads

Silkscreen lines, rectangles, circles, arcs and polygons (board and footprint graphics on F.SilkS / B.SilkS) are tested against pads of the same side that have copper or mask openings there. Overlap (width / 2 included) is Minor; the fab clips silkscreen at mask openings, so the mark may disappear. Text is not checked: rely on KiCad DRC `silk_over_copper` and look at a render. JLCPCB's silkscreen-to-pad minimum is 0.15 mm; set `silk_pad_clearance_mm = 0.15` to report near misses too.

### 4.14 Fiducials and tooling holes

With SMD parts on the board and fewer than two fiducial footprints the detector adds a Note with the fiducial and NPTH counts and the assembled sides. JLCPCB's Standard PCBA needs edge rails and fiducials and it can add them on the rails; its article gives a 1 mm copper dot with a 2 mm mask opening, three to four per board or panel (`jlcpcb-dfm-assembly.md`). Tooling (positioning) holes belong on the rails; the detector does not judge them.

### 4.15 Pours tied together (`emc.pour_stitching`)

For every net whose zones are filled on two or more copper layers (normally GND on both sides of a 2-layer board, or outer pours over inner planes) the detector looks at two things. An island of an outer-layer pour of at least `pour_island_min_mm2` (4 mm²) with no via and no plated through-hole pad of its net inside is `emc.pour_island` (Minor, high confidence): KiCad keeps an island that touches one pad, and such copper hangs on the net at one point and carries no return current. Then the detector fills the net's copper of every layer into a 1 mm grid and measures, for every cell where two layers overlap, the distance to the nearest via or plated hole of the net; when more than 5 % of that area is farther than `stitch_max_mm` (10 mm) it adds the Note `emc.stitching_sparse` with the worst distance and its place. The plugin's EMC reference derives λ/20 spacing (about 7 mm for 1 GHz, 3 mm for 2.45 GHz in FR-4); set `stitch_max_mm` to what the board's highest frequency needs.

False positives: an island under an IC that the pins tie to ground all round (decide by its size), copper areas of a power net drawn on two layers on purpose and joined elsewhere. Zone fills must be in the file (run on the routed copy, zones filled). The generator's `route.py` adds stitching vias itself from 0.13.0.

### 4.16 Fast nets over gaps in the next layer (`emc.plane_gap`)

Return current at high frequency flows in the copper directly under the trace; where that copper has a gap the current goes round it and the loop radiates (TI SPRAAR7, summarised in `pcb-design/references/emc-design-and-precompliance.md` section 3). The detector takes every track of a net whose name matches `fast_net_regex` (USB data lines `D+` / `D−` / `DP` / `DN`, `_P` / `_N` pairs, `CLK` / `SCK` / `SCLK` / `MCLK` / `BCLK`, crystal pins, `RF` / `ANT`, SDIO, Ethernet, MIPI, LVDS), samples its centre line every 0.125 mm and tests each sample against the ground and power zone fills of the adjacent copper layer: B.Cu for F.Cu on a 2-layer board, In1.Cu for F.Cu and the last inner layer for B.Cu on 4 or more layers. Tracks on inner layers and outer layers whose neighbour has no zone at all are skipped. It reports the length over gaps, the number of gaps and the longest one: Minor when the longest gap reaches `plane_gap_max_mm` (2 mm), a Note when the net only crosses narrow cuts (another track's clearance) that add up to at least 3 mm.

On an autorouted 2-layer board this finds the USB pair and the crystal lines almost every time: bottom tracks cut the bottom pour under them. Route those nets first and keep the other layer free under them, or move to 4 layers. False positives: a short run from a pad through that pad's own clearance in a pour, nets that match the pattern but are slow (a 1 Hz `CLK`): list them in `ignore`.

### 4.17 Return vias (`emc.return_via`)

Each via of a fast net (same pattern) needs a ground via or plated ground hole within `return_via_max_mm` (5 mm; SPRAAR7 asks for one within 200 mil of a signal via that changes reference layer), so the return current can follow the signal to the other layer. One Minor finding per net with the number of such vias and the largest distance. The generator's stitching step places these vias for the nets in `config.ROUTE['critical']`.

### 4.18 BOM fields

Assembled parts are those in the BOM, not DNP, with pads, excluding mounting holes, fiducials, test points, logos and net ties. Missing LCSC numbers are Major (`require_lcsc`, the default for JLCPCB assembly); missing MPNs are Minor; LCSC values that do not look like `C123456` are Minor; schematic and board disagreeing is Major. With `--bom` the detector also compares a JLCPCB-style CSV (Designator / LCSC Part # / Manufacturer Part columns, references comma separated) with the design and reports missing, extra and mismatched designators. It never checks stock or prices: open each LCSC page by hand and date the check.

## 5. KiCad 10 ERC and DRC with `kicad-cli`

Commands and flags below were checked against `kicad-cli` 10.0.6's `--help` and the KiCad 10.0 CLI documentation (October 2026):

```sh
kicad-cli version                                                     # 10.0.6
kicad-cli sch erc --format json --severity-all --units mm -o erc.json board.kicad_sch
kicad-cli pcb drc --schematic-parity --format json --severity-all --units mm -o drc.json board.kicad_pcb
# fail on errors only: report errors and set a non-zero exit code when any exist
kicad-cli sch erc --format json --severity-error --exit-code-violations -o erc-errors.json board.kicad_sch
kicad-cli pcb drc --schematic-parity --format json --severity-error --exit-code-violations -o drc-errors.json board.kicad_pcb
```

- Without `--exit-code-violations` both commands exit 0 even when they find violations. With it, the documentation says the exit code is 0 with no violations and 5 with any; DRC on a board with three silkscreen warnings and `--severity-all` returned 5, and 0 with `--severity-error`.
- `--schematic-parity` needs the `.kicad_sch` with the same base name next to the board; it reports missing or extra footprints, value and net differences.
- `--refill-zones` refills zones before DRC; the board is saved only with `--save-board` as well. Use it when zones may be stale.
- JSON reports: DRC has `violations`, `unconnected_items` and `schematic_parity` lists, each item with `type`, `severity`, `description` and `items` (each with `description`, `pos` {x, y} and `uuid`), plus `kicad_version`, `coordinate_units` and `ignored_checks`. ERC has `sheets`, each with `path` and `violations` in the same item format.
- Keep the project's library tables (`sym-lib-table`, `fp-lib-table`) and libraries with the project; without them ERC adds `lib_symbol_issues` and `footprint_link_issues` warnings.

`kicad_review.py --kicad-cli` runs ERC and DRC (with parity when a schematic exists) into a temporary folder, converts every item to a finding (`kicad.erc.<type>`, `kicad.drc.<type>`; severity as in section 1.2; refs taken from the item descriptions; the first item position as location) and merges them with its own findings. `--report-dir reports` keeps the two JSON files. `--no-detectors` runs only KiCad's checks.

When KiCad 10 lives in a chroot or container whose paths differ from the host's (as in the kicad-generator setup), give the command and a path map; files must be under the mapped folder:

```sh
python3 kicad_review.py /tmp/work/board --kicad-cli \
  --kicad-cli-cmd "chroot /opt/k10 /usr/bin/env -i PATH=/usr/bin:/bin HOME=/root kicad-cli" \
  --path-map /tmp/work=/work --report-dir /tmp/work/reports
# or: export KICAD_CLI=...  (the generator's variable is read too, and the older KICAD10_CLI / KICAD10_PATHMAP)
```

With Docker on a desktop (image tags in section 8):

```sh
docker run --rm -v "$PWD:/work" -w /work -u "$(id -u):$(id -g)" -e HOME=/tmp kicad/kicad:10.0.6 \
  kicad-cli pcb drc --schematic-parity --format json --severity-all -o reports/drc.json hardware/board/board.kicad_pcb
```

Setting `HOME` to a writable folder lets `kicad-cli` create its configuration when the container runs as your user (common practice).

## 6. The evidence gate

Datasheet claims ("needs 1 µF on the input", "pin 22 is VDD_SPI") go wrong when a number is remembered from a similar part. `review_gate.py` makes each claim carry its evidence and checks it. Citation format, on any finding (from `kicad_review.py`, a manual review or parallel review agents):

```json
{"rule": "regulator.caps", "severity": "Major", "title": "U3 input capacitor below the datasheet minimum",
 "refs": ["U3", "C7"],
 "citations": [{"datasheet": "datasheets/AP2112.pdf", "page": 4, "quote": "input capacitor of 1uF"}]}
```

The flat form `{"datasheet": "x.pdf", "page": 4, "quote": "..."}` on the finding works too, and a citation may give `"mpn"` or `"ref"` instead of a path when `--manifest datasheets.json` is passed. Relative paths resolve against `--datasheet-dir`, then the findings file's folder, then the current folder. A quote may skip words with `...`; the fragments must appear in that order.

```sh
python3 review_gate.py findings.json                                   # writes findings.gated.json
python3 review_gate.py findings.json --manifest datasheets.json --page-slack 1 --markdown gate.md
python3 review_gate.py findings.json --require-citation               # datasheet-claim review: no citation, no pass
```

How a citation is checked:

1. The PDF must exist; its SHA-256 goes into the report and is compared with the manifest when one is given (a mismatch adds a warning: the file changed since it was recorded).
2. `pdftotext -layout -q -f N -l N file.pdf -` extracts only the cited page (`--page-slack 1` also tries the pages either side, for printed versus PDF page numbers; the report says where it was found).
3. Both texts are normalised: Unicode NFKC (ligatures such as "ﬁ" become "fi", full-width forms, non-breaking spaces), dashes and minus signs to "-", curly quotes to straight, micro signs to "u", ohm signs to "ohm", soft hyphens removed, words broken at line ends joined ("capa-/citor") or kept hyphenated ("high-/speed"), whitespace collapsed, case folded.
4. The quote matches exactly after normalisation, or ignoring whitespace (tables in layout mode break spacing). Anything else is "none", and the closest passage is reported to help fix the citation.

| Status | When | In the final list |
|---|---|---|
| verified | every citation found on its page (or within the slack) | yes |
| quarantined | a quote not found on the cited page; a page that does not exist; no page given and the quote not anywhere in the file | no; only with `--include-quarantined`, titled `[QUARANTINED]` and flagged |
| unverifiable | PDF missing; no page given (pages where the quote occurs are listed); quote under 12 characters; page without a text layer | yes, titled `[UNVERIFIED]` and flagged |
| uncited | no citation (measurements from the files) | yes, unless `--require-citation` |

Exit code 1 when anything is quarantined, so a script or CI step stops there. Scanned datasheets have no text layer and come out unverifiable: read the page and say so in the report.

## 7. Datasheet manifest

`datasheets.json` sits next to the project (or where `[datasheets] manifest = "..."` in `boulder.toml` points) and lists one entry per part number:

```json
{"version": 1, "updated": "2026-10-10", "datasheets": [
 {"key": "mpn:diodes ap2112k-3.3trg1", "mpn": "Diodes AP2112K-3.3TRG1", "manufacturer": "Diodes", "lcsc": "C51118",
  "refs": ["U3"], "values": ["AP2112K-3.3"], "url": "https://www.diodes.com/...pdf",
  "local_path": "datasheets/AP2112.pdf", "sha256": "…", "retrieved": "2026-10-10",
  "source": "manufacturer website", "status": "present", "notes": ""}]}
```

```sh
python3 datasheets.py import --sch board.kicad_sch           # pending entries for every BOM part (or --pcb, --bom JLCPCB.csv)
python3 datasheets.py missing --sch board.kicad_sch --skip-passives
python3 datasheets.py add --mpn "Diodes AP2112K-3.3TRG1" --file datasheets/AP2112.pdf --source "manufacturer website"
python3 datasheets.py add --mpn RP2040 --url https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf --fetch
python3 datasheets.py verify            # exit 1 when a file is missing or its hash changed
python3 datasheets.py verify --update   # record hashes of files that have none (never overwrites a mismatch)
```

Rules the tool enforces: it never searches for parts, never builds URLs from part numbers, never calls LCSC or JLCPCB APIs and never scrapes product pages. It downloads only with an explicit `--url` and `--fetch`, as one request through `urllib` (which honours `HTTP_PROXY`, `HTTPS_PROXY` and `NO_PROXY`; `--cafile` or `REQUESTS_CA_BUNDLE` sets the CA bundle), refuses distributor API or search URLs, refuses anything that is not a PDF (`%PDF-` header) and does not overwrite an existing file without `--force`. Prefer the manufacturer's copy of a datasheet over a distributor mirror; distributor copies may be old revisions. Where a site blocks scripts, save the PDF in a browser and use `add --file`.

Workflow for a review: `import`, then save the datasheets of every active part and anything unusual, `add --file` each one, `missing --skip-passives` until it is empty, cite pages and quotes in the findings, `review_gate.py --manifest datasheets.json`, and `verify` before each later review.

## 8. CI with GitHub Actions

`examples/ci/kicad-checks.yml` runs in KiCad's official image. As of October 2026 Docker Hub lists `kicad/kicad` tags `10.0` (follows the newest 10.0.x), `10.0.6` (fixed) and `10.0-full` / `10.0.6-full` (adding 3D models); KiCad's download page names the image as intended for `kicad-cli` use. The workflow:

1. Checks out the repository (`actions/checkout@v5`) in the container, running as root because neither KiCad's Docker page nor the image's Docker Hub description states its default user (the Dockerfile lives at https://gitlab.com/kicad/packaging/kicad-cli-docker), and installs `python3` if the image lacks it.
2. ERC and DRC with schematic parity: one run with `--severity-all` for the full JSON report, one with `--severity-error --exit-code-violations` that decides failure. Both steps use `continue-on-error`, so the later steps still run; the last step fails the job when either step's `outcome` is `failure` (GitHub: `outcome` is the result before `continue-on-error` is applied).
3. `kicad_review.py` with `-o reports/kicad_review.json`, also as `continue-on-error`: candidates inform the reviewer and do not block a merge. Remove `continue-on-error` from that step to block on Major findings.
4. Production files: Gerbers with the board's own plot settings (`--board-plot-params`), Excellon drill files with separate PTH / NPTH and Gerber drill maps, a JLCPCB-style BOM from `sch export bom` (fields Value, Reference, Footprint, LCSC, MPN, quantity; grouped by value, footprint and LCSC; no reference ranges), a KiCad position file (CSV, mm, both sides) and a zip of the Gerbers.
5. Uploads `reports/` and `production/` with `actions/upload-artifact@v6`, even when a check failed.

Before relying on it: set `PROJECT_DIR`, `PROJECT_NAME` and `REVIEW_SCRIPTS`; commit the project's library tables and libraries; pin `kicad/kicad:10.0.6` if you want builds that do not change under you; and compare the CI position file with JLCPCB's CPL rules (`kicad-generator/references/production-files.md`): JLCPCB uses other column names and its rotations must be checked in its placement preview.

## 9. Worked example: the CH32V003 template

The routed KiCad 10 copy of `kicad-generator/templates/ch32v003` (32 × 26 mm, 20 footprints) is a test fixture. `kicad_review.py` reports 8 candidates, none Major:

| Finding | Evidence | Verdict after checking |
|---|---|---|
| `decoupling.distance` U1 VDD (pin 6) | C3 100 nF pad 4.38 mm from the pin (limit 3 mm) | real; move C3 next to pin 6 or justify with the ground pour |
| `regulator.caps` U2 +5V | nearest capacitor C1 16.8 mm away (limit 5 mm) | real; C1 sits at the USB connector; add a capacitor at U2's input or move C1 |
| `power.track_width_netclass` +5V | 1.8 mm narrower than net class Supply (0.5 mm), down to 0.38 mm | check the current: an LDO at a few hundred mA is fine on 0.38 mm |
| `thermal.exposed_pad_vias` U1 pad 21 | 1.65 × 1.65 mm GND pad, 0 vias, grid allows 1 | read the CH32V003 datasheet; at least one ground via is usual |
| `esd.missing` J1 VBUS | USB-C (power only) without a TVS | decide by environment; Minor |
| `assembly.fiducials`, `esd.missing` J2 / J3 | headers, no fiducials | Notes |

USB-C CC (two 5.1 kΩ), I2C pull-ups (R5, R6 4.7 kΩ) and the BOM fields pass. KiCad 10 ERC reports 0 violations; DRC 0 unconnected items, 0 parity issues and 3 silkscreen warnings, merged as Minor findings. The tests also move C3 10 mm away (the finding becomes Major) and beside the pin (it clears); the broken fixture in `scripts/tests/fixtures/broken/` holds one example of every rule.

## 10. Corrections to common advice

- "Script KiCad boards with `import pcbnew`." The SWIG bindings are deprecated as of KiCad 9.0 with removal planned for 11.0, and KiCad 7's module cannot read KiCad 10 files. Parse the files (this skill's `kisexp.py`) or use the IPC API with a running KiCad, and use `kicad-cli` for checks and exports.
- "kicad-cli DRC fails the build when the board has errors." It exits 0 unless `--exit-code-violations` is given (then 5 with any violation of the reported severities). Choose the severities you want to fail on.
- "A clean DRC means a reviewed board." DRC checks geometry against rules; it does not see a far capacitor, a shared CC resistor or missing I2C pull-ups. Run both.
- "Decoupling capacitors must be within X mm, always." The distance matters with routed power or distant planes and much less between close planes (LearnEMC). Treat the 3 mm default as a screen and read the layout.
- "IPC-2221 widths are safe at any current." `power-and-thermal.md` shows its external widths are about half the IPC-2152 width at 5 A; above a few amps use `width_method = "ipc2152"`.
- "Any ESD diode on the line protects it." Placement decides: TI SLVA680A puts the TVS at the connector with the protected IC much further away, no stub, no via between connector and TVS.
- "Search the PDF for the quote." PDF text breaks words across lines, replaces "fi" with a ligature, mixes micro signs and minus signs. Normalise both sides and limit the search to the cited page, or a correct quote fails and a wrong page passes.
- "Grab the datasheet from the distributor API." Distributor APIs and scraping are off limits for this plugin and distributor copies may be stale; use the manufacturer's PDF and record where and when it came from.

## 11. Running the checks over many projects (`corpus_run.py`)

A reviewer that has only seen its author's boards proves little. `scripts/corpus_run.py` fetches a list of public KiCad projects at pinned commits into a cache folder, runs `kicad_review.py` on up to four boards of each (taken from the middle of the size range, so panels and tiny adapters drop out) and writes a report: per board the status (`ok`, `refused` with the tool's own error code, `crash`, `detector_error`, `timeout`), the run time, the file version and the findings per rule; in the summary the share of boards each rule fires on.

```sh
python3 corpus_run.py pin  my-repos.txt -o corpus.txt        # resolve each HEAD to a commit (git ls-remote)
python3 -I corpus_run.py run corpus.txt -o report.json       # fetch once, review, print the summary; exit 1 on a crash
python3 corpus_run.py show report.json
```

- `examples/corpus/corpus.txt` is the list used below: 24 public projects (OLIMEX ESP32 boards, HackRF, Corne, Fomu, Sensor Watch, Bitaxe, LumenPnP, a Jetson Nano baseboard, Solo, Jumperless, LibreSolar, Winterbloom, OrangeCrab, ButterStick, pico-ice and others). The files belong to their authors under their own licences: the script reads them and the report holds names, commits, counts and times only. Do not copy them into a project.
- The script never runs anything from the fetched projects; KiCad files are read as text. Use `python3 -I` so nothing in a fetched folder can be imported.
- First run, 10 November 2026: 72 boards (41 two-layer, 19 four-layer, 5 six-layer, 2 eight-layer, 5 without a layer table; file formats from KiCad 4 to KiCad 10; 6,894 footprints and 170,993 track segments in all). All 72 were read: no crash, no detector error, no timeout; median 0.3 s per board, the slowest 11.5 s.
- What the firing rates showed, and what changed because of them in 0.13.0: auto-named one-pin nets gave 898 findings on 41 boards, now one Note per board (92 findings); pour islands gave 150 findings on 14 boards, now one per net and layer (23).
- Rules that fire on more than half of finished public boards are context, not defects, on a board that was never meant for JLCPCB assembly: `bom.missing_mpn` (79 %), `bom.missing_lcsc` (76 %), `esd.missing` (71 %, mostly Notes on internal headers), `net.single_pad` (57 %), `silk.over_pads` (56 %). Switch them off for such a review with `--set disable=bom.fields` or raise `--min-severity`.
- The new EMC rules on the same boards: `emc.plane_gap` on 36 %, `emc.return_via` on 26 %, `emc.pour_island` on 19 %, `emc.stitching_sparse` on 6 %.

This is a robustness test of the tool, not a judgement of those boards: every finding is still a candidate that somebody has to check against the design's intent. To grow the corpus, add repositories to a list, `pin` it and keep the pinned list with the report.

## Sources

- KiCad developer documentation, PCB Python Bindings: https://dev-docs.kicad.org/en/apis-and-binding/pcbnew/ (SWIG bindings deprecated as of 9.0, removal planned for 11.0, IPC API recommended)
- KiCad 10.0 command-line interface documentation: https://docs.kicad.org/10.0/en/cli/cli.html (DRC options, `--exit-code-violations` exit code 5, `--refill-zones` / `--save-board`, Gerber and drill export options); option lists of ERC, netlist, BOM and position export taken from `kicad-cli` 10.0.6 `--help`
- KiCad Docker images: https://www.kicad.org/download/docker/ and Docker Hub tag list https://hub.docker.com/r/kicad/kicad (image name, tags 10.0, 10.0.6, -full variants, as of October 2026); Docker Hub repository description https://hub.docker.com/v2/repositories/kicad/kicad/ (intended for kicad-cli in CI, Dockerfile repository link, no default user stated)
- GitHub Actions contexts reference: https://docs.github.com/en/actions/reference/workflows-and-actions/contexts (`steps.<id>.outcome` versus `conclusion` with `continue-on-error`)
- actions/checkout README and actions/upload-artifact releases: https://github.com/actions/checkout , https://github.com/actions/upload-artifact/releases (Node 24 runtime in checkout v5 and upload-artifact v6)
- Poppler `pdftotext` 24.02.0 `-h` output (`-f`, `-l`, `-layout`, `-q`): https://poppler.freedesktop.org/
- NXP UM10204, I2C-bus specification and user manual, Rev. 7.0, 2021: https://www.nxp.com/docs/en/user-guide/UM10204.pdf (pull-up or current source on SDA / SCL, section 3.1.1); Rp formulas as summarised in `electronics-fundamentals/references/passives-and-rlc.md`
- Infineon knowledge base, Termination resistors required for the USB Type-C connector: https://community.infineon.com/t5/Knowledge-Base-Articles/Termination-Resistors-Required-for-the-USB-Type-C-Connector/ta-p/253544 (Rd 5.1 kΩ on the CC pins of a UFP)
- ST AN5225 Rev 7 (June 2023), USB Type-C Power Delivery using STM32 MCUs and MPUs: https://www.st.com/resource/en/application_note/an5225-usb-typec-power-delivery-using-stm32xx-series-mcus-and-stm32xxx-series-mpus-stmicroelectronics.pdf (section 4.2, Table 6: Rd 5.1 kΩ ± 20 % without, ± 10 % with power-capability detection, 1.1 V ± 20 % clamp; Table 5: Rp values)
- TI SLVA680A, ESD Protection Layout Guide: https://www.ti.com/lit/an/slva680a/slva680a.pdf (TVS near the connector, protected IC further away, no stubs or vias before the TVS)
- Espressif ESP32-C3 schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html (CHIP_EN RC 10 kΩ / 1 µF, must not float; decoupling "close to the pin")
- TI SLUA271, QFN / SON PCB attachment: https://www.ti.com/lit/pdf/slua271 (thermal via drill and pitch), as summarised in `pcb-design/references/power-and-thermal.md` section 5.3
- TI SPRAAR7, USB 2.0 board design and layout guidelines: https://www.ti.com/lit/an/spraar7j/spraar7j.pdf (intra-pair skew 50 mil), as summarised in `pcb-design/references/stackups-and-routing.md`
- ST AN2867, oscillator design guide for STM8 and STM32: https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf (load capacitance formula, placement)
- IPC-2221 trace current formula and IPC-2152 fit, with constants and tables, as documented in `pcb-design/references/power-and-thermal.md` section 2 and its sources
- JLCPCB capabilities and assembly articles, as summarised in `pcb-design/references/jlcpcb-dfm-assembly.md`: https://jlcpcb.com/capabilities/pcb-capabilities (copper to edge 0.2 mm routed / 0.4 mm V-cut, silkscreen to pad 0.15 mm), https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly (BOM), fiducial and rail article listed in that file
- LearnEMC decoupling articles, as summarised in `pcb-design/references/stackups-and-routing.md` section 5 (when capacitor location matters)
