# ESP32-S3 Ethernet / LoRa gateway template

A 100 × 62 mm, 4-layer gateway for a 12 V system: ESP32-S3-WROOM-1-N8, wired 10/100 Ethernet (WIZnet W5500 with an RJ45
jack with magnetics), a LoRa radio on a U.FL socket and a microSD socket. One board serves every LoRa region: fit the
Ai-Thinker Ra-01SH (SX1262) for 868 / 915 MHz or the Ra-01S for 433 MHz on the same footprint (`HW_LORA_BAND` or
`LORA_BAND` in config.py picks the BOM line and the silkscreen). For long range where the rules allow 1 W (US and
Australia 915 MHz), `HW_LORA_VARIANT=SH-P` fits the +29 dBm Ra-01SH-P on its own footprint instead. It is the worked
example of the `EthernetW5500`, `LoRaRa01S` and `MicroSD` blocks (`kicad-generator/references/circuit-blocks-data-radio.md`
sections 19–21).

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| 12 V input | J1 KF301-5.0-2P, F1 2 A PTC (1812), `ReversePmos` block (AO3401A, BZT52C10, SMAJ15A) | 9–15 V systems only (30 V P-FET) |
| 3.3 V | `Buck` block (LMR51430XDDCR, 5.6 µH, 100 k / 22 k = 3.33 V) | the whole board; well under 1 A |
| USB-C | `UsbCPower` block with data (5.1 k Rd, SMAJ5.0A, USBLC6-2SC6) | data only: connect 12 V to run or flash |
| MCU | U1 ESP32-S3-WROOM-1-N8, EN 10 k / 1 µF, IO0 pull-up, RESET / BOOT keys, status LED, J2 I/O pads (I2C with 4.7 kΩ pull-ups R4 / R5, UART0, 3.3 V) | antenna end on the top edge |
| Ethernet | `EthernetW5500` block with `pullups=False` (W5500, Cetus J1B1211CCD MagJack, WIZnet termination network, 25 MHz crystal, chassis capacitor 1 nF 2 kV; SCSn / RSTn use the chip's own pull-ups) | jack mouth on the right edge; **the jack is not stocked by LCSC: buy it elsewhere and fit it by hand** (it is listed so in the BOM and assembly guide) |
| LoRa | `LoRaRa01S` block (Ra-01SH or Ra-01S, 10 µF + 100 nF, NSS pull-up, π-network places, U.FL) | TXEN / RXEN on GPIOs; DIO2 link not fitted. With `variant='SH-P'`: Ra-01SH-P, 2 × 22 µF, ground pad with four vias, RF_EN on IO41, IO42 free |
| microSD | `MicroSD` block (Hirose DM3AT push-push with card detect, six 10 k pull-ups) | card slot on the bottom edge; all six lines on GPIOs (SPI or SDMMC 1 / 4-bit) |

GPIO map: netlist.py header (keep firmware config.h identical). SPI2 runs on its IO_MUX pins (IO11 MOSI, IO12 SCK,
IO13 MISO) for the W5500 (CS IO10) and the radio (NSS IO14); the card has its own pins because some cards do not release
MISO and a card must be initialised before other devices on a shared bus (`interfaces-and-protocols/references/spi-i2c-1wire-i2s.md`).

## Design notes

- Power: J1 → F1 → reverse P-FET → +12V → 3.3 V buck → everything. ESP32-S3 Wi-Fi peaks, the W5500 and the radio in
  transmit (up to 140 mA, Ai-Thinker) stay well inside the buck's 3 A.
- Ethernet: no auto-MDIX in the W5500, so use straight cables to switches. Hold RSTn low for at least 500 µs and allow
  1 ms for the PLL. The four MDI pairs carry the `ETH_MDI` class (0.25 mm, about 100 Ω differential with a 0.2 mm gap on
  JLC04161H-7628); Freerouting routes them as single tracks, so redraw them as coupled pairs in KiCad, or in
  `placement.copper()`, for a product. Chassis copper (jack shield and pin 8) stays apart from GND and joins it only
  through the 1 nF / 2 kV capacitor.
- LoRa: cap the transmit power to the region in firmware (EU 868 MHz mostly 25 mW e.r.p. with duty-cycle limits, one
  500 mW sub-band; 433 MHz 10 mW e.r.p.; US 915 MHz under FCC 15.247). Never transmit without an antenna. The RF line
  from pin 1 through the 0 Ω to the U.FL is drawn as a straight 0.37 mm `RF` track over In1 GND.
- microSD: the socket's shell pads keep 0.3 mm from the board edge, so the socket front sits 0.5 mm inside it; by
  KiCad's fab outline a latched card sticks out about 5 mm.
- IO35–IO37 are free only on the N8 module; IO39–IO42 are the JTAG pins (LoRa RXEN / TXEN use IO41 / IO42), so debug
  over the native USB.

## Checked (October 2026)

Built with `build.sh` (4 layers, Freerouting 2.4.1):

- Schematic: 88 parts, 325 pins, 69 nets; KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 92 footprints, In1 / In2 GND, no part nudged by the placer; KiCad 10 DRC 0 errors (7
  silk-to-edge warnings, and 6 unconnected-via warnings before routing for the vias drawn in `copper()`), footprint /
  schematic parity 0, all 24 3D models found (RJ45, microSD socket and Ra-01 bodies come from `models3d.py`).
- Autorouted in one pass (about 5 minutes): 0 unconnected, KiCad 10 DRC 0 errors (7 silk-to-edge warnings), 104 vias
  in total, about 2.3 m of track. The block copper does the hard part: the W5500's ground pins meet under the chip, its
  supply pins and the TX pair leave as drawn tracks, the LED lines run on B.Cu round the chip, and the LoRa RF path
  (4.1 + 4.6 mm) is drawn straight. W5500 TX / RX lines 3.7–9.5 mm (ETH_RXP with 2 vias, the others none), jack-side
  lines 8.5–15.0 mm with at most one via. USB D+ / D− are drawn as a pair from the receptacle through the ESD array
  (`copperlib.usbc_esd` + `pair_up`): 32.0 / 28.5 mm, no vias.
- Every part except the RJ45 jack has a checked LCSC number; the BOM has 45 lines (82 parts) and the jack is listed
  under "bought elsewhere, fitted by hand".
- Ra-01SH-P variant (`HW_LORA_VARIANT=SH-P HW_LORA_BAND=915`): 88 parts, KiCad netlist identical, ERC 0, one part
  nudged by the placer (C48, 0.6 mm); routed in one pass: 0 unconnected, KiCad 10 DRC 0 errors (7 silk-to-edge warnings),
  110 vias in total, about 2.3 m of track, RF path 4.5 + 4.6 mm, USB D+ / D− 29.7 / 28.5 mm without vias. The 433 MHz build (`HW_LORA_BAND=433`, rebuilt with the
  current generator) routes completely too: 0 unconnected, KiCad 10 DRC 0 errors, 104 vias, about 2.3 m of track, RF path
  4.1 + 4.6 mm, USB D+ / D− 32.0 / 28.5 mm without vias. The microSD footprint was checked against Hirose's recommended pattern (circuit-blocks-data-radio.md section 20).
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- Ra-01SH / Ra-01S land pattern: KiCad's `Ai-Thinker-Ra-01-LoRa` has the pad positions of Ai-Thinker's SMD-16 package
  drawing (read in the Ra-01SH-P specification) with larger pads; the Ra-01SH / Ra-01S drawings themselves and their
  TXEN / RXEN truth table were not read. Print the footprint 1:1 and lay a module on it.
- W5500 crystal capacitors: 27 pF from the load-capacitance arithmetic, where WIZnet's schematic shows 18 pF; check the
  frequency on the first board.
- Jacks other than the Cetus J1B1211CCD: the circuit is for separate TX / RX centre taps. MagJacks with tied centre taps
  need WIZnet's connected-CT variant (circuit-blocks-data-radio.md section 19).

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(4 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (7 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 240 vias in total, 126 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 2.38 m of track; 49 of 54 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 29.7 / 28.5 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
