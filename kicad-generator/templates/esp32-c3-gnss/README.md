# ESP32-C3 GNSS tracker template

A 72 × 46 mm, 4-layer battery tracker: ESP32-C3-WROOM-02-N4 (Wi-Fi, BLE, native USB Serial/JTAG), a u-blox MAX-M10S
GNSS receiver with a U.FL for a passive antenna, a BQ24075 single-cell Li-ion charger with power path, DW01A
protection for a bare cell, an AP2112K 3.3 V regulator, a battery voltage divider, BOOT / RESET keys and three LEDs. It is the battery-power and GNSS example of
the circuit blocks in `generator/blocks/` (`kicad-generator/references/circuit-blocks.md`).

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| USB-C | `UsbCPower` block with data (5.1 k Rd, SMAJ5.0A, USBLC6-2SC6); R5 / R6 22 Ω | pair drawn in `placement.copper()` as in the esp32-c3 template, no via |
| Charger | `Charger` block (BQ24075RGTR, RISET 2.2 k = 405 mA, RILIM 1.5 k, TS 10 k fixed, CHG and PWR LEDs) | input limit 500 mA (EN2 low, EN1 high); OUT = VSYS |
| Cell | J1 JST PH 2-pin (S2B-PH-K, right angle) on the left edge | one bare Li-ion / Li-Po cell (a cell with its own protection board works too) |
| Protection | `CellProtection` block (DW01A, 2 × AO3400A drain to drain in the cell's negative lead, 100 Ω / 100 nF, 1 k) | over-charge 4.30 V, over-discharge 2.50 V, over-current about 3.9 A full cell / 1.35 A worst case: rate the load at 1 A |
| 3.3 V | `Ldo` block (AP2112K-3.3, 4.7 µF in and out) from VSYS | specified to 6 V input, so it takes the BQ24075's OUT (up to 5.6 V) |
| MCU | U1 ESP32-C3-WROOM-02-N4, 10 µF + 100 nF, EN 10 k / 1 µF, pull-ups on IO2 / IO8 / IO9, LED on IO10 | antenna end on the top edge |
| Battery sense | R7 / R8 100 k / 100 k + C4 100 nF into IO1 (ADC1_CH1) | VBAT / 2: 4.2 V reads 2.1 V, inside ATTEN3's 0–2500 mV range (ESP32-C3 data sheet v2.4, table 5-6) |
| GNSS | `GnssMaxM10` block (MAX-M10S-00B, 100 nF + 10 µF, U.FL on the right edge) | UART1 on IO4 (TX) / IO5 (RX), 1 PPS on IO6; 9600 baud 8N1 at power-up |

GPIO map: netlist.py header (keep firmware config.h identical). Free: IO7, IO3, IO0 and the UART0 pads (RXD / TXD).

## Design notes

- Ground: the board GND is the protected P−; the cell's negative lead goes through the two protection FETs (`BATT`
  class, 0.4 mm), so measure the cell between J1 pins, not against board GND.
- Power path: with USB plugged in, VSYS is VBUS minus the BQ24075's input switch and the cell charges at up to 405 mA
  within the 500 mA input limit; unplugged, VSYS runs from the cell through the internal FET. Below about 3.6 V cell
  voltage the AP2112K drops out during Wi-Fi bursts (250 mV typical dropout at 600 mA); the C3 runs down to 3.0 V.
- Charge-path tracks are 0.3 mm because they enter the BQ24075's 0.5 mm-pitch pads; that carries 0.68 A conservatively
  (`engineering-calculators/scripts/trace_calc.py`). Wire EN1 / EN2 to GPIOs and widen the tracks outside the QFN before
  using the 1.07 A ILIM mode, and only after reading a 1.5 A or 3.0 A source on the CC pins.
- RF_IN runs 3.1 mm straight into the U.FL as a 0.37 mm track with 0.3 mm to the pour over the In1 ground plane: about
  50 Ω on JLC04161H-7628 (`engineering-calculators/scripts/impedance_calc.py`: 50.2 Ω as microstrip, 50.4 Ω with the
  pour gap). The receiver sits in
  the bottom-right corner, away from the Wi-Fi antenna.
- Battery life: the receiver draws 7.5–13 mA while tracking and acquiring, the AP2112K 55 µA and the divider about
  21 µA from the cell. Use the receiver's power-save modes from the u-blox interface description, or add a supply switch
  for long sleeps (then hold the C3's TX pin low while the receiver is off so it is not back-powered through RXD).
- V_BCKP is left open (no backup supply, integration manual Table 1): every power-up is a cold start. Add a backup cell
  or supercapacitor on V_BCKP (1.65–3.6 V, `vbckp=` in the block) for faster fixes.
- USB, download mode and strapping pins as in the esp32-c3 template: hold BOOT, press RESET; no load may pull IO8 low.

## Checked (October 2026)

Built with `build.sh` (4 layers, Freerouting 2.4.1), with the cell protection added:

- Schematic: 51 parts, 178 pins, 39 nets; KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 55 footprints, In1 / In2 GND; KiCad 10 DRC 0 errors (4 silk-to-edge warnings, and 6 unconnected-via
  warnings before routing for the vias drawn in `copper()`), footprint / schematic
  parity 0, all 16 3D models found (the MAX-M10S body comes from `models3d.py`).
- Autorouted in one pass (under 2 minutes): 0 unconnected, KiCad 10 DRC 0 errors (the same 4 silkscreen warnings),
  47 vias, about 0.88 m of track (the maze-router finisher added plane vias for ten GND pads and joined one GND gap). C3_DP / C3_DN 17.7 / 16.9 mm and USB_DP / USB_DN 12.6 / 11.6 mm without vias, RF
  3.1 mm.
- Every part has a checked LCSC number; the BOM has 30 lines (50 parts).

## Not verified

- Not built or tested on hardware.
- DW01A (PUOLOP): no maker package drawing (KiCad's JEDEC SOT-23-6 is used), the TD pin is left open with a not-fitted
  0 Ω to the cell negative, and the delay values in the data sheet text are garbled.
- KiCad's `ublox_MAX` footprint was drawn for MAX-6/7/8: pitch and corner pads agree with the M10S data sheet, but the
  M10S integration manual's land pattern section could not be read. Compare before ordering.
- KiCad's VQFN-16 exposed pad (from a TI TLV62095 drawing) against TI's RGT0016C drawing for the BQ24075.
- The AP2112K pinout comes from the plugin's earlier boards (the Diodes data sheet refused automated reads).

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(4 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (4 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 111 vias in total, 62 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.91 m of track; 35 of 39 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 12.6 / 11.6 mm, vias 0 / 0.
- C3_DP / C3_DN: 17.7 / 16.9 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
