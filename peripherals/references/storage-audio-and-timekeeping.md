# Storage, audio and timekeeping

Use this file to choose and wire external memory (SPI NOR flash, EEPROM, FRAM, microSD), sound parts (buzzers, I2S DACs, amplifiers, microphones, codecs, MP3 modules) and clocks (RTCs, backup cells, 32.768 kHz crystals, MCU RTCs, NTP, GPS PPS). Neighbouring topics: record layout, double-copy saves, wear arithmetic and power-fail handling in `embedded-firmware/references/persistence-and-power-fail.md`; non-blocking buzzer patterns and RTC + NTP code in `embedded-firmware/references/io-patterns.md` (sections 10 and 11); I2C/SPI pull-ups and level shifting in `electronics-fundamentals/references/digital-interfaces.md`; coin cells and supercaps as power sources in `electronics-fundamentals/references/power-and-batteries.md`; crystal routing in `pcb-design/references/stackups-and-routing.md`; chip specifics in `microcontrollers/references/esp-family.md`, `microcontrollers/references/stm32.md` and `microcontrollers/references/rp2040-rp2350.md`.

## Quick rules

- Settings that change rarely: MCU NVS/internal flash. Counters and state written every second: FRAM. Files and logs: SPI NOR with LittleFS, or microSD for large or removable data.
- SPI NOR erases in 4 KB sectors and endures 100k cycles per sector; write append-only and let LittleFS level wear. Do not use FAT on raw NOR without a wear-levelling layer.
- On W25Q "IQ"/"JQ" parts QE is fixed to 1, so /WP and /HOLD act as IO2/IO3; on "IM"/"JM" parts tie /WP and /HOLD high.
- EEPROM page writes wrap at the page boundary: split writes at page edges and poll for ACK after each page (5 ms max write cycle).
- FRAM writes at bus speed with no delay; reads also count toward its (huge) endurance.
- microSD is 3.3 V only. Pull CMD and DAT0-DAT3 up with 10 kΩ even in SPI mode. Add a card-detect switch and a load switch so firmware can power-cycle a stuck card. Socket circuit with pull-ups and card detect: the generator's `MicroSD` block (`kicad-generator/references/circuit-blocks-data-radio.md` section 20).
- Cards up to 32 GB ship FAT32, larger ones exFAT: use SdFat or FatFs with exFAT enabled, or reformat.
- FAT is not power-fail safe: sync files periodically and never start writes after a power-fail warning.
- Passive buzzers need a square wave; active buzzers need DC. Magnetic buzzers need a flyback diode; drive anything over about 10 mA through a transistor.
- For a speaker from an ESP32, use a MAX98357A (I2S in, 3.2 W into 4 Ω at 5 V, no MCLK). For line out, a PCM5102A (2.1 Vrms ground-centred, no DC-blocking caps, no MCLK).
- Class-D outputs are bridge-tied: never ground either speaker wire, never share speaker returns, never clip a mains-grounded scope probe ground onto an output.
- PAM8403 is NRND with an end-of-life notice (implementation 2026-07-22); do not design it in.
- Use an I2S MEMS microphone for audio; the ESP32 ADC is too noisy. ICS-43434 and MP34DT05-A are EOL/obsolete; SPH0645LM4H-B and SPK0838HT4H-1 are active.
- On small MCUs, play MP3 files with a DFPlayer Mini (microSD, 9600-baud UART commands).
- RTC choice: DS3231 (±2 ppm 0-40 °C) or RV-8803 (±3 ppm -40 to +85 °C) when the clock must stay right without network; RV-3028 (45 nA) for minimum backup current; PCF8563 or crystal RTCs only with regular NTP correction.
- DS1307 needs 4.5-5.5 V and does not run its I2C below 1.25 × VBAT; do not use it on 3.3 V boards.
- PCF8563 has no VBAT pin: battery backup needs an external diode-OR on VDD.
- Never charge a primary CR2032. Remove the charging resistor or diode on DS3231 "ZS-042" modules before fitting a CR2032.
- CR2032 life = usable capacity / average current: 235 mAh at 3 µA is about 9 years, about 7 after derating for cutoff voltage (computed).
- Size 32.768 kHz load capacitors as C1 = C2 = 2 × (CL − Cstray), with Cstray 2-5 pF; choose CL to match the oscillator (6-7 pF for low-drive MCU oscillators, 12.5 pF for DS1307).
- Keep RTC time in UTC; apply the time zone with a POSIX TZ string at display time.
- ESP32 has no battery-backed clock: add an external RTC with a cell if time must survive power loss.

## Part A: Storage

### A1. Selection table

| Medium | Typical sizes | Interface | Endurance | Write behaviour | Use for |
|---|---|---|---|---|---|
| MCU NVS / internal flash | KB in a partition | Internal | ~100k erase cycles | Sector erase, tens of ms | Settings, credentials |
| I2C/SPI EEPROM (24C/25C) | 2 Kbit-2 Mbit | I2C 400 kHz-1 MHz | 1M cycles | Page write, 5 ms | Calibration, small settings |
| FRAM (MB85RC, FM24) | 4 Kbit-4 Mbit | I2C 1 MHz, SPI | 10^12-10^14 | No delay | Counters, live state, event logs |
| SPI NOR flash (W25Q) | 2-32 MB | SPI/QSPI to 133 MHz | 100k per sector | 256 B program, 4 KB erase | Files, logs, assets, OTA images |
| microSD | 1-512 GB | SPI or SD 1/4-bit | Card dependent | Card controller, variable latency | Large logs, removable data, audio files |

### A2. SPI NOR flash (W25Q series)

| Part | Density | Notes |
|---|---|---|
| W25Q16JV | 16 Mbit (2 MB) | |
| W25Q32JV | 32 Mbit (4 MB) | |
| W25Q64JV | 64 Mbit (8 MB) | |
| W25Q128JV | 128 Mbit (16 MB) | W25Q128JVSIQ: SOIC-8 208 mil, 2.7-3.6 V, 133 MHz, LCSC C97521 |
| W25Q256JV | 256 Mbit (32 MB) | Above 16 MB needs 4-byte addressing (common practice) |

W25Q128JV facts (unverified: Winbond's datasheet host refuses automated reading, so none of this line was re-read in October 2026; check the datasheet of the exact part): 256-byte pages, 4 KB sectors, 32 KB and 64 KB blocks, minimum 100k program/erase cycles per sector, more than 20-year retention, power-down current under 1 µA typical, QE factory-fixed to 1 on "IQ" and "JQ" parts, 0 on "IM" and "JM". Typical timings: page program about 0.4 ms, 4 KB sector erase about 45 ms (400 ms max), 64 KB block erase about 150 ms, chip erase tens of seconds; check the AC table of the exact part. KiCad 10: `Package_SO:SOIC-8_5.3x5.3mm_P1.27mm` (208 mil SOIC; older KiCad libraries named it SOIC-8_5.23x5.23mm_P1.27mm), `Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4.3mm`.

Rules:

- Pull /CS up (10 kΩ) so the flash stays deselected during boot; tie /WP and /HOLD high on QE = 0 parts (pull-ups do no harm on QE = 1 parts) (common practice).
- 100 nF at VCC; above 50 MHz add 22-33 Ω at the SCK source (common practice).
- Use LittleFS (power-loss resilient, wear levelling; Arduino-ESP32 `LittleFS`, ESP-IDF `esp_littlefs`). FAT on NOR only through a wear-levelling layer (ESP-IDF wear levelling component). SPIFFS is superseded by LittleFS (common practice).
- Buffer small records and write whole pages; an erase blocks the chip for 45 ms or more.
- Worked example (computed): 64-byte records every 10 s are 553 KB/day; on 8 MB with ideal levelling that is one pass every 15 days, so 100k cycles last over 4000 years, still centuries with 2-10× file-system overhead. Wear matters only when a small region is rewritten in place.
- ESP32: add flash on SPI2/SPI3 with its own CS, never on the module's internal flash bus. STM32 QUADSPI/OCTOSPI memory-mapped mode serves read-only assets (common practice). On RP2040 the QSPI flash is the program flash and writes stall execute-in-place (common practice).

### A3. EEPROM

AT24C256C (Microchip): 256 Kbit, 1.7-5.5 V, 1 MHz I2C (400 kHz at 1.7 V), 5 ms write cycle, 1,000,000 cycles, 64-byte page. AT24C256C-SSHL-T is LCSC C6482 (SOIC-8, `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`). Microchip 24LC256 is 2.5-5.5 V.

Page size grows with density (8 bytes on 2 Kbit parts, 16 on 4-16 Kbit, 32 on 32-64 Kbit, 64 on 128-256 Kbit, 128 on 512 Kbit; common practice, check the datasheet of the exact part).

Rules:

- Writes that cross a page boundary wrap to the start of the same page and overwrite data: split every write at page edges.
- After each page write, poll: send the device address until it ACKs (the chip ignores the bus for up to 5 ms).
- Addresses 0x50-0x57 via A0-A2; 4-16 Kbit parts use those bits as block select and occupy several addresses.
- Tie WP low for writes, or to a GPIO to lock calibration data.
- Arduino AVR `Wire` has a 32-byte buffer: two address bytes leave 30 data bytes per transaction (common practice).
- Endurance worked example (computed): a counter rewritten every minute is 525,600 writes a year, so 1M cycles at one address last under 2 years. Rotate over 16 slots with a sequence number (16 × 1.9 years ≈ 30 years) or move it to FRAM.

### A4. FRAM

| Part | Density | Bus | Endurance | Retention |
|---|---|---|---|---|
| Fujitsu/RAMXEED MB85RC256V | 256 Kbit (32 KB) | I2C 1 MHz, 2.7–5.5 V | 10^12 read/write cycles per byte (RAMXEED datasheet; Adafruit's product page says 10^13); design to 10^12 | 10 years at 85 °C, 95 years at 55 °C, over 200 years at 35 °C (RAMXEED) |
| Infineon FM24CL64B | 64 Kbit | I2C, 100/400 kHz legacy timing | 10^13 read/write cycles (automotive-grade listing) | 121 years |

- Writes complete at bus speed ("NoDelay"): no page buffer, no polling. A power-fail save of 100 bytes at 400 kHz takes about 2.2 ms (computed at about 22 µs per byte).
- Reads count toward FRAM endurance too ("read/write cycles"); at 10^12 this matters only for addresses polled thousands of times per second.
- Usage patterns (A/B records, CRC, event log) are in `embedded-firmware/references/persistence-and-power-fail.md`.

### A5. microSD cards

| Item | Rule |
|---|---|
| Supply | 3.3 V only; level-shift on 5 V MCUs (many breakouts include a regulator and buffer) |
| Pull-ups | 10 kΩ on CMD and DAT0-DAT3 in SPI and 1-bit modes (Espressif); cards and SDIO devices expect them |
| Speed | Initialise at 400 kHz or less, then up to 25 MHz in SPI (common practice); ESP32 SDMMC default 20 MHz, high speed 40 MHz |
| Card detect | Holder switch to any GPIO with pull-up; debounce; remount on insertion |
| Inrush | Hot insertion charges the card's input capacitance and can dip the 3.3 V rail: local 10 µF plus a load switch or ferrite (common practice) |
| Recovery | Power the socket through a load switch so firmware can power-cycle a hung card (common practice) |

ESP32 (original) SDMMC slot 1 uses fixed IO MUX pins: CLK GPIO14, CMD GPIO15, D0 GPIO2, D1 GPIO4, D2 GPIO12, D3 GPIO13. GPIO2 must be low to enter download mode and GPIO12 sets the flash voltage at reset, so pull-ups there conflict with booting. Fix GPIO12 by burning the flash-voltage eFuse to 3.3 V (`espefuse set-flash-voltage 3.3V`, irreversible, only on modules with 3.3 V flash), or use 1-bit or SPI mode. CD and WP can go to any pin. On ESP32-S3 the SDMMC signals route through the GPIO matrix (common practice).

File systems: SDSC (≤ 2 GB) FAT12/16, SDHC (2-32 GB) FAT32, SDXC (32 GB-2 TB) exFAT (SD Association). SdFat v2 supports FAT16, FAT32 and exFAT (`SDFAT_FILE_TYPE` 3 = both), SDIO on RP2040/RP2350 (DAT0-DAT3 on consecutive pins, about 15 MB/s writes in its example) and pre-allocated contiguous files for logging. Use dedicated SPI mode when the card is alone on the bus: SdFat's benchmark went from about 294 KB/s shared to 3965 KB/s dedicated. ESP-IDF uses FatFs through `esp_vfs_fat`.

Rules:

- Pre-allocate log files, write 512-byte multiples and buffer in RAM: write-latency spikes of 100 ms or more are normal (common practice).
- Some cards keep driving MISO after CS goes high: own SPI bus or a tri-state buffer (common practice).
- Continuous loggers need industrial (pSLC, wide-temperature) cards (common practice).
- KiCad: `Connector_Card:microSD_HC_Hirose_DM3AT-SF-PEJM5`, `Connector_Card:microSD_HC_Molex_104031-0811`.

### A6. MCU internal storage

ESP32 NVS, STM32 EEPROM emulation, RP2040 flash EEPROM emulation (arduino-pico) and AVR EEPROM, with wear numbers: `embedded-firmware/references/persistence-and-power-fail.md`. On execute-in-place parts (ESP32, RP2040) a flash erase stalls code for tens of ms; schedule writes outside timing-critical work.

## Part B: Audio

### B1. Selection table

| Need | Part | Interface | Output / input | Notes |
|---|---|---|---|---|
| Beeps, alarms | Active or passive buzzer | GPIO or PWM | 80-95 dB at 10 cm (common practice) | Cheapest |
| Speaker from MCU | MAX98357A | I2S | 3.2 W into 4 Ω at 5 V | No MCLK, mono |
| Line out / hi-fi | PCM5102A | I2S | 2.1 Vrms | 112 dB SNR, no MCLK |
| Speaker from analog/PWM | PAM8302A | Analog | 2.5 W into 4 Ω at 5 V | Mono; PAM8403 is NRND |
| Voice prompts without decoding | DFPlayer Mini | UART | < 3 W speaker or DAC out | Files on microSD |
| Microphone, digital | SPH0645LM4H-B (I2S), SPK0838HT4H-1 (PDM) | I2S / PDM | 65 / 64.5 dB(A) | Active parts |
| Microphone, analog | MAX9814 / MAX4466 | ADC | AGC / fixed gain | For level detection |
| Duplex audio | ES8388 / WM8960 codec | I2S + I2C | Headphone, speaker, mic | WM8960 is EOL (Cirrus suggests WM8962B) |

### B2. Piezo and magnetic buzzers

| Type | Drive | Notes |
|---|---|---|
| Active piezo or magnetic | DC at rated voltage | Fixed tone, internal oscillator |
| Passive piezo transducer | Square wave at 2-4 kHz resonance (common practice) | Capacitive; loudest at the rated frequency |
| Passive magnetic buzzer | Square wave through transistor | Inductive coil: flyback diode required |

- Drive low side with an NPN (1 kΩ base resistor) or logic-level N-MOSFET; diode across magnetic buzzers; 1-10 kΩ across a transistor-driven piezo so it discharges between edges (common practice).
- Two GPIOs in antiphase double a piezo's voltage swing: +6 dB (computed). Sound falls 6 dB per doubling of distance: 85 dB at 10 cm is about 65 dB at 1 m (computed).
- KiCad: `Buzzer_Beeper:Buzzer_12x9.5RM7.6`, `Buzzer_Beeper:MagneticBuzzer_CUI_CST-931RP-A`, `Buzzer_Beeper:Buzzer_Murata_PKLCS1212E`.
- Firmware patterns (LEDC tone, non-blocking sequences): `embedded-firmware/references/io-patterns.md` section 10.

### B3. I2S DACs and amplifiers

MAX98357A (Analog Devices): 2.5-5.5 V, 3.2 W into 4 Ω at 5 V, 92 % efficiency (8 Ω, 1 W), 8-96 kHz, I2S or 8-channel TDM (MAX98357B: left-justified), no MCLK, filterless, 2.4 mA quiescent, WLP or 3 × 3 mm TQFN.

| GAIN pin | Gain |
|---|---|
| 100 kΩ to VDD | 3 dB |
| VDD | 6 dB |
| Open | 9 dB |
| GND | 12 dB |
| 100 kΩ to GND | 15 dB |

SD_MODE (internal 100 kΩ pull-down): below about 0.16 V shutdown; 0.16-0.77 V (L+R)/2; 0.77-1.4 V right; above 1.4 V left. The Adafruit breakout's 1 MΩ to Vin gives (L+R)/2 at 5 V. Output power (Adafruit): 5 V/4 Ω 2.5 W at 1 % THD, 3 W at 10 %; 3.3 V/4 Ω 1.0 W / 1.3 W; 5 V/8 Ω 1.4 W / 1.8 W. Budget 650 mA at 5 V; speakers 4 Ω or more.

PCM5102A (TI): 32-bit, 8-384 kHz, 112 dB SNR, 2.1 Vrms ground-centred line output (no DC-blocking capacitors, loads ≥ 1 kΩ), 3.3 V analog, 1.8 or 3.3 V digital, internal PLL generates the system clock from BCK, I2S or left-justified, hardware-pin configuration, TSSOP-20 (`Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm`). It is a line driver: add an amplifier for speakers or headphones.

UDA1334A-based breakouts also exist; NXP's UDA1334ATS page (low-power stereo DAC with a WordSelect PLL) shows no lifecycle status, so check availability before designing in.

Rules:

- Run the amplifier from 5 V even with 3.3 V logic (Adafruit); fit 10 µF + 100 nF at it and 220-470 µF bulk nearby (common practice).
- Supply limits power: P ≈ VDD² / (2 × RL) for a bridge-tied output at clipping, 3.1 W at 5 V into 4 Ω, 1.4 W at 3.3 V (computed), matching the figures above.

### B4. Analog class-D amplifiers

| Part | Supply | Output | Status |
|---|---|---|---|
| Diodes PAM8302A | 2-5.5 V | 2.5 W into 4 Ω at 5 V, 10 % THD; mono, filterless | Active |
| Diodes PAM8403 | 2.5-5.5 V | 3 W/channel into 4 Ω at 5 V, 10 % THD; stereo, filterless, SO-16 | NRND, EOL notice PCN-2772 (2026-07-22) |

- Feed line-level or filtered PWM through a DC-blocking capacitor; from an ESP32 DAC or PWM add an RC low-pass first (common practice).
- Bridge-tied outputs: both speaker wires carry switching waveforms. No ground on either wire, no shared returns between channels.
- Long speaker wires radiate: for leads over about 20 cm add the datasheet's ferrite-bead + capacitor filter at the amplifier (common practice).

### B5. Analog microphones

- Bias electret capsules with about 2.2 kΩ from a quiet 2-3 V rail and AC-couple them (common practice).
- MAX4466 (ADI): mic preamp op-amp, 2.4-5.5 V, 24 µA, 600 kHz GBW at gain ≥ 5, rail-to-rail, SC70-5. Output sits at mid-supply; subtract it in firmware.
- MAX9814 (ADI): AGC mic amplifier, 40/50/60 dB, internal 2 V mic bias, 2.7-5.5 V, 30 nV/√Hz, TDFN-14 3 × 3 mm. Good for "is someone talking"; AGC destroys absolute level.
- Add an RC anti-alias filter before the ADC and a filtered preamp supply (common practice).

### B6. MEMS microphones (I2S and PDM)

| Part | Interface | Performance | Lifecycle | KiCad |
|---|---|---|---|---|
| TDK ICS-43434 | I2S 24-bit | SNR 65, -26 dBFS ±1 dB, AOP 120 dB SPL, bottom port | EOL | `Sensor_Audio:InvenSense_ICS-43434-6_3.5x2.65mm` |
| TDK INMP441 | I2S 24-bit | | No longer on TDK's microphone page and its product URL returns 404; do not design in | |
| Knowles SPH0645LM4H-B | I2S | 65 dB(A) | Active | `Sensor_Audio:Knowles_SPH0645LM4H-6_3.5x2.65mm` |
| ST MP34DT05-A | PDM | SNR 64 dB, -26 dBFS ±3 dB, AOP 122.5 dB SPL | Obsolete | |
| Knowles SPK0838HT4H-1 | PDM | 64.5 dB(A) | Active | |
| TDK T5848 (I2S), T5837/T5838 (PDM, 68 dBA) | | | Listed as current | |

Rules:

- Digital microphone sensitivity is given in dBFS at 94 dB SPL (1 Pa). SPL = 94 + (measured dBFS − sensitivity dBFS). Worked example (computed): -26 dBFS part reading -46 dBFS RMS means 74 dB SPL.
- The L/R (SELECT) pin sets the slot; two microphones on one I2S bus give stereo.
- SPH0645LM4H data has a known timing offset relative to standard I2S on some MCUs (reported by users); verify sample alignment and shift in firmware if needed (common practice).
- Bottom-port parts need a PCB sound hole of the datasheet diameter, a gasket to the enclosure opening, and no solder paste or coating in the port (common practice).
- Keep microphones away from speakers, fans and switching regulators; route BCLK/WS short with ground beside them.

### B7. Audio codecs

- Everest ES8388: stereo ADC/DAC with headphone output and I2C control, used on ESP32 audio boards (ESP32-LyraT, ESP32-A1S) (common practice).
- Cirrus WM8960: stereo codec with headphone and class-D speaker drivers; end-of-life (Cirrus EOL list: last time buy 26 July 2022, last ship 17 January 2024, replacement WM8962B). Do not design it in.
- Codecs need MCLK and I2C register setup: reuse the vendor or ESP-ADF driver (common practice).

### B8. DFPlayer Mini (MP3 module)

DFRobot DFR0299: 3.2-5 V (5 V recommended), UART 9600 baud 8N1, microSD up to 32 GB FAT16/FAT32, sample rates 8-48 kHz, 24-bit DAC (90 dB dynamic range, 85 dB SNR), SPK1/SPK2 drive speakers under 3 W directly, up to 100 folders × 255 files.

- Put 1 kΩ in series from MCU TX to module RX (DFRobot FAQ); the module runs at about 3.3 V.
- Clone decoder chips differ in timing and acknowledgements (common practice): test the batch, keep ACK handling configurable.
- Read the BUSY pin (low while playing) instead of polling, and give the module large local capacitance or its own 5 V rail; speaker current causes clicks and resets (common practice).

### B9. Audio on ESP32, RP2040 and STM32

ESP32 (ESP-IDF I2S driver):

| Chip | I2S controllers | PDM-to-PCM (mic) | PCM-to-PDM | TDM | Built-in DAC/ADC mode |
|---|---|---|---|---|---|
| ESP32 | I2S0, I2S1 | I2S0 | I2S0 | No | I2S0 (8-bit DAC on GPIO25/26, common practice) |
| ESP32-S3 | I2S0, I2S1 | I2S0 | I2S0 | Yes | No |
| ESP32-S2 | I2S0 | No | No | No | No |
| Other (C3, C6 class) | I2S0 | No | I2S0 | Yes | No |

- DMA buffer size = `dma_frame_num × slot_num × bit_width / 8`, at most 4092 bytes (`dma_frame_num` ≤ 511 for 32-bit stereo). Interrupt interval = `dma_frame_num / sample_rate`; choose `dma_desc_num` larger than the longest gap between reads divided by that interval.
- Worked example (computed): 44.1 kHz, 16-bit stereo = 176.4 KB/s. With `dma_frame_num` = 441, each buffer is 1764 bytes and 10 ms; a task that can stall for 50 ms needs `dma_desc_num` ≥ 6.
- The APLL gives exact audio clocks on ESP32, but Ethernet (EMAC) may already own it. PDM microphone clocks are typically 1.024-6.144 MHz, PCM output 16-48 kHz.
- Streaming MP3/AAC (ESP32-audioI2S, ESP8266Audio) works best with PSRAM buffers (common practice).

RP2040/RP2350 have no I2S peripheral: use PIO I2S (pico-extras `audio_i2s`) and PIO PDM capture with a software filter. STM32: SPI/I2S or SAI with an audio PLL; DFSDM or SAI PDM on many F7/H7/L4 parts (both common practice).

### B10. Sound levels and layout

- +6 dB per doubling of voltage, +3 dB per doubling of power, -6 dB per doubling of distance; a speaker rated 85 dB/1 W/1 m gives about 88 dB at 2 W (computed).
- Place the amplifier next to the speaker connector, route its outputs as a short pair and return its ground straight to the supply entry; give microphone preamps and codecs a filtered analog rail (common practice).
- Add 22-33 Ω at the source of BCLK and MCLK for traces over about 5 cm (common practice).

## Part C: Timekeeping

### C1. RTC selection table

| RTC | Accuracy | Supply / backup | Backup current | Interface | Notes |
|---|---|---|---|---|---|
| Analog Devices DS3231SN | ±2 ppm 0-40 °C, ±3.5 ppm -40 to +85 °C | VCC 2.3-5.5 V, VBAT 2.3-5.5 V | 0.84 µA typ, 3.0 µA max (VBAT 3.63 V) | I2C 400 kHz, 0x68 | TCXO and crystal inside; aging offset register 10h (about 0.1 ppm/LSB at 25 °C); OSF flag; 32 kHz open-drain output; SO-16 300 mil (`Package_SO:SOIC-16W_7.5x10.3mm_P1.27mm`) |
| Micro Crystal RV-8803-C7 | ±1.5 ppm 0-50 °C, ±3 ppm -40 to +85 °C | 1.5-5.5 V | 240 nA at 3 V | I2C 400 kHz | DTCXO, 3.2 × 1.5 mm |
| Micro Crystal RV-3028-C7 | ±1 ppm at 25 °C (factory calibrated), no temperature compensation | 1.1-5.5 V, automatic backup switchover, trickle charger | 45 nA at 3 V | I2C 400 kHz | 43 bytes EEPROM, 32-bit Unix counter, 3.2 × 1.5 mm |
| Epson RX8025T | Temperature compensated (unverified: Epson's site is blocked by robots.txt) | | | I2C, 0x32 | VLF flag; register details in `embedded-firmware/references/io-patterns.md` |
| NXP PCF8563 | Crystal dependent | 1.0-5.5 V clock, 1.8-5.5 V I2C; no VBAT pin | 250 nA typ at 3 V (CLKOUT off) | I2C 400 kHz, 0x51 (A2h/A3h) | External crystal CL 7-12.5 pF; VL flag; CLKOUT on by default |
| Analog Devices DS1307 | Crystal dependent | VCC 4.5-5.5 V, VBAT 2.0-3.5 V | 300 nA typ, 500 nA max | I2C 100 kHz only, 0x68 | 12.5 pF crystal, no external caps; 56 bytes RAM; CH bit set at first power-up |

Rules:

- Accuracy in time: 1 ppm ≈ 0.086 s/day ≈ 31.5 s/year; 20 ppm ≈ 1.7 s/day ≈ 52 s/month (computed).
- A tuning-fork crystal loses about 0.034 ppm/°C² away from its 25 °C turnover (typical datasheet curve, common practice): at 0 °C that is about -21 ppm, almost 2 s/day slow (computed). Outdoor devices without network sync need a TCXO RTC.
- DS1307 stops responding on I2C when VCC < 1.25 × VBAT, so with a 3 V cell it needs at least 3.75 V on VCC (computed); with VCC 4.5-5.5 V it is a 5 V-only part.
- PCF8563 has a single VDD: supply it through a diode-OR (Schottky from the 3.3 V rail, Schottky from the cell), with its I2C pull-ups on the main rail.
- After power-up, check the oscillator-stop flag (DS3231 OSF, PCF8563 VL, RX8025T VLF, DS1307 CH) before trusting the time; show "not set" until NTP or a user sets it.
- Calibrate long-term drift on DS3231 with the aging offset register after measuring against NTP over days (common practice).

### C2. Backup batteries and supercaps

Energizer CR2032 (Li/MnO2): 3.0 V nominal, 235 mAh to 2.0 V at 15 kΩ and 21 °C, about 1 % per year self-discharge, -30 to +60 °C.

Worked example, DS3231 on a CR2032 (computed):

| Step | Value |
|---|---|
| Timekeeping current | 0.84 µA typ, 3.0 µA max |
| Temperature conversions | 575 µA for 125 ms every 64 s ≈ 1.1 µA averaged, if not already included in the typical figure |
| Design current | 3 µA (datasheet maximum) |
| Usable capacity | DS3231 needs VBAT ≥ 2.3 V, above the 2.0 V test cutoff: derate to about 80 %, 188 mAh (assumption) |
| Life | 188 mAh / 3 µA = 62,700 h ≈ 7.2 years; at 2 µA ≈ 10.7 years, where self-discharge and shelf life take over |

Same cell on an RV-3028 at 45 nA: the battery outlives its shelf life many times over; size a much smaller cell or a supercap instead.

Rules:

- Never charge primary lithium cells. Many DS3231 "ZS-042" modules charge the cell from VCC through a resistor and diode (meant for LIR2032); with a CR2032 fitted, remove one of them (common practice).
- Rechargeable coin cells: LIR2032 (Li-ion, 4.2 V maximum, needs a CV limit) or ML2032-type Li-Mn (Maxell ML2032: 3 V nominal, 65 mAh to 2.0 V, charged at 3.0–3.3 V; Panasonic ML cells: constant-voltage charge at 2.8–3.2 V, never an uncontrolled trickle charge). Limit the charge current with a series resistor (common practice). Charge with an RTC trickle charger (RV-3028) or a dedicated circuit, never a raw 5 V rail.
- Supercap backup: t = C × ΔV / I. Worked example (computed): 0.22 F from 3.0 V to 1.5 V at 0.5 µA lasts about 660,000 s (7.6 days); with 1.5 µA of capacitor leakage added (common on cheap parts) it drops under 2 days. Use low-leakage parts and a charge-limiting resistor.
- Coin cells are not reflowed: fit a holder (`Battery:BatteryHolder_Keystone_3034_1x20mm`, `Battery:BatteryHolder_Keystone_1060_1x2032`) and insert the cell at final assembly (common practice).

### C3. 32.768 kHz crystals

- Load capacitance: CL = (C1 × C2) / (C1 + C2) + Cs (ST AN2867). With C1 = C2: C1 = 2 × (CL − Cs). ST's example: CL 15 pF, Cs 5 pF gives 20 pF. Worked example (computed): CL 12.5 pF, Cs 3 pF gives 19 pF, choose 18 pF; CL 6 pF, Cs 3 pF gives 6 pF.
- Wrong load capacitance pulls the frequency: too little capacitance runs fast, too much runs slow (common practice). Some RTCs integrate the load (DS1307 needs a 12.5 pF crystal and no external parts; PCF8563 has about 25 pF on OSCO and accepts 7-12.5 pF crystals).
- Low-drive MCU oscillators (STM32 LSE) need a gain margin gm/gmcrit above 5 (AN2867 section 3.4; other sections accept 3 for LSE). Choose crystals with low ESR and CL 6-7 pF: AN2867 lists NDK NX2012SA (2.0 × 1.2 mm, ESR 80 kΩ) at gmcrit 0.72 µA/V for 6 pF and 2.58 µA/V for 12.5 pF. Check drive level (DL = ESR × I²) against the crystal maximum.
- Layout: crystal right at the pins, short symmetric traces, no vias, ground guard ring and solid ground under it on the next layer, no signals routed beneath (DS1307 datasheet, ST AN2867 figures, common practice). Clean flux: residue between high-impedance oscillator pins adds leakage and stops the oscillator in humidity (common practice).
- KiCad: `Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm`, `Crystal:Crystal_SMD_2012-2Pin_2.0x1.2mm`, THT `Crystal:Crystal_C38-LF_D3.0mm_L8.0mm_Horizontal`.

### C4. MCU internal RTCs

| MCU | Clock options | Survives power loss? |
|---|---|---|
| ESP32 family | Default 90-150 kHz RC (drifts with temperature); 32 kHz crystal (about 1 µA more in deep sleep); external 32 kHz oscillator; 8.5-17.5 MHz RC /256 (about 5 µA more) | No battery domain |
| STM32 | LSE crystal or LSI RC; RTC and backup registers in the VBAT domain (common practice) | Yes, coin cell on VBAT |
| RP2040 / RP2350 | RP2040 RTC peripheral; RP2350 has no RTC and keeps time in the POWMAN always-on timer (the SDK's `hardware_rtc` is RP2040-only; `pico_aon_timer` wraps both) | No VBAT |
| nRF52 | RTC peripherals are counters on the 32.768 kHz LFCLK (common practice) | No |
| ATmega328P | Timer2 asynchronous with a watch crystal on TOSC pins (common practice) | Only if the MCU is battery powered |

ESP32: select the source with `CONFIG_RTC_CLK_SRC`; BLE needs sleep-clock accuracy within 500 ppm, which the RC source may not meet; the APB-clocked high-resolution timer (±10 ppm) stops in sleep.

### C5. NTP and time zones

- Store and log UTC. Convert to local time only for display and schedules: `setenv("TZ", ...)` then `tzset()`. POSIX TZ signs are inverted: Tbilisi `<+04>-4`, Central Europe `CET-1CEST,M3.5.0,M10.5.0/3`, US Eastern `EST5EDT,M3.2.0,M11.1.0` (tz database rules, common practice).
- ESP-IDF: `esp_netif_sntp_init()` with `ESP_NETIF_SNTP_DEFAULT_CONFIG("pool.ntp.org")`; the default resync interval is one hour (`CONFIG_LWIP_SNTP_UPDATE_DELAY`), with a 15 s minimum. Smooth mode slews with `adjtime()` unless the error exceeds 35 minutes. Arduino code: `embedded-firmware/references/io-patterns.md` section 11.
- Since ESP-IDF v5.0 `time_t` is 64-bit; lwIP SNTP handles the 2036 NTP era rollover. On 32-bit `time_t` platforms check the 2038 overflow.
- Volume products should use an NTP vendor zone or own servers, not hard-coded `pool.ntp.org` (common practice).
- At each sync, write the RTC (at most every few hours) and log the offset; a steady drift gives the RTC's ppm error.

### C6. GPS PPS

- GPS modules output a pulse per second aligned to the UTC second once they have a fix (common practice). Capture its rising edge with a timer input-capture pin, then read the following NMEA RMC or ZDA sentence to label which second it was.
- Use PPS to discipline an RTC or measure a crystal: count MCU timer ticks between edges; ppm error = (counted − nominal) / nominal × 10^6 (computed). A 48 MHz timer counting 48,000,480 ticks means +10 ppm.
- Trust PPS only with a valid fix; keep the RTC as holdover indoors.

## Sources

- https://www.lcsc.com/product-detail/C97521.html
- https://www.lcsc.com/product-detail/C6482.html
- https://www.microchip.com/en-us/product/24LC256
- https://www.adafruit.com/product/1895
- https://www.infineon.com/cms/en/product/memories/f-ram-ferroelectric-ram/fm24cl64b-gtr/
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sd_pullup_requirements.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sdmmc_host.html
- https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/
- https://github.com/greiman/SdFat
- https://www.analog.com/en/products/max98357a.html
- https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts
- https://www.ti.com/product/PCM5102A
- https://www.diodes.com/part/view/PAM8403
- https://www.diodes.com/part/view/PAM8302A
- https://www.analog.com/en/products/max9814.html
- https://www.analog.com/en/products/max4466.html
- https://invensense.tdk.com/products/ics-43434/
- https://invensense.tdk.com/en-us/microphone
- https://www.st.com/en/mems-and-sensors/mp34dt05-a.html
- https://www.knowles.com/subdepartment/dpt-microphones/subdpt-sisonic-surface-mount-mems
- https://www.cirrus.com/products/wm8960/
- https://wiki.dfrobot.com/DFPlayer_Mini_SKU_DFR0299
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/i2s.html
- https://cdn-shop.adafruit.com/product-files/3013/DS3231.pdf
- https://cdn-shop.adafruit.com/datasheets/DS1307.pdf
- https://www.nxp.com/docs/en/data-sheet/PCF8563.pdf
- https://www.microcrystal.com/en/products/real-time-clock-rtc-modules/rv-3028-c7
- https://www.microcrystal.com/en/products/real-time-clock-rtc-modules/rv-8803-c7
- https://data.energizer.com/pdfs/cr2032.pdf
- https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/system_time.html
- https://ramxeed.com/products/feram/i3.html
- https://www.ramxeed.com/assets/images/products/datasheet/FeRAM/i3/MB85RC256V-DS11v3-E.pdf
- https://www.cirrus.com/products/eol/
- https://www.nxp.com/part/UDA1334ATS
- https://invensense.tdk.com/products/digital/inmp441/
- https://biz.maxell.com/en/rechargeable_batteries/ml.html
- https://biz.maxell.com/en/rechargeable_batteries/data_sheet/ML2032_Data_sheet_e.pdf
- https://energy.panasonic.com/dam/master/pdf/en/datasheet/coin-rechargeable/ML2020_Datasheet_EN.pdf
- https://www.raspberrypi.com/documentation/pico-sdk/high_level.html
