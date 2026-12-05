# ESP32-S3 I/O controller template

A 130 × 95 mm, 4-layer I/O board for a 12 V system: ESP32-S3-WROOM-1-N8, four opto-isolated digital inputs, two
4–20 mA inputs, two relay outputs (SELV contacts), two MOSFET load outputs for valves or solenoids, an RS-485 port, a
16 MB SPI flash for logging and an 8-bit 3.3 V ↔ 5 V expansion port. It is built almost entirely from the circuit blocks
in `generator/blocks/` and is their second worked example (`kicad-generator/references/circuit-blocks.md`).

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| 12 V input | J1 KF301-5.0-2P, F1 2 A PTC (1812), `ReversePmos` block (AO3401A, BZT52C10, SMAJ15A) | 9–15 V systems only: the AO3401A is a 30 V part, a 24 V TVS would clamp above it |
| 3.3 V | `Buck` block (LMR51430XDDCR, 5.6 µH, 100 k / 22 k = 3.33 V) | logic, ESP32, opto pull-ups, RS-485 |
| 5 V | `Buck` block (LMR51430XDDCR, 6.8 µH, 22 k / 3.0 k = 5.00 V) | level shifter B side and pin 9 of J2 |
| USB-C | `UsbCPower` block with data (5.1 k Rd, SMAJ5.0A, USBLC6-2SC6) | data only: VBUS feeds nothing but the ESD parts, so connect 12 V to flash |
| MCU | U1 ESP32-S3-WROOM-1-N8, EN 10 k / 1 µF, IO0 pull-up, RESET / BOOT keys, status LED | antenna end on the bottom edge, keep-out band off the board |
| Opto inputs | `OptoInput` block × 4 (LTV-817S rank C, 2 × 2.2 k, 1N4148W, 100 nF, 10 k pull-up, 3.81 mm pluggable terminals) | 24 V: 5.2 mA, 12 V: 2.5 mA LED current (computed); output low = input on; copper keep-out between the pin rows on every layer |
| 4–20 mA | `CurrentLoop` block × 2 (50 mA PTC, 120 Ω 1 % shunt, 1N4148W, SMAJ28A, 10 k / 100 nF) | 0.48–2.40 V into ADC1; loop − is board GND (not isolated) |
| Relays | `LowSideOut` block, relay kind (AO3400A, 1 k / 100 k, 1N4148W, Omron G5NB-1A-E 12 V, LED, KF301-5.0 terminal) | contacts 3 A 30 VDC / 5 A 250 VAC resistive (Omron); this layout is for SELV contact circuits only |
| Load outputs | `LowSideOut` block, load kind (AO3400A, SS34 flyback, LED, 3.81 mm terminal: +12 V and OUT) | drain tracks 0.6 mm (they enter a SOT-23 pad): 2.2 A by IPC-2221, so 2 A per load at most |
| RS-485 | `RS485` block (SP3485EN, 120 Ω behind a solder jumper, bias pair not fitted, SM712, 3.81 mm terminal) | UART0 (TXD0 / RXD0), DIR on IO8 |
| Flash | `SpiFlash` block (W25Q128JVSIQ, 100 nF, 10 k on /WP and /HOLD, /CS pull-up not fitted) | IO10–IO13 |
| Expansion | `LevelShifter8` block (TXS0108EPWR, 100 nF each side, 10 k OE pull-down), J2 1 × 10 header (B0–B7, 5 V, GND) | push-pull signals; not for multi-device I2C (use BSS138 shifters) |

GPIO map: netlist.py header (keep firmware config.h identical). IO35–IO37 are free only on the N8 module (octal-PSRAM
variants use them); IO39–IO42 are the JTAG pins, so debug over the native USB.

## Design notes

- Power tree: J1 → F1 → reverse P-FET → +12V → relay coils, load outputs and both bucks. Keep the total +12V load at
  2 A or less (F1 holds 2 A). Track widths from `engineering-calculators/scripts/trace_calc.py` (IPC-2221, 1 oz outer
  layer, 20 °C rise): +12V trunk 0.8 mm (2.76 A), relay contacts 1.0 mm (3.24 A), load drains 0.6 mm (2.24 A). The
  script's conservative widths do not fit the terminal and SOT-23 pads, so keep these tracks short.
- UART0 drives the RS-485 port: move the ESP-IDF console to USB Serial/JTAG (`CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG=y`).
  The DIR pull-down keeps the transceiver receiving while the ROM bootloader prints at reset.
- Opto inputs: the isolation is only as good as the gap. The block keeps copper out from under each optocoupler on
  every layer; inputs from mains-powered equipment need 6 mm between field and logic copper
  (`pcb-design/references/protection-and-mains-safety.md`).
- 4–20 mA: firmware should flag readings below 3.6 mA (broken loop) and above 21 mA. A field supply wired straight onto
  an input drives up to 200 mA through the PTC and shunt until the PTC trips: replace the shunt after such a fault, or
  use an active limiter. Calibrate the 1 % shunt in firmware or fit a 0.1 % part.
- Relays: the board keeps no 6 mm creepage or slot between contact and coil copper. For mains on the contacts, add the
  spacing and a slot first (Omron gives 6.0 mm creepage and clearance for the G5NB-E).
- Level shifter: raise OE only after both rails are up; no pull-downs, LEDs or heavy loads on its pins (the TXS0108E's
  internal 4 kΩ pull-ups set the high level).

## Checked (October 2026)

Built with `build.sh` in a scratch copy (4 layers, Freerouting 2.4.1):

- Schematic: 134 parts, 391 pins, 99 nets; KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 138 footprints, 107 nets, In1 / In2 GND; KiCad 10 DRC 0 errors (5 silk-to-edge warnings, and
  2 unconnected-via warnings before routing for the level-shifter supply vias), footprint / schematic parity 0, all 23
  3D models found. The placer moves 10 parts by 0.6–1.3 mm (terminal blocks J11–J20 and a few resistors).
- Autorouted in one pass (about 7 minutes): 0 unconnected, KiCad 10 DRC 0 errors (5 silk-to-edge warnings), 109 vias
  in total, about 3.2 m of track. Each `Buck` block now draws its switch node (pin, inductor, bootstrap capacitor) in
  `copper()`, so the 24 mm detours of the first build are gone. USB D+ / D− came out 63.0 / 54.1 mm (no vias / 5 vias):
  the finisher re-routed D− after joining VBUS. Fine for full speed (12 Mbit/s), but look at the pair in KiCad before
  ordering, or draw it in `placement.copper()` as the gateway template does.
- Two earlier routing runs each left one supply pad open (a USB-C VBUS pad group; the level shifter's VCCA / VCCB).
  `placement.copper()` now ties the receptacle's VBUS pads under its body and the `LevelShifter8` block draws its supply
  stubs; read `route_report.json` after every change: the same files give the same route (the generator fixes KiCad's
  footprint order), but any change to parts or placement gives Freerouting a different start.
- Every part has a checked LCSC number; the BOM has 44 lines.

## Not verified

- Not built or tested on hardware.
- The W25Q128 wiring comes from Raspberry Pi's RP2040 hardware guide (Winbond refuses automated reads), and the
  AO3400A / AO3401A pin numbers (1 G, 2 S, 3 D) from the plugin's earlier boards.
- Relay pad roles (A1 / A2 coil, 13 / 14 contact) come from KiCad's footprint pad names; the Omron terminal drawing
  could not be read.

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(4 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (5 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 393 vias in total, 288 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 3.25 m of track; 52 of 57 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 57.5 / 63.6 mm, vias 3 / 2 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
