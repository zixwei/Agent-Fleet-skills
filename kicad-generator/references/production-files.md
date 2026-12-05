# Production files and delivery

What the build writes for ordering, how each file is made, and how to deliver to the user's folder. JLCPCB rules themselves (capabilities, fees, part tiers) are in `pcb-design/references/jlcpcb-dfm-assembly.md`.

## Files

| File | Made by | Contents |
|---|---|---|
| `<PREFIX>_BOM.csv` | `make_bom.py` | JLCPCB upload BOM: `Comment, Designator, Footprint, LCSC Part #, Manufacturer Part, Qty`; exactly the CPL's designators, one line per LCSC part |
| `<PREFIX>_CPL.csv` | `make_cpl.py` | `Designator, Mid X, Mid Y, Layer, Rotation`; Mid X/Y = centre of the part body |
| `<PREFIX>_Parts_not_assembled.csv` | `make_bom.py` | DNP parts, parts on the board without a CPL entry (heatsink), `config.JLC['loose']` (plugs, cells, antennas, cables) |
| `<PREFIX>_Assembly_and_Connectors.pdf` | `make_guide.py` | Cover, KiCad 10's 3D renders (`kicad_check.py`), colour connector map top and bottom, assembly steps in order, 1:1 test-fit page, connector cards with pin functions and mating parts, module pinouts, BOM in assembly order, DNP list, checks before power-up |
| `<PREFIX>_Schematic_and_PCB.pdf` | `build.sh` | Schematic sheets + PCB front + PCB back (mirrored) |
| `<PREFIX>_autorouted_Gerbers.zip` | `kicad_check.py --routed` | Gerbers of every copper layer (B.Cu only on 1-layer), mask, paste, silk, edge, drill files with maps, job file; origin = drill / place origin (board corner) |
| `<NAME>/` | `gen_kicad.py`, `gen_pcb.py` (KiCad 10) | The KiCad 10 project, what the user opens |
| `routed/<NAME>/` | `route.py` | The autorouted project |
| `kicad_report.json`, `kicad_report_routed.json`, `render_*.png` | `kicad_check.py` | KiCad 10's ERC, netlist, DRC, parity and model results; top, bottom and iso renders |
| `firmware/` | `firmware_pins.py` | The board's pin map for the firmware: pins.json, board_pins.h, Kconfig (ESP32 family), Zephyr overlay, pins.py, ESP32 pin check |
| `bringup/` | `bringup-and-test/scripts/bringup_plan.py` | First power-up plan: rails with tolerance bands and probe points, MCU programming, checklist (Markdown, CSV, JSON) |
| `jig/` | `bringup-and-test/scripts/testjig.py` | Pogo-pin test jig when the board has test points (`TestPoints` block): jig_points.csv, jig.svg, jig.dxf, jig_plate.scad, pad / pitch / edge checks |
| `enclosure/` | `enclosure_hook.py` (`enclosure-design`) | Only with `ENCLOSURE` in `config.py`: case STEP / STL / OpenSCAD and a preview, or the cutout drawing for a bought box |

## CPL details that make or break a JLCPCB order

- **Mid X / Mid Y are the body centre**, not KiCad's anchor. KiCad's anchor is pin 1 on most through-hole footprints (connectors, electrolytics, TO-220, switches); JLCPCB centres its model on Mid X/Y, so anchors put THT parts off their pads in the preview. `jlc.centre()` uses the F.Fab outline, else the courtyard, else the pads. The build prints how many parts were centred on the body.
- **Rotations:** top-side parts get KiCad's rotation, plus `config.JLC['rot'][footprint]` where JLCPCB's library model lies turned against KiCad's footprint. Find those in JLCPCB's placement preview after upload (connectors and relays most often), add the offset to the config, rebuild. Known default: `PinSocket_2x08_P2.54mm_Vertical` +90.
- **Bottom parts:** `Layer` = Bottom, coordinates as seen from the top, rotation = 180° − KiCad's angle (`jlc.rotation`). KiCad stores a bottom part's angle as seen from the top, through the board; JLCPCB reads it looking at the part from its own side, where the pose is turned by 180° and the sense of rotation is reversed. Sources: KiBot's `rot_footprint` filter (`mirror_bottom`: "(180 - component rot + angle). This is used by JLCPCB") and the Fabrication Toolkit plugin that JLCPCB's KiCad guide recommends. JLCPCB's help pages state no rule and the convention has changed before, so check polarised bottom parts (ICs, diodes, LEDs, electrolytics) in the placement preview; `config.JLC['bottom_rotation'] = 'kicad'` writes KiCad's angle unchanged. Until 0.12.0 the generator wrote KiCad's angle: bottom parts at 0° and 180° came out turned by 180°. Both-sides assembly needs Standard PCBA at JLCPCB.
- **Through-hole parts:** included by default (JLCPCB hand-solders them under Standard PCBA, priced per joint). For an SMD-only order (Economic PCBA, through-hole parts soldered by the user) set `config.JLC['tht'] = 'hand'`: parts with `"mt": "t"` leave the BOM and CPL and appear in `Parts_not_assembled.csv` as hand-soldered.
- **One footprint, several parts** (a dev-board socket footprint = two 1×22 headers): `config.JLC['split']` and `split_part` write sub-designators (XU3A, XU3B) into BOM and CPL while the KiCad project keeps one footprint.

## BOM details

- Every line must have an LCSC number; verify each one on its LCSC page (manufacturer part, package, stock) before ordering, and note the date. The build stops on a missing number.
- The BOM is the JLCPCB upload file, not a purchasing list: loose plugs, cells, heatsinks and DNP parts go to `Parts_not_assembled.csv`, or JLCPCB reports designators that "don't exist in the CPL".
- JLCPCB merges lines with the same LCSC number ("49 items" for 54 lines); that is expected.
- Check stock for the order quantity: JLCPCB's assembly stock can be lower than LCSC's; pre-order or global sourcing fixes a short part. Name a backup part for every extended part with low stock.

## Before ordering (human steps, say them in the delivery note)

1. Print the PCB 1:1 (`Schematic_and_PCB.pdf`, scale 100 %) and lay real parts on it: connectors, relays, modules, holders, inductors, anything with a custom footprint.
2. Open the KiCad 10 project, run DRC, review the autorouted copy or route by hand; refill zones.
3. Upload Gerbers, choose layers / thickness / finish / stackup (impedance only if specified), upload BOM and CPL, check JLCPCB's placement preview part by part (rotation, polarity marks, pin 1), fix `JLC['rot']` and rebuild if needed.
4. Check prices and stock on the quote page; the guide's numbers are estimates.

## Delivery to the user's folder

1. `publish.sh <project> <out> <target>` into a staging tree (never straight into the user's folder from a fresh build without checking).
2. Compare the files to be replaced with the last delivery (checksums); if the user changed one, stop and ask. Check for KiCad lock files.
3. Copy only what changed; keep the user's own files. Delete generated libraries before copying new ones (`publish.sh` does this) so removed footprints and models go.
4. Verify on the user's side (checksums or file counts) and list what changed in the reply: folder and file names, versions, what to check by hand.
5. Update the project's README and decision log (date, what changed, why, check results).

Versioning: bump `REV` for every board that goes to a fab; keep the old production files in an `archive/` folder rather than overwriting them.
