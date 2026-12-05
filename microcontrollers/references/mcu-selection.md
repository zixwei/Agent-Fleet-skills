# Choosing a microcontroller, module or dev board

Use this file at the start of a project, before any schematic work, to pick the MCU family, the exact part and the form (bare chip, certified module or dev board on a carrier). It also answers "which board should I buy". Deep detail per family is in the sibling files: `microcontrollers/references/esp-family.md`, `avr-and-arduino.md`, `stm32.md`, `rp2040-rp2350.md`, `nrf52-nrf54.md` and `samd-ch32-and-others.md` (all under `microcontrollers/references/`). LCSC and JLCPCB part rules are in `pcb-design/references/part-selection.md`; the ESP32-S3 module design guide is `pcb-design/references/esp32-hardware.md`; toolchains are in `embedded-firmware/references/` (arduino-and-platformio, vendor-sdks, rtos-and-zephyr, micropython-circuitpython, rust-tinygo-and-others); LoRa, cellular and GNSS modules are in `peripherals/references/communication-modules.md`.

## Quick rules

- Decide the radio first; it narrows the vendor list most.
- Count I/O by type (digital in, digital out, ADC, PWM, UART, I2C, SPI, CAN, USB, Ethernet) and add 25 % spare pins; I2C expanders cover slow I/O cheaply.
- Default picks: Wi-Fi → ESP32-C3 (small) or ESP32-S3 (pins, PSRAM, USB). BLE → nRF52840, or nRF54L15 for new low-power designs. Thread/Zigbee/Matter → ESP32-C6 (mains) or ESP32-H2, nRF52840/nRF54L15, EFR32MG24 (battery). Cheap 32-bit control → STM32C0/G0 or CH32V003. Motor control and analog → STM32G4. USB device, PIO tricks or lowest-friction 32-bit → RP2040/RP2350. 5 V 8-bit → AVR DA/DB or tinyAVR 1-series; ATmega328P only for existing Arduino code.
- 5 V logic: AVR (1.8-5.5 V) and CH32V003 run at 5 V. STM32 parts run at 3.6 V maximum but many pins are 5 V tolerant. ESP32, RP2040 and Teensy 4 pins are not 5 V tolerant: level-shift. RP2350 (A4 stepping) pins are 5 V tolerant only while IOVDD is powered (`microcontrollers/references/rp2040-rp2350.md`).
- Battery life is set by sleep current with the RTC running and RAM retained, plus the energy per wake-up. Low-power STM32 (L4, U5, WB, WL), nRF54L and EFR32 parts hold RTC and RAM at about 1-3 µA; RP2040 needs about 180 µA, so power-gate it.
- For a USB device class (HID, MSC, MIDI) pick a part with a USB device peripheral (section 2). ESP32-C3/C6/H2 have USB-Serial/JTAG only: console and flashing, not a general USB device.
- Precision analog: STM32G4, EFR32MG24 (16-bit mode), SAMD51, or an external ADC. Do not plan precision measurements on the ESP32 ADC (common practice).
- Use a certified radio module unless volume pays for RF layout and certification.
- Check LCSC stock and the JLCPCB library class before you commit; most MCUs are Extended parts (`pcb-design/references/part-selection.md`).
- Prefer QFN, LQFP, TSSOP and SOIC packages for JLCPCB assembly and hand rework; take BGA or WLCSP only when the part has no alternative, or use a module that contains it.
- Compare whole-BOM cost: RP2040 needs external QSPI flash and a crystal; ESP32 and ESP8266 without native USB need a USB-UART bridge; a radio chip needs a crystal, matching network and certification.
- Use active parts only; ST publishes longevity dates (STM32F103C8: until 01/2036); avoid parts mid-revision change (ESP32-P4 v1.3 to v3.2 needs board changes).
- Pick a part with a cheap debug probe: ST-LINK (Nucleo), WCH-LinkE (CH32), Raspberry Pi Debug Probe (RP), on-board J-Link (Nordic DKs), built-in USB-JTAG (newer ESP32) (common practice).
- Do not design a product around clone dev boards (Blue Pill, unbranded Nanos); their MCUs are often remarked or clone silicon (common practice).

## 1. Decision procedure

Run these steps in order and write the answers into the project requirements file.

1. **Interfaces and I/O.** List every signal with type and count; mark which need hardware peripherals (CAN, USB, Ethernet, I2S, quadrature decoder, input capture) and which can be bit-banged. Add 25 % spare. A few slow signals over the limit call for an I2C expander (TCA9555-class), not a bigger MCU (common practice).
2. **Wireless.** Use the table in section 2. Radio choice fixes the vendor shortlist and usually the module.
3. **Performance.** Simple control and state machines: 8-bit or Cortex-M0+. Float DSP and control loops: Cortex-M4F/M33 with FPU. Graphics, audio, camera or ML: Cortex-M7, ESP32-S3 with PSRAM, ESP32-P4, i.MX RT. Clock alone misleads: a Cortex-M0+ has no FPU and no divide instruction (common practice). If the product needs a full web stack, databases, video, a GPU UI or USB host classes, check whether it needs Linux on an MPU instead: `embedded-linux` skill, section 1 of its SKILL.md (MCU or Linux).
4. **Memory.** Size RAM before flash. Worked example (computed): a 320 × 240 RGB565 frame is 320 × 240 × 2 = 153,600 bytes, 307,200 double-buffered: no AVR or SAMD21 (32 KB); fits RP2350 (520 KB) or ESP32-S3 with PSRAM; SAMD51 (192 KB) only single-buffered. Wi-Fi + TLS + OTA firmware on ESP32 typically needs 4 MB flash for two app slots (common practice).
5. **Power.** Compute average current from the duty cycle (section 6), with sleep current at the needed retention and temperature plus regulator quiescent current.
6. **USB.** Decide whether the product needs a USB device class (HID, MSC, MIDI, CDC), just a console, or nothing. Section 2 lists who has what.
7. **Analog quality.** Count channels, resolution and the accuracy you need in volts, not bits. Check reference options (internal reference, external VREF pin) and whether the ADC is usable while the radio is on.
8. **Toolchain and libraries.** Confirm the drivers you need exist for the chip in your framework (Arduino core, vendor SDK, Zephyr); a missing driver costs more than the chip saves.
9. **Team experience.** A family the team already ships beats a slightly better unknown one; count the cost of a new IDE, debugger and register model.
10. **Availability at LCSC/JLCPCB.** Search the JLCPCB library for the exact ordering code and package; for production, want stock of at least 10 times the build (common practice); prefer families with several packages. Procedure: `pcb-design/references/part-selection.md`.
11. **Price at the target quantity.** Price the MCU plus what it forces onto the BOM (crystal, flash, USB bridge, regulator, antenna) at 10, 100 and 1000 units, with the date checked.
12. **Radio certification.** For a radio product, pick a module with certificates for every target market and check the antenna rules (section 7).
13. **Long-term supply.** Prefer published longevity, several packages and second sources. GD32 parts often follow STM32 pinouts but are not register- or timing-identical: a port, not a drop-in (common practice).

## 2. Wireless and USB shortlist

| Need | Candidates | Notes |
|---|---|---|
| None | AVR, STM32, RP2040/RP2350, SAMD, CH32, RA4M1 | choose by I/O, analog and price |
| Wi-Fi 2.4 GHz | ESP32-C3, ESP32-S3, ESP32-C2, ESP32 classic | `microcontrollers/references/esp-family.md` |
| Wi-Fi 5 GHz | ESP32-C5 | dual-band Wi-Fi 6 |
| Wi-Fi + Bluetooth Classic audio | ESP32 classic | only ESP with BR/EDR |
| BLE only | nRF52832, nRF52840, nRF54L15, ESP32-C3, STM32WB55, EFR32MG24 | RX about 3-6 mA on Nordic, Silicon Labs and STM32WB vs 86 mA on ESP32-C3-MINI-1 |
| BLE Audio, direction finding | nRF5340 | dual core, network core runs the stack |
| Thread, Zigbee, Matter over Thread | ESP32-C6, ESP32-H2, ESP32-C5, nRF52840, nRF5340, nRF54L15, STM32WB55, EFR32MG24 | ESP32-C6 for mains devices with Wi-Fi |
| LoRa / sub-GHz | STM32WLE5 (radio inside), or any MCU plus a LoRa module | STM32WLE5 only comes in UFBGA73; use a module |
| Cellular, GNSS | any MCU plus a module | `peripherals/references/communication-modules.md` |
| USB device, full speed | 32U4, SAMD21/51, RA4M1, RP2040/2350, STM32F103/F411/L432/G431/U575, nRF52840, nRF5340, ESP32-S2/S3, CH32V203/V307, GD32VF103 | crystal-less USB (checked on STM32L432, H743, WB55) saves a crystal |
| USB high speed | i.MX RT1062, STM32H7, CH32V307 (PHY inside), ESP32-P4 | Teensy 4 device port runs at 480 Mbit/s; STM32H743-class parts reach 480 Mbit/s only on OTG_HS1 with an external ULPI PHY, otherwise both OTG ports run at full speed on internal FS PHYs (some newer H7 lines have an internal HS PHY: check AN4879) |
| Ethernet | STM32H7 (MAC), CH32V307 (GbE MAC + 10M PHY), ESP32-P4 (RMII), i.MX RT1062 (2 × 10/100 MAC) | or an SPI Ethernet chip on any MCU |

## 3. Comparison table

Representative parts with checked specs. Active and sleep figures are vendor typical values; "low-µA" means about 1-10 µA with RTC, "sub-µA" below 1 µA. The Toolchains and Arduino columns are common practice.

| Part | Core, max clock | Flash / RAM | Key peripherals | Wireless | USB | Active / sleep | Packages | Toolchains | Arduino |
|---|---|---|---|---|---|---|---|---|---|
| ATmega328P | AVR 8-bit, 20 MHz (Uno: 16 MHz) | 32 KB / 2 KB + 1 KB EEPROM | 23 I/O, 10-bit ADC, UART, SPI, I2C | none | none (Uno uses an ATmega16U2 bridge) | mA at 16 MHz / sub-µA power-down (unverified: Microchip datasheet not fetchable) | DIP-28, TQFP-32, QFN-32 (unverified: Microchip datasheet not fetchable) | avr-gcc, MPLAB X | reference platform |
| ATmega2560 | AVR 8-bit, 16 MHz (Mega) | 256 KB / 8 KB + 4 KB EEPROM | 86 I/O, 16 ADC ch, 4 UARTs, 6 timers | none | none (bridge) | mA class | TQFP-100 (unverified: Microchip datasheet not fetchable) | avr-gcc | excellent (Mega 2560) |
| ATmega32U4 | AVR 8-bit, 16 MHz (Leonardo) | 32 KB / 2.5 KB + 1 KB EEPROM | 12-ch 10-bit ADC, JTAG | none | FS/LS device | mA class | TQFP-44, QFN-44 (unverified: Microchip datasheet not fetchable) | avr-gcc | excellent (Leonardo, Pro Micro) |
| ATtiny85 | AVR 8-bit | 8 KB / 512 B + 512 B EEPROM | 6 I/O, 8-bit timers | none | none | µA-mA | DIP-8, 208 mil SOIC-8 (see `avr-and-arduino.md`) | avr-gcc | good (ATTinyCore) |
| ATtiny1614 (tinyAVR 1-series) | AVR 8-bit, 20 MHz | 16 KB / 2 KB + 256 B EEPROM (Microchip device-pack data; the product page says 128 B, check the datasheet) | 14 pins, UPDI programming, event system (event system unverified: Microchip datasheet not fetchable) | none | none | µA-mA | 14-pin; SOIC-14 (unverified: Microchip datasheet not fetchable) | avr-gcc, MPLAB X | good (megaTinyCore) |
| ATmega4809 (megaAVR 0-series) | AVR 8-bit, 20 MHz | 48 KB / 6 KB + 256 B EEPROM | same peripheral style as tinyAVR, UPDI programming | none | none | µA-mA | TQFP-48, VQFN-48, PDIP-40 | avr-gcc | good (Nano Every) |
| AVR128DA48 / DB48 | AVR 8-bit, 24 MHz over 1.8-5.5 V | 32, 64 or 128 KB / 4, 8 or 16 KB | 12-bit ADC, DAC; DB adds op-amps and multi-voltage I/O (unverified: Microchip datasheet not fetchable) | none | none | µA-mA | 28-64 pins | avr-gcc, MPLAB X | good (DxCore) |
| SAMD21G18 | Cortex-M0+, 48 MHz | 256 KB / 32 KB | 12-bit ADC, 10-bit DAC (unverified: DAC chapter of the Microchip online datasheet not found), SERCOM | none | FS device/host | mA / low-µA | QFN-48, TQFP-48 | arm-gcc, MPLAB X | good (Zero, XIAO, Feather M0) |
| SAMD51J19 | Cortex-M4F, 120 MHz | 512 KB / 192 KB | 2 × 12-bit 1 Msps ADC, 2 × 12-bit DAC, 6 SERCOM, crypto | none | FS device | tens of mA / low-µA (unverified: Microchip datasheet not fetchable) | 48-pin; I2S only on 64-pin | arm-gcc | good (Adafruit M4 boards) |
| RA4M1 (Uno R4) | Cortex-M4, 48 MHz | 256 KB / 32 KB + 8 KB data flash | 14-bit ADC, 12-bit DAC, CAN (external transceiver) | none | FS device (HID on Uno R4) | 8.3 mA at 48 MHz, peripheral clocks off | LQFP-64 10 × 10 on Uno R4 (R7FA4M1AB3CFM); 40 to 100 pins | Renesas FSP, arm-gcc | good (official, younger core) |
| STM32C011F6 | Cortex-M0+, 48 MHz | 32 KB / 6 KB | 18 I/O all 5 V tolerant, 12-bit 2.5 Msps ADC, 2 USART, I2C, SPI | none | none | low mA / sub-µA (unverified: ST current tables beyond the fetchable datasheet text) | TSSOP-20, UFQFPN-20 3 × 3 mm | STM32Cube, arm-gcc | good (STM32duino) |
| STM32F030F4 | Cortex-M0, 48 MHz | 16 KB / 4 KB | 12-bit ADC, USART, I2C, SPI; 2.4-3.6 V | none | none | mA | TSSOP-20 | STM32Cube | good |
| STM32G031K8 | Cortex-M0+, 64 MHz | 64 KB / 8 KB | 44 I/O max, 12-bit ADC (16-bit oversampled), LPUART, 2 × I2C, 2 × SPI; 1.7-3.6 V | none | none | low mA / sub-µA (unverified: ST current tables beyond the fetchable datasheet text) | 8 to 48 pins (K8: LQFP-32, UFQFPN-32) | STM32Cube | good |
| STM32F103C8 | Cortex-M3, 72 MHz | 64 KB / 20 KB | 37 I/O, 2 × 12-bit ADC, CAN, 3 USART | none | FS device | tens of mA | LQFP-48, UFQFPN-48 | STM32Cube | good; beware clone chips |
| STM32F411CE | Cortex-M4F, 100 MHz | 512 KB / 128 KB | 12-bit 2.4 Msps ADC, 5 SPI/I2S, SDIO | none | OTG FS | 100 µA/MHz / 1.8 µA Standby | UFQFPN-48, WLCSP-49 | STM32Cube | good ("Black Pill") |
| STM32G431CB | Cortex-M4F, 170 MHz | 128 KB / 32 KB | 2 × 4 Msps ADC, 4 DAC ch, 4 comparators, 3 op-amps, FDCAN, UCPD | none | FS device | tens of mA | LQFP-48, UFQFPN-48 | STM32Cube, motor-control SDK | good |
| STM32L432KC | Cortex-M4F, 80 MHz | 256 KB / 64 KB | 5 Msps ADC, 2 DAC, CAN, QSPI | none | FS device, crystal-less | 84 µA/MHz / Stop 2 1.0 µA, Shutdown 8 nA | UFQFPN-32 | STM32Cube | good (Nucleo-32) |
| STM32H743VI | Cortex-M7, 480 MHz | 2 MB / 1 MB (192 KB TCM) | 3 × 16-bit ADC, Ethernet, 2 × CAN FD, camera, FMC, QSPI | none | OTG HS + OTG FS | 275 µA/MHz with peripherals off, about 132 mA at 480 MHz (computed) / 2.95 µA Standby | LQFP-100, TFBGA-100 | STM32Cube | usable |
| STM32U575ZI | Cortex-M33 TrustZone, 160 MHz | 2 MB / 786 KB | 14-bit ADC, UCPD, crypto, tamper | none | OTG FS | 19.5 µA/MHz / Stop 2 4-9 µA, Shutdown 160 nA | 48 to 169 pins (ZI: LQFP-144) | STM32Cube, TF-M | usable |
| STM32WB55CG | Cortex-M4 64 MHz + M0+ radio core | 1 MB / 256 KB | Thread, Zigbee, BLE stack on M0+ | BLE 5.4, 802.15.4, +6 dBm | FS device | RX 4.5 mA, TX 5.2 mA at 0 dBm / Stop 2.1 µA | UFQFPN-48 | STM32Cube, STM32CubeWB | limited |
| STM32WLE5JC | Cortex-M4, 48 MHz | 256 KB / 64 KB | LoRa, (G)FSK, 150-960 MHz | LoRa, +22 dBm | none | RX 4.82 mA, TX 87 mA at 20 dBm / Stop 2 1.07 µA | UFBGA-73 only | STM32CubeWL | limited |
| RP2040 | 2 × Cortex-M0+, 133 MHz | external QSPI up to 16 MB / 264 KB | 30 GPIO, 4 × 12-bit ADC, 2 PIO × 4 state machines, 16 PWM | none (Pico W adds a CYW43439, see `rp2040-rp2350.md`) | FS device + host | tens of mA / about 180 µA deep sleep | QFN-56 7 × 7 mm | Pico SDK, arm-gcc | very good (arduino-pico) |
| RP2350A / B | 2 × Cortex-M33 or 2 × Hazard3 RISC-V, 150 MHz | external QSPI up to 32 MB (RP2354: 2 MB inside) / 520 KB | 30 or 48 GPIO, 4 or 8 ADC, 3 PIO blocks, HSTX, TrustZone, OTP | none | FS device + host | tens of mA / low-quiescent LDO sleep (figures not published on the overview page) | QFN-60 7 × 7, QFN-80 10 × 10 | Pico SDK | very good |
| ESP8266EX | L106, 160 MHz | external flash / under 50 KB free | 17 GPIO, 10-bit ADC 0-1 V | Wi-Fi 4 | none | 170 mA TX / 20 µA deep sleep | QFN-32; ESP-12F module | ESP8266 RTOS SDK | very good (legacy) |
| ESP32 | 2 × LX6, 240 MHz | external / 520 KB | 34 GPIO, 18 ADC ch, DAC, touch | Wi-Fi 4, BT Classic + BLE | none | 379 mA TX peak / 10 µA | modules | ESP-IDF | excellent |
| ESP32-S2 | LX7, 240 MHz | external / 320 KB | 43 GPIO, 20 ADC ch, touch | Wi-Fi 4 | OTG FS | 302 mA / 20-25 µA | modules | ESP-IDF | good |
| ESP32-S3 | 2 × LX7, 240 MHz | external, PSRAM / 512 KB | 45 GPIO, 20 ADC ch, PIE vector extensions | Wi-Fi 4, BLE 5 | OTG FS + Serial/JTAG | 355 mA / 7 µA | modules | ESP-IDF | excellent |
| ESP32-C2 | RISC-V, 120 MHz | in-package / 272 KB | 14 GPIO | Wi-Fi 4, BLE 5.3 | none | 370 mA / 5 µA | QFN-24 4 × 4; MINI module | ESP-IDF | IDF component only |
| ESP32-C3 | RISC-V, 160 MHz | in-package or external / 400 KB | 22 GPIO, 6 ADC ch | Wi-Fi 4, BLE 5 | Serial/JTAG | 335 mA / 5 µA | QFN-32 5 × 5; modules | ESP-IDF | excellent |
| ESP32-C5 | RISC-V 240 MHz + LP core | external, PSRAM / 384 KB | 29 GPIO | 2.4/5 GHz Wi-Fi 6, BLE, 802.15.4 | Serial/JTAG | 403 mA (5 GHz) / 12 µA (module) | QFN-48, LGA-48; modules | ESP-IDF | supported |
| ESP32-C6 | RISC-V 160 MHz + LP core | external or in-package / 512 KB | 30 GPIO, 7 ADC ch | Wi-Fi 6, BLE 5.3, 802.15.4 | Serial/JTAG | 382 mA / 7 µA | QFN-40, QFN-32; modules | ESP-IDF | good |
| ESP32-H2 | RISC-V, 96 MHz | in-package / 320 KB | 19 GPIO | BLE 5.3, 802.15.4 | Serial/JTAG | 140 mA at 20 dBm, 24 mA RX / 7 µA | modules | ESP-IDF | supported |
| ESP32-P4 | 2 × RISC-V 400 MHz | external / 768 KB + 16-32 MB PSRAM | MIPI CSI/DSI, H.264, ISP, Ethernet, 55 GPIO | none | USB 2.0 HS OTG | high / not listed | QFN-104 10 × 10 | ESP-IDF | supported |
| nRF52832 | Cortex-M4F, 64 MHz | 512/256 KB / 64/32 KB | 32 GPIO, 12-bit ADC, NFC-A, I2S, PDM | BLE, ANT, +4 dBm | none | RX 5.4 mA, TX 5.3 mA at 0 dBm / 1.6 µA idle with RTC | QFN-48 6 × 6, WLCSP | nRF Connect SDK (Zephyr), nRF5 SDK (legacy) | good (Adafruit, Seeed cores) |
| nRF52840 | Cortex-M4F, 64 MHz | 1 MB / 256 KB | 48 GPIO, QSPI, 12-bit ADC, NFC-A, CryptoCell; 1.7-5.5 V supply | BLE, Thread, Zigbee, 802.15.4, ANT, +8 dBm | FS device | RX 6.26 mA, TX 6.4 mA at 0 dBm / 3.16 µA with full RAM and RTC | aQFN-73 7 × 7, QFN-48 6 × 6, WLCSP | nRF Connect SDK | good |
| nRF5340 | Cortex-M33 128 MHz + M33 64 MHz network core | 1 MB / 512 KB + 256 KB / 64 KB | 48 GPIO, QSPI, TrustZone, CryptoCell-312 | BLE 5.4, LE Audio, Thread, Zigbee | FS, 12 Mbit/s | RX 2.7 mA, TX 3.4 mA at 0 dBm / 1.3 µA System ON idle | aQFN-94 7 × 7, WLCSP-95 | nRF Connect SDK | limited |
| nRF54L15 | Cortex-M33 128 MHz + RISC-V coprocessor | 1.5 MB NVM / 256 KB | 10-bit 2 Msps ADC, NFC, I2S, PDM | BLE (Channel Sounding), Thread, Zigbee, +8 dBm | none | RX 3.4 mA, TX 4.8 mA at 0 dBm / 0.7-2.9 µA | CSP-47, QFN-52, QFN-48, QFN-40 | nRF Connect SDK | limited |
| CH32V003 | RISC-V (QingKe V2A), 48 MHz | 16 KB / 2 KB | 18 I/O, 10-bit ADC, op-amp, USART, I2C, SPI, 1-wire SDI debug; 3.3 or 5 V | none | none | mA / Sleep and Standby modes (standby current unverified: WCH datasheet not fetchable) | TSSOP-20, QFN-20, SOP-16, SOP-8 | MounRiver Studio, GCC | WCH core (arduino_core_ch32) plus community cores |
| CH32V203 | RISC-V (QingKe V4B), 144 MHz | up to 64 KB / 20 KB | 37 I/O, 12-bit ADC, CAN, 4 UART, touch keys | none | 2 × FS (host/device + device) | down to 52 µA/MHz Run / standby current (unverified: WCH datasheet not fetchable) | TSSOP-20 to LQFP-64 | MounRiver Studio | WCH core (arduino_core_ch32) |
| CH32V307 | RISC-V (QingKe V4F, FPU), 144 MHz | 256 KB / 64 KB | GbE MAC + 10M PHY, 2 × CAN, 8 U(S)ART, SDIO, FSMC, 2 DAC | none | HS with PHY + FS OTG | tens of mA | LQFP-64, LQFP-100 | MounRiver Studio | WCH core (arduino_core_ch32) |
| GD32VF103CB | RISC-V (Bumblebee), 108 MHz | 128 KB / 32 KB | 2 × CAN, 2 ADC, 2 DAC, 3 USART | none | OTG FS | mA | LQFP-48 | GD32 SDK, PlatformIO | limited |
| GD32F303 | Cortex-M4, 120 MHz | 128 KB to 3 MB / 32-96 KB | 3 × 12-bit ADC, 2 × 12-bit DAC, CAN 2.0B, SDIO, EXMC, 3 USART + 2 UART (GD32F303ZK); 2.6-3.6 V | none | USB 2.0 FS | mA | LQFP-48 to LQFP-144 | GD32 SDK, Keil | limited |
| i.MX RT1062 (Teensy 4.0/4.1) | Cortex-M7, 600 MHz | external (Teensy 4.0: 2 MB) / 1024 KB (512 KB TCM) | 7 serial, 14 analog (10-bit default), CAN, I2S | none | 480 Mbit/s device + host | about 100 mA at 600 MHz | BGA only; use Teensy | MCUXpresso, Teensyduino | excellent (Teensyduino) |
| EFR32MG24 | Cortex-M33, 78 MHz | up to 1536 KB / 256 KB | 12-bit 1 Msps or 16-bit ADC, AI/ML accelerator on some parts, Secure Vault | Zigbee, Thread, Matter, BLE, up to 19.5 dBm | none | RX 4.4-5.1 mA, TX 5 mA at 0 dBm / EM2 1.3 µA | QFN-40 5 × 5, QFN-48 6 × 6 | Simplicity Studio | supported (Silicon Labs core: xG24 kits, XIAO MG24) |
| PIC16F / PIC18F (e.g. PIC18-Q43) | 8-bit PIC | small | core-independent peripherals (CLC, NCO, ADCC) | none | some parts | µA-mA | PIC18-Q43: 28, 40, 48 pins; smaller PIC16F parts and DIP options (unverified: Microchip datasheets not fetchable) | MPLAB X, XC8 | poor |

## 4. Pick this when

- **ATmega328P / 2560:** existing Arduino sketches, 5 V I/O, teaching. For new products, tinyAVR, AVR DA/DB or a Cortex-M0+ give more for less (common practice).
- **ATmega32U4:** 5 V USB HID devices (keyboards, macro pads).
- **ATtiny85:** 8-pin glue logic; for new designs prefer tinyAVR 0/1/2-series with one-wire UPDI programming (common practice).
- **AVR DA/DB:** modern 5 V 8-bit with 12-bit ADC and DAC; DB for op-amps or a second I/O voltage (unverified: Microchip datasheet not fetchable; check it before choosing).
- **SAMD21 / SAMD51:** 3.3 V USB devices with Arduino or CircuitPython; SAMD51 for DAC audio and 192 KB RAM.
- **RA4M1:** Uno R4 users needing Uno-shield compatibility, 5 V I/O, DAC and CAN.
- **STM32C0 / G0 / F0:** cost-driven 32-bit control; C0 replaces 8-bit parts at similar cost (common practice). **F1:** maintenance only; new boards take G0, G4 or F4 (common practice).
- **STM32F4:** general 100 MHz FPU work with USB OTG. **G4:** motor control, digital power, sensor front ends. **L4 / U5:** battery products with sub-µA standby; U5 adds TrustZone. **H7:** Ethernet, camera, large displays, Cortex-M7 DSP.
- **STM32WB / WL:** BLE/Thread (WB) or LoRa (WL) with ST tooling; buy WL as a module because of the BGA.
- **RP2040:** cheap USB devices and PIO protocols (WS2812, VGA, extra UARTs); not for coin-cell sleep. **RP2350:** the same jobs with more RAM, an FPU, secure boot or 48 GPIO.
- **ESP family:** any Wi-Fi product (`microcontrollers/references/esp-family.md` section 2).
- **nRF52832:** low-cost BLE without USB. **nRF52840:** BLE or Thread/Zigbee with USB; largest module ecosystem. **nRF5340:** LE Audio, direction finding. **nRF54L15:** new battery BLE/Thread designs without USB.
- **nRF52 software status:** nRF Connect SDK 3.4.0 declares the nRF52 Series feature complete: LTS fixes for five years, no new features (per the iot-systems reference, `iot-systems/references/thread-matter-zigbee.md`). Weigh this before starting a new nRF52 design.
- **CH32V003:** very low-cost glue logic and simple controllers where 16 KB / 2 KB suffices. **CH32V203 / V307:** low-cost USB, CAN or Ethernet if MounRiver tooling is acceptable.
- **GD32:** second source or cost-down of an STM32 design, after a port and requalification.
- **i.MX RT1062:** audio, fast USB and heavy DSP via Teensy 4.x; chip-down means BGA and external flash.
- **EFR32MG24:** Zigbee/Matter products needing high 802.15.4 sensitivity and certified stacks.
- **PIC16/PIC18:** existing Microchip code and small 5 V parts with core-independent peripherals; avoid for Arduino work.

## 5. Chip, module or dev board

| Form | Use when | Gains | Costs and risks |
|---|---|---|---|
| Dev board on headers | 1-20 units, prototypes | USB, regulator, buttons included; no RF work | size, unit cost, connectors under vibration, clone parts |
| Castellated board soldered to a carrier (XIAO, Pico) | 10-200 units | as above, lower profile | radio approval only if the board is certified; single-vendor supply |
| Certified radio module (WROOM, MINI, nRF modules) | radio products below very high volume | certified RF, antenna, crystal, flash; reflowed like an IC | higher unit price; MSL 3; antenna keep-out |
| Bare chip | non-radio MCUs; radio chips at high volume | lowest cost and area | crystal, flash (RP2040), RF matching, certification, fine-pitch DFM |

Rules: put non-radio MCUs on the board as chips (a few capacitors, reset and a programming header); use modules for radio MCUs (section 7); RP2040 chip-down needs a crystal and external QSPI flash (`microcontrollers/references/rp2040-rp2350.md`); a dev board on a carrier is acceptable at low volume if soldered or retained and its regulator and LEDs fit the power budget.

## 6. Power: compare with numbers

Average current = sleep current + (active current × active time + radio current × radio time) / period. Add regulator quiescent current and divider leakage.

Worked example 1 (computed): a sensor on a 220 mAh CR2032 (nominal, common practice) wakes each second for 2 ms at 5 mA and sleeps at 2 µA: average 0.002 + 5 × 0.002 / 1 = 0.012 mA, life 220 / 0.012 ≈ 18,300 h ≈ 2.1 years before derating. An RP2040 sleeping at about 180 µA empties the cell in 220 / 0.18 ≈ 1,200 h ≈ 51 days.

Worked example 2 (computed): an nRF54L15 advertising for 1 ms at 4.8 mA every second averages about 0.0048 mA from the radio; an ESP32-C3 posting over Wi-Fi for 1 s each minute at an assumed 100 mA averages 100 / 60 ≈ 1.7 mA, about 350 times more. Use BLE or 802.15.4 for battery nodes, Wi-Fi for mains or large batteries.

Sleep figures to compare (vendor typical): STM32L432 Shutdown 8 nA, Stop 2 1.0 µA; STM32U575 Shutdown 160 nA; STM32WLE5 Stop 2 with RTC 1.07 µA; EFR32MG24 EM2 1.3 µA; nRF54L15 0.7-2.9 µA; ESP32-C3 deep sleep 5 µA; ESP32 10 µA; RP2040 about 180 µA. Check what each figure retains (RAM, RTC, wake pins) before comparing.

## 7. Radio certification

- A certified module brings RF test reports for the markets on its certificate list. The host product still needs EMC testing, labelling where the market requires it, and the module's antenna conditions (common practice).
- External-antenna modules are certified with one antenna type and a maximum gain (Espressif U-type modules: 2.4 GHz, 50 Ω, up to 2.33 dBi); another type or higher gain can need extra testing.
- Chip-down radio designs need full radio testing in each market plus RF layout skill; budget it only at high volume (common practice).
- Treat a dev board as uncertified unless its vendor publishes radio certificates for the board itself, or the board carries a certified module used within that module's grant conditions (antenna, keep-out); check each board's certificates (common practice).

## 8. Common dev boards per family

| Family | Board | Good for |
|---|---|---|
| AVR | Arduino Uno R3 (328P + 16U2 bridge), Nano, Mega 2560 | shields, teaching, 5 V I/O |
| AVR | Leonardo, Pro Micro (32U4) | USB HID |
| AVR | Nano Every (ATmega4809, 20 MHz, 48 KB) | Nano footprint with a modern AVR |
| SAMD | Arduino Zero (SAMD21, EDBG debugger on board) | debugging Arduino code on Cortex-M0+ |
| SAMD | Adafruit ItsyBitsy M4 (SAMD51, 2 MB SPI flash, CircuitPython) | CircuitPython, DAC audio |
| RA4M1 | Arduino Uno R4 Minima (6-24 V VIN, 5 V I/O) | Uno shields with a 32-bit core |
| STM32 | Nucleo-32/64/144 (ST-LINK on board) | any STM32 evaluation; Nucleo-L432KC for low power |
| STM32 | "Black Pill" F401/F411 boards (common practice) | cheap F4 prototyping; buy a known vendor |
| RP2040/RP2350 | Raspberry Pi Pico, Pico W, Pico 2 | PIO, USB, castellated carrier mounting |
| ESP | DevKitC / DevKitM, XIAO, LOLIN | `microcontrollers/references/esp-family.md` section 10 |
| Nordic | nRF52840 DK (debug-out connector programs external boards), nRF5340 DK, nRF54L15 DK (all with on-board SEGGER J-Link) | Zephyr development, current measurement |
| CH32 | WCH EVT boards (e.g. CH32V003F4P, CH32V203G8U) plus WCH-LinkE probe | very low-cost logic |
| GD32V | Sipeed Longan Nano (GD32VF103CBT6, 160 × 80 LCD, microSD, USB-C) | RISC-V learning |
| i.MX RT | Teensy 4.0 (2 MB flash, about 100 mA, pins not 5 V tolerant), Teensy 4.1 | audio, fast USB, DSP |
| Silicon Labs, PIC | EFR32xG24 Dev Kit and Explorer Kit; Curiosity Nano kits (e.g. PIC18F57Q43 Curiosity Nano) | vendor evaluation with on-board debugger |

Board pitfalls: Nano clones often carry a CH340 bridge and an old bootloader (common practice); Uno R4 has 5 V I/O while most 32-bit boards are 3.3 V only.

## 9. Worked selection example

Requirement: mains-powered controller with 8 relay outputs, 6 opto inputs, 2 pulse inputs, an I2C display, RS-485, Wi-Fi configuration and OTA, in a 60 °C cabinet.

1. Wi-Fi → Espressif. I/O (computed): 8 + 6 + 2 + 2 (I2C) + 3 (RS-485 TX, RX, DE) = 21; with 25 % spare, 27.
2. ESP32-C3-MINI-1 exposes 15 GPIO, so it needs a 16-bit I2C expander (TCA9555-class) for relays and inputs. ESP32-S3-WROOM-1 has enough GPIO, but the glitch table in `pcb-design/references/esp32-hardware.md` section 5.2 limits which pins drive relays.
3. 60 °C rules out octal-PSRAM S3 variants (65 °C without ECC); N8 or H4 modules are fine. 4-8 MB flash without PSRAM holds Wi-Fi, web UI and OTA (common practice).
4. Decision: ESP32-S3-WROOM-1-N8 if pins and USB matter; ESP32-C3-MINI-1-H4X plus expanders if cost matters. Record the rejected option too.

## Sources

- Microchip ATmega328P: https://www.microchip.com/en-us/product/ATmega328P
- Microchip ATmega2560: https://www.microchip.com/en-us/product/ATmega2560
- Microchip ATmega32U4: https://www.microchip.com/en-us/product/ATmega32U4
- Microchip ATtiny85: https://www.microchip.com/en-us/product/ATtiny85
- Microchip ATtiny1614: https://www.microchip.com/en-us/product/ATtiny1614
- Microchip ATmega4809: https://www.microchip.com/en-us/product/ATmega4809
- Microchip ATmega4808/4809 data sheet (packages, UPDI): https://onlinedocs.microchip.com/g/GUID-4E9DA219-611B-4772-B5D3-9ED908198864
- Microchip AVR128DA48: https://www.microchip.com/en-us/product/AVR128DA48
- Microchip AVR128DB48: https://www.microchip.com/en-us/product/AVR128DB48
- Microchip pymcuprog device data, taken from Microchip's device packs (AVR DA/DB SRAM per flash size; ATtiny1614 UPDI): https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr128da48.py
- Microchip pymcuprog AVR64DA48: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr64da48.py
- Microchip pymcuprog AVR32DA48: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr32da48.py
- Microchip pymcuprog AVR128DB48: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr128db48.py
- Microchip pymcuprog AVR64DB48: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr64db48.py
- Microchip pymcuprog AVR32DB48: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/avr32db48.py
- Microchip pymcuprog ATtiny1614: https://raw.githubusercontent.com/microchip-pic-avr-tools/pymcuprog/main/pymcuprog/deviceinfo/devices/attiny1614.py
- Microchip ATSAMD21G18: https://www.microchip.com/en-us/product/ATSAMD21G18
- Microchip SAM D21 data sheet, QFN48/TQFP48 pinout: https://onlinedocs.microchip.com/oxy/GUID-22527069-B4D6-49B9-BACC-3AF1C52EB48C-en-US-20/GUID-935CDACA-EF53-406F-9B28-F657DADD258C.html
- Microchip PIC18F57Q43: https://www.microchip.com/en-us/product/PIC18F57Q43
- Microchip PIC18F57Q43 Curiosity Nano: https://www.microchip.com/en-us/development-tool/DM164150
- Renesas RA4M1 Group datasheet (packages, part-number decode, supply current): https://www.renesas.com/en/document/dst/ra4m1-group-datasheet
- Arduino Uno R4 Minima datasheet (R7FA4M1AB3CFM): https://docs.arduino.cc/resources/datasheets/ABX00080-datasheet.pdf
- Arduino Uno Rev3 datasheet: https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf
- Arduino Uno Rev3: https://docs.arduino.cc/hardware/uno-rev3/
- Arduino Mega 2560: https://docs.arduino.cc/hardware/mega-2560/
- Arduino Leonardo: https://docs.arduino.cc/hardware/leonardo/
- Arduino Zero: https://docs.arduino.cc/hardware/zero/
- Arduino Nano Every: https://docs.arduino.cc/hardware/nano-every/
- Arduino Uno R4 Minima: https://docs.arduino.cc/hardware/uno-r4-minima/
- Adafruit ItsyBitsy M4 (SAMD51): https://www.adafruit.com/product/3800
- ST STM32C011F6: https://www.st.com/en/microcontrollers-microprocessors/stm32c011f6.html
- ST STM32C011 datasheet: https://www.st.com/resource/en/datasheet/stm32c011f6.pdf
- ST STM32F030F4: https://www.st.com/en/microcontrollers-microprocessors/stm32f030f4.html
- ST STM32F030 datasheet (F030F4 SRAM and TSSOP20): https://www.st.com/resource/en/datasheet/stm32f030f4.pdf
- ST STM32G031K8: https://www.st.com/en/microcontrollers-microprocessors/stm32g031k8.html
- ST STM32G031 datasheet (K packages): https://www.st.com/resource/en/datasheet/stm32g031k8.pdf
- ST STM32F103C8: https://www.st.com/en/microcontrollers-microprocessors/stm32f103c8.html
- ST STM32F103x8/xB datasheet (C packages): https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- ST STM32F411CE: https://www.st.com/en/microcontrollers-microprocessors/stm32f411ce.html
- ST STM32G431CB: https://www.st.com/en/microcontrollers-microprocessors/stm32g431cb.html
- ST STM32L432KC: https://www.st.com/en/microcontrollers-microprocessors/stm32l432kc.html
- ST STM32H743VI: https://www.st.com/en/microcontrollers-microprocessors/stm32h743vi.html
- ST STM32H743/753 line (275 µA/MHz Run): https://www.st.com/en/microcontrollers-microprocessors/stm32h743-753.html
- ST AN4879, USB hardware and PCB guidelines for STM32: https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf
- ST Japan STM32H7 OTG FS/HS training (Japanese; ULPI needed for HS): https://www.stmcu.jp/wp/wp-content/uploads/files/presentation-ja/STM32H7/STM32H7-Peripheral-USB-On-The-Go-Full-and-High-Speed-interface-(OTG-FS-HS)-J-.pdf
- ST STM32U575ZI: https://www.st.com/en/microcontrollers-microprocessors/stm32u575zi.html
- ST STM32WB55CG: https://www.st.com/en/microcontrollers-microprocessors/stm32wb55cg.html
- ST STM32WLE5JC: https://www.st.com/en/microcontrollers-microprocessors/stm32wle5jc.html
- Raspberry Pi silicon overview (RP2040, RP2350, RP2354): https://www.raspberrypi.com/documentation/microcontrollers/silicon.html
- Nordic nRF52832: https://www.nordicsemi.com/Products/nRF52832
- Nordic nRF52832 product brief (currents): https://www.nordicsemi.com/-/media/Software-and-other-downloads/Product-Briefs/nRF52832-product-brief.pdf
- Nordic nRF52840: https://www.nordicsemi.com/Products/nRF52840
- Nordic nRF52840 product brief v2.3 (Simplified Chinese edition, Nordic-hosted; currents): https://cd0.nordicsemi.com/-/media/Software-and-other-downloads/Product-Briefs/Translated-versions/11_nRF52840-SoC-2.3_SC.pdf
- Nordic nRF5340: https://www.nordicsemi.com/Products/nRF5340
- Nordic nRF5340 product brief (currents, USB): https://cd0.nordicsemi.com/-/media/Software-and-other-downloads/Product-Briefs/nRF5340-SoC-PB.pdf
- Nordic nRF54L15: https://www.nordicsemi.com/Products/nRF54L15
- Nordic nRF52840 DK: https://www.nordicsemi.com/Products/Development-hardware/nRF52840-DK
- Nordic nRF5340 DK: https://www.nordicsemi.com/Products/Development-hardware/nRF5340-DK
- Nordic nRF54L15 DK: https://www.nordicsemi.com/Products/Development-hardware/nRF54L15-DK
- WCH CH32V003 (openwch): https://github.com/openwch/ch32v003
- WCH CH32V20x (openwch): https://github.com/openwch/ch32v20x
- WCH CH32V307 (openwch): https://github.com/openwch/ch32v307
- WCH Arduino core for CH32 (openwch; EVT boards, WCH-LinkE): https://github.com/openwch/arduino_core_ch32
- GigaDevice GD32VF103CBT6: https://www.gigadevice.com/product/mcu/mcus-product-selector/gd32vf103cbt6
- GigaDevice GD32F30x series: https://www.gigadevice.com/product/mcu/main-stream-mcus/gd32f30x-series
- GigaDevice GD32F303ZKT6: https://www.gigadevice.com/product/mcu/mcus-product-selector/gd32f303zkt6
- Sipeed Longan Nano (GD32VF103CBT6): https://wiki.sipeed.com/hardware/en/longan/Nano/Longan_nano.html
- PJRC Teensy 4.0: https://www.pjrc.com/store/teensy40.html
- NXP i.MX RT1060 crossover MCU (packages, Ethernet): https://www.nxp.com/products/i.MX-RT1060
- Silicon Labs EFR32MG24: https://www.silabs.com/wireless/zigbee/efr32mg24-series-2-socs
- Silicon Labs Arduino core: https://github.com/SiliconLabs/arduino
- Espressif datasheets and module datasheets: see the Sources section of `microcontrollers/references/esp-family.md`
- ESP32-C3 series datasheet (QFN32 5 × 5 mm): https://documentation.espressif.com/esp32-c3_datasheet_en.html
- ESP32-WROOM-32E/32UE datasheet (antenna gain rule): https://documentation.espressif.com/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.html
- ESP32-P4 PCN202600801: https://documentation.espressif.com/PCN202600801_ESP32-P4_Chip_Revision_v3.2_Upgrade_Chip_Revision_v1.3_Demand_Collection_and_EOL_Plan_Description.pdf
- arduino-esp32 repository: https://github.com/espressif/arduino-esp32
