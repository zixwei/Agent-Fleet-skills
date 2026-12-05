# nRF52840 template

Ebyte E73-2G4M08S1C (nRF52840, Bluetooth LE 5, Thread / Zigbee / Matter radio, USB device, ceramic antenna) in
normal-voltage mode: USB-C to the module's own USB (VBUS feeds the nRF52840 USB regulator) with USBLC6-2SC6 ESD, B5819W
and AP2112K 3.3 V on VDD and VDDH, reset key on P0.18, LED on P0.15, SWD on Tag-Connect TC2030 pads, 1×8 header pads
(UART, I2C, two analog inputs). 40 × 36 mm, 4 × M2.5, antenna end on the top edge, SMD on top for JLCPCB, 2 layers.

## Pin map (module pads: Ebyte E73-2G4M08S1C user manual v1.9, pin table and size drawing)

| Pad | Signal | Net | Use |
|---|---|---|---|
| 19 / 23 | VDD / VDDH (VDH) | +3V3 | normal-voltage mode: both from the 3.3 V LDO |
| 25 | DCCH (DCH) | — | unconnected: REG0's DC/DC output, unused in normal-voltage mode |
| 27 | VBUS (VBS) | VBUS | 5 V into the USB regulator, 4.7 µF (C4); USB needs VBUS and VDD both present |
| 29 / 31 | D- / D+ | USB_DN / USB_DP | native USB |
| 37 / 39 | SWDIO / SWDCLK | SWD | Tag-Connect J2 with nRESET, 3V3, GND |
| 26 | P0.18 / RESET | NRESET | key SW1; acts as reset once UICR.PSELRESET is programmed |
| 28 | P0.15 | LED | D2 via 1 kΩ |
| 14 / 16 | P0.06 / P0.08 | UART_TX / UART_RX | header J3 (any GPIO can carry any peripheral via PSEL) |
| 12 / 22 | P0.26 / P0.07 | I2C_SDA / I2C_SCL | header J3, 4.7 kΩ pull-ups (P0.27 is not brought out on the E73) |
| 7 / 3 | P0.02 / P0.03 | AIN0 / AIN1 | header J3 |
| 5, 21, 24 | GND | GND | |

## Design notes

- The footprint `Ebyte_E73-2G4M08S1C` (generator `custom_fp.py`) is drawn from the manual's size drawing (bottom view,
  mirrored to the top view): castellated pads 1.00 × 0.80 mm at 1.27 mm pitch on three sides, inner pads 0.80 × 0.80 mm
  (12–24 in a row 2.1 mm below the top edge, 28–42 in a column 2.1 mm from the left edge). On the board the castellated
  pads run 1.0 mm inside and 0.5 mm outside the module edge for a visible fillet (common practice). The module sits
  turned 180° so its antenna end lies on the top edge; the footprint's keep-out covers the last 3.1 mm of the module on
  every layer. KiCad's library has no model for it; `models3d.py` generates one.
- The manual lists the 32 MHz crystal on the module; the 32.768 kHz crystal pins (XL1 / XL2 = P0.00 / P0.01, pads 11 /
  13) are brought out and nothing is fitted there, so firmware must use the internal RC (Zephyr
  `CONFIG_CLOCK_CONTROL_NRF_K32SRC_RC=y`, Adafruit core `USE_LFRC`). Add a crystal with load capacitors for the lowest
  sleep current.
- Keep the DC/DC regulators disabled in firmware: the manual does not say whether the REG1 inductor is on the module
  (see Not verified).
- P0.09 / P0.10 are NFC pins until UICR.NFCPINS is changed; they are left free.
- Ebyte's layout rules: no traces under the module on the layer below except well away from the RF part, ground copper
  under the module, the antenna exposed and away from metal (manual section 5.1).

## Checked (October 2026)

- Generator: check_sch 0 errors, check_pcb 0 link / pad-net errors, no placement nudges.
- KiCad 10.0.6: ERC 0, netlist 0 differences (20 parts, 113 pins), DRC 0 errors (4 silk-to-edge warnings), schematic
  parity 0, all 10 3D models found.
- Layout: the USB-C receptacle on the bottom edge below the module's D− / D+ pads with the ESD array just above it,
  the supply capacitors in a row under the module and the LDO below them, the reset key, SWD pads and the 1×8 header
  on the left.
  `placement.copper()` draws the USB pair from the receptacle through the ESD array up into pads 29 / 31 and ties the
  receptacle's VBUS pads.
- Autorouted 2-layer copy (under a minute): 0 unconnected, KiCad 10 DRC 0 errors (4 silk-to-edge warnings), 22 vias in
  total, about 0.62 m of track; USB D+ / D− 22.7 / 21.0 mm without vias.
- 4 layers (`HW_LAYERS=4`): the same checks pass; autorouted copy 0 unconnected, DRC 0 errors, 25 vias in total, about
  0.56 m of track, the same USB pair.
- `preview_routed.png`: KiCad 10 render of the autorouted 2-layer copy.

## Not verified

- Not built or tested on hardware. Print the footprint 1:1 and lay a module on it before ordering.
- The manual has no reference schematic: whether the REG1 DC/DC inductor and the DEC capacitors are on the module, and
  any recommended capacitor values at VDD / VDDH, are not stated. VDD tied to VDDH, DCCH unconnected, VBUS plus VDD for
  USB and 4.7 µF on VBUS follow the nRF52840 Product Specification (reference circuitry config 3).
- Ebyte lists FCC / CE / TELEC certificates for the E73 family; check the IDs before relying on them.

## Availability (LCSC product pages, October 2026)

| Module | LCSC | Stock | Fit |
|---|---|---|---|
| Ebyte E73-2G4M08S1C (this template) | C356849 | 255 (11 Oct) | as drawn |
| Ebyte E73-2G4M08S1CX (antenna connector) | C2764963 | 1,102 (10 Oct) | same pads; external antenna |
| Raytac MDBT50Q-1MV2 (the template's earlier module) | C5118826 | out of stock (10 Oct) | KiCad footprint `RF_Module:Raytac_MDBT50Q`; different pinout (VDD 28, VDDH 30, VBUS 32, D- / D+ 34 / 35) |

Recheck stock before ordering. Firmware: `embedded-firmware` (nRF Connect SDK / Zephyr, or the Adafruit nRF52 Arduino
core with a UF2 bootloader flashed over SWD).

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (4 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 42 vias in total, 20 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.62 m of track; 30 of 37 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 22.7 / 21.0 mm, vias 0 / 0 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
