# SAMD, CH32 and other MCU families

Use this file when a design or an existing board uses a Microchip SAMD21/SAMD51, a WCH part (CH32V003, CH32V203, CH32V307, CH552, CH58x), a GigaDevice GD32, the Renesas RA4M1 of the Uno R4, the NXP i.MX RT1062 of the Teensy 4.x, or one of the smaller families covered briefly here (NXP LPC/Kinetis, Silicon Labs EFM8/EFR32, Microchip PIC, TI MSP430, Artery AT32). It ends with a cheap-MCU comparison and migration notes. Neighbouring files: family choice in `microcontrollers/references/mcu-selection.md`; STM32 in `microcontrollers/references/stm32.md`; AVR and Arduino boards in `microcontrollers/references/avr-and-arduino.md`; RP2040 in `microcontrollers/references/rp2040-rp2350.md`; nRF52 in `microcontrollers/references/nrf52-nrf54.md`; ESP32 in `microcontrollers/references/esp-family.md`. Debug probes and flashing: `embedded-firmware/references/flashing-and-debugging.md`; vendor SDKs: `embedded-firmware/references/vendor-sdks.md`; part sourcing: `pcb-design/references/part-selection.md`.

## Quick rules

- SAMD21/SAMD51 are 3.3 V only. Feed nothing above VDD into any pin, and expect 7 mA per pin on Arduino SAMD boards.
- On SAMD21 put SWD (PA30 SWCLK, PA31 SWDIO, RESET, 3.3 V, GND) on pads or a header even if you plan to use the UF2 bootloader; a blank chip has no bootloader.
- UF2 on SAMD21 occupies the first 8 KB (application at 0x2000); on SAMD51 16 KB (application at 0x4000). Double-tap reset enters it.
- Give the SAMD21 a 32.768 kHz crystal on PA00/PA01 when you need an accurate RTC or a clock reference for the 48 MHz DFLL; the Adafruit Feather M0 carries one.
- CH32V003 programs over one wire (SWIO on PD1) with a WCH-LinkE or minichlink-compatible probe. Never reuse PD1 for anything else.
- The CH32V003 runs from 3.3 V or 5 V directly; it has 16 KB flash, 2 KB SRAM, one USART, a 10-bit ADC and no USB.
- On the SOP-8 CH32V003J4M6, pin 8 bonds PD1, PD4 and PD5 together and pin 1 bonds PD6 and PA1: firmware must leave the unused member of each pair as an input.
- CH32V203 and CH32V307 are RISC-V. ST-Link and STM32 HAL binaries do not work; use WCH-LinkE and the WCH SDK, ch32fun or the openwch Arduino core.
- Treat GD32F1/F3 as pin-compatible with STM32F1 but not timing-identical: recheck clock start-up, flash wait states, ADC calibration and any delay loops.
- The RA4M1 on the Uno R4 runs at 5 V but its board pins are rated 8 mA each.
- Teensy 4.x (i.MX RT1062) pins are not 5 V tolerant; PJRC recommends at most 4 mA per pin.
- MSP430 Spy-Bi-Wire shares RST: use a 47 kΩ pull-up and a small RST capacitor (1.1 nF at most in Spy-Bi-Wire mode, section 10).
- For PIC, put the 5 ICSP signals (MCLR/VPP, VDD, VSS, PGD, PGC) on a 1x6 header or pads.
- Choose a module (EFR32 MGM240S, NINA, ESP32) rather than a bare radio SoC unless you can do RF layout and certification.
- Include an LCSC part number only after opening its product page; most of these families have many near-identical suffixes.
- For the lowest BOM cost with Arduino support, compare CH32V003 (about 0.25 USD at 50+) and CH552 (about 0.37 USD at 100+) before reaching for an ATmega328P (about 1.83 USD at 30+); LCSC prices as of October 2026, recheck.

## 1. Microchip SAMD21 and SAMD51

When to use: 3.3 V Arduino-compatible designs that need native USB (HID, CDC, mass storage), CircuitPython, or compatibility with Arduino Zero/MKR or Adafruit M0/M4 code. For new designs without that requirement, an RP2040 (lower cost) or an STM32 (wider range) is usually a better fit.

| Part | Core | Flash / SRAM | Package | KiCad footprint |
|---|---|---|---|---|
| ATSAMD21G18A | Cortex-M0+, 48 MHz | 256 KB / 32 KB | TQFP-48 | `Package_QFP:TQFP-48_7x7mm_P0.5mm` |
| ATSAMD21E18A | Cortex-M0+, 48 MHz | 256 KB / 32 KB | TQFP-32 | `Package_QFP:TQFP-32_7x7mm_P0.8mm` |
| ATSAMD51J19A | Cortex-M4F, 120 MHz | 512 KB / 192 KB | TQFP-64 | `Package_QFP:TQFP-64_10x10mm_P0.5mm` |

The SAMD21G18A is the chip of the Arduino Zero, MKR series and Nano 33 IoT; the SAMD51J19A is used on Adafruit's Metro M4 with 2 MB QSPI flash.

### 1.1 Minimum circuit (SAMD21G, TQFP-48)

Pin numbers from KiCad symbol `ATSAMD21G18A-A`:

| Pin | Signal | Connection |
|---|---|---|
| 1, 2 | PA00/XIN32, PA01/XOUT32 | 32.768 kHz crystal with load capacitors (optional) |
| 6 / 5 | VDDANA / GNDANA | 3.3 V through a ferrite or directly, 100 nF + 1 µF (common practice) |
| 17, 36 | VDDIO | 3.3 V, 100 nF each |
| 18, 35, 42 | GND | ground plane |
| 33, 34 | PA24 / PA25 | USB D- / D+ (series resistors per your reference design) |
| 40 | RESET | 10 kΩ pull-up and reset button (common practice) |
| 43 | VDDCORE | internal regulator output: 1 µF to GND only, no load (common practice; unverified: Microchip datasheet blocked by robots.txt) |
| 44 | VDDIN | 3.3 V, 100 nF |
| 45, 46 | PA30 / PA31 | SWCLK / SWDIO |

Use a 3.3 V LDO with at least 150 mA headroom (Adafruit's Feather M0 regulator is rated 500 mA peak). Route USB as a 90 Ω pair (`pcb-design/references/stackups-and-routing.md`) and add ESD protection at the connector (`pcb-design/references/protection-and-mains-safety.md`).

Clocking: the 48 MHz DFLL can lock to the 32.768 kHz crystal (Zero, Feather M0) or, for USB-only products, recover its reference from USB start-of-frame packets, which removes the crystal (common practice; confirm in the datasheet's clock chapter before omitting it).

### 1.2 Programming and debug

- SWD with any CMSIS-DAP, J-Link or Atmel-ICE probe; the Arduino Zero has an on-board EDBG debugger that also provides a virtual COM port. Use a 10-pin 1.27 mm Cortex debug header or test pads (common practice).
- UF2 bootloader (Microsoft uf2-samdx1, derived from SAM-BA): appears as a USB drive, accepts 512-byte-block UF2 files, shows `CURRENT.UF2` and `INFO_UF2.TXT`, and also speaks the SAM-BA/BOSSA protocol the Arduino IDE uses. Double-tap reset to stay in it.
- BOOTPROT fuse protects the bootloader. The updater sets it to 0x7 (off) to rewrite the bootloader and back to 0x2 (8 KB) afterwards. OpenOCD's `at91samd bootloader` command is described as buggy (it can write both fuse words to 0xFFFFFFFF); use the project's `fuses.tcl` script.
- A fresh flash over OpenOCD writes 16 KB and overwrites the start of any application.

### 1.3 Toolchains and Arduino support

Arduino SAMD core (Zero, MKR, Nano 33 IoT), Adafruit SAMD core (M0/M4 boards), CircuitPython, PlatformIO, and Microchip's own tools. On the Zero, `Serial` is the EDBG programming port and `SerialUSB` the native port (common practice).

### 1.4 Pitfalls

- No EEPROM: emulate it in flash with wear levelling (`embedded-firmware/references/persistence-and-power-fail.md`).
- 3.3 V only; Arduino states that voltages above 3.3 V on any Zero pin can damage it.
- Per-pin current on Arduino SAMD boards is 7 mA; drive LEDs and loads through transistors.
- Code ported from AVR: `int` is 32-bit, PROGMEM is unnecessary, direct port writes differ.
- LCSC: check stock and the exact suffix (A/B/D/L revisions) before committing; no part number is given here.

## 2. WCH CH32V003

When to use: the cheapest useful 32-bit MCU for small control tasks (buttons, LEDs, a sensor, a UART or I2C slave), especially on 5 V boards where it can run without a regulator.

| Item | Value |
|---|---|
| Core | QingKe RISC-V2A, 48 MHz, two-level interrupt nesting |
| Memory | 16 KB flash, 2 KB SRAM |
| Supply | 3.3 V or 5 V (WCH); check the datasheet for exact limits |
| Peripherals | 1 USART, 1 I2C, 1 SPI, 10-bit ADC, op-amp/comparator, one 16-bit advanced timer, one general timer, DMA, 18 I/O |
| Debug | 1-wire serial debug interface (SDI), pin PD1 |
| Packages | TSSOP-20 (F4P6), QFN-20 (F4U6), SOP-16 (A4M6), SOP-8 (J4M6) |

LCSC C5299908 is the CH32V003F4U6 (QFN-20): 0.3152 USD at the 5-piece minimum and 0.2537 USD at 50+, about 4,100 in stock, as of October 2026, recheck. Look up the TSSOP-20 and SOP-8 variants separately.

KiCad symbols (library `MCU_WCH_CH32V0`) and footprints: `CH32V003FxPx` `Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm`; `CH32V003FxUx` `Package_DFN_QFN:QFN-20-1EP_3x3mm_P0.4mm_EP1.65x1.65mm`; `CH32V003AxMx` `Package_SO:SOP-16_3.9x9.9mm_P1.27mm`; `CH32V003JxMx` `Package_SO:SOP-8_3.9x4.9mm_P1.27mm`.

### 2.1 Pins that matter

- TSSOP-20: 9 VDD, 7 VSS, 18 PD1 (SWIO), 4 PD7 (NRST, optional), 5/6 PA1/PA2 (crystal, optional), 2 PD5 (USART TX in ch32fun examples).
- SOP-8: 1 PD6/PA1, 2 VSS, 3 PA2, 4 VDD, 5 PC1, 6 PC2, 7 PC4, 8 PD1/PD4/PD5. Pin 8 carries SWIO and the default USART TX, so printf must go over the debug link (ch32fun supports this at about 400 kbaud) rather than the UART if you keep SWIO usable.

### 2.2 Minimum circuit

100 nF at VDD plus 1 to 10 µF bulk (common practice); a 3-pin programming header (SWIO, GND, VDD); optional NRST button with pull-up on PD7; optional HSE crystal on PA1/PA2. The internal oscillator drives the 48 MHz system clock, so most designs fit no crystal.

### 2.3 Programming, tools and Arduino support

- Probes: WCH-LinkE (official), or with the open-source minichlink tool: ESP32-S2-based programmer, NHC-Link042, Ardulink (an Arduino as programmer), rv003usb-based programmers.
- ch32fun (formerly ch32v003fun): bare-metal headers, `make` with a gcc RISC-V toolchain, minichlink for flashing, gdbserver for debugging, printf over SWIO. Supports CH32V003, V002 to V007, X035, V103, V203, V208, V30x and CH57x/CH58x/CH59x.
- WCH's MounRiver Studio (MRS) IDE with the WCH SDK. Keep WCH-LinkE firmware current; the openwch Arduino core says upload failures on Windows usually mean the probe firmware does not match the latest MRS.
- Arduino: openwch `arduino_core_ch32` (CH32V00x, V10x, V20x, V30x, X035), Boards Manager URL `https://github.com/openwch/board_manager_files/raw/main/package_ch32v_index.json`, IDE 2.0 or later, WCH-LinkE for upload. Early releases lacked SPI and I2C master (added in 1.0.2).

### 2.4 Pitfalls

- PD1 is required for programming and debugging; ch32fun warns not to reuse it. If firmware turns PD1 into GPIO or sleeps immediately, recover by holding the chip in reset or power-cycling while the probe connects (common practice).
- No EEPROM, no USB, 16 KB flash: Arduino's core fills it quickly; use ch32fun for anything non-trivial.
- Only one USART; I2C and SPI pin remapping is limited on the 8-pin part.

## 3. WCH CH32V203 and CH32V307

| Item | CH32V203 | CH32V307 | STM32F103C8T6 (reference) |
|---|---|---|---|
| Core | QingKe V4B RISC-V, 144 MHz | RISC-V with FPU, 144 MHz | Cortex-M3, 72 MHz |
| Flash / SRAM | 64 KB / 20 KB (V203 listing) | 256 KB / 64 KB | 64 KB / 20 KB |
| USB | FS host/device + FS device | HS host/device with PHY, FS OTG | FS device |
| Other | CAN, 2 op-amps, 4 UARTs, 12-bit ADC, TouchKey | GbE MAC + 10M PHY, 2 CAN, 2 x 12-bit DAC, 80 I/O | CAN, 3 USARTs |
| Packages | TSSOP-20, QFN-28, QFN-48, LQFP-32, LQFP-48 | LQFP-64M, LQFP-100 | LQFP-48 |
| Debug | 2-wire serial debug (WCH-LinkE) | 2-wire serial debug | SWD |

WCH lists the supply as "2.5 V or 3.3 V, GPIO supplied independently"; design for 3.3 V. The CH32V208 adds BLE 5.3 and 10M Ethernet (MAC+PHY) with 128 KB/64 KB.

The STM32F103C8T6 (LCSC C8734) costs 1.65 USD at quantity 1, about 4,700 in stock (as of October 2026, recheck); the CH32V203 is a common lower-cost substitute (common practice; compare prices before choosing).

Pin compatibility: in KiCad, the LQFP-48 CH32V30x symbol (`CH32V30xCxTx`, footprint `Package_QFP:LQFP-48_7x7mm_P0.5mm`) places VBAT (1), OSC_IN/OSC_OUT (5/6), VSSA/VDDA (8/9), the VSS/VDD pairs (23/24, 35/36, 47/48), PA11/PA12 USB (32/33) and BOOT0 (44) on the same pins as the STM32F103C8. Check the specific CH32V203 datasheet pinout before reusing a Blue Pill layout; firmware must be rebuilt for RISC-V regardless.

Programming: WCH-LinkE over the 2-wire debug pins, or WCH's built-in USB ISP bootloader on parts with USB (ch32fun and minichlink support it). Arduino via openwch core (CH32V203G8U, CH32V307VCT6 boards).

Use the CH32V203 for cheap USB devices or CAN nodes at 3.3 V; use the CH32V307 when you need high-speed USB or Ethernet on a budget and accept a smaller ecosystem than STM32F4/F7.

## 4. WCH CH552 and CH58x

CH552: enhanced 8051 at 24 MHz; 16 KB flash (14 KB application plus 2 KB bootloader); 256 B internal RAM plus 1 KB xRAM; 3.3 to 5 V with a built-in regulator; full- and low-speed USB device with transceiver; up to 17 GPIO; SOP-16 (CH552G). LCSC C111292 (CH552G): 0.75 USD at 1, 0.37 USD at 100, about 8,700 in stock (as of October 2026, recheck).

- Arduino via ch55xduino (Boards Manager URL `https://raw.githubusercontent.com/DeqingSun/ch55xduino/ch55xduino/package_ch55xduino_mcs51_index.json`). It compiles C, not C++ (no classes), defaults to a USB CDC stack (VID/PID 1209:C550), reserves 148 bytes of xRAM for USB endpoints and gives 8-bit analog input on P1.1, P1.4, P1.5 and P3.2.
- First upload to a blank chip: disconnect, add a pull-up of about 10 kΩ from D+ to 5 V, reconnect and upload; chips already running ch55xduino firmware enter the bootloader automatically. Put that pull-up behind a button or solder pads.
- Use it for USB HID gadgets, macro pads and USB-to-something adapters where a 32U4 is too expensive.

CH58x (CH582, CH583): QingKe V4A RISC-V with BLE 5.3 (2 Mbps PHY, up to +6 dBm), two full-speed USB host/device controllers, 12-bit ADC, touch-key, 4 UARTs. The CH583 has 512 KB flash and 32 KB SRAM, QFN-48 or QFN-28, and runs from 1.7 V; check CH582 memory and pin counts in its own datasheet. ch32fun supports CH58x. Consider it against the nRF52 family for cost-sensitive BLE; the nRF52 has far better documentation and certified modules.

## 5. GigaDevice GD32F1/F3 and GD32VF103

GD32F103/F303 follow the STM32F103 pinout and peripheral register layout closely and run faster: up to 108 MHz on the Cortex-M3 GD32F103 and up to 120 MHz on the GD32F303, which uses a Cortex-M4 (GigaDevice product pages; both 2.6–3.6 V). Differences reported by users and worth checking (common practice; unverified apart from the USB item: the GD32F10x user manual body could not be extracted):

- Flash: a zero-wait-state region followed by slower flash on larger parts; code placed beyond it runs slower. STM32 wait-state settings are harmless but not meaningful.
- HSE start-up takes longer; raise the HSE start-up timeout in STM32-derived startup code.
- ADC needs a delay between power-on and calibration.
- At 96 or 120 MHz the USB clock needs a different prescaler: the GD32F103 clock tree divides the PLL by 1, 1.5, 2 or 2.5 for the 48 MHz USB clock, and the GD32F303 adds 3, 3.5 and 4 (GigaDevice datasheets).
- Software delay loops and bit-banged timing calibrated on STM32 run faster.
- Some ST tools refuse non-ST chips; use J-Link, a CMSIS-DAP probe or GD-Link over SWD.
- Chips sold as "STM32F103" on cheap boards are sometimes GD32 or other clones; read the marking.

Arduino: CommunityGD32Cores ArduinoCore-GD32 (work in progress; tested on GD32F303CC, GD32F303ZE, GD32F307VG and GD32F190 boards; Arduino IDE board URL and PlatformIO with ST-Link debugging). Production firmware usually uses GigaDevice's firmware library or ported STM32 code.

GD32VF103: RISC-V version of the GD32F103 family. The GD32VF103CBT6 has 128 KB flash and 32 KB SRAM, 3 USARTs, 2 I2C, 3 SPI, 2 CAN, USB FS OTG, 2 ADCs and 2 DACs (Sipeed Longan Nano). Debug over JTAG, not SWD. Superseded in practice by the CH32V and newer GD32 RISC-V parts; use only for existing designs.

## 6. Renesas RA4M1 (Arduino Uno R4)

R7FA4M1AB3CFM: Cortex-M4F at 48 MHz, 256 KB flash, 32 KB SRAM, 8 KB data flash (EEPROM emulation), USB FS, 14-bit ADC, 12-bit DAC, op-amp, CAN (needs an external transceiver). On the Uno R4 it runs from 5 V (about 4.7 V on USB because of a Schottky diode), the board VIN is 6 to 24 V through an ISL854102 buck, pins are rated 8 mA, and a 10-pin SWD connector is fitted. A crashed sketch is recovered by double-tapping reset right after power-up. Use the RA4M1 when you want a 5 V Arm part with DAC and CAN, or Uno R4 compatibility; Arduino's Renesas core and Renesas' FSP are the toolchains.

## 7. NXP i.MX RT1062 (Teensy 4.x), LPC and Kinetis

Teensy 4.1: i.MX RT1062 Cortex-M7 at 600 MHz (24 MHz crystal plus PLL, 32.768 kHz RTC crystal), 1024 KB RAM (512 KB tightly coupled), 8 MB flash, two pads for 8 MB PSRAM, DP83825 10/100 Ethernet PHY (magjack kit separate), 4-bit SDIO micro-SD, USB host at 480 Mbit/s, 55 I/O. 3.3 V logic, not 5 V tolerant, 4 mA recommended per pin, about 100 mA at 600 MHz. A separate bootloader chip handles programming through the Teensy Loader; lockable variants encrypt firmware. Use Teensyduino, PlatformIO or Makefiles.

When to use: audio, high-rate control, many-channel I/O or USB high-speed in a hobby or low-volume product. Design the Teensy in as a module (common practice). NXP's IMXRT1060CEC data sheet shows what a custom RT1062 board involves: a 196-ball MAPBGA (12 × 12 mm at 0.8 mm pitch, or 10 × 10 mm at 0.65 mm), external boot memory because the chip has a 128 KB boot ROM and 1 MB RAM but no on-chip flash (quad SPI NOR with execute-in-place is one listed option), and a defined power-up: VDD_SNVS_IN first (or tied to VDD_HIGH_IN), a 5–15 ms RC delay before DCDC_PSWITCH, and POR_B held low until the last rail is up. Read NXP's hardware design guide before starting.

NXP LPC (for example LPC11xx, LPC55xx) and Kinetis (KL, K20 and others) are general-purpose Arm families supported by MCUXpresso IDE and SDK, debugged over SWD; KiCad ships symbols for many of them (`MCU_NXP_LPC`, `MCU_NXP_Kinetis`). LPC parts carry an on-chip ROM bootloader for in-system programming, but the interfaces differ: on the LPC111x a low level on PIO0_1 during reset starts the ISP handler, while the LPC55S6x bootloader accepts UART (Flexcomm 0 with auto-baud), SPI, I2C and USB HID, with PIO0_5 sampled at reset. Check the interface list in each part's data sheet. Pick them when the customer or a reference design already uses NXP; otherwise STM32 offers more stock at LCSC (check).

## 8. Silicon Labs EFM8 and EFR32

EFM8 Busy Bee: pipelined 8051 at up to 50 MHz (BB10 sub-family 25 MHz), 2 to 64 KB flash, 0.25 to 4.25 KB RAM, 2.2 to 3.6 V supply with 5 V-tolerant I/O, packages QFN-20 to QFN-32, QFP-32 and SOIC-16. Debug and programming use the 2-wire C2 interface; tools are Simplicity Studio and the Silicon Labs SDKs. Some parts carry EOL or NRND tags; check each one. KiCad symbols exist (`MCU_SiliconLabs`, for example `EFM8BB10F8G-A-SOIC16`).

EFR32 (for example MG24): wireless SoCs for Thread, Matter, Zigbee and BLE. The Arduino Nano Matter uses the MGM240SD22VNA module (Cortex-M33, 78 MHz, 1536 KB flash, 256 KB RAM, 3.3 V). Use a module for RF certification; SWD and Simplicity Studio for development.

## 9. Microchip PIC16, PIC18 and dsPIC

Brief guidance (common practice):

- Tools: MPLAB X IDE with XC8 (PIC10/12/16/18), XC16 (PIC24/dsPIC) or XC32 (PIC32), MPLAB Code Configurator for peripheral setup, and PICkit 5, MPLAB Snap or ICD programmers.
- ICSP header: MCLR/VPP, VDD, VSS, PGD (ICSPDAT), PGC (ICSPCLK), plus LVP on parts that need it. Pull MCLR up with about 10 kΩ and keep large capacitors off MCLR, PGD and PGC so the programmer can drive them.
- Configuration bits (oscillator, watchdog, code protection) are compiled into the hex; a wrong oscillator setting stops the part but the programmer can still erase it.
- When to use: legacy products, wide-voltage 5 V parts with rich analog (PIC16F1, PIC18 Q-series), dsPIC33 for motor control and digital power. No official Arduino support; KiCad has symbol libraries for PIC10 to PIC32.

## 10. TI MSP430

FRAM parts (MSP430FR2xxx/FR5xxx) give very low active and sleep current and byte-writable non-volatile memory, useful for battery products that log often. Tools: Code Composer Studio, msp430-gcc, eZ-FET debuggers on LaunchPad boards and the MSP-FET.

Spy-Bi-Wire (2-wire JTAG, per TI's MSP430 Hardware Tools User's Guide SLAU278):

- RST/NMI/SBWTDIO: 47 kΩ pull-up to VCC and a capacitor to ground labelled "10 nF/1.1 nF" in TI's connection figure. In Spy-Bi-Wire mode with TI tools the capacitor must not exceed 1.1 nF (MSP430FR2433 data sheet, unused-pin table footnote); the pin carries the Spy-Bi-Wire data in both directions, so keep other loads off it too.
- TEST/SBWTCK goes to the debugger's clock line.
- The 14-pin tool connector supplies VCC on pin 2 or senses the target's own VCC on pin 4; never connect both.
- Connect RST to the debugger even in 4-wire mode on 2-wire-capable devices.

Choose MSP430 for coin-cell products only after comparing with STM32L0/U0, nRF52 and EFM32 parts; the ecosystem is smaller, and the Arduino-style Energia port is no longer maintained: its README says so, names 1.8.10E23 (December 2019) as the last release and points to Code Composer Studio instead.

## 11. Artery AT32

AT32F403A: Cortex-M4F at 240 MHz; 256 to 1024 KB flash whose zero-wait-state portion is set by option bytes (for example 256 KB zero-wait plus 768 KB slower); SRAM 96 KB or 224 KB depending on that split; 2.6 to 3.6 V supply with 5 V-tolerant I/O; QFN-48, LQFP-48, LQFP-64, LQFP-100; USB FS device with crystal-less operation from an auto-calibrated internal 48 MHz RC. Tools: AT32 IDE, AT32 Workbench (pin and clock configuration) and vendor packs. Other members cover lower cost and USB OTG: the AT32F421 value line (Cortex-M4 at 120 MHz, 16–64 KB flash, 8–16 KB SRAM, no USB, packages down to TSSOP-20) and the AT32F415 (Cortex-M4 at 150 MHz, 64–256 KB flash, 32 KB SRAM, USB 2.0 full-speed device/host/OTG), both 2.6–3.6 V. Treat pin compatibility with STM32F103 as something to verify pin by pin.

## 12. Cheap MCU comparison

Prices from LCSC product pages, as of October 2026, recheck. "Check" means no verified LCSC page here.

| MCU | Core, clock | Flash / RAM | USB | Package | LCSC price (USD) |
|---|---|---|---|---|---|
| CH32V003F4U6 | RISC-V, 48 MHz | 16 KB / 2 KB | no | QFN-20 (also TSSOP-20, SOP-8/16) | 0.25 at 50+ (C5299908) |
| CH552G | 8051, 24 MHz | 16 KB / 1.25 KB | FS device | SOP-16 | 0.37 at 100+ (C111292) |
| RP2040 | 2 x M0+, 133 MHz | external / 264 KB | FS | QFN-56 | 0.76 at 100+ (C2040) |
| STM32F103C8T6 | M3, 72 MHz | 64 KB / 20 KB | FS device | LQFP-48 | 1.27 at 30+ (C8734) |
| ATmega328P-AU | AVR, 20 MHz | 32 KB / 2 KB | no | TQFP-32 | 1.83 at 30+ (C14877) |
| CH32V203 | RISC-V, 144 MHz | 64 KB / 20 KB | FS host/device | TSSOP-20 to LQFP-48 | check |
| GD32F103C8 | M3, 108 MHz | 64 KB / 20 KB | FS device | LQFP-48 | check |
| ATSAMD21G18A | M0+, 48 MHz | 256 KB / 32 KB | FS | TQFP-48 | check |
| AT32F403A | M4F, 240 MHz | 256-1024 KB / up to 224 KB | FS crystal-less | QFN-48 to LQFP-100 | check |
| EFM8BB1 | 8051, 25 MHz | 2-8 KB / 0.25-0.5 KB | no | QFN-20, SOIC-16 | check |

Reading the table: CH32V003 wins on cost for simple control; CH552 for cheap USB device work; RP2040 for performance per dollar with a large community; STM32F103 when tools and documentation matter more than price; ATmega328P only for Arduino compatibility.

## 13. Migration notes

- AVR (Uno) to SAMD21: logic drops to 3.3 V and pin current to 7 mA; `Serial` may not be the USB port; no EEPROM; `int` is 32-bit; AVR register code must be rewritten.
- AVR to CH32V003: similar size (16 KB vs 32 KB flash, 2 KB SRAM), same 5 V supply, single-wire debug instead of ISP; no EEPROM; one UART.
- STM32F103 to CH32V203: footprint often reusable after a pin-by-pin check; recompile for RISC-V; swap ST-Link for WCH-LinkE; WCH's standard-peripheral-style library resembles ST's older SPL, not the HAL (common practice); USB stack and DMA channel mapping need review.
- STM32F103 to GD32F103: same footprint and mostly same code; recheck HSE start-up, flash latency, ADC calibration, USB prescaler and timing loops (section 5).
- STM32F103 to AT32F403A: higher clock and more memory; use Artery's library and reconfigure the zero-wait flash split.
- SAMD21 to SAMD51: bootloader grows to 16 KB (application base 0x4000); clock and peripheral setup changes, so port through the Arduino or CircuitPython abstraction where possible.
- Any 5 V part to Teensy 4.x, RA4M1 boards or SAMD: add level shifting (`electronics-fundamentals/references/digital-interfaces.md`) and recheck pin current.
- Product heading for volume: freeze the exact MCU suffix and second source (for example STM32F103 with a GD32F103 or CH32V203 alternate) in `pcb-design/references/part-selection.md` terms, and keep the firmware hardware abstraction thin enough to switch.

## Sources

- https://raw.githubusercontent.com/microsoft/uf2-samdx1/master/README.md
- https://store.arduino.cc/products/arduino-zero
- https://learn.adafruit.com/adafruit-feather-m0-basic-proto/overview
- https://learn.adafruit.com/adafruit-metro-m4-express-featuring-atsamd51/overview
- https://raw.githubusercontent.com/cnlohr/ch32fun/master/README.md
- https://raw.githubusercontent.com/openwch/ch32v003/main/README.md
- https://raw.githubusercontent.com/openwch/ch32v20x/main/README.md
- https://raw.githubusercontent.com/openwch/ch32v307/main/README.md
- https://raw.githubusercontent.com/openwch/arduino_core_ch32/main/README.md
- https://raw.githubusercontent.com/openwch/ch583/main/README.md
- https://raw.githubusercontent.com/DeqingSun/ch55xduino/ch55xduino/README.md
- https://raw.githubusercontent.com/CommunityGD32Cores/ArduinoCore-GD32/main/README.md
- https://wiki.sipeed.com/hardware/en/longan/Nano/Longan_nano.html
- https://docs.arduino.cc/resources/datasheets/ABX00080-datasheet.pdf
- https://store.arduino.cc/products/uno-r4-minima
- https://www.pjrc.com/store/teensy41.html
- https://www.silabs.com/mcu/8-bit-microcontrollers/efm8-busy-bee
- https://store.arduino.cc/products/nano-matter
- https://www.ti.com/lit/pdf/slau278
- https://www.arterychip.com/en/product/AT32F403A.jsp
- https://www.lcsc.com/product-detail/C5299908.html
- https://www.lcsc.com/product-detail/C111292.html
- https://www.lcsc.com/product-detail/C8734.html
- https://www.lcsc.com/product-detail/C2040.html
- https://www.lcsc.com/product-detail/C14877.html
- https://www.gigadevice.com/product/mcu/main-stream-mcus/gd32f10x-series/gd32f103
- https://www.gigadevice.com/product/mcu/main-stream-mcus/gd32f30x-series/gd32f303
- https://download.gigadevice.com/Datasheet/GD32F103xx%20Datasheet_Rev3.3.pdf
- https://download.gigadevice.com/Datasheet/GD32F303xB%20Datasheet_Rev1.1.pdf
- https://www.nxp.com/docs/en/nxp/data-sheets/IMXRT1060CEC.pdf
- https://www.nxp.com/docs/en/data-sheet/LPC111X.pdf
- https://www.nxp.com/docs/en/data-sheet/LPC55S6x.pdf
- https://www.ti.com/lit/ds/symlink/msp430fr2433.pdf
- https://github.com/energia/Energia
- https://www.arterychip.com/en/product/AT32F421.jsp
- https://www.arterychip.com/en/product/AT32F415.jsp
