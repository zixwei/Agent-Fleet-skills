# SPI, I2C, 1-Wire and I2S

Use this file when you design the board-level serial buses between an MCU and its chips: choosing SPI modes and chip-select timing, sharing an SPI bus (SD cards included), running SPI faster or farther, sizing I2C pull-ups and checking rise time, handling clock stretching, address clashes, multiplexers, bus recovery, level shifting and long I2C runs, SMBus and I3C differences, 1-Wire timing and long lines, and I2S, TDM and PDM audio links. Logic levels, the short bus summaries and translator basics are in `electronics-fundamentals/references/digital-interfaces.md` (read it first; this file goes deeper and does not repeat its tables). Debugging with a logic analyser and scope: `embedded-firmware/references/bus-tools.md`. I2C bus-recovery firmware for expanders: `embedded-firmware/references/io-patterns.md` section 7. Routing and stackups: `pcb-design/references/stackups-and-routing.md`. Connectors, cables, isolation and ESD for lines that leave the board: `interfaces-and-protocols/references/wiring-connectors-and-protection.md`. Audio and storage parts: `peripherals/references/storage-audio-and-timekeeping.md`. Pull-up calculator: `interfaces-and-protocols/scripts/i2c_pullup.py`.

## Quick rules

- SPI: read mode, bit order, maximum clock and CS setup, hold and high times from every device's datasheet. Never copy them from another device on the same bus.
- SPI: one chip select per device, each with a pull-up so every device stays deselected while the MCU is in reset or being flashed.
- SPI: with DMA, release CS only after the last bit has left the shift register, not when the DMA transfer counter reaches zero.
- SPI on a PCB above about 10 MHz: put a series resistor at each clock and data driver (common practice; section 2.6). Off the board, check the round-trip timing budget before choosing the clock.
- SD card sharing an SPI bus: initialise the card first, hold every other CS high while doing it, and keep 10–50 kΩ pull-ups (Espressif).
- I2C: size pull-ups with Rp(min) = (VDD − VOL) / IOL and Rp(max) = tr / (0.8473 × Cb) (UM10204 values via TI SLVA689). Run `scripts/i2c_pullup.py`.
- I2C Fast-mode: resistor pull-ups suit buses up to 200 pF; from 200 to 400 pF UM10204 asks for a current source or switched pull-up.
- Count every pull-up on the bus, including those on breakout boards. Five 4.7 kΩ modules at 3.3 V already fall below Rp(min) (computed, section 3.2).
- I2C has no clock-stretch time limit; SMBus limits a target to 35 ms (UM10204 section 4.2.2). Set controller timeouts longer than the slowest target's stretch.
- Recover a stuck SDA with up to nine SCL pulses and a STOP. A stuck SCL needs the device's reset pin or a power cycle (UM10204 section 3.1.16).
- Give I2C devices that can hang a reset line or a switched supply.
- Translate I2C levels with a pass-FET circuit (BSS138, PCA9306, LSF) or an I2C buffer. TXB-type auto-direction translators are not for open-drain lines.
- I2C stays on the board. Over 1–3 m use a differential extender (PCA9615) or a current buffer (P82B715); over tens of metres switch to RS-485 or CAN.
- 1-Wire: master timing from AN126, 4.7 kΩ pull-up, linear topology, strong pull-up within 10 µs for parasite-powered conversions (DS18B20).
- 1-Wire beyond a few metres: Cat5e, one pair, a bridge with active pull-up (DS2482-100); resistor pull-ups reach about 200 m total cable weight (AN148).
- Check the CRC of every 1-Wire ROM ID and scratchpad read. An 85.0 °C reading means the conversion did not run.
- I2S: WS low is the left channel and data starts one clock after WS changes (UM11732). Left-justified and TDM formats are not I2S; set the format on both ends.
- Keep I2S, TDM and PDM on the board, short, with a series resistor at each clock source (common practice).

## 1. Choosing a bus

| Need | SPI | I2C | 1-Wire | I2S / TDM |
|---|---|---|---|---|
| Wires (plus ground) | 3 + one CS per device | 2 | 1 (power can share it) | 3 (+ MCLK) |
| Typical speed | 1–80 MHz | 100 kHz, 400 kHz, 1 MHz | about 14 kbit/s at standard speed | 1–25 MHz bit clock |
| Addressing | CS line | 7-bit address | 64-bit ROM ID | slot position |
| Topology | star from MCU, or daisy chain | multi-drop bus | multi-drop line | point to point or TDM bus |
| Length | on board; under 30 cm off board | on board; buffers for metres | tens to hundreds of metres | on board |
| Typical parts | flash, displays, ADCs, SD cards, radios | sensors, EEPROM, RTC, expanders | DS18B20, iButton, ID chips | codecs, DACs, amplifiers, microphones |

The 1-Wire figure is one bit per 70 µs slot (AN126 standard speed, A + B; computed); the DS2482-100 gives a typical slot of 69.3 µs. Cable lengths are summarised in `electronics-fundamentals/references/digital-interfaces.md` section 16.

## 2. SPI

### 2.1 Modes

The four modes (CPOL, CPHA) and which edge samples and which edge shifts are tabulated in `digital-interfaces.md` section 4 and `embedded-firmware/references/bus-tools.md` section 4.1 (after the ADI SPI introduction). Points that cause bugs:

- Modes 0 and 3 sample on the rising edge, modes 1 and 2 on the falling edge. A device that lists "mode 0 or 3" only cares about the sampling edge; the SCK idle level is free.
- CPOL is set by the SCK level while CS is inactive. Set the SPI peripheral's mode before pulling CS low, or the first edge is a false one.
- Bit order is per device. Most are MSB first; check LSB-first parts (some display drivers and shift registers).
- Some devices change mode with the command (flash in SPI versus QPI mode).

### 2.2 Chip-select timing

Every SPI device gives three CS times: setup (CS active to first SCK edge), hold (last SCK edge to CS inactive) and minimum CS high time between frames. Names vary (tCSS, tCSH, tCSHI, tSHSL).

| Fault | Cause | Fix |
|---|---|---|
| Last bit or last byte lost | CS released before the shift register emptied (DMA counter or FIFO empty flag used as "done") | Wait for the peripheral's busy flag or transfer-complete interrupt |
| Device ignores every other command | CS high time too short; flash and ADCs start internal work on CS rising | Add the datasheet's tCSH/tSHSL gap |
| Device needs CS low for the whole command, but CS toggles per byte | Hardware CS of some SPI peripherals pulses between words | Drive CS from a GPIO |
| First transfer after boot corrupt | CS floating during reset; SCK idle level changed after CS fell | Pull-up on CS; configure SPI before asserting CS |

### 2.3 Several devices on one bus

- One CS per device, each pulled up (10 kΩ is common practice). Never assert two CS lines at once: two MISO drivers fight.
- Run each transaction at the speed and mode of the device addressed. ESP-IDF, Zephyr and Linux attach these settings per device; on bare metal, reprogram the peripheral before each CS.
- MISO must be tri-stated by every deselected device. Parts that do not release MISO (some SD cards in SPI mode, some radio modules; common practice) get their own bus, or a buffer such as a 74LVC1G125 whose enable follows their CS.
- Capacitive load slows edges: Espressif warns that the SD card setup time can be violated on a heavily loaded bus, and that a device must source more than about 700 µA against the 10–50 kΩ SD pull-ups to be read correctly (ESP-IDF "Sharing the SPI bus among SD card and other SPI devices").
- SD card start-up order (Espressif): initialise the SPI bus, hold every other device's CS high, mount the card (this switches it to SPI mode), then talk to the other devices. Once in SPI mode the card stays there until it is power-cycled.
- If the card fails at speed, check timing first, then probe at 400 kHz (Espressif). Pull-ups and card power switching: `digital-interfaces.md` section 11.

### 2.4 Daisy chain

In a daisy chain all devices share SCK and one CS; MOSI enters the first device, its output feeds the next, and the last output returns to MISO. For n devices of 8 bits, the MCU clocks 8 × n bits per frame; the third device in an 8-bit chain needs 24 clocks (ADI SPI introduction). Only devices that state daisy-chain support work this way: shift registers (74HC595), LED drivers and many motor drivers and ADCs. One CS rising edge latches all devices together, which is useful for simultaneous updates.

### 2.5 Dual, Quad and Octal SPI

| Width | Data lines | Typical use | Notes |
|---|---|---|---|
| Single | MOSI, MISO | everything | full duplex |
| Dual | IO0, IO1 | flash reads | half duplex during the data phase |
| Quad | IO0–IO3 | flash, PSRAM, displays | IO2 and IO3 share the /WP and /HOLD (or /RESET) pins of most flash chips; their quad-enable setting frees them (common practice: read the flash datasheet) |
| Octal | IO0–IO7, often with DQS | octal flash and PSRAM | ESP32-S3 F8R8 modules |

"Line mode" is the number of lines carrying data in the data phase (Espressif). On ESP32-S3, quad flash supports only STR (single transfer rate), quad PSRAM only STR, octal PSRAM only DTR; 120 MHz DDR is experimental and needs temperature-based calibration; burning the octal-flash eFuse is irreversible (ESP-IDF "Flash and PSRAM configuration"). Keep quad and octal memory traces short and equal, next to the MCU or inside the module.

### 2.6 Clock rate, trace length and series termination

Timing budget for a read: the SCK edge travels to the device, the device drives MISO after its clock-to-output time, and MISO travels back before the controller's setup time:

```text
2 × t_prop + t_CO(device) + t_SU(controller) < 1 / (2 × f_SCK)   (mode 0, sampling on the next edge)
```

Worked example (computed) with t_CO = 20 ns (example value; take yours from the datasheet), t_SU = 5 ns, cable delay 5 ns/m (common practice):

| Clock | Half period | 1 m cable (10 ns round trip) | 2 m cable (20 ns) |
|---|---|---|---|
| 4 MHz | 125 ns | 35 ns: passes | 45 ns: passes |
| 10 MHz | 50 ns | 35 ns: passes | 45 ns: marginal |
| 20 MHz | 25 ns | 35 ns: fails | 45 ns: fails |

On a PCB the distance term is small (6–7 ps/mm, common practice) and reflections set the limit. A trace behaves as a transmission line when its one-way delay exceeds about one sixth of the edge rise time (common practice): with 1 ns edges that is about 25 mm of FR-4 (computed). Then fit a series resistor at the driver so that driver resistance plus resistor equals the trace impedance:

```text
R_series = Z0 − R_driver      e.g. 50 Ω trace, 25 Ω driver → 22–27 Ω (computed; read R_driver from the MCU's output I-V data)
```

ESP32 example (ESP-IDF SPI master page): MISO setup limits full-duplex clock to 80 / (floor(delay / 12.5 ns) + 1) MHz, where the delay is the device's MISO valid time plus 25 ns if the signals go through the GPIO matrix instead of the IO_MUX pins. A device with 50 ns MISO delay allows 16 MHz on IO_MUX pins and 11.4 MHz through the matrix; with no delay the limits are 80 and 26.7 MHz. If any SPI signal uses the GPIO matrix, all of them do.

Default when the driver resistance is unknown: 22–33 Ω footprints at SCK, MOSI and every CS driver, and at MISO near the device (common practice; `pcb-design/references/emc-design-and-precompliance.md` section 4.3). Reduce the GPIO drive strength setting where the MCU offers one.

### 2.7 SPI over cables

- Keep off-board SPI under about 30 cm at a few MHz, with a ground wire next to SCK and next to MISO (common practice; `digital-interfaces.md` section 4).
- Slow the clock until the budget in 2.6 passes with margin; some SPI peripherals can delay the MISO sampling point (check the reference manual).
- Beyond that, use differential transceivers for SCK, MOSI, MISO and CS (RS-422 or LVDS class parts; common practice), or move the remote device behind a small MCU and use RS-485 or CAN.
- Protect every line at the connector: `interfaces-and-protocols/references/wiring-connectors-and-protection.md`.

## 3. I2C

### 3.1 Modes and limits

From NXP UM10204 Rev. 7.0, as tabulated in TI SLVA689 Table 1 and TI SBAA565 Tables 6-2 to 6-4:

| Parameter | Standard-mode | Fast-mode | Fast-mode Plus |
|---|---|---|---|
| fSCL | 0–100 kHz | 0–400 kHz | 0–1 MHz |
| tr max (30 % to 70 %) | 1000 ns | 300 ns | 120 ns |
| Cb max per line | 400 pF | 400 pF | 550 pF |
| VIL max / VIH min | 0.3 × VDD / 0.7 × VDD | same | same |
| VOL max, VDD > 2 V | 0.4 V at 3 mA | 0.4 V at 3 mA | 0.4 V at 20 mA |
| VOL max, VDD ≤ 2 V | not specified | 0.2 × VDD at 2 mA | 0.2 × VDD at 2 mA |
| Extra sink rating | — | 6 mA at VOL 0.6 V | — |
| Pin capacitance Ci | 10 pF in the ADS1119 example of SBAA565; take your devices' values | same | same |

- Hs-mode (3.4 Mbit/s) uses a current-source pull-up on SCLH above 100 pF; Ultra Fast-mode (5 Mbit/s) is push-pull and write-only (UM10204 section 5). The calculator does not model them.
- The bus runs at the speed of its slowest device. A PCF8574 caps it at 100 kHz.
- Legacy devices with fixed thresholds (VIL 1.5 V, VIH 3.0 V) exist; new devices must use 30 % and 70 % of VDD (UM10204 section 3.1.2).

### 3.2 Pull-up sizing

```text
Rp(min) = (VDD − VOL(max)) / IOL        the weakest driver must still pull below VOL
Rp(max) = tr(max) / (0.8473 × Cb)        rise from 30 % to 70 % of VDD within tr(max)
tr      = 0.8473 × Rp × Cb               0.8473 = ln(0.7 / 0.3)
```

(TI SLVA689 equations 1 and 6.) Cb is the total per line: device pins (about 10 pF each), traces (about 1 pF/cm) and cable (50–100 pF/m), all common practice estimates; measure it on a prototype with a scope (`bus-tools.md` section 3.2).

```sh
scripts/i2c_pullup.py --vdd 3.3 --mode fm --devices 4 --trace-pf 15 --cable-pf 30 --margin 20
scripts/i2c_pullup.py --vdd 3.3 --mode fm --cb 102 --rp 1175        # check a chosen value
```

Worked example (computed with the script): a 3.3 V Fast-mode bus with four sensor boards, 15 pF of traces and 0.5 m of cable (30 pF), plus 20 %: Cb = 102 pF.

| Quantity | Result |
|---|---|
| Rp(min) | (3.3 − 0.4) V / 3 mA = 967 Ω |
| Rp(max) | 300 ns / (0.8473 × 102 pF) = 3.47 kΩ |
| Recommended (E24, ±5 %, 80 % of tr max) | 2.4 kΩ: tr 207 ns, 1.21 mA per line when low |
| Four boards, each with 4.7 kΩ, in parallel (1.175 kΩ) | tr 102 ns, 2.47 mA when low: still legal |
| Five such boards (940 Ω) | below Rp(min): VOL rises above 0.4 V |

More reference points (computed): Fast-mode at 3.3 V and 200 pF allows 967 Ω–1.77 kΩ (SLVA689's own example); Fast-mode at 400 pF has no resistor solution (Rp(max) 885 Ω); Fast-mode Plus at 3.3 V and 550 pF needs 145–258 Ω and every device must sink 20 mA; Fast-mode at 1.8 V and 100 pF allows 720 Ω–3.54 kΩ.

Rules:

- Fast-mode between 200 and 400 pF: use a current-source (3 mA maximum) or switched-resistor pull-up (UM10204 section 5.1), or split the bus with a switch or buffer.
- One pull-up pair per bus segment. Remove or open the pull-up jumpers on all but one breakout board.
- On battery devices choose the largest value that meets tr; the low-level current flows for every 0 bit.
- Internal MCU pull-ups are too weak for real buses. ESP-IDF says the ESP32 internal pull-up is not strong enough at high frequency and recommends external 2–5 kΩ (ESP-IDF I2C driver page).

### 3.3 Clock stretching

A target may hold SCL low to pause the transfer, either once per byte (after the ACK, until it is ready) or on every bit (MCU-based targets). It is optional; most targets cannot drive SCL at all (UM10204 section 3.1.9). I2C sets no time limit; SMBus targets may stretch for at most 35 ms (UM10204 section 4.2.2). Ultra Fast-mode targets may not stretch.

| Controller | Behaviour |
|---|---|
| ESP32 (ESP-IDF I2C master) | Waits for a stretching target up to the per-device `scl_wait_us` timeout; ESP-IDF warns not to set it small, because a target can stretch for 12 ms. As a target, the ESP32 controller cannot stretch the clock (ESP-IDF I2C page). |
| Raspberry Pi 1–4 (BCM2835 family, BSC0/BSC1) | A Raspberry Pi engineer, writing from memory, describes stretching as supported only in the address-ACK phase and only when it lasts at least half a clock; the maintainers say the newer BCM2711 controllers (i2c3 to i2c6 overlays) behave correctly; Pi 5's RP1 controller supports stretching correctly. Users report `dtoverlay=i2c-gpio` as a reliable workaround (raspberrypi/linux issue 4884). |
| Bit-banged controllers | Must read SCL back after releasing it and wait while it stays low (common practice). |

Design rules: give the controller's timeout margin over the slowest target's stretch (sensor conversion time, MCU interrupt latency); avoid MCU-based I2C targets on Raspberry Pi BSC0/BSC1; prefer devices that NACK while busy (EEPROMs during a write cycle) over long stretches.

### 3.4 Addresses and conflicts

A 7-bit address follows START, then the R/W bit (0 = write). Datasheets that print "0x90 write, 0x91 read" mean 7-bit address 0x48. Reserved addresses (UM10204 section 3.1.12, Table 4):

| Address bits | Use |
|---|---|
| 0000 000 + 0 | General call (second byte 06h = software reset and address reload, optional) |
| 0000 000 + 1 | START byte |
| 0000 001 X | CBUS (I2C devices must not answer) |
| 0000 010 X | Different bus format |
| 0000 011 X | Future use |
| 0000 1XX X | Hs-mode controller code |
| 1111 1XX 1 | Device ID read (12-bit manufacturer, 9-bit part, 3-bit revision; optional) |
| 1111 0XX X | 10-bit addressing (first byte carries the two top address bits) |

In 7-bit terms: avoid 0x00–0x07 and 0x78–0x7F. Fixes for two parts at one address, in order of preference: an address pin or a different variant (PCF8574 0x20–0x27 versus PCF8574A 0x38–0x3F), a second I2C controller, a multiplexer (3.5). Watch for parts that answer at several addresses (EEPROMs that use address bits as block selects).

### 3.5 Multiplexers and switches

TCA9548A (TI): 1-to-8 switch, address 0x70–0x77, 1.65–5.5 V, 400 kHz; a control register bit mask enables channels; all channels are off after power-up and RESET (`digital-interfaces.md` section 3.3). Use:

- Several identical sensors at one fixed address, one per channel.
- Capacitance splitting: only the enabled channels load the bus; Cb = upstream + every enabled channel.
- Level translation: each channel has its own pull-ups to its own voltage; the pass FETs limit the high level to about the switch supply (common practice: check the datasheet's VPASS curve).
- Fault isolation: a device that hangs its channel can be cut off; drive RESET from a GPIO.

Disable all channels before enabling another unless you want them in parallel; two devices with the same address on two enabled channels collide.

### 3.6 Bus recovery

When a target is reset or loses power mid-read it can hold SDA low. UM10204 section 3.1.16: the controller sends up to nine SCL pulses until the target releases SDA, then a STOP; if SDA stays low, use the device's hardware reset or a power cycle. If SCL itself is stuck, only a hardware reset or power cycle helps (every device has a power-on reset). Run the recovery at boot and after every timeout (code in section 7.5; driver-level recovery in `embedded-firmware/references/io-patterns.md` section 7).

### 3.7 Level shifting

| Method | How it works | Use | Limits |
|---|---|---|---|
| BSS138 pass FET (gate to the low supply, source to the low side, drain to the high side, pull-ups on both sides) | Low side pulls low: FET conducts. High side pulls low: body diode pulls the source down until the FET turns on. Idle: FET off, each side pulled to its own rail | I2C, 1-Wire, slow open-drain lines | Low rail must exceed VGS(th) with margin: BSS138 VGS(th) 0.8–1.5 V (onsemi, via `digital-interfaces.md` section 14), so 1.8 V is marginal; edges only as fast as the pull-ups |
| PCA9306 (TI) | Integrated pass FET with EN tied to VREF2 through about 200 kΩ | I2C, 100 and 400 kHz | VREF1 1.2 V to VREF2 − 0.6 V; VREF2 1.8–5.5 V; I/O 5 V tolerant; RON 3.5 Ω typical at EN 4.5 V; total Cb on both sides under 400 pF |
| LSF010x (TI) | Same principle, more channels; push-pull or open-drain | I2C, MDIO, GPIO | VREF_B at least 0.8 V above VREF_A; size pull-ups for 15 mA: (VPU − 0.35 V) / 15 mA, about 310 Ω at 5 V (SLVA675) |
| TXS0102/4/8E (TI) | Pass FET plus one-shot edge accelerators, internal 10 kΩ (TXS0108E: 4 kΩ / 40 kΩ) | Open-drain and mixed lines, short | Keep loads under 70 pF; long traces reflect into the one-shot and oscillate (SCEA044) |
| TXB0102/4/8 (TI) | Auto-direction push-pull buffers | Short push-pull lines only (SPI, UART, SD data) | Not for I2C or any line with pull-ups under about 50 kΩ (`digital-interfaces.md` section 14) |
| Bus buffers with static offset (PCA9615 A side, ISO1540 side 1) | Drive their buffered side low to an offset level | Buffering, isolation | Their low level is 0.47–0.6 V (PCA9615) or 0.57–0.8 V (ISO1540): never connect two such offset sides together, and check VIL of the other devices on that segment (common practice from the datasheet values) |

The circuit description of the BSS138 shifter follows the pass-FET principle in TI SLVA675; NXP AN10441, the original note for the discrete circuit, could not be read for this file.

### 3.8 Long cables

| Option | Method | Reach |
|---|---|---|
| Plain I2C | none | under about 1 m at 100 kHz (`digital-interfaces.md` section 16) |
| PCA9615 (NXP) | Converts SDA and SCL to two differential pairs (dI2C) | 1 MHz; at least 3 m of twisted pair, farther at lower clock; terminate each end with 600 Ω / 120 Ω / 600 Ω (about 100 Ω) at VDD(B) = 5 V on Cat5; ground offset up to about 0.5 × VDD(B); A side 2.3–5.5 V, B side 3.0–5.5 V (best at 5 V); TSSOP-10 |
| P82B715 (NXP) | Current buffer, ×10, one at each cable end | 100 kHz proven on 30 m of cable in the quick design; cable side up to about 3–4 nF; 4.5–12 V for full performance; cable pull-ups sized for 30 mA (170 Ω minimum at 5 V ±10 %) |
| PCA9600 | Splits each line into Tx/Rx to isolate capacitance | `digital-interfaces.md` section 3.4 |
| RS-485 or CAN with a remote MCU | Real field bus | hundreds of metres; see the UART, RS-485 and CAN material in `digital-interfaces.md` sections 6–7 |

Run SDA and SCL in separate twisted pairs, each with a ground return; protect both ends (common practice).

### 3.9 SMBus differences

| Item | I2C | SMBus |
|---|---|---|
| Clock | 0 Hz to the mode maximum | 10–100 kHz (UM10204 section 4.2.1) |
| Timeout | none | targets reset after a stretch beyond 35 ms (UM10204 section 4.2.2) |
| Logic levels | 30 % / 70 % of VDD | fixed 0.8 V / 2.1 V; mixing is fine above VDD 3.0 V (UM10204) |
| Sink current at 0.4 V | 3 mA | 350 µA low power, 4 mA high power; size pull-ups for 3 mA when mixing (UM10204 section 4.2.3) |
| PEC | — | optional CRC-8 byte before STOP (Linux SMBus protocol docs) |
| Alert | — | shared interrupt line for several targets (Linux docs) |
| Block transfers | unlimited | up to 32 bytes with a count byte (Linux docs) |
| ARP | — | address resolution at address 0x61, PEC required (Linux docs) |

SMBus 3.3 (May 2024) is the current release listed by smbus.org; the specification PDF itself could not be fetched (robots.txt), so this table relies on UM10204 and the Linux kernel documentation.

### 3.10 I3C in brief

MIPI I3C is the two-wire successor to I2C: dynamic addressing, in-band interrupts, multi-controller support, about 11.1 Mbit/s typical and HDR modes towards 100 Mbit/s; I3C and I2C devices can share a bus (MIPI I3C page). I3C v1.2 dates from February 2025; I3C Basic v1.2 (April 2025) is available without MIPI membership. Choose it only when both controller and sensors support it; most MCUs in this plugin speak only I2C.

## 4. 1-Wire

### 4.1 Timing

Recommended master timing from ADI AN126 (µs):

| Step | Parameter | Standard | Overdrive |
|---|---|---|---|
| Write 1 | low A, then release B | 6, 64 | 1.0, 7.5 |
| Write 0 | low C, then release D | 60, 10 | 7.5, 2.5 |
| Read bit | low A, release, sample after E, finish with F | 6, 9, 55 | 1.0, 1.0, 7 |
| Reset | wait G, low H, release and sample presence after I, recover J | 0, 480, 70, 410 | 2.5, 70, 8.5, 40 |

- A bit slot must not be interrupted while it is generated (AN126). Disable interrupts per bit, not per byte, so the rest of the system keeps running.
- Use hardware where possible: a UART at two baud rates, an RMT or PIO peripheral, or a DS2482 bridge (common practice for the first three).

### 4.2 Pull-up and parasite power (DS18B20)

- Pull-up about 5 kΩ; the datasheet circuits use 4.7 kΩ. VDD 3.0–5.5 V.
- Parasite power: tie VDD to ground; within 10 µs of Convert T (44h) or Copy Scratchpad (48h) switch on a strong pull-up (a P-MOSFET to the rail) and hold it for the conversion time or at least 10 ms for the copy, with no bus traffic. Conversion current reaches 1.5 mA. Avoid parasite power above 100 °C.
- Conversion time: 93.75 ms at 9 bits, 187.5 ms at 10, 375 ms at 11, 750 ms at 12 bits (default).
- 85.0 °C (0550h) is the power-on value of the temperature register: seeing it means the conversion did not happen.

### 4.3 Long lines (ADI AN148)

| Term | Meaning |
|---|---|
| Radius | Wire distance from master to the farthest slave |
| Weight | Total wire length connected to the master; each slave adds about 0.5 m (iButton about 1 m) |

- Simple resistor pull-up: weight up to about 200 m. Active pull-up master: radius and weight up to about 500 m.
- Cat5e unshielded twisted pair, one pair for data and return, 5 V from the master; Cat5e adds about 52 pF/m.
- Linear topology. Stubs under 3 m are negligible; unswitched stars are not recommended and carry no guarantee.
- Parasite-powered slaves on long lines fail with long runs of 0 bits: the line stays low too long and they reset. Power them locally on long networks.

### 4.4 DS2482-100 I2C-to-1-Wire bridge

| Item | Value (ADI DS2482-100 Rev 11) |
|---|---|
| Supply | 2.9–5.5 V |
| I2C | 100 and 400 kHz; address 0011 0 A1 A0 set by AD1/AD0 to VCC or GND |
| 1-Wire pull-up | Internal RWPU 1000–1675 Ω; active pull-up (APU) recommended unless only one slave |
| Strong pull-up | SPU bit before Write Byte or Single Bit; PCTLZ output drives an external P-MOSFET for more current |
| 1-Wire load | up to 1 nF at standard speed, 300 pF at overdrive |
| Commands | Device Reset F0h, Set Read Pointer E1h, Write Configuration D2h, 1-Wire Reset B4h, Single Bit 87h, Write Byte A5h, Read Byte 96h, Triplet 78h |
| Package | SO-8 or WLP-8 |

The bridge takes the bit timing out of the MCU and its active pull-up drives longer lines than a GPIO with a resistor.

### 4.5 ROM IDs and CRC

Every slave has a 64-bit ROM code: family code in the lowest byte (28h for the DS18B20), a 48-bit serial number, and a CRC-8 in the top byte, polynomial X^8 + X^5 + X^4 + 1 (DS18B20 datasheet). The scratchpad ends with the same CRC. ROM commands: Search ROM F0h, Read ROM 33h, Match ROM 55h, Skip ROM CCh, Alarm Search ECh. DS18B20 function commands: Convert T 44h, Write Scratchpad 4Eh, Read Scratchpad BEh, Copy Scratchpad 48h, Recall E2 B8h, Read Power Supply B4h. Code: section 7.6.

## 5. I2S, TDM and PDM

### 5.1 I2S (NXP UM11732, Rev. 3.0)

- Signals: SCK (bit clock), WS (word select) and SD (data). The device generating SCK and WS is the controller; either transmitter or receiver can be it.
- WS = 0 is channel 1 (left), WS = 1 channel 2 (right).
- Data is two's complement, MSB first, starting one SCK period after WS changes, so the LSB of one word sits in the last clock before WS changes again.
- Word lengths may differ: a receiver ignores extra bits after its LSB and fills missing bits with zeros. That is why MSB-first works across 16, 24 and 32-bit parts.
- The receiver latches on the rising (leading) SCK edge.
- Timing: SCK high and low at least 0.35 T; receiver setup at least 0.2 T; transmitter delay at most 0.8 T.
- Levels in the original specification are TTL (VIL 0.8 V, VIH 2.0 V); modern parts use their I/O supply's CMOS levels.

### 5.2 Other frame formats and clock maths

| Format | Frame sync | Data position | Example parts |
|---|---|---|---|
| I2S (Philips) | WS low = left | one bit clock after the WS edge | most codecs and DACs |
| Left-justified | LRCK high = left (check the part) | MSB on the LRCK edge, no delay | PCM5102A with FMT pin high |
| Right-justified | per part | LSB at the end of the half frame | older DACs |
| TDM | short or long FSYNC pulse per frame | slots one after another, offset per register | TLV320ADC5140 (up to 64 slots, 8 channels) |

```text
BCLK = fs × slot bits × slots          (2 slots for stereo I2S)
48 kHz, 32-bit slots, stereo   → 3.072 MHz      44.1 kHz, 32-bit, stereo → 2.8224 MHz
48 kHz, 8 slots × 32 bits (TDM) → 12.288 MHz    (all computed)
```

- TLV320ADC5140: BCLK-to-FSYNC ratios 16–2048, master BCLK up to 24.576 MHz, unsupported clock ratios mute the channels and raise a clock-error interrupt; in TDM the BCLK cycles per frame must cover active channels × word length.
- PCM5102A: I2S or left-justified by its FMT pin, 16/24/32-bit words, 8–384 kHz; BCK at 32, 48 or 64 fs; its PLL builds the system clock from BCK when SCK is grounded.
- MCLK (system clock, often 256 × fs) is not part of the I2S specification, but many codecs need it; check the codec's clocking table (common practice).

### 5.3 PDM microphones

PDM carries one-bit oversampled audio on one data line per microphone pair; the L/R pin decides on which clock phase each microphone drives the line (`digital-interfaces.md` section 10, ST MP34DT06J). The receiver decimates: 3.072 MHz / 64 = 48 kHz (computed). PDM inputs on codecs: TLV320ADC5140 accepts PDM clocks of 0.768–6.144 MHz with 30 ns data setup. MCU support: ESP32-family I2S PDM RX mode, STM32 DFSDM/MDF or SAI PDM, RP2040 PIO (common practice). Parts: `peripherals/references/storage-audio-and-timekeeping.md` section B6.

## 6. Wiring tables

### 6.1 I2C sensor

| Signal | ESP32 (ESP-IDF / Arduino) | STM32 (HAL) | ATmega328P (Arduino Uno) | RP2040 (Pico SDK) | Device |
|---|---|---|---|---|---|
| SDA | any free GPIO (GPIO matrix); Arduino-ESP32 defaults GPIO21 (ESP32), GPIO8 (ESP32-S3) | I2Cx_SDA alternate-function pin from the datasheet or CubeMX, AF open-drain | PC4 / A4 | GP4 (Pico SDK default, I2C0) | SDA, with pull-up to the bus VDD |
| SCL | any free GPIO; Arduino-ESP32 defaults GPIO22 (ESP32), GPIO9 (ESP32-S3) | I2Cx_SCL AF pin, AF open-drain | PC5 / A5 | GP5 (Pico SDK default) | SCL, with pull-up |
| VDD | 3.3 V | 3.3 V | 5 V (check the sensor; translate if it is 3.3 V) | 3.3 V | VDD |
| GND | GND | GND | GND | GND | GND |
| Optional | RESET or power-switch GPIO; interrupt to an RTC-capable GPIO for deep-sleep wake | RESET GPIO; EXTI pin for interrupt | INT0/INT1 for interrupt | any GPIO | RESET, INT |

AVR pin names follow `microcontrollers/references/avr-and-arduino.md`. ESP32 strapping pins should not carry I2C (`pcb-design/references/esp32-hardware.md` section 4).

### 6.2 SPI device

| Signal | ESP32 | STM32 | ATmega328P | RP2040 | Device |
|---|---|---|---|---|---|
| SCK | ESP32 SPI3 IO_MUX GPIO18 (SPI2: GPIO14); ESP32-S3 Arduino default GPIO12 | SPIx_SCK AF pin | PB5 / D13 | GP18 (Pico SDK default, SPI0) | SCK / SCLK |
| MOSI | ESP32 GPIO23 (SPI2: GPIO13); ESP32-S3 Arduino default GPIO11 | SPIx_MOSI | PB3 / D11 | GP19 (SPI0 TX) | SDI / DIN / MOSI |
| MISO | ESP32 GPIO19 (SPI2: GPIO12, a strapping pin); ESP32-S3 Arduino default GPIO13 | SPIx_MISO | PB4 / D12 | GP16 (SPI0 RX) | SDO / DOUT / MISO |
| CS | ESP32 GPIO5 (SPI3 CS0; SPI2: GPIO15), others any GPIO; ESP32-S3 Arduino default GPIO10; 10 kΩ pull-up | GPIO (software NSS), 10 kΩ pull-up | PB2 / D10 must stay an output in controller mode (common practice), other CS on any GPIO | GP17 (SPI0 CSn) | /CS |
| Series R | 22–33 Ω at SCK and MOSI drivers above 10 MHz (common practice) | same | rarely needed at 8 MHz | same | — |

### 6.3 1-Wire and I2S

| Signal | ESP32 | STM32 | ATmega328P | RP2040 | Device |
|---|---|---|---|---|---|
| DQ | any GPIO, open-drain, 4.7 kΩ to 3.3 V; RMT-based driver (common practice) | GPIO open-drain, or USART half-duplex method (common practice) | any digital pin, 4.7 kΩ to 5 V | any GPIO; PIO program (common practice) | DQ (DS18B20 TO-92: pin 2) |
| Strong pull-up | GPIO driving a P-MOSFET from 3.3 V to DQ | same | same | same | parasite mode only |
| I2S BCLK / WS / DOUT / DIN | any GPIO through the GPIO matrix | SPI/I2S or SAI pins | no I2S peripheral | PIO program | BCK / LRCK / DIN / DOUT |

DS18B20 TO-92 pins (flat side): 1 GND, 2 DQ, 3 VDD.

## 7. Firmware examples

### 7.1 ESP-IDF I2C master (driver/i2c_master.h)

```c
#include "driver/i2c_master.h"

static i2c_master_dev_handle_t sensor;

esp_err_t sensor_init(void)
{
    i2c_master_bus_config_t bus_cfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = GPIO_NUM_8,
        .scl_io_num = GPIO_NUM_9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = false,   /* external 2.4 kOhm fitted */
    };
    i2c_master_bus_handle_t bus;
    ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
    if (i2c_master_probe(bus, 0x48, 50) != ESP_OK) {
        return ESP_ERR_NOT_FOUND;                /* NACK, or missing pull-ups if it times out */
    }
    i2c_device_config_t dev_cfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x48,
        .scl_speed_hz = 400000,
        .scl_wait_us = 20000,                    /* longer than the target's worst stretch */
    };
    return i2c_master_bus_add_device(bus, &dev_cfg, &sensor);
}

esp_err_t sensor_read_reg(uint8_t reg, uint8_t *buf, size_t len)
{
    return i2c_master_transmit_receive(sensor, &reg, 1, buf, len, 100);
}
```

### 7.2 STM32 HAL

```c
/* HAL takes the 7-bit address shifted left by one. */
#define SENSOR_ADDR (0x48u << 1)

HAL_StatusTypeDef sensor_read(I2C_HandleTypeDef *hi2c, uint8_t reg, uint8_t *buf, uint16_t len)
{
    HAL_StatusTypeDef st = HAL_I2C_Mem_Read(hi2c, SENSOR_ADDR, reg, I2C_MEMADD_SIZE_8BIT,
                                            buf, len, 10);
    if (st != HAL_OK) {
        i2c_bus_clear();          /* section 7.5, then HAL_I2C_DeInit / HAL_I2C_Init */
    }
    return st;
}
```

### 7.3 Pico SDK

```c
#include "hardware/i2c.h"
#include "pico/stdlib.h"

void bus_init(void)
{
    i2c_init(i2c0, 400 * 1000);
    gpio_set_function(4, GPIO_FUNC_I2C);   /* SDA */
    gpio_set_function(5, GPIO_FUNC_I2C);   /* SCL */
    /* internal pull-ups are for bench tests only; fit external resistors */
}

int read_reg(uint8_t addr, uint8_t reg, uint8_t *buf, size_t len)
{
    if (i2c_write_blocking(i2c0, addr, &reg, 1, true) != 1) {   /* true: repeated START */
        return -1;
    }
    return i2c_read_blocking(i2c0, addr, buf, len, false);
}
```

### 7.4 SPI with DMA: release CS at the right time (ESP-IDF)

```c
spi_device_interface_config_t dev = {
    .clock_speed_hz = 10 * 1000 * 1000,
    .mode = 0,
    .spics_io_num = -1,             /* GPIO CS: one CS-low frame for the whole command */
    .queue_size = 1,
};
/* ... */
gpio_set_level(PIN_CS, 0);
spi_device_transmit(dev_handle, &t);   /* blocks until the last bit has been clocked */
gpio_set_level(PIN_CS, 1);
esp_rom_delay_us(1);                   /* tCSH from the device datasheet */
```

### 7.5 I2C bus clear (any MCU, open-drain GPIO)

```c
/* Pins already configured as open-drain GPIO with the external pull-ups. */
bool i2c_bus_clear(void)
{
    for (int i = 0; i < 9 && !sda_read(); i++) {
        scl_low();  delay_us(5);           /* 100 kHz or slower */
        scl_high(); delay_us(5);
        if (!scl_read()) {
            return false;                  /* SCL held low: needs reset or power cycle */
        }
    }
    if (!sda_read()) {
        return false;
    }
    scl_low();  delay_us(5);               /* STOP: SDA low while SCL low, */
    sda_low();  delay_us(5);
    scl_high(); delay_us(5);
    sda_high(); delay_us(5);               /* then SDA rises while SCL is high */
    return true;
}
```

### 7.6 1-Wire CRC-8 and reset

```c
/* CRC for X^8 + X^5 + X^4 + 1, LSB first (reflected form 0x8C). Returns 0 over a valid
 * 8-byte ROM code or 9-byte scratchpad. */
uint8_t ow_crc8(const uint8_t *data, size_t len)
{
    uint8_t crc = 0;
    while (len--) {
        uint8_t byte = *data++;
        for (int i = 0; i < 8; i++) {
            uint8_t mix = (crc ^ byte) & 0x01;
            crc >>= 1;
            if (mix) crc ^= 0x8C;
            byte >>= 1;
        }
    }
    return crc;
}

/* Standard-speed reset with AN126 values; returns true if a device answered. */
bool ow_reset(void)
{
    bool present;
    dq_low();  delay_us(480);              /* H */
    irq_off();
    dq_release(); delay_us(70);            /* I */
    present = !dq_read();
    irq_on();
    delay_us(410);                         /* J */
    return present;
}
```

### 7.7 ESP-IDF I2S standard (Philips) transmit

```c
#include "driver/i2s_std.h"

i2s_chan_handle_t tx;
i2s_chan_config_t chan_cfg = I2S_CHANNEL_DEFAULT_CONFIG(I2S_NUM_0, I2S_ROLE_MASTER);
ESP_ERROR_CHECK(i2s_new_channel(&chan_cfg, &tx, NULL));
i2s_std_config_t std_cfg = {
    .clk_cfg = I2S_STD_CLK_DEFAULT_CONFIG(48000),
    .slot_cfg = I2S_STD_PHILIPS_SLOT_DEFAULT_CONFIG(I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO),
    .gpio_cfg = { .mclk = I2S_GPIO_UNUSED, .bclk = GPIO_NUM_4, .ws = GPIO_NUM_5,
                  .dout = GPIO_NUM_6, .din = I2S_GPIO_UNUSED },
};
ESP_ERROR_CHECK(i2s_channel_init_std_mode(tx, &std_cfg));
ESP_ERROR_CHECK(i2s_channel_enable(tx));
```

The GPIO numbers in the ESP-IDF examples are example assignments (ESP-IDF has no default pins); choose free, non-strapping pins. Arduino-ESP32 and Pico SDK defaults are listed in section 6.

## 8. PCB layout rules

- Keep SPI, I2S and quad/octal memory traces short and over an unbroken ground plane; route SCK and BCLK away from analog inputs and the antenna (`pcb-design/references/stackups-and-routing.md` sections 3 and 6).
- Place SPI series resistors at the driver: SCK, MOSI and CS at the MCU, MISO at the device.
- Put I2C pull-ups once per segment, near the controller or the middle of the bus; add test pads on SDA and SCL for a scope probe.
- Route SDA and SCL together with a ground nearby; on a connector, give them adjacent ground pins (common practice).
- Do not run I2C or 1-Wire under switching regulators or next to relay drive lines (common practice).
- Place ESD protection and any series resistors at the connector for lines that leave the board, and recheck I2C rise time with the protection capacitance included (`interfaces-and-protocols/references/wiring-connectors-and-protection.md`).
- Give the strong pull-up MOSFET of a parasite-powered 1-Wire bus a short path from the rail to DQ.
- Leave footprints for MCLK series resistors and for a ground guard between I2S clocks and PDM microphone lines (common practice).

## 9. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| I2C scan finds nothing; ESP-IDF probe returns a timeout | No pull-ups, wrong pins, device unpowered | Measure SDA and SCL idle at VDD; fit external pull-ups |
| I2C works at 100 kHz, fails at 400 kHz | Rise time too slow | Measure tr; run `i2c_pullup.py --rp` with the measured Cb; split the bus |
| I2C low level about 0.6–0.8 V | Too many parallel pull-ups, or a static-offset buffer on the segment | Count pull-ups; check buffer datasheets (3.7) |
| Bus hangs after an MCU reset | Target holding SDA | Bus clear (7.5) at boot |
| Bus hangs with SCL low | Target holding SCL (crashed MCU target) | Reset the target; add a reset line |
| Random corrupted bytes from an MCU target on a Raspberry Pi | BSC0/BSC1 stretching limitation | i2c-gpio overlay, BCM2711 i2c3–i2c6, or Pi 5 |
| Two identical sensors, one reads | Same address | Address pin, second controller or TCA9548A |
| SPI reads all 0xFF | Device not selected, MISO not connected, wrong mode | Scope CS, SCK and MISO together |
| SPI data shifted by one bit | Wrong CPHA, or SCK ringing double-clocks the device | Fix mode; add series resistor at SCK |
| SPI fails only when the SD card is fitted | Card does not release MISO, or SD initialised after other devices | Separate bus or gate MISO; initialise the card first |
| DS18B20 reads 85.0 °C | Conversion not run or read too early; parasite power without strong pull-up | Wait for tCONV; add strong pull-up |
| 1-Wire CRC errors with several sensors | Star wiring, long stubs, weak pull-up, interrupts in slots | Linear Cat5e run; DS2482 with active pull-up; interrupts off per bit |
| I2S audio noisy or channels swapped | Format mismatch (I2S versus left-justified), WS polarity, BCLK ratio | Set the same format both sides; check BCLK = fs × bits × slots |
| PDM microphones silent or both on one channel | L/R pins strapped the same, clock outside the microphone's range | Strap one low, one high; check clock range |

## Corrections to common advice

- "Use 4.7 kΩ pull-ups on every I2C bus." At 400 kHz and 200 pF the legal range is 967 Ω–1.77 kΩ at 3.3 V (TI SLVA689), so 4.7 kΩ is too slow there; size from Cb.
- "Stronger pull-ups are always safer." Below Rp(min) the 3 mA drivers can no longer pull below 0.4 V (UM10204 values via SLVA689); stacking breakout boards gets there quickly.
- "Fast-mode works with resistor pull-ups up to 400 pF." UM10204 section 5.1 limits resistor pull-ups to 200 pF in Fast-mode; above that it asks for a current source or switched resistor, and the formula shows no resistor fits at 400 pF and 3.3 V.
- "I2C clock stretching times out after 35 ms." That is the SMBus rule; I2C sets no limit (UM10204 section 4.2.2; TI SBAA565).
- "Nine clocks fix any hung I2C bus." They release a stuck SDA only; a target holding SCL needs a hardware reset or power cycle (UM10204 section 3.1.16).
- "The Raspberry Pi cannot do clock stretching." Its older BSC0/BSC1 controllers handle it only in limited cases; the BCM2711 extra controllers and the Pi 5 RP1 controller handle it (Raspberry Pi engineers, raspberrypi/linux issue 4884).
- "The ESP32 internal pull-ups are enough for I2C." ESP-IDF calls them too weak at high frequency and recommends external 2–5 kΩ.
- "A TXB0108 or TXS0108E board is a universal I2C level shifter." TXB parts cannot drive open-drain lines with pull-ups (`digital-interfaces.md` section 14); TXS parts work only with short, lightly loaded lines (TI SCEA044).
- "I2S needs a master clock." The I2S specification has only SCK, WS and SD (UM11732); some DACs, such as the PCM5102A, build their system clock from BCK.
- "WS high is the left channel." In I2S, WS low is the left channel (UM11732); left-justified parts may use the opposite polarity.
- "The DS18B20 Recall E2 command is E2h." It is B8h; the name refers to the EEPROM (DS18B20 datasheet).
- "A 4.7 kΩ pull-up drives any 1-Wire network." A resistor pull-up reaches about 200 m of total cable weight on a linear Cat5e run; beyond that, or with stars, use an active pull-up master (ADI AN148).

## Sources

- https://www.nxp.com/docs/en/user-guide/UM10204.pdf
- https://www.ti.com/lit/an/slva689/slva689.pdf
- https://www.ti.com/lit/pdf/sbaa565
- https://www.ti.com/lit/an/slva704/slva704.pdf
- https://www.nxp.com/docs/en/data-sheet/PCA9615.pdf
- https://www.nxp.com/docs/en/data-sheet/P82B715.pdf
- https://www.ti.com/lit/ds/symlink/pca9306.pdf
- https://www.ti.com/lit/an/slva675/slva675.pdf
- https://www.ti.com/lit/an/scea044/scea044.pdf
- https://www.ti.com/lit/ds/symlink/iso1540.pdf
- https://www.mipi.org/specifications/i3c-sensor-specification
- http://smbus.org/specs/
- https://docs.kernel.org/i2c/smbus-protocol.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/i2c.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/sdspi_share.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html
- https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/esp32/pins_arduino.h
- https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/esp32s3/pins_arduino.h
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/boards/include/boards/pico.h
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/flash_psram_config.html
- https://github.com/raspberrypi/linux/issues/4884
- https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html
- https://www.analog.com/en/resources/technical-articles/1wire-communication-through-software.html
- https://www.analog.com/en/resources/technical-articles/guidelines-for-reliable-long-line-1wire-networks.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/ds2482-100.pdf
- https://www.nxp.com/docs/en/user-manual/UM11732.pdf
- https://www.ti.com/lit/ds/symlink/pcm5102a.pdf
- https://www.ti.com/lit/ds/symlink/tlv320adc5140.pdf
