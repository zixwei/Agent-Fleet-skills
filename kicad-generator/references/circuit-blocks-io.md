# Circuit blocks: industrial I/O

The circuit blocks for opto-isolated inputs, relay and MOSFET low-side outputs, 4–20 mA inputs and the TXS0108E level shifter. How a project creates, wires and places a block, the quick rules and the index of all blocks: `kicad-generator/references/circuit-blocks.md`. Sections keep their numbers from that index. Code: `kicad-generator/generator/blocks/`; part numbers: `kicad-generator/generator/blocks/parts_catalog.json`.

## 12. OptoInput

N opto-isolated digital inputs for 12–24 V field signals.

| Role (per channel) | Part | Notes |
|---|---|---|
| J | KF2EDGR-3.81-2P pluggable terminal, LCSC C441182, plug C440858 (loose part) | 1 IN+, 2 IN−; `connector=False` leaves it out |
| RA, RB | 2 × 2.2 kΩ 0805 in series, LCSC C17520 | 24 V: IF = (24 − 1.2) / 4.4 kΩ = 5.2 mA, 59 mW per resistor; 12 V: 2.5 mA (computed) |
| DR | 1N4148W across the LED, LCSC C81598 | keeps reverse voltage far below the LED's 6 V limit |
| CF | 100 nF across the LED | τ about 0.44 ms with 4.4 kΩ (computed) |
| U | LTV-817S-TA1-C (Lite-On), rank C, LCSC C109227 | CTR 200–400 % at IF 5 mA, 5000 Vrms isolation; pins 1 anode, 2 cathode, 3 emitter, 4 collector (as on the plugin's earlier boards; the data sheet text had no pin drawing) |
| RPU | 10 kΩ to `vio` | output low = input on |

- At 5 mA and CTR ≥ 200 % the transistor sinks ≥ 10 mA against the 0.33 mA pull-up (computed margin about 30×); at 12 V (2.5 mA) the margin shrinks, CTR being specified only at 5 mA.
- `copper()` puts a keep-out on every copper layer between the optocoupler's pad rows. Keep field copper (terminal, resistors, diode) on one side and logic on the other; inputs from mains-powered equipment need 6 mm between them.
- Local frame: channel 0 at y = 0, channels `pitch` (11.2 mm) apart along +y, terminal at x = 0 with its wire entry towards −x.

## 13. LowSideOut

N low-side MOSFET outputs: relays (`kind='relay'`) or external loads such as valves and solenoids (`kind='load'`).

| Role (per channel) | Part | Notes |
|---|---|---|
| Q | AO3400A (AOS), N-channel 30 V, SOT-23, LCSC C20917 | RDS(on) ≤ 48 mΩ at VGS 2.5 V, so a 3.3 V gate is enough; 1 G, 2 S, 3 D |
| RG, RPD | 1 kΩ series, 100 kΩ pull-down | off while the MCU boots; gate high = on |
| DF | relay: 1N4148W across the coil; load: SS34 (MDD, 3 A 40 V, LCSC C8678) across the terminal | flyback; a plain diode slows relay release |
| K (relay) | Omron G5NB-1A-E DC12 (C225714) or DC5 (`coil=5`, C48746) | coil 16.7 mA / 40 mA; contacts 5 A 250 VAC, 3 A 30 VDC resistive; pads A1 / A2 coil, 13 / 14 contact (KiCad pad names) |
| J | relay: KF301-5.0-2P screw terminal (C474881); load: KF2EDGR-3.81-2P pluggable (C441182) with +V on pin 1 | |
| LED, RL (`led=True`) | green 0805 + 2.2 kΩ (LCSC C17520) across the coil or load | 45 mW in the 0805 at 12 V, 77 mW at 15 V (computed); about 1.4 mA, dim, on a 5 V coil |

- `vplus` defaults to `+12V`, or `+5V` for `coil=5` relays; pass the board's rail name.
- Omron gives 6.0 mm creepage and clearance coil to contact. The block's layout keeps no such spacing: for mains on the contacts add the gap and a slot (`pcb-design/references/protection-and-mains-safety.md`).
- `block.net_classes` suggests a `Load` class for the drain nets (0.6 mm: it enters a SOT-23 pad; 2.24 A by IPC-2221 at 1 oz, 20 °C rise, so 2 A per load at most).

## 14. CurrentLoop

N 4–20 mA inputs into ADC pins (loop − on board GND, not isolated).

| Role (per channel) | Part | Notes |
|---|---|---|
| J | KF2EDGR-3.81-2P, plug C440858 | 1 LOOP+, 2 LOOP− |
| DT | SMAJ28A, LCSC C148227 | breakdown 31.1–34.4 V, above a 24 V field supply (TI SSZTA14) |
| F | 50 mA hold, 60 V PTC 0805 (TECHFUSE SMD0805-005-60V), LCSC C6851462 | ahead of the shunt |
| RSH | 120 Ω 1 % 0805, LCSC C17437 | ADI CN-0336: 4–20 mA = 0.48–2.40 V; 21 mA = 2.52 V (computed) |
| DR | 1N4148W anti-parallel across RSH | reversed loop wiring |
| RF, CF | 10 kΩ + 100 nF | fc about 160 Hz (computed). RF limits the current into the ADC pin's clamp while a 24 V supply wired onto the input trips the PTC: the shunt node sits near 22 V (computed, PTC about 12 Ω cold), so 10 kΩ lets about 2 mA through; the 1 kΩ used up to 0.12.0 let about 18 mA through, above the ±5 mA injected-current limit of common MCUs (check `IINJ` in the MCU data sheet). The 100 nF at the pin holds the charge for the ADC's sampling capacitor |

- Firmware: below 3.6 mA = broken loop, above 21 mA = fault high (NAMUR-style levels cited in TI TIDU414). Calibrate the 1 % shunt in firmware or fit a 0.1 % part.
- A field supply wired onto the input drives up to 200 mA (4.8 W in 120 Ω, computed) until the PTC trips; TI SLVAF40 measured seconds of overload in a PTC design. Replace the shunt after such a fault or use an active limiter (TI TPS26610).

## 15. LevelShifter8

8-bit auto-direction level shifter: TI TXS0108EPWR (SCES642L), TSSOP-20, LCSC C17206.

| Role | Part | Notes |
|---|---|---|
| U | TXS0108EPWR | pins 1 A1, 2 VCCA, 3–9 A2–A8, 10 OE, 11 GND, 12–18 B8–B2, 19 VCCB, 20 B1 |
| CA, CB | 100 nF at VCCA and VCCB | |
| ROE | 10 kΩ OE pull-down | OE low = all I/O high impedance |

- VCCA 1.4–3.6 V ≤ VCCB 1.65–5.5 V; OE is referenced to VCCA: raise it from the MCU only after both rails are stable.
- `copper()` runs VCCA (pin 2) and VCCB (pin 19) out of the 0.65 mm pin row as 0.3 mm stubs to a via just past the pad end: supply classes wider than about 0.45 mm cannot enter these pads, and without the stubs the autorouter sometimes left a supply pin open.
- Push-pull to about 100 Mbit/s, open drain only to 0.8–1.2 Mbit/s. Internal 4 kΩ pull-ups while high: no pull-downs, LEDs or heavy loads on its pins, and keep traces short (a reflection longer than the one-shot can make it oscillate).
- For I2C with several devices, long wires or lines with their own pull-ups, use BSS138 shifters (the `ServoBank` circuit, NXP AN10441) instead: practice, not a TI statement.

## 15a. TestPoints

Copper test pads for bring-up probes and the production test jig: one KiCad `TestPoint_Pad_D1.0mm` / `D1.5mm` (default) / `D2.0mm` per net, references TP<n>, in the schematic (so ERC, the netlist and parity see them) and in the BOM files as nothing to buy.

```python
tp=blocks.TestPoints('TP', REFS, nets=['+12V', '+5V', '+3V3', 'GND', 'UART_TX', 'UART_RX'], size=1.5)   # REFS needs TP=1
```

- Default layout: a row at 2.54 mm pitch; place single pads with PLACE entries, on the side the jig probes (`'B'` for the bottom). Keep them at least 2.54 mm apart, 3 mm from the board edge and clear of tall parts (common spring-probe practice; check the probe data sheet).
- `build.sh` runs `bringup-and-test/scripts/testjig.py` on the board when it has test points: `<out>/jig/` gets the probe table, SVG / DXF drawings and an OpenSCAD plate, with warnings for small pads, close probes and probes near the edge. `bringup_plan.py` probes each rail at its test point first.

## Sources

- https://datasheet.lcsc.com/datasheet/pdf/9ee634772e765f142c2d3c612c5a386f.pdf?productCode=C109227 (Lite-On LTV-817 data sheet DS70-2012-0050, LCSC copy)
- https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5nb.pdf
- https://www.analog.com/media/en/reference-design-documentation/reference-designs/CN0336.pdf
- https://www.ti.com/lit/pdf/sszta14
- https://www.ti.com/lit/pdf/slvaf40
- https://www.ti.com/lit/pdf/tidu414
- https://www.ti.com/lit/ds/symlink/txs0108e.pdf (SCES642L)
