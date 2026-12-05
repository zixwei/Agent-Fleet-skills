# CH32V003 template

WCH CH32V003F4U6 (RISC-V, 48 MHz from the internal 24 MHz RC with PLL, 16 KB flash, 2 KB RAM, QFN-20 3 × 3 mm), the
smallest board in the set: USB-C for 5 V power only (the CH32V003 has no USB), B5819W reverse block, AP2112K 3.3 V,
1-wire SWIO debug pads for a WCH-LinkE, user key, LED, UART + I2C header pads. 32 × 26 mm, 2 × M2, SMD on top for
JLCPCB (key through-hole), 2 layers.

## Pin map (QFN-20 pin numbers, checked against the CH32V003 datasheet V1.8)

| Pin | Port | Net | Use |
|---|---|---|---|
| 15 | PD1 | SWIO | J2 (3V3, SWIO, GND) for WCH-LinkE; never reuse it in firmware |
| 19 / 20 | PD5 / PD6 | UART_TX / UART_RX | USART1, header J3 |
| 8 / 9 | PC1 / PC2 | I2C_SDA / I2C_SCL | I2C1, header J3, 4.7 kΩ pull-ups |
| 7 | PC0 | LED | D2 via 1 kΩ |
| 10 | PC3 | KEY | SW1 to GND, 10 kΩ pull-up |
| 6 / 4 + pad | VDD / VSS | +3V3 / GND | 100 nF at VDD plus 4.7 µF bulk |
| 1, 2, 3 | PD7, PA1, PA2 | — | free (PD7 doubles as NRST; PA1 / PA2 are the crystal pins, unused) |

## Design notes

- VDD range 2.7–5.5 V (2.8 V minimum with the ADC): the chip could run from 5 V directly; the template uses 3.3 V so
  its I/O matches 3.3 V sensors. Change U2 and the nets if the product needs 5 V logic.
- The TSSOP-20 part (CH32V003F4P6) has different pin numbers; the SOP-8 part bonds several pins together
  (`microcontrollers/references/samd-ch32-and-others.md`).
- Programming: WCH-LinkE (or a minichlink-compatible probe) on J2 with WCH's MounRiver / wlink, `ch32fun` or the openwch
  Arduino core (`embedded-firmware`).

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, netlist 0 differences, DRC 0 errors, schematic parity 0, all STEP models found (the QFN-20 3 × 3
  footprint uses the nearest library model, set in `extra.py`).
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 11 vias, about 0.34 m of track; Freerouting routed every
  net. Remaining warnings: the receptacle's silkscreen crossing the board edge.
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- From the datasheet it is not clear how PD7 is switched between GPIO and NRST (an option byte) and whether SWIO needs
  an external pull-up; the template leaves PD7 open and fits no SWIO pull-up (the WCH-LinkE drives the line).
- LCSC number C5299908 was checked when the template was made; recheck stock before ordering.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 18 vias in total, 6 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.35 m of track; 18 of 18 autorouted pieces that were narrower than their net class are back at the class width.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
