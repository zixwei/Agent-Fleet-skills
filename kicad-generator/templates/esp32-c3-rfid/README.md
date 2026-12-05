# ESP32-C3 NFC / RFID reader template

A 60 × 104 mm, 4-layer 13.56 MHz reader: ESP32-C3-WROOM-02-N4 (Wi-Fi, BLE, native USB Serial/JTAG) with an NXP
CLRC663 plus front end on SPI and a printed 45 × 40 mm, 4-turn loop antenna, powered from USB-C. It reads ISO 14443 A/B
(MIFARE Classic, Ultralight, NTAG, DESFire), FeliCa and ISO 15693 tags. It is the worked example of the `NfcReader`
block (`kicad-generator/references/circuit-blocks-data-radio.md` section 18); background and reader choice in
`peripherals/references/rfid-and-nfc.md`.

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| USB-C | `UsbCPower` block with data (5.1 k Rd, SMAJ5.0A, USBLC6-2SC6); R5 / R6 22 Ω | VBUS feeds the reader's TVDD and the regulator |
| 3.3 V | `Ldo` block (AP2112K-3.3, 4.7 µF in and out) | ESP32-C3, reader VDD / PVDD |
| MCU | U1 ESP32-C3-WROOM-02-N4, 10 µF + 100 nF, EN 10 k / 1 µF, pull-ups on IO2 / IO8 / IO9, LED on IO5, BOOT / RESET keys, J1 header pads (3V3, GND, TXD, RXD, IO6, 5 V) | antenna end on the top edge |
| Reader | `NfcReader` block: CLRC663 plus (C961490), 27.12 MHz crystal, supply capacitors, PDOWN and CS pull-ups, per leg a 470 nH / 120 pF EMC filter, a 39 pF ∥ 6.8 pF series and 150 pF shunt matching (trim place not fitted), 2.2 Ω Q resistor, RX divider 11 k / 1 nF / 1 k | TVDD = USB 5 V for the strongest field |
| Antenna | printed loop on the bottom half of the board (copper only, nothing to buy) | keep-outs: no copper inside the loop on any layer, no pour within 3 mm round it, no tracks over its turns |

GPIO map: netlist.py header (keep firmware config.h identical). The reader's SPI pins sit on the module's right-hand
pads in the order of the CLRC663's top pins (MOSI IO1, SCK IO2, MISO IO3, CS IO10), so the bus needs no crossings;
IRQ IO7, PDOWN IO4.

## Design notes

- Power: VBUS → CLRC663 TVDD (up to 350 mA at full field) and AP2112K → 3.3 V. With Wi-Fi peaks of about 350 mA the
  board can draw 0.7 A: use a port or adapter that gives 1 A. VBUS / TVDD tracks are 0.4 mm (0.83 A conservatively,
  `engineering-calculators/scripts/trace_calc.py`), the antenna path 0.5 mm.
- Tuning before use: the matching values come from an estimated loop (about 1.3 µH, `peripherals/scripts/rfid_antenna.py`).
  Measure the loop's L and R with the reader unpowered, recompute C1 / C2 with `rfid_antenna.py match`, retune with the
  trim places, set R1 for about 1.5 Vpp at RXP / RXN, then check TVDD current and read range with a card. NXP AN11019
  describes the procedure.
- Mounting: keep metal (screws, batteries, a display, a metal case) at least a loop radius away from the antenna, or
  retune with it in place. The two bottom mounting holes reach into the loop's 3 mm clear band: use nylon screws
  there, or tune with the real screws fitted.
- Firmware: SPI mode 0 up to 10 MHz; drive IO4 low to wake the reader (its pull-up keeps it powered down at reset);
  NXP NFC Reader Library or a register-level driver. Low-power card detection (AN11783) needs only firmware.
- USB, download mode and strapping pins as in the esp32-c3 template: hold BOOT, press RESET; IO2 carries SCK, and its
  10 k pull-up keeps the boot level while the reader is powered down.
- Drawn copper (`placement.copper()` and the block): the SPI trio from the module to the reader (F.Cu out of the module,
  B.Cu under the USB lines, 45-degree runs into the reader's top pins), the USB-C VBUS pad groups tied under the
  receptacle, vias for the ESD array's GND and VBUS pins, and the reader's TVSS, PDOWN and TVDD escapes. The autorouter
  left one of these connections open in each of eight earlier runs; read `route_report.json` after any change.

## Checked (October 2026)

Built with `build.sh` (4 layers, Freerouting 2.4.1):

- Schematic: 58 parts, 192 pins, 40 nets; KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 62 footprints, In1 / In2 GND; KiCad 10 DRC 0 errors (4 silk-to-edge warnings, and 8
  unconnected-via warnings before routing for the vias drawn in `copper()`), footprint / schematic parity 0, all 15 3D
  models found. KiCad's HVQFN-32 exposed pad (3.1 mm) lies inside NXP's SOT617-1 range (2.95–3.25 mm).
- Autorouted in one pass (about 3 minutes): 0 unconnected, KiCad 10 DRC 0 errors (4 silk-to-edge warnings), 49 vias,
  about 1.1 m of track; no copper or pour under the loop on any layer. USB_DP / USB_DN 19.4 / 17.8 mm, C3_DP / C3_DN
  9.1 / 13.8 mm (autorouted, with 3 and 2 vias on the minus lines: draw the pair as the esp32-c3 template does for a
  product).
- Every part has a checked LCSC number; the BOM has 30 lines (54 parts); the two trim places are listed as not fitted.
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware; the antenna network is untuned (Design notes: tuning before use).
- The loop inductance is an estimate from a formula, not a field solver or a measurement.
- The AP2112K pinout comes from the plugin's earlier boards (the Diodes data sheet refused automated reads).

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(4 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (4 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 140 vias in total, 91 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 1.06 m of track; 24 of 27 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 19.4 / 17.9 mm, vias 0 / 3 (the build prints a warning: an autorouter does not match pairs).
- C3_DP / C3_DN: 9.1 / 13.8 mm, vias 0 / 2 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
