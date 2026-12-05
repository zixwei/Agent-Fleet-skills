# Changing a board that already exists: revisions, ECOs, rework and KiCad workflow

Use this file when a board has been ordered, built or delivered and something must change: to name the new revision and decide what else changes with it (silkscreen, BOM, CPL, firmware), to write the engineering change order (ECO), to rework boards already built, to carry the change through KiCad or the generator without breaking what works, to compare two revisions, and to keep one firmware working across board revisions. Elsewhere: the generator's build, delivery and archive rules in `kicad-generator/SKILL.md` and `kicad-generator/references/production-files.md`; mistakes found on real boards in `kicad-generator/references/lessons-learned.md`; the review to repeat after every change in `pcb-design/references/design-review-checklist.md` and the `board-review` skill; JLCPCB BOM, CPL and rotation rules in `pcb-design/references/jlcpcb-dfm-assembly.md`; firmware version and changelog conventions in `embedded-firmware/references/architecture.md` section 10; ESP32-S3 ADC pins and accuracy in `pcb-design/references/esp32-hardware.md` section 5.3; when a change needs new compliance tests in `pcb-design/references/compliance-ce-fcc.md`.

Markers: **(verified in KiCad 10.0.6)** means the menu text, option or command was read from the KiCad 10.0.6 installation in the workspace or run there. **(computed)** is calculated in this file. **(common practice)** is widely used without an authoritative source.

## Quick rules

1. Never change a design under an existing revision name. Every board sent to a fab gets a new `REV`, and its production files get new names (`kicad-generator/references/production-files.md`).
2. Write the ECO before touching files: problem, evidence, change, affected files, verification, cut-in. A change without a record is the one nobody can explain six months later.
3. Change the schematic first, then update the PCB from it. Never fix a netlist error only in the PCB.
4. Keep reference designators stable across revisions. Annotate only new parts ("Keep existing annotations"); never re-annotate the whole design, because the BOM, CPL, assembly guide, firmware comments and ECOs all name parts by reference.
5. Lock connectors, mounting holes, modules and other mechanically fixed parts before updating the PCB (verified in KiCad 10.0.6: "Delete footprints with no symbols" removes unlocked footprints only).
6. After every change run ERC, DRC with "Test for parity between PCB and schematic" and refilled zones, and the review checklist on the changed area. Zero errors, zero unconnected, every warning explained.
7. Compare the old and new revision with exported data, not by eye: netlist diff, BOM and CPL diff, and an image diff of every copper and silkscreen layer (section 5.6). KiCad 10.0.6 has no built-in board-to-board diff.
8. Put the revision on the silkscreen from the title block with the `${REVISION}` text variable, or from `config.REV` in a generated project, so the copper, the files and the title block cannot disagree.
9. Regenerate BOM and CPL for every revision, even when "only a trace moved". Recheck every new or substituted part on its LCSC page and in JLCPCB's assembly stock.
10. A part substitution on the same footprint keeps the PCB revision but still needs an ECO and an assembly suffix on the BOM (section 1.3).
11. Rework with 30 AWG Kynar-insulated wire, from pad to pad, short and fixed down; cut traces with two cuts and remove the copper between; check continuity before and after power (section 4).
12. Mark every reworked board with the ECOs applied, on the board itself.
13. Give every board revision a readable hardware ID (resistor ladder on an ADC1 pin or GPIO straps) and make the firmware refuse to drive outputs on an unknown ID (section 7).
14. Keep the generator project files as the source of truth until the user edits the PCB by hand; from then on the KiCad project is the source, and the README must say so (section 8).
15. Reassess compliance when a change touches the radio, the antenna area, filters, clocks, mains spacing or the enclosure; keep the ECO in the technical file.

## 1. Revisions

### 1.1 Naming

Use a product prefix and MAJOR.MINOR, for example `L1.0` → `L1.1` → `L1.2` for the small board of a family and `P1.0` for the large one, with firmware versions that carry the same prefix (`L1.2.0`) (`embedded-firmware/references/architecture.md` section 10):

| Part of the name | Bump when | Example |
|---|---|---|
| MAJOR | Form, fit or firmware compatibility changes: outline, mounting holes, connector positions or pinout, MCU or module family, a GPIO map the old firmware cannot run on | P1.3 → P2.0 |
| MINOR | Any other change that goes to the fab: copper, footprints, parts that need a new footprint, silkscreen, stackup | P1.0 → P1.1 |
| Assembly suffix | Same PCB, different BOM: value change, substitution on the same footprint, DNP change | P1.1-A2 |
| ECO number | Every change, including rework of built boards | ECO-007 |

- Never reuse a revision name, even for a board that was never ordered. Skipped numbers cost nothing; two different boards called P1.1 cost a lot (common practice).
- Builds of the same circuit in different technologies get different names, not different revisions: a through-hole board and its SMD version (`-SMD` in the name) share the revision number because they share circuit, nets and firmware.
- Prototype revisions can use a letter or `0.x` (P0.3) until the first board ships to a customer; then start at 1.0 (common practice).

### 1.2 What must change with a new revision

| Item | What to change | Where |
|---|---|---|
| Silkscreen | Board name and revision; optionally a date code and a serial-number box | `${REVISION}` text in KiCad; `config.SILK['free']` in the generator |
| Title block | Rev and date on every schematic sheet and the PCB | KiCad: Page Settings; generator: `REV`, `DATE` in `config.py` |
| File names | Production files carry the revision | Generator: `PREFIX` defaults to `NAME_REV` |
| Gerbers and drill | Regenerate; new zip name | `kicad-generator/references/production-files.md` |
| BOM and CPL | Regenerate; recheck every changed line and the rotations of new footprints | section 6 |
| Assembly guide and connector pinouts | Regenerate or update | `make_guide.py` |
| Firmware | Board support for the new revision: pin map, hardware ID table, feature flags | section 7 |
| README and changelog | Revision, date, what changed and why, what was checked, ECO numbers | project README |
| Archive | Copy the previous revision's production files to `archive/<REV>/`; never overwrite | `ask-gela/references/project-phases.md` |
| Compliance documents | If the change affects EMC, radio, safety or cybersecurity: assessment, retest decision, technical file, declaration | `compliance-ce-fcc.md` |
| Labels and enclosure artwork | If the product label shows the hardware revision or regulatory marks | technical file |

### 1.3 Revision text on the board

- KiCad: put a text item on F.Silkscreen containing `${REVISION}`; KiCad fills it from the board's title block (the variable is present in the KiCad 10.0.6 drawing sheet) (verified in KiCad 10.0.6). Set the revision once in File > Page Settings and check the silkscreen in the 3D view.
- Generator: `config.py` is Python, so derive the label from the same variable the title block uses:

```python
REV = '1.1'
SILK = dict(conn={...},
            free=[('DIN-IO P%s' % REV, 'F.SilkS', 1.5, 0.2, (180.0, 90.0), 20.0)])
```

- Leave a small silkscreen box for a hand-written serial number and a row of numbered ECO boxes to tick when a board is reworked (common practice).

## 2. The ECO record

Write one ECO per change, numbered in a log in the project README, and keep the full record in `docs/eco/ECO-<nnn>.md`.

```markdown
# ECO-007: <one-line title>

- Date / author / approved by: 2026-10-10 / <name> / <customer or lead>
- Applies to: DIN-IO P1.0 (boards S/N 0001-0020 built), cut in at P1.1
- Type: PCB change | BOM change | rework only | firmware dependency

## Reason
- Symptom: <what was seen, by whom, how often, conditions>
- Root cause: <what is wrong, with evidence: measurement, scope capture, calculation, datasheet page>
- Risk if not changed: <safety, field failure, compliance, cost>

## Change
- Schematic: <sheet, references, old → new>
- Layout: <area, nets, footprints, keep-outs>
- BOM: <reference, old part / LCSC → new part / LCSC, checked on <date>, stock>
- Firmware: <version that supports it, pin or config change, hardware ID value>

## Affected files
- netlist.py, parts.json, placement.py, config.py (or .kicad_sch / .kicad_pcb)
- production/<PREFIX>_BOM.csv, _CPL.csv, Gerbers, assembly guide
- firmware config.h, README changelog, compliance file if relevant

## Verification
- Bench: <reworked board, test, measured value, pass criterion>
- Design checks: ERC 0 errors; DRC 0 errors / 0 unconnected with schematic parity; review of the changed area
- Revision diff: netlist diff shows only the intended changes; image diff reviewed (attach)
- Compliance impact: none / pre-scan repeated / lab retest needed

## Cut-in
- New boards: from revision P1.1, order <number>
- Stock: P1.0 boards in stock reworked per instruction below / scrapped / shipped as is with firmware <version>
- Field units: no action / rework at next service / recall

## Rework instruction for existing boards (if any)
1. <step, with photo>
2. Mark the board: tick ECO box 7, or label "ECO-007"
```

ECO log in the README (newest first):

| ECO | Date | Title | Type | Cut-in | Rework of built boards | Firmware |
|---|---|---|---|---|---|---|
| ECO-007 | 2026-10-10 | Pulse input pull-ups 4.7 kΩ → 22 kΩ | BOM | P1.1-A2 | Optional, swap R11, R14, R15 | 1.1.0 (INPUT mode, no internal pull-up) |

The example row is modelled on a real change of a controller board: a value change on the same footprint that also needed a firmware change, so the ECO names both.

## 3. Decide: rework, BOM change or new revision

| Situation | Action |
|---|---|
| A few prototypes, the fix is a value change or a missing pull-up | Rework the boards (section 4), write the ECO, fix the design files at the same time |
| Wrong pinout, swapped nets, footprint mismatch on a fine-pitch part | New revision; rework only to prove the fix on one board |
| Part out of stock or discontinued, same footprint and ratings | BOM change with assembly suffix (section 6.2) |
| Safety or mains spacing problem | Stop shipping, new revision, review the whole barrier (`protection-and-mains-safety.md` section 14) |
| EMC failure at the lab | Try fixes on the board at the lab (ferrites, capacitors, copper tape), then a new revision with the proven fix (`emc-design-and-precompliance.md` section 10.5) |
| Firmware can work around it safely | Firmware change plus an ECO that records the hardware limitation and the firmware version that needs it |

## 4. Rework techniques

All steps are common practice; IPC-7711/7721 ("Rework, Modification and Repair of Electronic Assemblies") is the industry reference (current revision not checked).

### 4.1 Before starting

- Unpowered board, ESD mat and wrist strap, flux, a fine conical and a small chisel tip, solder wick, a scalpel with a fresh blade, a magnifier or microscope, 30 AWG Kynar wire, Kapton tape, UV-curing solder mask or epoxy, a multimeter.
- Photograph the area before and after. Note the board's serial number in the ECO.
- Check on the layout (not the schematic) where the trace runs, on which layer, and what is underneath.

### 4.2 Cutting a trace

1. Choose a spot on a straight run on an outer layer, away from vias and pads.
2. Make two cuts across the trace about 1 mm apart, deep enough to go through the copper but not into the next layer; lift the copper between them with the blade tip.
3. Check with the meter that both sides are open and that neither side is shorted to a neighbour.
4. Seal the cut with UV mask or epoxy.

A trace on an inner layer cannot be cut this way. Cutting it means drilling out a via or the trace itself, which can short planes on a 4-layer board; do it only when the layout shows nothing else at that spot, and prefer lifting a component pin instead.

### 4.3 Bodge wires

- Use 30 AWG (0.25 mm) Kynar (PVDF) insulated wire-wrap wire; its insulation does not shrink back from the iron the way PVC does.
- Resistance is about 0.34 Ω/m (computed for 0.255 mm copper). Use it for signals and low currents (up to a few hundred mA, common practice); use thicker wire for power.
- Solder to a pad, a component lead or a via, never to the middle of a thin trace. If you must use a trace, scrape the mask over 2 mm, tin it and solder quickly.
- Strip and tin 1–2 mm, keep the wire short and flat on the board, route it along the board rather than across components, and fix it every 1–2 cm with UV glue, epoxy or Kapton tape so vibration cannot break the joint.
- Keep bodges away from switch nodes, antennas and mains copper. A bodge crossing a mains barrier destroys the insulation design; never do it.
- Fast signals: a wire far from ground adds roughly 1 nH per mm (common practice). Clocks, USB and RF do not survive long bodges; twist the wire with a ground wire or rework the layout instead.

### 4.4 Small parts: 0402 and 0603 tricks

- **Series part in a cut trace:** cut the trace (4.2), scrape the mask on both sides, and solder an 0402 or 0603 across the cut.
- **Tombstone mount:** stand an 0402 resistor on end on one pad and solder a Kynar wire to its top end. This adds a series resistor or a pull-up from a pad to a remote point with almost no stress on the pad.
- **Piggyback:** solder a second capacitor or resistor on top of the existing one to put it in parallel (higher capacitance, lower resistance).
- **Pull-up or pull-down:** solder an 0402 or 0603 from the signal pad to the nearest supply or ground pad, usually a decoupling capacitor pad next to the IC, or tombstone it and run a short wire.
- **Remove and replace:** two irons or tweezers for 0402; hot air with flux for larger parts; clean the pads with wick before fitting the new part.

### 4.5 Lifting a pin and dead-bug parts

- To disconnect one pin of an SOIC, TSSOP or QFP, heat the joint and lift the pin with a fine blade until it clears the pad; insulate the pad with Kapton and wire the pin where it should go. QFN and BGA pins cannot be lifted; use a new revision.
- Dead-bug: glue a small IC upside down on a ground area with cyanoacrylate or epoxy, wire its pins with Kynar, and solder its decoupling capacitor directly across its supply pins. Keep every wire short.

### 4.6 After rework

1. Inspect under magnification for bridges and lifted pads.
2. Measure: continuity of the new connection, no short to neighbours, supply rails to ground not shorted.
3. Power up with a current-limited supply and watch the current (`electronics-fundamentals/references/measurement-and-debug.md`).
4. Run the functional test for the changed function and the ones near it.
5. Photograph, mark the board with the ECO number, and record the result in the ECO.

## 5. KiCad workflow for changes

This section is for projects edited in KiCad by hand. For generated projects see section 8.

### 5.1 Before editing

- Close the project in other editors; commit the current state or copy the project to a folder for the new revision.
- KiCad 10 has git integration in the project manager ("Commit Project…", "Amend Last Commit…") and a local history ("Restore Project from Local History…", with an incremental mode that keeps "a hidden .history git repository") (verified in KiCad 10.0.6). Use git for revisions; local history only as an undo safety net.
- Set the new revision and date in the title block of the schematic and the PCB.

### 5.2 Schematic first

1. Make the change in the schematic. Add new symbols; change values and footprint fields; never delete and re-add a symbol just to change its footprint, because that breaks its link to the placed footprint.
2. Annotate with "Keep existing annotations" so only new symbols get references (verified in KiCad 10.0.6). Never use "Reset existing annotations" on a released design.
3. Run ERC (`kicad-cli sch erc` or the GUI) and fix every new error.
4. Lock footprints that must not move: connectors, mounting holes, modules, keys, LEDs aligned with the enclosure. Locked footprints "cannot be freely moved or oriented on the canvas" (verified in KiCad 10.0.6 tooltip).

### 5.3 Update PCB from Schematic (F8)

Options in KiCad 10.0.6 (verified):

| Option | Use |
|---|---|
| Re-link footprints to schematic symbols based on their reference designators | Off. Footprints are normally linked by unique ID; use this only to repair links after a copy-paste or import |
| Replace footprints with those specified by symbols | On, so footprint changes made in the schematic reach the board |
| Delete footprints with no symbols | On to remove deleted parts; it removes unlocked footprints only, so lock board-only items (logos, fiducials, mechanical holes) or turn it off |
| Update footprint fields from symbols / Remove footprint fields not found in symbols | On, so value and LCSC fields on the board match |
| Apply design block layouts to new groups; placement rule area options | Only when the project uses design blocks or multichannel rule areas |

Read the list of changes the dialog shows before pressing Update. Every line should be one you expect from the ECO; anything else means the schematic changed in a way you did not intend.

### 5.4 Footprint swaps

- Change the footprint field in the schematic and update the PCB, or in the PCB editor use "Change Footprints…" filtered by reference designator, value or library ID (verified in KiCad 10.0.6). The new footprint takes the old one's position and rotation.
- The dialog's options decide what is reset from the library: text layers and visibilities, text sizes and styles, text positions, text content, fabrication attributes, clearance overrides, 3D models, and "Remove text items if not in library footprint" (verified in KiCad 10.0.6). Leave text positions alone on a finished board, or every silkscreen label moves.
- After the swap, the old tracks end where the old pads were. Zoom in on each swapped part, reconnect the tracks to the new pads, and check courtyard overlaps.
- "Update Footprints from Library…" refreshes footprints from a changed library; "Compare Footprint with Library" shows what differs first (verified in KiCad 10.0.6).

### 5.5 Route, refill, check

1. Route the changed connections; keep the rest of the copper untouched.
2. Refill all zones (Edit > Fill All Zones, verified in KiCad 10.0.6; the default shortcut is B).
3. Run DRC with "Refill all zones before performing DRC" and "Test for parity between PCB and schematic" (verified in KiCad 10.0.6), or from the command line:

```bash
kicad-cli sch erc --format json -o erc.json board.kicad_sch
kicad-cli pcb drc --schematic-parity --refill-zones --severity-error \
          --exit-code-violations --format json -o drc.json board.kicad_pcb
```

Both commands and flags were run on KiCad 10.0.6 in the workspace (verified in KiCad 10.0.6). On a template board the JSON report gave `violations`, `unconnected_items` and `schematic_parity` lists; all three must be empty on a board you order.

4. Go through `design-review-checklist.md` for the changed area and for everything within a few millimetres of it.

### 5.6 Comparing two revisions

KiCad 10.0.6 has "Compare Footprint with Library" and "Compare Symbol with Library" but no comparison of two boards or two schematics (verified in KiCad 10.0.6 by searching its program strings). Compare exported data instead.

Netlist: export both schematics as XML and diff part values, footprints and pin-to-net assignments:

```bash
kicad-cli sch export netlist --format kicadxml -o old.xml old/board.kicad_sch
kicad-cli sch export netlist --format kicadxml -o new.xml new/board.kicad_sch
python3 netdiff.py old.xml new.xml
```

```python
#!/usr/bin/env python3
"""Compare two KiCad XML netlists (kicad-cli sch export netlist --format kicadxml).

Usage: netdiff.py old.xml new.xml
Prints parts added, removed or changed (value, footprint) and every pin whose net changed.
Exit code 0 = identical, 1 = differences.
"""
import sys
import xml.etree.ElementTree as ET


def load(path):
    root = ET.parse(path).getroot()
    parts = {c.get("ref"): (c.findtext("value", ""), c.findtext("footprint", ""))
             for c in root.iter("comp")}
    pins = {}
    for net in root.iter("net"):
        for node in net.iter("node"):
            pins[(node.get("ref"), node.get("pin"))] = net.get("name")
    return parts, pins


def main(old_path, new_path):
    old_parts, old_pins = load(old_path)
    new_parts, new_pins = load(new_path)
    changes = 0
    for ref in sorted(set(old_parts) | set(new_parts)):
        a, b = old_parts.get(ref), new_parts.get(ref)
        if a != b:
            changes += 1
            print("PART %-6s %s -> %s" % (ref, a or "(none)", b or "(none)"))
    for key in sorted(set(old_pins) | set(new_pins)):
        a, b = old_pins.get(key), new_pins.get(key)
        if a != b:
            changes += 1
            print("PIN  %s.%s: %s -> %s" % (key[0], key[1], a or "(unconnected)", b or "(unconnected)"))
    print("%d change(s)" % changes)
    return 1 if changes else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
```

Tested on a KiCad 10.0.6 netlist of the ESP32-C3 template with one value and one pin moved to another net: it printed `PART R5 ('22R', …) -> ('27R', …)` and `PIN U1.13: C3_DN -> TEST_NET` and exited 1; on identical files it printed `0 change(s)` and exited 0. A renamed net shows as every pin of that net changing; read such blocks as one rename.

Copper and silkscreen: plot each layer of both boards to PDF, rasterise and let ImageMagick mark the differences in red over a faded copy of the old board:

```bash
#!/usr/bin/env bash
# Usage: revdiff.sh old.kicad_pcb new.kicad_pcb outdir   (needs kicad-cli, pdftoppm, ImageMagick)
set -u
CLI=${KICAD_CLI:-kicad-cli}
old=$1; new=$2; out=$3; mkdir -p "$out"
for layer in F.Cu B.Cu F.Silkscreen; do
  for side in old new; do
    src=$old; [ $side = new ] && src=$new
    $CLI pcb export pdf --mode-single --black-and-white --check-zones --layers "$layer,Edge.Cuts" \
         -o "$out/$side-$layer.pdf" "$src" >/dev/null
    pdftoppm -r 300 -png -singlefile "$out/$side-$layer.pdf" "$out/$side-$layer"
  done
  n=$(compare -metric AE -fuzz 10% "$out/old-$layer.png" "$out/new-$layer.png" \
        -highlight-color red "$out/diff-$layer.png" 2>&1)
  echo "$layer: $n pixels differ -> $out/diff-$layer.png"
done
```

Run on the ESP32-C3 template (unrouted versus routed copy) in the workspace with KiCad 10.0.6: it reported 19,356 and 26,434 differing pixels on F.Cu and B.Cu and 0 on the silkscreen, and the F.Cu image showed only the new tracks in red. `--check-zones` refills zones before plotting; without it an unfilled pour on one side makes the whole board differ. Add In1.Cu, In2.Cu, the mask layers and Edge.Cuts for a complete check. ImageMagick in the workspace could not read SVG (no SVG delegate), which is why the script goes through PDF and `pdftoppm`.

BOM and placement: export both and diff the CSV files (`kicad-cli sch export bom`, `kicad-cli pcb export pos --format csv --units mm`, verified in KiCad 10.0.6), or diff the generator's `_BOM.csv` and `_CPL.csv`. A moved part shows as changed coordinates; a renumbered part shows as one removed and one added, which is why stable references matter.

Third-party diff tools for KiCad, as described in their READMEs (read October 2026; neither was installed or run for this file):

- KiRI (KiCad Revision Inspector): a visual diff of schematics and layouts across the revisions of a project kept in git, rendered as SVG and browsed in a local web page; KiCad 5 and later, exporting through `kicad-cli` on KiCad 7 and later.
- KiDiff: builds a PDF of the differences between two `.kicad_pcb` or schematic files by plotting each layer, rasterising and comparing with ImageMagick, the same method as the script above; KiCad 5.1 and later. `kicad-diff.py` compares two files and `kicad-git-diff.py` hooks into `git diff`.

### 5.7 Variants instead of revisions

KiCad 10 has design variants in the schematic and the PCB ("Add Design Variant…"), and the CLI exports BOM, netlist, position files, PDF and SVG per variant with `--variant` (verified in KiCad 10.0.6). Use a variant for a DNP difference on the same PCB (a model with and without the RTC); use a revision when the copper changes.

## 6. JLCPCB notes for a revised board

### 6.1 Files

- Regenerate Gerbers, drill, BOM and CPL from the new revision; never edit last revision's CSV files by hand.
- Diff the new BOM and CPL against the previous ones (section 5.6). Every difference must be explained by the ECO.
- New or changed footprints need their rotation checked again in JLCPCB's placement preview; add any offset to `config.JLC['rot']` or the plugin's correction table (`jlcpcb-dfm-assembly.md` section 13, `kicad-generator/references/production-files.md`).
- Upload the new files as a new order. Reordering a previous order re-uses the old files (common practice).
- Record the order number in the ECO and the README.

### 6.2 Part substitutions

When a part is out of stock, its LCSC page has gone, or a cheaper part is wanted:
1. Find candidates with the same package and footprint, pinout and ratings (voltage, current, tolerance, temperature range, and the parameters the circuit depends on, such as a MOSFET's RDS(on) at your gate voltage or a regulator's dropout).
2. Open each candidate's LCSC page: manufacturer part number, package, datasheet, stock; check stock in JLCPCB's parts library for the order quantity, which can be far lower than LCSC's (`kicad-generator/references/lessons-learned.md`).
3. Check whether it is a basic or extended part, and what the change does to the feeder fees (`jlcpcb-dfm-assembly.md` section 11).
4. Compare the datasheets side by side for the parameters in step 1; a "drop-in" replacement with a different pinout or gate threshold is a schematic change, not a substitution.
5. Update `parts.json` (or the symbol's LCSC field) with the new number and the check date, write the ECO, and give the BOM the assembly suffix (P1.1-A2).
6. Name an alternate for every extended part at the same time, so the next shortage is a one-line change.

## 7. Firmware across board revisions

### 7.1 Rules

- One firmware build for all supported revisions where possible; it reads a hardware ID at boot and selects the pin map and features from a table (common practice).
- Unknown or unreadable ID: keep every output off, report the ID in the boot banner and the status page, and wait for an update (common practice). Never guess the revision.
- Keep a compatibility table in the README:

| Firmware | P1.0 (ID 0) | P1.1 (ID 1) | P2.0 (ID 2) |
|---|---|---|---|
| 1.0.x | yes | no (pulse inputs need INPUT mode) | no |
| 1.1.x | yes | yes | no |
| 2.0.x | no | no | yes |

- Print the hardware ID, the revision it maps to and the firmware version in the boot banner and the status JSON (`embedded-firmware/references/architecture.md` section 10).
- List board-revision changes that affect firmware under the firmware version that supports them (same section).

### 7.2 Hardware ID by GPIO straps

Give N spare GPIOs a pull-up or a pull-down resistor (one of the two fitted per pin) for 2^N codes; three pins give eight revisions. Read them once at boot with the internal pulls disabled. Do not use strapping pins (GPIO0, 3, 45 and 46 on the ESP32-S3; `pcb-design/references/esp32-hardware.md`) or pins that glitch at power-up into a load. 10 kΩ resistors are a common choice (common practice).

### 7.3 Hardware ID by an ADC resistor ladder

One ADC1 pin, a fixed resistor Rt from 3.3 V, and a per-revision resistor Rb to ground, with 100 nF from the pin to ground. On the ESP32-S3 use 12 dB attenuation (calibrated range 0–2900 mV, error up to ±50 mV; `esp32-hardware.md` section 5.3).

Worst case with Rt = 10 kΩ 1%, Rb 1%, supply 3.3 V ±3% and ±50 mV ADC error (computed; the C code below was compiled and tested against these thresholds):

| ID | Rb (E24) | Nominal | Worst-case band | Decision threshold to the next ID |
|---|---|---|---|---|
| 0 | 0 Ω | 0 mV | 0–50 mV | 177 mV |
| 1 | 1.2 kΩ | 354 mV | 287–421 mV | 528 mV |
| 2 | 2.7 kΩ | 702 mV | 620–784 mV | 878 mV |
| 3 | 4.7 kΩ | 1055 mV | 960–1152 mV | 1235 mV |
| 4 | 7.5 kΩ | 1414 mV | 1306–1523 mV | 1572 mV |
| 5 | 11 kΩ | 1729 mV | 1611–1847 mV | 1925 mV |
| 6 | 18 kΩ | 2121 mV | 1993–2251 mV | 2298 mV |
| 7 | 30 kΩ | 2475 mV | 2339–2612 mV | 2700 mV |
| 8 | not fitted | at or above the top of the range | — | — |

No band crosses a threshold; the smallest margin is about 40 mV between ID 4 and ID 5 (computed). For more IDs use 0.1% resistors or measure the 3.3 V rail on a second channel and use the ratio. The ladder draws up to 0.33 mA; on battery products scale every resistor by 10 (keep the 100 nF capacitor, which supplies the ADC's sampling charge) or power Rt from a GPIO only while reading (common practice). Check that each Rb value exists as an LCSC part you can buy; prefer JLCPCB basic parts.

```c
/* Hardware revision from the ID ladder (thresholds from the table above, in mV).
 * Feed it a calibrated reading: Arduino-ESP32 analogReadMilliVolts(pin), or
 * ESP-IDF adc_oneshot_read() followed by adc_cali_raw_to_voltage(). */
#include <stdint.h>

#define HW_ID_UNKNOWN (-1)

static const uint16_t kIdThresholdMv[] = {177, 528, 878, 1235, 1572, 1925, 2298, 2700};

int hw_id_from_mv(int mv)
{
    if (mv < 0) {
        return HW_ID_UNKNOWN;
    }
    for (int id = 0; id < (int)(sizeof kIdThresholdMv / sizeof kIdThresholdMv[0]); id++) {
        if (mv < kIdThresholdMv[id]) {
            return id;
        }
    }
    return 8;   /* Rb not fitted */
}

/* Average several readings at boot; reject the result if they spread more than one band. */
int hw_id_read(int (*read_mv)(void))
{
    int lo = 1 << 30, hi = -1, sum = 0;
    for (int i = 0; i < 16; i++) {
        int mv = read_mv();
        sum += mv;
        if (mv < lo) lo = mv;
        if (mv > hi) hi = mv;
    }
    int id = hw_id_from_mv(sum / 16);
    if (hw_id_from_mv(lo) != id || hw_id_from_mv(hi) != id) {
        return HW_ID_UNKNOWN;   /* noisy or between bands: keep outputs off */
    }
    return id;
}
```

### 7.4 Other ID methods

- An I2C EEPROM or ID chip written at production test; useful when the board already has an I2C bus and you want serial numbers too (common practice).
- A value written to the MCU's non-volatile memory or user eFuse at production test. It survives firmware updates but not a wrong production step; combine it with a resistor ID when a mistake would be dangerous (common practice).

## 8. Keeping the generator as the source of truth

The `kicad-generator` skill builds the KiCad project from four project files. For a revision of a generated board:

1. Write the ECO.
2. Change the project files only: `netlist.py` (circuit), `parts.json` (parts and LCSC numbers), `placement.py` (placement and generator-drawn copper), `config.py` (`REV`, `DATE`, footprints, net classes, rules, silkscreen).
3. Bump `REV` and `DATE`. `PREFIX` follows `REV`, so production files get new names.
4. Build into a new output folder, not over the previous revision's output (`build.sh` refuses an output folder that contains project files and wipes the one it uses).
5. Read every check line: `check_sch` and `check_pcb` 0 errors, KiCad 10 DRC 0 errors and 0 unconnected on the routed copy; a warning count that grew needs a reason (`kicad-generator/SKILL.md`).
6. Compare with the previous revision's build: netlist diff (section 5.6), BOM and CPL diff, image diff of copper and silkscreen.
7. Publish through `publish.sh` into a staging tree, compare checksums with the last delivery and look for KiCad lock files before replacing anything in the user's folder (`kicad-generator/references/production-files.md`).
8. Archive the previous revision's production files under `archive/<REV>/`.

When the user has edited the PCB by hand:
- The hand-edited KiCad project is now the source. Stop publishing generated files over it and say so in the README (`kicad-generator/SKILL.md`).
- Either carry the ECO through KiCad by hand (section 5), or port the hand changes back into `placement.py` (`fixed()` positions, `copper()` geometry) so the generator can rebuild the whole board. Decide with the user and write the decision in the README; never mix the two silently.
- Never hand-edit generated files and then rebuild over them; the rebuild discards the edits.

## 9. Checklist after a change

- [ ] ECO written with reason, evidence, change, affected files, verification and cut-in.
- [ ] Revision bumped in the title block, silkscreen, file prefix and README; previous files archived.
- [ ] Schematic changed first; only new parts annotated; ERC clean.
- [ ] PCB updated from the schematic; the change list matched the ECO; locked parts did not move.
- [ ] Zones refilled; DRC 0 errors, 0 unconnected, schematic parity clean.
- [ ] Netlist, BOM, CPL and layer images compared with the previous revision; every difference explained.
- [ ] New and substituted parts checked on LCSC and in JLCPCB stock, with dates; rotations checked in the preview.
- [ ] Firmware supports the new hardware ID; compatibility table updated; unknown ID keeps outputs off.
- [ ] Compliance impact assessed and recorded.
- [ ] Reworked boards tested and marked with the ECO number.

## Corrections to common advice

- **"Compare revisions with KiCad's diff tool."** KiCad 10.0.6 compares a footprint or symbol with its library but has no board-to-board or schematic-to-schematic diff. Use exported netlists, BOM, position files and layer images (section 5.6).
- **"Re-annotate the schematic after changes."** Keep existing references and annotate only new parts. Re-annotation renumbers parts in the BOM, CPL, assembly guide, firmware comments and earlier ECOs.
- **"Update PCB from Schematic deletes footprints you placed on the board."** It deletes only unlocked footprints without a symbol, and only with "Delete footprints with no symbols" ticked.
- **"A substitute with the same footprint needs no record."** It needs an ECO, a BOM suffix and a datasheet comparison; parameters such as gate threshold or dropout change behaviour without changing the footprint.
- **"Type the revision on the silkscreen."** Use `${REVISION}` or the generator's `REV`, so silkscreen, title block and file names cannot disagree.
- **"Any thin wire will do for a bodge."** Kynar-insulated 30 AWG wire survives the iron and is about 0.34 Ω/m; keep it to signals and low currents, short and fixed down.
- **"Same footprint, same board revision, so the old firmware works."** A pin-map or polarity change needs a hardware ID and a firmware version that knows it; the old firmware must refuse to drive outputs on a board it does not know.

## Sources

- KiCad 10.0.6 installed in the workspace (`kicad-cli` help output; program strings of `_pcbnew.kiface`, `_eeschema.kiface` and the project manager): Update PCB from Schematic options, Change Footprints options, locking, annotation options, DRC parity options, git and local history, design variants, absence of a board diff; commands in section 5 run on the ESP32-C3 template
- KiCad 10.0 PCB Editor manual, https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html (Update PCB from Schematic as the preferred forward-annotation path, F8 shortcut, locked footprints kept on update)
- `kicad-generator/SKILL.md`, `kicad-generator/references/production-files.md`, `kicad-generator/references/project-config.md`, `kicad-generator/references/lessons-learned.md` in this plugin (REV, PREFIX, SILK free text, build and delivery rules, LCSC and JLCPCB stock lessons)
- `pcb-design/references/esp32-hardware.md` section 5.3 in this plugin (ESP32-S3 ADC1 pins and calibrated error used for the ID ladder)
- `embedded-firmware/references/architecture.md` section 10 in this plugin (version and changelog conventions)
- ImageMagick `compare` and poppler `pdftoppm` as installed in the workspace (image diff, tested)
- IPC-7711/7721, Rework, Modification and Repair of Electronic Assemblies (named as the industry reference; not opened)
- KiRI README, https://github.com/leoheck/kiri (purpose, supported KiCad versions, use; read October 2026)
- KiDiff README, https://github.com/INTI-CMNB/KiDiff (method, supported KiCad versions, commands; read October 2026)
