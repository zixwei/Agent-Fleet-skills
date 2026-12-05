# Li-ion power module template

One Li-ion / Li-Po cell charged from USB-C, with power path, protection for a bare cell, a fuel gauge and two outputs:
3.3 V (LDO, 600 mA) and 5 V (boost, 1 A). Built from the circuit blocks in `generator/blocks/` (UsbCPower, Charger,
Ldo, CellProtection); `netlist.py` adds the cell connector, the MAX17048 gauge, the TPS61023 boost and the output header.
50 × 34 mm, 4 × M2.5, SMD on top for JLCPCB (the JST PH cell connector through-hole), 2 layers (4 with
`HW_LAYERS=4`).

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| USB-C input | `UsbCPower` (5.1 kΩ Rd, SMAJ5.0A), power only | 5 V sink |
| Charger | `Charger` block: BQ24075 (power path), 405 mA charge (RISET 2.2 kΩ), 500 mA input limit, CHG / PGOOD LEDs | VSYS = USB through the input switch while plugged in, else the cell |
| Cell | J1 JST PH 2P (2 A contacts), `CellProtection` block (DW01A + 2 × AO3400A in the cell's negative lead) | cuts off below 2.5 V, above 4.3 V and on over-current (1.35 A worst case): 1 A load at most |
| Fuel gauge | U1 MAX17048G+T10 (ModelGauge, I2C 0x36), VDD straight from the cell +, 4.7 kΩ pull-ups, ALRT pull-up | reads the cell through the protection FETs: about 50 mV low per amp of load (computed) |
| 3.3 V | `Ldo` block: AP2112K-3.3 (600 mA) from VSYS | follows the cell below about 3.55 V at full load (dropout) |
| 5 V | U2 TPS61023DRLR (SOT-563), L1 Coilcraft XEL4030-102MEC 1 µH, 10 µF in, 2 × 22 µF out, 680 kΩ / (100 kΩ ‖ 1 MΩ) = 5.05 V | EN5 pulled up (R7): pull it low to switch the rail off (true load disconnect) |
| Output | J2 1×7 pads: +5V, +3V3, GND, SDA, SCL, ALRT, EN5 | not assembled |

## Design notes

- Boost layout (TI: output capacitor close to VOUT and GND, the switch-node area small): C3 straight right of U2 between
  VOUT and GND, the switch node under C3's body into L1, C2 under the VIN and GND pins; drawn in
  `placement.py: copper()` because the SOT-563's 0.15 mm pad gaps (allowed by a custom DRC rule inside U2's courtyard
  only) stop the autorouter from leaving the pads.
- Charge current, input limit and the charger's other pins: `generator/blocks/power.py` (Charger) and
  `kicad-generator/references/circuit-blocks-power.md`.
- A cell with its own protection board still works (the DW01A then adds a second, looser layer).
- For a 3.3 V rail that holds up to the end of discharge, replace the LDO with a buck-boost converter.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors; block parts nudged by up to 2.3 mm, C1 and R3 by
  0.6-0.7 mm, R4 by 4.3 mm.
- KiCad 10.0.6: ERC 0, schematic / PCB parity 0, DRC 0 errors, all 3D models found (the gauge's TDFN-8 and the
  inductor use KiCad's models of the same bodies under other names).
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 34 vias, about 0.77 m of track (the finisher joined two
  +3V3 gaps, 24 and 36 mm); SW5 (switch node) 4.7 mm, no via. Remaining warnings: silkscreen crossing the board edge
  at the receptacle (expected).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware; charge current, protection thresholds and gauge readings unmeasured.
- The SOT-563 land pattern (KiCad's SOT-563) against TI's DRL recommended land pattern: compare before ordering.
- LCSC numbers were checked when the template was made; recheck stock and price before ordering.

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. Battery details:
`electronics-fundamentals/references/power-and-batteries.md` (Li-ion charging and protection).

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 51 vias in total, 17 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.78 m of track; 28 of 41 autorouted pieces that were narrower than their net class are back at the class width.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
