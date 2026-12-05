# Design review checklist

Run this before every fab order and after every change that touches circuit, placement or parts. Check each item against the real files (schematic PDF, KiCad project, BOM / CPL, firmware `config.h`), not against memory or the design notes. Numbers come from the other references in this folder; the file named after each group has the detail. Start with the automated candidate findings from `board-review/scripts/kicad_review.py` and confirm each one in the files; regulatory checks (CE, UKCA, FCC, ISED) are in `compliance-ce-fcc.md`.

## How to report

List findings most severe first. For each: the item, where (reference, net, sheet, coordinates), what is wrong, the failure it causes, the fix, and how sure you are (checked in the file / likely / needs measurement). Severity:

| Level | Meaning |
|---|---|
| Blocker | The board will not work, is unsafe, or cannot be built as ordered (wrong pinout, mains spacing short, missing LCSC part, footprint mismatch). Fix before ordering. |
| Major | Works on the bench but fails in the field or in production (no input protection, hot loop too long, strapping pin pulled wrong, low stock). Fix before ordering unless the user accepts the risk. |
| Minor | Cost, margin, silkscreen, documentation. |
| Note | Observation or a check only a human can do (1:1 print, measurement). |

End with what was checked and found correct, so the user knows the coverage. Do not report a finding you have not confirmed in the files; say "could not check" instead.

## 1. Requirements

- [ ] Supply range, peak and average current per rail, environment (temperature, humidity, pollution degree), enclosure, quantity and assembly route are written down.
- [ ] Every connector's pinout, mating part and cable are defined; off-board signals and their voltage levels are listed.
- [ ] Mains present? Overvoltage category, pollution degree, insulation class and the product standard are named (`protection-and-mains-safety.md`).

## 2. Schematic

- [ ] Every IC's power pins, exposed pad and decoupling match its datasheet; no floating inputs (enable, reset, mode, unused gates).
- [ ] Pin numbers of every part match its footprint and datasheet (SOT-23 transistors, diodes, regulators, connectors differ between vendors).
- [ ] Polarised parts: diodes, electrolytics, LEDs, TVS direction, MOSFET body diode direction in reverse-polarity circuits.
- [ ] Input protection in order: fuse / PTC, reverse block, TVS (standoff ≥ maximum input, clamp below downstream ratings, after the fuse), bulk capacitor; inrush acceptable.
- [ ] Regulators: input and output capacitors per datasheet (value, type, voltage rating with DC-bias derating), dissipation computed, enable and soft-start defined, feedback values give the right voltage.
- [ ] Every off-board line has ESD protection and a defined state when the cable is unplugged.
- [ ] Optocouplers: LED current within rating, CTR derated to 40–50 % of the minimum, pull-up sized; relays: flyback diode, driver current, coil voltage.
- [ ] MCU: strapping pins at their boot level, EN RC, BOOT and RESET keys or auto-program circuit, USB D+ / D− to the right GPIOs, UART fallback, no flash / PSRAM pins used (`esp32-hardware.md`).
- [ ] I2C: pull-ups present once per bus, addresses unique, bus voltage matches every device.
- [ ] Net names: no one-pin nets, no near-duplicates (`+3V3` vs `3V3`), power nets named consistently.

## 3. Parts and BOM

- [ ] Every LCSC number opened and checked: manufacturer part, package, stock for the order quantity, basic / extended; date noted.
- [ ] Voltage ratings with margin: capacitors (MLCC DC bias), TVS, MOSFET Vds and Vgs, electrolytics; temperature grades match the environment (module variants differ: 65 °C vs 85 °C).
- [ ] Current ratings: inductors (saturation and RMS), fuses, connectors per pin, relays at the real voltage and load type.
- [ ] Footprints: every non-standard or custom footprint compared with the datasheet land pattern and body size; print 1:1 and lay the real part on it.
- [ ] Alternates named for extended parts and anything with low stock.
- [ ] Loose parts (plugs, cells, antennas, cables, heatsinks) listed separately from the assembly BOM.

## 4. Placement

- [ ] Connectors at edges, facing out, matching the enclosure; mounting holes clear of parts and copper as needed.
- [ ] Antenna at the edge, keep-out on every layer, nothing metal near it (`esp32-hardware.md` section 8).
- [ ] Hot loops: input capacitor at the regulator pins, switch node small, inductor close and turned the right way.
- [ ] Decoupling capacitors at their pins, smallest closest; crystal next to the MCU.
- [ ] ESD arrays and series resistors at the connector they protect.
- [ ] Heat: dissipating parts have copper area and thermal vias, are away from temperature-sensitive parts and electrolytics.
- [ ] Assembly: part spacing, fiducials, polarity marks visible, both-sides assembly only if needed, tall parts not blocking connectors or keys.

## 5. Routing and copper

- [ ] Every signal has an unbroken reference plane under it; no route across a split, slot or plane gap; ground vias near layer changes.
- [ ] Track widths from current (`power-and-thermal.md`); vias per amp at power layer changes; neck-downs only where pads force them, short.
- [ ] USB / differential pairs together, matched, no stubs, vias within budget; RF feed at its impedance; clocks short.
- [ ] Ground pours connected (no islands), stitched between layers, not cut into narrow necks by tracks.
- [ ] Copper to edge, slots and holes within fab rules.
- [ ] KiCad DRC: 0 errors, 0 unconnected on the routed board; every remaining warning understood.
- [ ] EMC: every item of the EMC review checklist in `emc-design-and-precompliance.md` section 12 checked (cable filters, plane gaps, hot loops, stitching, ESD, pre-scan).

## 6. Mains (if present)

- [ ] Clearance and creepage from the tables for the declared category and pollution degree, measured on the filled board between mains copper and everything else, including through holes and under parts.
- [ ] Slots where creepage is short; relays and terminals rated for the voltage and spacing; no low-voltage track under relay contacts.
- [ ] Custom DRC rule for the mains net class; keep-outs so pours and later edits stay out.
- [ ] Fusing, MOV / snubber sized, PE connection, silkscreen warnings on both sides.

## 7. Manufacturing files

- [ ] Gerbers include every copper layer, mask, paste, silk, edge, drill; opened in a Gerber viewer or the fab's preview.
- [ ] BOM designators = CPL designators; every line has an LCSC number; quantities right.
- [ ] CPL coordinates are body centres; rotations checked in the fab's placement preview; bottom parts on the bottom.
- [ ] Board thickness, finish, colour, stackup (impedance only if specified) match the design.

## 8. Firmware cross-check

- [ ] Firmware pin map (`config.h`) equals the schematic GPIO map, pin by pin, including expander bit assignments and active levels.
- [ ] Every output's boot state is safe (pull resistors, output-enable gating); nothing switches on after reset or power loss without a user action.
- [ ] ADC inputs use ADC1 if WiFi is on; dividers keep inputs within range; strapping pins not driven at boot by external circuits.
- [ ] Expander / peripheral direction registers match the pin roles; test models honour them.

## 9. Documentation

- [ ] README states revision, what changed, what was checked (with numbers), what must be checked by hand before ordering.
- [ ] Assembly guide: connector pinouts with mating parts, polarity notes, power-up checks.
- [ ] Every number in the documents recomputed from the design data after the last change.
- [ ] After a change to an existing revision: the checklist in `layout-eco-playbook.md` section 9 done (ECO record, revision bump, comparison with the previous revision).
