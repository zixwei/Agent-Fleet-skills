# Symbols and pin tables

Use this file when you turn a datasheet's pin table into a KiCad symbol, choose pin electrical types so ERC means something, decide what to do with power pins, ground pins, exposed pads and NC pins, add alternate functions to an MCU symbol, fill the fields the plugin's BOM tools read (LCSC, MPN), or check that a symbol and its footprint agree pin for pad. Footprints are in `kicad-library/references/footprints-from-datasheets.md`. Running KiCad 10's ERC and the review detectors is in `board-review/references/automated-checks.md`; the BOM and CPL files in `kicad-generator/references/production-files.md`; symbols inside generated projects in `kicad-generator/references/netlist-dsl.md`; logic levels behind input / output types in `electronics-fundamentals/references/digital-interfaces.md`.

Markers: **(computed)** derived here from the cited numbers; **(common practice)** practice that no cited source states; **(varies)** depends on the part or the sources disagree; **(observed)** seen in KiCad's own output while building this skill.

## Quick rules

- Start from the datasheet's pin table and pinout drawing for the exact package you use; pin numbers differ between packages of the same chip. Never fill a missing pin from memory.
- One row per physical pad: number, name, type. The exposed pad is a pad too: give it a pin (usually GND) with the footprint's pad number, or `lib_check.py --sym` fails the pair.
- Pin numbers must match the footprint's pad numbers exactly (`29`, not `EP`; `A1`, not `a1`).
- Power and ground pins are `power_in`; regulator outputs that feed a rail are `power_out`; programmable MCU pins are `bidirectional`; logic pins follow the datasheet (KLC S4.4).
- Do not hide power pins. A hidden `power_in` pin joins a global net named after the pin on every sheet (KiCad manual); KLC S4.6 allows hidden pins only for power symbols and for no-connect pins kept inside the body.
- A rail fed from a connector, a passive part or anything without a `power_out` pin needs a PWR_FLAG, or ERC reports "Input Power pin not driven by any Output Power pins" (KiCad manual).
- Active-low names use the overbar syntax `~{RESET}`, and drop the maker's `n` or `b` prefix or suffix (KLC S4.7): `RSTb` becomes `~{RST}`.
- Pins on the 100 mil (2.54 mm) grid, all one length: 100 mil for numbers up to two characters, 150 mil for three, at most 300 mil (KLC S4.1).
- Positive supplies on top, grounds at the bottom, inputs left, outputs right, pins grouped by function (KLC S4.2).
- Body: 10 mil (0.254 mm) outline filled with the background colour, centred on the origin, 50 mil text, pin-name offset 20 mil (KLC S3.1, S3.2, S3.3, S3.6).
- Fields: Reference (U, J, R ... per KLC S6.1), Value = symbol name, Footprint (hidden), Datasheet URL (hidden), Description, Keywords, footprint filter ending in `*` with `?` for `-` and `_` (KLC S5.2, S6.2).
- For the plugin's BOM tools add `LCSC` and `MPN` fields; check every LCSC number on its lcsc.com product page before it goes in.
- Several pins on one net (GND × 4): `sym_gen.py` draws separate visible pins; KLC S4.3 prefers KiCad 10's native pin stacks (make them in KiCad 10's symbol editor) and forbids the old trick of overlapping pins.
- Keep NC pins on the symbol as `no_connect` unless the datasheet asks to tie them somewhere; then show them with that duty (KLC S4.5).
- `pdf_pins.py` only proposes a table: review every row against the datasheet; low and medium confidence rows first.
- After writing the symbol, run the pair check and an ERC on a test schematic before using it in a design.

## 1. Procedure

| Step | What to do | Tool |
|---|---|---|
| 1 | Find the pin table ("Pin Functions", "Pin Descriptions", "Pin Definitions") and the pinout drawing for your package. Note the document number and revision. | datasheet |
| 2 | Extract a candidate table, or type it. | `pdf_pins.py --pdf ds.pdf --pages 3-4 --pins 8 --out pins.csv` |
| 3 | Review the CSV: numbers, names, types; fix the low and medium rows; add the exposed pad; add `side` / `group` where the automatic layout is wrong. | editor |
| 4 | Write the symbol into the project library. | `sym_gen.py --pins pins.csv --name PART --out Lib.kicad_sym --footprint Lib:FP --datasheet URL` |
| 5 | Check pins against pads. | `sym_gen.py ... --check-fp Lib.pretty/FP.kicad_mod` or `lib_check.py --fp FP.kicad_mod --sym Lib.kicad_sym --symbol PART` |
| 6 | Open it: `kicad-cli sym export svg` (KiCad 10) and look at the picture; place it on a test sheet and run ERC. | `kicad-cli` |
| 7 | Add `MPN`, `Manufacturer`, `LCSC` once the part is chosen (`pcb-design/references/part-selection.md`). | `sym_gen.py --mpn --lcsc` |

## 2. The pin-table CSV

`sym_gen.py` reads a CSV with a header row. Required: `number`, `name`. Optional: `type`, `side`, `group`, `hidden`, `alternates`, `shape`. Extra columns (`confidence`, `source_line`, `description` from `pdf_pins.py`) are ignored.

```csv
number,name,type,group,alternates
1,~{DCD},input,modem,
2,~{RI}/CLK,input,modem,CLK:output
4,D+,bidirectional,usb,
6,VDD,power_in,power,
10,NC,no_connect,,
16,GPIO.3,bidirectional,gpio,WAKEUP:input
29,GND,power_in,power,
```

(From the Silicon Labs CP2102N QFN28 pin table; pin 29 is the exposed centre pad, which the data sheet lists without a number and the footprint numbers 29.)

Datasheet type letters that `sym_gen.py` accepts:

| Datasheet | KiCad type | Note |
|---|---|---|
| I, IN, DI, AI | input | |
| O, OUT, DO, AO | output | |
| I/O, IO, B | bidirectional | |
| P, PWR, S, supply; G, GND, ground | power_in | TI uses P for supply and G for ground |
| OD, O/D, open drain, OC | open_collector | KiCad's name covers open drain too |
| A, analog | passive | crystal pins, analog references; change to input where ERC should check drive (common practice) |
| Z, O/Z, tri-state | tri_state | |
| NC, N/C, DNC | no_connect | |
| — or empty | inferred from the name (GND, VDD, NC), else unspecified with a warning | TI writes "—" for supply pins of op-amps |

## 3. Pin electrical types and ERC

| Type | Use for | ERC effect (common practice unless noted) |
|---|---|---|
| input | pins that only receive a logic or analog signal | flags an input with nothing driving it |
| output | push-pull outputs | flags two outputs on one net |
| bidirectional | MCU GPIO and other programmable pins (KLC S4.4) | connects to anything |
| tri_state | outputs that can float (bus drivers) | several allowed on one net |
| passive | resistors, capacitors, connectors, crystals, pins with no direction | connects to anything; never drives a power net |
| power_in | supply and ground pins (KLC S4.4) | needs a `power_out` or PWR_FLAG on the net (KiCad manual) |
| power_out | regulator outputs, the output of a power symbol | drives power_in pins; two on one net are flagged |
| open_collector / open_emitter | open drain / open source outputs | several allowed; needs a pull-up |
| no_connect | pins that must stay unconnected | flags any wire to it |
| unspecified | type not known | ERC warns on connections; replace before release |
| free | pins that may connect to anything without checks | rare |

The exact pass / warn / error behaviour comes from the pin conflict map in Schematic Setup; check it there. Connector pins are `passive`, which is why a rail fed from a connector needs a PWR_FLAG (section 4).

Rules from KLC S4.4: supply and ground pins `power_in` or `power_out`; logic pins as the datasheet says; programmable pins `bidirectional`; never combine the inverted pin graphic with an overbar name (double inversion).

## 4. Power pins, PWR_FLAG and hidden pins

- **Hidden power-input pins** are joined by KiCad to a global net with the pin's name (KiCad manual, Power symbols). The manual calls them easy to misuse, not recommended, and kept for old designs. A hidden `VCC` on a 3.3 V part and a hidden `VCC` on a 5 V part end up on one net without a wire on the sheet.
- KLC S4.6 allows hidden pins in two cases only: power-input pins of power symbols, and no-connect pins whose end lies inside or on the body outline. `sym_gen.py` puts hidden no-connect pins inside the body and warns on any other hidden pin.
- **PWR_FLAG**: ERC requires every net with `power_in` pins to have a `power_out` pin; a regulator output counts, a connector pin (passive) does not. Place PWR_FLAG (Power library) on such nets (KiCad manual; Getting Started in KiCad, ERC section). The kicad-generator places one on GND for this reason (`kicad-generator/generator/gen_kicad.py`).
- **Regulator symbols**: input pin `power_in`, output pin `power_out`, so the output rail needs no flag; KLC S4.2 places power-conversion inputs on the left and outputs on the right.
- **Exposed pad**: map it to the ground (or other) pin number the datasheet names. With `sym_gen.py`, add a row `29,GND,power_in`. Leaving it out leaves the pad without a net; the board then has an unconnected heatsink pad and no thermal path.

## 5. Several pins on one net

- KLC S4.3 asks that supply pins (especially GND) be stacked, using the native pin stacks of KiCad 10, and forbids the older workaround of overlapping pins at one location; stacks must never be of type no-connect.
- `sym_gen.py` does not write native stacks: it draws every supply pin as its own visible pin. The symbol is taller and ERC still works; stack them in KiCad 10's symbol editor when the library must follow KLC S4.3.
- In the official library, each pin of a stack still needs its own number; the footprint keeps one pad per number.

## 6. Alternate pin functions

KiCad pins can carry alternate functions, each with its own name, electrical type and graphic style; the user picks one per placed symbol in the Pin Functions tab or the pin's context menu (KiCad manual, Alternate pin functions). Use them for MCU pins with peripheral functions instead of long names like `PA9/USART1_TX/TIM1_CH2`.

`sym_gen.py` reads `alternates` as `NAME:type;NAME2:type` (or `NAME|NAME2`, taking the pin's own type). `pdf_pins.py` splits names at `/` into a name and alternates and marks those rows medium confidence: `I/O` and `TX/RX` stay whole.

KiCad 10 writes them as `(alternate "USART1_TX" output line)` inside the pin; `sym_gen.py` writes the same **(observed)**.

## 7. Layout

| Item | Rule | Source |
|---|---|---|
| Pin grid | connection points on 100 mil (2.54 mm) | KLC S4.1 |
| Pin length | 100 mil up to 2-character numbers, 150 mil for 3, 50 mil steps, max 300 mil, all equal | KLC S4.1 |
| Origin | centred; pins stay on the grid, so even pin counts end half a step off centre | KLC S3.1 |
| Outline | 10 mil, background fill for black-box parts | KLC S3.3 |
| Text | 50 mil; pin names and numbers down to 20 mil for small symbols | KLC S3.2 |
| Pin-name offset | 20 mil preferred, at most 50 mil | KLC S3.6 |
| Grouping | supply top, ground bottom, inputs left, outputs right, functional groups, ports top to bottom | KLC S4.2 |
| Connection points | outside the body | KLC S3.5 |

`sym_gen.py` applies these rules: it sizes the body from the longest pin names (about 1.08 mm per character of 50 mil text, an estimate), keeps one empty grid step between groups, puts groups that have no fixed side on the shorter side (largest group first), and moves top and bottom pins into the gap between the left and right pin names so the body stays compact.

## 8. Fields

| Field | Content | Note |
|---|---|---|
| Reference | prefix: U (IC), J (connector), R, C, L, D, Q, Y (crystal), F, SW, TP ... | KLC S6.1 |
| Value | the symbol name | KLC S6.2 |
| Footprint | `Library:Footprint`, hidden | KLC S6.2; empty for generic symbols |
| Datasheet | URL of the maker's datasheet, hidden; `~` for generic symbols | KLC S6.2 |
| Description (the `Description` field; older files called it `ki_description`) | comma-separated function, then the package (`SOIC-8`) | KLC S6.2 |
| Keywords (`ki_keywords`) | space-separated search words, no words repeated from the description | KLC S6.2 |
| Footprint filter (`ki_fp_filters`) | ends in `*`; `?` for `-` and `_`; exposed pad sizes when needed, e.g. `QFN*1EP*3x3mm*P0.5mm*` | KLC S5.2 |
| MPN, Manufacturer | the exact orderable part | read by the plugin's BOM tools |
| LCSC | `C` + digits, checked on https://www.lcsc.com/product-detail/<C-number>.html | read by `kicad-generator/generator/make_bom.py` and `board-review/scripts/kisexp.py` |

KLC S6.2 allows no custom fields in KiCad's official library (only `KLC_` exception fields). Project libraries are a different case: the plugin's tools look for `LCSC` (also `LCSC Part`, `LCSC Part #`, `JLCPCB Part #` and similar), `MPN` and `Manufacturer`. Keep the LCSC number on the symbol only when the symbol stands for one orderable part; for generic symbols put it on the placed instance (common practice).

## 9. From PDF to CSV

`pdf_pins.py` runs `pdftotext -layout` (poppler-utils), finds header lines with words such as PIN / NAME / NO. / TYPE / I/O / DESCRIPTION, splits rows at runs of two or more spaces and keeps rows with a pin number, a name and usually a type. It knows both TI's name-first tables and number-first tables, expands `3, 9` and `1-3`, keeps one table (the largest, or `--table N`) and picks a package column with `--column N`.

| Pitfall | What happens | What to do |
|---|---|---|
| Several packages in one table (SOIC and QFN columns) | numbers from the first column | `--column 1` for the second package; check against the pinout drawing |
| Exposed pad listed as "EP", "PAD" or "Thermal pad" | row kept as `EP`, low confidence | replace with the footprint's pad number |
| Overbars | lost in text extraction (`RESET` instead of an overlined name) | add `~{...}` from the datasheet's notation |
| Footnote markers | `VCC(1)` | removed automatically; read the footnote |
| Wrapped descriptions | continuation lines | skipped |
| Pins of one supply in one row (`4, 5`) | expanded to two rows | keep both pins (section 5) |
| Bottom-view pinout drawings | numbers are right, positions mirrored | trust the numbers, not the picture |
| Ball names (A1, B12) | ignored by default (they look like pin names such as PA0) | `--bga` |
| Scanned datasheets | no text | OCR first or type the table |

Confidence flags: **high** (header, number, name and a known type), **medium** (type guessed from the name, several number columns, a name split into alternates), **low** (no header, an exposed-pad row, a duplicate number). The tool never adds a missing pin; `--pins N` lists the numbers it did not find.

## 10. Symbol and footprint together

- Every symbol pin number must exist as a pad, and every numbered copper pad needs a pin; `lib_check.py --sym` fails both (pads with the same number, such as an exposed pad and its thermal vias, count once).
- Mechanical pads (shield tabs, mounting pegs) that should stay unconnected get no number (`""`), or `--allow-unmapped MP` when the footprint numbers them.
- KLC S4.5: NC pins stay on the symbol unless they will never be connected and would bloat the symbol; if pins are omitted, the footprint filter must carry the pin count.
- The symbol's Footprint field should name the footprint you checked; `lib_check.py` warns when it names another one.
- Example: the CP2102N symbol from the 28 table rows fails against the QFN28 footprint ("pads without a symbol pin: 29 (exposed pad)"); with row `29,GND,power_in` it passes **(observed)**.

## 11. The KiCad 10 file format

`sym_gen.py` writes what KiCad 10.0 writes (compared with `kicad-cli sym upgrade` output of KiCad 10.0.6; the two differ only in the generator name and the default pin-name offset that KiCad leaves out) **(observed)**:

| Item | KiCad 10 (written by sym_gen.py) | Older files, for reading |
|---|---|---|
| Header | `(kicad_symbol_lib (version 20251024) (generator "boulder_sym_gen") (generator_version "10.0") ...` | `(version 20220914)` and older, no `generator_version` |
| Hidden flag | `(hide yes)` | `hide` token in the pin or effects |
| Description field | `Description` | `ki_description` |
| Empty text | `""` | `~` (KiCad 10 no longer treats `~` as empty, format 20250318) |
| Per symbol | `(exclude_from_sim no) (in_bom yes) (on_board yes) (in_pos_files yes) (duplicate_pin_numbers_are_jumpers no)`, `(embedded_fonts no)` | fewer flags |
| Alternates | `(alternate "NAME" type line)` | the same |

KiCad 10 opens older libraries; older KiCad cannot open one saved by KiCad 10. `sym_gen.py` refuses to add a symbol to a library in an older format: open and save it in KiCad 10 (or `kicad-cli sym upgrade --force Lib.kicad_sym` with KiCad 10's kicad-cli) first. `kicad-cli sym export svg Lib.kicad_sym` is the quickest way to look at a symbol without the GUI.

## 12. Worked example: TI LM358 in SOIC-8

TI SLOS068AB, Table 4-1, D package: 1 OUT1 (O), 2 IN1– (I), 3 IN1+ (I), 4 V– (—), 5 IN2+ (I), 6 IN2– (I), 7 OUT2 (O), 8 V+ (—). Typed as a CSV with ASCII minus signs:

```csv
number,name,type
1,OUT1,O
2,IN1-,I
3,IN1+,I
4,V-,—
5,IN2+,I
6,IN2-,I
7,OUT2,O
8,V+,—
```

```sh
sym_gen.py --pins lm358.csv --name LM358D --out MyParts.kicad_sym \
    --footprint MyParts:SOIC-8_3.9x4.9mm_P1.27mm_TI-D0008A \
    --datasheet https://www.ti.com/lit/ds/symlink/lm358.pdf \
    --description "Dual operational amplifier, SOIC-8" \
    --check-fp MyParts.pretty/SOIC-8_3.9x4.9mm_P1.27mm_TI-D0008A.kicad_mod
```

Result **(observed)**: the two "—" supply pins become `power_in` from their names; V+ goes on top and V– at the bottom, the four inputs on the left, the two outputs on the right; every connection point sits on the 2.54 mm grid; pin length 2.54 mm (one-character numbers); body 15.24 × 12.7 mm; the pair check finds all 8 pins as pads and no pad without a pin.

| Pin | Name | Type | Connection point (mm) | Direction |
|---|---|---|---|---|
| 1 | OUT1 | output | (10.16, 5.08) | right side |
| 2 | IN1- | input | (−10.16, 5.08) | left side |
| 3 | IN1+ | input | (−10.16, 2.54) | left side |
| 4 | V- | power_in | (0, −7.62) | bottom |
| 5 | IN2+ | input | (−10.16, 0) | left side |
| 6 | IN2- | input | (−10.16, −2.54) | left side |
| 7 | OUT2 | output | (10.16, 2.54) | right side |
| 8 | V+ | power_in | (0, 10.16) | top |

(Symbol coordinates have y pointing up.) KiCad's library draws dual op-amps as three units (two amplifiers and a power unit, KLC S3.8); a single-unit symbol like this one is valid and simpler to check, at the cost of a larger box in the schematic.

The CP2102N table from section 2 gives 10 pins on the left, 15 on the right, 2 on top (VDD, VREGIN) and 2 at the bottom (GND, GND exposed pad), body 20.32 × 50.8 mm **(observed)**.

## 13. Generic or fully specified, one unit or several

- **Generic symbols** (resistor, capacitor, connectors, logic families) have no default footprint; the footprint is chosen with the part. **Fully specified symbols** are named after the manufacturer part number and carry their footprint; symbol plus footprint is an "atomic part" (KLC G2.1). The official library wants fully specified symbols except in generic libraries.
- A part sold in several packages needs one symbol per package; pin-compatible packages use a derived symbol (KLC S2.3). Different pinouts in the same package (KLC S2.3 cites three SOT-23-5 versions of one comparator) are different symbols.
- Multi-unit symbols keep shared power pins in a separate power unit (KLC S3.8); single-unit symbols keep power pins with the logic pins.
- `sym_gen.py` writes single-unit, fully specified symbols (one footprint per symbol). Split into units in KiCad's symbol editor when the schematic needs it (common practice).
- For JLCPCB assembly, a fully specified symbol with `MPN` and `LCSC` fields keeps the BOM in one place; generic symbols get those fields on the placed instance (common practice).

## 14. Review checklist and ERC test

Before a new symbol goes into a design:

- [ ] Every pin number and name compared with the datasheet table and the pinout drawing of the package used.
- [ ] Exposed pad present as a pin with the footprint's number.
- [ ] No `unspecified` pins left; supplies `power_in`, regulator outputs `power_out`, GPIO `bidirectional`, open-drain `open_collector`.
- [ ] No hidden pins except no-connect pins inside the body.
- [ ] Active-low names with `~{...}`, maker prefix or suffix removed.
- [ ] Supplies on top, grounds at the bottom, inputs left, outputs right, groups together.
- [ ] Footprint field names the checked footprint; filter ends in `*`.
- [ ] Datasheet URL points at the maker's PDF; MPN and LCSC filled once the part is chosen, LCSC checked on lcsc.com.
- [ ] `lib_check.py --sym` passes against the footprint.
- [ ] `kicad-cli sym export svg` (KiCad 10) output looked at.
- [ ] A test sheet with the symbol, its supplies (power symbols plus PWR_FLAG where needed) and a few connections passes ERC.

ERC from the command line in KiCad 10 (`board-review/references/automated-checks.md` section 5): `kicad-cli sch erc --format json --severity-all --units mm -o erc.json test.kicad_sch`. A fresh symbol that throws "pin not driven" or "conflict" errors on a simple test sheet usually has a wrong pin type.

## 15. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| ERC: "Input Power pin not driven by any Output Power pins" | rail fed by a connector or passive part | PWR_FLAG on the net, or `power_out` on the real source |
| Two rails merged after annotation | hidden power pins with the same name on different parts | unhide them; wire each pin |
| Pad without net in PCB, exposed pad floating | symbol lacks the pad number | add the pin (often GND) |
| "Pin not found" when updating the PCB | pin numbered `EP` but pad numbered `29` (or the reverse) | use the footprint's number in the CSV |
| ERC errors on every MCU pin | GPIO typed as output or input | `bidirectional` (KLC S4.4) |
| ERC error on an open-drain bus | outputs typed `output` | `open_collector` and a pull-up |
| Footprint assignment shows nothing | filter too specific or with literal `-` / `_` | `?` for `-` and `_`, end with `*` (KLC S5.2) |
| Symbol pins off grid in the schematic | pin length 150 mil with origin off grid in a hand edit | regenerate; keep connection points on 2.54 mm |
| `sym_gen.py` says OLD_LIBRARY | the library is in an older KiCad format | save it in KiCad 10 first (Symbol Editor or `kicad-cli sym upgrade --force`) |

## 16. Scripts at a glance

| Task | Command |
|---|---|
| Candidate pin table from pages 3–4, 8 pins expected | `pdf_pins.py --pdf ds.pdf --pages 3-4 --pins 8 --out pins.csv` |
| Second package column of a multi-package table | `pdf_pins.py --pdf ds.pdf --pages 3 --column 1 --out pins.csv` |
| Another table on the same pages | `pdf_pins.py --pdf ds.pdf --pages 5-7 --table 1 --out pins.csv` |
| BGA ball names | `pdf_pins.py --pdf ds.pdf --pages 9-12 --bga --out balls.csv` |
| New symbol in a project library | `sym_gen.py --pins pins.csv --name PART --out Lib.kicad_sym --footprint Lib:FP --datasheet URL` |
| Replace a symbol of the same name | add `--force` |
| Print the symbol block only | `sym_gen.py --pins pins.csv --name PART --print` |
| Write and check against the footprint | add `--check-fp Lib.pretty/FP.kicad_mod` |
| Pair check of existing files | `lib_check.py --fp Lib.pretty/FP.kicad_mod --sym Lib.kicad_sym --symbol PART` |
| A numbered mechanical pad that has no symbol pin | `lib_check.py ... --allow-unmapped MP` |

All three print a readable report, take `--json` for one result object, read their `[sym_gen]`, `[pdf_pins]` or `[lib_check]` section of `boulder.toml`, and exit 0 (ok or warnings), 1 (check failed, or no pin table found) or 2 (usage error, missing pdftotext).

## Corrections to common advice

- "Hide the power pins to keep the symbol clean." The KiCad manual calls hidden power pins easy to misuse and keeps them for old designs only; KLC S4.6 forbids them outside power symbols.
- "Type every pin passive so ERC stays quiet." Then ERC checks nothing; KLC S4.4 asks for power and logic types.
- "Stack the GND pins on top of each other." KLC S4.3 forbids overlapping pins; use KiCad 10 stacks or separate pins.
- "Keep the n / b prefix and add an overbar." KLC S4.7: drop the prefix (`nRESET` becomes `~{RESET}`).
- "A connector pin can drive a power net." A connector pin is passive; ERC wants PWR_FLAG on that net.
- "The datasheet's exposed pad does not need a pin." The footprint numbers it, so the symbol needs a pin with that number or the pad has no net.

## Sources

- https://klc.kicad.org/symbol/s3/s3.1/
- https://klc.kicad.org/symbol/s3/s3.2/
- https://klc.kicad.org/symbol/s3/s3.3/
- https://klc.kicad.org/symbol/s3/s3.6/
- https://klc.kicad.org/symbol/s4/s4.1/
- https://klc.kicad.org/symbol/s4/s4.2/
- https://klc.kicad.org/symbol/s4/s4.3/
- https://klc.kicad.org/symbol/s4/s4.4/
- https://klc.kicad.org/symbol/s4/s4.5/
- https://klc.kicad.org/symbol/s4/s4.6/
- https://klc.kicad.org/symbol/s4/s4.7/
- https://klc.kicad.org/symbol/s5/s5.2/
- https://klc.kicad.org/symbol/s6/s6.1/
- https://klc.kicad.org/symbol/s6/s6.2/
- https://docs.kicad.org/10.0/en/eeschema/eeschema.html
- https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html
- https://docs.kicad.org/9.0/en/eeschema/eeschema.html
- https://dev-docs.kicad.org/en/file-formats/sexpr-intro/index.html
- https://www.silabs.com/documents/public/data-sheets/cp2102n-datasheet.pdf
- https://www.ti.com/lit/ds/symlink/lm358.pdf
