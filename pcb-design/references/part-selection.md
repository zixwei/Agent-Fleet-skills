# Part selection for JLCPCB / LCSC assembly

Use this file when you choose parts and footprints for a board that JLCPCB will assemble from LCSC stock, or when you review a BOM. Prices are as of October 2026, recheck before quoting.

Markers: **(varies)** depends on an option or the sources contradict each other; **(common practice)** general engineering practice not taken from JLCPCB or Espressif pages.

## 1. Selection procedure

Run this for every BOM line:

1. **Write the requirement**: value, tolerance, voltage, current or power, temperature range, and the package limits set by the assembly tier and by hand rework.
2. **Search the JLCPCB parts library or LCSC**, filtered by package and in-stock. Prefer Basic, then Preferred Extended, then Extended (section 2).
3. **Check stock** against quantity per board × number of boards, with margin for attrition (common practice).
4. **Check lifecycle**: active parts only for a new design; avoid parts marked not recommended for new designs or end of life (common practice).
5. **Match the footprint** to a KiCad standard-library footprint and compare it with the datasheet package drawing (section 4).
6. **Verify the LCSC number** on the product page (section 8). Never write an LCSC number from memory.
7. **Record the part** in the part table (section 9).
8. For critical or unusual parts, note a second source (common practice).

## 2. Basic, Preferred Extended and Extended parts

| Part class | Economic PCBA feeder fee | Standard PCBA feeder fee |
|---|---|---|
| Basic | free | $1.53 per feeder |
| Preferred Extended | free | $1.53 per feeder |
| Extended | $3.07 per unique part | $1.53 per feeder |

Fees as of October 2026, recheck before quoting. An older JLCPCB FAQ gives $3 per Extended part; use the price page value.

Rules:

- Use Basic parts for resistors and capacitors wherever the value allows. If a neighbouring Basic value works within the circuit's tolerance, take it (common practice).
- Consolidate values. On Economic, every unique Extended part type adds a fee; on Standard, every unique part type of any class adds one.
- Accept Extended parts where the function needs them (the ESP32 module, a specific regulator, the USB-C receptacle) and count them when you quote.
- The Basic list changes over time; recheck the class of each part at order time (common practice).

## 3. Stock, lifecycle and sourcing

- JLCPCB assembles from its own parts stock. The LCSC page shows LCSC's stock; the JLCPCB parts library shows what assembly can use. Check the JLCPCB figure (common practice).
- BOM lines that do not match a library part are **left unpopulated** without blocking the order.
- If a part is not in stock:

| Route | Facts |
|---|---|
| Pre-order | Buys the part into your private library. Final price confirmed within 48 h. Usable only for JLCPCB assembly; no pickup. |
| Global Sourcing | For parts not in the library. 1–3 business-day review, 9–20 business days purchasing, non-cancellable. Duties of 3–30 % on modules, relays and cables; $20 per part type inspection for connectors, switches, fuses and batteries (as of October 2026, recheck before quoting). |
| Consignment | Send your own parts into JLCPCB stock. |

- Start pre-order or Global Sourcing early: 9–20 business days can dominate the schedule.
- Note moisture-sensitive parts in the table. The ESP32-S3 module is MSL 3 with a 168 h floor life and must see a single reflow.

## 4. Footprints: stay with KiCad's standard library

- Use KiCad standard-library footprints: `Resistor_SMD:R_0805_2012Metric`, `Capacitor_SMD:C_0805_2012Metric`, `Diode_SMD:D_SOD-123`, `Package_TO_SOT_SMD:SOT-23`, `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`, `RF_Module:ESP32-S3-WROOM-1`, and so on. The template uses only library footprints; a larger board may need one or two custom ones (a battery holder, for example).
- KiCad's standard SMD footprints are IPC-7351 nominal (density B, 0.25 mm courtyard excess). Keep them for reflow.
- Compare the LCSC part's package drawing with the footprint: pad count, pitch, body size, pin 1, and the pin-to-function mapping. SOT-23 and SOT-223 pinouts differ between transistors and regulators from different makers; the template uses `SOT-223-3_TabPin2` for its LDO because the tab is pin 2 (common practice).
- If you use the footprint of a compatible part (for example a Yxcon socket on the Molex KK-396 footprint, or an SS12D07VG3 switch on the C&K OS102011MA1Q footprint), list it as a footprint check and test-fit a 1:1 print before ordering.
- Expect rotation offsets in the pick-and-place file: SOT-23, SOIC, QFN, diodes and connectors commonly need +90° or 180° (see `jlcpcb-dfm-assembly.md`).

## 5. Package choices

### 5.1 Chip resistors and capacitors

| Size | KiCad nominal pad | Pad centre-to-centre | Gap between pads | JLCPCB assembly | Hand rework (common practice) |
|---|---|---|---|---|---|
| 0201 | | | | Standard only | not practical |
| 0402 | 0.54 × 0.64 mm | 1.02 mm | 0.48 mm | Economic minimum | hard; needs magnification |
| 0603 | 0.80 × 0.95 mm | 1.65 mm | 0.85 mm | both tiers | manageable |
| 0805 | 1.025 × 1.40 mm | 1.825 mm | 0.80 mm | both tiers | easiest of the three |

Minimum spacing at JLCPCB: chip to chip (0201–0805) 0.15–0.18 mm; 1206 to 1206 0.35 mm.

Rules:

- Default to 0805 on boards that have room or will be reworked by hand. Both project boards use 0805 for nearly all resistors and small capacitors.
- Use 0603 in dense areas, 0402 only where space forces it.
- Use 1206 or 1210 for bulk MLCCs (22 µF and up, or higher voltage): a larger case holds more capacitance at a given voltage and loses less to DC bias (common practice). The project boards use 1206 for 10 µF 25 V and 22 µF 10 V parts, and 1210 for 47 µF 16 V.

### 5.2 Discrete semiconductors (common practice)

| Package | Typical use | Example on the project boards |
|---|---|---|
| SOT-23 | small-signal MOSFET or BJT, ESD diode, small regulator | AO3400A output switch |
| SOT-23-6 / TSOT-23-6 | USB ESD array, small buck regulator | USBLC6-2SC6, AP63205 |
| SOD-123 | small-signal diode, small Schottky | 1N4148W, B5819W |
| SMA | Schottky or rectifier for supply protection | SS34 reverse-polarity diode |
| SMB | TVS diode | SMBJ16A on a 12 V input |
| SMC | high-current Schottky, larger TVS | SS54 catch diode of a 5 A buck |

Choose the package from the datasheet's current, power dissipation and surge ratings, not from habit. Check SOT-23 pinouts for every maker.

### 5.3 ICs

| Package | JLCPCB limits | Hand rework (common practice) | Notes |
|---|---|---|---|
| SOIC (1.27 mm pitch) | any tier | easiest | spacing: chip to SOIC 0.4 mm, SOIC to SOIC 0.5 mm |
| TSSOP (0.65 mm pitch) | any tier | iron and flux, manageable | |
| QFN | pitch ≥0.4 mm on Economic, ≥0.35 mm on Standard | hot air needed | 1.0 mm spacing to anything; may trigger the X-ray fee ($1.64 per piece, 1–10 pcs, as of October 2026, recheck before quoting) |
| BGA | pitch ≥0.5 mm Economic, ≥0.3 mm Standard | needs rework equipment | 1.0–1.5 mm to other parts, 2.0 mm BGA to BGA |

Prefer SOIC or TSSOP when the same function exists in a leaded package and space allows (common practice). For QFN and other exposed-pad parts on 2-layer boards, remember that JLCPCB does not offer filled via-in-pad (POFV) on 2 layers.

## 6. Passive selection rules (common practice)

### 6.1 MLCC voltage rating and DC bias

- Rate class II MLCCs (X5R, X7R) at 1.5–2× the working voltage or more; go higher on 12 V and 24 V inputs that see surges.
- Class II MLCCs lose capacitance as DC voltage rises. A small case near its rated voltage can deliver well under its nominal value. Read the maker's DC-bias curve and compensate with a larger case, a higher voltage rating, or more capacitors.
- Example: the template's 22 µF capacitors on 3.3 V and 5 V are 10 V parts.

| Dielectric | Temperature range and stability | Use |
|---|---|---|
| C0G (NP0) | stable over temperature and voltage | timing, filters, RF, oscillator load caps |
| X7R | −55 to 125 °C, ±15 % | general decoupling and bulk |
| X5R | −55 to 85 °C, ±15 % | high values in small cases, where the board stays ≤85 °C |
| Y5V, Z5U | large drift | avoid |

### 6.2 Resistor power

| Size | Typical thick-film rating (check the datasheet) |
|---|---|
| 0402 | 1/16 W |
| 0603 | 1/10 W |
| 0805 | 1/8 W |
| 1206 | 1/4 W |

- Run resistors at ≤50 % of their rating, and derate further above the datasheet's knee temperature.
- Check the voltage rating too: for high-voltage dividers use several resistors in series or parts rated for the voltage.
- Use 1 % parts for dividers and regulator feedback.

### 6.3 Electrolytic capacitors

- Life roughly doubles for each 10 °C below the rated temperature. Choose 105 °C long-life series for hot enclosures and read the rated hours at rated temperature.
- Check the ripple-current rating against the regulator's input and output ripple.
- Rate the voltage with margin (1.25–1.5× or more) and keep the part away from heat sources.
- Radial THT electrolytics are hand or wave soldered at THT rates.

## 7. Connectors (common practice except where noted)

| Need | Choose |
|---|---|
| Field wiring by installers | terminal blocks: fixed screw (5.0 mm) or pluggable (3.81 / 5.08 mm) so the board can be swapped without rewiring |
| Internal harnesses | keyed, locking wire-to-board headers: JST XH (2.50 mm), Molex KK 254 (2.54 mm), Molex KK 396 (3.96 mm) for more current |
| Mains (230 V) contacts | high-voltage terminal blocks with the creepage your standard needs; for example 5.08 mm high-voltage pluggable blocks |
| USB | 16-pin USB-C receptacle with through-hole shell pegs for strength; both project boards use HRO TYPE-C-31-M-12 |

Rules:

- Use keyed, polarised connectors for anything a person plugs in, and locking ones where vibration or cable pull is possible.
- Take the current per contact from the series datasheet and derate for many loaded contacts and high ambient temperature. Split power over two or more pins when needed (a panel connector that carries 5 V on two pins and GND on two).
- List the mating housing and crimp terminals (or plugs) for every connector, with their LCSC numbers, in the part table or the loose-parts list. An assembly guide is the natural place for the wire-to-board connectors.
- Connectors attract JLCPCB's Global Sourcing inspection fee ($20 per part type, as of October 2026, recheck before quoting) when not in the library, and often need rotation corrections.

## 8. Verify an LCSC part number (common practice)

1. Open the part's LCSC product page or JLCPCB parts-library entry by its C-number.
2. Read **Manufacturer**, **Mfr. Part #**, **Package** and the key parameters (value, tolerance, voltage, dielectric, current).
3. Confirm the manufacturer part number matches the datasheet you designed against. Open that datasheet's package drawing and compare it with the KiCad footprint: pad count, pitch, body size, pin 1.
4. Check **stock**, JLCPCB's assembly stock in particular, against the build quantity, and note the **part class** (Basic, Preferred Extended, Extended).
5. Check for discontinued or not-recommended flags.
6. Copy the C-number, manufacturer and MPN into the part table exactly as shown. If any field disagrees with the design, do not use the number; find another part.

## 9. Part table template

Keep one table per board. It feeds the JLCPCB BOM (`Comment`, `Designator`, `Footprint`, `LCSC Part #`) and the loose-parts list.

| Reference | Value | Footprint | LCSC | MPN | Notes |
|---|---|---|---|---|---|
| U1 | ESP32-S3-WROOM-1-N8 | RF_Module:ESP32-S3-WROOM-1 | (from LCSC page) | Espressif ESP32-S3-WROOM-1-N8 | class: check; MSL 3; antenna at board edge |
| R1, R2 | 10k 1 % | Resistor_SMD:R_0805_2012Metric | (from LCSC page) | (from LCSC page) | Basic; EN and GPIO0 pull-ups |
| C1 | 1 µF 10 V X7R | Capacitor_SMD:C_0805_2012Metric | (from LCSC page) | (from LCSC page) | EN RC |
| J2 | USB-C 16P | Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | (from LCSC page) | Korean Hroparts TYPE-C-31-M-12 | check rotation in preview |
| P1 | plug for J1 | none | (from LCSC page) | (from LCSC page) | loose, not soldered |

What goes in **Notes**: part class (Basic, Preferred Extended, Extended), DNP, THT or hand-soldered, loose part, MSL, rotation check, second source, and the reason for any unusual choice.

The kicad-generator's `parts.json` holds the same data per reference: `val` (value), `pkg` (package), `mpn`, `lcsc`, `dnp`, `opt`, `mt` (`s` = SMD, `t` = THT) and `g` (group).

## Sources

- JLCPCB PCBA capabilities: https://jlcpcb.com/capabilities/pcb-assembly-capabilities
- JLCPCB PCBA price: https://jlcpcb.com/help/article/pcb-assembly-price
- JLCPCB PCBA FAQs: https://jlcpcb.com/help/article/pcb-assembly-faqs
- JLCPCB BOM requirements: https://jlcpcb.com/help/article/bill-of-materials-for-pcb-assembly
- JLCPCB minimum SMD spacing: https://jlcpcb.com/help/article/minimum-spacing-for-smd-components
- JLCPCB parts pre-order: https://jlcpcb.com/help/article/what-is-jlcpcb-parts-pre-order-service
- JLCPCB Global Sourcing: https://jlcpcb.com/help/article/60-how-to-use-jlcpcb-global-sourcing-parts-service
- JLCPCB free POFV on 6–20 layers: https://jlcpcb.com/blog/Free-Via-in-Pad-on-6-20-Layer-PCBs-with-POFV
- kicad-jlcpcb-tools: https://github.com/Bouni/kicad-jlcpcb-tools
- IPC-7351B fillet goals (KiCad footprint generator): https://raw.githubusercontent.com/pointhi/kicad-footprint-generator/master/scripts/Packages/ipc_definitions.yaml
- KiCad 0603 footprint (also R_0402_1005Metric, R_0805_2012Metric): https://raw.githubusercontent.com/KiCad/kicad-footprints/master/Resistor_SMD.pretty/R_0603_1608Metric.kicad_mod
- ESP32-S3-WROOM-1/1U datasheet (MSL, reflow): https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
