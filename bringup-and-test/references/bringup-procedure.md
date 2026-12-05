# Bring-up procedure

A first power-up in a fixed order, so a fault shows itself at the step that causes it and damages as little as possible. `scripts/bringup_plan.py` writes the board-specific version of this list (rails, probe points, programming route) into `bringup_plan.md` and `bringup_checklist.csv`.

## 1. Before power

- **Paperwork**: the schematic, the board files, the BOM with the assembled part numbers, the assembly report from the board house (parts not placed, substitutions), and the expected input voltage and current.
- **Look** under a magnifier or microscope: missing, rotated or wrong parts (compare markings with the BOM), polarity of diodes, LEDs, electrolytic and tantalum capacitors, pin 1 of every IC, solder bridges on fine-pitch pins and QFN edges, tombstoned passives, flux or balls near high-impedance nodes. Photograph both sides: it is the reference when the second board behaves differently.
- **Resistance of each rail to ground**, unpowered, with the meter in both polarities. Large capacitors charge during the reading, so wait for it to settle. As a rule of thumb, a few ohms or less points to a short, a reversed part or a damaged IC; compare with the other rails and with a second board when there is one. Also measure input to output across each regulator: a regulator shorted input-to-output passes the input voltage to the low-voltage parts.
- **Check the input protection** with the meter's diode test: a reverse-polarity FET or diode in the right direction, the fuse closed.

## 2. First power-up

- Use a **lab supply** with the current limit set low: enough to bring the rails up without firmware (100 mA suits most small logic boards; a board with motors, LEDs or large capacitors needs more for the inrush). Start at the nominal input voltage, or below it for a board that has an under-voltage lockout you want to see work.
- Switch on and **watch the current for two seconds**. A current pinned at the limit means a short or a part in trouble: switch off at once. Find the hot part by touch (careful), a thermal camera, freezer spray, or a drop of isopropyl alcohol that evaporates first on the hot spot; with the board unpowered, injecting a limited current (for example 1 A at 1 V) into the shorted rail and following the heat is a common way to find a shorted capacitor.
- A current far below the expected idle value can mean a regulator that did not start (enable low, under-voltage lockout, missing feedback resistor).
- Record the **idle current** with no firmware: it is the baseline for every later board.

## 3. Rails, in tree order

- Measure each rail at its probe point, from the input down through each regulator: inputs, intermediate rails, the core and I/O rails. A rail inside its band, with no regulator hot to the touch, is the condition to go on.
- For a switching regulator look at the switch node with a scope (10x probe, short ground spring): a steady switching waveform at the expected frequency, or bursts at light load in a pulse-skipping mode. Look at the output ripple with the probe on the output capacitor.
- Check the **sequence** where the parts need one (core before I/O, analog after digital): a scope on two rails at power-on.
- Check every **enable and power-good** line: high when the rail is up.

## 4. Reset, clocks, boot pins

- Reset / enable lines released (high) after power-up; the RC on the reset or enable pin gives a clean edge.
- Crystals: a 10x probe on the output side of the oscillator. The probe adds capacitance and can stop a weak crystal; a firmware clock check (a timer against a known time, a UART at a known baud rate) is the better proof.
- Strapping and boot pins at the right level at reset (ESP32 BOOT pins, STM32 BOOT0, RP2040 QSPI CS): measure them while the chip holds reset if possible. `microcontrollers/scripts/esp32_pincheck.py` checks an ESP32 pin map against the strapping rules; `kicad-generator`'s `firmware_pins.py` writes the board's pin map and runs it.

## 5. Programming and the first firmware

- Program over the board's route (the plan names it per chip): ESP32 ROM download mode over USB or UART, RP2040 / RP2350 BOOTSEL over USB, SWD with a probe for nRF and STM32, the WCH single-wire link for CH32V, ISP for AVR. Read the chip ID before flashing: it proves power, clock, reset and the programming wires in one step.
- The first firmware does one thing at a time: a console print, then each LED, each key, each bus. Use the generated pin header (`firmware/board_pins.h`) so the firmware matches the board.
- **I2C**: a bus scan should show one address per device on the bus; no answer at all usually means missing pull-ups, swapped SDA / SCL or a device without power. **SPI**: read an ID register. **UART**: a loop-back with TX tied to RX.
- Radios: a first test on the bench at short range, with the antenna or a matched load connected (some transmitters can be damaged running into an open port).

## 6. Under load and over the range

- Current in each operating mode (sleep, idle, radio on, outputs on) against the power budget.
- Temperatures of regulators, FETs and drivers at full load after they settle.
- Input voltage at the ends of its range, brown-out behaviour, hot-plugging of connectors the user will plug live.

## 7. Record and close

- Fill in the checklist (`bringup_checklist.csv`, by hand or with `scripts/scpi.py run`), note every rework (part changed, wire added) and why, and move each finding into the design for the next revision (the project's decision log).
- A second and a third board catch assembly faults that one board hides.
