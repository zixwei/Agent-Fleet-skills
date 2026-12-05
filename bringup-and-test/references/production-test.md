# Production test

What every unit goes through after assembly, so a bad unit is found at the factory and not by the customer. The aim is to cover each assembly fault the process can make with a test that fails on it.

## 1. What to test

| Level | Finds | How |
|---|---|---|
| Automated optical inspection (AOI), X-ray for BGA / QFN | missing, rotated, wrong or misaligned parts; bridges; solder joints under the body | at the assembly house (ask what they include) |
| Power and shorts | shorted rails, reversed parts, wrong regulators | rail resistance unpowered, current-limited power-up, rail voltages |
| Programming | dead MCU, clock, reset, programming wires | read the chip ID, flash, verify |
| Functional self-test | each interface and peripheral | firmware test mode reporting `[PASS]` / `[FAIL]` per function on the console |
| Board-level function | connectors, LEDs, keys, relays, radios | operator checks, loop-back plugs, a reference radio |
| Calibration and provisioning | per-unit values and identity | ADC offsets, serial number, keys, certificates, MAC labels |

Write the test list from the schematic: every net that the assembly can get wrong should change the result of some test. Parts the functional test cannot see (a TVS diode, a decoupling capacitor, a pull-up on an unused line) are covered by AOI or not at all; know which.

## 2. Test points and access

- A test point on each rail, ground, the programming and console pins, and each signal the test must drive or read. In generated boards: the `TestPoints` block.
- Common practice for spring probes (check the probe data sheet): round pads of about 1 mm or more, centres 2.54 mm (100 mil) apart or more for standard probes, all on one side when possible, a few millimetres from the board edge and from tall parts, and not covered by solder mask or silkscreen.
- Through-hole connector pins are good probe points from the solder side. Vias can be probed when they are untented, but they make poorer contacts than pads.
- `scripts/testjig.py` lists the probe points of a KiCad board and warns about small pads, close probes, probes near the edge and pads on the other side.

## 3. Fixtures

- **Bed of nails** (probes from below, the board pressed down by a lid or a lever): the usual fixture for production. The plate holds receptacles; the probes sit in them and can be swapped when worn. Alignment pins in the board's mounting holes (or tooling holes) locate the board.
- **Clamshell** (probes from both sides) when test points are on both sides.
- **Edge or cable test**: the board's own connectors carry everything the test needs (programming, console, power). Cheapest when the product has a debug connector anyway.
- **Pogo programming clip / Tag-Connect**: a hand-held cable on a footprint of pads; fine for programming small batches.
- `scripts/testjig.py` writes a plate drawing (DXF for a CNC or laser cutter, OpenSCAD for a 3D-printed plate). Take the receptacle hole and the alignment pin size from the parts you buy; a printed plate is fine for prototypes and small batches, a milled plate (FR4, POM, aluminium with an insulating top) lasts longer.

## 4. Programming and provisioning

- Program the bootloader and application in one step per unit, then verify (read back or check a CRC). Lock debug ports and write security fuses only after the unit passes, and only in production firmware builds (ESP32 flash encryption and secure boot, nRF APPROTECT, STM32 RDP): these are often one-way.
- **Identity**: a serial number per unit (from a counter, printed on a label), the factory MAC or chip ID read from the device and stored with it.
- **Secrets** (device keys, certificates, Wi-Fi or cloud credentials): generated or fetched by a provisioning tool from a secure store, written to the device, and never stored in the test sequence, the log or the repository. `iot-systems/references/security-and-provisioning.md` covers the flows.

## 5. The test station

- `scripts/factory_test.py` runs a sequence per unit (supply, measurements with limits, flashing, serial self-test, captured values, operator checks), stops at the first failure, switches the supply off and logs a JSON file per unit plus a row in `results.csv`.
- `scripts/scpi.py` drives the bench supply and meter; any SCPI-1999 instrument works, others through a command profile.
- Limits come from the bring-up of several good boards plus margin, not from one board.
- Log every unit, passed or failed: serial number, date, operator, firmware version, every measured value. The log is the yield record and the first place to look when a field return comes back.

## 6. Yield and feedback

- Sort failures by step: a step that fails often points at one cause (a part, a footprint, a process). Fix the cause in the design or the process, then tighten the test.
- Keep a few failed boards for analysis rather than reworking every one at once.
- First article: test the first units of a new batch completely, by hand if needed, before the rest of the batch goes through the station.
