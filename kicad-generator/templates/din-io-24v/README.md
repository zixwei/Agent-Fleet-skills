# 24 V DIN-rail I/O template

A 100 × 80 mm, 4-layer I/O board for 24 V DC systems in a DIN-rail case: STM32F072CBT6, eight opto-isolated 24 V inputs,
four 0.5 A high-side (sourcing, PNP-style) outputs, an RS-485 port with hardware driver enable and USB-C for configuration
and DFU. Terminals on the two long edges (inputs on top, power, RS-485 and outputs at the bottom), all 3.81 mm pluggable
headers. Built from the circuit blocks in `generator/blocks/` (OptoInput, RS485, UsbCPower); `netlist.py` adds the 24 V
input stage, the buck, the MCU and the outputs. SMD on top for JLCPCB (only the 14 terminal headers through-hole), In1
GND, In2 3.3 V.

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| 24 V input | J1 KF2EDGR-3.81-2P, F1 Littelfuse 0451004.MRL (4 A), Q1 Vishay SUD50P06-15 (-60 V P-FET, body diode forward) with R1 100 kΩ and BZT52C10 gate clamp, D1 SMCJ30A, C1 220 µF 35 V | 18-30 V systems; F1 covers the whole board (2.5 A budget on +24V) |
| 3.3 V | U2 TI LMR51610YDBVR (4-65 V in, 1 A, 1.1 MHz), L1 8.2 µH FNR5040S8R2MT, 2 × 4.7 µF 50 V + 100 nF in, 22 µF out, 10 kΩ / 3.22 kΩ = 3.28 V, EN divider 100 kΩ / 10 kΩ | logic starts at about 13.5 V and stops at about 11 V (computed from TI's EN thresholds) |
| 24 V monitor | 100 kΩ / 10 kΩ + 100 nF into PA0 (ADC_IN0) | 24 V reads 2.18 V |
| MCU | U1 STM32F072CBT6, AN4080 decoupling, BOOT0 and RESET keys (TS-1187A), RUN / ERR LEDs, Tag-Connect TC2030 SWD pads | crystal-less USB (HSI48 + CRS) |
| Inputs | `OptoInput` block × 8 (LTV-817S rank C, 2 × 2.2 kΩ, 1N4148W, 100 nF, 10 kΩ pull-up to 3.3 V) | 24 V: 5.2 mA, output low = input on; copper keep-out under each optocoupler on every layer |
| Outputs | per channel: SUD50P06-15 high side, gate held off by 10 kΩ, BSS138 pulls it through 4.7 kΩ, BZT52C10 clamps VGS at -10 V, 100 kΩ pull-down on the MCU line, Littelfuse 2920L075/60MR PTC (0.75 A hold, 1.5 A trip), B5819W freewheel diode, LED + 10 kΩ, terminal OUT / 0V | sourcing outputs as on PLCs: the load goes between OUT and 0V |
| RS-485 | `RS485` block (SP3485EN, 120 Ω behind a solder jumper, bias pair not fitted, SM712) | USART2 PA2 / PA3; DE on PA1 = USART2_RTS, so the USART's driver-enable mode (DEM) can drive it |
| USB-C | `UsbCPower` block with data (5.1 kΩ Rd, SMAJ5.0A, USBLC6-2SC6) | data only: VBUS feeds nothing but the ESD parts, so connect 24 V to run or flash the board |

Pin map: `netlist.py` docstring (keep firmware identical). IN1 is the leftmost input terminal (PB9), IN8 the rightmost
(PA15); OUT1-OUT4 left to right on PA4-PA7.

## Design notes

- Output drive: on, VGS = -24 × 10 / 14.7 = -16.3 V before the zener clamps it to about -10 V (2 mA in the zener);
  off, 10 kΩ holds the gate at the source. The SUD50P06-15 (28 mΩ at -10 V per its LCSC listing) dissipates a few mW
  at 0.5 A. Turn-off is slow (10 kΩ into the FET's gate charge): fine for valves, relays and lamps, not for PWM above a
  few hundred hertz.
- A short on an output trips its PTC (1.5 A trip, 60 V); it resets once the short is gone. The freewheel diode clamps
  inductive loads at the terminal.
- Inputs follow the 24 V level (about 5 mA at 24 V); thresholds are those of the optocoupler LED and are not checked
  against IEC 61131-2 types. Inputs from mains-powered equipment need 6 mm between field and logic copper.
- The buck's bootstrap, switch node and input path are drawn in `placement.py: copper()` from the regulator's pads;
  the MCU's four VSS pins get a via each under the package body.
- The 100 mm board length is meant for a 6-module DIN-rail case (6 × 17.5 mm); check the case's PCB drawing.
  `enclosure-design/scripts/enclosure.py box` draws the cutouts.
- 3D: KiCad 10 has no 2920 model; `models3d.py` draws one.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors. The placer moved the input block's parts by 0.6 mm,
  RS-485 block parts by up to 1.2 mm, output-driver parts by up to 2.6 mm, D1 and R5 by 2.7 mm, and the other buck
  divider resistors and several MCU capacitors by 3.4-5.3 mm (C16 the most): look at C8-C16 next to their pins in KiCad
  before ordering (nudge list: the `placement:` line `gen_pcb.py` prints).
- KiCad 10.0.6: ERC 0, schematic / PCB parity 0, DRC 0 errors, all 21 3D models found. BOM 44 lines, 150 parts
  (= CPL); 15 lines not assembled (the 14 plugs of the pluggable headers, the two unfitted RS-485 bias resistors).
- Autorouted 4-layer copy (about 4.6 minutes of routing): KiCad 10 DRC 0 errors, 0 unconnected, 110 vias in total, about
  2.0 m of track (the finisher joined two +3V3 gaps, 14 and 23 mm, and re-joined an RS485_A piece it had ripped up, 1 mm). USB D+ / D− 72.7 / 58.4 mm with 4 / 3 vias: the MCU sits
  50 mm from the receptacle; fine for full speed, but look at the pair in KiCad before ordering. Remaining warnings:
  silkscreen of the edge-mounted headers and the receptacle crossing the board edge (expected).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware: input thresholds, output switching, surge behaviour (no IEC 61000-4-5 test).
- The LCSC number of every part was checked when the template was made; recheck stock and price before ordering
  (STM32, SUD50P06-15 and LMR51610 are JLCPCB extended parts).

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. Firmware:
`embedded-firmware` (STM32CubeMX + HAL or Zephyr; USART2 in RS-485 mode with DEM); RS-485 bus details:
`interfaces-and-protocols/references/uart-rs232-rs485.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (14 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 267 vias in total, 157 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 1.98 m of track; 39 of 51 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 72.7 / 58.4 mm, vias 4 / 3 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
