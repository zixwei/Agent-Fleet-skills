# RP2350 template

RP2350A (dual Cortex-M33 or Hazard3 RISC-V, 150 MHz, 520 KB SRAM, QFN-60 0.4 mm) after Raspberry Pi's "Hardware design
with RP2350" minimal design: W25Q128JVSIQ 16 MB QSPI flash, 12 MHz ABM8-272-T3 crystal, the on-chip core switching
regulator (3.3 µH inductor, 4.7 µF in and out, 33 Ω / 4.7 µF VREG_AVDD filter), USB-C (UF2 bootloader, CDC) with
USBLC6-2SC6 ESD and 27 Ω series resistors, AP2112K 3.3 V, BOOTSEL and RUN keys, SWD on Tag-Connect TC2030 pads, LED on
GPIO25, 1×8 IO header pads (not assembled). 52 × 42 mm, 4 × M2.5, SMD on top for JLCPCB (the two 6 mm keys
through-hole), 4 layers (In1 GND, In2 a
3.3 V plane). The 0.4 mm QFN needs machine assembly.

## Pin map (keep identical in the firmware)

| Pin | GPIO / function | Net | Use |
|---|---|---|---|
| 51 / 52 | USB_DM / USB_DP | RP_DM / RP_DP | USB device (27 Ω R3 / R2 to the receptacle) |
| 60 | QSPI_SS | QSPI_SS | flash /CS; BOOTSEL key SW1 to GND through 1 kΩ (R4); pull-up R5 not fitted |
| 26 | RUN | RUN | RUN key SW2 to GND, 10 kΩ pull-up, Tag-Connect nRESET |
| 24 / 25 | SWCLK / SWDIO | SWCLK / SWDIO | Tag-Connect J2 |
| 37 | GPIO25 | LED | D2 via 1 kΩ |
| 32 / 33 | GPIO20 / GPIO21 | GPIO20 / GPIO21 | J3 TX / RX: UART1 (function F2) |
| 34 / 35 | GPIO22 / GPIO23 | GPIO22 / GPIO23 | J3 SDA / SCL: I2C1 (function F3) |
| 40 / 41 | GPIO26 / GPIO27 | GPIO26 / GPIO27 | J3 A0 / A1: ADC0 / ADC1 |

All J3 signals sit on U1's left side, the side facing J3. Pin numbers from the guide's schematic and the product brief's
pinout (netlist.py lists every pin); compare with the RP2350 datasheet section 1.2 before ordering.

## Design notes

- Core regulator: placed from U1's pads in `placement.py: fixed()` and drawn in `copper()` (the guide warns the layout
  must be "treated in exactly the right way"; this follows its parts and connections, not its exact copper):
  C13 straight under VREG_VIN (49), L1 left of it with its LX pad reached diagonally from VREG_LX (48, 2.8 mm, no via),
  C14 on the 1.1 V output level with L1's output pad, the VREG_AVDD filter (C20, R10) further left. VREG_PGND (47) runs
  inwards into the exposed pad (the guide: PGND "must connect to the main GND"). L1 polarity dot as in the guide.
- 1.1 V: a track ring between the exposed pad and the pin ends joins DVDD 6, 23, 39 and VREG_FB 50; C9 / C10 / C18 on
  the DVDD pins (C18 sits on the regulator output beside C14: a capacitor at pin 39 would block pins 40-43).
- Flash turned 180° right of U1's QSPI corner, so the six QSPI lines run without crossing: SD0 / SCLK / SD3 into its
  left column, SD2 / SD1 / SS over its top into its right column.
- USB drawn as a pair: receptacle fan-out, ESD array (flow-through), 27 Ω pair, 0.4 mm-pitch pair into pins 51 / 52.
- Decoupling 0402 round the QFN (as on Raspberry Pi's designs); the regulator parts are 0603 (the guide's 0402 4.7 µF
  and 33 Ω were out of stock at LCSC on 2026-10-13).
- 3D: KiCad 10 has no QFN-60 7 × 7 model; `models3d.py` draws one. L1 uses the Cenker CKCS201610 model (same size).

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors; four decoupling / power parts nudged by 0.6-0.9 mm.
- KiCad 10.0.6: ERC 0, schematic / PCB parity 0, DRC 0 errors, all 3D models found.
- Autorouted 4-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 35 vias, about 0.71 m of track (the finisher joined a
  +1V1 and two +3V3 gaps, 15-24 mm); USB_DP / USB_DN 11.7 / 10.6 mm, RP_DP / RP_DM 5.5 / 5.4 mm, no vias.
  Remaining warnings: the receptacle's silkscreen crossing the board edge (expected).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware. The 2-layer copy (`HW_LAYERS=2`) is generated but the autorouter does not finish it.
- The regulator layout follows the guide's connections but not its copper shapes; Raspberry Pi says a layout other than
  theirs is "at your own risk": check the 1.1 V rail's ripple at first power-up.
- RP2350A (LCSC C42411118) and the AOTA-B201610S3R3-101-T inductor (C42411119) are new listings; the inductor was out
  of stock when the template was made (2026-10-13). Recheck both before ordering.

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. Firmware:
`embedded-firmware` (Pico SDK 2.x, `PICO_BOARD` set to a custom board header, or MicroPython / Arduino-Pico); hardware
details: `microcontrollers/references/rp2040-rp2350.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 84 vias in total, 48 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.69 m of track; 31 of 36 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 11.7 / 10.6 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
