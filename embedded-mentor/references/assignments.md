# Assignments

Use this file to set an assignment, reveal it one step at a time, give hints in three levels and check the learner's evidence against measurable exit criteria. Assignments A01–A34 run from L0 to L3 and map to the modules in `embedded-mentor/references/curriculum.md`. Elsewhere: how to review the learner's code, schematic or board in `embedded-mentor/references/review-rubric.md`; instruments and bring-up in `electronics-fundamentals/references/measurement-and-debug.md`; the build, flash and monitor loop in `embedded-firmware/references/dev-loop.md`; bus capture tools in `embedded-firmware/references/bus-tools.md`.

## Quick rules

- Show the goal, the parts and the first step. Reveal the next step only after the learner answers or attempts the current one.
- Steps are questions. The learner predicts, builds or measures, then compares with the prediction.
- Exit criteria are evidence the learner shows: a pasted serial log, a measurement with instrument and settings, test output, a tool report, a screenshot or photo. "It works" is not evidence.
- Firmware evidence uses the serial markers `[READY]`, `[PASS]`, `[FAIL]` and `[ERROR]` at the start of a line (section 1.1).
- Hints come in three levels: H1 names the concept and the reference to read; H2 points at the exact place (register, line, formula, table); H3 gives a partial solution with blanks. Give the next level only after a real attempt.
- Answer keys are for Claude. Do not paste them to the learner; use them to check answers and to choose hints.
- Substitute parts freely (section 1.3) but keep the exit criteria equivalent.
- Safety notes in an assignment are not optional. Check them before the learner powers anything.
- When the learner lacks an instrument, offer the alternative evidence listed, and say what it cannot show.
- After the exit criteria are met, offer the extension or the next module; record the result in `LEARNING.md` only if the learner keeps one.

## 1. Conventions

### 1.1 Serial markers

```text
[READY] a07-debounce 0.1.0 board=uno-r3
[PASS] debounce 50/50
[FAIL] debounce 47/50 expected=50
[ERROR] E_I2C_NACK no device at 0x76
```

- `[READY] <fw> <version>` once, at the end of setup: firmware name, then version; extra `key=value` fields (board, reset cause) may follow.
- `[PASS] <test>` and `[FAIL] <test> <reason>` once per check, with the measured value and units (`rise_ns=410`, `err_pct=1.8`).
- `[ERROR] <code> <text>` when a fault stopped the check (missing device, timeout, unknown command).
- Other debug prints carry no marker, so a script or Claude can count markers in the pasted log.
- This is the same shape the plugin's hardware-in-the-loop fixtures parse (`embedded-firmware/examples/hil/conftest.py`; `embedded-firmware/references/testing-hil-ci.md` and `dev-loop.md`), so a learner's lab firmware can later run under those tests unchanged.

### 1.2 Evidence

| Kind | What to ask for |
|---|---|
| Serial log | The complete pasted text from `[READY]` to the last result, not a summary |
| Meter reading | Value, unit, range or mode, and where the probes were |
| Scope or analyser | Screenshot with time base, channels, sample rate and the cursor or measurement values visible |
| Test run | The full output of the test binary or `pio test` |
| Tool report | ERC / DRC report file or JSON, with the command or GUI settings used |
| Photo | Breadboard or board with wiring visible, for any circuit with a supply above USB 5 V, a motor or a coil |

### 1.3 Standard kit and substitutions

| Item | Default | Substitutes |
|---|---|---|
| 5 V board | Arduino Uno R3 or Nano (ATmega328P, 16 MHz) | Uno R4 (different chip: re-check every pin limit) |
| 3.3 V Wi-Fi board | ESP32-S3-DevKitC-1 | Other ESP32-S3 boards (check LED and strapping pins) |
| 3.3 V cheap board | Raspberry Pi Pico | Pico W (LED on the wireless chip) |
| STM32 board | Nucleo-64 (ST-LINK on board) | Black Pill STM32F411 with an ST-LINK clone |
| Meter | Any auto-ranging multimeter | — |
| Logic analyser | 8-channel FX2-based, with sigrok / PulseView | The board itself logging `micros()` (shows timing, not voltage) |
| Scope | Any 2-channel scope | None for A12 and A28: use simulation (`circuit-simulation`) and state what was not measured |
| Supply | Bench supply with current limit | USB 5 V through an inline USB power meter, for 5 V labs only: it has no adjustable limit, so check the circuit before plugging in |
| Sensor | BME280 or BMP280 module, six-pin type with CSB and SDO | Any I2C or SPI sensor with an ID register |

## 2. L0 assignments

### A01. Meter first (L0, E1)

- **Goal:** use a multimeter correctly and know how far to trust its readings.
- **Parts:** multimeter; five resistors from 100 Ω to 100 kΩ; an AA cell or the dev board's 5V and GND pins.
- **Steps:** (1) Which mode and jack does each measurement need, and where does the red lead go afterwards? (2) What are each resistor's nominal value and tolerance from its bands or marking? (3) Measure each resistor out of circuit: inside nominal ± tolerance? (4) Predict, then measure, the cell or 5V pin. (5) What accuracy does the meter's manual give for that range, and what uncertainty does it put on your reading?
- **Exit criteria:** a table with nominal, tolerance, measured and inside-band for five resistors, plus the voltage reading with its range and the manual's accuracy.
- **Hints:** H1 resistance only on unpowered parts; voltage across, current in series (`measurement-and-debug.md` section 1.1). H2 a 5 % 10 kΩ resistor may read 9.5–10.5 kΩ; meter accuracy is usually written as ±(percent of reading + digits) (common practice). H3 fill: 4.7 kΩ, 1 % → ___ to ___ kΩ.
- **Extension:** hold a 1 MΩ resistor's leads with your fingers while measuring. Why does it read low?

### A02. LED resistor from a pin (L0, E1, F1)

- **Goal:** compute, build and verify the current through an LED driven by a GPIO.
- **Parts:** dev board, LED, resistor assortment, breadboard, meter.
- **Steps:** (1) At what voltage does your pin drive high (5 V on an Uno, 3.3 V on ESP32-S3, Pico, STM32)? (2) Measure the LED's forward voltage near the planned current (meter diode mode is rough; 1 kΩ from the supply is better). (3) Choose a current: on an Uno stay at or below the datasheet test current (`avr-and-arduino.md`); on 3.3 V boards 2–5 mA is plenty for an indicator (common practice). Compute R = (V_pin − V_F) / I and pick a standard value. (4) Predict the current with that value, then measure it in series. (5) Explain any difference between measured and predicted current (resistor tolerance, V_F at the real current, the pin's output resistance).
- **Exit criteria:** calculation shown; measured current within ±10 % of the prediction.
- **Safety:** never connect an LED to a pin without a series resistor.
- **Hints:** H1 Ohm's law applies to the resistor alone (E1). H2 the resistor sees V_pin − V_F, not V_pin. H3 worked: 5 V, 2.0 V red LED, 10 mA → (5 − 2.0) / 0.010 = 300 Ω; 330 Ω gives 9.1 mA (`microcontrollers/references/avr-and-arduino.md`).
- **Extension:** measure VOH at the pin with and without the LED and compute the pin's output resistance.

### A03. Divider and meter loading (L0, E2)

- **Goal:** see the meter change the circuit it measures.
- **Parts:** two 10 kΩ and two 1 MΩ resistors, the board's 5 V or 3.3 V, meter.
- **Steps:** (1) Predict Vout of two 10 kΩ from 5 V; measure. (2) Repeat with two 1 MΩ. What changed? (3) Find the meter's input resistance in its manual (often 10 MΩ, common practice); treat it as a resistor across the bottom one and recompute. (4) Which divider would you feed to an ADC, and why?
- **Exit criteria:** table of ideal prediction, loaded prediction and measurement for both dividers; loaded prediction within 5 % of the measurement.
- **Hints:** H1 the meter is a resistor too. H2 replace R_bottom by R_bottom ∥ R_meter. H3 1 MΩ ∥ 10 MΩ = 909 kΩ, so Vout = 5 × 909 / 1909 = 2.38 V instead of 2.50 V (computed).
- **Extension:** read the 1 MΩ divider with an ADC pin. Is the error the same? (Source impedance and sampling, F7.)

### A04. RC time constant (L0–L1, E3)

- **Goal:** measure τ = R × C and judge it against the parts' tolerances.
- **Parts:** board with an ADC, 10 kΩ 1 %, 100 µF electrolytic rated above the supply, jumpers; scope optional.
- **Steps:** (1) Compute τ. What voltage do you expect after one τ when charging to 3.3 V? (2) Discharge for 5 τ with the pin low, then drive it high and sample the capacitor every 10 ms on an ADC pin, printing `t_ms,mv`. (3) Find where the curve crosses 63.2 % of its final value. (4) What tolerance is marked on the capacitor? Is your τ inside the band? (5) Why use the measured final value as 100 % rather than 3.3 V?
- **Exit criteria:** pasted CSV and `[PASS] rc tau_ms=<measured> expect=1000 band=<low>-<high>` with the measured value inside the band.
- **Safety:** electrolytic polarity; voltage rating above the supply.
- **Hints:** H1 V(t) = V_final × (1 − e^(−t/τ)) (`passives-and-rlc.md` section 4). H2 interpolate between the two samples around 63.2 %. H3 τ = 10 kΩ × 100 µF = 1.0 s; a ±20 % capacitor gives 0.8–1.2 s, plus 1 % for the resistor.
- **Extension:** measure the 10–90 % rise and compare with 2.2 τ; plot the same circuit in `circuit-simulation`.

### A05. Blink with a banner (L0, F1)

- **Goal:** a first program that proves itself: a boot banner and a measured blink period.
- **Parts:** any dev board; analyser optional.
- **Steps:** (1) Which pin drives your board's LED? (2) Print `[READY] a05-blink 0.1.0 board=<name>` once at the end of setup. Why a version number? (3) Blink at 1 Hz, 500 ms on and 500 ms off. How will you prove the period without a stopwatch? (4) Measure it with the analyser, or print `millis()` at 20 toggles.
- **Exit criteria:** the `[READY]` line and `[PASS] blink period_ms=<value>` with the period 1000 ms ± 1 %, from the analyser or the timestamps.
- **Answer key (LED pins):** Uno `LED_BUILTIN` = 13 (ArduinoCore-avr `pins_arduino.h`); Pico GPIO25; Pico W WL_GPIO0 on the CYW43439; ESP32-S3-DevKitC-1 addressable RGB LED on GPIO38 (v1.1) or GPIO48 (v1.0); Nucleo-64 LD2 on PA5 or PB13 depending on the board (UM1724); Black Pill the "C13 LED" (WeAct README).
- **Hints:** H1 the board's user guide or schematic shows the LED. H2 the DevKitC-1 LED is addressable, so `digitalWrite` does nothing: use the core's or a library's addressable-LED call; on the Black Pill find in the schematic whether the LED lights with the pin high or low. H3 a `setup()` / `loop()` skeleton with the pin and the two delays left blank.
- **Extension:** blink the firmware's minor version as a count after boot.

## 3. L1 assignments

### A06. Button with a pull-up (L1, F1, E2)

- **Goal:** read an input reliably, and see what a floating input does.
- **Parts:** board, push button, 10 kΩ resistor.
- **Steps:** (1) Wire the button from the pin to GND with no pull resistor and print the pin every 100 ms. Touch the wire. What happens, and why? (2) Enable the internal pull-up or fit 10 kΩ to the supply. What level do you read released and pressed? (3) The logic is now inverted: how will you name it in code so it reads correctly? (4) Log the level for 10 press-release cycles.
- **Exit criteria:** a sentence explaining the floating behaviour; `[PASS] button levels 10/10` (stable high released, low pressed). Extra counts from bounce are expected here and lead into A07.
- **Hints:** H1 pull-ups in `passives-and-rlc.md` section 10. H2 `INPUT_PULLUP` or the HAL pull setting; pressed reads low. H3 `const bool pressed = (digitalRead(PIN_BTN) == ___);`
- **Extension:** measure the internal pull-up: meter in µA mode from the pin to GND, R = VDD / I. Compare with the datasheet range.

### A07. Debounce and count (L1, F2)

- **Goal:** count each press exactly once, without blocking.
- **Parts:** board, a cheap tactile switch, logic analyser.
- **Steps:** (1) Capture one press and release at 1 MS/s or more. How long does the bounce last, and how many edges? (2) Count presses with naive edge detection; press 50 times. What count do you get? (3) Design a debounce: sample every 1–5 ms and accept a new state after N equal samples. Choose N from step 1. (4) Write it without `delay()` and press 50 times again. (5) What happens to a key held down during boot?
- **Exit criteria:** analyser screenshot with the bounce time measured; the naive count (`[FAIL] debounce 63/50` or similar); `[PASS] debounce 50/50`; `[PASS] boot_hold ignored`.
- **Hints:** H1 F2 and `embedded-firmware/references/io-patterns.md` section 3. H2 keep the last raw sample, a count of equal samples and the accepted state; act only when the accepted state changes. H3 a struct with `raw`, `count`, `stable` and a `update(bool sample)` function body left blank.
- **Extension:** one routine for four buttons; long press after 1 s from the press timestamp, wrap-safe.

### A08. Non-blocking loop with a command parser (L1, F2, F5)

- **Goal:** run a blink, a sensor read and a serial command parser at once, with the loop time measured.
- **Parts:** board.
- **Steps:** (1) Why does `delay()` make a serial command wait? (2) Write each job as a function that returns quickly and runs when `now - last >= interval`. (3) Accept `led on`, `led off`, `rate <ms>` ending in a newline; answer others with `[ERROR] E_CMD unknown command: <text>`. (4) Track the longest loop pass with `micros()` and print it every second. (5) Paste 20 commands at once. Are any lost?
- **Exit criteria:** `[PASS] cmd 20/20` and `[PASS] loop max_us=<value>` below 2000 µs, or below a bound the learner justifies from the fastest job.
- **Hints:** H1 `architecture.md` section 7. H2 collect characters into a fixed buffer with a length check; parse only at the newline. H3 a `readLine()` skeleton with the buffer index logic blank.
- **Extension:** print a long line every pass and watch the loop time jump. Why does a full transmit buffer block?

### A09. ADC in millivolts (L1, F7)

- **Goal:** convert counts to millivolts and state the error and its causes.
- **Parts:** board, 10 kΩ potentiometer, meter. Pico variant: VSYS/3 on ADC3.
- **Steps:** (1) What are the ADC's resolution and reference on this board? (Uno: `analogReference()`; ESP32-S3: attenuation and calibration in the ESP-IDF ADC documentation; Pico: ADC_VREF is the filtered 3.3 V SMPS output.) (2) Write the counts-to-mV conversion with named constants. (3) Wire the pot across the ADC's reference supply, wiper to the input; compare five positions with the meter. (4) Compute the error at each point. Which sources contribute: reference, offset, gain, resolution, noise? (5) Average 16 samples. How much should random noise drop?
- **Exit criteria:** five-point table of meter versus ADC; `[PASS] adc max_err_pct=<x>` with x ≤ 3 % or a bound justified by the reference accuracy; a written error budget.
- **Hints:** H1 `analog-and-opamps.md` section 12. H2 mV = counts × Vref_mV / full-scale counts; check in the datasheet whether full scale is 2^n or 2^n − 1. H3 uncorrelated noise falls by √N, so 16 samples give a factor of 4.
- **Extension:** power the pot from the ADC reference and explain why supply drift now cancels (ratiometric measurement).

### A10. PWM duty measured (L1, F3)

- **Goal:** set PWM frequency and duty and verify both.
- **Parts:** board, LED with resistor, analyser.
- **Steps:** (1) What frequency does your platform's default PWM use? Measure it before reading about it. (2) Set 25 %, 50 % and 75 %. Predict the high time; measure. (3) Change to 1 kHz if the platform allows. What resolution is left? (4) Why does brightness not look linear in duty?
- **Exit criteria:** table of set and measured frequency and duty; duty within ±1 % absolute, frequency within ±2 %; `[PASS] pwm f_hz=<f> duty=25/50/75`.
- **Hints:** H1 F3. H2 resolution in bits = log2(timer clock / PWM frequency). H3 a 16 MHz timer clock at 1 kHz gives 16,000 counts, about 14 bits (log2 16000 = 13.97, computed).
- **Extension:** a gamma table for perceived-linear dimming.

### A11. I2C scan and chip ID (L1, F6)

- **Goal:** find a device on the bus and prove what it is from its datasheet.
- **Parts:** board, BME280 or BMP280 module, analyser.
- **Steps:** (1) From the datasheet: the address options, the ID register and its value. (2) Does the module have its own regulator and pull-ups? Measure the SDA and SCL idle voltage. (3) Scan the bus and print every address found. (4) Read the ID register. Which chip do you really have? (5) Capture the read with the I2C decoder and point out START, address with R/W, ACK, data and STOP.
- **Exit criteria:** `[PASS] i2c addr=0x76 id=0x60` (or the real values) and the decoded capture; idle voltage measured.
- **Answer key:** BME280: SDO to GND → 0x76, SDO to VDDIO → 0x77; register 0xD0 reads 0x60. BMP280 reads 0x58 in the same register (Bosch datasheets). ArduinoCore-avr `twi_writeTo` returns 0 for success and 2 for an address NACK.
- **Hints:** H1 `digital-interfaces.md` section 3. H2 7-bit 0x76 appears as 0xEC (write) and 0xED (read) in 8-bit notation. H3 begin transmission, write 0xD0, end with a repeated start, request one byte: fill in the calls.
- **Extension:** read the calibration registers and compute temperature with the datasheet's compensation code; compare with a reference thermometer.

### A12. I2C pull-ups and rise time (L1–L2, F6, E3)

- **Goal:** size pull-ups from bus capacitance and verify the rise time.
- **Parts:** board, I2C module, 2.2 kΩ, 4.7 kΩ and 10 kΩ resistors, scope (an analyser cannot measure rise time).
- **Steps:** (1) Does the module already carry pull-ups? Measure SDA to VCC unpowered. (2) Measure the SCL rise time with each value. Set the scope's reference levels to 30 % and 70 %, or measure 10–90 % and convert. (3) Compute Cb = tr / (0.8473 × Rp) for each. Do the estimates agree? (4) Which values meet 1000 ns (100 kHz) and 300 ns (400 kHz)? Check Rp(min) = (VDD − 0.4 V) / 3 mA too.
- **Exit criteria:** table of Rp, measured 30–70 % rise time, computed Cb and pass/fail per bus speed; for example `[PASS] i2c_rise rp=4k7 tr_ns=<x> limit_ns=1000`.
- **Hints:** H1 `digital-interfaces.md` section 3.2. H2 30–70 % rise = 0.8473 RC and 10–90 % = 2.197 RC, so a 10–90 % reading × 0.386 gives the I2C value (computed). H3 4.7 kΩ with 100 pF: 398 ns at 30–70 %, but 1.03 µs at 10–90 %, which looks like a failure if the wrong number is read.
- **Extension:** add 1 m of cable and repeat. When does the bus need a buffer?

### A13. UART baud error (L1, F5)

- **Goal:** measure a real baud rate and explain its error from the clock divider.
- **Parts:** Uno or Nano at 16 MHz, analyser at 12 MS/s or more.
- **Steps:** (1) Find the baud formula in the USART chapter of the ATmega328P datasheet. In double-speed mode, which UBRR gives 115200 at 16 MHz? (2) The Arduino core tries double speed first. Compute the actual rate and its error. (3) Send `U` (0x55) continuously and measure the time across ten bits. (4) Does the measurement match the computed error? (5) How do the errors at both ends of a link combine?
- **Exit criteria:** calculation shown; measured rate within ±0.5 % of the computed actual rate; `[PASS] uart baud=<measured> err_pct=<x>`.
- **Answer key:** HardwareSerial.cpp computes `(F_CPU / 4 / baud - 1) / 2` = 16 with U2X set (integer arithmetic); BAUD = fOSC / (8 × (UBRR + 1)) = 16 MHz / 136 = 117,647 baud, +2.1 %; bit time 8.50 µs against 8.68 µs nominal (computed; formula checked in Microchip's ATmega8A online datasheet section 24.3.1, same USART design; confirm in the 328P PDF).
- **Hints:** H1 F5. H2 the double-speed formula above. H3 do the division as integers, as the core does.
- **Extension:** compute the error at 250000 baud (UBRR 7) and explain why it has no division error at 16 MHz.

### A14. Transistor switch with flyback (L1, E4, E5)

- **Goal:** switch a 12 V coil or fan from a GPIO with the turn-off kick clamped.
- **Parts:** board; 12 V relay or fan drawing 200 mA or less; bench supply with current limit (or a 12 V adapter of 1 A or less behind a fuse); P2N2222A-class NPN or an AO3400A on a SOT-23 adapter; 1N4148-class diode for a small relay; resistors; scope optional.
- **Steps:** (1) Measure the coil resistance; compute its current. (2) BJT: choose base current for a forced beta of 10–20 (common practice) and compute R_B. MOSFET: is RDS(on) specified at your pin voltage? (3) Where does the diode go and which way round? Show what happens without it in `circuit-simulation`, never on the bench. (4) Add a base or gate pull-down. What does the load do while the MCU is in reset? (5) Measure VCE or VDS under load and compare with the datasheet at the same current.
- **Exit criteria:** calculations; measured VCE(sat) or VDS within the datasheet maximum at that current; a scope trace (or simulation, stated as such) of the coil voltage clamped at supply plus one diode drop; load off through a reset press.
- **Safety:** current limit set; common ground; diode fitted before power.
- **Hints:** H1 `semiconductors.md` sections 2, 3 and 5. H2 R_B = (V_pin − V_BE) / (I_C / β_forced). H3 100 mA coil, β_forced 10, 3.3 V pin: I_B = 10 mA, R_B = (3.3 − 0.7) / 0.010 = 260 Ω, use 270 Ω; is 10 mA acceptable for your pin? If not, use the MOSFET.
- **Extension:** PWM a fan through the MOSFET at 25 kHz and estimate switching loss (`semiconductors.md` section 3 worked example).

### A15. Comparator with hysteresis (L1–L2, E6)

- **Goal:** a threshold detector that switches once per crossing on a slow input.
- **Parts:** 3.3 V board; LM393-class comparator or MCP6002 / TLV9002 RRIO op-amp; NTC thermistor divider or pot; resistors.
- **Steps:** (1) Why does a slow, noisy input make a plain threshold chatter? (2) Choose thresholds (for example 1.80 V rising, 1.50 V falling) and compute the positive-feedback resistors for both output states. (3) An open-drain comparator output needs a pull-up: to which rail, and why? (4) Sweep slowly; measure both thresholds. (5) Count output edges per crossing with an interrupt counter.
- **Exit criteria:** calculation; measured thresholds within 5 % of the design; `[PASS] hyst edges_per_crossing=1 (20/20)`. Variant: a non-inverting gain stage of 11 measured at three points within 5 %.
- **Hints:** H1 `analog-and-opamps.md` section 7. H2 write the + input voltage once with the output high and once with it low. H3 the two node equations with R values blank.
- **Extension:** do the same with an ADC and two thresholds in firmware; compare reaction time.

### A16. Milestone 0 (L1 to L2, M0)

- **Goal:** pass datasheet literacy.
- **Parts:** the documents for the learner's board (curriculum sections 3.3–3.5).
- **Steps:** ask the questions one at a time; the learner answers with the document, version and table number, then fills the short form (section 3.6) for one sensor they own.
- **Exit criteria:** ESP32-S3 10 of 12, ATmega328P 7 of 8, or Pico 6 of 6, each with table numbers; short form complete.
- **Hints:** H1 which part of the document (absolute maximum, DC table, strapping section, errata). H2 the table number. H3 the row; ask the learner to read its conditions aloud.
- **Extension:** compare two versions of the same datasheet using its revision history.

## 4. L2 assignments

### A17. Timer interrupt at 1 kHz (L2, F3, F4)

- **Goal:** configure a hardware timer from the reference manual and prove its rate.
- **Parts:** Uno, Nucleo-64, Black Pill, Pico or ESP32-S3; analyser.
- **Steps:** (1) What clock feeds the timer, and how accurate is that source (crystal, resonator, RC)? Check the board schematic. (2) Compute prescaler and compare value for 1 kHz; counting from 0 to TOP takes TOP + 1 ticks. (3) Toggle a pin and increment a counter in the ISR. What frequency do you expect on the pin? (4) Measure; print the counter once per second from the main loop. (5) Add 200 µs of busy work in the main loop, then in the ISR. What changes?
- **Exit criteria:** calculation; a 500 Hz square wave within ±0.5 % or the clock source's tolerance; `[PASS] tick 1000/s` for ten consecutive seconds.
- **Answer key:** Uno Timer1 in CTC mode with prescaler 64: OCR1A = 16 MHz / (64 × 1 kHz) − 1 = 249 (computed). STM32: update rate = f_TIM / ((PSC + 1) × (ARR + 1)); read the timer clock from the clock tree in the reference manual. A pin toggled per interrupt runs at half the interrupt rate.
- **Hints:** H1 the timer chapter of the reference manual. H2 interrupt rate = f_clk / (N × (TOP + 1)). H3 list the four settings needed (mode bits, clock-select bits, compare value, interrupt enable) and let the learner find each register name in the datasheet.
- **Extension:** measure ISR latency against the timer's own hardware toggle output.

### A18. Torn reads: `volatile` is not atomic (L2, F4)

- **Goal:** produce, then fix, a race between an ISR and the main loop.
- **Parts:** Uno or Nano (8-bit AVR).
- **Steps:** (1) A timer ISR increments a `volatile uint16_t` at 20–50 kHz; the main loop reads it and checks that each value is not below the previous (allowing wrap). How could a value go backwards or jump ahead by about 256? (2) Run 1,000,000 reads and count anomalies. (3) Read the avr-libc `util/atomic.h` page and fix the read. (4) Why did `volatile` alone not help?
- **Exit criteria:** `[FAIL] torn n=<count>` before the fix (raise the ISR rate if it shows 0) and `[PASS] torn 0/1000000` after; the learner's own explanation.
- **Hints:** H1 F4. H2 a 16-bit read is two 8-bit loads and the ISR can run between them. H3 `ATOMIC_BLOCK(ATOMIC_RESTORESTATE) { copy = ___; }`.
- **Extension (32-bit boards):** two FreeRTOS tasks on an ESP32 each increment one counter 1,000,000 times without a lock; show the lost updates, then fix with a critical section or atomic type.

### A19. UART receive ring buffer with host tests (L2, F5, F10)

- **Goal:** a ring buffer shared by an ISR and the main loop, tested on the PC first.
- **Parts:** board; a C/C++ compiler on the PC (the learner installs it if missing).
- **Steps:** (1) When the buffer is full: overwrite, drop or flag? Decide and write it down. (2) Write `rb_put`, `rb_get`, `rb_count` with a power-of-two size. Which side writes head, which writes tail? (3) Host tests: empty, one item, full, overflow policy, index wrap, 10,000 interleaved put/get. Print a marker per test. (4) Use it in the UART receive interrupt or callback; paste a 10,000-byte file and compare a checksum.
- **Exit criteria:** host output with only `[PASS]` lines (for example `[PASS] ringbuf 12/12`); `[PASS] rx bytes=10000 crc=match` on the target.
- **Hints:** H1 `testing-and-release.md` (host tests) and `architecture.md` section 3 (one writer per datum). H2 free-running indices, mask with size − 1, full when head − tail == size. H3 struct and function signatures with bodies blank.
- **Extension:** build the tests with `-fsanitize=address,undefined`.

### A20. SPI device ID with a mode check (L2, F6)

- **Goal:** talk SPI from the datasheet and prove the mode on the analyser.
- **Parts:** board, six-pin BME280 module with CSB and SDO, analyser.
- **Steps:** (1) From the datasheet: supported modes, maximum clock, how a read is marked, how SPI is selected. (2) Why must the sensor be power-cycled before it works on I2C again after CSB went low? (3) Read 0xD0 at 1 MHz. Which byte do you send, and what comes back? (4) Decode the capture with the right CPOL and CPHA. (5) Switch to mode 1. What do you read, and why?
- **Exit criteria:** `[PASS] spi id=0x60 mode=0` (or 3); decoded capture showing 0xD0 sent and 0x60 returned; the mode-1 result explained.
- **Answer key:** BME280 section 6.3: modes '00' and '11'; the address MSB is the RW bit (1 = read), so reading 0xD0 sends 0xD0. Section 6.1: CSB low selects SPI and disables I2C until the next power-on reset. Maximum SPI clock 10 MHz.
- **Hints:** H1 `digital-interfaces.md` section 4. H2 7 address bits plus RW in bit 7. H3 transfer two bytes with CS held low: fill in the first byte.
- **Extension:** burst-read the calibration block and the measurement registers in one transaction.

### A21. ADC with DMA (L2, F7)

- **Goal:** sample continuously without the CPU and prove the rate.
- **Parts:** ESP32-S3-DevKitC-1 (ESP-IDF continuous ADC driver) or an STM32 board (ADC plus DMA, timer-triggered); pot or signal generator.
- **Steps:** (1) ESP32-S3: which ADC unit can you use with DMA? Check the errata. STM32: which DMA stream or channel serves your ADC? (2) Configure 10 kS/s with the buffer split in halves. Which half may the CPU read while the DMA fills the other? (3) Count samples over 10 s. (4) Toggle a GPIO per processed half and measure its period. (5) Keep an LED blinking at 2 Hz from the main loop and check its period.
- **Exit criteria:** `[PASS] dma rate=<measured> target=10000 err_pct=<x>` within ±2 %, or the deviation explained from the driver's clock divider; half-buffer period consistent; LED period unchanged.
- **Answer key:** ESP32-S3 erratum ADC-183: the DMA (digital controller) of SAR ADC2 does not work on any revision, so use ADC1.
- **Hints:** H1 `vendor-sdks.md` for ESP-IDF or STM32Cube. H2 half-complete and complete events. H3 pseudo-code for the callback with the buffer index blank.
- **Extension:** compute RMS and mean of a generator signal per half buffer.

### A22. RTOS producer and consumer (L2, F8)

- **Goal:** split work into tasks joined by a queue, and size stacks by measurement.
- **Parts:** ESP32-S3 (FreeRTOS built in) or STM32 with FreeRTOS through CMSIS-RTOS v2.
- **Steps:** (1) Producer at 100 Hz sends samples to a queue; consumer averages and prints once a second. Which priority for each, and why? (2) Queue full: block with a timeout, or drop and count? (3) Print each task's stack high-water mark every 10 s. In what units on your platform? (4) Add 200 ms of printing in the consumer. Do samples drop? (5) Run for 60 s.
- **Exit criteria:** `[PASS] queue sent=6000 recv=6000 drops=0`; high-water marks with at least 25 % of each stack free; the priority choice explained.
- **Hints:** H1 `rtos-and-zephyr.md` section 2. H2 ESP-IDF counts stack in bytes, vanilla FreeRTOS in words. H3 create, send and receive calls with the timeout and size arguments blank.
- **Extension:** replace the producer's timer with an ISR that notifies the task (`vTaskNotifyGiveFromISR`).

### A23. Deep sleep and battery life (L2, F9, E7)

- **Goal:** measure sleep current, explain the gap to the datasheet and estimate battery life.
- **Parts:** ESP32-S3-DevKitC-1 (or the learner's low-power board), meter with a µA range, power through one of the user guide's power options only.
- **Steps:** (1) Wake on a timer every 10 s, keep a counter in RTC memory (`RTC_DATA_ATTR`), print `[READY] a23-sleep 0.1.0 wake=<n> cause=<cause>` and sleep again. (2) What deep-sleep current does the module datasheet give, and under which conditions? (3) Measure steady sleep current with the meter in series. Why not during the wake burst? (4) Which board parts draw current in sleep, and how would you confirm each one? (5) Measure or estimate awake current and time; compute average current and life on a 2,000 mAh pack.
- **Exit criteria:** `[PASS] wake 10/10 cause=TIMER`; sleep current with instrument and range; at least two board-level contributors named; life calculation from measured numbers.
- **Answer key:** module datasheet: 7 µA (RTC memory on, RTC peripherals off), 8 µA with RTC peripherals on. DevKitC-1 user guide: 5 V to 3.3 V LDO, power LED, USB-to-UART bridge. ESP-IDF sleep documentation: `esp_sleep_enable_timer_wakeup()` takes microseconds; RTC slow memory stays powered by default.
- **Safety:** power banks or AA cells only; no bare Li-ion cells.
- **Hints:** H1 F9 and `measurement-and-debug.md` section 4. H2 burden voltage during a wake burst can reset the board. H3 the averaging example in `measurement-and-debug.md` section 4.
- **Extension:** `rtc_gpio_isolate()` on used pins; repeat on a bare module board.

### A24. Watchdog and reset cause (L2, F10)

- **Goal:** make a hang recoverable and visible.
- **Parts:** ESP32-S3; or AVR (watchdog and reset flags register) or STM32 (IWDG and RCC reset flags).
- **Steps:** (1) Where does your platform record the reset cause? Print it in the banner. (2) Enable a 3 s watchdog, fed only at the end of a loop pass that did its work. (3) Add a `hang` command that loops forever. What happens after 3 s? (4) Why is feeding the watchdog from a timer interrupt wrong?
- **Exit criteria:** `[READY] a24-wdt 0.1.0 reset=ESP_RST_POWERON` at power-up, `[READY] a24-wdt 0.1.0 reset=ESP_RST_TASK_WDT` after `hang` (or the platform's names); `[PASS] wdt recovered`.
- **Answer key:** ESP-IDF `esp_reset_reason()` returns `esp_reset_reason_t`, including ESP_RST_POWERON, ESP_RST_TASK_WDT, ESP_RST_INT_WDT, ESP_RST_PANIC and ESP_RST_BROWNOUT (ESP-IDF v6.1 documentation).
- **Hints:** H1 production rule 5 in the `embedded-firmware` skill. H2 a timer ISR keeps running while the main loop is stuck. H3 banner line with the reset-reason call and a lookup table blank.
- **Extension:** lower the bench supply slowly and capture a brown-out reset in the log.

### A25. First schematic (L2, P1)

- **Goal:** a small, complete schematic that another engineer can review.
- **Parts:** KiCad (installed by the learner); datasheets for a USB-C receptacle, a 3.3 V LDO (the plugin templates use AP2112K-3.3), the A11 sensor and an LED.
- **Board:** USB-C power-only sensor breakout: 5.1 kΩ on each CC pin, LDO with the capacitors its datasheet asks for, sensor with decoupling, I2C pull-ups sized in A12, power LED, 4-pin I2C header, test points.
- **Steps:** (1) Power budget first: current at 3.3 V and LDO dissipation from 5 V. (2) Which capacitor values and types does the LDO datasheet require? (3) Why one 5.1 kΩ per CC pin rather than one shared resistor? (4) Put every value's calculation in a text note. (5) Run ERC; fix or justify every message.
- **Exit criteria:** ERC with 0 errors (GUI or `kicad-cli sch erc`); schematic PDF; review against `review-rubric.md` section 5 with no major issue open.
- **Hints:** H1 `pcb-design/references/design-review-checklist.md` section 2; compare with `kicad-generator/templates/ch32v003` (USB-C power and LDO). H2 "power input not driven" usually needs a power flag on the net. H3 P = (5.0 − 3.3) × I.
- **Extension:** add an MCU with its minimum circuit from the `microcontrollers` checklist.

### A26. Footprints and layout (L2, P2–P4)

- **Goal:** lay out the A25 board on two layers and pass DRC with the fab's rules.
- **Parts:** KiCad, the A25 schematic, a printer for the 1:1 check, the real parts.
- **Steps:** (1) Enter the fab's rules (`jlcpcb-dfm-assembly.md` section 1) before placing. Which values did you set? (2) Which footprints come from the KiCad library, which from datasheet drawings? Print 1:1 and lay the real parts on it. (3) Floor plan: connector at the edge, LDO near the input, sensor away from the LDO's heat, decoupling at the pins. (4) Route power by current; pour ground on both layers with stitching vias. Is every signal over unbroken ground? (5) Run DRC with schematic parity; fix each error and justify each remaining warning.
- **Exit criteria:** DRC with 0 errors, 0 unconnected items and 0 parity issues (with KiCad 10, `kicad-cli pcb drc --severity-error --schematic-parity --format json` leaves the `violations`, `unconnected_items` and `schematic_parity` lists empty); photo of the 1:1 print with parts; a 3D render; `review-rubric.md` section 6 with no major issue open.
- **Hints:** H1 `stackups-and-routing.md` sections 3–6. H2 trace width from `power-and-thermal.md` section 2. H3 point at the one region where the return path is broken and ask where the current flows.
- **Extension:** route a 4-layer version and compare.

### A27. Order and bring-up (L2, P5, P6)

- **Goal:** order the board and bring it up with a log.
- **Parts:** the A26 files, a fab account, bench supply with current limit, meter, magnifier, the A11 dev board and sketch; scope optional.
- **Steps:** (1) Generate Gerbers, drill and, for assembly, BOM and CPL; open them in the fab's viewer. What do you check in the preview? (2) On arrival, inspect under magnification and record each rail's resistance to GND unpowered. (3) First power through a current-limited supply. What current at 5 V? (4) Measure 3.3 V at the LDO and at the sensor; ripple if a scope is available. (5) Connect a dev board to the header and run the A11 sketch as a board test.
- **Exit criteria:** bring-up log of at least eight rows in the `measurement-and-debug.md` section 2.4 format; `[PASS] i2c addr=0x76 id=0x60` from the new board; a list of rev 2 changes.
- **Safety:** current limit; no power until the rail resistance is known.
- **Extension:** measure the LDO's temperature rise and compare with dissipation × θJA.

## 5. L3 and track assignments

### A28. Safe outputs at reset (L3, F10, E5)

- **Goal:** prove a load stays off through power-up, reset and flashing.
- **Parts:** the A14 MOSFET circuit, ESP32-S3 or STM32 board, 2-channel scope.
- **Steps:** (1) What does the gate pin do during reset, boot and flashing? Read its reset state and known glitches (`pcb-design/references/esp32-hardware.md` section 5; the STM32 reference manual). (2) Scope the gate and 3.3 V through power-up, a reset press and a firmware upload. (3) Does the gate ever exceed the MOSFET's minimum VGS(th)? (4) Fix with a gate pull-down, writing the level before setting the pin as output, or a master enable. (5) Repeat the three captures.
- **Exit criteria:** three captures after the fix with the gate below VGS(th)(min) throughout; code showing level before direction; `[PASS] outputs_safe 3/3`.
- **Hints:** H1 production rule 1 and `io-patterns.md` section 2. H2 use the datasheet minimum threshold, not typical. H3 ask what holds the gate low before the firmware runs.
- **Extension:** move the drive to a pin that glitches and capture the difference.

### A29. State machine across the timer wrap (L3, F10)

- **Goal:** control logic as `step(now)`, host-tested across the 32-bit millisecond wrap.
- **Parts:** a C/C++ compiler on the PC; any board for the final build.
- **Steps:** (1) A pump with minimum run time, maximum run time and cool-down, started by a button: write the state table first. (2) Implement `pumpStep(uint32_t now, const Inputs *in, Outputs *out)` with no hardware calls. (3) Host tests starting at 0, at 0xFFFFF000 (wrap during a run) and with the button held at boot. (4) Why does `now > start + duration` fail at the wrap while `now - start >= duration` does not? (5) Build the same module for the board.
- **Exit criteria:** host output with only `[PASS]` lines including `[PASS] wrap` and `[PASS] boot_input_ignored`; board build of the same file.
- **Hints:** H1 `architecture.md` sections 6–7, `testing-and-release.md` section 4. H2 2^32 ms is 49.7 days (computed). H3 a test that sets `now = 0xFFFFF000`, starts the pump and advances 10 s.
- **Extension:** a bus-fault counter that cuts outputs and recovers into the hold state (production rule 6).

### A30. Power-cut-safe storage (L3, F10)

- **Goal:** settings and a counter that survive 100 random power cuts.
- **Parts:** board with EEPROM, NVS, flash or an FRAM module; a second board switching the first one's USB 5 V through a relay or MOSFET.
- **Steps:** (1) Record layout: magic, version, size, sequence, payload, CRC. Why each? (2) Two slots: which one do you write, and how is the newest valid copy found at boot? (3) The second board cuts power 0–2 s after `[READY]`, 100 times, while the device saves continuously. (4) After each boot print `[PASS] load seq=<n> crc=ok` or `[FAIL]`. (5) Writes per day against the medium's endurance?
- **Exit criteria:** log of 100 boots ending `[PASS] powercut 100/100`; wear calculation.
- **Safety:** low voltage only; never switch mains for this test.
- **Hints:** H1 `persistence-and-power-fail.md` sections 2, 3 and 7. H2 compare sequence numbers with wrap-safe subtraction. H3 the load function's slot-selection logic with conditions blank.
- **Extension:** add a version-2 field at the end and prove version-1 records still load.

### A31. MQTT node with a Will message (L2, I1, I2)

- **Goal:** publish sensor data and an online / offline status that the broker keeps.
- **Parts:** ESP32-S3 or Pico W, the A11 sensor, a PC running Mosquitto installed and configured by the learner.
- **Steps:** (1) Topics `lab/<name>/status` (retained) and `lab/<name>/telemetry`. Why retain status but not telemetry? (2) Set the Will message to `offline`, retained, on the status topic; publish `online`, retained, after connecting. (3) Mosquitto 2.x listens only on loopback without a configured listener: what must you change in your own configuration, and how will clients authenticate? (4) Publish telemetry every 10 s; reconnect with back-off without stalling the LED blink. (5) Pull the board's power. How long until `offline` appears, and how does that relate to keep-alive?
- **Exit criteria:** `mosquitto_sub -h <broker> -v -t 'lab/#'` output showing retained `online`, telemetry, and `offline` after power loss within about 1.5 × keep-alive; `[PASS] mqtt reconnect` after a broker restart.
- **Answer key:** MQTT 5.0 section 3.1.2.10: the server closes a connection after 1.5 × keep-alive without a packet; section 3.1.2.5: the Will message is published after an abnormal close. Mosquitto 2.0 release notes: loopback only without listeners, and listeners default to `allow_anonymous false`.
- **Hints:** H1 the `iot-systems` skill. H2 the Will is set in the connect call, not published later. H3 connect call with will topic, payload, QoS and retain arguments blank.
- **Extension:** TLS to the broker and per-device credentials.

### A32. BLE advertiser (L2, I3)

- **Goal:** broadcast a sensor value and read it on a phone.
- **Parts:** ESP32-S3, nRF52840 board or Pico W; a phone with a BLE scanner (for example Nordic's nRF Connect for Mobile).
- **Steps:** (1) Advertising versus a connection: what does broadcasting cost and save? (2) Put a counter and a temperature into manufacturer-specific or service data. (3) Set a 1000 ms interval and time the packets in the app. Are they exactly 1000 ms apart? If not, find out why in the Link Layer part of the Bluetooth Core Specification (Vol 6, Part B). (4) Match the app's value to the serial log.
- **Exit criteria:** screenshots of the payload changing; `[PASS] adv count=<n> temp_c=<t>` lines matching; measured interval with the explanation.
- **Hints:** H1 the `iot-systems` skill. H2 read how the Link Layer schedules each advertising event. H3 the payload byte layout with lengths blank.
- **Extension:** a GATT service with a notify characteristic; current per advertising interval.

### A33. Linux user-space GPIO and I2C (L2, X2)

- **Goal:** drive an LED and read the A11 sensor from Linux user space.
- **Parts:** Raspberry Pi-class board, the sensor, LED with resistor. The header uses 3.3 V logic (common practice; check the board's documentation).
- **Steps:** (1) Which I2C bus is on the header? List the buses (`i2cdetect -l`); the learner enables I2C if needed. (2) `i2cdetect -y <bus>`: is the sensor where expected? (3) `i2cget -y <bus> 0x76 0xd0`: what value? (4) Drive the LED through the GPIO character device (libgpiod tools or a library). Why not `/sys/class/gpio`? (5) Script it to print `[PASS] linux_i2c id=0x60` and blink five times.
- **Exit criteria:** terminal output for steps 2–3; the script's `[PASS]` line; one sentence on the sysfs deprecation.
- **Hints:** H1 the `embedded-linux` skill. H2 kernel documentation: the sysfs GPIO ABI is deprecated and new code uses the character device. H3 tool syntax differs between libgpiod versions; read `--help` on the board.
- **Extension:** run the script as a service that restarts on failure.

### A34. FPGA UART transmitter (L2–L3, G1, G2)

- **Goal:** a Verilog UART transmitter, simulated first, then decoded on the analyser.
- **Parts:** an iCE40 board supported by the open flow (iCEstick class); analyser; Yosys, nextpnr-ice40, icepack, iceprog and a Verilog simulator, installed by the learner.
- **Steps:** (1) What clock does the board provide (user guide)? Compute the divider for 115200, the actual rate and the error. (2) Draw the state machine: idle, start bit, 8 data bits LSB first, stop bit. (3) Testbench: send 0x55 and 'H', check every bit time, print `[PASS] uart_tx frame` or `[FAIL]`. (4) Constrain the pin, build and program. (5) Send `HELLO\r\n` every 100 ms and decode it.
- **Exit criteria:** testbench `[PASS]` lines; analyser decode of `HELLO` at 115200 with no framing errors; the divider calculation (for a 12 MHz example clock: 12 MHz / 115200 = 104.17 → 104 → 115,385 baud, +0.16 %, computed).
- **Hints:** H1 `microcontrollers/references/fpga-and-cpld.md`. H2 a counter that wraps at the divider produces one tick per bit. H3 the state register and bit counter declarations with widths blank.
- **Extension:** add a receiver and echo characters.

## Sources

- ArduinoCore-avr `variants/standard/pins_arduino.h`, https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/variants/standard/pins_arduino.h (LED_BUILTIN 13, A05).
- ArduinoCore-avr `HardwareSerial.cpp`, https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/cores/arduino/HardwareSerial.cpp (U2X first, baud_setting arithmetic, A13).
- ArduinoCore-avr `utility/twi.c`, https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/libraries/Wire/src/utility/twi.c (return codes 0–5, A11).
- Microchip, ATmega8A online datasheet section 24.3.1, https://onlinedocs.microchip.com/oxy/GUID-80B1922D-872B-40C8-A8A5-0CBE009FD908-en-US-3/GUID-39FC7EB8-6D8E-4659-B343-EEBF4133B2EE.html (USART baud equations, A13).
- Bosch Sensortec, BME280 datasheet rev. 1.24, https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf (chip ID 0x60, addresses 0x76 / 0x77, SPI modes, RW bit, CSB latch, 10 MHz; A11, A20).
- Bosch Sensortec, BMP280 datasheet rev. 1.26, https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf (chip ID 0x58, A11).
- Texas Instruments, SLVA689, https://www.ti.com/lit/an/slva689/slva689.pdf (rise-time limits, 0.8473 factor, Rp equations; A12).
- Espressif, ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8, https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf (deep-sleep currents, A23).
- Espressif, ESP32-S3 Series SoC Errata summary, https://docs.espressif.com/projects/esp-chip-errata/en/latest/esp32s3/02-errata-summary/index.html (ADC-183, A21).
- Espressif, ESP32-S3-DevKitC-1 user guide, https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html (LED pin, board parts, power options; A05, A23).
- Espressif, ESP-IDF v6.1 miscellaneous system APIs, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/misc_system_api.html (`esp_reset_reason_t`, A24).
- Espressif, ESP-IDF sleep modes, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/sleep_modes.html (timer wake-up units, RTC memory, `rtc_gpio_isolate()`; A23).
- Raspberry Pi, Pico and Pico W datasheets (build 03/07/2026), https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf and https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf (LED pins, ADC3 / VSYS; A05, A09).
- STMicroelectronics, UM1724 Rev 17, https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf (LD2 on PA5 or PB13, B1 on PC13, VCP on USART2; A05).
- WeAct Studio, MiniSTM32F4x1 README, https://github.com/WeActStudio/WeActStudio.MiniSTM32F4x1 (C13 LED, F411CEU6; A05).
- avr-libc `<util/atomic.h>`, https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__util__atomic.html (A18).
- OASIS MQTT 5.0, https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html (keep-alive 1.5×, Will message; A31).
- Eclipse Mosquitto, version 2.0.0 release notes, https://mosquitto.org/blog/2020/12/version-2-0-0-released/ and `mosquitto_sub` manual, https://mosquitto.org/man/mosquitto_sub-1.html (loopback default, `allow_anonymous`, `-h -t -v`; A31).
- Linux kernel documentation, GPIO sysfs (v6.4), https://kernel.org/doc/html/v6.4/admin-guide/gpio/sysfs.html (deprecation, A33).
- sigrok, fx2lafw, https://sigrok.org/wiki/Fx2lafw (FX2-based analysers supported by PulseView, section 1.3).
- YosysHQ, Project IceStorm overview, https://prjicestorm.readthedocs.io/en/latest/overview.html (open iCE40 flow, A34).
