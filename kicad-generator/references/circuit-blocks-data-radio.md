# Circuit blocks: data and radio

The circuit blocks for the MAX-M10S GNSS receiver, the SPI flash, the CLRC663 NFC reader, W5500 Ethernet, the microSD socket and the Ra-01S / Ra-01SH / Ra-01SH-P LoRa modules. How a project creates, wires and places a block, the quick rules and the index of all blocks: `kicad-generator/references/circuit-blocks.md`. Sections keep their numbers from that index. Code: `kicad-generator/generator/blocks/`; part numbers: `kicad-generator/generator/blocks/parts_catalog.json`.

## 16. GnssMaxM10

GNSS receiver: u-blox MAX-M10S-00B (data sheet UBX-20035208 R08), LCC-18, 10.1 × 9.7 × 2.5 mm, LCSC C4153167 (JLCPCB extended, MSL 4), with a U.FL for a passive antenna.

| Role | Part | Notes |
|---|---|---|
| U | MAX-M10S-00B on KiCad's `RF_GPS:ublox_MAX` | VCC 1.76–3.6 V; V_IO tied to VCC (VIO_SEL open = 3.3 V I/O) |
| J | Hirose U.FL-R-SMT-1(10), LCSC C88373 | 9 mm right of the module centre, on the RF_IN line |
| C1, C2 | 100 nF + 10 µF at VCC | common practice (the manual's supply section was not readable) |

- Pins: 1 GND, 2 TXD, 3 RXD, 4 TIMEPULSE (1 PPS), 5 EXTINT, 6 V_BCKP, 7 V_IO, 8 VCC, 9 RESET_N, 10 GND, 11 RF_IN, 12 GND, 13 LNA_EN, 14 VCC_RF, 15 VIO_SEL, 16 SDA, 17 SCL, 18 SAFEBOOT_N. RESET_N, EXTINT, SAFEBOOT_N open; V_BCKP open without a backup supply (integration manual Table 1) or `vbckp=` a backup net (1.65–3.6 V).
- UART 9600 baud 8N1 at power-up (UBX and NMEA); I2C address 0x42 when `sda=` / `scl=` are given. Supply: inrush up to 100 mA, tracking 7.5–10 mA at 3.0 V.
- RF_IN is DC blocked inside and the module has its own LNA and SAW filter: a passive antenna goes straight on the U.FL. Route RF_IN as a 50 Ω line over unbroken ground: `block.net_classes` names the `RF` net; size it with `engineering-calculators/scripts/impedance_calc.py` (0.37 mm on JLC04161H-7628: 50.2 Ω as microstrip, 50.4 Ω with a 0.3 mm gap to the pour). Active antennas need the bias network of the integration manual (not in this block).
- KiCad's `ublox_MAX` was drawn for MAX-6/7/8; pitch (1.1 mm) and corner pads agree with the M10S data sheet, but compare it with the M10S integration manual's land pattern before ordering. Keep the module away from the Wi-Fi antenna.

## 17. SpiFlash

SPI NOR flash, SOIC-8 208 mil: W25Q128JVSIQ (Winbond, 128 Mbit), LCSC C113767, on `Package_SO:SOIC-8_5.3x5.3mm_P1.27mm` (KiCad 10; older KiCad libraries named it SOIC-8_5.23x5.23mm_P1.27mm).

| Role | Part | Notes |
|---|---|---|
| U | W25Q128JVSIQ | 1 /CS, 2 DO (IO1), 3 /WP (IO2), 4 GND, 5 DI (IO0), 6 CLK, 7 /HOLD (IO3), 8 VCC |
| C | 100 nF at VCC | |
| RWP, RHOLD | 10 kΩ pull-ups (single / dual SPI); left out with `quad=True` | the MCU drives IO2 / IO3 in quad mode: pass `io2=` and `io3=` |
| RCS | 10 kΩ /CS pull-up, not fitted unless `cs_pullup=True` | some flash parts need /CS high during power-up |

- Pinout and wiring from Raspberry Pi's "Hardware design with RP2040" (figure 11): Winbond, GigaDevice, ISSI and Macronix data sheets all refused automated reads, so QE defaults and timings are not checked here. Alternatives on the same footprint: GD25Q128ESIGR (C2928891), IS25LP128F-JBLE-TR (C2063014).
- KiCad's 3D library has no model for this footprint; `models3d.py` shows the 5.275 mm SOIC-8 body.

## 18. NfcReader

13.56 MHz reader front end: NXP CLRC663 plus (CLRC66303HN, data sheet Rev. 5.4), HVQFN32, LCSC C961490, on SPI, with the plugin's printed loop antenna. Reads ISO 14443 A/B (MIFARE, NTAG, DESFire), FeliCa and ISO 15693. Background and reader choice: `peripherals/references/rfid-and-nfc.md`; antenna maths: `peripherals/scripts/rfid_antenna.py`.

| Role | Part | Notes |
|---|---|---|
| U | CLRC663 plus | SPI chosen by IFSEL0 = GND, IFSEL1 = VDD (table 16): IF0 MOSI, IF1 SCK, IF2 MISO, IF3 CS; IRQ out, PDOWN in |
| CVDD, CPVDD | 100 nF at VDD and PVDD | VDD = PVDD = `vcc` (3.3 V) |
| CDVDD, CAVDD | 470 nF 0603 at DVDD and AVDD | internal regulator outputs (220 nF minimum) |
| CTV1–3 | 100 nF + 1 µF + 10 µF at TVDD | `tvdd` 3.3–5 V: 5 V gives the strongest field; the reader draws up to 350 mA from it |
| CVMID | 100 nF at VMID | RX reference |
| Y, CX1, CX2 | 27.12 MHz CL 10 pF (YXC X32252712MMB4SI, C29975), 2 × 12 pF C0G | 12 pF = 2 × (10 − 4 pF stray), computed |
| RPD, RCS | 10 k pull-ups on PDOWN and CS | PDOWN high = hard power-down: the reader stays off until the MCU drives PDOWN low |
| L0, C0 (per leg) | 470 nH (TDK NLV32T-R47J-PF, C89029) + 120 pF C0G 1 % | EMC low-pass at 21.2 MHz (computed; AN11019 range 14.5–22 MHz) |
| C1, C1T, C2, C2T (per leg) | series capacitor 39 pF ∥ 6.8 pF (45.8 pF), 150 pF shunt + a not-fitted trim place | matching to about 25 Ω for the estimated loop |
| RQ (per leg) | 2.2 Ω | sets the antenna Q to about 20 (ISO 14443 bit rates up to 848 kbit/s) |
| R1, C3, R2 (per leg) | 11 k + 1 nF from the leg to RXN / RXP, 1 k from the RX pin to VMID | about 1.5 Vpp at the RX pins (computed) |
| ANT | printed loop, 45 × 40 mm, 4 turns (custom footprint `NFC_Loop_45x40mm_4T`, nothing to buy) | about 1.3 µH estimated; `antenna=False` leaves it out for an external antenna |

- The matching values are first-pass values for an estimated loop. Before relying on the read range: measure the loop's L and R (VNA or LCR meter, reader unpowered), recompute C1 / C2 with `rfid_antenna.py`, retune with the trim places, then set R1 for about 1.5 Vpp at RXP / RXN and check the TVDD current with a card on the antenna.
- `copper()` adds 2 × 2 vias in the exposed pad, a keep-out inside the loop on every layer (no tracks, vias or pour), no pour under the turns on any layer and a 3 mm no-pour band round the loop, so ground copper (inner planes included) does not load it. Keep metal (screws, batteries, displays) at least a loop radius away, or retune with it in place.
- Firmware: NXP NFC Reader Library (CLRC663 plus supported) or a small register-level driver; SPI mode 0, up to 10 Mbit/s, MSB first. Low-power card detection (AN11783) needs the LPCD registers, not extra parts.
- `copper()` also draws the escapes the autorouter kept missing: TVSS (pin 16, at the corner next to TX2) down to a GND via, PDOWN (pin 21) out past the unused pins 22–24 to a via, TVDD (18) under the crystal to the first TVDD capacitor, XTAL1 / XTAL2 into the crystal (turned 90°), IFSEL0 into the exposed pad and IFSEL1 / PVDD to the PVDD capacitor. It asserts that the crystal and the PVDD capacitor kept their block positions; move the block, not those parts. Keep the top-side SPI pins (28–32) clear of parts so the bus can leave the chip straight up, and assign the MCU pins in the order MOSI, SCK, MISO, CS, IRQ along the side facing the reader (`templates/esp32-c3-rfid`).
- The loop's turns are footprint copper, which the autorouter cannot see: `copper()` puts a track / via keep-out over them on F.Cu and draws the coil's B.Cu crossover as a track.

## 19. EthernetW5500

10/100 Ethernet over SPI: WIZnet W5500 (data sheet v1.1.0), LQFP-48, LCSC C32843, with the termination network of WIZnet's reference schematic W5500-Ref-RJ45WithMag (Rev C, 2015) for a jack with magnetics whose TX and RX centre taps are separate pins.

| Role | Part | Notes |
|---|---|---|
| U | W5500 | 1 TXN, 2 TXP, 5 RXN, 6 RXP, 10 EXRES1, 20 TOCAP, 22 1V2O, 25 LINKLED, 27 ACTLED, 28 VDD, 30 XI, 31 XO, 32 SCSn, 33 SCLK, 34 MISO, 35 MOSI, 36 INTn, 37 RSTn; AVDD 4 / 8 / 11 / 15 / 17 / 21, AGND 3 / 9 / 14 / 16 / 19 / 48, GND 29; RSVD 23 to GND; VBG, PMODE, NC, DNC and RSVD 38–42 open (PMODE open = all modes with auto-negotiation) |
| J | Cetus J1B1211CCD RJ45 with 1CT:1CT magnetics and two LEDs | the jack WIZnet uses on its own boards; KiCad footprint pin positions checked against the Cetus drawing (still print it 1:1 against a real jack). **Not stocked by LCSC**: listed as bought elsewhere and fitted by hand (`"mt": "h"`) |
| FB, CBA, CA0–5 | 120 Ω bead (Murata BLM18PG121SN1D) to 3V3A, 10 µF + one 100 nF per AVDD pin | analog rail |
| CVD, CBD | 100 nF + 10 µF at VDD | |
| RDTN / RDTP / RDRN / RDRP | 0 Ω in each MDI line | WIZnet's place for 33 Ω EMI resistors |
| RTN, RTP, RTCT, CTCT | 49.9 Ω 1 % from each TX line to 3V3A; TX centre tap from 3V3A through 10 Ω with 22 nF | |
| CRN, CRP, RRN, RRP, CRCT | 6.8 nF in series in each RX line, 2 × 49.9 Ω from the chip side to the RX centre tap, 10 nF there | |
| REX, CTO, C12 | EXRES1 12.4 k 1 %, TOCAP 4.7 µF, 1V2O 10 nF | TOCAP trace short (data sheet) |
| Y, CX1, CX2, RXB, RXO | 25 MHz CL 18 pF (YXC X322525MRB4SI, C70593), 2 × 27 pF C0G, 1 M across XI / XO, 0 Ω in XO | 27 pF = 2 × (18 − 4.5 pF stray), computed; WIZnet's schematic shows 18 pF |
| RLA, RLL | 330 Ω from the jack's green / yellow LED cathodes to ACTLED / LINKLED | anodes on 3.3 V; about 3.9 mA at Vf 2.0 V (computed) |
| CCH | 1 nF 2 kV 1206 from chassis (shield, jack pin 8) to GND | the only link between chassis and logic ground |
| RCS, RRS | 10 k pull-ups on SCSn and RSTn (`pullups=False` leaves them out) | common practice; the chip has internal pull-ups |

- SPI mode 0 or 3; 33.3 MHz is the guaranteed clock (80 MHz is WIZnet's design figure). Variable-length data mode needs SCSn to frame every transaction, which is what lets the W5500 share a bus. Reset: RSTn low for at least 500 µs, then wait up to 1 ms for the PLL before the first access.
- No auto-MDIX: use straight cables to switches and routers.
- Route the four MDI pairs (TXP / TXN to the jack, RXP / RXN) as 100 Ω differential pairs over unbroken ground, short: the chip's pin order and the jack's (TD+ above TD−) differ, so each pair crosses itself once; keep that crossing's two vias side by side. `block.net_classes` names them `ETH_MDI`; 0.25 mm tracks with a 0.2 mm gap give about 100 Ω on JLC04161H-7628 (`impedance_calc.py diff-microstrip`). The autorouter does not couple pairs, so draw them by hand or in `placement.copper()` for a product.
- Keep chassis copper (jack shield pads, pin 8) at least 2 mm (WIZnet: 80 mil) from logic ground and join them only through CCH; WIZnet also recommends a TVS for external ESD (not fitted).
- Jacks whose TX and RX centre taps are tied inside (one TCT_RCT pin, many cheap MagJacks) need WIZnet's connected-CT variant: the TX centre tap from 3V3A through 10 Ω with 100 nF, the RX 49.9 Ω pair joined at a separate node with its own capacitor. Copy the block into the project for that. HanRun HR911105A (C12074) is the usual LCSC jack, but its centre-tap arrangement and LED pins could not be read from HanRun's drawing, so it is not the default.
- `copper()` joins the eight ground pins under the chip body (a stub from each pad inwards to a GND track ring with four vias to the planes; the LQFP has no exposed pad, and ground pins between the MDI pins otherwise have no room for a via), and draws the TX pair from pins 1 / 2 to the damping resistors, VDD (28) to its capacitors, AVDD (21) to the capacitor below it, and ACTLED / LINKLED (27 / 25) through a via each and round the chip on B.Cu to RLA / RLL (the autorouter left one of them open when the LED resistors sat beyond the termination columns). The termination parts are turned so each one's chip-side pad faces the chip.
- Local frame: chip at the origin, jack to the left with its mouth towards −x; place the block at a board edge (`rot=180` puts the jack on the right edge, as in `templates/esp32-s3-gateway`).

## 20. MicroSD

microSD socket wired for SPI and ready for SD-bus mode: Hirose DM3AT-SF-PEJM5 push-push socket with card detect, LCSC C114218, on KiCad's `Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5`.

| Role | Part | Notes |
|---|---|---|
| J | DM3AT-SF-PEJM5 | contacts 1 DAT2, 2 CD/DAT3, 3 CMD, 4 VDD, 5 CLK, 6 VSS, 7 DAT0, 8 DAT1 (Hirose); pads 9 / 10 card-detect switch (normally open, closed with a card), SH shell (four SH pads in KiCad 10's footprint) |
| RCMD, RD0–RD3 | 10 k pull-ups to `vcc` on CMD and DAT0–DAT3 | Espressif: needed in SPI, 1-bit and 4-bit mode; internal pull-ups are not enough; DAT3 must be pulled up even when the host does not use it |
| RCLK | 10 k on CLK, not fitted | ESP-IDF's example lists it, the pull-up requirements page does not |
| RCD | 10 k pull-up on the detect line | the block wires pad 10 to GND and pad 9 to `cd`: low = card in |
| C1, C2 | 100 nF + 10 µF at VDD | common practice |

- SPI mode: CLK = SCK, CMD = MOSI, DAT0 = MISO, CD/DAT3 = CS. Wire `d1` / `d2` to GPIOs as well to keep the SD-bus 4-bit mode open (ESP32-S3 routes SDMMC to any pins; 20 MHz default, 40 MHz high speed).
- Some cards do not release MISO when deselected, and a card must be initialised before other devices on a shared SPI bus are used (Espressif). Give the socket its own pins or bus when you can (`interfaces-and-protocols/references/spi-i2c-1wire-i2s.md`).
- Classic ESP32 only: SDMMC slot 1 has fixed pins, and its DAT0 (GPIO2) and DAT2 (GPIO12) are strapping pins; read `peripherals/references/storage-audio-and-timekeeping.md` before using it.
- Espressif's ESP32-S3 checklist asks for series-resistor places on SD-bus lines; the block leaves them out. Add 0 Ω places near the host when the lines run long.
- The footprint carries Hirose's no-trace areas as keep-outs. Place the socket with its card entry (+y) at a board edge, with the shell pads 0.3 mm inside it (the body front then sits 0.5 mm in).
- Checked against Hirose's DM3 catalog drawing (DM3AT recommended PCB mounting pattern, read 2026-10-12 from the copy saved by the user): every KiCad pad lies on Hirose's pattern within 0.01 mm (contacts 0.7 × 1.2 mm at 1.1 mm pitch; pad 9 = card-detect switch terminal B at the end of the contact row, pad 10 = terminal A on the left side, 9.9 mm below the contact pads' lower edge; shell pads at 3.7, 14.05 and 14.5 mm). The switch is a normally open contact between A and B, closed with a card inserted, and isolated from the shell, so the block's DET_A to GND and DET_B to the pulled-up detect line is correct. Hirose's "no conductive traces" areas under the socket are in KiCad's footprint as keep-outs.

## 21. LoRaRa01S

LoRa radio on SPI: Ai-Thinker Ra-01SH (Semtech SX1262, 803–930 MHz, LCSC C2764087) for `band='868'` or `'915'`, Ra-01S (SX1268 per LCSC, 410–525 MHz, C724871) for `band='433'`. Both share one 16-pin footprint and pin table, so one board serves every region by fitting the right module. KiCad footprint `RF_Module:Ai-Thinker-Ra-01-LoRa`. `variant='SH-P'` fits the Ra-01SH-P instead (SX1262 plus a power-amplifier front end, +29 dBm, 868 / 915 MHz only, LCSC C42420049) on its own footprint; see the end of this section.

| Role | Part | Notes |
|---|---|---|
| U | Ra-01SH or Ra-01S | 1 ANT, 2 / 9 / 16 GND, 3 3.3V, 4 RESET, 5 TXEN, 6 DIO1, 7 DIO2, 8 DIO3, 10 BUSY, 11 RXEN, 12 SCK, 13 MISO, 14 MOSI, 15 NSS; 2.7–3.6 V, up to 140 mA in use (Ai-Thinker asks for a supply that gives more than 200 mA peaks), +22 dBm |
| C1, C2 | 100 nF + 10 µF at pin 3 | common practice (Ai-Thinker's values are only in a picture) |
| RN | 10 k pull-up on NSS | keeps the radio deselected while the MCU boots |
| RS, CS1, CS2 | 0 Ω series with two not-fitted shunt places | the π network Ai-Thinker asks to reserve at the antenna pin |
| J | Hirose U.FL-R-SMT-1(10), C88373 | antenna for the fitted band |
| RL | 0 Ω DIO2–TXEN, not fitted | for firmware that drives the RF switch with SX126x's DIO2; leave the MCU's TXEN pin an input then |

- Driver flow (SX126x): poll BUSY low before every SPI command (mode 0, up to 10 MHz); DIO1 is the interrupt line; drive RESET low for about 20 ms and release it (internal pull-up; never drive it high). TXEN / RXEN select the module's RF switch: drive them from GPIOs as Ai-Thinker's driver does (TXEN high to transmit and RXEN high to receive is the usual pattern; Ai-Thinker's truth table could not be read, so check it in their driver), or fit RL and use DIO2 mode. RadioLib and LoRaMac-node support both chips with the same build; only the frequency plan changes.
- `copper()` draws pin 1 → RS → U.FL and the two shunt places as straight 0.37 mm tracks: a 50 Ω line over unbroken ground on JLC04161H-7628 with 0.3 mm to the pour (`block.net_classes` names `LORA_ANT` / `LORA_RF` as `RF`). Size it with `impedance_calc.py` for other stack-ups. Stitch pins 2, 9 and 16 to ground with vias at the pads.
- Transmit power is the firmware's job and depends on the region: EU 868 MHz sub-bands mostly 25 mW e.r.p. (one 500 mW sub-band) and 433 MHz 10 mW e.r.p. under ETSI EN 300 220-2 with duty-cycle limits; US 915 MHz under 47 CFR 15.247. Region rules and airtime: `iot-systems/references/lpwan-and-cellular.md`.
- Never transmit without an antenna on the socket.
- Land pattern: Ai-Thinker's recommended PCB package for the same SMD-16 17 × 16 mm module family (Ra-01SH-P Specification V1.0.0, section 6.2) puts the pads at 2.0 mm pitch, pad 1 centre 1.5 mm below the top edge, the rows on the body edges, and makes them 1.6 × 1.0 mm, 0.6 mm outside and 1.0 mm inside the edge. KiCad's footprint has the same pad positions (within 0.2 mm) with larger 2.0 × 1.5 mm pads, which cover Ai-Thinker's. The Ra-01SH / Ra-01S drawings themselves were not read; print the footprint 1:1 and lay a module on it before ordering. The Ra-01SH spec also lists 410–525 MHz in one table, against its 803–930 MHz headline; LCSC and the product page say 803–930 MHz.
- TXEN / RXEN truth table of the Ra-01SH / Ra-01S: still not read (the Ra-01SH-P spec has no TXEN / RXEN).

### Ra-01SH-P (`variant='SH-P'`)

Ai-Thinker Ra-01SH-P (Specification V1.0.0): SX1262 with a PA / LNA front end inside, 803–930 MHz, +29 dBm at 750 mA with the PA on 3.3 V (default module BOM; +31 dBm at 1 A only with a 5 V-PA BOM from Ai-Thinker), supply 3.0–3.6 V with more than 1 A peak and 30 % margin, ripple under 100 mV. Same pad positions as the Ra-01SH, different pins:

| Pin | Ra-01SH / Ra-01S | Ra-01SH-P | Block wiring (`SH-P`) |
|---|---|---|---|
| 5 | TXEN | VCCPA (PA supply, open on the default BOM) | not connected |
| 7 | DIO2 | DIO2, drives the front end's TX / RX switch inside the module | not connected: firmware sets `SetDio2AsRfSwitchCtrl(true)` |
| 11 | RXEN | RF_EN, front-end enable, 10 k pull-up inside (high = working, low = off) | to a GPIO (`rf_en`) |
| 17 | (none) | ground pad, needed for heat | GND, four 0.3 mm vias drawn in `copper()` |

- Footprint `Ai-Thinker_Ra-01SH-P` (generator/custom_fp.py), drawn from Ai-Thinker's recommended package: pads 1.6 × 1.0 mm, pad 1 (ANT) 2.26 × 1.27 mm, ground pad 1.8 × 1.8 mm centred 11.03 mm from the left edge and 13.79 mm above the bottom edge (top view). LCSC's symbol and footprint for C42420049 show the same pad arrangement.
- Supply: two 22 µF 1206 plus 100 nF at pin 3 instead of 10 µF; the supply itself must give more than 1 A (the gateway's 3 A buck does).
- Firmware: keep the SX1262's own output at 0 to +3 dBm: the front end's input must stay below +15 dBm or it burns (Ai-Thinker). Drive RF_EN low to cut the front end's current in sleep (its pull-up then draws a little current).
- Regions: the front end's gain means the module cannot go down to the 25 mW e.r.p. of most EU 868 MHz sub-bands. Use it under 47 CFR 15.247 in the US 902–928 MHz band (1 W conducted, antenna gain up to 6 dBi), in Australia's 915–928 MHz band (1 W e.i.r.p.), and in the EU only in 869.4–869.65 MHz (500 mW e.r.p., 10 % duty cycle), with the power trimmed for the antenna gain.

## Sources

- https://content.u-blox.com/sites/default/files/MAX-M10S_DataSheet_UBX-20035208.pdf
- https://content.u-blox.com/sites/default/files/MAX-M10S_IntegrationManual_UBX-20053088.pdf
- https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf
- https://www.nxp.com/docs/en/data-sheet/CLRC663.pdf (Rev. 5.4) and https://www.nxp.com/docs/en/application-note/AN11019.pdf
- https://docs.wiznet.io/assets/files/W5500_ds_v110e-226ffec190c588b69f88d629789585e1.pdf (W5500 data sheet v1.1.0)
- https://docs.wiznet.io/Product/Chip/Ethernet/W5500/ref-schematic and https://raw.githubusercontent.com/Wiznet/document_framework/master/static/img/products/w5500/w5500_sch_v110_use_mag_.pdf (reference schematic, connected-CT note)
- https://docs.wiznet.io/Design-Guide/hardware_design_guide
- https://raw.githubusercontent.com/Wiznet/document_framework/master/static/img/products/w5500/2.j1b1211ccd.pdf (Cetus J1B1211CCD data sheet as published by WIZnet)
- https://www.hirose.com/en/product/series/DM3/documents (DM3 series catalog: contact assignment, card-detect switch, recommended PCB mounting pattern; the user's saved copy read 2026-10-12) and https://www.hirose.com/en/product/p/CL0609-0031-0-00 (DM3AT-SF-PEJM5)
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sd_pullup_requirements.html
- https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/sdmmc_host.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sdspi_share.html
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html
- https://docs.ai-thinker.com/en/Ra-01SH/index.html, https://docs.ai-thinker.com/en/Ra-01S/ and the specifications linked there (Ra-01SH 2020-08-18, Ra-01S V1.1.2)
- Ai-Thinker Ra-01SH-P Specification V1.0.0 (2024-08-27: pin table, RF_EN truth table, module schematic, typical circuit, recommended PCB package; copy saved by the user, read 2026-10-12) and https://www.lcsc.com/product-detail/C42420049.html (Ra-01SH-P)
- https://raw.githubusercontent.com/Lora-net/sx126x_driver/master/src/sx126x_hal.h (SX126x reset and BUSY handling)
