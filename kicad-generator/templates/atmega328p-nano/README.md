# ATmega328P (Arduino Nano pin order) template

ATmega328P-AU (TQFP-32) at 5 V / 16 MHz, Arduino-compatible: USB-C with USBLC6-2SC6 ESD and B5819W reverse block,
CH340C USB-UART (no crystal) with DTR auto-reset (100 nF, RESET clamp diode), 16 MHz 3225 crystal with 12 pF loads, AP2112K 3.3 V output for
the 3V3 pin, RESET key, LED on D13, ICSP 2×3 pads, two 1×15 header rows in the Arduino Nano pin order. 56 × 31.5 mm, no
holes, SMD on top for JLCPCB (key through-hole), 2 layers.

## Header rows

| Row | USB end → far end |
|---|---|
| J3 (row 1) | D12, D11, D10, D9, D8, D7, D6, D5, D4, D3, D2, GND, RESET, D0 / RX, D1 / TX (pin 1) |
| J4 (row 2) | D13 (pin 1), 3V3, AREF, A0 … A7, 5V, RESET, GND, not connected (VIN on a Nano) |

The rows carry the Nano's pin order and names, so sketches and pin maps carry over, but they are 1.0 in apart (a Nano is
0.6 in): the board does not plug into a Nano socket or straddle a breadboard. For that, use `templates/atmega328p-nano-dropin`
(18 × 43.2 mm, 0.6 in rows, parts on both sides).

## Placement

The MCU is turned 180°: PD5–PB4 (D5–D12, pins 9–16) face row 1 in the same left-to-right order as the header, PC2–PC5
(A2–A5) face row 2, D13 / AVCC / AREF / A0 / A1 are on its left side next to their capacitors, XTAL and VCC on its right
side next to the crystal and C3 / C4. The first placement (pin 1 top left) put D5–D12 on the side facing row 2, and D9
had to run 72 mm round the chip.

## Design notes

- 16 MHz needs 5 V (speed grade: 13.3 MHz maximum at 3.3 V). Program the brown-out fuse to 4.3 V in a product; the
  Arduino default (2.7 V) leaves the chip out of its speed grade between 2.7 and 3.8 V.
- A blank ATmega328P has no bootloader and runs at 1 MHz (internal 8 MHz RC with the CKDIV8 fuse): burn the Optiboot
  (Arduino Nano) bootloader and fuses over the ICSP pads (J2: 1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND; ISP clock
  below 250 kHz) once after assembly, then upload over USB.
- D3 (Schottky) clamps RESET to 5 V against the kick from the DTR auto-reset capacitor; remove it only for high-voltage
  programming.
- AVCC is tied straight to 5 V with 100 nF (C5, beside pin 18); add the datasheet's LC filter when the ADC must be quiet.
  AREF has 100 nF (C6).
- The AP2112K has its own input (C10) and output (C12) capacitors at its pins.
- CH340C runs at 5 V (same logic level as the ATmega); 1 kΩ series resistors in TX / RX.
- USB D+ / D- are autorouted (short, full speed). They cannot be drawn as a clean pair on one side: the CH340C has UD+
  on pin 5 and UD- on pin 6, the reverse of the order the USB-C receptacle presents (see
  `references/placement-and-copper.md`, pin order), so the lines cross with vias. At 12 Mbit/s the few millimetres of
  length difference do not matter; review them in KiCad. (The drop-in template puts the CH340C on the bottom side, which
  mirrors its pins and removes the crossing.)

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges except C8 (0.6 mm).
- KiCad 10.0.6: ERC 0, netlist 0 differences, DRC 0 errors, schematic parity 0, all STEP models found.
- Autorouted 2-layer copy (one Freerouting thread): KiCad 10 DRC 0 errors, 0 unconnected, 41 vias, 1,086 mm of track.
  Freerouting left +5V in three pieces and the maze-router finisher joined them (31 mm, and 56 mm with a detour: worth a
  look in KiCad). Longest signal nets: RESET 74 mm (MCU, key, both RST pins, ICSP, DTR capacitor, clamp), D1 / D0 56 /
  56 mm (CH340C, MCU and the far end of row 1), D13 54 mm and D11 / D12 48 / 41 mm (they also go to the ICSP pads);
  USB_DP / USB_DN 20.8 / 19.0 mm with 3 / 0 vias. Remaining warnings: the receptacle's silkscreen crossing the board
  edge.
- `board-review/scripts/kicad_review.py` on the routed copy: no decoupling or regulator findings; four Minor (+5V, +3V3
  and VBUS run narrower than their class for 2.6–7.6 mm, down to 0.30 / 0.38 mm where they reach pads; the USB pair
  differs by 1.8 mm, harmless at 12 Mbit/s) and Notes for fiducials, the crystal load (12 pF capacitors give about
  9 pF, the crystal's CL) and the header pins without ESD parts (a Nano has none either).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- LCSC numbers were checked when the template was made; recheck stock and price before ordering.

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`.
Firmware: `embedded-firmware` (Arduino AVR Boards or MiniCore; avr-gcc). Hardware details:
`microcontrollers/references/avr-and-arduino.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 52 vias in total, 11 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 1.09 m of track; 55 of 62 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 20.8 / 19.0 mm, vias 3 / 0 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
