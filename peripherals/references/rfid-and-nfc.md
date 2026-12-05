# RFID and NFC readers

Use this file when a design reads or writes contactless cards, key fobs, stickers or animal tags: choosing between LF 125 / 134.2 kHz and HF 13.56 MHz, picking a tag type with the right security, choosing a reader IC or module, designing and matching a 13.56 MHz loop antenna or an LF coil, wiring MFRC522, PN532 or LF modules to an MCU, laying out the RF part of the board, sending card data to an access panel (Wiegand, OSDP), and writing the card-detection firmware. The calculator for loop inductance, Q, the EMC filter, the matching network and LF tuning is `peripherals/scripts/rfid_antenna.py`. The short NFC entry and the other radios are in `peripherals/references/communication-modules.md`; RS-485 electrical rules and level shifting in `electronics-fundamentals/references/digital-interfaces.md`; CE, FCC and the technical file in `pcb-design/references/compliance-ce-fcc.md`; emission testing in `pcb-design/references/emc-design-and-precompliance.md`; key storage and backend verification in `iot-systems/references/security-and-provisioning.md`; MCU pin choices in `microcontrollers/references/esp-family.md`, `microcontrollers/references/stm32.md`, `microcontrollers/references/rp2040-rp2350.md` and `microcontrollers/references/avr-and-arduino.md`. Antenna and matching design for 13.56 MHz and 125 kHz readers is in `peripherals/references/rfid-antenna-design.md`.

Markers: **(computed)** is derived here from the cited numbers; **(common practice)** is how designers usually work without a datasheet or standard behind it; **(unverified: reason)** could not be checked against a primary source in October 2026.

## Quick rules

- Choose the tag first, then the reader. ISO 14443 A only (MIFARE, NTAG): almost any HF reader. ISO 15693 (ICODE, longer range) or ISO 14443 B: not MFRC522 and not PN532.
- MFRC522 is end of life and not recommended for new designs; NXP names the CLRC663 plus as its successor. PN532 is not recommended for new designs; NXP names the PN7160. Both are fine for prototypes.
- A UID is not a secret. Anyone can read it, and some tags offer random IDs on purpose. Never open a door or grant credit on the UID alone.
- MIFARE Classic Crypto1 does not protect data; NXP marks MIFARE Classic EV1 not recommended for new designs. For security use MIFARE DESFire EV3 (AES-128) or NTAG 424 DNA (AES-128, SUN authentication) with per-card keys and server-side checks.
- Change factory keys before deployment; NTAG 424 DNA examples run with all-zero factory keys (NXP AN12196).
- The host side of MFRC522, PN532 and PN5180 is a 3.3 V (or 1.8 V) interface: level-shift from a 5 V Arduino. ST25R39xx and TRF7970A accept I/O supplies up to 5.5 V.
- No copper pour inside or under the loop on any layer. Keep batteries, displays, large ground planes and metal away; on metal, add a ferrite sheet that covers the whole antenna (AN13219).
- Battery readers: use low-power card detection (CLRC663 plus, PN5180, ST25R) instead of polling with the field on. AN11783's example: about 5 mA average polling versus about 17 µA with LPCD.
- Access control: prefer OSDP with Secure Channel over Wiegand. Wiegand is one-way and unencrypted.
- LF EM4100-class tags carry only a fixed 40-bit ID with parity. The EM4095 front end needs a 4.1–5.5 V supply and its DEMOD_OUT swings to 0.9 × VDD: divide it down for a 3.3 V MCU.
- Identify NXP tag types with GET_VERSION, not ATQA/SAK alone (NXP AN10833).
- A 13.56 MHz reader is a radio: FCC 15.225 and ETSI EN 300 330 limits apply, plus the CE/FCC process in `pcb-design/references/compliance-ce-fcc.md`.
- Antenna size, inductance, Q, EMC filter, matching, RX path, measuring and LF coils: `peripherals/references/rfid-antenna-design.md`.

## 1. How RFID works

The reader drives a current through a loop antenna. The tag's coil sits in the reader's magnetic field, so the two coils form a loosely coupled transformer. The tag rectifies the induced voltage for its power and talks back by switching a load across its own coil: the reader sees its antenna current change. This is load modulation.

At these frequencies the tag is deep inside the near field. The boundary is about λ/2π: 3.5 m at 13.56 MHz and 382 m at 125 kHz (computed). Coupling is magnetic, not radiated. On the axis of a circular loop of radius r carrying N × I, the field at distance x is H = N·I·r² / (2·(r² + x²)^1.5) (Biot–Savart, textbook). Beyond x ≈ r it falls with roughly the third power of distance: a 20 mm radius loop gives about 9% of its centre field at 40 mm (computed). That is why doubling the read distance takes far more than double the power.

| Band | Frequency | Typical tags | Coupling | Reach (sources) |
|---|---|---|---|---|
| LF | 125 kHz; 134.2 kHz for animals | EM4100 / EM4200, EM4305, HID Prox, ISO 11784/11785 | Inductive | EM4095 demo board about 11 cm (EM AN404) |
| HF | 13.56 MHz | ISO 14443 A/B (MIFARE, NTAG, DESFire), ISO 15693 (ICODE), FeliCa, NFC | Inductive | ISO 14443 up to about 100 mm (MIFARE Classic EV1 page); ISO 15693 up to 1.5 m with large antennas (ICODE SLIX2 page); phones a few cm (NFC Forum) |
| UHF | 860–960 MHz | EPC Gen2 (GS1) | Far field | Metres; needs a UHF reader IC and an RF antenna, outside this file |

**Subcarrier.** In ISO 14443 A the card modulates at 13.56 MHz / 16 = 847.5 kHz (MFRC522 datasheet, table 4; frequency computed). The reader filters these sidebands out of its much stronger carrier. NXP puts the EMC filter cut-off above 14.4 MHz so the upper sideband passes (AN13219).

**Reader to card.** ISO 14443 A uses 100% ASK with modified Miller coding at 106–848 kbit/s; card to reader uses subcarrier load modulation, Manchester at 106 kbit/s and BPSK above (MFRC522 datasheet, table 4). ISO 15693 runs at up to 53 kbit/s (ST25R3916 page, ICODE SLIX2 page).

**What limits range:** the minimum field a tag needs (ISO 14443 operating range 1.5–7.5 A/m, AN11019 and AN13219), the reader's TX power and supply, antenna size relative to distance, the tag antenna size (small stickers and key fobs read shorter), metal and detuning nearby, receiver noise, and the regulatory field limit (section 11).

## 2. Standards and tag types

| Standard | Title / role (official abstract) | Notes |
|---|---|---|
| ISO/IEC 14443-2:2020 | RF power and signal interface between PCD (reader) and PICC (card) | Does not cover field generation or exposure rules |
| ISO/IEC 14443-3:2018 | Initialization and anticollision: REQA/ATQA, selecting one card among several | Flagged "to be revised" by ISO |
| ISO/IEC 14443-4:2018 | Half-duplex block transmission protocol, Type A and B | Used by DESFire, NTAG 424 DNA, payment cards |
| ISO/IEC 15693-3:2026 | Vicinity cards: anticollision and transmission protocol | Replaced the 2019 edition |
| ISO 11784:2024 / ISO 11785:2026 | Animal RFID: code structure / technical concept | 11784 covers the code, not the transmission |
| GS1 EPC UHF Gen2 | 860–960 MHz air interface, passive tags | v2 current per GS1 |

**NFC Forum tag types** (NFC Forum specifications page):

| Type | Based on | Example tags |
|---|---|---|
| Type 2 | NFC-A (ISO 14443 A) | NTAG213/215/216 |
| Type 4 | ISO-DEP over NFC-A or NFC-B, compatible with ISO/IEC 14443 | NTAG 424 DNA, DESFire EV3 |
| Type 5 | NFC-V (ISO 15693) | ICODE SLIX2 |
| Type 3 | NFC-F, compatible with JIS X 6319-4 (FeliCa) | FeliCa cards |
| Type 1 | NFC-A | Features removed from the NFC Forum Release 2021 specifications |

**EM4100 / EM4102 format (125 kHz, read-only).** EM's EM4200 replaces EM4100/4102 directly and is fully compatible with their protocol. Its datasheet defines the EM4100-compatible 64-bit frame:

| Field | Bits |
|---|---|
| Header | 9 × "1" (cannot occur in the data that follows) |
| Data | 10 rows × (4 data bits + 1 even row parity) = 40 data bits |
| Column parity | 4 bits |
| Stop | 1 × "0" |

The first 8 data bits are a customer or version ID, the remaining 32 the ID number (EM4200 datasheet). The EM4100-compatible modes are Manchester at RF/64 (64 carrier cycles per bit) and PSK at RF/16. At 125 kHz, RF/64 is 1953 bit/s and one frame takes 32.8 ms (computed). The tag repeats the frame as long as it is in the field. There is no secret in it: any device that sends the same bit stream is accepted.

**T5577.** Microchip's ATA5577 is a writable LF tag widely used to imitate EM4100-class tags (unverified: Microchip's datasheet server refuses automated access). Treat every 125 kHz read-only ID as copyable.

**HID Prox.** HID's public white paper says only that 125 kHz Prox and 13.56 MHz iCLASS cards carry the same data formats. The open 26-bit format H10301 is 1 even parity bit, 8-bit facility code, 16-bit card number, 1 odd parity bit. The leading parity covers the first 12 data bits, the trailing parity the last 12. HID does not restrict duplicate card numbers in this open format. The RF protocol of HID Prox is not public; this file does not cover it.

**Animal tags.** Animal transponders follow ISO 11784 (code) and ISO 11785 (technical concept). TI lists its TMS3705 LF base station under ISO 11785; the transponder replies in FSK at 134.2 kHz (low bit) and 123 kHz (high bit). EM4305 offers ISO FDX-B mode with biphase coding at RF/32 and a 128-bit payload (EM4205/4305 datasheet). FDX-B tags are read at 134.2 kHz (unverified: the ISO 11785 text is sold and its ISO page gives no figures).

## 3. Tags: memory, UID and security

| Tag | Air interface / NFC type | UID | User memory | Security features | NXP status |
|---|---|---|---|---|---|
| MIFARE Classic EV1 1K / 4K | ISO 14443 A, 106 kbit/s | Unique serial number (length not stated on the page) | 1K: 16 sectors × 4 blocks × 16 bytes; 4K variant | Crypto1, 2 keys per sector: broken, no security | Not recommended for new designs; NXP points to DESFire Light |
| MIFARE Ultralight EV1 | ISO 14443 A | 7 bytes | 48 or 128 bytes | 32-bit password, ECC originality signature, three 24-bit counters | Active |
| NTAG213 / 215 / 216 | NFC Forum Type 2 | 7 bytes | 144 / 504 / 888 bytes | 32-bit password with optional attempt limit, ECC originality signature, NFC counter | Active |
| NTAG 424 DNA | NFC Forum Type 4, ISO 14443 A | Random ID and encrypted UID options | 416 bytes: 32-byte CC, 256-byte NDEF file, 128-byte protected file | AES-128 (or LRP), SUN message per tap, 3-pass mutual authentication, CC EAL4 | Active |
| MIFARE DESFire EV3 | ISO 14443-4 Type A, NFC Type 4 | 7 bytes, or 4-byte random ID | 2, 4, 8 or 16 KB | AES-128, 2K3DES, 3K3DES; transaction MAC; SDM/SUN; proximity check against relay; CC EAL5+ | Active |
| ICODE SLIX2 | ISO 15693, NFC Forum Type 5 | 8 bytes | 320 bytes (80 blocks × 4 bytes) | 32-bit passwords (read, write, privacy, destroy), 32-byte originality signature | Active |
| EM4200 (EM4100 replacement) | 100–150 kHz | 40-bit ID in a 64-bit frame (64/96/128-bit ROM options) | None (laser ROM) | None | EM product page |
| EM4205 / EM4305 | 100–150 kHz, ISO 11784/11785 FDX-B | 32-bit UID (word 1) | 512-bit EEPROM, 16 × 32-bit words | 32-bit password | EM product page |

MIFARE DESFire EV2 is the previous generation: NXP's EV3 page lists a backward-compatibility mode to EV2, EV1 and D40, and its comparison table shows EV2 without SUN or the transaction timer. Use EV3 for new work.

**Security guidance (no attack details).**

- An identifier is not an authenticator. The UID, the EM4100 ID and the Wiegand number are all public. Combine the card with a cryptographic check, a PIN or a backend decision.
- Use tags with mutual authentication (DESFire EV3) or with a per-tap cryptographic message (NTAG 424 DNA SUN). For SUN the tag mirrors the UID and a read counter into the NDEF URL and appends a truncated AES-128 CMAC; the backend derives session keys, recomputes the MAC and rejects counters that do not increase (AN12196).
- Diversify keys per card so one extracted card key does not open the whole system, and keep master keys in a backend or a secure element, not in reader firmware (common practice).
- NTAG21x and Ultralight passwords stop casual overwriting only: PWD_AUTH carries the 4-byte password in the frame (NTAG21x datasheet), so anyone listening can learn it.
- The ECC originality signature proves the chip came from NXP; it does not authenticate the card holder.
- Random-ID cards (DESFire EV3, NTAG 424 DNA options) and phones change their UID between reads: design the identification around the application key, not the UID.

## 4. Reader ICs and modules

| Part | Status (vendor page, Oct 2026) | Protocols | Host interface | Supply / host I/O | TX drive | LPCD / card emulation / ISO 15693 | LCSC |
|---|---|---|---|---|---|---|---|
| NXP MFRC522 | End of life, not for new designs; successor CLRC663 plus | ISO 14443 A, MIFARE, NTAG; 106–848 kBd | SPI 10 Mbit/s MSB first; I2C to 3.4 Mbit/s; UART to 1228.8 kBd | AVDD = DVDD = TVDD 2.5–3.6 V; PVDD 1.6–3.6 V; below 3 V less range | TVDD 60 mA typ, 100 mA max (CW, 40 Ω antenna) | No LPCD (RF level detector in soft power-down, 10 µA max); reader only; no 15693 | not checked |
| NXP PN532 | Not recommended for new designs; successor PN7160 | ISO 14443 A/B (B: layers 2–3, anticollision in host), FeliCa, NFCIP-1 P2P | HSU 115200, I2C 400 kHz (0x48/0x49), SPI 5 MHz LSB first | VBAT 2.7–5.5 V; PVDD 1.6–3.6 V | TVDD 60 mA typ at 5 V, 150 mA max | No LPCD; MIFARE Classic 1K/4K and FeliCa card emulation; no 15693 | not checked |
| NXP PN5180 | Active | ISO 14443 A/B to 848 kbit/s, FeliCa, ISO 15693, ISO 18000-3M3, NFC-IP1/2 | SPI 7 Mbit/s, mode 0, BUSY handshake | VBAT 2.7–5.5 V; TVDD 2.7–5.5 V; PVDD 1.65–1.95 or 2.7–3.6 V | 180 mA typ, 250 mA max (300 mA limiting) | LPCD (wake counter 1–2690 ms); 14443 A card emulation; 15693 yes | not checked |
| NXP CLRC663 plus (CLRC66303) | Active | ISO 14443 A/B, FeliCa, ISO 15693, ICODE ILT, 18092 passive initiator | SPI 10 Mbit/s MSB first; I2C to 1 MBd; UART to 1228.8 kBd | VDD, PVDD, TVDD 2.5–5.5 V (PVDD ≤ VDD) | 180 mA typ, 350 mA max (500 mA limiting) | LPCD (AN11783); reader only; 15693 yes | not checked |
| ST ST25R3911B | Active (AQFT, ASWB); AQWT NRND | ISO 14443 A/B, ISO 15693, FeliCa, NFCIP-1 | SPI 6 Mbit/s | 2.4–5.5 V; I/O 1.65–5.5 V | Up to 1.4 W differential | Capacitive and inductive wake-up, antenna tuning; active target only; 15693 yes | not checked |
| ST ST25R3916 | Active (AQET, BWLT); AQWT NRND | NFC-A/B to 848 kbit/s, NFC-F, NFC-V to 53 kbit/s, ISO 18092 | SPI 10 Mbit/s; I2C to 3.4 Mbit/s | 2.6–5.5 V (2.4 V from −20 °C); I/O 1.65–5.5 V | Driver about 2 Ω with all segments on | Capacitive and inductive LPCD, AAT; NFC-A and NFC-F card emulation; 15693 yes | not checked |
| TI TRF7970A | Active | ISO 14443 A/B, ISO 15693, ISO 18000-3, FeliCa, NFCIP-1/2 | SPI ≤ 10 MHz (TI recommends 2 MHz) or parallel | VIN 2.7–5.5 V; VDD_I/O 1.8 V–VIN | 100 / 200 mW into 50 Ω at 5 V; 33 / 70 mW at 3 V | Power-down < 1 µA; 14443 A/B card emulation at 106 kbit/s; 15693 yes | not checked |
| EM Microelectronic EM4095 | Not stated on page | LF 100–150 kHz, AM (OOK) to tag, AM demodulation | Pins: SHD, MOD, DEMOD_OUT, RDY/CLK | VDD 4.1–5.5 V | 250 mA peak antenna current recommended (300 mA absolute max) | PLL tracks antenna resonance; sleep 1 µA typ | not checked |
| RDM6300 module | Hobby 125 kHz module | EM4100-class read | UART (unverified) | 5 V (unverified) | — | — | not checked |
| Fudan FM17522 / FM17550 | (unverified: no Fudan datasheet reachable; the FMSH site lists only an HF reader-chip category) | — | — | — | — | — | not checked |

The CLRC663 plus is LCSC C961490 (product page checked October 2026; the generator's `NfcReader` block and `kicad-generator/templates/esp32-c3-rfid` use it with a full antenna network). For the other parts the LCSC search page returned no results to the fetch tool, so no C-number was checked: search lcsc.com for the exact manufacturer part number (MFRC52202HN1, PN5321A3HN/C106, PN5180A0HN/C3, ST25R3916-AQET, TRF7970ARHBR, EM4095) and check stock.

**Choosing:**

- New product reading NFC tags and phones: PN5180, CLRC663 plus or ST25R3916. Add LPCD for battery power.
- Card emulation or P2P needed: PN5180 (14443 A emulation), ST25R3916 (NFC-A/F emulation), TRF7970A, or the PN7160 NFC controller NXP suggests in place of PN532.
- ISO 15693 labels at longer range: CLRC663 plus, PN5180, ST25R39xx or TRF7970A with a larger antenna.
- Cheap prototype with MIFARE / NTAG only: an MFRC522 board, knowing the part is end of life.
- 125 kHz badges: EM4095 with your own coil, or a module. Remember the IDs are copyable.

**Reader software.** NXP's NFC Reader Library (v07.18.00 downloads for PN5180, CLRC663, PN7462, PN5190; NXP account needed) supports PN5190, CLRC663 plus, PN5180 and the PN74 / PN76 families, not MFRC522 or PN532. NXP stops maintaining its P2P part from 2024. The Arduino MFRC522 library (miguelbalboa/rfid) is feature-frozen, SPI only, works with MIFARE Classic, partly with Ultralight and NTAG, not with DESFire or AES cards. Its README points to RFID_MFRC522v2 for further work. For ST25R parts use ST's own driver package from the product page.

## 6. Wiring

### 6.1 MFRC522 board (SPI)

The MFRC522 chooses its interface from the I2C and EA pins at reset: SPI is I2C = 0, EA = 1. In I2C mode with EA low the address is 0101 plus three configurable bits, 0x28–0x2F (7-bit, computed). Common RC522 boards are wired for SPI. SPI: MSB first, up to 10 Mbit/s, data stable on the rising edge and changed on the falling edge, which is mode 0 (computed). Address byte: bit 7 = 1 for read, bits 6–1 the register, bit 0 = 0. The host pins run from PVDD (1.6–3.6 V); none are listed as 5 V tolerant in the datasheet sections read (unverified: the limiting-values table lies beyond the part of the PDF the fetch tool returns). Board pin labels below are the usual silk-screen names (common practice).

| RC522 board | ESP32 (ESP-IDF / Arduino) | Arduino Uno (5 V) | STM32 (HAL, NUCLEO-64 F0) | RP2040 (Pico SDK) |
|---|---|---|---|---|
| 3.3V | 3V3 | 3.3 V pin (board draws up to about 100 mA in the field) | 3V3 | 3V3(OUT) |
| GND | GND | GND | GND | GND |
| SDA (NSS) | GPIO5 (SPI3 CS0) | D10 via level shifter | PB6 (D10) | GP17 (SPI0 CSn) |
| SCK | GPIO18 | D13 via level shifter | PA5 (SPI1_SCK) | GP18 |
| MOSI | GPIO23 | D11 via level shifter | PA7 (SPI1_MOSI) | GP19 |
| MISO | GPIO19 | D12 (3.3 V output is read as high by a 5 V AVR: common practice) | PA6 (SPI1_MISO) | GP16 |
| RST (NRSTPD) | any GPIO, e.g. GPIO27 | D9 via level shifter | any GPIO | any GPIO, e.g. GP20 |
| IRQ | optional, any GPIO | optional | optional EXTI pin | optional |

ESP32 pins are the SPI3 IO_MUX set (ESP-IDF docs) and the Arduino-ESP32 defaults. Pico pins are the pico-sdk `PICO_DEFAULT_SPI_*` values. NUCLEO pins follow UM1724 table 11. NRSTPD low is hard power-down (5 µA max), so drive it high to run.

### 6.2 PN532 board

Select the interface with I0/I1: HSU 0/0, I2C 1/0, SPI 0/1 (PN532 user manual). Boards expose these as switches or jumpers (common practice).

| Interface | Settings (UM0701-02) | ESP32 | Arduino Uno | STM32 | RP2040 |
|---|---|---|---|---|---|
| I2C | 7-bit address 0x24 (0x48 write / 0x49 read in NXP's 8-bit form), up to 400 kHz; poll the status byte RDY bit or wait for P70_IRQ low | SDA GPIO21, SCL GPIO22 | A4 / A5 via a BSS138 shifter unless the board has one | I2C1, e.g. PB9 / PB8 | GP4 / GP5 (I2C0) |
| SPI | LSB first, mode 0, up to 5 MHz; first byte 0x01 write, 0x02 status, 0x03 read | `SPI_DEVICE_BIT_LSBFIRST` flag (ESP-IDF) | `SPISettings(1000000, LSBFIRST, SPI_MODE0)` | `SPI_FIRSTBIT_LSB` | The PL022 is MSB first only: reverse bits in software or use I2C |
| HSU (UART) | 115200 8N1; frames 00 00 FF LEN LCS D4 ... DCS 00; ACK 00 00 FF 00 FF 00 | any UART | SoftwareSerial at 115200 is unreliable (common practice): use I2C | USART | UART0 GP0 / GP1 |

The PN532 runs from VBAT 2.7–5.5 V with an internal regulator, but its host pins are referenced to PVDD (1.6–3.6 V). Whether a given board shifts levels depends on its schematic: check it before connecting 5 V logic. Also wire RSTPD_N (hard power-down about 1 µA) so firmware can reset a stuck chip.

### 6.3 LF modules and EM4095

- **RDM6300-type modules:** sellers list a 5 V supply and a UART TX at 9600 baud. Each frame is 0x02, ten ASCII hex characters (the 40-bit ID), two ASCII hex checksum characters, 0x03 (unverified: the maker's wiki refuses automated access). Connect only module TX to MCU RX: ESP32 any free GPIO (for example GPIO4) through a 1 kΩ / 2 kΩ divider; RP2040 GP1 through the divider; STM32 a USART RX pin (FT pins take 5 V, check the datasheet); Arduino Uno a hardware or SoftwareSerial RX directly. Keep the coil away from the module's own electronics and from metal.
- **EM4095:** VDD 4.1–5.5 V. SHD high is sleep and must be high at power-up; pull it low to start, and wait 25 ms typ (35 ms max) for the PLL. MOD high stops the field for writing; tie it to VSS for read-only use. RDY/CLK outputs the carrier clock once the PLL locks. DEMOD_OUT is the demodulated tag data at 0.9 × VDD high: divide it for 3.3 V MCUs and capture edges with a timer to decode Manchester (EM4095 datasheet).

## 7. PCB layout

From NXP AN11740 (PN5180) and AN5276 / AN13219 where noted; the rest is common practice.

- Keep TX1/TX2 to the EMC filter as short as possible, and the ground path from TVSS to the C0 capacitors short (AN11740).
- Put the block capacitors right at the VDD pins, TVDD first (AN11740).
- Use a solid ground plane on an inner layer under the IC and filter (AN11740), and stop it well before the antenna (common practice).
- C0G/NP0 for C0, C1, C2, antenna and crystal capacitors (AN11740).
- Route TX1/TX2, the A/B filter halves and the matching halves as mirror images (common practice; NXP splits every part into A/B pairs).
- Put C1, C2 and RQ next to the antenna feed; keep the antenna feed lines short and close together (common practice). ST warns that a long antenna electrical length adds self-resonances and emissions (AN5276).
- No copper pour, ground fill or traces inside or under the loop on any layer (common practice). Place the antenna away from batteries, displays and large ground planes (AN5276).
- Keep the antenna self-resonance above 25 MHz: avoid wide traces and closely stacked turns that add capacitance (AN13219).
- 27.12 MHz crystal: right at OSCIN/OSCOUT, short traces, load capacitors per the crystal's CL, ground under it, no fast signals nearby (common practice). FCC 15.225 asks for ±0.01% carrier tolerance over −20 °C to +50 °C.
- RX resistors at the tap point, and the RX trace away from TX traces (common practice).
- Keep two reader antennas, an LF coil, a Qi coil or a speaker away from the loop; if two readers must sit together, take turns with the field (common practice).
- Plan the antenna area and the mechanical stack (overlay, ferrite, metal) before layout, because they set L and the match (AN13219).

## 8. Access-control outputs

**Wiegand.** The SIA standard AC-01 (1996) defines the reader-to-panel interface, but its public page gives no electrical values, and its sponsoring subcommittee is disbanded. HID describes three wires: Data 0 (usually green), Data 1 (usually white) and Data Return (usually black). Zeros are sent on Data 0 and ones on Data 1, and the reader passes card data on without checking it. The idle-high lines, pulse widths and voltages used in practice are (unverified: SIA AC-01 text is sold; the public page omits them). The open 26-bit format is in section 2.

```c
/* Build an H10301 26-bit frame: even parity over the first 12 data bits, odd over the last 12. */
#include <stdint.h>
static int parity12(uint32_t v) { int p = 0; for (int i = 0; i < 12; i++) p ^= (v >> i) & 1; return p; }

uint32_t wiegand26(uint8_t facility, uint16_t card)
{
    uint32_t data = ((uint32_t)facility << 16) | card;        /* 24 data bits */
    uint32_t hi = data >> 12, lo = data & 0xFFF;
    uint32_t even = parity12(hi);                             /* makes the first 13 bits even */
    uint32_t odd = parity12(lo) ^ 1;                          /* makes the last 13 bits odd */
    return (even << 25) | (data << 1) | odd;                  /* send bit 25 first */
}
```

**OSDP.** SIA's Open Supervised Device Protocol connects readers and panels over two wires, multidrop, with bidirectional messages, supervised wiring and Secure Channel AES-128 encryption. It is published as IEC 60839-11-5:2020, the current SIA release is v2.2.2 (October 2024), and SIA runs an OSDP Verified conformance program. The physical layer is RS-485 half duplex (unverified: the SIA page says only "2 wires"; the specification is sold). For new products choose OSDP with Secure Channel: it encrypts, detects cut or swapped wiring, lets the panel drive the reader's LEDs and buzzer, and scales to many readers per bus. RS-485 termination and biasing: `electronics-fundamentals/references/digital-interfaces.md`.

## 9. Firmware

### 9.1 Card detection flow (ISO 14443 A)

1. Field on; wait for the card to power up.
2. REQA (0x26, a 7-bit short frame) wakes idle cards; WUPA (0x52) also wakes cards in HALT. A card answers ATQA (2 bytes; NTAG21x: 0x0044).
3. Anticollision at cascade level 1: 0x93 0x20 returns 4 bytes + BCC (XOR of the 4). If the first byte is the cascade tag 0x88, the UID continues.
4. SELECT: 0x93 0x70 + the 5 bytes + CRC_A; the card answers SAK. SAK bit 0x04 means "UID not complete": repeat at level 2 (0x95). SAK bit 0x20 means ISO 14443-4 support (AN10833).
5. Identify the IC: for NXP tags use GET_VERSION (0x60) rather than ATQA/SAK, which can collide and mislead (AN10833). MIFARE Classic 1K answers SAK 0x08, 4K 0x18 (AN10833).
6. ISO 14443-4 cards (DESFire, NTAG 424 DNA): RATS, then APDUs.
7. HLTA (0x50 0x00) when done, so the card does not answer REQA again.

Collisions with several cards in the field need bitwise anticollision. The NXP NFC Reader Library implements it; small readers often just report "more than one card" and retry (common practice).

### 9.2 Example: activation and NTAG read

```c
#include <stdbool.h>
#include <stdint.h>
#include <string.h>

/* Supplied by the reader-IC driver. Sends tx_bits bits (a partial last byte is allowed),
 * appends and checks CRC_A when crc is true, and returns the number of received bits
 * (without CRC) or a negative value on timeout/error. On the MFRC522 this wraps the
 * Transceive command with FIFODataReg (09h) and BitFramingReg (0Dh). */
int  pcd_transceive(const uint8_t *tx, unsigned tx_bits, uint8_t *rx, unsigned rx_len, bool crc);
bool pcd_collision(void);            /* MFRC522: CollReg (0Eh) reports a collision */

typedef struct { uint8_t uid[10]; uint8_t len; uint8_t sak; uint16_t atqa; } card_t;

enum { REQA = 0x26, WUPA = 0x52, CASCADE_TAG = 0x88, SAK_MORE = 0x04 };
/* Cascade levels 1-3: 0x93, 0x95, 0x97; level 3 only for 10-byte UIDs (NXP AN10927 section 2) */
static const uint8_t SEL[3] = { 0x93, 0x95, 0x97 };

int card_activate(card_t *c, bool include_halted)
{
    uint8_t rx[16];
    uint8_t cmd = include_halted ? WUPA : REQA;
    if (pcd_transceive(&cmd, 7, rx, sizeof rx, false) != 16) return -1;   /* no card */
    c->atqa = (uint16_t)(rx[0] | (rx[1] << 8));
    c->len = 0;
    for (int lvl = 0; lvl < 3; lvl++) {
        uint8_t ac[2] = { SEL[lvl], 0x20 };                    /* NVB 0x20: no UID bits known */
        if (pcd_transceive(ac, 16, rx, 5, false) != 40 || pcd_collision()) return -2;
        if ((rx[0] ^ rx[1] ^ rx[2] ^ rx[3]) != rx[4]) return -3;          /* BCC */
        uint8_t sel[7] = { SEL[lvl], 0x70, rx[0], rx[1], rx[2], rx[3], rx[4] };
        uint8_t sak;
        if (pcd_transceive(sel, 56, &sak, 1, true) != 8) return -4;
        bool more = (sak & SAK_MORE) != 0;
        if (more && rx[0] != CASCADE_TAG) return -5;
        memcpy(&c->uid[c->len], more ? &rx[1] : &rx[0], more ? 3 : 4);
        c->len += more ? 3 : 4;
        if (!more) { c->sak = sak; return 0; }
    }
    return -6;
}

/* NTAG21x: READ (0x30) returns 16 bytes = 4 pages; page 3 is the capability container. */
int ntag_read4(uint8_t page, uint8_t out[16])
{
    uint8_t cmd[2] = { 0x30, page };
    return pcd_transceive(cmd, 16, out, 16, true) == 128 ? 0 : -1;  /* 4-bit NAK: bad page or protected */
}

int ntag_ndef_area(uint16_t *bytes)
{
    uint8_t p[16];
    if (ntag_read4(3, p) != 0 || p[0] != 0xE1) return -1;     /* CC magic; NTAG213 CC = E1 10 12 00 */
    *bytes = (uint16_t)p[2] * 8;                              /* 0x12 x 8 = 144 bytes on NTAG213 (computed) */
    return 0;                                                 /* NDEF TLVs start at page 4 */
}
```

Then parse the TLVs from page 4 with an NDEF library. For protected NTAG areas send PWD_AUTH (0x1B + 4 bytes) and compare the 2-byte PACK. The protection pages sit at 0x29–0x2C (NTAG213), 0x83–0x86 (NTAG215) and 0xE3–0xE6 (NTAG216): AUTH0, ACCESS, PWD, PACK (NTAG21x datasheet). Write with WRITE (0xA2 + page + 4 bytes) and expect the 4-bit ACK 0xA. Allow 5 ms timeouts for most commands and 10 ms for writes.

### 9.3 DESFire EV3 AES authentication (high level)

Activate the card to ISO 14443-4, select the application by its AID, then run the AES-128 three-pass mutual authentication with the application key. Both sides prove knowledge of the key with fresh random numbers and derive session keys. Later commands carry a MAC or full encryption as the file settings require. Keep keys per card (diversified) and never ship a master key in a reader that can be stolen; use a secure access module or let the backend do the cryptography (common practice). Use the NXP NFC Reader Library or another maintained stack; do not write the cryptography yourself.

### 9.4 Low-power detection and polling

- Average current of polling with the field on: I_avg = (I_on × t_on + I_sleep × t_sleep) / (t_on + t_sleep). Example: 150 mA for 10 ms every 300 ms is about 5 mA, roughly 120 mAh per day (computed): too much for a battery.
- CLRC663 plus LPCD: the chip sleeps on its own timer, sends a microsecond RF pulse, compares the I/Q result with a calibrated reference and interrupts the host only on a change. AN11783: about 17 µA average against about 5 mA polling, RF-on time 3–10 µs, standby 300–1000 ms for battery readers. Recalibrate when temperature or surroundings change; the host interface is off during LPCD.
- ST25R39xx: capacitive and inductive wake-up with an RC oscillator and wake-up timer. PN5180: LPCD with a wake-up counter of 1–2690 ms.
- Detection range of LPCD is shorter than full polling; tune the threshold against false wake-ups (AN11783).
- MFRC522 and PN532 have no LPCD: cut their power or hold them in hard power-down between polls (MFRC522 5 µA max; PN532 about 1 µA typ).

## 10. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| MFRC522 VersionReg (37h) reads 0x00 or 0xFF | Wiring, CS, SPI mode, RST held low (hard power-down), 3.3 V missing | Check NRSTPD high, mode 0, MSB first, the address-byte format, and the supply |
| PN532 never answers on SPI | Bit order MSB first | Set LSB first; on RP2040 reverse bits in software or use I2C |
| PN532 silent on I2C | Address 0x48 used as 7-bit, interface pins set for HSU, response read too early | Use 0x24; set I0/I1 = 1/0; wait for RDY or IRQ before reading |
| Reads only at 1–2 cm | Detuned antenna (metal, ground pour, enclosure), supply below 3 V on MFRC522, clone board with poor matching | Measure the impedance in the housing and re-match; keep copper out of the loop |
| Works on the bench, fails in the enclosure | Metal or batteries near the antenna | Ferrite covering the antenna, re-measure, re-match (AN13219) |
| IC hot, TVDD current above the limit with a phone on it | Match too low-impedance, symmetric tuning without DPC | Raise the target impedance, use asymmetric tuning or DPC, verify with a card present |
| UID changes on every read | Random-ID card or a phone | Identify by application key, not UID |
| Reads cards, fails at 424/848 kbit/s | Q too high | Lower Q to 10–15 with RQ (AN11019) |
| Battery drains in days | Polling with the field on | LPCD or longer sleep (section 9.4) |
| 125 kHz: no data | Coil off-resonance, SHD left high, DEMOD_OUT not level-shifted, timer capture wrong | Check f0 with the C from `rfid_antenna.py lf`, drive SHD low, divide DEMOD_OUT, decode at RF/64 |
| 125 kHz: EM4095 hot, distorted | Antenna current above 250 mA | Add R_SER (AN404) |
| Radiated emissions at 27.12 / 40.68 MHz | EMC filter cut-off or L0 saturation, long antenna feed | Follow the vendor cut-off, use a higher-current L0, shorten feeds |
| Two readers interfere | Overlapping fields | Separate antennas or take turns with the field |

## 11. Regulatory notes

- **USA, 47 CFR 15.225:** in 13.553–13.567 MHz the field must not exceed 15,848 µV/m at 30 m (84 dBµV/m, computed). It is 334 µV/m in 13.410–13.553 and 13.567–13.710 MHz, and 106 µV/m in 13.110–13.410 and 13.710–14.010 MHz. Outside 13.110–14.010 MHz the general limits of 15.209 apply. Carrier tolerance is ±0.01% over −20 °C to +50 °C and 85–115% supply.
- **EU, ETSI EN 300 330 V2.1.1 (2017-02):** 13.553–13.567 MHz allows 42 dBµA/m at 10 m in general and 60 dBµA/m for RFID (including NFC) and EAS, with the Annex I spectrum mask. LF 119–135 kHz allows 66 dBµA/m at 10 m, falling 3 dB per octave above 119 kHz. Check the version cited in the Official Journal on the day you sign the declaration.
- A reader module with its own grant only covers the antenna and settings it was certified with. A custom antenna means your own radio testing. RED, FCC certification and the technical file: `pcb-design/references/compliance-ce-fcc.md`.

## Corrections to common advice

- "The RC522 board is fine on 5 V Arduino pins." The MFRC522 host interface runs from PVDD at 1.6–3.6 V and the datasheet does not list its pins as 5 V tolerant. Even the Arduino MFRC522 library README recommends a level shifter (MFRC522 datasheet; miguelbalboa/rfid README).
- "Reading the UID is enough for access control." UIDs are readable by anyone, and NXP sells cards with random IDs because the UID is a privacy leak. Authenticate with keys (DESFire EV3, NTAG 424 DNA pages).
- "MIFARE Classic with changed keys is secure." Crypto1 does not protect the data; NXP lists MIFARE Classic EV1 as not recommended for new designs and points to DESFire Light (NXP product page).
- "The MFRC522 is the standard reader for new products." NXP lists it as end of life and names the CLRC663 plus (NXP product page).
- "The PN532 I2C address is 0x48." 0x48 / 0x49 is the 8-bit write / read form in the user manual; the 7-bit address is 0x24 (UM0701-02; computed).
- "SPI is MSB first, so the PN532 needs no change." The PN532 SPI is LSB first (UM0701-02), and the RP2040 SPI cannot do LSB first (pico-sdk `spi_set_format`).
- "A ground plane under the antenna shields it." Metal lowers L and Q and detunes the antenna; use a ferrite sheet covering the whole antenna (AN13219).
- "EM4100 badges cannot be copied because the chip is read-only." The 64-bit frame holds only a fixed ID and parity bits (EM4200 datasheet), so anything that sends the same bits is accepted.
- "Wiegand is safe because it is wired." It is one-way and unencrypted; OSDP Secure Channel adds AES-128 and supervision (SIA OSDP page).

## Sources

- https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf
- https://www.nxp.com/products/MFRC52202HN1
- https://www.nxp.com/products/PN5321A3HN
- https://www.nxp.com/docs/en/nxp/data-sheets/PN532_C1.pdf
- https://www.nxp.com/docs/en/user-guide/141520.pdf
- https://www.nxp.com/products/PN5180
- https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf
- https://www.nxp.com/products/CLRC66303HN
- https://www.nxp.com/docs/en/data-sheet/CLRC663.pdf
- https://www.nxp.com/docs/en/application-note/AN11019.pdf
- https://www.nxp.com/docs/en/application-note/AN11783.pdf
- https://www.nxp.com/docs/en/application-note/AN10833.pdf
- https://www.nxp.com/docs/en/application-note/AN12196.pdf
- https://www.nxp.com/docs/en/application-note/AN10927.pdf
- https://www.nxp.com/products/NTAG213_215_216
- https://www.nxp.com/docs/en/data-sheet/NTAG213_215_216.pdf
- https://www.nxp.com/products/NTAG424DNA
- https://www.nxp.com/products/MF3DHx3
- https://www.nxp.com/products/MF1S50YYX_V1
- https://www.nxp.com/products/MF0ULX1
- https://www.nxp.com/products/SL2S2602
- https://www.nxp.com/design/design-center/software/rfid-developer-resources/nfc-reader-library:NFC-READER-LIBRARY
- https://www.st.com/en/nfc/st25r3916.html
- https://www.st.com/en/nfc/st25r3911b.html
- https://www.st.com/resource/en/datasheet/st25r3916.pdf
- https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf
- https://www.ti.com/product/TRF7970A
- https://www.ti.com/lit/ds/symlink/trf7970a.pdf
- https://www.ti.com/product/TMS3705
- https://www.emmicroelectronic.com/product/rf-reader-ics/em4095
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/em4095_ds.pdf
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4095-fs.pdf
- https://www.emmicroelectronic.com/product/lf-animal-access-ics/em4200
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/em4200_ds.pdf
- https://www.emmicroelectronic.com/product/lf-animal-access-ics/em4205-em4305
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4205-4305-DS-01.pdf
- https://www.hidglobal.com/sites/default/files/hid-understanding_card_data_formats-wp-en.pdf
- https://nfc-forum.org/build/specifications
- https://nfc-forum.org/learn/tag-types/
- https://www.iso.org/standard/73597.html
- https://www.iso.org/standard/73598.html
- https://www.iso.org/standard/73599.html
- https://www.iso.org/standard/90286.html
- https://www.iso.org/standard/25881.html
- https://www.iso.org/standard/19982.html
- https://www.gs1.org/standards/rfid/uhf-air-interface-protocol
- https://www.securityindustry.org/industry-standards/open-supervised-device-protocol/
- https://www.securityindustry.org/industry-standards/sia-ac-01-1996-10
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/subject-group-ECFR2f2e5828339709e/section-15.225
- https://www.etsi.org/deliver/etsi_en/300300_300399/300330/
- https://www.etsi.org/deliver/etsi_en/300300_300399/300330/02.01.01_60/en_300330v020101p.pdf
- https://github.com/miguelbalboa/rfid
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html
- https://raw.githubusercontent.com/espressif/esp-idf/master/components/esp_driver_spi/include/driver/spi_master.h
- https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/esp32/pins_arduino.h
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/boards/include/boards/pico.h
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/rp2_common/hardware_spi/include/hardware/spi.h
