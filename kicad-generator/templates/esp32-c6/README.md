# ESP32-C6 template

ESP32-C6-MINI-1-N4 (RISC-V 160 MHz, Wi-Fi 6, BLE 5, 802.15.4 for Thread / Zigbee / Matter) with its PCB antenna hanging
past the top edge, native USB Serial/JTAG on USB-C (flashing, console, debugging), USBLC6-2SC6 ESD, AP2112K 3.3 V,
BOOT and RESET keys, status LED, 1×8 IO header pads (not assembled). 48 × 40 mm, 4 × M2.5, SMD on top for JLCPCB
(the two 6 mm keys through-hole),
2 layers (4 with `HW_LAYERS=4`).

## Pin map (keep identical in the firmware)

| Module pad | GPIO | Net | Use |
|---|---|---|---|
| 17 / 18 | GPIO12 / GPIO13 | C6_DN / C6_DP | USB Serial/JTAG, 22 Ω series (R5 / R6) |
| 23 | GPIO9 | IO9 | BOOT key SW1 to GND, 10 kΩ pull-up (strapping pin: low at reset = download mode) |
| 22 | GPIO8 | IO8 | 10 kΩ pull-up (strapping pin: must read 1 for download mode) |
| 8 | EN | EN | RESET key SW2, 10 kΩ / 1 µF RC |
| 28 | GPIO22 | LED | D2 via 1 kΩ |
| 5, 6, 9, 10, 15, 16 | GPIO2-GPIO7 | IO2-IO7 | header J2 (with 3V3 and GND) |

Pads from the ESP32-C6-MINI-1 datasheet v1.5 (table 3-1); compare with the current revision before ordering.

## Design notes

- Antenna: the module's antenna end hangs past the top edge (Espressif's preferred placement); no copper under it on any
  layer. The footprint's keep-out lies off the board.
- Power: Wi-Fi transmit peaks reach about 382 mA, so the regulator must deliver at least 500 mA (datasheet table 6-2):
  AP2112K (600 mA). 22 µF + 100 nF at the 3V3 pad, 10 µF where the rail starts, B5819W between VBUS and the LDO
  (no current back into the USB host).
- USB is drawn in `placement.py: copper()`: receptacle fan-out, straight through the ESD array, one pair into pads 17 / 18.
- 3D: KiCad 10 has no model of the module; `models3d.py` draws a simple one (`ESP32-C6-MINI-1.wrl`).

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, schematic / PCB parity 0, DRC 0 errors, all 3D models found.
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 15 vias, about 0.54 m of track; USB_DP / USB_DN 14.8 /
  11.5 mm, C6_DP / C6_DN 11.4 / 11.4 mm, no vias. Remaining warnings: silkscreen crossing the board edge (receptacle and
  module overhang, expected).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- ESP32-C6-MINI-1-N4 (LCSC C5736265) was out of stock at LCSC when the template was made (2026-10-13): check stock, or
  buy it elsewhere and fit it by hand (mark it as a loose part).

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. Firmware:
`embedded-firmware` (ESP-IDF 5.x, `idf.py set-target esp32c6`); hardware details: `microcontrollers/references/esp-family.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (4 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 53 vias in total, 35 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.56 m of track; 26 of 26 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 14.8 / 11.5 mm, vias 0 / 0 (the build prints a warning: an autorouter does not match pairs).
- C6_DP / C6_DN: 11.4 / 11.4 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
