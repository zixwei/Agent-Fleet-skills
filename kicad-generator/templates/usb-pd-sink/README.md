# USB-C PD sink template

A USB Power Delivery "trigger": an ST STUSB4500 negotiates a fixed voltage (5-20 V, set once in its NVM over I2C) from a
PD charger and switches it to a 5.08 mm screw terminal through a P-MOSFET only after the contract. TVS2200 on VBUS,
7 A very fast fuse, output LED, pads for programming the NVM. Amphenol 12401610E4#2A receptacle (5 A contacts) for 5 A
cables and chargers. 49 × 28 mm, 4 × M2.5, SMD on top for JLCPCB (terminal through-hole), 2 layers.

## Parts

| Function | Parts | Notes |
|---|---|---|
| Receptacle | J1 Amphenol 12401610E4#2A, 24 pins | VBUS A4 / A9 / B4 / B9, CC A5 / B5 |
| VBUS protection | D1 TVS2200DRVR (22 V working), C1 4.7 µF 50 V + C2 100 nF | keep VBUS capacitance at 10 µF or less (USB-C sink inrush limit) |
| PD controller | U1 STUSB4500QTR (QFN-24), C3 / C4 1 µF on VREG_1V2 / VREG_2V7, R1 470 Ω VBUS sense, R2 100 Ω output discharge, R3 RESET pull-down, R4 ATTACH pull-up | CC1DB / CC2DB tied to CC1 / CC2: Rd while unpowered (dead battery) |
| Switch | Q1 FDS6675BZ (-30 V, 13 mΩ at -10 V), R5 100 kΩ gate-source, D2 12 V zener, R6 10 kΩ from VBUS_EN_SNK | VGS -4.55 V at 5 V, -12 V (clamped) at 15 / 20 V (computed) |
| Output | F1 Littelfuse 0451007.MRL (7 A), C5 / C6 4.7 µF, J2 Phoenix MKDS 1,5 5.08 mm, R7 + D3 LED | 25 % derating: 5.25 A continuous through F1 |
| NVM | J3 1×5 pads: GND, SDA, SCL, RESET, VREG_2V7 | I2C 0x28, 3.3 V logic, pull-ups on the programmer |

## Design notes

- A new STUSB4500 asks for 20 V (PDO3, 1 A), else 15 V, else 5 V (default NVM), and with the default NVM switches the
  output on at any contract including 5 V. Program the PDOs and POWER_ONLY_ABOVE_5V over J3 before connecting a load
  that must not see 20 V (ST's PC tool or an I2C script).
- Copper (`placement.py: copper()`): the receptacle's hidden B row is joined to the bottom layer through vias between the
  pad rows (VBUS pairs A4 / B9 and A9 / B4; CC2 from B5); the current path is drawn, not autorouted: input trunk 1.2 mm
  past D1, C2, C1 into Q1's sources, switch node 2.0 mm into F1, output 2.0 mm to C5, C6 and the terminal
  (`engineering-calculators/scripts/trace_calc.py`: 2.0 mm in 1 oz outer copper carries about 5 A at 20 °C rise).
  The receptacle's own 0.3 mm pads limit the input side; pour copper or a 2 oz board for continuous 5 A.
- The Amphenol footprint's shell pads sit 0.298 mm from its own locating holes; a custom DRC rule allows 0.25 mm between
  J1's pads and J1's holes only.
- 3D: the QFN-24 2.65 mm-pad footprint uses KiCad's 2.6 mm-pad model.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, schematic / PCB parity 0, DRC 0 errors, all 3D models found.
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors and 0 warnings, 0 unconnected, 24 vias, about 0.38 m of track (the
  finisher joined one VBUS gap, 9 mm); CC1 4.5 mm (no via),
  CC2 6.4 mm with two vias (B5 drops to the bottom layer between the receptacle's pad rows and comes back up in front
  of U1).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware; no charger compatibility test, no thermal measurement at 5 A.
- STUSB4500 pins from ST DS12499 rev 8 (table 1) and the default NVM values from the data sheet: compare with the
  current revision; the KiCad QFN-24 footprint is the generic 2.65 mm-pad one (compare with ST's drawing).
- LCSC numbers were checked when the template was made; recheck stock and price before ordering.

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. USB-C and PD
background: `interfaces-and-protocols` (USB) and `electronics-fundamentals/references/power-and-batteries.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors, 0 unconnected, schematic parity 0.
- 42 vias in total, 18 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.38 m of track; 25 of 31 autorouted pieces that were narrower than their net class are back at the class width.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
