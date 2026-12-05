# RP2040 template

Raspberry Pi RP2040 (dual Cortex-M0+, 133 MHz, 264 KB RAM, QFN-56 0.4 mm) after Raspberry Pi's "Hardware design with
RP2040" minimal design: W25Q128JVSIQ 16 MB QSPI flash with BOOTSEL on QSPI_SS (1 kΩ), 12 MHz ABM8-272-T3 crystal (15 pF
loads, 1 kΩ series on XOUT), 27 Ω USB series resistors, internal 1.1 V core regulator, USB-C with USBLC6-2SC6 ESD and
B5819W, AP2112K 3.3 V, BOOTSEL and RUN keys, LED on GPIO25, SWD on Tag-Connect TC2030 pads, 1×8 header pads (UART0,
I2C0, ADC). 50 × 41 mm, 4 × M2.5, SMD on top for JLCPCB (keys through-hole), 2 layers (4 with `HW_LAYERS=4`). The
0.4 mm QFN needs machine assembly.

## Pin map (QFN-56, pad 57 = GND)

| Pin | Signal | Net | Use |
|---|---|---|---|
| 46 / 47 | USB_DM / USB_DP | RP_DM / RP_DP | through R3 / R2 (27 Ω) to the ESD array and USB-C |
| 51–56 | QSPI | QSPI_* | W25Q128 flash U2; QSPI_SS also to SW1 (BOOTSEL) via R4 1 kΩ |
| 20 / 21 | XIN / XOUT | XIN / XOUT | 12 MHz crystal, 1 kΩ series on XOUT |
| 24 / 25 / 26 | SWCLK / SWD / RUN | SWD | Tag-Connect J2; RUN with 10 kΩ pull-up and key SW2 |
| 37 | GPIO25 | LED | D2 via 1 kΩ |
| 27 / 28 | GPIO16 / GPIO17 | UART0 TX / RX | header J3 (on the header side of U1; the Pico's default UART pins GPIO0 / 1 are on the far side) |
| 31 / 32 | GPIO20 / GPIO21 | I2C0 SDA / SCL | header J3 (no pull-ups fitted) |
| 38 / 39 | GPIO26 / GPIO27 | ADC0 / ADC1 | header J3 |
| 44 / 45 | VREG_VIN / VREG_VOUT | +3V3 / +1V1 | 1 µF each; VREG_VOUT feeds DVDD 23 / 50 |

Hold BOOTSEL while pressing RUN to get the UF2 USB drive (RPI-RP2).

## Design notes

- Keep the ABM8-272-T3 (ESR 50 Ω maximum) and the 1 kΩ XOUT resistor: the USB bootloader needs 12 MHz and Raspberry Pi's
  guide warns about overdriving cheaper crystals.
- USB is one column drawn in `placement.py: copper()`: receptacle fan-out, straight through the ESD array, into the
  27 Ω pair, then a 0.4 mm-pitch pair straight into pins 46 / 47 (`copperlib.usbc_esd` + `copperlib.pair_up`). The band
  between U1 and the resistors carries the bottom-row escapes: supply pins to C14 / C13 (left) and C11 / C8 / C10
  (right), QSPI to the flash, which sits right of U1 between the keys.
- +1V1 (VREG_VOUT 45 to DVDD 50 and 23) is drawn as a ring in the gap between the exposed pad and the pin ends, so the
  core supply never crosses the USB pair or the QSPI escape. The ring closes the exposed pad in on the top layer, so nine
  vias in the pad take it to ground (B.Cu pour, or the inner planes on 4 layers); ask the fab for plugged or tented vias
  if solder wicking worries you.
- Y1 is turned so XOUT reaches the crystal through R1 without crossing XIN.
- Net classes that end on RP2040 pins stay at 0.25 mm with 0.15 mm clearance (0.4 mm pitch). Passives round the QFN are
  0402, as on Raspberry Pi's own designs; 0805 parts there left the autorouter no room for the escapes.

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, netlist 0 differences, DRC 0 errors, schematic parity 0, all 3D models found (KiCad 10's library
  has a model for the 208 mil SOIC-8, `SOIC-8_5.3x5.3mm_P1.27mm`). The exposed-pad vias show as dangling-via warnings until
  routed.
- Autorouted 2-layer copy: KiCad 10 DRC 0 errors, 0 unconnected, 47 vias, about 0.88 m of track, Freerouting routed every
  net; USB with no via: receptacle to resistors 11.9 / 10.9 mm (D+ / D-), resistors to pins 4.6 / 4.8 mm. Remaining
  warnings: the receptacle's silkscreen crossing the board edge. The 4-layer build (`HW_LAYERS=4`) also routes with
  0 errors and 0 unconnected (47 vias).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- LCSC numbers were checked when the template was made; recheck stock and price before ordering.

Firmware: `embedded-firmware` (Pico SDK, Arduino-Pico, MicroPython / CircuitPython, Rust / embassy). Hardware details:
`microcontrollers/references/rp2040-rp2350.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (2 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 93 vias in total, 40 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.84 m of track; 36 of 38 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 11.9 / 10.9 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
