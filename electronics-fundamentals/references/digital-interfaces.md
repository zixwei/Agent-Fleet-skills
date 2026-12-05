# Digital interfaces

Use this file when connecting chips, modules and cables with digital signals: choosing a bus, checking logic levels, sizing pull-ups and terminations, picking transceivers and level translators, and protecting lines that leave the board. Elsewhere: differential-pair routing and stackups in `pcb-design/references/stackups-and-routing.md`; connector ESD, surge and isolation in `pcb-design/references/protection-and-mains-safety.md`; ESP32-S3 USB-C and strapping pins in `pcb-design/references/esp32-hardware.md`; expander, shift-register and I2C-recovery firmware in `embedded-firmware/references/io-patterns.md`; modules in `peripherals/references/*.md`; MCU pins in `microcontrollers/references/*.md`; probing and protocol decoding in `electronics-fundamentals/references/measurement-and-debug.md`. The depth for each bus (wiring tables, firmware, troubleshooting) and the calculators are in the `interfaces-and-protocols` skill: `interfaces-and-protocols/references/spi-i2c-1wire-i2s.md`, `interfaces-and-protocols/references/uart-rs232-rs485.md`, `interfaces-and-protocols/references/can-and-lin.md`, `interfaces-and-protocols/references/usb-and-ethernet.md`, `interfaces-and-protocols/references/wiring-connectors-and-protection.md`, with `interfaces-and-protocols/scripts/i2c_pullup.py`, `uart_baud.py`, `rs485_bus.py` and `can_bittiming.py`.

## Quick rules

- Check both directions: driver VOH above receiver VIH and driver VOL below receiver VIL, with margin, at the real load.
- A 3.3 V output cannot reliably drive a 5 V CMOS input (74HC at 5 V needs 3.5 V). Use HCT/AHCT parts (VIH 2.0 V) or a translator.
- Drive a 3.3 V input from 5 V only if its datasheet calls it 5 V tolerant, and only while it is powered. ESP32-family and RP2040 GPIOs are not.
- One pull-up pair per open-drain bus segment. Count the pull-ups already on breakout modules.
- I2C pull-up: Rp(min) = (VDD − 0.4 V) / 3 mA, Rp(max) = tr / (0.8473 × Cb). Start at 4.7 kΩ for 100 kHz and 2.2 kΩ for 400 kHz, then check.
- I2C stays on the board. Beyond about 1 m use a bus buffer (P82B715, PCA9600) or switch to RS-485 or CAN.
- SPI: one chip select per device, each pulled up so devices stay deselected during reset. Confirm every device releases MISO.
- UART: keep total baud mismatch under 2 % for 8N1. Calculate the divider error.
- RS-232 needs a MAX3232-class shifter; never wire ±12 V to a GPIO.
- RS-485 and CAN: 120 Ω twisted pair, terminated at the two physical ends only, short stubs, common ground or isolation.
- RS-485: use a failsafe transceiver (THVD1450 class) or bias resistors at one node.
- CAN needs a controller and a transceiver. SN65HVD230 is 3.3 V classic CAN; TJA1051T/3 or MCP2562 give a 5 V bus with 3.3 V logic.
- 1-Wire: 4.7 kΩ pull-up; parasite-powered DS18B20s need a strong pull-up within 10 µs of Convert T.
- USB full speed: 1.5 kΩ D+ pull-up (often internal), 90 Ω pair, ESD array at the connector. USB-C sink: a separate 5.1 kΩ on each CC pin.
- SD cards: 10 kΩ pull-ups on CMD and DAT0 to DAT3, even in SPI mode.
- Translators: BSS138 or TXS-type for open-drain; TXB-type only for unloaded push-pull lines; 74LVC1T45-class when direction is known.
- Put ESD protection at every pin that leaves the enclosure, before the signal reaches anything else.
- Between separately powered boxes or over metres, use a differential bus and consider galvanic isolation.

## 1. Logic levels

TI switching standards (Logic Guide SDYU001):

| Standard | VOH min | VIH min | VIL max | VOL max |
|---|---|---|---|---|
| 5 V TTL (74LS; 74HCT/AHCT inputs) | 2.4 V | 2.0 V | 0.8 V | 0.4 V |
| 5 V CMOS (74HC, 74AC, 4000) | 4.44 V | 3.5 V | 1.5 V | 0.5 V |
| 3.3 V LVTTL (74LVC, most 3.3 V MCUs) | 2.4 V | 2.0 V | 0.8 V | 0.4 V |
| 2.5 V CMOS | 2.0 V | 1.7 V | 0.7 V | 0.4 V |
| 1.8 V CMOS | 1.35 V | 1.17 V | 0.63 V | 0.45 V |
| 1.2 V CMOS | 0.9 V | 0.78 V | 0.42 V | 0.3 V |

CMOS thresholds scale with supply: 74HC needs VIH 3.15 V at 4.5 V and 4.2 V at 6 V (SN74HC595), that is 0.7 × VCC. Take MCU thresholds from the MCU datasheet.

Example (computed): an ESP32 at 3.3 V driving a 74HC595 at 5 V falls 0.2 V short of VIH even unloaded. A 74HCT595 (VIH 2.0 V) leaves about 1.1 V of margin.

Mixing 3.3 V and 5 V:

- 3.3 V to 5 V: receiver with TTL thresholds (74HCT, 74AHCT); a 74AHCT125 or 74HCT245 buffer at 5 V (Adafruit NeoPixel guide); or open-drain with a pull-up to 5 V if the 3.3 V pin is 5 V tolerant.
- 5 V to 3.3 V: a 5 V tolerant pin (STM32 "FT" pins, W5500, TCA9548A, TCA9555); a 74LVC buffer at 3.3 V (inputs accept 5.5 V); a divider for slow signals. Avoid a series resistor into clamp diodes: it injects current into the 3.3 V rail (common practice).
- If one side can be powered while the other is off, choose parts with Ioff (partial power-down), such as the 74LVC1T45.

## 2. Output types, pull-ups and Schmitt inputs

| Type | Use | Note |
|---|---|---|
| Push-pull | SPI, UART, clocks, chip selects | Two drivers on one net short each other |
| Open-drain | I2C, 1-Wire, shared IRQ and reset | I2C rise time (30 to 70 %) = 0.8473 × R × C |
| Tri-state | Shared buses, MISO | One driver enabled at a time |
| Quasi-bidirectional (PCF8574) | Cheap expanders | About 100 µA pull-up; write 1 before reading |

- Internal MCU pull-ups are weak (tens of kΩ; check the datasheet): fine for buttons on short wires, too weak for fast I2C or cables.
- Give every input that can float (reset, unplugged connector, unfitted module) a resistor chosen so the floating state is the safe state. Reset, enable and chip-select lines always get external resistors.
- Open-drain interrupt lines can share one pull-up (wired-OR); 10 kΩ is typical (TCA9555 datasheet).

Use a Schmitt-trigger input (74LVC1G17, 74LVC1G14, or MCU hysteresis) for slow or noisy edges: RC-debounced buttons, optocoupler outputs, long wires. A plain CMOS input on a slow edge can oscillate and draws shoot-through current near the threshold (common practice).

## 3. I2C

### 3.1 Speeds and limits

| Mode | Rate | Max tr | Max Cb |
|---|---|---|---|
| Standard | 100 kbit/s | 1000 ns | 400 pF |
| Fast | 400 kbit/s | 300 ns | 400 pF |
| Fast-mode Plus | 1 Mbit/s | 120 ns | 550 pF |
| High-speed | 3.4 Mbit/s | current-source pull-ups above 100 pF | — |
| Ultra Fast | 5 Mbit/s, push-pull, write only | — | — |

Sources: UM10204, TI SLVA689. Inputs switch at 30 % and 70 % of VDD. Drivers sink 3 mA at 0.4 V (below VDD 2 V: 2 mA at 0.2 × VDD); Fm+ drivers are stronger: UM10204 describes up to 10× the drive strength, enough to meet Fm+ timing into the same 400 pF as Standard-mode parts, and it lets slower buses trade speed for about ten times the capacitance. Fm+ parts are often quoted as sinking 20 mA at 0.4 V (unverified: UM10204's I/O table lies past the fetch limit, and SLVA689's table uses 3 mA for every mode). The bus runs at its slowest device's speed (PCF8574: 100 kHz).

### 3.2 Pull-up calculation

Rp(min) = (VDD − 0.4 V) / 3 mA; Rp(max) = tr / (0.8473 × Cb) (SLVA689). Estimate Cb as about 10 pF per device, about 1 pF per cm of trace and 50 to 100 pF per metre of cable (common practice), plus 20 %.

Worked example (computed): 3.3 V, five devices (50 pF), 20 cm trace (20 pF), 0.5 m cable at 60 pF/m (30 pF); with margin Cb = 120 pF.

| Quantity | Result |
|---|---|
| Rp(min) | 2.9 V / 3 mA = 967 Ω |
| Rp(max), 400 kHz | 300 ns / (0.8473 × 120 pF) = 2.95 kΩ |
| Rp(max), 100 kHz | 9.8 kΩ |
| 400 kHz choice | 2.2 kΩ: tr = 224 ns, 1.5 mA per line when low |
| 100 kHz choice | 4.7 kΩ: tr = 478 ns, 0.7 mA per line when low |

Pitfall: six modules with their own 4.7 kΩ pull-ups give 783 Ω, below Rp(min); VOL rises above 0.4 V. Open the modules' pull-up jumpers so one pair remains. On battery devices, use the largest Rp that meets tr.

### 3.3 Address conflicts

Read address options before choosing parts. Typical clash: the DS3231 is fixed at 0x68 (binary 1101000, ADI datasheet), and the MPU-6050 also defaults to 0x68 and moves to 0x69 with AD0 high (unverified: TDK no longer hosts the MPU-6050 datasheet). Fixes in order:

1. Address pins: PCF8574 covers 0x20 to 0x27, PCF8574A 0x38 to 0x3F (NXP).
2. A second I2C controller.
3. TCA9548A 1-to-8 switch: 0x70 to 0x77, 1.65 to 5.5 V, 400 kHz, 5 V tolerant; write a channel bit mask to its control register; all channels off at power-up and after RESET. Each channel has its own pull-ups, at its own voltage, so it also translates levels. Footprint `Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm`.

Do not use reserved addresses 0x00 to 0x07 and 0x78 to 0x7F (UM10204).

### 3.4 Long runs

| Part | Method | Capability |
|---|---|---|
| P82B715 | ×10 current buffer, one per cable end | 3 to 12 V; about 3000 pF typical cable side (4 nF design limit); proven to about 30 m of Cat5e at 100 kHz; pull-ups down to 170 Ω at 5 V |
| PCA9600 | Splits each line into Tx/Rx, isolating capacitance | 2.5 to 15 V; 4000 pF cable side; 60 mA sink; 1 MHz over up to 20 m; 25 m with 1 nF at about 620 kHz |

Run SDA and SCL in separate twisted pairs, each with ground (common practice), slow to 100 kHz, protect both ends. Over tens of metres, use RS-485 or CAN.

### 3.5 Bus recovery

A slave reset mid-read can hold SDA low. UM10204: clock SCL up to nine times until SDA releases, then send STOP; a stuck SCL needs the device's reset or a power cycle. Firmware: `embedded-firmware/references/io-patterns.md` section 7. In hardware, give critical devices a reset line or switched supply, add SDA/SCL test pads, and never hot-plug onto a live bus without a hot-swap buffer.

## 4. SPI

| Mode | CPOL | CPHA | Clock idle | Sample edge |
|---|---|---|---|---|
| 0 | 0 | 0 | Low | Rising |
| 1 | 0 | 1 | Low | Falling |
| 2 | 1 | 0 | High | Falling |
| 3 | 1 | 1 | High | Rising |

Source: ADI "Introduction to SPI Interface". Data shifts on the opposite edge. Take mode, bit order and maximum clock from each device.

- One CS per device; two active CS lines corrupt MISO.
- Pull every CS up (10 kΩ, common practice) so devices stay deselected during reset and flashing.
- Some devices release MISO late or not at all (some SD cards in SPI mode; common practice). Give them their own bus or gate MISO through a 74LVC1G125 enabled by CS.

Clock versus length: the round trip must fit in half a clock period:

2 × t_prop + t_CO(slave) + t_setup(master) < 1 / (2 × f_SCK)

with about 6 to 7 ps/mm on FR-4 and 5 ns/m in cable (common practice). Example (computed): at 20 MHz (25 ns), with t_CO 8 ns and setup 5 ns, 6 ns remain each way: about 0.9 m of PCB. On a board, reflections limit first: above about 10 MHz add 22 to 33 Ω series resistors at the drivers. Off the board, stay at a few MHz and under about 30 cm, with ground between signals (common practice).

## 5. UART and RS-232

UART idles high; a frame is a low start bit, 5 to 9 data bits LSB first, optional parity and 1 or 2 stop bits. ADI's analysis for 8N1 with 16× oversampling: total mismatch must stay under ±3.3 % on a clean link, ±2 % on a link with slow edges. Budget ±1 % per side.

Example (computed), ATmega328P at 16 MHz:

| Setting | Actual baud | Error |
|---|---|---|
| 115200, UBRR 8 | 111 111 | −3.5 % (fails) |
| 115200, U2X, UBRR 16 | 117 647 | +2.1 % (marginal) |
| 57600, U2X, UBRR 34 | 57 143 | −0.8 % |

The Arduino AVR core does not use the U2X row at 57600 on a 16 MHz board: `HardwareSerial.cpp` forces normal mode there (bootloader compatibility), giving UBRR 16, 58 824 baud, +2.1 %. Check the other end's error with `interfaces-and-protocols/scripts/uart_baud.py`.

MCUs with fractional baud generators (ESP32, STM32) are usually well under 1 %. Cross TX to RX and name nets from the MCU's view (`MCU_TX`). Add 1 kΩ series resistors on user-accessible headers (common practice).

MAX3232 (TI): 3 to 5.5 V; charge-pump capacitors 0.1 µF at 3.3 V (at 5 V: C1 47 nF, C2 to C4 330 nF); ±5 V minimum output into 3 kΩ; inputs ±25 V; 250 kbit/s; two drivers and two receivers; ±15 kV HBM on RIN and DOUT. DE-9 DTE: TX pin 3, RX pin 2, ground pin 5; keep RS-232 under about 15 m (common practice).

## 6. RS-485

### 6.1 Physical layer (TI SLLA272)

| Parameter | Value |
|---|---|
| Driver | at least 1.5 V differential into 54 Ω |
| Receiver threshold | ±200 mV |
| Common mode | −7 to +12 V |
| Load | 32 unit loads of about 12 kΩ (256 nodes with 1/8-UL parts) |
| Length × rate | under 10^7 m·bit/s (conservative) |
| Stubs | 2.3 m at 100 ns driver rise time, 11.7 m at 500 ns (L ≤ 0.1 × tr × 0.78 c, computed) |

Half duplex: one pair, nodes take turns. Full duplex: two pairs. Daisy-chain; no stars (common practice).

### 6.2 Termination and biasing

Fit 120 Ω only at the two ends. In noisy environments, use two 60 Ω (1 %) with 220 pF to ground at the midpoint (SLLA272).

An idle terminated bus sits at 0 V, inside the undefined band of older receivers, so noise looks like start bits. Either:

1. Use a failsafe transceiver: THVD1450 rising threshold −100 to −20 mV, falling −200 to −130 mV; open, short and idle failsafe. Default for new designs.
2. Bias at one node: RB from A to VCC and from B to ground. With both terminators (60 Ω): RB = (VCC × 60 / V_AB − 60) / 2 (computed, simplified). For V_AB = 250 mV: 560 Ω at 5 V, 360 Ω at 3.3 V; about 4.2 mA idle. SLLA272 gives 2 × 523 Ω for a 4.75 V minimum supply; the bias pair loads the bus like about 12 kΩ / RB unit loads (21 UL at 560 Ω, 33 UL at 360 Ω, computed): size it with `interfaces-and-protocols/scripts/rs485_bus.py`, which also uses the minimum supply.

### 6.3 Ground and isolation

RS-485 is not floating: node grounds must stay within the common-mode range. SLLA272: do not use earth as the return or tie remote grounds with heavy wire. Run a signal-ground conductor within one installation (through 100 Ω against loops, common practice); isolate (isolated transceiver plus isolated DC-DC) between buildings or near motors and contactors.

### 6.4 Transceivers

| Part | Supply | Speed | Load | Failsafe | Bus ESD |
|---|---|---|---|---|---|
| MAX485 | 4.75 to 5.25 V | 2.5 Mbit/s | 1 UL | Open only | Not specified |
| SP3485 | 3.3 V | 10 Mbit/s | 32 nodes | Open only | ±2 kV HBM |
| THVD1450 | 3 to 5.5 V | 50 Mbit/s | 1/8 UL | Open, short, idle | ±18 kV IEC contact; ±18 V bus |

All use the 75176 pinout (RO, /RE, DE, DI, GND, A, B, VCC); footprint `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`. Assert DE before the start bit and release it after the last stop bit has left the shift register (transmit-complete, not buffer-empty); use the UART's RS-485 mode where available (ESP32 has one).

## 7. CAN and CAN FD

TI SLOA101: recessive, both lines about 2.5 V; dominant, CANH 3.5 V and CANL 1.5 V. 120 Ω at each trunk end, not on a removable node. 1 Mbit/s up to 40 m; stubs under 0.3 m; up to 30 nodes per ISO 11898. Lower rates reach farther: about 100 m at 500 kbit/s, about 500 m at 100–125 kbit/s (common practice; TI SLLA270 gives 500 m at 100 kbit/s). Split termination: two matched 60 Ω with 4.7 nF to ground (corner about 1.1 MHz).

The MCU needs a CAN controller (ESP32 TWAI, STM32 bxCAN/FDCAN, or SPI parts MCP2515 / MCP2518FD) plus a transceiver:

| Part | Supply / logic | Rate | Modes | Robustness |
|---|---|---|---|---|
| TJA1051T/3 | VCC 4.5 to 5.5 V, VIO 2.8 to 5.5 V | FD data phase to 5 Mbit/s | S pin high = silent | Bus ±58 V; ±8 kV IEC; TXD dominant timeout (min 20 kbit/s) |
| SN65HVD230 | 3.0 to 3.6 V | 1 Mbit/s, no FD rating | RS: ground = fast, 10 to 100 kΩ = slope, high = standby | Bus −4 to 16 V abs.; ±16 kV HBM |
| MCP2562(FD) | VDD 4.5 to 5.5 V, VIO 1.8 to 5.5 V | FD version up to 8 Mbit/s (distributor data) | STBY | — |

SN65HVD230 interoperates with 5 V transceivers, but its narrow bus range makes a ±58 V part the choice for 24 V machines. TJA1051T SO8 pinout: 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO (T/3), 6 CANL, 7 CANH, 8 S. On an FD bus, every node must be FD-capable or silent.

## 8. 1-Wire

DS18B20 (ADI): pull-up about 5 kΩ (4.7 kΩ in the circuits). Parasite power ties VDD to ground; conversions and EEPROM writes draw up to 1.5 mA, so switch a strong pull-up (P-MOSFET to the rail) on within 10 µs of Convert T (44h) or Copy Scratchpad (48h) and hold it for the conversion (750 ms at 12 bits, 93.75 ms at 9 bits) with no bus traffic. Avoid parasite power above 100 °C. Reset: master low at least 480 µs.

Long lines (ADI AN148): Cat5e at 5 V; resistor pull-up limits total cable to about 200 m, an active pull-up master reaches about 500 m. Linear topology; stubs under 3 m are negligible; unswitched stars are not recommended.

## 9. USB 2.0 basics

| Speed | Rate | Device pull-up |
|---|---|---|
| Low | 1.5 Mbit/s | 1.5 kΩ on D− to 3.3 V |
| Full | 12 Mbit/s | 1.5 kΩ on D+ to 3.3 V |
| High | 480 Mbit/s | Starts at full speed, chirps, removes pull-up |

Source: USB in a NutShell. Hosts pull both lines down with 15 kΩ.

- Devices: ESP32-S3, RP2040, nRF52840 and USB STM32s have the pull-up inside; a second one breaks enumeration. Self-powered devices should enable it only while VBUS is present (VBUS divider to a GPIO; common practice).
- Hosts: switched, current-limited 5 V on VBUS.
- Routing: 90 Ω differential (`pcb-design/references/stackups-and-routing.md`). USB-C sink: separate 5.1 kΩ on CC1 and CC2 (`pcb-design/references/esp32-hardware.md` section 6; receptacle `Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12`).
- ESD: USBLC6-2SC6 (`Package_TO_SOT_SMD:SOT-23-6`): IEC 61000-4-2 level 4, 3.5 pF max, clamps VBUS too. Place it at the connector.
- Cable: 5 m maximum (common practice).

## 10. I2S and PDM

I2S (NXP UM11732): SCK, WS (0 = left) and SD; two's complement, MSB first, one SCK after WS changes; receivers latch on the rising edge. The spec has no master clock, but most codecs want MCLK, typically 256 × fs (common practice). Bit clock = fs × slot bits × 2: 3.072 MHz for 48 kHz with 32-bit slots (computed).

PDM microphones (ST MP34DT06J): 1.6 to 3.6 V, clock 1.2 to 3.25 MHz. L/R to ground puts data in the clock-low phase, to VDD in the clock-high phase, so two microphones share one line. Decimate by 64: 3.072 MHz gives 48 kHz (computed).

Keep both on the board (under 10 to 20 cm), add 22 to 33 Ω at the clock source, and route clocks away from analog and antenna areas (common practice). Parts: `peripherals/references/storage-audio-and-timekeeping.md`.

## 11. SD cards and SDIO

- 10 kΩ pull-ups on CMD and DAT0 to DAT3 in SD and SPI mode; internal pull-ups are not reliable (Espressif).
- Original ESP32: DAT0 (GPIO2) must be low for download mode, DAT2 (GPIO12) sets flash voltage at reset. Burn the flash-voltage eFuse (irreversible; verify the module first) or use 1-bit/SPI mode.
- Identification at up to 400 kHz, Default Speed 25 MHz, High Speed 50 MHz at 3.3 V (common practice).
- 10 µF plus 100 nF at the socket; a P-MOSFET card-power switch lets firmware reset a hung card; card detect to a pulled-up GPIO; 22 to 33 Ω on CLK (common practice).

## 12. Ethernet

- MAC plus RMII PHY: about 9 signals plus MDC/MDIO and a shared 50 MHz REF_CLK (ESP-IDF docs). On the ESP32, an external clock can only enter on GPIO0, a strapping pin: hold the oscillator off until the driver starts, and do not let the ESP32 generate REF_CLK while Wi-Fi runs.
- No MAC: WIZnet W5500 (SPI to 80 MHz, modes 0 and 3, 8 sockets, 32 KB buffer, integrated 10/100 PHY, 3.3 V with 5 V tolerant I/O, LQFP-48).
- Magnetics are required. MagJack: HanRun HR911105A (LCSC C12074; THT right angle, shielded; `Connector_RJ:RJ45_Hanrun_HR911105A_Horizontal`). Wire centre taps per the PHY datasheet (current-mode PHYs need bias, voltage-mode PHYs do not).
- 100 Ω differential pairs; shield to chassis through 1 MΩ parallel 1 to 10 nF high-voltage capacitor (common practice). Channel length 100 m.

## 13. Shift registers and I/O expanders

| Part | Interface | Pins | Drive | Notes |
|---|---|---|---|---|
| 74HC595 | 3-wire, 25 MHz at 4.5 V | 8 out | ±6 mA; 70 mA total abs. max | /OE with pull-up as master enable; HCT version for 3.3 V logic at 5 V |
| 74HC165 | 3-wire | 8 in | — | Shares clock with a 595 chain |
| PCF8574(A) | I2C 100 kHz | 8 | Sinks 25 mA, sources 100 µA | Powers up high; drive loads active-low |
| MCP23017 | I2C, 0x20 to 0x27 | 16 | — | Rev. D datasheet: GPA7/GPB7 no longer inputs (Hackaday 2023) |
| TCA9555 | I2C 400 kHz, 0x20 to 0x27 | 16 | 25 mA sink (Tj ≤ 65 °C), 10 mA source | 1.65 to 5.5 V; 5 V tolerant; internal pull-ups; inputs at power-up |

Eight LEDs at about 8 mA is the practical 74HC595 limit (70 mA / 8, computed). Drive relays through a ULN2003A or TPL7407L (`pcb-design/references/protection-and-mains-safety.md` section 9.4). Firmware: `embedded-firmware/references/io-patterns.md` sections 2, 7, 8. Choose shift registers when I/O must survive I2C faults; choose expanders when pins are scarce or inputs need interrupts.

## 14. Level translation

| Method | Use for | Pitfalls |
|---|---|---|
| BSS138 shifter (gate to low rail, source low side, drain high side, pull-ups both sides) | I2C, 1-Wire, slow GPIO, about 100 to 400 kHz (common practice) | VGS(th) 0.8 to 1.5 V (onsemi), so a 1.8 V low rail is marginal; edges only as fast as the pull-ups |
| TXS0102 / TXS0104E / TXS0108E | Open-drain and mixed buses | VCCA ≤ VCCB, VCCA ≤ 3.6 V; internal 4 kΩ/40 kΩ pull-ups; keep loads under 70 pF and traces short (30 ns one-shot; reflections cause oscillation); driver under 50 Ω; OE pull-down for Hi-Z at power-up; open-drain only to 1.2 Mbit/s |
| TXB0102 / TXB0104 / TXB0108 | Short push-pull lines (SPI, SD data) | Not for open-drain; pull resistors under about 50 kΩ spoil VOH/VOL; driver must source more than ±2 mA; above 70 pF edges become RC-limited |
| 74LVC1T45 / 2T45 / 8T245 | Push-pull with known direction | DIR referenced to VCCA, high = A to B; ±24 mA at 3.3 V; 420 Mbit/s 3.3 to 5 V |
| 74AHCT125 / 74HCT245 at 5 V | 3.3 V to 5 V one way (LED data, 5 V inputs) | Not bidirectional |
| Divider | Slow 5 V to 3.3 V inputs | 10 kΩ / 20 kΩ with 10 pF gives about 70 ns time constant (computed) |

Avoid the 8-channel TXS0108E/TXB0108 breakouts for anything on a cable.

## 15. ESD and cable protection

Protect at the connector with a short ground return (`pcb-design/references/protection-and-mains-safety.md` section 3).

| Interface | Protection |
|---|---|
| USB 2.0 | USBLC6-2SC6 |
| Fast lines leaving the board | TPD4E05U06 (0.5 pF, 5.5 V working, ±12 kV contact, USON-10) |
| I2C/SPI off-board | 5.5 V TVS array plus 33 to 100 Ω series resistors; recheck rise time (common practice) |
| RS-485 | SM712 (−7/+12 V, 400 W, SOT-23; MDD version LCSC C502564); GDT or PTC for outdoor surge (common practice) |
| CAN, 12/24 V | NUP2105L (24 V working, 30 pF max, ±30 kV, SOT-23) |
| RS-232 | MAX3232 ±15 kV HBM; TVS for field wiring |
| Ethernet | Magnetics isolate; ESD array on the PHY side if needed |
| 1-Wire, terminal GPIO | TVS, 100 Ω to 1 kΩ series, RC filter (common practice) |
| LED strip data | 300 to 500 Ω series at the strip (`electronics-fundamentals/references/motors-and-actuators.md`) |

## 16. Cable length and interface selection

| Interface | Practical length | Choose it for |
|---|---|---|
| I2C | On-board; under 1 m at 100 kHz; 20 to 30 m with PCA9600/P82B715 | Sensors and small peripherals |
| SPI | On-board; under about 30 cm off-board | Displays, flash, fast ADCs |
| TTL UART | Under 1 to 2 m | MCU to module (GPS, modem, second MCU) |
| RS-232 | About 15 m | Legacy equipment |
| RS-485 | 1200 m at low rates; length × rate < 10^7 | Field bus with many nodes (Modbus RTU) |
| CAN / CAN FD | 40 m at 1 Mbit/s; about 500 m at 125 kbit/s | Multi-master networks, vehicles, motor controllers |
| 1-Wire | About 200 m (resistor), 500 m (active pull-up) | A few temperature sensors on long wire |
| USB 2.0 | 5 m | PC link, firmware updates |
| Ethernet | 100 m | Wired networked devices |
| I2S, PDM, SDIO, RMII | Under about 10 to 20 cm | Audio, storage, PHY links |
| 74HC595/165, TCA9555 | On-board | Extra GPIO |

## Sources

- https://www.ti.com/lit/sg/sdyu001ab/sdyu001ab.pdf
- https://www.ti.com/lit/an/slva689/slva689.pdf
- https://www.nxp.com/docs/en/user-guide/UM10204.pdf
- https://www.ti.com/lit/ds/symlink/tca9548a.pdf
- https://www.nxp.com/docs/en/data-sheet/PCA9600.pdf
- https://www.nxp.com/docs/en/data-sheet/P82B715.pdf
- https://www.ti.com/lit/an/scea044/scea044.pdf
- https://www.ti.com/lit/an/scea043/scea043.pdf
- https://www.ti.com/lit/ds/symlink/txs0108e.pdf
- https://www.onsemi.com/pdf/datasheet/bss138-d.pdf
- https://www.ti.com/lit/ds/symlink/sn74lvc1t45.pdf
- https://www.analog.com/en/resources/technical-articles/determining-clock-accuracy-requirements-for-uart-communications.html
- https://www.ti.com/lit/ds/symlink/max3232.pdf
- https://www.ti.com/lit/an/slla272d/slla272d.pdf
- https://www.ti.com/lit/ds/symlink/thvd1450.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX1487-MAX491.pdf
- https://www.maxlinear.com/ds/sp3485.pdf
- https://www.nxp.com/docs/en/data-sheet/TJA1051.pdf
- https://www.ti.com/lit/ds/symlink/sn65hvd230.pdf
- https://hken.rs-online.com/web/p/can-interface-ics/1771916
- https://www.ti.com/lit/an/sloa101b/sloa101b.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf
- https://www.analog.com/en/resources/technical-articles/guidelines-for-reliable-long-line-1wire-networks.html
- https://www.beyondlogic.org/usbnutshell/usb2.shtml
- https://www.st.com/resource/en/datasheet/usblc6-2.pdf
- https://www.ti.com/lit/ds/symlink/tpd4e05u06.pdf
- https://www.onsemi.com/pdf/datasheet/nup2105l-d.pdf
- https://www.lcsc.com/product-detail/TVS_MDD-Microdiode-Electronics-SM712_C502564.html
- https://www.nxp.com/docs/en/user-manual/UM11732.pdf
- https://www.st.com/resource/en/datasheet/mp34dt06j.pdf
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sd_pullup_requirements.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_eth.html
- https://docs.wiznet.io/Product/Chip/Ethernet/W5500
- https://lcsc.com/product-detail/Ethernet-Connectors-Modular-Connectors-RJ45-RJ11_HANRUN-Zhongshan-HanRun-Elec-HR911105A_C12074.html
- https://www.ti.com/lit/ds/symlink/pcf8574.pdf
- https://www.nxp.com/docs/en/data-sheet/PCF8574_PCF8574A.pdf
- https://hackaday.com/tag/screaming
- https://www.ti.com/lit/ds/symlink/tca9555.pdf
- https://www.ti.com/lit/ds/symlink/sn74hc595.pdf
- https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html
- https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices
- https://www.analog.com/media/en/technical-documentation/data-sheets/DS3231.pdf
