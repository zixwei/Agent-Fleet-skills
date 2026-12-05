# Communication modules

Use this file to pick and wire radio, network and bridge modules: WiFi coprocessors, Bluetooth LE, Thread/Zigbee/Matter, LoRa and other sub-GHz radios, nRF24L01+, cellular modems, Ethernet, RS-485/Modbus, CAN, USB host, 433 MHz and NFC, plus antenna and certification rules for module users. Neighbouring topics: bus electrical rules for RS-485, CAN, I2C and SPI (termination, biasing, level shifting) in `electronics-fundamentals/references/digital-interfaces.md`; ESP32-S3 layout and antenna keep-out in `pcb-design/references/esp32-hardware.md`; chip families in `microcontrollers/references/esp-family.md`, `microcontrollers/references/nrf52-nrf54.md`, `microcontrollers/references/stm32.md`, `microcontrollers/references/rp2040-rp2350.md`; 50 Ω traces in `pcb-design/references/stackups-and-routing.md`; connector ESD in `pcb-design/references/protection-and-mains-safety.md`; supplies in `electronics-fundamentals/references/power-and-batteries.md`; provisioning and OTA in `embedded-firmware/references/webui-and-ota.md`; IR receivers in `peripherals/references/optical-and-light-sensors.md`.

## Quick rules

- Choose by range, data volume, power budget and infrastructure (router, gateway, SIM, cable) with the table in section 1, then pick the module.
- If the product needs WiFi, make an ESP32 the main MCU. Use an ESP coprocessor (ESP-AT over UART) only when the main MCU is fixed.
- Use pre-certified modules with exactly the antenna types and gains in their grant. Chip-down radio means your own radio certification.
- PCB antennas go at a board edge, copper-free on all layers underneath, 15 mm or more from metal.
- EU868 LoRa: 25 mW ERP and 1 % duty cycle in 868.0-868.6 MHz; 500 mW at 10 % in 869.4-869.65 MHz. Compute time on air before fixing spreading factor and report interval.
- New LoRa designs: SX1262 modules (LLCC68 if SF ≤ 9 at 125 kHz suffices). On E22-xxxM22S, drive TXEN/RXEN and declare the 1.8 V TCXO on DIO3.
- nRF24L01+: 10 µF electrolytic or tantalum at the module pins; PA/LNA versions need a dedicated 3.3 V regulator (about 115 mA TX).
- Cellular: supply rated for 2 A peaks (buck at 3.8-4.0 V or a Li-ion cell), 470 µF-class low-ESR bulk plus 100 nF and 33 pF at VBAT. Never a 3.3 V LDO: SIM800L minimum is 3.4 V.
- No 2G-only modems (SIM800L) in new products. Use LTE Cat-1 (A7670, EC200U, SIM7600) or LTE-M/NB-IoT (SIM7080G) and check operator support.
- Level-shift modem UARTs; most LTE modules use 1.8 V I/O.
- SIM holder: low-capacitance ESD array next to it, 22 Ω series on CLK/RST/DATA, 33 pF to ground.
- Wired Ethernet on any MCU with SPI: W5500. RMII PHYs (LAN8720A/LAN8742A) only with an Ethernet MAC (ESP32, STM32F4/F7/H7). On ESP32, REF_CLK enters on strapping pin GPIO0: gate the PHY oscillator until the driver starts.
- The blue MCP2515 + TJA1050 CAN board is a 5 V board. On 3.3 V MCUs use an SN65HVD230 board, or modify it. Set the crystal frequency (often 8 MHz) in the library.
- RS-485 on 3.3 V MCUs: MAX3485-class transceivers, DE/RE driven by UART RTS in hardware RS-485 mode.
- 433 MHz ASK modules: short, non-critical links only; fixed codes are trivially replayed.
- RC522 boards: 3.3 V only, ISO 14443A/MIFARE up to 50 mm. PN532 for NFC Forum, peer-to-peer and card emulation.
- U.FL is rated 30 mating cycles: keep it inside the enclosure; SMA for user-accessible antennas.
- 1.13 mm micro-coax loses 3.1 dB/m at 2.4 GHz; keep pigtails short.
- MQTT over TLS (8883) for telemetry and commands, HTTPS for bulk and OTA, CoAP/UDP for NB-IoT.

## 1. Selection table

| Technology | Typical range | Data rate | Power | Infrastructure | Use for |
|---|---|---|---|---|---|
| WiFi (ESP32) | 20-50 m indoor (common practice) | Mbit/s | 80-300 mA active (common practice) | Router | Mains devices, OTA, web UI |
| BLE (nRF52, ESP32) | 10-30 m indoor (common practice) | 0.1-1 Mbit/s useful | µA average possible | Phone or gateway | Phone apps, battery sensors |
| Thread / Zigbee | 10-30 m per hop, mesh | 250 kbit/s | Low, sleepy end devices | Border router / coordinator | Smart home, Matter |
| LoRa / LoRaWAN | 2-15 km rural, 1-3 km urban (common practice) | 0.25-11 kbit/s (EU868 LoRa, common practice) | 5-10 mA RX, up to 120 mA TX | Gateway | Small, infrequent telemetry |
| Sub-GHz FSK (CC1101, RFM69, HC-12) | 100 m-1 km | 1-600 kbit/s | Similar to LoRa | None | Remotes, short telemetry |
| nRF24L01+ | 10-100 m | 0.25-2 Mbit/s | 11-14 mA | None | Hobby links, low latency |
| LTE Cat-1 | Network coverage | 10/5 Mbit/s | 2 A peaks | SIM | Remote sites, frequent data |
| LTE-M / NB-IoT | Network, deep indoor | 10-100s kbit/s | PSM µA | SIM, operator support | Battery meters, trackers |
| Ethernet | 100 m per segment | 10/100 Mbit/s | 100-150 mA (common practice) | Switch | Fixed installs, PoE |
| RS-485 / Modbus | Up to 1200 m | 9.6-115.2 kbit/s | Low | Cable | Industrial sensors, meters |
| CAN | 40 m at 1 Mbit/s, longer slower (common practice) | 10 k-1 Mbit/s | Low | Cable | Vehicles, multi-node control |
| 433 MHz ASK | 10-100 m | 1-10 kbit/s | Very low | None | Doorbells, socket remotes |
| NFC | 0-5 cm | 106-424 kbit/s | Reader tens of mA | Phone/tag | Tap-to-configure, cards |

## 2. WiFi

When WiFi is the main feature, build around an ESP32 module (S3 for USB and RAM; C3/C6 for cost; C6 adds WiFi 6 and 802.15.4). See `pcb-design/references/esp32-hardware.md` and `microcontrollers/references/esp-family.md`.

### 2.1 ESP-AT coprocessor

ESP-AT turns an ESP chip into a UART modem (`AT+CWJAP`, `AT+CIPSTART`, `AT+MQTTPUB`). Supported: ESP32, ESP32-C2, C3, C6, S2 (v4.x), C5 and C61 (v5.x). Espressif states it will not support ESP32-S3 or ESP32-H2.

| Module | AT TX | AT RX | CTS | RTS | Log/flash port |
|---|---|---|---|---|---|
| ESP32-WROOM-32 | GPIO17 | GPIO16 | GPIO15 | GPIO14 | UART0 |
| ESP32-WROVER | GPIO22 | GPIO19 | GPIO15 | GPIO14 | UART0 |
| ESP32-C3 | GPIO7 | GPIO6 | GPIO5 | GPIO4 | UART0, GPIO21 TX / GPIO20 RX |

Both UARTs default to 115200 baud. Rules:

- Wire CTS/RTS and enable flow control; without it the host drops bytes during TLS handshakes and reconnects (common practice).
- Bring UART0, EN and the boot pin (GPIO0 on ESP32, GPIO9 on C3) to host GPIOs or pads for reset, logs and AT firmware updates.
- For throughput, Espressif's ESP-Hosted carries the network over SPI or SDIO (common practice: used on ESP32-P4 + C6 boards).

### 2.2 Other WiFi add-ons

- Microchip ATWINC1500 (SPI, 802.11 b/g/n) is a legacy product that "will not receive further firmware enhancements or updates". Not for new designs.
- Pico W uses an Infineon CYW43439 over PIO SPI (common practice); copying it chip-down means your own certification.

## 3. Bluetooth LE modules

| Option | Interface | Use when |
|---|---|---|
| ESP32 family as main MCU | Native, NimBLE stack | WiFi + BLE product; classic Bluetooth only on original ESP32 (common practice) |
| nRF52832/nRF52840 module as main MCU | Native | Battery BLE devices; certified modules from several vendors (common practice); see `microcontrollers/references/nrf52-nrf54.md` |
| nRF52 module with UART bridge firmware | UART | Main MCU fixed; Nordic UART Service is the de facto serial profile (common practice) |
| HM-10 (TI CC2540/CC2541) and clones | UART AT | Prototype phone link; service FFE0, characteristic FFE1 |

HM-10 notes: bare module 2.5-3.3 V, breakout 3.6-6 V; RX not 5 V tolerant (divide with 1 kΩ/2 kΩ); 9600 baud before firmware V700, 115200 from V700; AT commands only while disconnected. Many listings are clones (CC41-A, MLT-BT05, Bolutek) with different AT syntax: query `AT+VERR?` on arrival. For products, run the BLE stack on the main MCU for bonding, custom services and OTA.

## 4. Thread, Zigbee, Matter (802.15.4)

| Chip family | Radios | Stacks |
|---|---|---|
| ESP32-H2 | BLE 5 + 802.15.4, no WiFi | ESP-Zigbee-SDK, OpenThread, ESP-Matter |
| ESP32-C6 | WiFi 6 + BLE 5 + 802.15.4 | Same, plus WiFi |
| nRF52840 | BLE 5 + 802.15.4 | nRF Connect SDK: Thread, Zigbee, Matter |
| Silicon Labs EFR32MG21/MG24 | BLE + 802.15.4 | Simplicity SDK: Zigbee, Thread, Matter |

- Matter runs over WiFi, Thread or Ethernet; Matter-over-Thread needs a Thread border router in the home.
- Zigbee needs a coordinator (hub, or USB stick with Zigbee2MQTT/ZHA).
- Using the Matter or Zigbee logo needs Connectivity Standards Alliance certification on top of radio certification (common practice).
- 802.15.4 and WiFi share 2.4 GHz; check the vendor's coexistence setup on combo chips.

## 5. LoRa

### 5.1 Chips and modules

| Part | Band | Max TX | RX current | Sensitivity / budget | Notes |
|---|---|---|---|---|---|
| Semtech SX1276 | 137-1020 MHz | +20 dBm PA_BOOST; +14 dBm efficient PA | 9.9 mA | -148 dBm / 168 dB | QFN-28 |
| HopeRF RFM95W | 868/915 MHz (SX1276) | +20 dBm PA_BOOST | 9.9 mA (chip); 10.3 mA on HopeRF's module page | | `RF_Module:HOPERF_RFM9XW_SMD`; 2.4-3.7 V; lower-band variants: RFM96W 433/470 MHz and RFM98W 169/433/470 MHz (both 1.8-3.7 V, +20 dBm) |
| Ai-Thinker Ra-01 | 433 MHz (SX1278) | +20 dBm | | | `RF_Module:Ai-Thinker-Ra-01-LoRa` |
| Ai-Thinker Ra-01SH / Ra-01S | 803-930 MHz (SX1262) / 410-525 MHz (SX1268 per LCSC) | +22 dBm | 9.8 mA typ (Ra-01S table) | | One 16-pin footprint and pin table for both bands (TXEN / RXEN, BUSY, DIO1); LCSC C2764087 / C724871; the generator's `LoRaRa01S` block (`band=`) |
| Ai-Thinker Ra-01SH-P | 803-930 MHz (SX1262 + PA / LNA front end) | +29 dBm (750 mA at 3.3 V) | 16 mA min | | Pins 5 / 11 are VCCPA / RF_EN, ground pad 17, DIO2 switches TX / RX inside; LCSC C42420049; the generator's `LoRaRa01S` block with `variant='SH-P'`. Not for EU 868 sub-bands below 500 mW |
| Semtech SX1262 | 150-960 MHz | +22 dBm | 4.2 mA (overview) / 4.6 mA (feature list) | -148 dBm / 170 dB | On-chip DC-DC, BUSY pin |
| Ebyte E22-900M22S | 850-930 MHz (SX1262) | 22 dBm | 5.0 mA typ | | 1.8-3.7 V, 119 mA TX typ, 32 MHz TCXO via DIO3 at 1.8 V, TXEN/RXEN, 14 × 20 mm |
| Ebyte E22-900M30S | 850-930 MHz + PA | 30 dBm | 14 mA typ | | 2.5-5.5 V, 650 mA TX typ |
| Semtech LLCC68 | 150-960 MHz | +22 dBm | as SX1262 | -129 dBm / 151 dB | SX1262 pin-compatible; LoRaWAN rates SF7-9 at 125 kHz, SF7-10 at 250 kHz, SF7-11 at 500 kHz |

Rules:

- Prefer SX1262: half the SX1276 RX current and +22 dBm. Use LLCC68 only where SF10-SF12 at 125 kHz (the long-range EU868 data rates) is never needed.
- E22-xxxM22S: tell the driver (RadioLib or similar) about the DIO3 TCXO at 1.8 V; connect DIO2 to TXEN and let the chip drive it, RXEN to a GPIO, or drive both from GPIOs. An undriven RF switch gives a link that works at 1 m and fails at 50 m.
- RFM95W bonds out only PA_BOOST; select it in software (common practice).
- 10 µF + 100 nF at VCC, 30 % supply margin (Ebyte manual); output power drops below 2.5 V.
- E22-xxxM30S at 30 dBm (1 W) exceeds every EU868 sub-band limit.

### 5.2 Frequency plans

| Plan | Frequencies | Power | Access |
|---|---|---|---|
| EU868 K | 863-865 MHz | 25 mW ERP | 0.1 % |
| EU868 L | 865-868 MHz | 25 mW ERP | 1 % |
| EU868 M | 868.0-868.6 MHz (joins on 868.1/868.3/868.5) | 25 mW ERP | 1 % |
| EU868 N | 868.7-869.2 MHz | 25 mW ERP | 0.1 % |
| EU868 P | 869.4-869.65 MHz (RX2 869.525) | 500 mW ERP | 10 % |
| EU868 Q | 869.7-870 MHz | 25 mW ERP | 1 % |
| US915 | 902-928 MHz; 64 × 125 kHz + 8 × 500 kHz up, 8 × 500 kHz down | +30 dBm EIRP | 400 ms dwell on 125 kHz channels, no duty cycle |
| AS923 (AS1/AS2) | 920-925 MHz; joins on 923.2/923.4 MHz | Country rules | Country rules |
| AU915 | 915-928 MHz; TTN uses sub-band 2 | Country rules | Country rules |

- LoRaWAN EU868 default is +16 dBm EIRP (14 dBm ERP). ETSI allows listen-before-talk with frequency agility instead of duty cycle; LoRaWAN stacks use duty cycle.
- The Things Network community network adds 30 s uplink airtime and 10 downlinks per device per day.
- The US915 400 ms dwell limit applies to the 125 kHz uplink channels (0-63, frequency hopping under FCC 15.247(a)(1)(i)), not to the 500 kHz channels (64-71, digital modulation under 15.247(a)(2); TTN lists no dwell limit for them). Budgets and worked cases: `iot-systems/references/lpwan-and-cellular.md`; compute with `iot-systems/scripts/lorawan_airtime.py`.
- Non-EU countries often follow CEPT plans; check the national regulator (common practice).

### 5.3 Worked example: time on air

Semtech formula, 125 kHz, CR 4/5, explicit header, CRC, 8-symbol preamble, low-data-rate optimisation at SF11/12. LoRaWAN adds 13 bytes, so a 20-byte payload is a 33-byte frame (computed):

| SF | Time on air | Min interval at 1 % | Per day under TTN 30 s |
|---|---|---|---|
| SF7 | 72 ms | 7.2 s | 417 (every 3.5 min) |
| SF9 | 247 ms | 24.7 s | 121 (every 12 min) |
| SF10 | 453 ms | 45.3 s | 66 (every 22 min) |
| SF12 | 1810 ms | 181 s | 16 (every 87 min) |

At SF10 a 33-byte frame breaks the US915 400 ms dwell limit; US915 DR0 allows 11 application bytes (24-byte frame, 371 ms, computed). Pack payloads as binary, enable ADR for fixed devices, and size the battery for the worst-placed device's SF.

### 5.4 LoRaWAN or raw LoRa

- LoRaWAN: gateway + network server (TTN, ChirpStack, operator), AES-128 sessions, limited Class A downlinks, interoperable. Firmware: MCCI LMIC, LoRaMac-node, RadioLib LoRaWAN. Use OTAA, not ABP (ABP frame counters reset on reboot, common practice). A real gateway uses an SX1302/SX1303 concentrator; single-channel "gateways" drop most traffic (common practice).
- Raw LoRa: a few nodes and one base station you build (a pump 2 km away). Add a message counter and a MAC yourself.

### 5.5 TCXO and antennas

- Use a TCXO module for SF11/SF12 at 125 kHz, bandwidths below 62.5 kHz or wide outdoor temperature ranges; crystal drift can exceed the receiver's offset tolerance (common practice; Semtech AN1200.33 and AN1200.59 cover crystals and reference clocks).
- Quarter-wave whips: 86 mm at 868 MHz, 82 mm at 915 MHz, 173 mm at 433.92 MHz (computed, free space). A monopole needs a ground plane of similar radius; small boards need a dipole or a small-ground antenna.
- Antenna height buys more range than power.

## 6. Other sub-GHz radios

| Part | Bands | Power | Interface | Notes |
|---|---|---|---|---|
| TI CC1101 | 300-348, 387-464, 779-928 MHz | +12 dBm | SPI | 0.6-600 kbit/s; FSK/GFSK/4-FSK/MSK/ASK/OOK; 14.3-14.7 mA RX; -116 dBm at 0.6 kBaud; active |
| HopeRF RFM69HCW/HW | 315/433/868/915 MHz versions | up to +20 dBm (HopeRF RFM69HCW page; -120 dBm sensitivity) | SPI | `RF_Module:HOPERF_RFM69HW` |
| HC-12 | 433.4-473.0 MHz, 100 channels, 400 kHz steps | up to 20 dBm | UART, SET pin for AT | Si4438 or Si4463 + STM8 (sellers differ); 3.2-5.5 V; default FU3, 9600 baud, CH001 = 433.4 MHz |

EU 433 MHz limits (CEPT ERC 70-03 as transposed nationally): 433.05-434.79 MHz at 10 mW ERP with ≤ 10 % duty cycle, or 434.04-434.79 MHz at 10 mW without duty limit for ≤ 25 kHz channels. Only HC-12 CH001-CH004 (433.4-434.6 MHz) fall inside the band, and its 100 mW maximum is ten times the limit (computed). Lower the power with `AT+P` and stay on those channels, or use 868 MHz.

## 7. nRF24L01+

Datasheet: 1.9-3.6 V (2.7-3.3 V if inputs exceed 3.6 V), 5 V tolerant inputs, 250 kbit/s / 1 / 2 Mbit/s, 126 channels, 0 dBm max setting, 11.3 mA TX at 0 dBm, 13.5 mA RX at 2 Mbit/s, SPI to 10 MHz, 1-32 byte payloads, 6 pipes. KiCad: `RF_Module:nRF24L01_Breakout`.

- Fit 10 µF low-ESR electrolytic or tantalum plus 100 nF at the module (RF24 documentation). Packet loss that "improves when touched" is a supply problem.
- PA/LNA versions: about 115 mA TX, 45 mA RX. Use a dedicated regulator, shield the board with grounded foil clear of live parts, start at low PA level; two PA/LNA modules side by side saturate each other.
- Clone chips are common (Si24R1 and unmarked, common practice); they may handle 250 kbit/s and auto-ack differently. Test the batch.
- Channel n is 2400 + n MHz: above channel 83 you leave the 2400-2483.5 MHz band (computed).
- For products, prefer an nRF52 (same Enhanced ShockBurst) or BLE (common practice).
- Depth (registers, timings, ARD, legal channels, clones, wiring, C driver, ESB interop) and the link calculator: `peripherals/references/nrf-radio-modules.md` and `peripherals/scripts/nrf24_link.py`.

## 8. Cellular

Board-level design of a soldered modem (region choice, supply, control pins, SIM, antenna, layout): `peripherals/references/cellular-modems.md`.

### 8.1 2G status

2G is already off in Japan, South Korea, Australia, Singapore, Taiwan, Vietnam, Canada, Switzerland and others; AT&T and Verizon closed theirs years ago and T-Mobile US announced its phase-out in 2025 (TeleGeography, June 2025). Much of Europe closes 3G before 2G, so 2G modules still work there, on borrowed time. Use a Cat-1 module with 2G fallback (A7670E/SA, EC200U) where both worlds matter.

### 8.2 Modules

| Module | Network | Supply | Notes |
|---|---|---|---|
| SIMCom SIM800L | 2G quad band | 3.4-4.4 V | 2 A bursts (common practice); sleep 1.04 mA; legacy |
| SIMCom A7670C/E/SA | LTE Cat-1 + GSM | 3.4-4.2 V | E: B1/B3/B5/B7/B8/B20 + GSM 900/1800; SA: Americas/Oceania; SIM800-compatible design note exists |
| SIMCom SIM7600 series | LTE Cat-1 or Cat-4 by variant | 3.4-4.2 V, 4 V recommended | GNSS option; diversity antenna port |
| SIMCom SIM7080G | LTE-M + NB-IoT | 2.7-4.8 V | PSM 3.2 µA, sleep 0.6 mA, idle 10 mA; 1.8 V SIM; 17.6 × 15.7 mm |
| Quectel EC200U | LTE Cat-1 bis (10/5 Mbit/s) + GSM/GPRS | see hardware design | CN/EU/AU variants; optional GNSS and BT; 28 × 31 mm LCC |

I/O levels: most LTE modules use 1.8 V I/O (Quectel EG915U and BG95: VDD_EXT 1.8 V, from their public hardware design guides, `cellular-modems.md`), SIM800L 2.8 V (unverified: SIMCom's hardware design guide is behind a script download); check VDD_EXT in the hardware design. KiCad has older modems only (`RF_GSM:SIMCom_SIM800C`, `RF_GSM:Quectel_BG96`).

### 8.3 Power supply

GSM transmits 577 µs bursts every 4.615 ms at up to about 2 A (common practice); LTE peaks are lower but can exceed 1 A.

- Supply: Li-ion cell on VBAT, or a buck at 3.8-4.0 V rated 2.5-3 A. Not a 3.3 V LDO, not a diode drop from 5 V.
- At the VBAT pins, the SIMCom SIM7600 reference design uses 470 µF + 2 × 100 µF + 4.7 µF + 100 nF + 33 pF, with VBAT traces short and wider than 2 mm.
- Worked example (computed): carrying a 2 A, 577 µs burst on capacitance alone with 300 mV droop needs C = I·t/ΔV = 2 × 577e-6 / 0.3 ≈ 3.8 mF, with ESR below 0.15 Ω. The regulator must deliver the peak; capacitors only cover its response time.
- Resets during registration or "+CPIN: NOT READY" usually mean VBAT droop: scope VBAT at the pins before debugging firmware.
- Drive PWRKEY and RESET from the MCU (via transistor where open-drain is required) and read STATUS, so firmware can power-cycle a hung modem.

### 8.4 SIM card circuit

- Low-capacitance ESD on SIM_VDD, CLK, RST, DATA next to the holder; 22 Ω series on CLK/RST/DATA near the module; 33 pF to ground; 100 nF on SIM_VDD (SIM7600 reference design).
- Short traces away from the antenna and VBAT; SIMCom requires USIM_CLK rise/fall under 40 ns.
- KiCad: `Connector_Card:microSIM_JAE_SF53S006VCBR2000`, `Connector_Card:SD-SIM_microSD-microSIM_Molex_104168-1620`. For vibration, consider a soldered MFF2 SIM (common practice).

### 8.5 Interface and antenna

- Level-shift 3.3 V MCU to 1.8 V modem with SN74LVC1T45 per direction or a TXB-type translator (common practice). Do not drive modem inputs before its I/O rail is up (back-powering, common practice). Use RTS/CTS at 115200 baud and above.
- Antenna: 50 Ω feed, π network at the pin, wideband (700-2700 MHz) antenna; small chip antennas lose many dB at low LTE bands.
- Firmware: TinyGSM (Arduino) covers SIMCom and Quectel AT sets (common practice). For TLS with your own CA, check the modem can load it.

## 9. Ethernet

| Option | Interface | Speed | Stack | Notes |
|---|---|---|---|---|
| WIZnet W5500 | SPI modes 0/3, 33.3 MHz guaranteed (80 MHz design figure, data sheet v1.1.0) | 10/100 | Hardwired TCP, UDP, ICMP, IPv4, ARP, IGMP, PPPoE; 8 sockets, 32 KB buffer | 3.3 V, 5 V tolerant I/O, LQFP-48, wake on LAN |
| Microchip ENC28J60 | SPI up to 20 MHz | 10BASE-T | None (host lwIP/UIPEthernet) | 3.1-3.6 V, CS/SCK/SI/RESET 5 V tolerant, 8 KB buffer, 25 MHz crystal |
| Microchip LAN8720A | RMII | 10/100 | MCU stack | 25 MHz crystal; optional 50 MHz REF_CLK out via nINTSEL strap |
| Microchip LAN8742A | RMII | 10/100 | MCU stack | On ST Nucleo-144 boards (common practice) |
| Davicom DM9051 | SPI | 10/100 | MCU stack | Driver in ESP-IDF |

- W5500 on any SPI MCU, including ESP32-S3 (no MAC). ENC28J60 for existing designs only.
- Board circuit (termination network, magnetics jack, chassis ground, crystal, LEDs): the generator's `EthernetW5500` block, `kicad-generator/references/circuit-blocks-data-radio.md` section 19.
- Use a jack with integrated magnetics or discrete magnetics, with the PHY vendor's centre-tap network (common practice).
- Original ESP32 EMAC: RMII only; REF_CLK input must be GPIO0, a strapping pin, so a clock present at reset can force download mode. Enable the PHY oscillator from a GPIO that defaults off. ESP32 can output 50 MHz on GPIO16/17 (APLL, without PSRAM there), but Espressif advises against it when WiFi or Bluetooth also runs, and the APLL can clash with I2S.
- STM32 F4/F7/H7: REF_CLK is an input from the PHY or an oscillator. On H7, place DMA descriptors and buffers in DMA-reachable RAM and set the MPU (common practice; `microcontrollers/references/stm32.md`).
- PoE: 802.3af gives 12.95 W at the device, 802.3at 25.5 W (common practice). Use a PD module or PD controller with isolated converter; keep cable-to-circuit isolation.

## 10. RS-485 and Modbus RTU modules

Termination, biasing and isolation: `electronics-fundamentals/references/digital-interfaces.md`; transceiver wiring, bias calculation, direction control and Modbus RTU in depth: `interfaces-and-protocols/references/uart-rs232-rs485.md` (calculator `interfaces-and-protocols/scripts/rs485_bus.py`).

- MAX485 boards are 5 V; on 3.3 V MCUs use MAX3485-class parts, isolated ones between buildings.
- Tie DE and /RE to UART RTS and use hardware RS-485 mode: ESP-IDF `uart_set_mode(port, UART_MODE_RS485_HALF_DUPLEX)` (also exposed by Arduino-ESP32 `HardwareSerial`), STM32 USART DE output. GPIO toggling after `flush()` corrupts frames at higher baud rates (common practice).
- "Auto-direction" boards drive only low bits and leave high bits to bias resistors; they fail with long cables, heavy termination or high baud (common practice). Prefer RTS control.
- Modbus RTU framing: at least 3.5 character times of silence between frames, at most 1.5 inside a frame; above 19200 baud use fixed 1.75 ms and 750 µs. At 9600 baud with 11-bit characters, t3.5 ≈ 4.0 ms (computed). Default format 8E1; without parity use 2 stop bits (common practice).
- Libraries: ModbusMaster (Arduino), esp-modbus (ESP-IDF). Check 0- versus 1-based register addressing in the device manual.

## 11. CAN modules

Transceivers, termination, bit timing and controllers in depth: `interfaces-and-protocols/references/can-and-lin.md` (calculator `interfaces-and-protocols/scripts/can_bittiming.py`).

| Module | Parts | Supply | 3.3 V MCU? |
|---|---|---|---|
| Blue MCP2515 board | MCP2515 (SPI) + TJA1050 | 5 V | No: MCP2515 SO outputs 5 V; TJA1050 needs 4.75-5.25 V |
| SN65HVD230 board | Transceiver only | 3.0-3.6 V | Yes, with built-in controller (ESP32 TWAI, STM32 bxCAN/FDCAN) |
| MCP2515 + 3.3 V-logic transceiver | Controller + SN65HVD230 (3.3 V supply) or TJA1051T/3 (5 V VCC, VIO at 3.3 V) | 3.3 V logic | Yes |

- TJA1050 TXD accepts 3.3 V logic (VIH min 2.0 V); RXD swings toward 5 V. To adapt the blue board: MCP2515 on 3.3 V, TJA1050 on 5 V, divider from RXD to RXCAN (common practice). Buying a 3.3 V board is simpler.
- Many MCP2515 boards have 8 MHz crystals while libraries default to 16 MHz; set it or the bit rate halves (common practice).
- On ESP32/STM32 use the internal controller plus a transceiver; MCP2515 is for AVR and RP2040. RP2040 also has can2040 in PIO (common practice).
- SN65HVD230: 1 Mbit/s, -2 to 7 V common mode, ±16 kV HBM on bus pins; Rs to ground via 10 kΩ ≈ 15 V/µs, 100 kΩ ≈ 2 V/µs; Rs high = standby (about 370 µA). 3.3 V and 5 V transceivers share a bus (common practice).
- 120 Ω at each physical end only; check module jumpers.

## 12. USB host

| Option | Notes |
|---|---|
| ESP32-S2/S3 OTG | ESP-IDF USB Host: full/low speed, asynchronous transfers only, one configuration, 8 channels on S3; CDC-ACM, MSC, HID, UVC class drivers; optional hubs |
| RP2040/RP2350 | TinyUSB host; Pico-PIO-USB adds a PIO host port (common practice) |
| MAX3421E | SPI (26 MHz) host/peripheral controller, full/low speed host, VL pin for logic level |
| WCH CH375/CH376 | Parallel/UART/SPI host; CH376 adds a FAT layer for USB sticks (common practice) |

A host must supply VBUS through a current-limited switch with fault flag (500 mA for USB 2.0), bulk capacitance and D+/D- ESD protection (common practice). Switch VBUS off before deep sleep.

## 13. 433 MHz ASK and IR

- FS1000A-style transmitters and super-regenerative receivers (XY-MK-5V style) are the cheapest link; superheterodyne receivers (RXB6 class) are more selective (common practice). Fit a 173 mm quarter-wave wire (computed).
- rc-switch decodes and sends fixed-code chipsets: SC5262/SC5272, HX2262/HX2272, PT2262/PT2272, EV1527/RT1527/FP1527/HS1527, Intertechno, HT6P20X. Never use fixed codes for locks or alarms.
- Super-regenerative receivers output noise with no signal; the decoder sees constant interrupts (common practice).
- IR: see `peripherals/references/optical-and-light-sensors.md` sections 6-7. On ESP32 use RMT for IR and 433 MHz pulse timing (common practice).

## 14. NFC and RFID

Reader ICs and their status, tag security, antenna design and matching, Wiegand / OSDP and firmware in depth: `peripherals/references/rfid-and-nfc.md` (calculator `peripherals/scripts/rfid_antenna.py`).

| Part | Supply | Interfaces | Protocols | Notes |
|---|---|---|---|---|
| NXP MFRC522 (RC522) | 2.5-3.6 V; below 3 V reduces range | SPI to 10 Mbit/s, I2C, UART | ISO 14443A, MIFARE Classic/Ultralight/DESFire EV1/Plus, NTAG | Up to 50 mm; boards wired for SPI |
| NXP PN532 | VBAT 2.7-5.4 V, PVDD 1.6-3.6 V | HSU (115200), I2C, SPI (LSB first, 1.2 MHz) | ISO 14443A/B, FeliCa, Jewel, NFCIP-1 P2P, 14443-4A card emulation | I0/I1: HSU 0/0, I2C 1/0, SPI 0/1; NXP: not for new designs, PN7160 suggested |
| ST25 family | | | | ST25DV dynamic tags (NFC + I2C EEPROM); ST25R readers (common practice) |

- PN532 I2C address: NXP writes 0x48 (8-bit form); Arduino libraries use 7-bit 0x24.
- Keep metal and ground pour away from the loop antenna; ferrite sheet helps on metal (common practice).
- MIFARE Classic Crypto-1 is broken; use DESFire EV2/EV3 or NTAG 424 DNA for security (common practice).
- A dynamic tag lets a phone write settings into an unpowered device, an alternative to a WiFi hotspot for setup (common practice).

## 15. Antennas and RF basics

- Antenna at a board edge, keep-out on all layers, module ground pad stitched to the plane (ESP32 details: `pcb-design/references/esp32-hardware.md` section 8; same principle for other modules).
- Monopole and chip antennas use board ground as the other half. Boards much smaller than λ/4 (31 mm at 2.44 GHz, 86 mm at 868 MHz, computed) lose efficiency; follow the antenna datasheet's ground length.
- Always leave a π network (series 0 Ω, two shunt pads unfitted, 0402) at the RF pin; tune with a VNA in the final enclosure.
- Feed: 50 Ω coplanar waveguide, no vias (`pcb-design/references/stackups-and-routing.md` section 7).
- Hirose U.FL: DC-6 GHz, VSWR ≤ 1.3 to 3 GHz, 30 cycles, 1.9 mm mated with 1.13 mm cable. KiCad: `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical`, `Connector_Coaxial:SMA_Amphenol_132289_EdgeMount`.
- 1.13 mm coax: 3.1 dB/m at 2.4 GHz, 5.1 dB/m at 6 GHz. Each 6 dB lost halves free-space range (computed from 20·log10(d)).
- External antennas must match the grant's type and gain (ESP32-S3-WROOM-1U: ≤ 2.33 dBi monopole); higher gain can exceed EIRP limits.
- A radio in a closed metal box does not work: bulkhead SMA or a plastic window.

## 16. Radio certification

US (FCC):

- A modular grant covers the radio only if you follow it: approved antennas, integration instructions, RF exposure conditions, no co-location unless allowed.
- Label the host "Contains FCC ID: xxx" (or show it electronically); otherwise the module's data does not apply.
- The host still needs FCC Part 15 Subpart B (unintentional radiator, SDoC). Limited modular approvals restrict the hosts.
- New antenna type, higher gain or added transmitter: Class II permissive change by the grantee or a new FCC ID.

EU (RED 2014/53/EU):

- The product manufacturer issues its own DoC for the whole product (radio, EMC, safety, RF exposure). Module reports can be reused where it is used as tested (antenna, power, supply); ETSI EG 203 367 covers combined equipment.
- Internet-connected radio equipment must also meet the RED cybersecurity articles 3(3)(d)(e)(f) (Delegated Regulation (EU) 2022/30). It applies from 1 August 2025 (date set by amending Delegated Regulation (EU) 2023/2444) and is repealed with effect from 11 December 2027 by Delegated Regulation (EU) 2026/339, when the Cyber Resilience Act (EU) 2024/2847 applies in full. Plan for unique passwords, secure updates and data protection.
- EN 18031-1/-2/-3 give presumption of conformity only with restrictions (Implementing Decision (EU) 2025/138); for example, none if the user may skip setting a password.
- CRA reporting obligations (actively exploited vulnerabilities, severe incidents) apply from 11 September 2026 (Article 14), also for products placed on the market earlier. Detail and dates (as of October 2026, from EUR-Lex and the Commission's CRA page): `pcb-design/references/compliance-ce-fcc.md` sections 3-4.
- Other markets usually accept module reports but need their own marking or registration (common practice).

## 17. Protocol stacks

| Protocol | Transport | Ports | Strengths | Weak points |
|---|---|---|---|---|
| MQTT 3.1.1/5 | TCP/TLS | 1883, 8883 | Push, QoS 0/1/2, retained, last will | Persistent connection, keep-alive |
| HTTP(S) | TCP/TLS | 80, 443 | Universal; OTA downloads | Polling, header and TLS overhead |
| CoAP | UDP/DTLS | 5683, 5684 | Small; NB-IoT and sleeping devices | Fewer cloud services, NAT timeouts |

- MQTT with TLS, per-device credentials, a last-will "offline" message and retained state topics; reconnect with exponential backoff and jitter.
- ESP32: ESP-IDF esp-mqtt (QoS 0-2, TLS). Arduino PubSubClient publishes QoS 0 only (subscribes at QoS 0 or 1), speaks MQTT 3.1.1, and has a 256-byte default packet limit including the header; raise it with `setBufferSize()`. Its default keep-alive is 15 s.
- Mbed TLS heap per connection, as ESP-IDF v6.1 documents it for the `https_request` example with server verification: about 42 KB (42,196 B) with the default static buffers, about 22 KB (22,013 B) with dynamic TX/RX buffers (`CONFIG_MBEDTLS_DYNAMIC_BUFFER`). Buffer options are in `iot-systems/references/mqtt.md`. Verify server certificates; never `setInsecure()` in a product.
- Over cellular, keep MQTT keep-alive below the operator NAT timeout (often minutes, common practice); PSM devices should use UDP/CoAP or reconnect per report.
- Send binary or compact JSON: on LoRa and NB-IoT every byte costs airtime and battery.

## Sources

- https://www.thethingsnetwork.org/docs/lorawan/duty-cycle/
- https://www.thethingsnetwork.org/docs/lorawan/frequency-plans/
- https://www.thethingsnetwork.org/docs/lorawan/regional-limitations-of-rf-use/
- https://www.semtech.com/products/wireless-rf/lora-connect/sx1262
- https://www.semtech.com/products/wireless-rf/lora-connect/llcc68
- https://www.semtech.com/products/wireless-rf/lora-connect/sx1276
- https://www.cdebyte.com/products/E22-900M22S
- https://cdn.hackaday.io/files/1614916909230944/E22_Usermanual_EN_v1.10.pdf
- https://www.mca.org.mt/sites/default/files/Schedule%2004%20-%20Non-specific%20SRDs.pdf
- https://docs.espressif.com/projects/esp-at/en/latest/esp32/Get_Started/Hardware_connection.html
- https://docs.espressif.com/projects/esp-at/en/latest/esp32c3/Get_Started/Hardware_connection.html
- https://github.com/espressif/esp-at
- https://www.microchip.com/en-us/product/atwinc1500
- https://www.martyncurrey.com/?p=4463
- https://cdn.sparkfun.com/assets/home_page_posts/2/6/7/3/nRF24L01P.pdf
- https://rf24.readthedocs.io/en/latest/md_common_issues.html
- https://resources.telegeography.com/2g-and-3g-shutdowns-continue
- https://www.alldatasheet.com/datasheet-pdf/pdf/1741389/SIMCOM/SIM800L.html
- https://kincony.com/images/SIM7600/SIM7600_Reference_Design_V1.1.pdf
- https://www.simcom.com/product/SIM7080G.html
- https://texim-europe.com/getfile.ashx?id=125089
- https://www.quectel.com/product/lte-ec200u-series/
- https://wiznet.io/products/ethernet-chips/w5500
- https://docs.wiznet.io/assets/files/W5500_ds_v110e-226ffec190c588b69f88d629789585e1.pdf (W5500 data sheet v1.1.0)
- https://docs.ai-thinker.com/en/Ra-01SH/index.html, https://docs.ai-thinker.com/en/Ra-01S/ and the specifications linked there; https://www.lcsc.com/product-detail/C2764087.html, C724871 (same URL pattern)
- Ai-Thinker Ra-01SH-P Specification V1.0.0 (2024-08-27; copy saved by the user, read 2026-10-12); https://www.lcsc.com/product-detail/C42420049.html (Ra-01SH-P, 161 in stock when checked)
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_eth.html
- https://pdf.direnc.net/upload/enc28j60-datasheet.pdf
- https://www.alldatasheet.es/html-pdf/516624/SMSC/LAN8720AI/1346/13/LAN8720AI.html
- https://control.com/forums/threads/inter-frame-delay-and-inter-chara-delay-in-modbus-rtu.29414/post-29414
- https://www.ti.com/product/SN65HVD230
- https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/other/8390/1/tja1050.pdf
- https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_host.html
- https://www.analog.com/en/products/max3421e.html
- https://github.com/sui77/rc-switch
- https://www.ti.com/product/CC1101
- https://oe2.open-electronics.org/?p=47692
- https://nxp.com/docs/en/data-sheet/MFRC522.pdf?pspll=1
- https://www.nxp.com/products/PN5321A3HN
- https://www.nxp.com.cn/docs/en/nxp/application-notes/AN133910.pdf
- https://www.farnell.com/datasheets/2795353.pdf
- https://www.taoglas.com/specifications/300115B000098A_Taoglas.pdf
- https://www.ezurio.com/resources/white-papers/fcc-guidance-on-transmitter-modules
- https://www.we-online.com/files/pdf1/modulintegration_eurofins.pdf
- https://radiocrafts.com/uploads/WP009_RED_Directive_Implementation.pdf
- https://eur-lex.europa.eu/eli/reg_del/2022/30/oj
- https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R2444 (2022/30 applies from 1 August 2025)
- https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R0339 (2022/30 repealed from 11 December 2027)
- https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025D0138 (EN 18031 restrictions)
- https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act (CRA reporting from 11 September 2026)
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/subject-group-ECFR2f2e5828339709e/section-15.247 (US915 dwell time)
- https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/us915/ (dwell time per channel group)
- https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32/api-reference/protocols/mbedtls.html (Mbed TLS heap table)
- https://www.hoperf.com/modules/lora/RFM95W.html
- https://www.hoperf.com/modules/lora/RFM96W.html
- https://www.hoperf.com/modules/lora/RFM98W.html
- https://www.hoperf.com/modules/rf_transceiver/RFM69HCW.html
- https://raw.githubusercontent.com/knolleary/pubsubclient/master/README.md
