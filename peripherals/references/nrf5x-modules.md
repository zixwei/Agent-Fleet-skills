# nRF52 / nRF53 / nRF54 modules

Use this file when a certified Nordic nRF52, nRF53 or nRF54 module is the main MCU or a radio coprocessor on a board: the module families and what each has inside, antenna, ground and keep-out rules, supply and programming pins, certification duties, and the protocols, SDKs and bootloaders. Chip internals (supply modes, DC/DC, clocks, APPROTECT, USB, dev kits, toolchains) are in `microcontrollers/references/nrf52-nrf54.md`; the nRF24L01+ and Enhanced ShockBurst interop with these chips in `peripherals/references/nrf-radio-modules.md`; EU and FCC detail in `pcb-design/references/compliance-ce-fcc.md` (section 7 for modules). Sections keep their numbers from the nRF24 file.

## Quick rules

- nRF52/nRF53/nRF54 modules: antenna at the board edge with the maker's keep-out on every layer, solid ground with stitching under the module, and the module's certification conditions followed exactly.
- A module's FCC/CE grant does not certify your product: you still label, test unintentional emissions, issue the EU declaration and list the Bluetooth product with the SIG.
- New nRF firmware: nRF Connect SDK. Nordic states the nRF5 SDK is in maintenance mode.

## 13. nRF52 / nRF53 / nRF54 module families

Checked on the makers' product pages in October 2026. "Not on page" means the product page does not say; read the module datasheet before relying on it. Raytac has no "MDBT54": its nRF54 modules are the AN54 series.

| Module | Chip | Size (mm) | Antenna | Inside / exposed pins | Certifications (maker's page) | Status |
|---|---|---|---|---|---|---|
| Raytac MDBT42Q-512KV2 (-P PCB, -U u.FL) | nRF52832 | 10 × 16 × 2.2 | chip / PCB / u.FL | 32 GPIO, 1.7–3.6 V; design guide specifies an external 32.768 kHz crystal | FCC, IC, CE, Telec, KC, SRRC, NCC (WPC, UKCA in quick specs) | listed; APProtect "EN" variants exist |
| Raytac MDBT50Q-1MV2 (-P1MV2, -U1MV2) | nRF52840 | 10.5 × 15.5 × 2.05 | chip / PCB / u.FL | 48 GPIO, 1.7–5.5 V, USB; 32 MHz crystal and REG1 inductor inside, 32.768 kHz crystal and REG0 inductor external (per `microcontrollers/references/nrf52-nrf54.md` section 2) | FCC, IC, CE (RED), Telec, KC, SRRC, NCC, RCM, WPC | listed; Nordic-recommended third-party module |
| Raytac MDBT53-1M (-P1M, -U1M; MDBT53V smaller) | nRF5340 | 9.3 × 14.3 × 1.85 | chip / PCB / u.FL | 48 GPIO, USB FS; internals not on page | FCC, IC, CE, Telec, KC, SRRC, NCC, RCM, WPC | listed; −40 to 105 °C |
| Raytac AN54LQ-15 (-P15, -U15; AN54LV smaller) | nRF54L15 | 13.7 × 9.5 × 1.8 | chip / PCB / u.FL | 31 GPIO, 1.7–3.6 V; internals not on page | FCC, IC, CE (RED), Telec, KC, SRRC, NCC, RCM, WPC | listed; −40 to 105 °C |
| Ebyte E73-2G4M08S1C | nRF52840 | 13 × 18 | not on page | 4-layer PCB; 32.768 kHz clock on board; 43-pin table with VDDH (23), DCCH (25), VBUS (27), D− (29), D+ (31), SWDIO (37), SWDCLK (39), RESET/P0.18 (26); ships blank | download tab lists CE, FCC and TELEC certificates labelled "E73" | listed; the plugin's nRF52840 KiCad template is moving to this module |
| Ebyte E73-2G4M04S1B | nRF52832 | not on page | not on page | 32.768 kHz crystal on board; ships blank | CE, FCC, RoHS, Telec | listed |
| Ebyte E104-BT5032A | nRF52832 | 11.6 × 16 | ceramic | Serial-to-BLE firmware, not a blank SoC module | CE, FCC, RoHS, SRRC | listed |
| Minew MS88SFA | nRF52840 | 23.2 × 17.4 × 2 | PCB or IPEX | 29 GPIO; about +20 dBm per the page; internals not on page | not on page | listed |
| Minew ME54BS01 | nRF54L15 | 23.2 × 17.4 × 2 | PCB | 19 GPIO, 1.7–3.6 V (2.3 V minimum recommended for RF) | not on page | listed |
| Ezurio BL654 (451-00001 internal, 451-00002 MHF4) | nRF52840 | 15 × 10 × 2.2 | internal / IPEX MHF4 | USB brought out; supply up to 5.5 V; +8 dBm; NFC; 802.15.4 | FCC, ISED, EU, UKCA, MIC, KC, AS/NZS, Taiwan, Brazil, Bluetooth SIG; 802.15.4 added for FCC/ISED/EU in 2021 | "Recommended for New Design", parts Active; BL654PA adds a PA |
| u-blox NINA-B301 / B302 / B306 | nRF52840 | 10 × 11.6 (B301), 10 × 15 (B302, B306) | antenna pin / internal / PCB | 38 GPIO, USB, 1.7–3.6 V | not checked (withdrawn) | "no longer available": do not design in |
| Seeed XIAO nRF52840 (Sense) | nRF52840 | 21 × 17.8 board | on-board | USB-C, BQ25101 charger, 2 MB flash, 11 digital / 6 analog pads; a board, not a module | not on wiki page | listed |

Holyiot and Fanstel are left out: Holyiot's site refuses automated reading and Fanstel's pages gave no module data (unverified).

## 14. Using an nRF module on your board

### 14.1 Antenna and ground

- Place the module at a board edge with the antenna end outward or overhanging, exactly as the maker's footprint and keep-out drawing show; no copper on any layer under the antenna area.
- Pour ground under the rest of the module on the layers below, stitched with vias around the module's ground pads and along the board edge near the antenna (common practice; the maker's design guide gives the exact pattern).
- Keep batteries, displays, metal enclosures and tall parts out of the antenna's near field, and face the antenna end toward the open side of the enclosure (common practice).
- u.FL variants: use an antenna type and gain from the module's approved list, or the grant does not cover the product (`peripherals/references/communication-modules.md` section 16).

### 14.2 Power, clocks and USB

- Follow the module datasheet's supply circuit; modules contain the chip's DEC capacitors but want bulk capacitance at VDD (a few µF plus 100 nF is typical; common practice).
- Modules that bring out VDDH (nRF52833/nRF52840/nRF5340) run in normal-voltage mode (VDD = VDDH, 1.7–3.6 V) or high-voltage mode (VDDH 2.5–5.5 V, VDD becomes an output). In high-voltage mode program UICR.REGOUT0 before relying on 3.3 V I/O, and fit the REG0 (DCCH) inductor when the module leaves it outside and you enable REG0's DC/DC (`microcontrollers/references/nrf52-nrf54.md` section 3).
- USB: VBUS to the module's VBUS pin (it powers the internal USB regulator), D+/D− as a 90 Ω pair, ESD protection at the connector.
- Fit the external 32.768 kHz crystal when the module leaves it outside and the firmware expects it; otherwise configure the RC oscillator.

### 14.3 Debug, reset and NFC pins

- Bring SWDIO, SWDCLK, GND, VDD (as VTref) and reset to a 10-pin 1.27 mm header or a Tag-Connect pad on every board, production included (common practice).
- The reset pin works as reset only when enabled in UICR, and the NFC pins are NFC inputs until UICR NFCPINS changes them (`microcontrollers/references/nrf52-nrf54.md` section 7.3).
- Newer chip revisions and Raytac's "EN" (APProtect) variants can arrive with debug access locked; plan `nrfutil device recover` in production.

### 14.4 Certification with a module

A modular grant covers the radio only when its conditions are met (`pcb-design/references/compliance-ce-fcc.md` section 7). The integrator still:

1. Uses the antenna, layout and keep-out the grant assumes, with no co-located transmitter unless the grant allows it.
2. Labels the product with the module's identifiers (for example "Contains FCC ID: …").
3. Tests the finished product for unintentional emissions (FCC Part 15 Subpart B), EMC and electrical safety, and RF exposure where the use differs from the grant.
4. In the EU, issues its own declaration of conformity under the RED for the whole product, reusing the module's radio reports where it is used as tested, and meets the RED cybersecurity requirements for connected products.
5. Completes Bluetooth SIG qualification and listing (`microcontrollers/references/nrf52-nrf54.md` section 9).

## 15. Protocols, SDKs and bootloaders

| Protocol | Chips | Software |
|---|---|---|
| Bluetooth LE, Bluetooth mesh | all | nRF Connect SDK with the SoftDevice Controller; `iot-systems/references/ble.md` |
| Enhanced ShockBurst | nRF52, nRF53, nRF54 | NCS `esb` library (section 11) |
| Gazell | nRF52 (nrfxlib) | Host/device star with channel hopping |
| 802.15.4: Thread, Zigbee, Matter over Thread | nRF52833, nRF52840, nRF5340, nRF54L15 | NCS; `iot-systems/references/thread-matter-zigbee.md` |
| ANT | nRF52 Series (listed for nRF52840) | Nordic's ANT stack |

- SDK: nRF Connect SDK (Zephyr) for new work; nRF54L also has a bare-metal option in NCS. Nordic states the nRF5 SDK is in maintenance mode.
- Bootloaders: MCUboot (NCS, signed images, SMP over BLE/UART/USB; plan a second slot, often external flash, for OTA) and the Adafruit UF2 bootloader on Adafruit-style nRF52840 boards (`microcontrollers/references/nrf52-nrf54.md` section 12, `embedded-firmware/references/mcuboot-and-secure-ota.md`).
- Arduino: the Adafruit nRF52 core on Adafruit-style boards, Seeed cores on XIAO nRF52840.

## Corrections to common advice

- "Raytac MDBT54 is the nRF54 module." Raytac's nRF54 modules are the AN54LQ/AN54LV series (Raytac product list).

## Sources

- https://www.nordicsemi.com/Products/nRF24-series (nRF24 Series status and suggested parts)
- https://www.cdebyte.com/products/E73-2G4M08S1C/2
- https://www.cdebyte.com/products/E73-2G4M08S1C/4
- https://www.cdebyte.com/products/E73-2G4M04S1B
- https://www.cdebyte.com/products/E104-BT5032A
- https://www.raytac.com/product/index.php
- https://www.raytac.com/product/ins.php?index_id=24 (MDBT50Q-1MV2)
- https://www.raytac.com/product/ins.php?index_id=31 (MDBT42Q-512KV2)
- https://www.raytac.com/product/ins.php?index_id=121 (MDBT53-1M)
- https://www.raytac.com/product/ins.php?index_id=158 (AN54LQ-15)
- https://en.minewsemi.com/bluetooth-module/nrf52840-ms88sfa
- https://en.minewsemi.com/bluetooth-module/nrf54l15-me54bs01
- https://www.ezurio.com/wireless-modules/bluetooth-modules/bluetooth-5-modules/bl654-series-bluetooth-module-nfc
- https://www.u-blox.com/en/product/nina-b3-series-open-cpu
- https://wiki.seeedstudio.com/XIAO_BLE/
- https://www.nordicsemi.com/Products/Development-software/nRF5-SDK
- https://www.nordicsemi.com/Products/nRF52840
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/subject-group-ECFR2f2e5828339709e/section-15.247
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.205
- https://www.etsi.org/deliver/etsi_en/300300_300399/300328/02.02.02_60/en_300328v020202p.pdf
