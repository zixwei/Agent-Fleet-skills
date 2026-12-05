# STM32F072 template

STM32F072CBT6 (Cortex-M0, 48 MHz, 128 KB flash, LQFP-48) as a crystal-less USB full-speed device: USB-C (power and
data) with USBLC6-2SC6 ESD and B5819W reverse block, AP2112K 3.3 V LDO, BOOT0 and RESET keys, status LED, SWD on
Tag-Connect TC2030 pads, UART + I2C header pads (1×6, not assembled). 50 × 36 mm, 4 × M2.5, SMD on top for JLCPCB,
2 layers (4 with `HW_LAYERS=4`).

## Pin map (keep identical in the firmware)

| Pin | Net | Use |
|---|---|---|
| PA11 / PA12 (32 / 33) | USB_DN / USB_DP | USB device, internal D+ pull-up, HSI48 trimmed by the CRS |
| PA13 / PA14 | SWDIO / SWCLK | Tag-Connect J2 with NRST, 3V3, GND |
| BOOT0 | key SW1 to 3V3, 10 kΩ pull-down | system bootloader: USB DFU on J1, I2C1 on J3 (PB6 / PB7); its USARTs (USART1 PA9 / PA10, USART2 PA14 / PA15) are not brought out |
| NRST | key SW2, 100 nF | reset |
| PA5 | LED | D2 via 1 kΩ |
| PA2 / PA3 | USART2 TX / RX | header J3 (application UART, not a bootloader port) |
| PB6 / PB7 | I2C1 SCL / SDA | header J3, 4.7 kΩ pull-ups |

## Design notes

- No HSE crystal: the F072's HSI48 is trimmed from USB start-of-frame packets by the CRS (datasheet 3.21–3.22).
- Decoupling per AN4080: 100 nF per VDD pin plus 4.7 µF bulk; VDDA 10 nF + 1 µF; VDDIO2 (pin 36) tied to 3.3 V and
  decoupled; VBAT tied to 3.3 V (no backup cell).
- USB is drawn in `placement.py: copper()` and not left to the autorouter: receptacle fan-out, straight through the ESD
  array (flow-through), one 0.5 mm-pitch pair into PA11 / PA12 (`copperlib.usbc_esd` + `copperlib.pair_up`), no vias.
- Net classes stay at 0.3 mm or less for nets that end on the 0.5 mm-pitch LQFP pins.
- Boot source = BOOT0 pin + nBOOT1 option bit (datasheet DS9826 §3.3). Hold SW1 while pressing RESET or plugging in. A
  blank F072 does not start the bootloader on its own: ST's empty-flash check exists on the F04x, F070x6 and F09x only.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, netlist 0 differences, DRC 0 errors, schematic parity 0, all STEP models found.
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 23 vias, about 0.60 m of track (the finisher joined
  two +3V3 gaps, 8 and 9 mm); USB_DP / USB_DN 13.9 / 12.9 mm with no via (receptacle to pin). The 4-layer build
  (`HW_LAYERS=4`) also routes: 0 unconnected, KiCad 10 DRC 0 errors, 20 vias. Remaining warnings: the USB-C receptacle's silkscreen crosses the board edge (expected for a
  receptacle that overhangs the edge; fabs clip it).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- ROM USB DFU without a crystal: DS9826 (§3.3) lists USB DFU among the bootloader interfaces and specifies crystal-less
  USB from the HSI48 trimmed by the CRS (§3.21–3.22); AN3156 Rev 19 says some bootloaders use only the HSI for USB. The
  F07x bootloader clock settings are in AN2606 Rev 70 §19.1 Table 41 (p. 110), its version in Table 42 (p. 113): not read
  here (the fetched copy stopped at the table of contents). SWD on J2 always works.
- LCSC numbers were checked when the template was made; recheck stock and price before ordering (STM32 parts are
  JLCPCB extended parts).

Copy the folder, rename it, then edit `config.py`, `netlist.py`, `parts.json` (verify every LCSC number on its page) and
`placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`. Firmware:
`embedded-firmware` (STM32duino or STM32CubeMX + HAL); hardware details: `microcontrollers/references/stm32.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 47 vias in total, 32 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.61 m of track; 17 of 17 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 13.9 / 12.9 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
