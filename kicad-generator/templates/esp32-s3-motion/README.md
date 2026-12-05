# ESP32-S3 motion controller template

A 120 × 90 mm, 4-layer controller for small machines: ESP32-S3-WROOM-1-N8, three TMC2209 stepper axes on one UART
with StallGuard (DIAG) lines and three endstop inputs, eight hobby-servo outputs from a PCA9685, a CAN port, an
RS-485 port and an nRF24L01+ socket. 12–24 V input with a 10 A fuse, an ideal-diode reverse block and a TVS; a 5 V / 5 A
buck for the servos, the PCA9685 and the CAN transceiver; a 3.3 V / 3 A buck for the logic that also runs from USB
alone for flashing. It is built from the circuit blocks in `generator/blocks/` and is their worked example.

## Blocks and parts

| Function | Parts | Notes |
|---|---|---|
| Input | J1 KF301-5.0-2P, F1 Littelfuse 0451010.MRL (10 A), U1 LM74700QDDFRQ1 + Q1 BSC028N06NS, D1 SMCJ30A, C1 330 µF 35 V | ideal diode: 20 mV forward regulation, turns off in 0.45 µs typical (0.75 µs maximum) on a reversed supply |
| 5 V servo rail | U2 TPS54560BDDAR, L1 10 µH 15.5 A, D2 B560C (60 V 5 A), 3 × 47 µF, C13 470 µF | a design proven on an earlier board: 400 kHz, starts at about 6.5 V and stops at about 5 V (TI's worked example uses the same 442 k / 90.9 k divider), 5.0 V |
| 3.3 V logic | U3 LMR51430XDDCR (36 V, 3 A, 500 kHz), L2 5.6 µH, 100 k / 22 k feedback (3.33 V, computed) | VLIN = +VM or USB VBUS through two B5819W |
| MCU | U5 ESP32-S3-WROOM-1-N8, USB-C with USBLC6-2SC6, EN RC, RESET / BOOT, status LED | antenna end on the bottom edge |
| Steppers | 3 × `TMC2209` block (U10–U12): UART addresses 0, 1, 2; 0.11 Ω 0.5 W 1210 sense; 220 µF per axis; JST XH 4-pin | R15 (1 k) from IO10 to the shared PDN_UART net, R16 pulls DRV_EN up |
| Servos | `ServoBank` block (U13 PCA9685 at 5 V, BSS138 level shifter, 8 × 1×3 headers with 220 Ω) | I2C 0x40 on IO12 / IO13 |
| CAN | `CAN` block (U14 TJA1051T/3, split termination behind two solder jumpers, PESD2CANFD24V-TR, 3.81 mm terminal) | IO14 / IO21 |
| RS-485 | `RS485` block (U15 SP3485EN, 120 Ω behind a solder jumper, bias pair not fitted, SM712, 3.81 mm terminal) | UART0 (TXD0 / RXD0), DIR on IO1 |
| nRF24L01+ | `NRF24Socket` block (2 × 4 socket on the breakout footprint, 10 µF + 100 nF) | SPI on IO35–IO38, CE IO39, IRQ IO40 |
| Endstops | J3–J5 JST XH 3-pin, 10 k pull-up, 1 k / 100 nF filter | IO41, IO42, IO2 |

GPIO map: netlist.py header (keep firmware config.h identical).

## Design notes

- Run the motors from 24 V nominal at most: the TMC2209's VS limit is 29 V and D1 (30 V standoff) only clamps spikes.
- Drivers start disabled (DRV_EN pulled up) and, until the firmware configures them over UART, run at the current
  set by VREF = 0.88 V. Firmware: set `pdn_disable`, `mstep_reg_select`, `I_scale_analog = 0`, then IRUN / IHOLD
  (`motion-control/scripts/stepper_calc.py`; `motion-control/references/steppers-and-drivers.md`).
- The PCA9685 runs at 5 V so the servo signals are 5 V; its I2C goes through the BSS138 shifter (a 3.3 V output is
  below the PCA9685's 0.7 × VDD input threshold at 5 V). 50 Hz needs prescale 121.
- Size the 12–24 V supply for the motors plus the servo rail: the TPS54560B draws up to about 1.2 A from 24 V or
  2.5 A from 12 V at 5 V / 5 A (computed, 85 % efficiency assumed).
- USB alone: VLIN is VBUS minus one B5819W drop, about 4.3–4.7 V. The LMR51430 is specified from 4.5 V and its UVLO
  rising threshold lies between 3.89 and 4.5 V (TI SLUSEF4A), so a weak USB port may not start a worst-case part.
  Flash from a port that holds 5 V or with +VM connected; for guaranteed USB-only operation replace D4 with an ideal
  diode, or feed 3.3 V from VBUS through an LDO with reverse-current blocking.
- RS-485 uses UART0, ESP-IDF's default console: move the console to USB Serial/JTAG
  (`CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG=y`) so log output never reaches the bus. The 10 k pull-down on DIR keeps the
  transceiver receiving while the ROM bootloader prints at reset.
- Close the CAN termination jumpers (both, JP1 and JP2) and the RS-485 one only on the boards at the two ends of each
  cable; fit the RS-485 bias pair on one node only.
- The nRF24 module sits on its socket with the antenna end towards the right edge; for PA/LNA modules add a separate LDO.
- U1's TSOT-23-8 has 0.15 mm between pads: `CUSTOM_RULES` allows 0.15 mm clearance inside its courtyard.

## Checked (October 2026)

Built with `build.sh` (KiCad 10.0.6, 4 layers, Freerouting 2.4.1):

- Schematic: 155 parts, 536 pins, KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 159 footprints, 138 nets, 4 layers (In1 GND, In2 GND with the +VM area under the axes); KiCad 10 DRC
  0 errors (5 silk-to-edge warnings), footprint / schematic parity 0, all 31 3D models found.
- Autorouted (Freerouting plus the maze-router finisher, about 17 minutes): 0 unconnected, KiCad 10 DRC 0 errors
  (5 silk-to-edge warnings), 207 vias in total, about 4.1 m of track. USB D+ / D− came out 52.4 / 54.1 mm with 2 vias
  each: fine for full speed; look at the pair in KiCad before ordering. The finisher joined supply gaps (+3V3 4 and
  31 mm, +5V 27 mm, GND 17 mm) and the 3.3 V buck's switch node (4 mm, after re-routing its EN line); see
  `route_report.json`.
- Every part has a checked LCSC number: the 62 Ω UART series resistors (C17784), the 0.11 Ω 1210 sense resistors
  (C407220), the PESD2CANFD24V-TR CAN TVS (C552486) and the 2 × 4 nRF24 socket (C2977588) were the last four.
  BOM 66 lines, 150 parts (= CPL), 3 lines not assembled.
- The block copper (TMC2209 pins, servo VDD, CAN_L escape), the LM74700 sense and gate tracks and the M2_DIAG line
  (a 49 mm run from axis 2's DIAG pin, boxed in by the block copper, that the autorouter found on some runs only) in
  `placement.copper()` are what make the board route completely. The placer moves 51 parts (up to 4.3 mm, mostly in
  the two buck converters' columns): look at each buck's input-capacitor loop in KiCad before ordering, and read the
  nudge list (the `placement:` line `gen_pcb.py` prints) after any change.
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- TMC2209 current constants (V_FS, 20 mΩ) and the exposed-pad land pattern: from the TMC22xx family and KiCad's
  TMC2208-based footprint; the TMC2209 data sheet text past section 6.4 could not be read.

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(4 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (5 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 410 vias in total, 203 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 4.07 m of track; 59 of 65 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 52.4 / 54.1 mm, vias 2 / 2 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
