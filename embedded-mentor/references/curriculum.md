# Curriculum: levels, Milestone 0 and tracks

Use this file to place a learner on a level, pick the next module and know what "done" means for it. Every module lists its prerequisites, the concepts, a lab (an assignment number in `embedded-mentor/references/assignments.md`), the exit criteria, common mistakes and the plugin files to study. Elsewhere: assignment steps, hints and evidence in `embedded-mentor/references/assignments.md`; how to review the learner's work in `embedded-mentor/references/review-rubric.md`; the subject matter in `electronics-fundamentals`, `microcontrollers`, `peripherals`, `embedded-firmware`, `pcb-design`, `kicad-generator`, and in the `iot-systems`, `embedded-linux` and `circuit-simulation` skills.

## Quick rules

- Place the learner with evidence, not self-description. Three to five diagnostic questions (SKILL.md section 2) and one short task beat "I'm intermediate".
- Milestone 0 (datasheet literacy, section 3) comes before any L2 module. Repeat its short form (section 3.6) on every new chip or module.
- A module is done when its exit criteria are shown, not when the reading is finished.
- Every lab produces evidence: a serial line with a `[READY]`, `[PASS]`, `[FAIL]` or `[ERROR]` marker, a measurement with units and conditions, a passing test or a tool report.
- Interleave the electronics and firmware tracks. E1–E3 before F2 (debounce needs RC), E5 before any lab that drives a load from a pin.
- Start the PCB track only after the learner has built the circuit on a breadboard and measured it.
- No lab at any level touches mains voltage. Batteries appear only as primary cells, power banks or protected packs. Bench supplies always run with a current limit.
- Use cheap, common hardware: Arduino Uno or Nano, ESP32-S3-DevKitC-1, Raspberry Pi Pico, STM32 Nucleo-64 or Black Pill, a multimeter, an 8-channel logic analyser, and a scope when the learner has one.
- Adapt pins and parts to the learner's desk; never require a purchase without offering an alternative path to the same evidence.
- At L2 and above, use the learner's own project as the vehicle when it covers the module's concepts.
- When a later module fails because of an earlier gap, go back to the earlier module's exit criteria instead of patching around it.
- Cite the document, version and table number for every datasheet value used in teaching.
- Keep the plugin references as the "study" material; teach the concept, then send the learner to the section.

## 1. Levels and outcomes

| Level | Learner | Already does | Outcome to reach the next level | Typical start |
|---|---|---|---|---|
| L0 | Never wired a circuit | Maybe some programming | Uses a multimeter safely; computes and verifies an LED resistor; explains voltage, current, resistance and power; uploads and changes a sketch; reads serial output | E1, F1 |
| L1 | Writes Arduino sketches | Uses libraries, `delay()`, copies examples | Writes non-blocking code; debounces; converts ADC counts to millivolts; brings up an I2C or SPI device from its datasheet; uses a logic analyser; passes Milestone 0 | F2, E5 |
| L2 | Bare metal, RTOS or first PCB | Configures timers and interrupts, has opened KiCad | Uses timers, interrupts and DMA through registers or a vendor HAL; runs RTOS tasks with measured stacks; measures sleep current; designs, orders and brings up a 2-layer board with a log | F7, P1 |
| L3 | Product engineering | Has shipped or is shipping a device | Designs for failure (reset, power loss, bus faults); host tests and hardware-in-the-loop tests; production files and review; safety and EMC awareness; documentation | F10, P5 |

Outcomes as "can do" statements, each with the evidence that shows it:

- **L0 → L1:** measures a resistor, a battery and a USB rail with correct meter settings (A01); computes, builds and measures an LED circuit within 10 % (A02); blinks an LED with a boot banner on serial (A05).
- **L1 → L2:** debounced input with a counted test (A07); loop that never blocks, with measured loop time (A08); ADC reading in millivolts within a stated error (A09); I2C device identified by its chip ID (A11); UART bit width measured on the analyser (A13); Milestone 0 passed (A16).
- **L2 → L3:** timer interrupt at a measured rate (A17); a torn-read bug shown and fixed (A18); host-tested ring buffer (A19); RTOS tasks with stack high-water marks (A22); sleep current measured and explained (A23); a board through ERC, DRC, order and bring-up (A25–A27).
- **L3:** outputs safe through reset and flashing (A28); state machine host-tested across the timer wrap (A29); storage that survives 100 power cuts (A30); a review record with no open blockers (`board-review` skill).

## 2. Choosing the next module

### 2.1 Prerequisite map

```text
M0 datasheet literacy ──────────────► every L2 module, and P1
E1 → E2 → E3 → E4 → E5 → E6 → E7
F1 → F2 → F3 → F4 → F5 → F6 → F7 → F8 → F9 → F10
E2 → F1 (pull-ups)      E3 → F2 (debounce RC)      E5 → F3 (PWM into a load)
E1..E5 + F1..F6 ─────────► P1 → P2 → P3 → P4 → P5 → P6
F5 + F6 ─────────────────► I1 → I2 → I3 → I4
F5 + a Linux shell ──────► X1 → X2 → X3
F3 + F4 ─────────────────► G1 → G2
```

### 2.2 Paths by goal

| Goal | Path | Notes |
|---|---|---|
| Maker projects that work reliably | E1–E5, F1–F6, M0, I1–I2, then the learner's project | Stop at L1 outcomes plus one IoT module if that is the goal |
| Firmware engineer | M0, F1–F10, E1–E5, I1–I4, X1–X2 | Add `embedded-firmware/references/testing-hil-ci.md` and `dev-loop.md` at F10 |
| Hardware and PCB designer | E1–E7, M0, F1–F6, P1–P6 | Add `circuit-simulation` at E3 and E6 |
| Product engineer | All L2 outcomes, then F10, P5–P6, I4, the project phases of `ask-gela` | Run one real board through `kicad-generator` and `board-review` |
| Curious about FPGAs | F1–F5, M0, G1–G2 | `microcontrollers/references/fpga-and-cpld.md` |

## 3. Milestone 0: datasheet literacy

Most beginner faults trace back to one unread table: a pin driven past its absolute maximum, a "typical" value used as a limit, a strapping pin pulled the wrong way, an erratum nobody looked up. Milestone 0 teaches where each kind of fact lives and how to read its conditions.

### 3.1 The document set

| Document | What it holds | Example |
|---|---|---|
| Datasheet | Pins, absolute maximum ratings, recommended conditions, electrical characteristics, timing, package | ESP32-S3 Series Datasheet |
| Module datasheet | The module's own ratings, pin-out, peripheral schematic, temperature grades per variant | ESP32-S3-WROOM-1 & WROOM-1U Datasheet |
| Reference manual / TRM | Registers and peripheral behaviour | STM32 reference manuals, ESP32-S3 Technical Reference Manual |
| Errata | Silicon bugs by revision, workarounds, how to identify the revision | ESP32-S3 Series SoC Errata |
| Application notes | Design guidance for one topic | ST AN2867 (oscillators), TI SLVA689 (I2C pull-ups) |
| Board user guide and schematic | What the dev board adds: LEDs, regulators, USB bridges, which pins are taken | ESP32-S3-DevKitC-1 user guide, Pico datasheet, UM1724 for Nucleo-64 |

### 3.2 How to read each part

| Part | What it tells you | Trap |
|---|---|---|
| Front page / features | Summary of capabilities | Numbers are best case ("up to"); the conditions are elsewhere |
| Pin table | Function per pin, power pins, reset state, boot or strapping role, tolerance flags | A pin that is free on the chip may be taken on the module or the dev board |
| Absolute maximum ratings | Stress limits beyond which damage may occur | Not operating conditions. Designing to them gives zero margin; stresses beyond them may cause permanent damage (Espressif module datasheet), and long exposure at them may affect reliability (Microchip AVR datasheet notice) |
| Recommended operating conditions | The range in which the electrical characteristics apply | Leaving it voids every other table |
| Electrical characteristics | Min / typ / max under stated test conditions (supply, temperature, load) | "Typ" is not guaranteed. Read the conditions column and footnotes before using any number |
| Typical curves | How a typical part behaves versus supply, temperature, load | Trends only, not limits |
| Timing diagrams and tables | Setup, hold, pulse widths, and the reference levels they are measured at | Reference levels differ: I2C rise time is measured from 30 % to 70 % of VDD (TI SLVA689), a scope measures 10 % to 90 % unless told otherwise (common practice) |
| Application circuit / peripheral schematic | The vendor's tested minimum circuit and component values | Copy it first, deviate only with a reason written down |
| Ordering information and variants | Memory size, temperature grade, package | Variants of the same module can have different temperature ranges |
| Errata | Known silicon bugs per revision | A separate document; check it before blaming firmware |
| Revision history | What changed between versions | Old PDFs saved on disk go stale; check the vendor page for the current version |

Reading rules to teach:

1. Write the document title, version and table number next to every number you take from it.
2. For each value, read min, typ and max and the conditions. Design with min or max at your own supply and temperature, never with typ.
3. For every connection between two chips, compare the driver's VOH(min) with the receiver's VIH(min), and the driver's VOL(max) with the receiver's VIL(max), at the real supplies.
4. Check units twice (µA versus mA, kΩ versus Ω, µs versus ms).
5. Before using a peripheral, search the errata for it.

### 3.3 Exercise: ESP32-S3 (module, chip and errata)

Documents: ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8; ESP32-S3 Series Datasheet v2.2; ESP32-S3 Series SoC Errata (web version); ESP32-S3-DevKitC-1 v1.1 user guide; NXP UM10204 for the I2C level. Give the learner the questions, not the answers. Ask for the table or section number with every answer.

| # | Question | Answer key for Claude |
|---|---|---|
| 1 | What are the absolute maximum and the recommended supply voltage of the module? Your bench supply is set to 3.6 V: acceptable? | Module Table 6-1: VDD33 −0.3 to 3.6 V. Table 6-2: 3.0 V min, 3.3 V typ, 3.6 V max. 3.6 V is the top of the recommended range and equal to the absolute maximum, so ripple or overshoot leaves the safe area. Use 3.3 V. |
| 2 | How much current must the 3.3 V supply be able to deliver? Why more than the average draw? | Table 6-2: IVDD 0.5 A minimum. Table 6-4: Wi-Fi transmit peaks reach 355 mA (802.11b, 1 Mbps, 20.5 dBm, 3.3 V, 25 °C), far above the average draw, and the regulator must hold the rail through them. |
| 3 | At VDD = 3.3 V, what voltage is guaranteed to read as high and as low? Can a 5 V sensor output connect directly? | Table 6-3: VIH min 0.75 × VDD = 2.475 V, VIL max 0.25 × VDD = 0.825 V, VIH max VDD + 0.3 V = 3.6 V. A 5 V output exceeds VIH max: no direct connection. |
| 4 | A 5 V I2C device needs VIH = 0.7 × VDD. Does an ESP32-S3 output meet it? What happens if the bus pull-ups go to 5 V? | UM10204 section 3.1.2: VIH = 0.7 × VDD = 3.5 V at 5 V. ESP32-S3 VOH min is 0.8 × VDD = 2.64 V (Table 6-3), so a high is not guaranteed. I2C is open-drain, so the high comes from the pull-ups; pull-ups to 5 V put 5 V on the ESP32-S3 pin, above VIH max. Use a level translator (`electronics-fundamentals/references/digital-interfaces.md` section 14). |
| 5 | The table lists IOL = 28 mA. Can you sink 28 mA from a pin into an LED? | Table 6-3: IOL 28 mA is a typical value at VDD = 3.3 V, VOL = 0.495 V and PAD_DRIVER = 3. It is not a guaranteed limit. Run LEDs at a few mA and switch anything larger with a transistor. |
| 6 | Which pins are strapping pins, what are their default pulls, and what happens if your circuit holds GPIO0 low at reset? | Chip datasheet Table 3-1: GPIO0 weak pull-up (1), GPIO3 floating, GPIO45 weak pull-down (0), GPIO46 weak pull-down (0). Table 3-3: GPIO0 = 0 with GPIO46 = 0 selects joint download boot instead of SPI boot, so the application does not start. |
| 7 | A sensor module pulls GPIO45 high during reset on a board with 3.3 V flash. What breaks? | Table 3-4: with EFUSE_VDD_SPI_FORCE = 0, GPIO45 = 1 selects the 1.8 V flash regulator for VDD_SPI. A 3.3 V flash on 1.8 V does not work (reasoning from the table). |
| 8 | After EN (CHIP_PU) rises, how long must the strapping levels stay valid? What RC does the module datasheet recommend on EN, and what is its time constant? | Chip datasheet Table 3-2: hold time tH min 3 ms (Figure 3-1). Module datasheet section 9: R = 10 kΩ, C = 1 µF, so τ = 10 ms. Table 2-13: a reset pulse on CHIP_PU must stay low at least 50 µs (tRST). |
| 9 | What deep-sleep current does the module datasheet give? Your DevKitC-1 measures far more. Name the board parts that explain the gap. | Module datasheet: 7 µA with RTC memory on and RTC peripherals off, 8 µA with RTC peripherals on; light sleep 240 µA typ. The DevKitC-1 user guide lists a 5 V to 3.3 V LDO, a power LED and a USB-to-UART bridge, none included in the module figure. |
| 10 | You bought an N8R8 module. Which GPIOs can you not use, and what ambient temperature range does it allow? | Module Table 3-1 note: IO35, IO36, IO37 connect to the octal PSRAM. Table 1-1: R8 variants are rated −40 to 65 °C (N8 is −40 to 85 °C). |
| 11 | Which erratum stops ADC2 from working with DMA, and which revisions are affected? How do you identify your module's revision? | Errata summary: ADC-183, "The Digital Controller (DMA) of SAR ADC2 Cannot Work", v0.0, v0.1 and v0.2. Chip revision identification page: module specification identifier "M0 XXXX" = v0.1, "MC XXXX" = v0.2. Also note USBOTG-4289 (USB-OTG download unavailable: v0.0, v0.1, some v0.2 batches). |
| 12 | Which GPIO drives the RGB LED on your DevKitC-1? | User guide: GPIO38 on v1.1, GPIO48 on the original v1.0. The learner checks the board's version marking. |

Exit criteria: at least 10 of 12 correct with table numbers and conditions. For each miss, the learner finds the right table after one hint and states the condition that matters.

### 3.4 Exercise: ATmega328P (Arduino Uno or Nano)

Use the Microchip ATmega48A/PA/88A/PA/168A/PA/328/P datasheet (DS40002061) from the Microchip product page. Same shape of questions:

1. DC current per I/O pin: absolute maximum, and the test condition used in the DC characteristics. Which one do you design to?
2. Maximum clock frequency at 3.3 V from the speed-grade figure. Is a 16 MHz board run at 3.3 V within specification?
3. VIH(min) at VCC = 5 V. Does a 3.3 V output meet it, and with how much margin?
4. Total current per port group and per VCC / GND pin. Eight LEDs at 15 mA on D0–D7: within limits?
5. Internal pull-up resistor range. Is it strong enough for an I2C bus at 400 kHz?
6. ADC clock range for full 10-bit resolution. Which prescaler gives a valid ADC clock from 16 MHz?
7. Brown-out levels. Which one keeps a 16 MHz part inside its speed grade?
8. The errata section: what does it say for your silicon revision?

The answer key is not reproduced here. `microcontrollers/references/avr-and-arduino.md` gives the values the plugin uses (per-pin limits, port groups, speed grade, VIH, BOD advice); check each of the learner's answers against the learner's copy of the PDF and the table number they quote.

### 3.5 Exercise: Raspberry Pi Pico (board datasheet)

Document: Raspberry Pi Pico Datasheet (build 03/07/2026), and the Pico W datasheet for comparison.

| # | Question | Answer key |
|---|---|---|
| 1 | Which pin drives the user LED on Pico, and on Pico W? | Pico: GPIO25. Pico W: WL_GPIO0 on the CYW43439 wireless chip, not an RP2040 pin. |
| 2 | What input range does VSYS accept? | 1.8 V to 5.5 V. |
| 3 | What do GPIO23, GPIO24 and GPIO29 do on Pico? | GPIO23 controls the SMPS power-save pin, GPIO24 senses VBUS, GPIO29 (ADC3) measures VSYS/3. |
| 4 | Why may an ADC reading of VSYS disagree with your meter? | ADC_VREF is the filtered 3.3 V SMPS output; the datasheet says its accuracy "isn't great" and that ADC_AVDD will be somewhat noisy. |
| 5 | On Pico W, why can VSYS not be read at any time? | GPIO29 is shared with the wireless SPI clock and GPIO25 (wireless chip select) must be high to enable the VSYS read, so it works only when no SPI transfer is in progress. |
| 6 | What temperature range does the board allow? | −20 °C to 85 °C including self-heating; recommended maximum ambient 70 °C. |

### 3.6 Short form for every new part

Before wiring a new chip or module, the learner fills this table in their notes (or `LEARNING.md`, if they keep one):

| Item | Value and source (document, version, table) |
|---|---|
| Supply: absolute max, recommended range, peak current | |
| Input and output levels against each neighbour | |
| Current per pin, per port, per supply pin | |
| Timing the firmware must respect (reset, start-up, bus timing) | |
| Boot, strapping or reset-state behaviour of the pins used | |
| Application circuit followed, and any deviation with its reason | |
| Errata entries for the peripherals used | |
| Variant, package and temperature grade bought | |

## 4. Electronics track

### E1. Ohm's law, power and the multimeter (L0)

- **Prerequisites:** none.
- **Concepts:** voltage, current, resistance, power (P = V × I = I² × R); series and parallel; meter modes, jacks and fuses; measuring voltage in parallel and current in series.
- **Lab:** A01 (meter first), A02 (LED resistor).
- **Exit criteria:** the A01 table of nominal versus measured values; A02 current within ±10 % of the calculation.
- **Common mistakes:** leaving the red lead in the A jack and then measuring a voltage; measuring resistance in a powered circuit; using the LED's "typical" forward voltage without measuring it.
- **Study:** `electronics-fundamentals/references/passives-and-rlc.md` section 1; `measurement-and-debug.md` section 1.1.

### E2. Dividers, loading and pull-ups (L0)

- **Prerequisites:** E1.
- **Concepts:** divider formula; source impedance; meter input resistance loading a high-value divider; pull-up and pull-down resistors; floating inputs.
- **Lab:** A03 (divider and meter loading), A06 (button with pull-up).
- **Exit criteria:** A03 explanation with numbers that match the measurement within 5 %.
- **Common mistakes:** megohm dividers read with a 10 MΩ meter; a button input without a pull resistor; a divider used as a power supply.
- **Study:** `electronics-fundamentals/references/passives-and-rlc.md` sections 5 and 10.

### E3. Capacitors, RC, filters and RLC (L0–L1)

- **Prerequisites:** E2.
- **Concepts:** τ = R × C; 63.2 % after one τ; 10–90 % rise time = 2.2 τ (ln 9 = 2.197); low-pass corner f = 1 / (2π R C); capacitor types and DC-bias loss; inductors; LC resonance and damping.
- **Lab:** A04 (RC time constant); A12 uses the same physics on the I2C bus. Run the RLC part in the `circuit-simulation` skill before any bench build.
- **Exit criteria:** measured τ within the tolerance band of the parts used.
- **Common mistakes:** electrolytic polarity; ignoring capacitor tolerance (often ±20 % for electrolytics, common practice; read the marking); treating a 10–90 % scope rise time as an I2C (30–70 %) rise time.
- **Study:** `electronics-fundamentals/references/passives-and-rlc.md` sections 2, 4, 6 and 8.

### E4. Diodes, LEDs and inductive kick (L1)

- **Prerequisites:** E3.
- **Concepts:** forward voltage and its spread; reverse leakage; LED current setting; flyback diodes on coils; Schottky versus signal versus rectifier diodes; ESD clamps.
- **Lab:** A14 (transistor switch with flyback). Show the kick without a diode in simulation only, never on the bench with the learner's transistor.
- **Exit criteria:** scope or simulation trace of the coil voltage at turn-off with and without the diode, with the peak values labelled.
- **Common mistakes:** a 1N4007 in a fast switching path; a diode reversed across the coil (a short when the transistor turns on); no diode at all.
- **Study:** `electronics-fundamentals/references/semiconductors.md` sections 1 and 5.

### E5. Transistors as switches (L1)

- **Prerequisites:** E4, F1.
- **Concepts:** BJT saturation and forced beta; MOSFET VGS(th) versus RDS(on) at a stated VGS; gate pull-down so the load stays off during reset; low-side versus high-side switching; power in the switch.
- **Lab:** A14.
- **Exit criteria:** VCE(sat) or VDS measured under load and compared with the datasheet value at the same current and drive; load stays off during reset.
- **Common mistakes:** choosing a MOSFET by its VGS(th); no gate-source resistor; checking pinouts from memory (SOT-23 and TO-92 pinouts differ by maker).
- **Study:** `electronics-fundamentals/references/semiconductors.md` sections 2, 3 and 12.

### E6. Op-amps and comparators (L1–L2)

- **Prerequisites:** E3, E5.
- **Concepts:** virtual short; inverting and non-inverting gain; input common-mode range and output swing on a single supply; gain-bandwidth; comparators with hysteresis.
- **Lab:** A15 (comparator with hysteresis or gain stage).
- **Exit criteria:** measured switching thresholds or gain within 5 % of the calculation, with the calculation shown.
- **Common mistakes:** LM358 on 3.3 V expecting rail-to-rail; an op-amp used as a comparator into logic; no hysteresis on a slow input.
- **Study:** `electronics-fundamentals/references/analog-and-opamps.md` sections 2, 3, 5 and 7; simulate first with `circuit-simulation`.

### E7. Power, regulators and batteries (L2)

- **Prerequisites:** E5, F9 in parallel.
- **Concepts:** power budget (average and peak separately); LDO dissipation and dropout; buck converters; battery capacity and life; Li-ion charging and protection rules.
- **Lab:** A23 (deep sleep and battery life).
- **Exit criteria:** a battery-life estimate built from measured currents, with the formula and every assumption written.
- **Common mistakes:** using the MCU's sleep figure as the board's sleep figure; forgetting regulator quiescent current; charging Li-ion cells without a protection circuit or below 0 °C.
- **Study:** `electronics-fundamentals/references/power-and-batteries.md` sections 1, 2, 6, 7 and 10.

## 5. MCU firmware track

### F1. GPIO, outputs and inputs (L0–L1)

- **Prerequisites:** E1.
- **Concepts:** pin modes; output levels; input with internal pull-up; reading a pin map (D-numbers versus GPIO numbers); the board's own LED and button pins.
- **Lab:** A05 (blink with a banner), A06 (button).
- **Exit criteria:** `[READY] <fw> <version>` banner; button test line `[PASS] button levels 10/10`.
- **Common mistakes:** confusing board labels with GPIO numbers; driving a pin that the board already uses (flash, PSRAM, USB); `while (!Serial);` on a board that must also run without USB.
- **Study:** `microcontrollers` SKILL.md, then the family reference; `embedded-firmware/references/io-patterns.md` section 1.

### F2. Non-blocking timing, debounce and state machines (L1)

- **Prerequisites:** F1, E3.
- **Concepts:** `millis()`-style timers with wrap-safe subtraction; why `delay()` hides events; debouncing by N equal samples; small state machines with an explicit state variable.
- **Lab:** A07 (debounce and count), A08 (non-blocking loop).
- **Exit criteria:** `[PASS] debounce 50/50`; loop time maximum printed and under the stated bound.
- **Common mistakes:** `if (millis() > deadline)`; debouncing with `delay(50)`; counting a key held since boot as a press.
- **Study:** `embedded-firmware/references/io-patterns.md` section 3; `architecture.md` sections 6 and 7.

### F3. Timers and PWM (L1–L2)

- **Prerequisites:** F2, E5 for loads.
- **Concepts:** timer clock, prescaler, compare value; interrupt rate versus output toggle frequency (a pin toggled per interrupt runs at half the interrupt rate); PWM frequency and resolution trade-off.
- **Lab:** A10 (PWM duty measured), A17 (timer interrupt at 1 kHz).
- **Exit criteria:** analyser measurements of frequency and duty within the stated tolerance, plus the calculation that predicted them.
- **Common mistakes:** off-by-one in the compare value; changing a timer the core already uses (`millis()`, `analogWrite()`); expecting crystal accuracy from an RC oscillator.
- **Study:** the timer chapter of the learner's reference manual; `embedded-firmware/references/vendor-sdks.md` for the family.

### F4. Interrupts, `volatile` and atomicity (L2)

- **Prerequisites:** F3.
- **Concepts:** ISR latency; keep ISRs short (capture, flag, return); `volatile` prevents the compiler from caching a value but does not make multi-byte access atomic on an 8-bit CPU (avr-libc `util/atomic.h`); critical sections; ISR-safe RTOS calls.
- **Lab:** A18 (torn reads).
- **Exit criteria:** the failing count before the fix and `[PASS] torn 0/1000000` after it.
- **Common mistakes:** `Serial.print` in an ISR; shared 16- or 32-bit counters read without disabling interrupts on AVR; long work inside the ISR.
- **Study:** `embedded-firmware/references/architecture.md` section 3; `rtos-and-zephyr.md` section 7.

### F5. UART (L1–L2)

- **Prerequisites:** F2.
- **Concepts:** baud rate, frame format, baud error from clock division, idle level, TX/RX crossing, logic levels versus RS-232; receive buffers and overruns.
- **Lab:** A13 (baud error), A19 (ring buffer with host tests).
- **Exit criteria:** bit width measured on the analyser with the error computed; host tests `[PASS] ringbuf` with no `[FAIL]`; a 10,000-byte paste received without loss.
- **Common mistakes:** TX to TX; 5 V UART into a 3.3 V pin; assuming the receive buffer is large.
- **Study:** `electronics-fundamentals/references/digital-interfaces.md` section 5; `embedded-firmware/references/bus-tools.md`.

### F6. I2C and SPI (L1–L2)

- **Prerequisites:** F5, E3.
- **Concepts:** open-drain bus and pull-ups; 7-bit addresses; chip ID registers; Rp(min) and Rp(max); SPI modes (CPOL, CPHA), chip select, bit order; reading a register map.
- **Lab:** A11 (I2C scan and chip ID), A12 (pull-ups and rise time), A20 (SPI device ID).
- **Exit criteria:** chip ID read and matched to the datasheet; rise time table with the 30–70 % values; SPI decode on the analyser in the correct mode.
- **Common mistakes:** 8-bit address notation; stacking module pull-ups; selecting SPI on a sensor that latches its interface (the BME280 disables I2C until power-on reset once CSB is pulled low).
- **Study:** `electronics-fundamentals/references/digital-interfaces.md` sections 3 and 4; `measurement-and-debug.md` section 1.5; `peripherals` references for the device.

### F7. ADC and DMA (L2)

- **Prerequisites:** F4, F6, E6 helps.
- **Concepts:** reference voltage, resolution, counts to millivolts, source impedance and sampling, calibration; DMA moving samples without the CPU; double buffering; checking errata for the peripheral.
- **Lab:** A09 (ADC in millivolts, can start at L1), A21 (ADC with DMA).
- **Exit criteria:** measured error against a meter with an error budget; DMA sample rate counted over 10 s.
- **Common mistakes:** dividing by 1024 or 4096 without knowing the reference; ADC2 on ESP32 parts (Wi-Fi conflict, and erratum ADC-183 for DMA on the ESP32-S3); processing a DMA buffer while it is being filled.
- **Study:** `electronics-fundamentals/references/analog-and-opamps.md` section 12; `embedded-firmware/references/io-patterns.md` section 9.

### F8. RTOS (L2)

- **Prerequisites:** F4.
- **Concepts:** tasks, priorities, queues, notifications, mutexes; one writer per shared datum; stack sizing by measurement; `FromISR` calls in interrupts.
- **Lab:** A22 (producer and consumer).
- **Exit criteria:** `[PASS] queue` with zero drops over 60 s; stack high-water marks printed with at least 25 % free.
- **Common mistakes:** busy loops in high-priority tasks; shared globals without a lock; stacks sized by guess.
- **Study:** `embedded-firmware/references/rtos-and-zephyr.md` sections 1, 2 and 7.

### F9. Low power (L2)

- **Prerequisites:** F8 or F4, E7 in parallel.
- **Concepts:** sleep modes and what stays powered; wake sources; retained memory; board-level leakage (LEDs, regulators, pull-ups, USB bridges); measuring current without burden-voltage errors.
- **Lab:** A23.
- **Exit criteria:** sleep current measured with the method stated; the gap to the chip's datasheet figure explained part by part.
- **Common mistakes:** measuring with a debugger or USB attached; floating inputs in sleep; trusting a meter's µA range through a radio burst.
- **Study:** `electronics-fundamentals/references/measurement-and-debug.md` section 4; `power-and-batteries.md` section 10.

### F10. Robustness and testing (L3)

- **Prerequisites:** F1–F9.
- **Concepts:** outputs safe through reset and flashing; watchdogs and reset cause; wrap-safe time; fault states; storage that survives power cuts; host tests with simulated time; hardware-in-the-loop tests.
- **Lab:** A24 (watchdog and reset cause, can start at L2), A28 (safe outputs), A29 (state machine with time wrap), A30 (power-cut-safe storage).
- **Exit criteria:** each assignment's evidence; a test run that prints only `[PASS]` lines.
- **Common mistakes:** feeding the watchdog from a timer ISR; `now > deadline`; one copy of a settings record.
- **Study:** `embedded-firmware` SKILL.md production rules; `embedded-firmware/references/testing-and-release.md`; `embedded-firmware/references/persistence-and-power-fail.md`; `embedded-firmware/references/io-patterns.md` section 2; `embedded-firmware/references/testing-hil-ci.md`; `embedded-firmware/references/dev-loop.md`.

## 6. PCB track

### P1. Schematic capture (L2)

- **Prerequisites:** M0, E1–E5, F1–F6, and the circuit built and measured on a breadboard.
- **Concepts:** symbols versus footprints; net labels and power flags; reference designators; values with calculations in notes; the MCU minimum circuit; ERC.
- **Lab:** A25 (first schematic).
- **Exit criteria:** ERC with 0 errors; every chosen value has its calculation in a note; review rubric section 5 with no major issue left.
- **Common mistakes:** missing decoupling; unconnected power pins silenced with no-connect flags; strapping pins left floating; no way to program a blank chip.
- **Study:** `microcontrollers` minimum-circuit checklist; `pcb-design/references/design-review-checklist.md` section 2; compare with a template in `kicad-generator/templates/` (for example `ch32v003` for USB-C power and a 3.3 V LDO).

### P2. Footprints and part choice (L2)

- **Prerequisites:** P1.
- **Concepts:** land patterns from the datasheet; KiCad standard library footprints; availability and basic versus extended parts at the assembler; 1:1 print check.
- **Lab:** part of A26.
- **Exit criteria:** every footprint traced to a datasheet drawing or a standard library name; 1:1 print checked with the real parts.
- **Common mistakes:** SOIC-8 narrow versus wide; connector pin 1 mirrored; parts out of stock at order time.
- **Study:** `pcb-design/references/part-selection.md`; `jlcpcb-dfm-assembly.md` sections 11–12.

### P3. Layout (L2)

- **Prerequisites:** P2.
- **Concepts:** floor plan (connectors, antenna, power entry first); one solid ground and return paths; decoupling placement; trace width from current; clearances; silkscreen that helps assembly and debugging.
- **Lab:** A26.
- **Exit criteria:** DRC with 0 errors and 0 unconnected items; review rubric section 6 with no major issue left.
- **Common mistakes:** split ground planes; decoupling capacitors far from the pins; antenna over copper; traces sized by habit.
- **Study:** `pcb-design/references/stackups-and-routing.md` sections 3–6 and 9; `power-and-thermal.md` section 2.

### P4. Design rule check and review (L2)

- **Prerequisites:** P3.
- **Concepts:** setting the fab's rules before routing; reading DRC output; what DRC cannot see (current, thermal, assembly, mains spacing); peer review.
- **Lab:** part of A26 and A27.
- **Exit criteria:** DRC and schematic parity clean; review findings list with each finding closed or accepted with a reason.
- **Common mistakes:** default rules instead of the fab's; silencing violations instead of fixing them.
- **Study:** `pcb-design/references/design-review-checklist.md`; the `board-review` skill.

### P5. Ordering and production files (L2–L3)

- **Prerequisites:** P4.
- **Concepts:** Gerbers and drill files, BOM and CPL, rotations, fiducials, panel versus single, what the fab's preview shows.
- **Lab:** A27.
- **Exit criteria:** fab preview screenshots checked against the board; BOM with every part available on the order date.
- **Common mistakes:** stale Gerbers after a late edit; CPL rotations not checked; ordering before the review.
- **Study:** `pcb-design/references/jlcpcb-dfm-assembly.md` sections 13–14; `kicad-generator/references/production-files.md`.

### P6. Bring-up (L2)

- **Prerequisites:** P5, boards in hand.
- **Concepts:** inspection; rail resistance before power; first power through a current limit; one block at a time; a measurement log.
- **Lab:** A27.
- **Exit criteria:** a bring-up log in the format of `electronics-fundamentals/references/measurement-and-debug.md` section 2.4 with at least eight rows, and a board test sketch printing `[PASS]` per block.
- **Common mistakes:** powering a new board from USB first; testing everything at once; not recording values.
- **Study:** `electronics-fundamentals/references/measurement-and-debug.md` sections 2 and 3.

## 7. IoT track

Detail lives in the `iot-systems` skill; these modules set the order and the evidence.

| Module | Level | Concepts | Lab | Exit criteria |
|---|---|---|---|---|
| I1 Wi-Fi station | L2 | Connect, reconnect with back-off, time from NTP, never block the control loop on the network | Part of A31 | Log shows reconnect after the access point is switched off and on, while a local LED keeps blinking on time |
| I2 MQTT | L2 | Topics, QoS 0/1/2, retained messages, Will message, keep-alive (OASIS MQTT 5.0) | A31 | Retained status and Will message seen with `mosquitto_sub` |
| I3 BLE | L2 | Advertising, GATT services and characteristics, connection versus broadcast, power | A32 | Advertisement data decoded in a phone app and matched to the serial log |
| I4 Security and updates | L3 | Per-unit credentials, TLS, OTA only in a safe state with rollback | Learner's project | `embedded-firmware/references/webui-and-ota.md` rules applied and shown in a review |

## 8. Embedded Linux track

Detail lives in the `embedded-linux` skill.

| Module | Level | Concepts | Lab | Exit criteria |
|---|---|---|---|---|
| X1 Linux on a board | L1–L2 | Shell, SSH, users and groups, packages, logs | Setup on the learner's Raspberry Pi-class board (the learner runs every command) | Learner logs in over SSH and reads `dmesg` for an attached device |
| X2 Hardware from user space | L2 | GPIO through the character device (the sysfs GPIO interface is deprecated, kernel documentation), I2C with i2c-tools, permissions | A33 | Chip ID read from user space; LED driven through the character device |
| X3 Kernel interfaces and services | L3 | Device tree overlays, systemd services, cross-compiling, when to choose Linux over an MCU | Learner's project | A service that starts at boot and survives a sensor unplug, with logs |

## 9. FPGA introduction

Detail lives in `microcontrollers/references/fpga-and-cpld.md`.

| Module | Level | Concepts | Lab | Exit criteria |
|---|---|---|---|---|
| G1 Logic in hardware | L2 | Combinational versus sequential logic, clocks, Verilog modules, simulation before hardware | First half of A34 | Testbench passes in simulation |
| G2 A peripheral in logic | L2–L3 | Counters as clock dividers, a UART transmitter state machine, pin constraints, the open iCE40 flow (Yosys, nextpnr, icepack, iceprog; Project IceStorm) | A34 | Logic analyser decodes the transmitted text at the intended baud rate |

## 10. Corrections to common advice

| Common advice | Correction |
|---|---|
| "An Arduino pin gives 40 mA." | 40 mA is the absolute maximum; design to the DC-characteristics test current and the port-group limits (`microcontrollers/references/avr-and-arduino.md`). |
| "3.3 V boards are 5 V tolerant." | ESP32-S3 inputs allow at most VDD + 0.3 V (module datasheet Table 6-3); ESP32-family and RP2040 pins are not 5 V tolerant (`electronics-fundamentals` defaults). Check each chip. |
| "`volatile` makes ISR variables safe." | It stops the compiler caching the value; multi-byte reads on an 8-bit CPU still tear (avr-libc `util/atomic.h`). Use an atomic block. |
| "Debounce with `delay(50)`." | Blocking hides other events; sample N times on a timer (F2). |
| "4.7 kΩ pull-ups always work for I2C." | Compute Rp(min) and Rp(max) from the bus capacitance and the rise-time limit (TI SLVA689); count the pull-ups already on the modules. |
| "The scope says 1.1 µs, so the I2C rise time fails." | I2C rise time is defined from 30 % to 70 % (0.8473 RC); a default scope rise time is 10–90 % (2.197 RC). Set the scope's reference levels or convert. |
| "Logic-level MOSFET, so it works at 3.3 V." | Read RDS(on) at a VGS your pin can deliver; VGS(th) is measured at a tiny current (`electronics-fundamentals/references/semiconductors.md` section 3). |
| "Split analog and digital ground planes." | Keep one solid ground and separate by placement (`pcb-design` defaults). |
| "Typical value in the table = what my part does." | Typ is not guaranteed. Design with min or max at your conditions (section 3.2). |
| "Use `/sys/class/gpio` on Linux." | The sysfs GPIO ABI is deprecated; new code uses the character device (libgpiod) (kernel documentation). |

## Sources

- Espressif, ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8, https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf (Tables 1-1, 3-1, 6-1, 6-2, 6-3, 6-4, low-power current, section 9 peripheral schematic; exercise 3.3).
- Espressif, ESP32-S3 Series Datasheet v2.2, https://documentation.espressif.com/esp32-s3_datasheet_en.pdf (Tables 2-13, 3-1 to 3-4, Figure 3-1; strapping and timing questions).
- Espressif, ESP32-S3 Series SoC Errata, errata summary and chip revision identification, https://docs.espressif.com/projects/esp-chip-errata/en/latest/esp32s3/02-errata-summary/index.html and https://docs.espressif.com/projects/esp-chip-errata/en/latest/esp32s3/01-chip-identification/index.html (ADC-183, USBOTG-4289, revision markings).
- Espressif, ESP32-S3-DevKitC-1 v1.1 user guide, https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html (RGB LED GPIO38 / GPIO48, LDO, USB-to-UART bridge, GPIO35–37 on octal boards).
- Raspberry Pi, Pico Datasheet (build 03/07/2026), https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf (GPIO23–25, GPIO29, VSYS range, ADC_VREF note, temperature).
- Raspberry Pi, Pico W Datasheet (build 03/07/2026), https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf (WL_GPIO0 LED, GPIO25 / GPIO29 sharing).
- NXP, UM10204 I2C-bus specification Rev. 7.0, https://www.nxp.com/docs/en/user-guide/UM10204.pdf (VIL 0.3 VDD / VIH 0.7 VDD, section 3.1.2; Standard-mode 1 µs rise time).
- Texas Instruments, SLVA689 I2C Bus Pullup Resistor Calculation, https://www.ti.com/lit/an/slva689/slva689.pdf (Rp(min), Rp(max), 0.8473 factor, 30–70 % definition, Table 1).
- Bosch Sensortec, BME280 datasheet rev. 1.24, https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf (CSB latches SPI until power-on reset).
- avr-libc, `<util/atomic.h>`, https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__util__atomic.html (volatile is not atomic on 8-bit AVR).
- Linux kernel documentation, GPIO sysfs interface (v6.4), https://kernel.org/doc/html/v6.4/admin-guide/gpio/sysfs.html (deprecation notice).
- OASIS, MQTT Version 5.0, https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html (QoS levels, Will message, keep-alive).
- YosysHQ, Project IceStorm overview, https://prjicestorm.readthedocs.io/en/latest/overview.html (open iCE40 flow and supported devices).
- Microchip, ATmega8A online datasheet, section 30 Absolute Maximum Ratings, https://onlinedocs.microchip.com/oxy/GUID-80B1922D-872B-40C8-A8A5-0CBE009FD908-en-US-3/GUID-6777C796-75F7-41C7-A232-F830BEC10383.html (wording of the absolute-maximum notice on an AVR datasheet).
- Microchip, ATmega48A/PA/88A/PA/168A/PA/328/P datasheet DS40002061, via https://www.microchip.com/en-us/product/atmega328p (named for exercise 3.4; values not reproduced here).
