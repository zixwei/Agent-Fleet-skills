# AVR chips and Arduino boards

Use this file when a design uses a classic AVR (ATmega328P, ATmega2560, ATmega32U4, ATtiny85/84), a UPDI-programmed AVR (tinyAVR 0/1/2, megaAVR 0, AVR Dx/Ex), or an official or clone Arduino board, and when you turn an Arduino prototype into a custom PCB. Neighbouring topics: family choice in `microcontrollers/references/mcu-selection.md`; SAMD21, RA4M1 and other non-AVR chips in `microcontrollers/references/samd-ch32-and-others.md`; ESP32 in `microcontrollers/references/esp-family.md` and `pcb-design/references/esp32-hardware.md`; RP2040 in `microcontrollers/references/rp2040-rp2350.md`; nRF52840 in `microcontrollers/references/nrf52-nrf54.md`. Toolchains and uploads: `embedded-firmware/references/arduino-and-platformio.md` and `embedded-firmware/references/flashing-and-debugging.md`. Level shifting: `electronics-fundamentals/references/digital-interfaces.md`. Regulators: `pcb-design/references/power-and-thermal.md`.

## Quick rules

- Run an ATmega328P at 16 MHz only from 5 V. Speed grade: 4 MHz at 1.8 V, 10 MHz at 2.7 V, 20 MHz at 4.5 V, linear in between; at 3.3 V the limit is 13.3 MHz (computed), so 3.3 V designs use 8 MHz.
- At 16 MHz and 5 V, set BOD to 4.3 V in a product; Arduino's 2.7 V BOD leaves the chip out of spec between 2.7 and 3.78 V (computed).
- Connect AVCC to VCC even with the ADC unused; with the ADC in use, feed it through an LC low-pass and keep it within VCC ±0.3 V. Put 100 nF on AREF.
- Reset: 10 kΩ pull-up, 100 nF from DTR (or RTS) for auto-reset, diode RESET to VCC.
- Always route the 2x3 ISP header (1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND). New chips run at 1 MHz with no bootloader; keep the ISP clock below a quarter of the CPU clock.
- Load 5 V AVR pins at 20 mA or less (40 mA absolute) and 100 mA per port group. 3.3 V Arduino boards allow 7 to 15 mA per pin; the Uno R4 allows 8 mA.
- Never set RSTDISBL (classic AVR) or reconfigure the UPDI pin (new AVR) without a high-voltage programmer.
- Program UPDI parts with a USB-UART adapter, a Schottky diode TX to RX and about 470 Ω in series at the target.
- Default USB-UART bridge: CH340C (SOP-16, no crystal, has DTR). CH340E and CH340N have only RTS. Run the bridge at the MCU's logic voltage.
- Optiboot (512 B) uploads at 115200 at 16 MHz; use 57600 at 8 MHz.
- Zero, Due, MKR, Nano 33, Nano ESP32, Nano RP2040 Connect, GIGA and Portenta are 3.3 V boards and not 5 V tolerant.
- The Uno's D7 to D8 gap is 0.16 in; copy KiCad `Module:Arduino_UNO_R3` instead of drawing headers.
- For a custom board keep MCU, clock, decoupling, reset, ISP and optionally a CH340C; drop the ATmega16U2, the op-amp power selector, the D13 buffer and any linear regulator burning over about 0.5 W.
- A 3.3 V output into a 5 V AVR input meets VIH (3.0 V) by only 0.3 V; buffer with 74HCT/AHCT when it matters.

## 1. ATmega328P

32 KB flash, 2 KB SRAM, 1 KB EEPROM, 1.8 to 5.5 V. ATmega328P-AU (TQFP-32, LCSC C14877): 2.37 USD at quantity 1, about 6,300 in stock; ATmega328P-PU (DIP-28, LCSC C33901): under 100 in stock (as of October 2026, recheck). The ATmega328PB (LCSC C132230) adds a second UART, SPI and I2C, but TQFP pins 3 and 6 become PE0/PE1, so it is not a footprint drop-in, and it needs MiniCore. Prefer UPDI parts (section 5) for new 8-bit designs; use the 328P when the requirement is "runs the existing Uno sketch unchanged".

### 1.1 Pinout

Pin numbers match KiCad symbols `ATmega328P-P` and `ATmega328P-A`. Footprints `Package_DIP:DIP-28_W7.62mm`, `Package_QFP:TQFP-32_7x7mm_P0.8mm`.

| Port | Functions | Arduino | DIP | TQFP |
|---|---|---|---|---|
| PD0 | RXD | D0 | 2 | 30 |
| PD1 | TXD | D1 | 3 | 31 |
| PD2 | INT0 | D2 | 4 | 32 |
| PD3 | INT1, OC2B PWM | D3 | 5 | 1 |
| PD4 | T0, XCK | D4 | 6 | 2 |
| PD5 | OC0B PWM | D5 | 11 | 9 |
| PD6 | AIN0, OC0A PWM | D6 | 12 | 10 |
| PD7 | AIN1 | D7 | 13 | 11 |
| PB0 | ICP1, CLKO | D8 | 14 | 12 |
| PB1 | OC1A PWM | D9 | 15 | 13 |
| PB2 | SS, OC1B PWM | D10 | 16 | 14 |
| PB3 | MOSI, OC2A PWM | D11 | 17 | 15 |
| PB4 | MISO | D12 | 18 | 16 |
| PB5 | SCK, LED | D13 | 19 | 17 |
| PC0-PC3 | ADC0-ADC3 | A0-A3 | 23-26 | 23-26 |
| PC4 | ADC4, SDA | A4 | 27 | 27 |
| PC5 | ADC5, SCL | A5 | 28 | 28 |
| PC6 | RESET | - | 1 | 29 |
| PB6/PB7 | XTAL1/XTAL2 | - | 9/10 | 7/8 |
| ADC6/ADC7 | analog only | A6/A7 | - | 19/22 |
| VCC | | | 7 | 4, 6 |
| AVCC / AREF | | | 20 / 21 | 18 / 20 |
| GND | | | 8, 22 | 3, 5, 21 |

Timer 0 drives D5/D6 and `millis()`, Timer 1 D9/D10, Timer 2 D3/D11 and `tone()`.

### 1.2 Clock source

- 16 MHz crystal with two C0G load capacitors (22 pF in MiniCore's minimal circuit): crystal accuracy, needed for high baud rates and timekeeping. Low fuse 0xFF.
- 3-pin ceramic resonator with built-in capacitors: about 0.5 % (SparkFun Pro Mini), one part, standard on Arduino-compatible boards. Low fuse 0xFF.
- Internal 8 MHz RC: about ±10 % factory calibration (unverified: Microchip's datasheet PDF is blocked by robots.txt), frees PB6/PB7. Low fuse 0xE2 (computed); factory 0x62 adds CKDIV8 (1 MHz).

Footprints: `Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm`, `Crystal:Crystal_SMD_HC49-SD`, `Crystal:Resonator_SMD_Murata_CSTxExxV-3Pin_3.0x1.1mm`. Route per `pcb-design/references/stackups-and-routing.md`.

UART error with U2X=1, baud = fCPU / (8 x (UBRR + 1)) (computed):

| fCPU | Baud | UBRR | Error |
|---|---|---|---|
| 16 MHz | 115200 | 16 | +2.1 % |
| 16 MHz | 57600 | 34 | -0.8 % |
| 8 MHz | 115200 | 8 | -3.5 % |
| 8 MHz | 57600 | 16 | +2.1 % |

Hence 8 MHz boards upload at 57600. Add RC tolerance and links fail: use a crystal or resonator for UARTs above 9600 baud, or a UART crystal such as 18.432 MHz (MiniCore supports it).

### 1.3 Fuses

0 means programmed. Factory defaults: low 0x62, high 0xD9, extended 0xFF (the 328PB reads 0xF7 because of its CFD bit).

- Low: CKDIV8, CKOUT, SUT1, SUT0, CKSEL3 to CKSEL0 (bit 7 to 0).
- High: RSTDISBL, DWEN, SPIEN, WDTON, EESAVE, BOOTSZ1, BOOTSZ0, BOOTRST.
- Extended: BODLEVEL2 to 0 in bits 2 to 0. Codes 111 off, 110 1.8 V, 101 2.7 V, 100 4.3 V (0xFC selects 4.3 V).

| Board (`boards.txt`) | Low | High | Ext | Lock | Boot section |
|---|---|---|---|---|---|
| Uno | 0xFF | 0xDE | 0xFD | 0x0F | 512 B |
| Nano, Pro Mini 328P | 0xFF | 0xDA | 0xFD | 0x0F | 2 KB |
| Mega 2560 | 0xFF | 0xD8 | 0xFD | 0x0F | 8 KB |
| Leonardo, Micro | 0xFF | 0xD8 | 0xCB | 0x2F | 4 KB |

Uno decode: low 0xFF = external resonator/crystal 8 to 16 MHz, slow start-up; high 0xDE = SPIEN on, 512 B boot section, reset to bootloader; extended 0xFD = BOD 2.7 V (some avrdude versions print 0x05, masking unused bits; common practice).

Dangerous fuses: RSTDISBL and DWEN disable ISP; an external-clock CKSEL with no clock fitted stops ISP until you feed XTAL1; SPIEN can only be restored by 12 V parallel programming.

### 1.4 3.3 V operation and BOD

Worked example (computed): fmax(3.3 V) = 10 + (3.3 - 2.7) x 10 / 1.8 = 13.3 MHz; minimum VCC for 16 MHz = 2.7 + (16 - 10) x 1.8 / 10 = 3.78 V. So 3.3 V boards (Pro Mini 3.3 V, Pro Micro 3.3 V) use 8 MHz; 16 MHz at 3.3 V often works on the bench and is out of spec. A 5 V/16 MHz board with BOD at 2.7 V runs out of spec during brown-out, the usual cause of corrupted EEPROM; use BOD 4.3 V and see `embedded-firmware/references/persistence-and-power-fail.md`.

### 1.5 Reset and auto-reset

- 10 kΩ pull-up (the internal one is 30 to 60 kΩ; debugWIRE needs at least 10 kΩ) and a button to GND.
- Auto-reset: 100 nF from the bridge's DTR# or RTS# to RESET; the falling edge pulls RESET low briefly and the bootloader catches the upload.
- RESET has no internal clamp diode to VCC (so 12 V programming is possible). The capacitor kicks RESET above VCC when DTR rises; fit a small diode RESET (anode) to VCC (cathode), `Diode_SMD:D_SOD-323`, unless you need 12 V programming. A Zener to GND is the alternative in noisy environments.
- Omit any RESET-to-GND capacitor for debugWIRE, and put the auto-reset capacitor behind a solder jumper (common practice).

### 1.6 Power pins, AVCC and AREF

- VCC: 100 nF X7R at each VCC/GND pair (two on TQFP-32), plus 10 µF bulk (common practice), small loops.
- AVCC "should be externally connected to VCC, even if the ADC is not used. If the ADC is used, it should be connected to VCC through a low-pass filter." The datasheet figure shows an LC network; 10 µH series and 100 nF to ground is the usual implementation (common practice). Keep the inductor's DC resistance low so AVCC stays within VCC ±0.3 V.
- AREF: 100 nF to ground. Never tie AREF to a supply while software selects the internal or AVCC reference.

### 1.7 ISP header

`Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical`: 1 MISO (PB4/D12), 2 VCC, 3 SCK (PB5/D13), 4 MOSI (PB3/D11), 5 RESET (PC6), 6 GND. Devices on D11 to D13 that do not tri-state block programming; isolate them with 1 kΩ series resistors (common practice). In production, replace the header with six test pads and a pogo jig.

### 1.8 Bootloaders

| Bootloader | Size | avrdude protocol, baud | Boards |
|---|---|---|---|
| Optiboot | 512 B | `arduino`, 115200 | Uno; official Nano since 2018 |
| ATmegaBOOT (old) | 2 KB | `arduino`, 57600 | Old Nano, Pro Mini, many clones |
| stk500v2 | 8 KB | `wiring`, 115200 | Mega 2560 |
| Caterina | 4 KB | `avr109`, 57600 | Leonardo, Micro, Pro Micro |
| Urboot (MiniCore 3) | under 384 B | autobaud | Bare 328P/328PB |

A clone Nano that fails with "not in sync" usually needs "ATmega328P (Old Bootloader)". For bare chips use MiniCore (`https://mcudude.github.io/MiniCore/package_MCUdude_MiniCore_index.json`): any clock, BOD choice, 328PB. "Burn bootloader" also writes fuses. For products, consider no bootloader: flash over ISP, keep all 32 KB, lose the boot delay.

### 1.9 I/O current

- Per pin: 40 mA absolute, 20 mA recommended. VOL 0.9 V max and VOH 4.0 V min at 20 mA, 5 V; 0.6 V / 2.1 V at 10 mA, 3 V.
- Each VCC or GND pin: 200 mA.
- Sink groups, 100 mA each: (C0 to C5, ADC6, ADC7); (B0 to B5, D5 to D7, XTAL1, XTAL2); (D0 to D4, RESET).
- Source groups: (C0 to C5, D0 to D4, ADC7, RESET); (B0 to B5, D5 to D7, ADC6, XTAL1, XTAL2). Sources disagree: 100 mA per group in the ATmega328PB datasheet, 150 mA in the ATmega168/328 figures quoted by the Arduino Playground. Design to 100 mA.

Worked example (computed): eight LEDs on D0 to D7 sinking 15 mA each. D0 to D4 = 75 mA in one group; D5 to D7 add 45 mA to the PB group; total 120 mA is inside the GND-pin limit. A red LED (2.0 V) at 10 mA from 5 V needs (5 - 2.0) / 0.010 = 300 Ω; 330 Ω gives 9.1 mA. On an Uno R4 (8 mA) use 390 Ω or more (7.7 mA). Relays and strips need a driver (`embedded-firmware/references/io-patterns.md`).

### 1.10 Minimal BOM

ATmega328P-AU; 16 MHz resonator (or crystal + 2 x 22 pF C0G); 100 nF at pins 4 and 6, at AVCC (after an optional 10 µH, `Inductor_SMD:L_0805_2012Metric`) and at AREF (`Capacitor_SMD:C_0603_1608Metric`); 10 µF bulk; 10 kΩ RESET pull-up; 100 nF DTR capacitor; SOD-323 diode; reset button; 2x3 ISP header.

## 2. ATmega2560

256 KB flash, 8 KB SRAM, 4 KB EEPROM, 16 MHz, four UARTs, 16 ADC inputs, TQFP-100 (`Package_QFP:TQFP-100_14x14mm_P0.5mm`). LCSC C22460: 13.28 USD at quantity 1, about 1,000 in stock (as of October 2026, recheck). Use it only for Mega compatibility or many 5 V I/O and four UARTs. The Mega has I2C on D20/D21 and SPI on D50 to D53 and ICSP, so Uno shields using D11 to D13 for SPI fail.

## 3. ATmega32U4

32 KB flash (4 KB Caterina), 2.5 KB SRAM, 1 KB EEPROM, 16 MHz at 5 V, full-speed USB device. TQFP-44 (`Package_QFP:TQFP-44_10x10mm_P0.8mm`). LCSC C44854: 6.94 USD at quantity 1 (as of October 2026, recheck). Use it for 5 V USB HID or MIDI; for cheaper USB see the CH552 and RP2040 in sibling files.

TQFP-44 pins: 2 UVCC, 3 D-, 4 D+, 5 UGND, 6 UCAP, 7 VBUS, 13 RESET, 14/34 VCC, 15/23/35/43 GND, 16 XTAL2, 17 XTAL1, 24/44 AVCC, 33 HWB/PE2, 42 AREF.

Circuit (Leonardo-style, common practice; unverified against the datasheet: Microchip's ATmega32U4 PDF is blocked by robots.txt): 16 MHz crystal (8 MHz at 3.3 V) because USB needs crystal accuracy; 22 Ω in series on D+ and D-, routed as a 90 Ω pair; 1 µF on UCAP and nothing else on that pin; VBUS pin and UVCC to USB 5 V; reset, decoupling and ISP as for the 328P.

Bootloader behaviour:

- Leonardo/Micro: the IDE opens the port at 1200 baud and closes it; the sketch's USB stack resets into Caterina, which enumerates as a new port (sketch 0x2341/0x8036, bootloader 0x2341/0x0036) and waits 8 s.
- SparkFun Pro Micro: a single reset gives under 750 ms of bootloader; double-tap RST to GND for 8 s. Uploading with the wrong board (16 vs 8 MHz) breaks enumeration; recover by double-tapping and uploading inside the window.
- A sketch that crashes before USB starts or touches USB/PLL registers also loses auto-reset; the double-reset rescue still works.
- `while (!Serial)` blocks forever without a host; use `Serial1` for pins 0/1.

## 4. ATtiny85 and ATtiny84

ATtiny85: 8 KB flash, 512 B SRAM, 512 B EEPROM, 6 I/O (5 with RESET kept), DIP-8 or 208 mil SOIC-8. Pins: 1 RESET/PB5, 2 PB3, 3 PB4, 4 GND, 5 PB0 (MOSI/SDA), 6 PB1 (MISO), 7 PB2 (SCK/SCL), 8 VCC. Footprints `Package_DIP:DIP-8_W7.62mm` and `Package_SO:SOIC-8W_5.3x5.3mm_P1.27mm`; using the 150 mil SOIC-8 for the ATtiny85-20SU is a common error. LCSC C89852 (ATTINY85-20SU, 2.7 to 5.5 V, 20 MHz) was out of stock (as of October 2026, recheck). ATtiny84A: 14 pins, 12 I/O, `Package_SO:SOIC-14_3.9x8.7mm_P1.27mm`.

No hardware UART; I2C and SPI come from the USI. Use ATTinyCore. ISP uses the same six signals. RSTDISBL makes ISP impossible until a 12 V high-voltage serial programmer clears it. For new designs an ATtiny202/402 (8-pin) or ATtiny1614 (14-pin) is cheaper and has a real UART.

## 5. New AVRs and UPDI

| Family | Examples | Flash | Pins | Clock | Notes |
|---|---|---|---|---|---|
| tinyAVR 0 | ATtiny402, ATtiny804 | 2-16 KB | 8-24 | 20 MHz | Budget; not for new work |
| tinyAVR 1 | ATtiny1614, ATtiny3216 | 2-32 KB | 8-24 | 20 MHz | DAC, TCD; 16/32 KB parts have 2 KB SRAM, two ADCs |
| tinyAVR 2 | ATtiny1624, ATtiny3226 | 4-32 KB | 14-24 | 20 MHz | 12-bit differential ADC, PGA; 3 KB SRAM max; RESET pin on 20/24-pin |
| megaAVR 0 | ATmega4809 | 48 KB | 48 | 20 MHz | 6 KB SRAM, 256 B EEPROM; Nano Every |
| AVR DA | AVR128DA48 | 32-128 KB | 28-64 | 24 MHz | No HF crystal input |
| AVR DB | AVR128DB48 | 32-128 KB | 28-64 | 24 MHz | MVIO, op-amps, HF crystal |
| AVR DD | AVR64DD32 | 16-64 KB | 14-32 | 24 MHz | MVIO, low cost |
| AVR EA | AVR64EA48 | 16-64 KB | 28-48 | 20 MHz | Differential ADC; tool support arrived late |

tinyAVR speed versus supply (megaTinyCore): 16/20 MHz needs 4.5 V, 8/10 MHz 2.7 V, 4/5 MHz 1.8 V. Dx parts run 24 MHz across 1.8 to 5.5 V. Footprints: ATtiny1614 `Package_SO:SOIC-14_3.9x8.7mm_P1.27mm`, ATtiny3216 `Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm`, ATmega4809 `Package_QFP:TQFP-48_7x7mm_P0.5mm`. Cores: megaTinyCore (tinyAVR), DxCore (Dx/Ex), Arduino megaAVR or MegaCoreX (4809).

Differences from classic AVR:

- Internal 16/20 MHz oscillator chosen by fuse (OSCCFG); no crystal for normal baud rates.
- UPDI is one wire on RESET/PA0 (tinyAVR, megaAVR 0) or a dedicated pin (Dx). Fuses are written with the code; no clock-fuse lockout.
- Reconfiguring the UPDI pin (RSTPINCFG in SYSCFG0) leaves only high-voltage UPDI. megaTinyCore never changes it on upload; keep it that way.
- Minimum circuit: 100 nF at VDD (plus 1 to 10 µF bulk, common practice) and a 3-pin header (UPDI, GND, VCC) with about 470 Ω at the chip. No reset pull-up or crystal.
- Optiboot exists, but without a hardware reset pin the bootloader runs only at power-up, so UPDI is the production path. MVIO on DB/DD puts PORTC on VDDIO2, so PORTC can run 3.3 V logic while the core runs 5 V.

### 5.1 SerialUPDI programmer

1. Adapter (CH340 recommended) VCC and GND to the target.
2. Adapter RX straight to UPDI.
3. Schottky diode (BAT54 family) RX to TX, band toward TX. If TX has no 1 to 2.2 kΩ resistor already, add 470 Ω to 2.2 kΩ in series with the diode. Resistor-only alternative: about 4.7 kΩ TX to RX, less reliable.
4. Target board: 470 Ω (100 Ω to 1 kΩ fine, below 2.2 kΩ required) between header and UPDI pin. Remove 4.7 kΩ resistors fitted on some breakouts.

Avoid an LED on RX, silicon diodes, Bluetooth adapters, PL2303 and MCP2221. CP2102 lacks 345600 baud by default; FT232R needs its latency timer cut from 16 ms to 1 ms. 57600 baud always works, 230400 needs the target at 2.7 V or more, 460800 needs 4.5 V and a CH340.

Example: `avrdude -c serialupdi -p t1614 -P /dev/ttyUSB0 -b 230400 -U flash:w:fw.hex:i`. In the IDE choose the "SerialUPDI" programmer and "Upload Using Programmer"; "Burn Bootloader" writes fuses. The Nano Every has no bootloader: its ATSAMD11 acts as a UPDI programmer (`jtag2updi` protocol, 1200 bps touch) and the core sets OSCCFG for 16 MHz.

## 6. avrdude, fuses and lock bits

Options: `-p` part, `-c` programmer, `-P` port, `-b` baud, `-B` bit clock (µs period or a Hz/kHz/MHz value), `-U memory:op:file:format` (`r`/`w`/`v`; `i` Intel hex, `r` raw, `m` immediate), `-e` chip erase, `-D` no auto-erase, `-n` dry run, `-v` verbose, `-t` terminal. Writing flash on classic AVRs triggers a chip erase unless `-D` is given; UPDI parts erase per page.

```
# Optiboot (Uno, new Nano); old bootloader: -b 57600
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
# Mega 2560
avrdude -c wiring -p m2560 -P /dev/ttyUSB0 -b 115200 -D -U flash:w:app.hex:i
# Leonardo, after the 1200 bps touch, on the bootloader port
avrdude -c avr109 -p m32u4 -P /dev/ttyACM1 -b 57600 -U flash:w:app.hex:i
# Blank chip over USBasp: slow clock, Uno fuses
avrdude -c usbasp -p m328p -B 10 -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m -U efuse:w:0xFD:m
# Arduino as ISP
avrdude -c stk500v1 -p m328p -P /dev/ttyACM0 -b 19200 -U flash:w:app.hex:i
# Back up flash; lock the boot section (0x3F unlocks)
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i -U lock:w:0x0F:m
```

Write fuses first at 10 µs per bit (100 kHz) because a factory chip runs at 1 MHz. Lock bits clear only with a chip erase, which also erases flash and EEPROM (unless EESAVE is programmed).

## 7. USB-UART bridges

| Chip | Package | Crystal | Reset line | LCSC, 1+ / 100+ USD |
|---|---|---|---|---|
| CH340G | SOP-16 | 12 MHz | DTR#, RTS# | C14267, 0.57 / 0.37 |
| CH340C | SOP-16 | none | DTR#, RTS# | C84681, 0.61 / 0.40 |
| CH340E | MSOP-10 | none | RTS# | C99652, 0.79 / 0.55 |
| CH340N | SOP-8 | none | RTS# | C2977777, 0.63 / 0.41 |
| CP2102N | QFN-24/28 (also 20) | none | DTR, RTS | C969151 QFN-24, 1.99 / 1.44; C964632 QFN-28, 1.84 / 1.31 |
| FT232RL | SSOP-28 | none | DTR#, RTS# | C8690, 7.09 / 5.25 |
| ATmega16U2 | QFP/QFN-32 | 16 MHz | firmware | Uno R3, Mega R3 |

Prices as of October 2026, recheck. Footprints: CH340C `Package_SO:SOIC-16_3.9x9.9mm_P1.27mm`, CH340E `Package_SO:MSOP-10_3x3mm_P0.5mm`, CH340N `Package_SO:SOP-8_3.9x4.9mm_P1.27mm`, CP2102N `Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm`, FT232RL `Package_SO:SSOP-28_5.3x10.2mm_P0.65mm`.

### 7.1 CH340 circuit

Pins: CH340C 1 GND, 2 TXD, 3 RXD, 4 V3, 5 UD+, 6 UD-, 7 NC (leave open), 8 OUT#, 9 CTS#, 10 DSR#, 11 RI#, 12 DCD#, 13 DTR#, 14 RTS#, 15 R232, 16 VCC. CH340N 1 UD+, 2 UD-, 3 GND, 4 RTS#, 5 VCC, 6 TXD, 7 RXD, 8 V3. CH340E 1 UD+, 2 UD-, 3 GND, 4 RTS#, 5 CTS#, 6 TNOW, 7 VCC, 8 TXD, 9 RXD, 10 V3 (from the KiCad symbol; unverified: WCH's datasheet V3C has no MSOP-10 table).

- 5 V: VCC 4.0 to 5.3 V with 100 nF; V3 gets its own 100 nF and is not tied to VCC.
- 3.3 V: tie V3 to VCC and supply 3.1 to 3.6 V. Do this whenever the MCU runs at 3.3 V.
- UD+/UD- straight to the connector (common practice). Cross the data: bridge TXD to MCU RXD.
- Auto-reset: DTR# (C/G) or RTS# (E/N) through 100 nF to RESET. avrdude's `arduino` programmer toggles both lines, so RTS works (common practice).
- Up to 2 Mbaud; about 7 mA at 5 V.
- Back-powering: an MCU powered without USB can feed the bridge through its TX pin. Newer CH340C/N lots and the CH340X have 5 V-tolerant I/O that blocks this; otherwise add 1 kΩ in series on TX and RX (common practice).

### 7.2 Other bridges

- CP2102N: internal oscillator and regulator, separate VIO, factory serial number (stable port names on a bench of boards). The VBUS pin needs a divider in every configuration, 22.1 kΩ and 47.5 kΩ in Silicon Labs' typical connections, to keep it below VIO + 2.5 V and above the VIO − 0.6 V input threshold; with 47.5 kΩ as the lower leg, 5 V gives 3.4 V (computed). Fit a 1 kΩ pull-up from RSTb to VIO (to VDD on parts without VIO) and 4.7 µF plus 0.1 µF at each power pin (CP2102N datasheet Rev. 1.5, sections 2.1 and 2.3). Poor SerialUPDI adapter (no 345600 baud).
- FT232RL: VCCIO sets the I/O level, 3V3OUT needs 100 nF; expensive, often counterfeit.
- ATmega16U2: own crystal and ICSP header (the Uno R3 has two); only worth it for custom USB firmware on the bridge.

## 8. Arduino boards

| Board | MCU | Logic | VIN | mA/pin | Notes |
|---|---|---|---|---|---|
| Uno R3 | ATmega328P 16 MHz | 5 V | 7-12 V (6-20 limit) | 20 | 16U2 bridge; 3.3 V pin 50 mA; SPX1117M3-L-5 regulator |
| Uno R4 Minima | RA4M1 M4 48 MHz | 5 V | 6-24 V | 8 | Native USB-C, DAC, CAN, op-amp, SWD |
| Uno R4 WiFi | RA4M1 + ESP32-S3 | 5 V | 6-24 V | 8 | LED matrix, Qwiic |
| Nano | ATmega328P 16 MHz | 5 V | 7-12 V (FAQ 6-20) | 20 | FT232RL, mini-B; A6/A7 analog only |
| Nano Every | ATmega4809 | 5 V | 7-21 V | 20 | SAMD11 UPDI programmer; 3.3 V pin 50 mA |
| Nano 33 IoT | SAMD21 48 MHz | 3.3 V | to 21 V | 7 | NINA-W102 radio |
| Nano 33 BLE Sense Rev2 | nRF52840 64 MHz | 3.3 V | to 21 V | 15 | IMU, environmental sensors, mic |
| Nano ESP32 | ESP32-S3 (NORA-W106) | 3.3 V | see below | 40 src / 28 sink | 16 MB flash, 8 MB PSRAM |
| Nano RP2040 Connect | RP2040 133 MHz | 3.3 V | 4-20 V | 8 | NINA-W102, IMU, mic |
| Mega 2560 R3 | ATmega2560 16 MHz | 5 V | 7-12 V (6-20 limit) | 20 (40 max) | 16U2; 54 DIO, 16 analog, 4 UARTs |
| Leonardo | ATmega32U4 16 MHz | 5 V | 7-12 V (6-20 limit) | 40 (store) | Native USB, 12 analog |
| Micro | ATmega32U4 16 MHz | 5 V | 7-12 V | 20 | 48 x 18 mm |
| Pro Mini (SparkFun) | 328P 8 MHz/3.3 V or 16 MHz/5 V | 3.3/5 V | RAW to 12 V | as 328P | No USB; 150 mA regulator |
| MKR WiFi 1010 | SAMD21 | 3.3 V | 5-6 V | 7 | NINA-W102, Li-Po charger |
| Zero | ATSAMD21G18 48 MHz | 3.3 V | 7-12 V (6-20 limit) | 7 | EDBG debugger + native USB |
| Due | SAM3X8E 84 MHz | 3.3 V | 7-12 V, see below | 3-15 src, 6-9 sink | 130 mA all I/O; DAC 0.55-2.75 V |
| GIGA R1 WiFi | STM32H747XI | 3.3 V | 6-24 V | 8 | Mega footprint, Murata 1DX |
| Portenta H7 | STM32H747XI | 3.3 V | 5 V USB/VIN | n/a | Two 80-pin HD connectors |

Sources disagree: Nano ESP32 VIN is 6 to 21 V in the specs and 5 to 18 V in the FAQ; use 6 to 18 V. Due VIN limits are 6 to 16 V in the table and 6 to 20 V in the power section; use 16 V maximum.

Board traps:

- Uno R4: R3 headers and 5 V logic, but 8 mA per pin and an Arm MCU; sketches that write AVR registers do not compile.
- Nano 33 IoT and RP2040 Connect: the 5 V pin outputs only on USB power and only with the VBUS jumper closed.
- RP2040 Connect: A4/A5 carry I2C pull-ups; A6/A7 have no PWM or interrupts.
- Nano ESP32: the IDE defaults to "By Arduino pin" numbering; libraries that assume GPIO numbers break.
- MKR: VIN only 5 to 6 V; the 5 V pin is unregulated.
- Pro Mini: no USB; the 6-pin header is BLK (GND), GND, VCC, RXI, TXO, GRN (DTR); A4 to A7 are inner pads.

Clone differences (common practice; check the board): CH340G/C bridges (older systems need the WCH driver); the old 2 KB bootloader at 57600 on many Nanos; AMS1117-class regulators and missing polyfuses or back-feed diodes; some "Nano/Uno" boards carry an ATmega328PB or LGT8F328P that need their own board packages.

## 9. From prototype to custom PCB

Keep:

- The MCU with the same 16 MHz clock and port pins, so the sketch builds unchanged ("Arduino Uno" or MiniCore).
- Decoupling, AVCC filter, AREF capacitor, reset network, ISP access (section 1).
- A CH340C with USB-C (CC resistors in `pcb-design/references/esp32-hardware.md` section 6.2) only if field updates need USB; otherwise a 6-pin FTDI-style header.
- A resettable fuse and ESD protection at any USB connector (`pcb-design/references/protection-and-mains-safety.md`).

Drop or replace:

- ATmega16U2, its crystal and second ICSP header.
- The Uno's comparator-plus-MOSFET USB/VIN selector (use a Schottky OR or ideal-diode controller) and the op-amp D13 LED buffer.
- The 1117 regulator on 12/24 V inputs. Worked example (computed): 24 V to 5 V at 60 mA dissipates (24 - 5) x 0.06 = 1.14 W, too much for a SOT-223 without large copper; use a buck (`pcb-design/references/power-and-thermal.md`).
- DIP sockets, barrel jack and shield headers unless required.

Production: chips arrive at 1 MHz with no bootloader; plan an ISP step (pads, pogo jig, fuses, then firmware). If the peripherals are 3.3 V, run the 328P at 8 MHz or pick a 3.3 V MCU rather than shifting every line. Review with `pcb-design/references/design-review-checklist.md`.

## 10. Shields and headers

Uno R3 (KiCad `Module:Arduino_UNO_R3`, `Module:Arduino_UNO_R3_WithMountingHoles`; Nano `Module:Arduino_Nano`):

- Power, 8 pins: NC, IOREF, RESET, 3V3, 5V, GND, GND, VIN.
- Analog, 6 pins: A0 to A5.
- Digital, 8 pins: D0 to D7.
- Digital, 10 pins: D8 to D13, GND, AREF, SDA, SCL.
- ICSP 2x3 with SPI on every official board.

In the KiCad footprint D7 and D8 are 4.06 mm (0.16 in) apart while every other pitch is 2.54 mm, so the 10-pin header sits off the 0.1 in grid. Sources disagree: SparkFun's shield tutorial calls the gap 0.5 in; use 0.16 in, as the footprint encodes.

Take SPI from ICSP (the Leonardo has SPI only there), I2C from SDA/SCL rather than A4/A5, and use IOREF to set the shield's logic level.

## 11. 5 V and 3.3 V pitfalls

- 3.3 V into a 5 V AVR: VIH is 0.6 VCC, 3.0 V at 5.0 V and 3.3 V at 5.5 V (computed). Margin is thin; use 74HCT/AHCT buffers for clocks and cables.
- 5 V into a 3.3 V MCU: Zero, Due, Nano 33 and similar boards are not 5 V tolerant. Use a divider for slow one-way signals (1 kΩ over 2 kΩ gives 3.33 V, computed), 74LVC1T45/74LVC245 for fast push-pull, a BSS138 pair for I2C; see `electronics-fundamentals/references/digital-interfaces.md`.
- I2C on a 5 V Uno: the Wire library enables internal pull-ups to 5 V, so a 3.3 V-only breakout sees 5 V through 20 to 50 kΩ.
- The Uno's 3V3 pin supplies only 50 mA.

## Sources

- https://onlinedocs.microchip.com/oxy/GUID-F626284A-58F0-4C25-A6F3-0EA5054F3E2B-en-US-6/GUID-B80B25FF-E9D7-4766-B562-DA197B8B938C.html
- https://onlinedocs.microchip.com/oxy/GUID-F626284A-58F0-4C25-A6F3-0EA5054F3E2B-en-US-6/GUID-074941C5-D326-421F-8C56-F33AA17AA193.html
- https://onlinedocs.microchip.com/oxy/GUID-F626284A-58F0-4C25-A6F3-0EA5054F3E2B-en-US-6/GUID-CC81E0B7-6F43-47A3-B90A-1D521C9E3EE4.html
- https://onlinedocs.microchip.com/oxy/GUID-EC8D3BAB-0B5E-454F-AB6E-6A7C91C6F103-en-US-3/GUID-F6C443CB-E63B-4136-83F3-5492BFEC3408.html
- https://onlinedocs.microchip.com/oxy/GUID-80B1922D-872B-40C8-A8A5-0CBE009FD908-en-US-3/GUID-F40FF54C-0F48-4959-B8F6-A839689093A3.html
- https://onlinedocs.microchip.com/pr/GUID-0EC909F9-8FB7-46B2-BF4B-05290662B5C3-en-US-12.1.1/GUID-C7972027-7588-4DC4-A86A-B6AB9C639317.html
- https://onlinedocs.microchip.com/oxy/GUID-0EC909F9-8FB7-46B2-BF4B-05290662B5C3-en-US-12.1.1/GUID-52FB52ED-BA8D-405B-9B39-C3B66FF7F5D4.html
- https://onlinedocs.microchip.com/oxy/GUID-EC8D3BAB-0B5E-454F-AB6E-6A7C91C6F103-en-US-3/GUID-75AAE54D-E77E-4FA1-B044-8489A2F0A209.html
- https://onlinedocs.microchip.com/oxy/GUID-EC8D3BAB-0B5E-454F-AB6E-6A7C91C6F103-en-US-3/GUID-5EC0510A-071E-4CE7-8A58-8E69447D156B.html
- https://onlinedocs.microchip.com/oxy/GUID-C1E59063-A7A6-4629-A2BB-A379D96EA626-en-US-3/GUID-FE265F05-A5FC-490C-B0CF-E4E479E0ACFC.html
- https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/variants/standard/pins_arduino.h
- https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/boards.txt
- https://raw.githubusercontent.com/arduino/ArduinoCore-megaavr/master/boards.txt
- https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf
- https://store.arduino.cc/products/arduino-uno-rev3
- https://store.arduino.cc/products/uno-r4-minima
- https://store.arduino.cc/products/uno-r4-wifi
- https://store.arduino.cc/products/arduino-nano
- https://store.arduino.cc/products/arduino-nano-every
- https://store.arduino.cc/products/arduino-nano-33-iot
- https://store.arduino.cc/products/nano-33-ble-sense-rev2
- https://store.arduino.cc/products/nano-esp32
- https://store.arduino.cc/products/arduino-nano-rp2040-connect
- https://store.arduino.cc/products/arduino-mega-2560-rev3
- https://store.arduino.cc/products/arduino-leonardo-with-headers
- https://store.arduino.cc/products/arduino-micro
- https://store.arduino.cc/products/arduino-due
- https://store.arduino.cc/products/arduino-zero
- https://store.arduino.cc/products/arduino-mkr-wifi-1010
- https://store.arduino.cc/products/giga-r1-wifi
- https://store.arduino.cc/products/portenta-h7
- https://www.arduino.cc/playground/Main/ArduinoPinCurrentLimitations/
- https://learn.sparkfun.com/tutorials/using-the-arduino-pro-mini-33v/all
- https://www.sparkfun.com/products/11114
- https://learn.sparkfun.com/tutorials/pro-micro--fio-v3-hookup-guide/all
- https://learn.sparkfun.com/tutorials/arduino-shields/all
- https://raw.githubusercontent.com/SpenceKonde/AVR-Guidance/master/UPDI/jtag2updi.md
- https://raw.githubusercontent.com/SpenceKonde/megaTinyCore/master/README.md
- https://raw.githubusercontent.com/SpenceKonde/DxCore/master/README.md
- https://raw.githubusercontent.com/MCUdude/MiniCore/master/README.md
- https://raw.githubusercontent.com/Optiboot/optiboot/master/README.md
- https://avrdudes.github.io/avrdude/8.0/avrdude_4.html
- https://www.wch-ic.com/downloads/file/79.html
- https://www.silabs.com/documents/public/data-sheets/cp2102n-datasheet.pdf
- https://www.lcsc.com/product-detail/C14877.html
- https://www.lcsc.com/product-detail/C33901.html
- https://www.lcsc.com/product-detail/Microcontrollers-MCU-MPU-SOC_Microchip-Tech-ATMEGA328PB-AU_C132230.html
- https://www.lcsc.com/product-detail/C22460.html
- https://www.lcsc.com/product-detail/C44854.html
- https://www.lcsc.com/product-detail/C89852.html
- https://www.lcsc.com/product-detail/C84681.html
- https://www.lcsc.com/product-detail/C2977777.html
- https://www.lcsc.com/product-detail/C99652.html
- https://www.lcsc.com/product-detail/C14267.html
- https://www.lcsc.com/product-detail/C8690.html
- https://www.lcsc.com/product-detail/C969151.html
- https://www.lcsc.com/product-detail/C964632.html
