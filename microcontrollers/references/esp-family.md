# Espressif ESP family: chips, modules, boot pins and dev kits

Use this file when you choose an Espressif part, assign its strapping pins, draw its minimum circuit, pick a module or dev kit, or debug "it will not flash" and "it resets on Wi-Fi" problems on any ESP8266 or ESP32-series chip. The ESP32-S3 module design guide (power, EN circuit, strapping, glitches, USB-C wiring, antenna keep-out, reflow, GPIO assignment procedure, checklist) lives in `pcb-design/references/esp32-hardware.md`: follow it for S3 boards and use its sections 2, 3, 6, 8 and 10 as the template for every other ESP module. Choosing between Espressif and other vendors is in `microcontrollers/references/mcu-selection.md`; firmware structure is in `embedded-firmware/references/architecture.md`; Wi-Fi provisioning and OTA are in `embedded-firmware/references/webui-and-ota.md`; esptool and JTAG workflows are in `embedded-firmware/references/flashing-and-debugging.md`; the regulator and battery side is in `electronics-fundamentals/references/power-and-batteries.md`.

## Quick rules

- Start every new Wi-Fi design with ESP32-C3 (cheap, native USB) or ESP32-S3 (more pins, PSRAM, USB OTG). Use classic ESP32 only for Bluetooth Classic (audio, SPP) or existing code; ESP32-C6 for Thread, Zigbee or Wi-Fi 6; ESP32-C5 for 5 GHz; ESP32-H2 for battery Thread/Zigbee/BLE without Wi-Fi; ESP32-P4 for camera, MIPI display or H.264 work with a separate radio chip.
- Do not start new designs on ESP8266; an ESP32-C2 or C3 module costs about the same and has BLE, more RAM and a better toolchain (common practice).
- Use a module, not a bare chip, unless volume justifies your own RF layout and radio certification.
- Supply every Wi-Fi ESP from a 3.3 V rail rated at least 500 mA (600 mA for ESP32-C5 modules) with bulk capacitance at the module; TX peaks reach 300-400 mA.
- EN (CHIP_PU): 10 kΩ to 3V3 and 1 µF to GND on every chip. Never leave EN floating.
- Fit a BOOT button and a RESET button, or at least pads, on every board, including boards with native USB.
- Learn the boot pin for the chip in hand: GPIO0 on ESP8266, ESP32, S2 and S3; GPIO9 on C2, C3, C6 and H2; GPIO28 on C5; GPIO35 on P4.
- Never put a capacitor, an RC filter or a slow sensor output on the boot pin; a capacitor there can force download mode at power-up.
- The internal strapping pulls are weak (about 45 kΩ); a BOOT switch needs a firm pull-up and must pull hard to GND.
- Classic ESP32: nothing may pull GPIO12 high at reset on a 3.3 V flash module, or the flash runs at 1.8 V and the chip will not boot.
- Classic ESP32: GPIO34-39 are input-only; GPIO6-11 belong to the flash; GPIO16 belongs to PSRAM on PSRAM variants (GPIO16/17 on WROVER).
- ESP32-C2/C3/C6/H2 need GPIO8 high and GPIO9 low to enter download mode. On C3, GPIO2 does not select the boot mode, but Espressif recommends a pull-up against glitches. Pull GPIO8 (and GPIO2 on C3) up with 10 kΩ.
- Analog inputs go on ADC1. ADC2 is shared with Wi-Fi on ESP32, S2 and S3; ESP-IDF v6.1 does not support ADC2 one-shot reads on ESP32-C3.
- ESP8266 ADC input range is 0 to 1.0 V; scale with a divider.
- Chips without native USB (ESP8266, ESP32, ESP32-C2) need a USB-UART bridge plus the two-transistor auto-program circuit, or a header for an external adapter.
- Native USB-Serial/JTAG (S3, C3, C5, C6, H2, P4) flashes without any extra parts, but the port disappears in deep sleep or after a crash; keep the BOOT button.
- External-antenna modules ship without an antenna; buy the right connector (WROOM-U uses U.FL / MHF I, MINI-U uses the smaller W.FL / MHF III) and keep antenna gain at or below 2.33 dBi to stay inside the module certification.
- Choose an H (105 °C) module variant for hot enclosures; PSRAM variants are usually limited to 85 °C or lower.
- Onboard RGB LEDs on Espressif dev kits often sit on strapping pins (GPIO8 on C3/C6, GPIO27 on C5); do not copy that onto a product.
- Redo the whole pin assignment when porting between ESP chips; strapping, USB, flash and ADC pins all move.

## 1. The family at a glance

| Chip | CPU, max clock | SRAM | Radios | GPIO | USB | ADC | Ambient (chip) |
|---|---|---|---|---|---|---|---|
| ESP8266EX | Tensilica L106, 160 MHz | under 50 kB free for user with Wi-Fi connected | Wi-Fi 4 2.4 GHz (HT20) | 17 | none | one 10-bit, TOUT pin, 0-1.0 V | −40 to 125 °C |
| ESP32 | 2 × Xtensa LX6, 240 MHz (S0WD: 1 core, 160 MHz, NRND) | 520 KB + 16 KB RTC | Wi-Fi 4, Bluetooth 4.2 BR/EDR + LE | 34 (6 input-only) | none | 2 × 12-bit, 18 ch (ADC1 8, ADC2 10) | −40 to 125 °C; 85 °C for variants with in-package flash/PSRAM |
| ESP32-S2 | 1 × Xtensa LX7, 240 MHz | 320 KB + 16 KB RTC | Wi-Fi 4 only | 43 | USB OTG full speed (GPIO19/20) | 2 × 12-bit, 20 ch | −40 to 105 °C; 85 °C with PSRAM |
| ESP32-S3 | 2 × Xtensa LX7, 240 MHz | 512 KB + 16 KB RTC | Wi-Fi 4, BLE 5 | 45 | OTG FS + USB-Serial/JTAG (GPIO19/20) | 2 × 12-bit, 20 ch | see `pcb-design/references/esp32-hardware.md` |
| ESP32-C2 (ESP8684) | RISC-V, 120 MHz | 272 KB | Wi-Fi 4 (20 MHz, 72.2 Mbit/s), BLE 5.3 | 14 | none | 12-bit, 5 ch | −40 to 105 °C |
| ESP32-C3 | RISC-V, 160 MHz | 400 KB + 8 KB RTC | Wi-Fi 4, BLE 5 | 22 (16 on C3FH4X) | USB-Serial/JTAG (GPIO18/19) | 12-bit, ADC1 5 ch + ADC2 1 ch | −40 to 105 °C (C3FN4: 85 °C) |
| ESP32-C5 | RISC-V 240 MHz + LP RISC-V 48 MHz | 384 KB + 16 KB LP | dual-band 2.4/5 GHz Wi-Fi 6 (20 MHz), BLE, 802.15.4 | 29 | USB-Serial/JTAG (GPIO13/14) | 12-bit, 6 ch | −40 to 105 °C (LGA variant 85 °C) |
| ESP32-C6 | RISC-V 160 MHz + LP RISC-V 20 MHz | 512 KB + 16 KB LP | 2.4 GHz Wi-Fi 6, BLE 5.3, 802.15.4 (Thread 1.3, Zigbee 3.0) | 30 (QFN40), 22 (QFN32) | USB-Serial/JTAG (GPIO12/13) | 12-bit, 7 ch | −40 to 105 °C |
| ESP32-H2 | RISC-V, 96 MHz | 320 KB + 4 KB LP | BLE 5.3, 802.15.4 (Thread, Zigbee, Matter); no Wi-Fi | 19 | USB-Serial/JTAG (GPIO26/27) | 12-bit, 5 ch | −40 to 105 °C |
| ESP32-P4 | 2 × RISC-V 400 MHz (360 MHz on rev v1.3) + LP RISC-V 40 MHz | 768 KB L2MEM + 32 KB LP; 16 or 32 MB PSRAM in package | none | 55 | USB 2.0 high-speed OTG, FS OTG, USB-Serial/JTAG (GPIO24/25) | ADC1 8 ch, ADC2 6 ch | −40 to 85 °C |

Arduino support: arduino-esp32 lists ESP32, S2, S3, C3, C5, C6, H2 and P4 as supported. ESP32-C2 (and C61) work only through Arduino as an ESP-IDF component or rebuilt libraries. ESP8266 uses the separate ESP8266 Arduino core.

## 2. Which ESP

| Requirement | Pick | Why |
|---|---|---|
| Wi-Fi sensor or relay node, lowest cost | ESP32-C3-MINI-1 (or ESP8684-MINI-1 if no USB is needed) | native USB, 5 µA deep sleep, small module |
| Wi-Fi + many I/O, display, camera, PSRAM | ESP32-S3-WROOM-1 | 45 GPIO, octal PSRAM, USB OTG |
| Bluetooth Classic (A2DP audio, SPP) | ESP32 (WROOM-32E) | only ESP chip with BR/EDR |
| USB device (HID, MSC, MIDI) with Wi-Fi | ESP32-S3 (or S2 if BLE is not needed) | USB OTG peripheral |
| Thread, Zigbee or Matter over Thread, mains powered | ESP32-C6 | Wi-Fi 6 + 802.15.4 in one chip; border-router candidate |
| Thread/Zigbee/BLE on AA cells or a Li-ion cell | ESP32-H2 | no Wi-Fi, 24 mA RX, 7 µA deep sleep |
| Crowded 2.4 GHz site, needs 5 GHz | ESP32-C5 | dual-band Wi-Fi 6 |
| Camera, MIPI DSI panel, H.264, HMI | ESP32-P4 + ESP32-C6 as Wi-Fi coprocessor | no radio on P4 |
| Existing ESP8266 code base, small run | ESP-12F | proven, cheap; plan a migration |
| 105 °C enclosure | any H-variant module (C3-MINI-1-H4X, C6-MINI-1-H4, WROOM-32E-H4, H2-MINI-1) | rated −40 to 105 °C |

## 3. Boot and strapping pins per chip

The chip samples its strapping pins when EN rises. The table gives the levels that matter. "BOOT pin" is where the button and the DTR transistor go.

| Chip | BOOT pin (low = download) | Other levels needed for download | Other strapping pins and safe level at reset | UART0 for flashing (TX / RX) | Native USB D− / D+ |
|---|---|---|---|---|---|
| ESP8266 | GPIO0 | GPIO15 low, GPIO2 high or open | same for normal boot: GPIO15 low, GPIO2 high; U0TXD not pulled low at power-up | GPIO1 / GPIO3 | none |
| ESP32 | GPIO0 (pull-up) | GPIO2 low or floating | GPIO12 (MTDI) low for 3.3 V flash; GPIO15 (MTDO) high, low silences the ROM log; GPIO5 high (SDIO timing) | GPIO1 / GPIO3 | none |
| ESP32-S2 | GPIO0 (pull-up) | GPIO46 low | GPIO45 low (VDD_SPI 3.3 V; high selects 1.8 V) | GPIO43 / GPIO44 | GPIO19 / GPIO20 (OTG) |
| ESP32-S3 | GPIO0 | GPIO46 low | GPIO45 low; GPIO3 defined | GPIO43 / GPIO44 | GPIO19 / GPIO20 |
| ESP32-C2 | GPIO9 (pull-up) | GPIO8 high | none else | GPIO20 / GPIO19 | none |
| ESP32-C3 | GPIO9 (pull-up) | GPIO8 high | GPIO2 floating by default; it does not select the boot mode, but pull it up against glitches | GPIO21 / GPIO20 | GPIO18 / GPIO19 |
| ESP32-C5 | GPIO28 (pull-up) | GPIO27 high (pull-up by default) | GPIO7, GPIO25, GPIO26, MTMS (GPIO2), MTDI (GPIO3) floating by default: keep their reset level defined | GPIO11 / GPIO12 | GPIO13 / GPIO14 |
| ESP32-C6 | GPIO9 (pull-up) | GPIO8 high | GPIO15 (JTAG source), MTMS, MTDI (SDIO edge) floating by default | GPIO16 / GPIO17 | GPIO12 / GPIO13 |
| ESP32-H2 | GPIO9 (pull-up) | GPIO8 high | GPIO25 floating by default | GPIO24 / GPIO23 | GPIO26 / GPIO27 |
| ESP32-P4 | GPIO35 (pull-up) | GPIO36 high | GPIO34 (JTAG source), GPIO37, GPIO38 floating by default | check the datasheet pin table | GPIO24 / GPIO25 (USB-Serial/JTAG); HS OTG on dedicated pins |

Invalid combinations: on C3, C6 and H2, GPIO9 low with GPIO8 low gives undefined behaviour; on C5, esptool calls GPIO28 low with GPIO27 low invalid, while the datasheet table lists it (with GPIO26 low) as a second download mode, so avoid it; on P4, GPIO35 low with GPIO36 low is invalid. Pull the companion pin up with 10 kΩ instead of trusting a floating default.

Boot log: ESP8266 prints at 74880 baud as `boot mode:(x,y)`. Sources disagree: esptool documents the first value as 1 = UART download and 2 = flash boot, yet its own normal-boot example shows (3,7); treat 1 as download and other values as a flash boot. ESP32-series chips print at 115200 baud; `boot:0xNN` is the strapping register, `DOWNLOAD_BOOT` or `DOWNLOAD(USB/UART0)` means download mode, `SPI_FAST_FLASH_BOOT` means normal boot. Read this line first when a board will not start.

## 4. Chip notes

Core, USB, strapping and current figures are in sections 1, 3 and 8; this section adds the pitfalls and module data.

### 4.1 ESP8266 (ESP-12F)

- Module: Ai-Thinker ESP-12F (ESP8266MOD), 24 × 16 mm, PCB antenna (LCSC C82891). KiCad: `RF_Module:ESP-12E` has the same 22-pad pattern (common practice; check against the module drawing).
- Minimum parts: EN (CH_PD) 10 kΩ to 3V3 with 1 µF to GND; RST 10 kΩ to 3V3; GPIO15 10 kΩ to GND; GPIO2 10 kΩ to 3V3 (it carries UART TX in download mode, so never tie it hard to a rail); GPIO0 10 kΩ to 3V3 plus BOOT button.
- GPIO6-11 belong to the flash; GPIO9 and GPIO11 work only in DIO flash mode. GPIO16 has no interrupt and only a pull-down; deep-sleep timer wake needs GPIO16 wired to RST (common practice).
- ADC: TOUT (A0), 0 to 1.0 V on the bare chip; the LOLIN D1 mini divider gives 3.2 V full scale. `ADC_MODE(ADC_VCC)` with `ESP.getVcc()` reads the supply instead. Cache `analogRead()` for at least 5 ms with Wi-Fi active.
- UART: `Serial.swap()` moves UART0 to GPIO15 (TX) / GPIO13 (RX); UART1 is TX-only on GPIO2. Supply 2.5-3.6 V.

### 4.2 ESP32 (classic)

- GPIO12 pitfall: MTDI low (internal pull-down) gives 3.3 V flash supply, high gives 1.8 V. A pull-up, an LED to 3V3 or a peripheral driving GPIO12 high at reset browns out a 3.3 V flash: `invalid header` loops or failed flashing. Keep GPIO12 for outputs that idle low, or fix VDD_SDIO at 3.3 V with `espefuse set-flash-voltage 3.3V`, which burns XPD_SDIO_FORCE, XPD_SDIO_REG and XPD_SDIO_TIEH (esptool espefuse documentation). eFuses are permanent.
- Early ESP32-DevKitC V4 boards had C15 on GPIO0, which could force download mode; Espressif says to remove it. GPIO2 must be low or floating for download, so an LED with a pull-up on GPIO2 breaks auto-flash.
- GPIO34-39 are input-only and have no internal pull-up or pull-down (datasheet v5.3, section 2.3.1); fit external pulls. Use them for buttons and ADC1.
- ADC1 = GPIO32-39. ADC2 = GPIO0, 2, 4, 12-15, 25-27, shared with Wi-Fi and partly strapping pins: put analog inputs on ADC1.
- Flash: GPIO6-11. PSRAM: GPIO16 on WROOM-32E R2 variants; GPIO16/17 are not broken out on WROVER-E. DAC on GPIO25/26; 10 touch pads.

| Module | Size (mm) | Antenna | Variants | Ambient |
|---|---|---|---|---|
| ESP32-WROOM-32E | 18.0 × 25.5 × 3.1 | PCB | N4, N8, N16; N4R2, N8R2, N16R2 | −40 to 85 °C |
| ESP32-WROOM-32E-H4/H8 | same | PCB | 4 or 8 MB, no PSRAM | −40 to 105 °C |
| ESP32-WROOM-32UE | 18.0 × 19.2 × 3.2 | U.FL / MHF I, no antenna supplied | as 32E | as 32E |
| ESP32-WROVER-E / -IE | 18.0 × 31.4 × 3.3 | PCB / U.FL | N4R8, N8R8, N16R8 active; R2 variants EOL | −40 to 85 °C |

KiCad 10's library has `RF_Module:ESP32-WROOM-32E`, `-32UE`, `-32D`, `-32` and `-32U` (checked in KiCad 10.0.6); compare the footprint with the module datasheet's land pattern before ordering (common practice).

### 4.3 ESP32-S2

- No Bluetooth and no USB-Serial/JTAG block; USB OTG on GPIO19/20, 14 touch pads, DACs on GPIO17/18.
- GPIO45 sets VDD_SPI (low = 3.3 V) unless EFUSE_VDD_SPI_FORCE is burnt. Flash/PSRAM on GPIO26-32 (GPIO33-37 in octal mode); GPIO26 is taken on N4R2 modules.
- ADC1 = GPIO1-10, ADC2 = GPIO11-20 (shared with Wi-Fi).
- The ROM downloads over USB OTG, but reset into download mode from native USB depends on the running firmware; a crashed or sleeping S2 needs BOOT + RESET (common practice).
- Modules: S2-MINI-2 15.4 × 20.5 × 2.4 mm (PCB), MINI-2U 15.4 × 15.4 × 2.4 mm (W.FL); N4 or N4R2; −40 to 85 °C. KiCad 10 has `RF_Module:ESP32-S2-MINI-1` and `-MINI-1U` for the older MINI-1 but no MINI-2 footprint (its description links the S3-MINI-1 datasheet); check it against the MINI-2 drawing.

### 4.4 ESP32-S3

Octal-PSRAM variants lose GPIO35-37 and are rated 65 °C unless PSRAM ECC is enabled. Everything else (variants, power, glitches, USB-C, antenna, pin assignment, checklist) is in `pcb-design/references/esp32-hardware.md`.

### 4.5 ESP32-C2 (ESP8684)

- The ESP8266 replacement, QFN24 4 × 4 mm. No USB: flash over UART0 with an adapter or a bridge plus the auto-program circuit on GPIO9 and EN.
- Crystal is 26 MHz or 40 MHz and the chip does not detect it: the firmware configuration must match. ESP8684-MINI-1 uses 26 MHz.
- Module: ESP8684-MINI-1 13.2 × 16.6 × 2.4 mm (PCB), MINI-1U 13.2 × 12.5 × 2.4 mm (W.FL / MHF III); H2X (2 MB) or H4X (4 MB); −40 to 105 °C; exposes IO0-IO10, IO18, RXD0, TXD0. ADC on GPIO0-4.

### 4.6 ESP32-C3

- Pull GPIO2 and GPIO8 up with 10 kΩ; glitch notes are in `pcb-design/references/esp32-hardware.md` section 11. Download mode needs GPIO8 high and GPIO9 low. GPIO2 does not select the boot mode; Espressif recommends the pull-up only against glitches (datasheet v2.4, Table 3-3, note 2).
- In-package flash on GPIO12-17 (FH4, FH8X); C3FH4X does not bond those pins, leaving 16 GPIO.
- ADC1 = GPIO0-4, factory calibrated. ADC2 = GPIO5. ESP-IDF v6.1 no longer supports ADC2 one-shot reads on the C3 because of a hardware limitation (see the C3 errata). `CONFIG_ADC_ONESHOT_FORCE_USE_ADC2_ON_C3` forces it for old code, but the readings are unstable. Use ADC1.
- Modules: C3-MINI-1 13.2 × 16.6 × 2.4 mm (PCB), MINI-1U 13.2 × 12.5 × 2.4 mm (W.FL / MHF III). Order -N4X (85 °C) or -H4X / -H8X (105 °C), chip v1.1; -N4, -H4, -H4-AZ are NRND. 15 exposed GPIO. KiCad 10 has `RF_Module:ESP32-C3-WROOM-02` and `-02U` (and `ESP32-C6-MINI-1`) but no C3-MINI-1 footprint; import one from the LCSC part or draw it from the datasheet.

### 4.7 ESP32-C5

- GPIO26 is a boot strap as well as GPIO27/28; keep GPIO7, GPIO25, GPIO26, MTMS (GPIO2) and MTDI (GPIO3) at a defined level at reset.
- Flash on GPIO16-22 (GPIO19 is VDD_SPI); GPIO15 is the PSRAM chip select on PSRAM modules. ADC1 = GPIO1-6.
- Modules: C5-WROOM-1 18.0 × 27.5 × 3.3 mm (PCB), WROOM-1U 18.0 × 21.2 × 3.3 mm; N4 to N32R8; −40 to 85 °C; up to 22 GPIO; external supply at least 0.6 A. Electrical data are marked preliminary.

### 4.8 ESP32-C6

- Pull GPIO8 up. GPIO0/1 double as the 32 kHz crystal pins.
- Flash (QFN40): GPIO24-26 and GPIO28-30; GPIO27 is VDD_SPI. QFN32 parts (C6FH4, C6FH8) keep flash inside. ADC1 = GPIO0-6.
- Modules: C6-WROOM-1 18.0 × 25.5 × 3.1 mm, WROOM-1U 18.0 × 19.2 × 3.2 mm (U.FL / MHF I), N4/N8/N16, −40 to 85 °C (105 °C 4 MB on request), 23 GPIO (no GPIO14). C6-MINI-1 13.2 × 16.6 × 2.4 mm, MINI-1U 13.2 × 12.5 × 2.4 mm, N4 (85 °C), H4 (105 °C), H8; 22 GPIO.

### 4.9 ESP32-H2

- Supply: 3.0-3.6 V from a source of at least 0.35 A. ADC1 = GPIO1-5.
- Strapping pins: Espressif's sources disagree. The ESP-IDF v6.1 GPIO page lists GPIO2, GPIO3, GPIO8, GPIO9 and GPIO25; datasheet v1.3 lists only GPIO8, GPIO9 and GPIO25. Keep GPIO2 and GPIO3 free of loads that force a level at reset.
- Modules: H2-MINI-1 13.2 × 16.6 × 2.4 mm, MINI-1U 13.2 × 12.5 × 2.4 mm; H2S (2 MB) or H4S (4 MB); −40 to 105 °C; 123 mA peak at 18 dBm.

### 4.10 ESP32-P4

- MIPI CSI and DSI (2 lanes each), ISP, JPEG, H.264 encoder, 2D-DMA, PPA, Ethernet RMII, SDIO 3.0; QFN104 10 × 10 mm.
- No radio: an ESP32-C6 over SDIO with ESP-Hosted is the usual Wi-Fi/BLE companion (common practice).
- Revisions v1.3 (ESP32-P4NRW16/32, 360 MHz) and v3.2 (ESP32-P4NRW16X/32X, 400 MHz) are neither software- nor hardware-compatible. v3.2 needs ESP-IDF v5.5.3+ or v6.0+, and pin 54 becomes VDD_HP (NC on v1.3). v1.3 is headed for EOL: design for v3.2 only. Dev boards are renamed ESP32-P4X-Function-EVBoard and ESP32-P4X-EYE.
- Many rails (VDD_HP from an external DC-DC, flash, PSRAM, USB PHY, MIPI PHY): start from a core module or Espressif's reference design (common practice).

## 5. Minimum circuit per chip

All Wi-Fi chips: 3.3 V regulator ≥500 mA (C5 ≥600 mA), 10 µF+ bulk and 0.1 µF at the module 3V3 pin (22 µF + 0.1 µF on S3, per `pcb-design/references/esp32-hardware.md`), EN 10 kΩ / 1 µF, RESET button EN to GND, BOOT button boot pin to GND, test pads or a header for TX, RX, GND, EN and the boot pin.

| Chip | Boot-pin parts | Extra strapping parts | Programming path |
|---|---|---|---|
| ESP8266 | 10 kΩ pull-up on GPIO0 + button | 10 kΩ GPIO15 to GND; 10 kΩ GPIO2 to 3V3; 10 kΩ RST to 3V3 | USB-UART + auto-program (RTS to EN, DTR to GPIO0) |
| ESP32 | 10 kΩ pull-up on GPIO0 + button | nothing high on GPIO12; nothing low on GPIO15/GPIO5 if you want the log | USB-UART + auto-program |
| ESP32-S2 | 10 kΩ on GPIO0 + button | nothing high on GPIO45/46 | native USB on GPIO19/20 plus UART0 pads |
| ESP32-S3 | per `pcb-design/references/esp32-hardware.md` | | native USB; UART0 pads |
| ESP32-C2 | 10 kΩ on GPIO9 + button | 10 kΩ GPIO8 to 3V3 | USB-UART + auto-program (DTR to GPIO9) |
| ESP32-C3 | 10 kΩ on GPIO9 + button | 10 kΩ pull-ups on GPIO2 and GPIO8 | native USB GPIO18/19 |
| ESP32-C5 | 10 kΩ on GPIO28 + button | 10 kΩ GPIO27 to 3V3 | native USB GPIO13/14 |
| ESP32-C6 | 10 kΩ on GPIO9 + button | 10 kΩ GPIO8 to 3V3 | native USB GPIO12/13 |
| ESP32-H2 | 10 kΩ on GPIO9 + button | 10 kΩ GPIO8 to 3V3 | native USB GPIO26/27 |
| ESP32-P4 | 10 kΩ on GPIO35 + button | 10 kΩ GPIO36 to 3V3 | native USB-Serial/JTAG GPIO24/25 |

Native USB wiring (series resistors, ESD array, USB-C CC resistors) is the same as for the S3: `pcb-design/references/esp32-hardware.md` section 6.

## 6. Auto-program circuit (DTR/RTS)

esptool resets the chip by toggling DTR and RTS on the USB-UART bridge (CP210x, CH340/CH9102, FTDI). RTS controls EN; DTR controls the boot pin. Both lines are active low. Two NPN transistors stop the chip resetting when a terminal asserts both lines together.

Circuit (DevKitC style; transistor type and 10 kΩ base resistors are common practice, for example S8050 or MMBT3904):

- Q1: base through 10 kΩ to nDTR, emitter to nRTS, collector to EN.
- Q2: base through 10 kΩ to nRTS, emitter to nDTR, collector to the boot pin (GPIO0, GPIO9, GPIO28 or GPIO35).

| nDTR pin | nRTS pin | EN | Boot pin | Result |
|---|---|---|---|---|
| high | high | high | high | run |
| low | low | high | high | run (both asserted: no reset) |
| high | low | low | high | reset |
| low | high | high | low | boot pin held low while EN rises: download |

Truth table (computed) from the circuit. Rules:

- Keep 1-10 µF on EN; without it, auto-reset is unreliable, especially on Windows.
- If RTS wires straight to EN without the transistors, disable hardware flow control in terminal programs. On Linux, `stty -F /dev/ttyUSB0 -hupcl` stops RTS holding the chip in reset.
- Chips with USB-Serial/JTAG need no circuit. For an S2 on native OTG, rely on the BOOT button for recovery.
- USB-UART choices: CP2102N (Silicon Labs) or CH340C/CH9102F (WCH); CH340 and CH9102 may need a driver on older Windows and macOS releases (common practice).

## 7. Entering download mode

| Method | Chips | How |
|---|---|---|
| Manual | all | hold BOOT, press and release RESET (EN), release BOOT |
| Auto via bridge | all with UART0 wired to a bridge | esptool toggles DTR/RTS (section 6) |
| Native USB-Serial/JTAG | S3, C3, C5, C6, H2, P4 | esptool resets the chip through the USB peripheral; fails if firmware reconfigured the USB pins, crashed early, or is in deep sleep |
| USB OTG | S2 (and S3 OTG mode) | needs firmware support for reset; otherwise manual |
| Hold during connect | any board that resets but stays in the app | hold BOOT while esptool starts and through its reset |

Production: bring TX, RX, GND, 3V3, EN and the boot pin to pogo pads so a fixture can program boards without USB (common practice).

## 8. Power classes

| Chip (source) | TX peak | RX | Light-sleep | Deep-sleep |
|---|---|---|---|---|
| ESP8266 (chip) | 170 mA typical, 802.11b +17 dBm | 50 mA | 0.9 mA | 20 µA |
| ESP32 (WROOM-32E) | 379 mA | 112 mA | 0.8 mA (chip) | 10 µA (chip); 150 µA with ULP; 5 µA hibernation |
| ESP32-S2 (MINI-2) | 302 mA | 77 mA | 750 µA | 20-25 µA |
| ESP32-S3 (WROOM-1, per `pcb-design/references/esp32-hardware.md`) | 355 mA | 95-97 mA | (unverified: the S3 and S3-WROOM-1 power tables could not be read) | 7 µA (chip) |
| ESP32-C2 (chip) | 370 mA | 65 mA | 140 µA | 5 µA |
| ESP32-C3 (chip) | 335 mA | 84 mA | 130 µA | 5 µA |
| ESP32-C5 (WROOM-1, preliminary) | 313 mA (2.4 GHz), 403 mA (5 GHz) | 87 / 110 mA | 250 µA | 12 µA |
| ESP32-C6 (WROOM-1) | 382 mA | 78 mA | 180 µA (module datasheet v1.4: CPU and radio off, GPIOs high-impedance) | 7 µA (chip) |
| ESP32-H2 (chip) | 140 mA at 20 dBm | 24 mA | 85 µA | 7 µA |

Board-level sleep current is usually set by the regulator quiescent current, USB-UART bridge, LEDs and dividers, not by the chip. The Seeed XIAO ESP32C6 measures about 15 µA in deep sleep at 3.8 V; an AMS1117 alone draws milliamps (common practice).

Worked example (computed): an ESP32-C3 node wakes every 10 min, connects and posts for 1.5 s at an average of 100 mA (assumed), and sleeps at 20 µA board level. Average = 0.020 mA + 100 mA × 1.5 s / 600 s = 0.27 mA. A 2000 mAh cell lasts 2000 / 0.27 ≈ 7400 h ≈ 10 months. Cutting the connection time to 0.5 s with a static IP and a stored channel gives 0.103 mA and about 2.2 years. Wi-Fi connection time dominates; for longer life use BLE or 802.15.4 (ESP32-H2).

## 9. Modules, chips and RF certification

- Espressif modules hold the chip, crystal, flash, matching network, shield can and antenna, and carry their own RF certificates (listed per module on Espressif's certificates page). A host product that uses the module unchanged reuses those RF test reports; the product still needs its own EMC testing and labelling in each market (common practice).
- The certificates assume the tested antenna. For U-type modules, use a 2.4 GHz, 50 Ω antenna of the same type with gain ≤2.33 dBi; another type or higher gain can require more testing.
- A chip-down design needs your own RF layout, crystal and matching, and full radio certification. Choose it only for high volume, tight size or cost targets (common practice).
- Families: WROOM (18 mm wide; PCB antenna or U variant with U.FL / MHF I), MINI (13.2 mm wide; U variant with W.FL / MHF III), WROVER (classic ESP32 with PSRAM), SOLO (single-core classic ESP32). Antenna placement and keep-out rules: `pcb-design/references/esp32-hardware.md` section 8.
- Suffixes (common practice): N = flash MB, 85 °C; H = flash MB, 105 °C; R = PSRAM MB; X = newer chip revision (C3 v1.1, P4 v3.2).
- Modules are MSL 3; reflow once (`pcb-design/references/esp32-hardware.md` section 9).

## 10. Dev kits and their quirks

| Board | Chip / module | USB | Quirks |
|---|---|---|---|
| ESP32-DevKitC V4 | WROOM-32E/UE, WROVER-E/IE, SOLO-1 | micro-USB via bridge, auto-program | GPIO0 is used by the auto-flash circuit, so not for ADC; GPIO6-11 on headers belong to flash; early boards: remove C15 on GPIO0 |
| ESP32-S3-DevKitC-1 | S3-WROOM-1/1U/2 | USB-UART port + native USB port | RGB LED GPIO38 (v1.1) or GPIO48 (v1.0); octal-PSRAM versions lose GPIO35-37 |
| ESP32-C3-DevKitM-1 | C3-MINI-1/1U | micro-USB via bridge | RGB LED on GPIO8 (strapping); UART0 GPIO20 RX / GPIO21 TX; native USB on header pins GPIO18/19 |
| ESP32-C6-DevKitC-1 | C6-WROOM-1/1U, 8 MB | USB-C bridge + USB-C native | RGB LED GPIO8 (strapping); J5 jumper for module current measurement; GPIO0/1 shared with 32 kHz crystal |
| ESP32-C5-DevKitC-1 | C5-WROOM-1/1U | USB-C bridge + USB-C native | RGB LED GPIO27 (strapping); GPIO15 NC on PSRAM modules |
| Seeed XIAO ESP32C6 | C6, 4 MB | USB-C native | RF switch: drive GPIO3 low to enable, GPIO14 low = ceramic antenna, high = U.FL; 100 mA Li-ion charger; 21 × 17.8 mm |
| Seeed XIAO ESP32S3 / Sense | S3, 8 MB flash + 8 MB PSRAM | USB-C native | user LED GPIO21, active low; U.FL antenna; Sense adds OV2640 camera and SD card, which raise deep-sleep current to milliamps |
| LOLIN D1 mini V4 | ESP8266EX, 4 MB | USB-UART (CH340 driver linked) | A0 full scale 3.2 V via divider; D-pin names differ from GPIO numbers |
| LOLIN S2 mini | ESP32-S2FN4R2 | USB-C native OTG | no bridge: recovery by BOOT + RESET |
| LOLIN C3 mini | ESP32-C3FH4 | USB-C native | V1.0.0: Wi-Fi works only with TX power set to 8.5 dBm (`WiFi.setTxPower(WIFI_POWER_8_5dBm)`); V2.1.0 is current |
| Adafruit Feather / QT Py ESP32-S2, S3, C3; M5Stack Atom, Stamp | various | mostly native USB | some switch NeoPixel and sensor power with a GPIO: the Adafruit ESP32-S2 Feather must drive NEOPIXEL_POWER and I2C_POWER high before the NeoPixel and STEMMA QT port work (Adafruit pinout page); read each vendor's pinout before reusing pins |

Common mistakes with dev kits: using a strapping-pin LED or button for a load in the product, copying a dev kit's LDO (high quiescent current) into a battery design, and assuming D-pin labels equal GPIO numbers.

## Sources

- ESP32 datasheet: https://documentation.espressif.com/esp32_datasheet_en.html
- ESP32-S2 datasheet: https://documentation.espressif.com/esp32-s2_datasheet_en.html
- ESP32-S3 datasheet: https://documentation.espressif.com/esp32-s3_datasheet_en.pdf
- ESP32-C3 datasheet: https://documentation.espressif.com/esp32-c3_datasheet_en.html
- ESP32-C5 datasheet: https://documentation.espressif.com/esp32-c5_datasheet_en.html
- ESP32-C6 datasheet: https://documentation.espressif.com/esp32-c6_datasheet_en.html
- ESP32-H2 datasheet: https://documentation.espressif.com/esp32-h2_datasheet_en.html
- ESP32-P4 datasheet: https://documentation.espressif.com/esp32-p4_datasheet_en.html
- ESP8684 (ESP32-C2) datasheet: https://documentation.espressif.com/esp8684_datasheet_en.html
- ESP8266EX datasheet: https://documentation.espressif.com/0a-esp8266ex_datasheet_en.pdf
- ESP32-WROOM-32E/32UE datasheet: https://documentation.espressif.com/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.html
- espefuse set-flash-voltage (ESP32): https://docs.espressif.com/projects/esptool/en/latest/esp32/espefuse/set-flash-voltage-cmd.html
- ESP32-WROVER-E/IE datasheet: https://documentation.espressif.com/esp32-wrover-e_esp32-wrover-ie_datasheet_en.html
- ESP32-S2-MINI-2/2U datasheet: https://documentation.espressif.com/esp32-s2-mini-2_esp32-s2-mini-2u_datasheet_en.html
- ESP32-C3-MINI-1/1U datasheet: https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.html
- ESP32-C5-WROOM-1/1U datasheet: https://documentation.espressif.com/esp32-c5-wroom-1_wroom-1u_datasheet_en.html
- ESP32-C6-WROOM-1/1U datasheet: https://documentation.espressif.com/esp32-c6-wroom-1_wroom-1u_datasheet_en.html
- Adafruit ESP32-S2 Feather pinouts: https://learn.adafruit.com/adafruit-esp32-s2-feather/pinouts
- ESP32-C6-MINI-1/1U datasheet: https://documentation.espressif.com/esp32-c6-mini-1_mini-1u_datasheet_en.html
- ESP32-H2-MINI-1/1U datasheet: https://documentation.espressif.com/esp32-h2-mini-1_mini-1u_datasheet_en.html
- ESP8684-MINI-1/1U datasheet: https://documentation.espressif.com/esp8684-mini-1_mini-1u_datasheet_en.html
- ESP32-P4 PCN202600801 (revision v1.3 to v3.2): https://documentation.espressif.com/PCN202600801_ESP32-P4_Chip_Revision_v3.2_Upgrade_Chip_Revision_v1.3_Demand_Collection_and_EOL_Plan_Description.pdf
- esptool boot mode selection, ESP8266: https://docs.espressif.com/projects/esptool/en/latest/esp8266/advanced-topics/boot-mode-selection.html
- esptool boot mode selection, ESP32: https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html
- esptool boot mode selection, ESP32-C3: https://docs.espressif.com/projects/esptool/en/latest/esp32c3/advanced-topics/boot-mode-selection.html
- esptool boot mode selection, ESP32-C5: https://docs.espressif.com/projects/esptool/en/latest/esp32c5/advanced-topics/boot-mode-selection.html
- esptool boot mode selection, ESP32-P4: https://docs.espressif.com/projects/esptool/en/latest/esp32p4/advanced-topics/boot-mode-selection.html
- ESP-IDF ADC oneshot (ESP32): https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/adc_oneshot.html
- ESP-IDF v6.1 ADC oneshot (ESP32-C3, ADC2 not supported): https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32c3/api-reference/peripherals/adc/adc_oneshot.html
- ESP-IDF v6.1 GPIO (ESP32-H2, strapping pin list): https://docs.espressif.com/projects/esp-idf/en/v6.1/esp32h2/api-reference/peripherals/gpio.html
- ESP32-DevKitC user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
- ESP32-S3-DevKitC-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html
- ESP32-C3-DevKitM-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html
- ESP32-C5-DevKitC-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c5/esp32-c5-devkitc-1/user_guide.html
- ESP32-C6-DevKitC-1 user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitc-1/user_guide.html
- arduino-esp32 repository (supported SoCs): https://github.com/espressif/arduino-esp32
- ESP8266 Arduino core reference: https://arduino-esp8266.readthedocs.io/en/latest/reference.html
- Seeed XIAO ESP32C6: https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/
- Seeed XIAO ESP32S3: https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/
- NuttX XIAO ESP32S3 board page (LED GPIO21): https://nuttx.apache.org/docs/latest/platforms/xtensa/esp32s3/boards/esp32s3-xiao/index.html
- LOLIN D1 mini: https://www.wemos.cc/en/latest/d1/d1_mini.html
- LOLIN S2 mini: https://www.wemos.cc/en/latest/s2/s2_mini.html
- LOLIN C3 mini: https://www.wemos.cc/en/latest/c3/c3_mini.html
- LOLIN C3 mini V1.0.0: https://www.wemos.cc/en/latest/c3/c3_mini_1_0_0.html
- LCSC ESP-12F (C82891): https://www.lcsc.com/product-detail/_Ai-Thinker-_C82891.html
