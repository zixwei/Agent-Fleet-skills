# ESP32-C3 template

Espressif ESP32-C3-WROOM-02-N4 (RISC-V 160 MHz, Wi-Fi 4, BLE 5, 4 MB flash, PCB antenna at the top edge): native USB
Serial/JTAG on USB-C (flashing, console, debugging; no USB-UART bridge) through 22 Ω series resistors and USBLC6-2SC6
ESD, B5819W reverse block, AP2112K 3.3 V (600 mA, the module needs at least 500 mA), EN RC 10 kΩ / 1 µF, BOOT (GPIO9) and
RESET keys, pull-ups on the strapping pins GPIO2 / GPIO8 / GPIO9, LED on GPIO10, 1×8 header pads on the left edge.
48 × 42 mm, 4 × M2.5, SMD on top for JLCPCB (keys through-hole), 2 layers (4 with `HW_LAYERS=4`).

## Pin map (module pads, ESP32-C3-WROOM-02 datasheet table 3-1)

| Pad | GPIO | Net | Use |
|---|---|---|---|
| 1 / 2 | 3V3 / EN | +3V3 / EN | 10 µF + 100 nF at pad 1; EN 10 kΩ / 1 µF, RESET key |
| 3–6 | IO4–IO7 | IO4–IO7 | header J2 |
| 7 | IO8 | IO8 | strapping: 10 kΩ pull-up (must read 1 for download mode; no LED here) |
| 8 | IO9 | IO9 | strapping / BOOT key, 10 kΩ pull-up |
| 10 | IO10 | LED | D2 via 1 kΩ |
| 11 / 12 | GPIO20 / GPIO21 | RXD / TXD | UART0, header J2 (serial fallback) |
| 13 / 14 | IO18 / IO19 | C3_DN / C3_DP | native USB through R5 / R6 (22 Ω) |
| 16 | IO2 | IO2 | strapping pin (not a boot-mode select): 10 kΩ pull-up as Espressif recommends |
| 9, 19 | GND | GND | exposed pad with vias |

Download mode: GPIO9 low with GPIO8 high at reset (hold BOOT, press RESET). GPIO2 does not select the boot mode
(ESP32-C3 datasheet v2.4, strapping pins note 2); its pull-up only keeps it from glitching at reset. A blank module enumerates as
"USB JTAG/serial debug unit".

## Design notes

- USB is one column on the right, drawn in `placement.py: copper()`: receptacle fan-out, straight through the ESD array
  into the 22 Ω pair, then a 0.5 mm-pitch pair up beside the module that turns west into pads 14 / 13. Pads 10–12
  (LED, RXD, TXD) escape down and left inside the pair, so nothing crosses it.
- The antenna end overhangs the top edge; keep copper off every layer under and beside it and keep metal away
  (`pcb-design/references/esp32-hardware.md`, `microcontrollers/references/esp-family.md`).
- The module footprint's exposed-pad vias are 0.2 mm drills (`RULES min_through_hole_diameter`), inside JLCPCB's free
  via rules. `models3d.py` generates a 3D model for this module (KiCad 10 also ships a STEP model).
- ESP32-C6 / C5 / H2 variants: same circuit idea, different boot pins and modules (`microcontrollers/references/esp-family.md`);
  draw their module footprint in `extra.py` if KiCad's library has none.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, netlist 0 differences, DRC 0 errors, schematic parity 0, all 3D models found.
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 22 vias in total, about 0.63 m of track; USB with no
  via: receptacle to resistors 12.5 / 11.5 mm (D+ / D-), resistors to the module 13.7 / 12.9 mm. `placement.copper()`
  ties the receptacle's VBUS pads; the finisher joined the rest of VBUS (13 mm). Remaining warnings: silkscreen of the
  receptacle and the module crossing the board edge (both overhang it on purpose).
- 4 layers (`HW_LAYERS=4`): the same checks pass; the autorouted copy routes completely (0 unconnected, DRC 0 errors,
  16 vias in total, about 0.51 m of track), but the finisher joined RXD and TXD with 43 / 46 mm detours: shorten them
  by hand in KiCad, or stay on 2 layers.
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- LCSC numbers were checked when the template was made; recheck stock and price before ordering.

Firmware: `embedded-firmware` (Arduino esp32 core 3.x or ESP-IDF; set "USB CDC On Boot" to Enabled for `Serial` on USB).

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (4 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 43 vias in total, 27 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.66 m of track; 8 of 10 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 12.5 / 11.5 mm, vias 0 / 0.
- C3_DP / C3_DN: 13.7 / 12.9 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
