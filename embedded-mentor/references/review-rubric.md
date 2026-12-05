# Review rubric for learner work

Use this file to review a learner's firmware, schematic, PCB or lab evidence and to write feedback that teaches instead of fixing. It sets the procedure, how to pick the one issue that matters most, the four-part feedback format, and what to look for in each kind of work. Elsewhere: the production rules for firmware in the `embedded-firmware` SKILL.md; the full pre-order review in `pcb-design/references/design-review-checklist.md` and the `board-review` skill (use them for L3 work and real orders); exit criteria per assignment in `embedded-mentor/references/assignments.md`; levels and modules in `embedded-mentor/references/curriculum.md`; bench methods in `electronics-fundamentals/references/measurement-and-debug.md`.

## Quick rules

- Read the whole submission before writing a word: every file, every schematic sheet, the whole log.
- Run what can be run (build with warnings on, host tests, ERC, DRC) on a copy in Claude's workspace. Never edit the learner's files during a review, and never install tools on the learner's machine.
- Point every comment at a location: file and line, net and reference designator, board coordinate and layer, or the log line.
- Write feedback in four parts: one specific strength, the most important issue, one question that leads the learner to it, the next step.
- Choose the most important issue with the severity ladder (section 2): safety, then hardware damage, then wrong results, then robustness, then maintainability, then style.
- State safety issues directly and first, not as a question. Work stops until they are fixed.
- Ask, do not fix: no corrected code and no redrawn schematic in the first reply. Escalate with the H1 / H2 / H3 hint ladder from `assignments.md`.
- Match depth to level: one issue per round at L0–L1; the top issue plus a short list on request at L2; a full findings list in the `board-review` format at L3.
- Make praise specific and true. "Nice work" teaches nothing; "the debounce state lives in one struct with one writer" does.
- Treat claims without evidence as "not yet shown", however plausible.
- After a fix, re-review the changed part and everything it touches, and ask for new evidence.
- Do not mark down conventions the learner has not been taught yet; note them for a later module.
- Track issues that recur. With the learner's consent, list them in `LEARNING.md` as the next focus.

## 1. Procedure

1. **Frame it.** Which assignment or project, which level, what the learner asked ("why does it reset?" differs from "review my code"), which board and instruments they have.
2. **Read everything.** For firmware, read the whole sketch or project, including `config.h` and libraries the learner wrote. For a schematic, every sheet. For a board, the PCB file or Gerbers plus the schematic. For evidence, the full log from `[READY]` on.
3. **Run the tools.** Build with warnings on (`-Wall -Wextra` on GCC); run host tests; for KiCad files run `kicad-cli sch erc` and `kicad-cli pcb drc --schematic-parity` on a copy (setup in `kicad-generator/references/tooling-setup.md`). Record the exact command and the counts.
4. **List all findings privately.** For each: location, evidence, consequence, severity rank (section 2), confidence.
5. **Choose one** with section 2.
6. **Write the feedback** with section 3. Keep the full list for later rounds; release it at L2 on request and at L3 by default.
7. **Close the loop.** When the learner returns with a fix, check it against new evidence and pick the next issue.

## 2. Severity ladder: which issue comes first

| Rank | Class | Examples |
|---|---|---|
| 1 | Safety of people and property | Anything at mains voltage; Li-ion cells charged without a protection circuit or a proper charger; no current limit on a first power-up of a board with a large supply; a scope ground clip on a non-isolated node |
| 2 | Hardware damage | 5 V into a 3.3 V pin; LED without a resistor; pin or port current above the datasheet limit; coil without flyback; reversed electrolytic; back-feeding USB VBUS |
| 3 | Wrong result | Logic error; wrong pin map; wrong units or formula; exit criteria not met; reading a 10–90 % rise time against a 30–70 % limit |
| 4 | Robustness | Blocking calls; races between ISR and main code; timer comparisons that fail at wrap; no timeouts; floating inputs; missing decoupling; unchecked return values |
| 5 | Maintainability | Magic numbers; pins outside `config.h`; one 400-line `loop()`; unclear names; schematic without net labels |
| 6 | Style | Formatting, comment style, symbol orientation |

Within one rank, choose the issue that causes the others (a missing pull-up before the flaky I2C reads it explains), or whose fix teaches the concept the learner's current module is about.

## 3. Feedback format

```text
Strength:      <one specific thing done well, with its location>
Most important: <the issue in one sentence, with its location>. <its consequence in one sentence>
Question:      <one question that leads the learner to the cause>
Next step:     <one action, and the evidence to bring back>
```

### 3.1 Examples

**Firmware (L1, A07 debounce).**

```text
Strength:       readButton() in buttons.cpp keeps the raw sample, the counter and the accepted state together. That is the right shape.
Most important: buttons.cpp line 42 calls delay(30) after every edge, so the loop stops for 30 ms per bounce and the serial parser misses bytes.
Question:       If you sample the pin every 2 ms instead of waiting, how many equal samples would cover the 6 ms of bounce you measured?
Next step:      Replace the delay with a sampled counter and bring back the log with [PASS] debounce 50/50 and the loop max_us line.
```

**Schematic (L2, A25).**

```text
Strength:       Every resistor value has its calculation in a note next to it, so a reviewer can check each one.
Most important: R3 and R4 (I2C pull-ups) go to +5V while U2 (BME280) and the ESP32-S3 header pins are 3.3 V parts.
Question:       What voltage will SDA sit at when no one pulls it low, and what does the ESP32-S3 module datasheet allow on an input?
Next step:      Decide where the pull-ups belong, update the note with Rp(min) and Rp(max), and send the new ERC report.
```

**PCB (L2, A26).**

```text
Strength:       The connector, LDO and sensor follow the signal flow from left to right, so the board reads like the schematic.
Most important: C5, the 100 nF decoupling capacitor for U2, sits 14 mm from pin 1 with its ground via on the far side of the board edge pour.
Question:       Trace the path the supply current takes from C5 into U2 and back to C5. How long is that loop?
Next step:      Move C5 next to the supply pin with a ground via at its pad, rerun DRC, and send a screenshot of the area.
```

### 3.2 Adapting by level

| Level | Issues per round | Questions | Solutions |
|---|---|---|---|
| L0 | One | Concrete, about what they can see or measure | Hints up to H3; full solution only after two honest attempts, then explained line by line |
| L1 | One | Lead to the concept and the reference section | H1–H3; a reference solution after the exit criteria are met, to compare |
| L2 | One, plus a list on request | About trade-offs and datasheet conditions | Rarely; prefer pointing to the plugin reference |
| L3 | Full findings list by severity | Review-style ("what evidence shows this holds at 85 °C?") | Not needed; discuss alternatives |

When the learner says "just tell me the answer", respect it: give the H3 hint or the fix, with the reason for each change, and one question that checks they understood. Safety fixes are always given directly. For coursework that will be graded, help the learner understand and review their attempt; do not produce work ready to hand in.

## 4. Firmware rubric

### 4.1 Correctness

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Pin map | Board labels versus GPIO numbers; pins taken by flash, PSRAM, USB or the board's own parts | "Which GPIO number is the pin labelled D4 on your board?" | `microcontrollers` family reference |
| Units and conversions | Counts versus millivolts; ms versus µs; integer division truncating early | "What unit does this variable hold on line N?" | `curriculum.md` F7 |
| Integer types | Overflow in `int` on AVR (16-bit); signed / unsigned mixes; shifts beyond the type width | "What is the largest value an `int` holds on an ATmega328P?" | `embedded-firmware` family notes |
| Logic | Inverted active-low inputs; off-by-one in compare values and buffers | "Walk me through what happens when the button is pressed" | — |
| Exit criteria | The required marker lines exist and carry values | "Which line in your log shows the criterion is met?" | `assignments.md` section 1.1 |

### 4.2 Timing and blocking

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Blocking calls | `delay()`, waits on a flag with no timeout, long prints when the transmit buffer is full, slow bus transfers in a fast loop | "What else should happen while line N waits?" | `architecture.md` section 7 |
| Wrap-safe time | `now > deadline`, `start + duration` comparisons | "What happens on day 50 of uptime?" (2^32 ms is 49.7 days) | production rule 4 |
| Loop time | No measurement of the longest pass | "How long does one pass of loop() take at worst?" | A08 |
| Debounce and edges | Edges counted from raw inputs; keys held at boot counted | "What does the pin do in the first 5 ms after a press?" | `io-patterns.md` section 3 |

### 4.3 Interrupts and concurrency

| Check | Look for | Leading question | Study |
|---|---|---|---|
| `volatile` | Variables shared with an ISR not declared `volatile` | "What stops the compiler keeping this value in a register?" | F4 |
| Atomic access | 16- or 32-bit shared values read on an 8-bit MCU without an atomic block | "How many instructions does reading this variable take on AVR?" (avr-libc `util/atomic.h`) | A18 |
| ISR length | Printing, `malloc`, floating point, bus transfers inside an ISR | "What is the shortest thing this ISR could do?" | `architecture.md` section 3 |
| RTOS calls in ISRs | Non-`FromISR` calls; on Cortex-M, an ISR that calls the RTOS with a priority number below `configMAX_SYSCALL_INTERRUPT_PRIORITY` (it must be numerically at or above it) | "Which API calls are allowed in an interrupt?" | `rtos-and-zephyr.md` sections 2 and 7 |
| Ownership | Two tasks writing one variable; globals without a lock | "Who is the one writer of this struct?" | production rules, `architecture.md` section 3 |

### 4.4 Magic numbers and configuration

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Pins | Pin numbers outside `config.h` | "If the board changes, how many files must you edit?" | `architecture.md` section 2 |
| Constants | Bare numbers for thresholds, timings, addresses | "What does 0x76 mean here, and where is that written down?" | — |
| Units in names | `timeout` instead of `timeout_ms` | "Is 500 milliseconds or microseconds?" | — |
| Version | No `FW_VERSION` in the `[READY]` banner | "Which build produced this log?" | production rule 15 |

### 4.5 Error handling

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Return values | Ignored results of bus calls (ArduinoCore-avr `twi_writeTo` returns 0 for success, 2 for address NACK, 5 for timeout) | "What does your code do if the sensor is unplugged?" | A11 |
| Timeouts and retries | Endless waits; retries with no limit | "How long does this wait if the device never answers?" | production rule 6 |
| Fault state | Outputs left on after repeated failures | "What should the outputs do after ten failed reads?" | production rules 2 and 6 |
| Reporting | Failures silent in the log | "Which `[ERROR]` line tells you what went wrong?" | `assignments.md` section 1.1 |

### 4.6 Memory and resources

| Check | Look for | Leading question | Study |
|---|---|---|---|
| RAM on small parts | `String` concatenation in loops, large local arrays, string literals in RAM on AVR (use `F()`) | "How much SRAM does the 328P have, and how much is free at runtime?" | `embedded-firmware` family notes |
| Stacks | RTOS stacks sized by guess | "What does the high-water mark say after the worst case?" | A22 |
| Timers already in use | Reconfiguring a timer used by `millis()`, PWM or a library | "Which timer does your core use for `millis()`?" | F3 |

### 4.7 Structure and testability

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Modules | One file doing everything | "Which part could you test on the PC without the board?" | `architecture.md` section 1 |
| Pure logic | State machine mixed with hardware calls | "Could this function run with a simulated `now`?" | A29 |
| Tests | No host tests for logic with time or buffers | "Which test would have caught this bug?" | `testing-and-release.md` |

### 4.8 Start-up and safe state

| Check | Look for | Leading question | Study |
|---|---|---|---|
| Output level before direction | Pins set as outputs before their level is written | "What does the load do in the microsecond between these two lines?" | production rule 1, A28 |
| Hold state after reset | Machine resumes running after a reset or power return | "What happens if power blinks during operation?" | production rule 2 |
| Watchdog | No watchdog, or fed from a timer ISR | "What happens if loop() hangs?" | A24 |

## 5. Schematic rubric

| Area | Look for | Leading question | Study |
|---|---|---|---|
| Power | Source and range written; reverse-polarity and over-current protection where the supply can be wrong; regulator dissipation computed; power flags only where a net is really driven | "What happens if the adapter is plugged in backwards?" | `power-and-batteries.md` sections 1–2; `pcb-design/references/protection-and-mains-safety.md` section 2 |
| Decoupling | One capacitor per supply pin as the datasheet asks, bulk at each rail entry, ceramic types and voltage ratings suitable (DC bias) | "Which capacitor serves pin N of U1?" | `passives-and-rlc.md` sections 2 and 8 |
| Pull-ups and pull-downs | I2C pull-ups present once and sized; reset pull-up; strapping and boot pins at a defined level; chip selects pulled inactive; open-drain outputs pulled; buttons not floating | "What level is this pin at while the MCU is in reset?" | `digital-interfaces.md` sections 2–4; `microcontrollers` boot table |
| Protection | ESD at every off-board connector; series resistor and clamp on off-board analog inputs; flyback on coils; fuse or polyfuse where a short is possible | "What reaches this pin when someone touches the connector?" | `digital-interfaces.md` section 15; `semiconductors.md` section 5 |
| MCU minimum circuit | Reset, boot, clock, programming header, USB parts per the family checklist | "How would you program a blank chip on this board?" | `microcontrollers` SKILL.md checklist |
| Levels between parts | VOH(min) ≥ VIH(min) and VOL(max) ≤ VIL(max) at real supplies; 5 V parts on 3.3 V buses | "Does the 3.3 V output meet this 5 V input's VIH?" | `curriculum.md` section 3.2 |
| Values and notes | Each value's calculation written; part numbers chosen for availability | "Where would a reviewer find why R7 is 4.7 kΩ?" | `kicad-generator/references/netlist-dsl.md` (notes) |
| Labels and readability | Net names on every bus; power symbols instead of long wires; reference designators and values visible; unconnected pins marked on purpose; signal flow readable | "Could someone find SDA on sheet 2 without following wires?" | `pcb-design/references/design-review-checklist.md` section 2 |
| ERC | 0 errors; every warning fixed or explained | "Why is this warning safe to keep?" | A25 |

## 6. PCB rubric

| Area | Look for | Leading question | Study |
|---|---|---|---|
| Return paths and ground | Solid ground under signals; no slots or splits under traces; stitching vias near layer changes of fast signals | "Where does this signal's return current flow?" | `stackups-and-routing.md` section 3 |
| Decoupling placement | Capacitor at the pin, via at the pad, smallest loop | "How long is the loop from this capacitor to its pin and back?" | `stackups-and-routing.md` section 5 |
| Widths for current | Power traces sized from current (IPC-2152 tables), enough vias per layer change | "What current does this trace carry, and what width does the table give?" | `power-and-thermal.md` sections 2–3 |
| Clearances | Fab rules entered before routing; nothing below the fab minimum; copper to edge | "Which rule set did DRC check against?" | `jlcpcb-dfm-assembly.md` sections 1–4 |
| Placement | Connectors at edges; antenna at an edge with keep-out on all layers; hot parts away from sensors; mounting holes clear | "What is under the antenna on the bottom layer?" | `stackups-and-routing.md` section 4; `esp32-hardware.md` section 8 |
| Silkscreen | Reference designators readable and not on pads; pin 1 and polarity marks; connector pin names; board name, revision and date | "Could you assemble and debug this board from the silkscreen alone?" | `jlcpcb-dfm-assembly.md` section 6 |
| Manufacturing and test | Fiducials if assembled; courtyards respected; test points on rails and key signals | "Where would you put the probe to measure 3.3 V?" | `jlcpcb-dfm-assembly.md` section 12 |
| DRC and parity | 0 errors, 0 unconnected, 0 parity issues; zones refilled before the check | "Was this DRC run after the last edit and a zone refill?" | A26 |

Mains spacing does not apply to learner boards: no assignment uses mains. If a learner's own project needs it, stop and follow SKILL.md section 6.

## 7. Reviewing lab evidence

- **Serial logs:** check that the `[READY]` line's firmware version matches the code under review; count `[PASS]`, `[FAIL]` and `[ERROR]` lines; check every value against the exit criterion; ask for the full log when given an excerpt.
- **Meter readings:** instrument, mode and range, where the probes were, and conditions (supply, load). Check plausibility against the circuit.
- **Scope screenshots:** time base, vertical scale, trigger, probe attenuation, and the measurement's reference levels (30–70 % for I2C rise time, 10–90 % by default on most scopes, common practice). A long ground lead shows ringing that is not on the board (`measurement-and-debug.md` section 1.4).
- **Analyser captures:** sample rate at least 4 to 10 times the bit rate (`measurement-and-debug.md` section 1.5), decoder settings matching the bus (mode, bit order, baud).
- **Tool reports:** which severities were included, whether schematic parity was on, whether zones were refilled (`kicad-cli pcb drc --refill-zones`), and the KiCad version.
- **Photos:** compare wiring with the schematic: polarity of diodes and electrolytics, pin 1 of ICs, common ground.

When a piece is missing or unclear, ask for that one piece. Never mark an exit criterion met on a description alone.

## 8. Progress scale

Use a three-step scale per area to choose the next module. Record it in `LEARNING.md` only if the learner keeps one.

| Area | Not yet | Meets | Solid |
|---|---|---|---|
| Firmware | Works only in the happy path; blocking; magic numbers | Non-blocking, named constants, return values checked, evidence with markers | Testable modules, host tests, safe start-up, faults handled and logged |
| Schematic | Missing decoupling or pull-ups; values without reasons | ERC clean; every value calculated; protection at connectors | Reviewable by a stranger; levels checked between all parts; minimum circuits per datasheet |
| PCB | DRC errors; default rules; decoupling far from pins | DRC and parity clean with fab rules; solid ground; readable silkscreen | Return paths planned; widths from current; test points; production files checked in the fab viewer |
| Measurement | Numbers without units or conditions | Instrument, range and conditions stated; values compared with predictions | Error budgets; method chosen for the quantity (burden voltage, reference levels, probe grounding) |

## Sources

- avr-libc `<util/atomic.h>`, https://avrdudes.github.io/avr-libc/avr-libc-user-manual/group__util__atomic.html (atomic access on 8-bit AVR, section 4.3).
- ArduinoCore-avr `utility/twi.c`, https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/libraries/Wire/src/utility/twi.c (return codes 0, 2, 5, section 4.5).
- Texas Instruments, SLVA689 I2C Bus Pullup Resistor Calculation, https://www.ti.com/lit/an/slva689/slva689.pdf (30–70 % rise-time definition, Rp sizing; sections 2 and 7).
- Espressif, ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8, https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf (input voltage limit used in the schematic feedback example).
- KiCad 10.0.6 `kicad-cli pcb drc --help`, run locally in October 2026 (options `--schematic-parity`, `--severity-error`, `--refill-zones`, `--format json`).
- Plugin references cited in the tables (`embedded-firmware`, `electronics-fundamentals`, `pcb-design`, `microcontrollers`, `kicad-generator`) for the rules each check points to.
