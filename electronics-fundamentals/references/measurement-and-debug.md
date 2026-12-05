# Measurement and debug

Use this file when bringing up a new board, measuring it, or chasing a hardware fault: how to use bench instruments without fooling yourself, a power-on procedure, common faults and how to find them, low-power current measurement, and bench EMC checks. Elsewhere: the firmware-level test plan (outputs, inputs, power-fail, OTA, soak) in `embedded-firmware/references/testing-and-release.md` section 7; programmers, debug probes and flashing tools in `embedded-firmware/references/flashing-and-debugging.md`; schematic and layout review before ordering in `pcb-design/references/design-review-checklist.md`; ESP32-S3 strapping and brown-out details in `pcb-design/references/esp32-hardware.md`; bus electrical rules in `electronics-fundamentals/references/digital-interfaces.md`; mains insulation in `pcb-design/references/protection-and-mains-safety.md`.

## Quick rules

- Never power a new board for the first time without a current limit. Set it just above the expected idle current.
- Measure resistance between every rail and ground before first power, and compare with the expected value and with a second board.
- Bring up one rail, one block, one peripheral at a time, and write every measured value in the log.
- Move the multimeter's red lead back to the V jack after every current measurement.
- Multimeters drop voltage when measuring current (burden voltage). For sleep currents use a uCurrent-class amplifier or a Power Profiler Kit-class tool, never the meter's µA range in series with a device that wakes into a radio burst.
- Probe ripple and fast edges with the probe's ground spring at the capacitor, not with the 15 cm ground clip. Set 20 MHz bandwidth limit for ripple.
- The scope ground clip is earthed. Never clip it to a mains-referenced or non-isolated node; use a rated differential probe.
- Use 10× probes by default; switch to 1× (or 50 Ω coax) only for millivolt-level ripple.
- Decode buses with a logic analyzer (sigrok/PulseView) before guessing at firmware: one capture settles most I2C, SPI and UART arguments.
- Sample digital signals at 4 to 10 times their fastest bit rate (common practice).
- If a part runs hot, find out why before replacing it. A thermal camera or the current-limited "inject and feel" method finds shorts quickly.
- On QFN and fine-pitch parts, inspect under magnification from the side before power; suspect bridges and opens first.
- For "works on the bench, fails in the field", check supply droop, brown-out resets and ground return paths before blaming firmware.
- Keep one known-good board as a reference; compare measurements between boards rather than against memory.

## 1. Bench instruments

### 1.1 Multimeter

| Mode | Use | Pitfalls (common practice) |
|---|---|---|
| DC/AC voltage | Rails, logic levels, dividers | Input impedance (typically 10 MΩ) loads megohm dividers and high-impedance nodes; average-responding meters misread non-sinusoidal AC (use true RMS) |
| Resistance | Rail-to-ground checks, resistor values | Only on unpowered circuits; parallel paths and charging capacitors make in-circuit readings drift; reverse the leads to spot semiconductor junctions |
| Continuity | Opens, bridges | Beeper threshold varies (often tens of ohms), so a 10 Ω rail impedance can beep like a short |
| Diode test | ESD diodes, body diodes, LEDs, rail clamps | Expect 0.3 to 0.7 V for silicon junctions; a reading near 0 V across an IC supply pin pair means a short |
| Current | Supply current, LED current | Burden voltage (below); leads left in the A or mA jack short the next voltage measurement and blow the fuse or the circuit |
| Capacitance | Loose capacitors | Discharge first; in-circuit readings are unreliable |

Use a meter rated for the measurement category of the circuit (CAT II or III for mains work) with intact high-energy fuses (common practice).

### 1.2 Current measurement and burden voltage

A meter measures current through an internal shunt, so it inserts a voltage drop: burden voltage = shunt plus fuse plus lead resistance × current. The drop is lost from the device's supply and changes with range. Read the burden specification (mV per mA or per µA) in the meter's manual.

Example (computed, assumed meter): a µA range with a 1 kΩ total shunt path. A sleeping device at 50 µA sees 50 mV of drop, harmless. When it wakes and draws 100 mA, the meter tries to drop 100 V: the device browns out and resets, the meter autoranges (if it can), and the trace looks like a firmware bug. The uCurrent, by comparison, specifies 10 µV per µA (or nA) on its low ranges and 20 µV/mA on the mA range.

Rules:

- Measure sleep current with the radio and peripherals in their real state, and with a tool whose burden stays low across the whole range (section 4).
- For steady loads over about 100 mA, a low-value shunt (10 to 100 mΩ) in the ground or supply line and a meter on millivolts gives better results than the meter's A range (common practice).
- Clamp meters (DC Hall-type) measure current without breaking the circuit; resolution is usually tens of milliamps (common practice).

### 1.3 Lab supply with current limit

- Set the voltage with the output off, then set the current limit to just above the expected draw (for a new board, idle current plus 20 to 50 %, common practice). If the supply enters constant-current mode (CC indicator), something is wrong; stop and investigate.
- Turn the output on with the board connected, rather than connecting a live, charged output to the board: the supply's output capacitor discharges into the DUT without limit (common practice).
- Use OVP (over-voltage protection) when testing parts with low absolute-maximum ratings.
- Leads add resistance: at 2 A, 1 m of thin lead can drop 100 mV or more. Measure the voltage at the board, or use remote sense (common practice).
- A supply cannot sink current. A motor braking or a battery charger pushing back raises the output; see `electronics-fundamentals/references/motors-and-actuators.md` section 11.

### 1.4 Oscilloscope probing

| Topic | Rule |
|---|---|
| 10× passive probe | Default: about 10 MΩ and 10 to 15 pF at the tip (common practice). Compensate it on the scope's calibrator square wave before use |
| 1× probe | Higher capacitance and bandwidth of only a few MHz (common practice); use for millivolt signals only |
| Bandwidth | Rise time shown ≈ 0.35 / bandwidth (common practice). A 100 MHz scope shows about 3.5 ns at best; choose scope and probe bandwidth 3 to 5 times the signal's highest frequency of interest (common practice) |
| Ground lead | About 1 nH per mm of wire (common practice). A 15 cm clip lead (about 150 nH) with 15 pF probe capacitance resonates near 106 MHz (computed): ringing on every fast edge that is not on the board |
| Ground spring | Fit the short spring or tip-and-barrel adapter for edges and ripple; place the spring on the ground pad right next to the measured point |
| Sample rate | At least 2.5 times the bandwidth for single-shot captures; turn on peak-detect to catch narrow glitches (common practice) |

Measuring ripple correctly (ADI AN-1144):

- Long ground leads add loop inductance and show switching spikes that are measurement artifacts.
- Measure across the output capacitor, not elsewhere on the rail.
- Use tip-and-barrel or a short grounded wire coil; the best method is 50 Ω coax terminated at the scope's 50 Ω input with a DC-blocking capacitor, soldered to the capacitor with very short leads.
- Limit bandwidth to 20 MHz to see ripple alone; use full bandwidth separately to see switching spikes.
- Avoid 10× probes for millivolt ripple: they push the signal toward the scope's noise floor.
- AN-1144's ADP2114 example: 3.76 mV predicted, 3.9 mV measured with a proper setup.

Differential and mains measurements:

- Every channel's ground clip connects to the scope chassis and to mains earth. Clipping it to a node that is not at earth potential creates a short through the earth wire: on a mains-referenced circuit (non-isolated power supply primary, triac circuit, capacitive dropper) that destroys the probe, the circuit and possibly the person (common practice).
- Measure non-earth-referenced nodes with a high-voltage differential probe rated for the voltage and category, or with an isolated-channel scope (common practice).
- Do not "float" the scope by defeating its earth connection (common practice). An isolation transformer for the DUT makes the circuit floating, not safe: it removes RCD protection and still allows a lethal shock across the circuit.
- For low-voltage differential signals (shunt voltages, RS-485 A/B), use two channels and the math A − B function, with both probes matched and compensated; common-mode rejection is poor, so prefer a differential probe for small signals on large common mode (common practice).

### 1.5 Logic analyzer (sigrok / PulseView)

- PulseView with libsigrok supports low-cost FX2-based analyzers through the open fx2lafw firmware (8 or 16 channels; commonly up to 24 MS/s, common practice). Several of these boards have no input buffer or ESD protection: keep inputs within 0 to 3.3 V or 5 V as the board allows and share ground with the DUT.
- sigrok ships 131 protocol decoders, including i2c, spi, uart, can, i2s, onewire_link and onewire_network, usb_signalling, ws281x, sdcard_spi, modbus (stacked on uart) and dmx512. Stack decoders: for example, sdcard_spi runs on the output of spi.
- Sample at 4 to 10 times the fastest bit rate: 400 kHz I2C at 2 to 4 MS/s; 115200 baud UART at 1 MS/s or more; WS2812 at 800 kbit/s at 8 MS/s or more (common practice).
- What to look for:

| Bus | Check |
|---|---|
| I2C | Address byte and ACK/NACK; SDA held low after a transfer (stuck bus); clock stretching longer than the master tolerates |
| SPI | Correct mode (data stable at the sampling edge); CS framing; MISO driven by the right device only; bit order |
| UART | Baud rate (measure one bit width); idle level; framing errors; inverted signal (RS-232 levels before the transceiver) |
| 1-Wire | Reset and presence pulse; strong pull-up timing during conversion |

- Use a spare GPIO toggled by firmware as a marker channel to correlate code with signals.
- A logic analyzer shows thresholds, not voltages. When a decode looks marginal, look at the same signal with the scope (rise times, levels, ringing).

### 1.6 Other tools

- USB power meters (inline USB-A or USB-C dongles) show bus voltage and current and often the USB-PD contract; useful for quick checks of USB-powered products, not for sleep current (common practice).
- Thermal camera: shows hot regulators, shorted capacitors and overloaded traces within seconds of power-on. Low-cost phone-attached cameras are enough for fault finding (common practice). Shiny metal reads cold; put a dot of matte tape or ink on the part for a true reading.
- Finger test: on low-voltage circuits only, a fingertip finds a hot part, but parts above about 60 °C burn (common practice). Freeze spray or isopropyl alcohol shows the first spot to warm or dry.

## 2. Bring-up procedure for a new board

### 2.1 Before power

1. Visual inspection under magnification: part orientation (pin-1 marks, diode and electrolytic polarity), solder bridges on QFN and fine-pitch parts, tombstoned passives, missing parts, correct values on the BOM-critical parts (regulator feedback resistors, crystal load capacitors).
2. Compare a few placed parts with the CPL rotation (JLCPCB rotation offsets: `pcb-design/references/jlcpcb-dfm-assembly.md` section 13).
3. Resistance from each rail to ground with the meter, both lead polarities. Expect from hundreds of ohms to megohms depending on loads; a few ohms or less means a short or a large load (common practice). Record the values for later boards.
4. Rail to rail: check no rail is shorted to a higher rail (3.3 V to 5 V, logic to the motor supply).
5. Diode test across connector pins to ground to confirm ESD diodes are present and not shorted.

### 2.2 First power

1. Set the supply to the lowest input voltage the board is specified for, current limit at the expected idle current plus margin (for an ESP32-S3 board without loads, start at 100 to 200 mA, common practice).
2. Connect, then switch on, watching the current. If it hits the limit, switch off and find the short (section 3.1).
3. Measure each rail at its regulator output and at the farthest load. Check ripple with the scope (section 1.4).
4. Raise the input to nominal, then maximum; watch regulator temperatures with the thermal camera.
5. Check power sequencing and reset: scope the rails and the reset/enable line at power-on. Reset must release after the rails are stable.

### 2.3 Program and test blocks

1. Connect the programmer or USB. Read the chip ID before writing anything.
2. Flash a minimal firmware: blink an LED and print a banner on the serial port. This proves clock, reset, boot mode and the programming path.
3. Bring up one peripheral at a time: I2C scan, then each device; SPI device ID reads; each output; each input; analog channels against a meter.
4. Connect field supplies and loads last, with their own current limits.
5. Continue with the firmware test plan in `embedded-firmware/references/testing-and-release.md` section 7.

### 2.4 Measurement log template

Copy into the project and fill one row per measurement; record values, not ticks.

| # | Board / serial | Test point | Condition | Expected | Measured | Instrument | Pass | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | P1-003 | VIN to GND (unpowered) | Meter, ohms | > 1 kΩ | 18 kΩ | DMM | Y | Same as P1-002 |
| 2 | P1-003 | Input current | 12 V, idle, no firmware | 20 to 40 mA | 31 mA | Supply display | Y | |
| 3 | P1-003 | 3V3 rail | 12 V input | 3.30 V ±3 % | 3.28 V | DMM | Y | |
| 4 | P1-003 | 3V3 ripple | 20 MHz BW, spring ground | < 30 mV p-p | 12 mV | Scope | Y | |
| 5 | P1-003 | Reset release | Power-on | after 3V3 stable | 2.1 ms after | Scope | Y | |

## 3. Common faults and how to find them

### 3.1 Shorts

- Rail shorted to ground: set the supply to a low voltage (0.5 to 1 V, so no junction turns on) with the current limit at 0.5 to 1 A, inject into the rail and find the part that warms with the thermal camera, freeze spray or a finger (common practice).
- Milliohm tracing: with current flowing, measure millivolt drops along the rail with a sensitive meter; the voltage keeps falling toward the short (common practice).
- Usual culprits: a capacitor with a cracked body or wrong voltage rating, a reversed tantalum capacitor, a solder bridge under a QFN or connector, a reversed or wrongly rotated IC, a via drilled through two planes (fabrication fault).
- Lift one leg of suspect capacitors (or remove series ferrites/zero-ohm links) to split the rail into sections.

### 3.2 Reversed and misrotated parts

- Check diodes, LEDs, electrolytic and tantalum capacitors, and every IC's pin 1 against the assembly drawing.
- A footprint rotated in the CPL file usually shows as a whole part turned by 90° or 180°: compare with the silkscreen and the 3D view (`pcb-design/references/jlcpcb-dfm-assembly.md` section 13).
- SOT-23 transistors and regulators come in several pinouts under the same package name; compare the datasheet pinout with the symbol (common practice).

### 3.3 Solder bridges, opens and cold joints

- QFN and DFN: bridges sit at the pad edge; opens hide under the part. Check side fillets with magnification; reflow with flux and hot air if in doubt (common practice).
- Cold joints look dull or grainy and fail intermittently; press or flex the board while watching the symptom to locate them (common practice).
- Connectors and through-hole parts hand-soldered after assembly are the most common source of opens.

### 3.4 Oscillator not starting

- ST AN2867: load capacitance CL = (CL1 × CL2) / (CL1 + CL2) + Cs. With CL 15 pF and Cs 5 pF, fit 20 pF each. Wrong capacitors, too much ESR or too little gain margin (keep gm / gmcrit above 5) stop the oscillator or let it start only on the bench.
- Do not judge a crystal with a standard probe on its pins: AN2867 asks for about 0.1 pF probe capacitance for 32 kHz crystals; a 10 pF probe can stop or shift it. Instead, output the clock on a pin (MCO on STM32) or check that firmware sees the oscillator ready flag.
- Check the crystal's mode (fundamental, not third overtone) and that firmware selects the right clock source.

### 3.5 Brown-out resets

- Symptoms: resets when Wi-Fi transmits, a relay closes or a motor starts; ESP32 boards print a brown-out message on the serial port (see `pcb-design/references/esp32-hardware.md` section 2.3).
- Trigger the scope on the 3.3 V rail falling (single shot, threshold about 100 mV below nominal) and look at what switched just before.
- Fixes: more bulk capacitance at the module, a stronger regulator, shorter or thicker supply leads, separate supply paths for loads, soft-start of loads. Do not just lower the brown-out threshold.

### 3.6 I2C stuck low and other bus faults

- SDA low with no transfer in progress: a slave holds it after an interrupted transfer. Firmware recovery (nine clocks then STOP): `embedded-firmware/references/io-patterns.md` section 7.
- SCL low: a slave stretches forever or a pin is shorted; disconnect devices one by one.
- Address NACK: wrong address (7-bit vs 8-bit notation), missing pull-ups, device unpowered or held in reset, wrong voltage levels. Run an I2C scan and capture it on the logic analyzer.
- Slow edges: measure rise time on the scope and size pull-ups per `electronics-fundamentals/references/digital-interfaces.md` section 3.

### 3.7 USB not enumerating

- Check D+ and D− are not swapped (common mistake on custom footprints) and that only one 1.5 kΩ D+ pull-up exists.
- Full speed needs ±0.25 % clock accuracy (USB in a NutShell): use a crystal or an MCU with USB clock recovery, not a free-running RC oscillator.
- USB-C: confirm the separate 5.1 kΩ CC resistors; without them a C-to-C cable gives no VBUS (`pcb-design/references/esp32-hardware.md` section 6).
- Try a known-good cable (many are charge-only) and a USB 2.0 port or hub. Use `dmesg` (Linux), System Information (macOS) or Device Manager (Windows) to see whether the host saw an attach at all.
- If the host sees nothing, the problem is electrical (pull-up, VBUS, D+/D−); if it sees a failed descriptor read, look at the clock, firmware or signal integrity.

### 3.8 MCU will not enter the bootloader

| MCU | Bootloader entry | Typical faults |
|---|---|---|
| ESP32 | GPIO0 low at reset (GPIO2 low or floating); esptool pulses EN and GPIO0 through DTR/RTS and a two-transistor circuit; boot message `boot:0xNN (DOWNLOAD_BOOT ...)` confirms | Missing 1 to 10 µF capacitor on EN (unreliable auto-reset, especially on Windows); a peripheral pulling GPIO0 or GPIO2 the wrong way; GPIO12 pulled high on a 3.3 V flash module; on Linux, `stty -hupcl` if RTS holds the chip in reset |
| ESP32-S3 | GPIO0 low at reset, GPIO46 not high; native USB-Serial-JTAG also works | See `pcb-design/references/esp32-hardware.md` sections 4 and 6.3 |
| STM32 | Classic pattern (STM32F1, AN2586): BOOT0 high with BOOT1 low selects system memory, BOOT0 low boots main flash, both high boot SRAM; the pins are resampled on leaving Standby. Newer families (for example STM32G0) share BOOT0 with a GPIO, let an option bit decide whether the pin is used, and force system memory when the first flash word is empty. The bootloader's interfaces vary by part (AN2606 lists USART, CAN, USB, I2C, I3C, SPI and FDCAN across the range; STM32F103 offers USART1, STM32G031 USART and I2C); see AN2606 for the family's pattern and pins | BOOT0 floating; option bytes disabling the BOOT0 pin; wrong USART pins; SWD locked by read protection |
| AVR (Arduino) | Serial bootloader runs for a short time after reset; the USB-serial chip's DTR pulses reset through a 100 nF capacitor (common practice) | Missing bootloader on a fresh chip (burn it with an ISP programmer); wrong fuse clock settings; DTR capacitor missing |

Detailed flashing procedures: `embedded-firmware/references/flashing-and-debugging.md`.

## 4. Power measurement for low-power devices

| Tool | Range and speed | Use |
|---|---|---|
| Multimeter µA range | Steady currents only; high burden | Long, steady sleep currents after the device has settled |
| uCurrent Gold class | Ranges to 1250 nA, µA, mA at 1 mV per unit; burden 10 µV per nA/µA, 20 µV/mA; above 300 kHz bandwidth; ±0.05 to 0.1 % | Into a scope or meter; one range at a time, so radio bursts saturate the low ranges |
| Nordic PPK2 class | 200 nA to 1 A, 100 kS/s, resolution 100 nA to 1 mA; source or ampere-meter mode at 0.8 to 5 V; 8 digital inputs | Profiling sleep plus radio bursts in one capture, with code markers on the digital inputs |
| Shunt plus scope | Depends on shunt and scope noise | Fast transients at milliamps and above |

Procedure:

1. Power the device from the measurement tool, not from USB with a debugger attached: debug probes and USB-serial chips back-power the target through I/O pins and add current (common practice).
2. Disconnect or account for LEDs, regulators' quiescent current, pull-ups held low and sensor modules with their own regulators.
3. Capture a full duty cycle (sleep, wake, sensor read, radio transmit, sleep) and compute the average: I_avg = charge per cycle / cycle time. Example (computed): 5 µA sleep for 59.5 s plus 80 mA for 0.5 s gives (5 µA × 59.5 + 80 mA × 0.5) / 60 = 0.67 mA; the radio burst dominates.
4. Battery life = usable capacity / I_avg, derated for self-discharge and temperature (see `electronics-fundamentals/references/power-and-batteries.md`).
5. Toggle a GPIO at each phase so the digital inputs (PPK2) or a second scope channel mark which code runs when.

Hunt for leakage by removing parts one at a time (or cutting jumpers) while watching the sleep current; a floating CMOS input alone can draw tens to hundreds of µA (common practice).

## 5. EMC pre-compliance at the bench

Bench checks do not replace an accredited test, but they find the worst emitters before the lab does (common practice throughout this section).

- Near-field probes: H-field loop probes pick up magnetic fields from current loops (switching regulators, clock lines, motor drivers); E-field stub probes pick up voltage nodes (switch nodes, heatsinks). Connect to a spectrum analyzer, or to a scope with FFT and a 50 Ω input.
- Scan with the board in its worst-case operating mode (radio on, motors running, display at full brightness). Note the frequencies and the spots where they peak: usually switch nodes, crystals, unterminated fast edges and cables.
- Cables radiate most: clamp an RF current probe or loop probe around each cable and compare common-mode current before and after a fix (ferrite, filter, better return path).
- Compare, do not measure absolute levels: keep probe distance and position fixed and record before/after spectra.
- Conducted emissions on the power input need a LISN (line impedance stabilization network) and a spectrum analyzer.
- Immunity: an ESD gun is the real tool; a piezo lighter spark near (not on) connectors is a crude check that only reveals gross problems. Check the product resets cleanly and outputs stay safe (`pcb-design/references/protection-and-mains-safety.md` section 3).
- Typical fixes: shrink switching loops, add a series resistor (22 to 47 Ω) at fast clock drivers, slow edge rates where the MCU allows, give every signal a continuous return plane, filter cables at the connector, spread-spectrum clocking where offered. Layout rules: `pcb-design/references/stackups-and-routing.md` section 10.

## 6. Debugging decision table

| Symptom | First checks | Likely causes |
|---|---|---|
| Supply hits current limit at power-on | Rail resistance; thermal camera with low-voltage injection | Solder bridge, reversed part, shorted or wrong-voltage capacitor |
| Rail present but low | Load current, regulator temperature, feedback resistors | Overload, wrong feedback values, LDO dropout, undersized input source |
| Rail oscillates or rings | Ripple with spring ground at 20 MHz and full bandwidth | Wrong output capacitor type or ESR for the regulator, layout loop, probe artifact |
| Board resets under load | Single-shot trigger on rail droop; brown-out message | Bulk capacitance, supply leads, shared ground with load return |
| MCU dead, no current change | Reset line level, clock, boot pins | Reset held low, oscillator not running, wrong boot strap, missing decoupling |
| Cannot flash | Programmer reads ID? Boot pins at reset; EN capacitor | Auto-reset circuit, strapping pin pulled by a peripheral, read protection |
| I2C device not found | Scan plus logic analyzer capture; pull-ups present | Address notation, missing or excess pull-ups, device unpowered, SDA stuck low |
| SPI reads 0xFF or 0x00 | Scope CS, SCK, MOSI, MISO; mode | Wrong mode, CS not asserted, MISO contention, device in reset |
| UART garbage | Measure bit width; check idle level | Baud error, wrong voltage level or inversion, TX/RX crossed |
| USB not enumerating | Host log; D+ pull-up; VBUS; CC resistors | Swapped D+/D−, clock accuracy, charge-only cable, missing CC resistors |
| Intermittent fault | Flex, tap and heat the board; freeze spray | Cold joint, cracked capacitor, marginal timing or level |
| Works on bench, fails in enclosure | Run with enclosure and real cables; thermal | Temperature, EMI from loads, antenna detuning, ESD |
| Sleep current too high | PPK2 capture; remove parts one by one | Back-powering via debug pins, floating inputs, regulator quiescent current, LEDs |
| Radio emissions too high | Near-field scan; cable current | Switching loops, clock harmonics, unfiltered cables |

## Sources

- https://www.analog.com/en/resources/app-notes/an-1144.html
- https://www.eevblog.com/projects/ucurrent/
- https://www.nordicsemi.com/Products/Development-hardware/Power-Profiler-Kit-2
- https://sigrok.org/wiki/Protocol_decoders
- https://sigrok.org/wiki/Fx2lafw
- https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html
- https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an2586-getting-started-with-stm32f10xxx-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- https://www.st.com/resource/en/datasheet/stm32g031c6.pdf
- https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf
- https://www.beyondlogic.org/usbnutshell/usb2.shtml
