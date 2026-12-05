# Circuit blocks: power

The circuit blocks for the USB-C 5 V input, the BQ24075 Li-ion charger, the LDOs (3.3 V, and 1.9 V for PixArt sensors), the LMR51430 buck, the P-FET reverse-polarity block and single-cell protection (DW01A). How a project creates, wires and places a block, the quick rules and the index of all blocks: `kicad-generator/references/circuit-blocks.md`. Sections keep their numbers from that index. Code: `kicad-generator/generator/blocks/`; part numbers: `kicad-generator/generator/blocks/parts_catalog.json`.

## 7. UsbCPower

USB-C 5 V sink: receptacle, Rd resistors, VBUS TVS, optional PTC and optional ESD array for the data pair.

| Role | Part | Notes |
|---|---|---|
| J | HRO TYPE-C-31-M-12, 16 pins, LCSC C165948 | mouth towards local +y (board edge); A4 A9 B4 B9 VBUS, A5 CC1, B5 CC2, A6 B6 D+, A7 B7 D-, A8 B8 SBU open, A1 A12 B1 B12 and shell GND |
| RCC1, RCC2 | 5.1 kΩ 1 % 0805, LCSC C27834 | one Rd per CC pin (ST AN5225 section 4.2, Table 6); a 1 % part also lets the sink read the source's current advertisement |
| D | SMAJ5.0A (Littelfuse), LCSC C83329 | VRWM 5.0 V, VBR 6.40–7.00 V, VC 9.2 V at 43.5 A: absorbs ESD and surges, does not hold a sustained overvoltage |
| U (`data=True`) | USBLC6-2SC6 (ST), LCSC C7519 | pins 1 / 6 D+, 3 / 4 D-, 2 GND, 5 VBUS |
| F (`fuse=True`) | Littelfuse 1206L050/15YR-A, LCSC C315893 | 0.5 A hold, 15 V (figures from the LCSC page; the Littelfuse data sheet refused automated reads) |

- The block never negotiates more than 5 V; that is why the USBLC6 may sit on VBUS. Order from the receptacle: PTC, TVS, load; keep the TVS and the array within a few millimetres of the receptacle with a ground via at the TVS.
- To read the source's current (Default / 1.5 A / 3.0 A), wire CC1 and CC2 to ADC inputs: AN5225 Table 7 gives the sink-side windows 0.25–0.61 V, 0.70–1.16 V and 1.31–2.04 V. The `Charger` block's ILIM mode should wait for that reading.
- With data, draw the pair in `placement.copper()` with `copperlib.usbc_esd()` (array turned 270° relative to the receptacle, just inside it; any receptacle rotation) as `templates/esp32-c3`, `templates/esp32-c3-gnss` and `templates/nrf52840-mouse` (mouth on the top edge) do; `place(..., skip=('J', 'U'))` and place those two in `fixed()`. Without the drawn pair, the CC2 track sits between the D+ pads and the right VBUS pad group (A9 / B4) and the autorouter can leave that group open: `templates/esp32-s3-io` ties A4 and A9 under the receptacle body, inside the two locating holes, in `placement.copper()`.

## 8. Charger

Single-cell Li-ion / Li-Po charger with power path: TI BQ24075 (data sheet SLUS810N).

| Role | Part | Notes |
|---|---|---|
| U | BQ24075RGTR, VQFN-16 3 × 3 mm, LCSC C15464 (JLCPCB extended) | 1.5 A maximum; OUT regulated at 5.4–5.6 V; input OVP 6.4–6.8 V, IN absolute maximum 28 V |
| RISET | 2.2 kΩ, LCSC C17520 | ICHG = KISET / RISET, KISET 797 / 890 / 975 A·Ω: 405 mA typical (362–443 mA, computed) |
| RILIM | 1.5 kΩ, LCSC C4310 | IIN = KILIM / RILIM, KILIM 1610 A·Ω typical: 1.07 A in ILIM mode (computed); leaving ILIM open disables charging |
| CIN / COUT / CBAT | 1 µF 25 V (C116352) / 4.7 µF / 4.7 µF (C1779) | IN at most 10 µF for USB inrush; OUT and BAT 4.7–47 µF |
| RTS | 10 kΩ fixed (no temperature check); `ntc=True, ts='<net>'` leaves it unfitted and puts TS on the pack's NTC lead | TS thresholds suit a 10 kΩ 103AT-type NTC (about 0–50 °C) |
| RCE, REN2, REN1 | 10 kΩ / 100 kΩ / 100 kΩ | /CE low = charging on; EN2 low, EN1 high = USB500 (500 mA input limit) |
| LEDCHG, LEDPG + RCHG, RPG | green 0805 + 1.5 kΩ from OUT | /CHG and /PGOOD are open drain |

- Pins (SLUS810N, RGT): 1 TS, 2 / 3 BAT, 4 /CE, 5 EN2, 6 EN1, 7 /PGOOD, 8 VSS, 9 /CHG, 10 / 11 OUT, 12 ILIM, 13 IN, 14 TMR (open: default safety timers), 15 SYSOFF (to VSS), 16 ISET, 17 exposed pad. `copper()` puts 2 × 2 vias of 0.3 mm in the exposed pad, under the footprint's paste windows: order plugged and capped vias (via-in-pad) or tent them on the bottom, otherwise solder wicks into them.
- EN2 / EN1: 00 = 100 mA, 01 = 500 mA (default here), 10 = RILIM, 11 = standby. Pass `en1=`, `en2=`, `ce=` nets to drive them from the MCU; switch to ILIM mode only after the USB-C CC voltage shows a 1.5 A or 3.0 A source.
- OUT follows IN minus the input switch (300 mV typical) on USB, or BAT when unplugged, and regulates at up to 5.6 V on a higher input: the regulator after it must accept 5.6 V (the `Ldo` block's AP2112K is specified to 6 V; the TLV757P only to 5.5 V).
- The charger does not protect the cell against over-discharge or short circuits: use a cell with its own protection board, or add the `CellProtection` block (section 22).
- Charge-path tracks enter 0.5 mm-pitch pads: 0.3 mm keeps 0.2 mm to the next pad and carries 0.68 A conservatively (`engineering-calculators/scripts/trace_calc.py`); widen outside the QFN for the 1.07 A ILIM mode. Compare KiCad's VQFN-16 exposed pad (from a TLV62095 drawing) with TI's RGT0016C drawing before ordering.

## 9. Ldo

3.3 V LDO (or 1.9 V for a PixArt sensor), SOT-23-5, 4.7 µF in and out.

| Role | Part | Notes |
|---|---|---|
| U (default) | AP2112K-3.3TRG1 (Diodes), LCSC C51118 | 600 mA, VIN 2.5–6 V, dropout 250 mV typical at 600 mA, IQ 55 µA typical (Diodes product page) |
| U (`part='TLV'`) | TLV75733PDBVR (TI), LCSC C485517 | 1 A, VIN 1.45–5.5 V, dropout 425 mV maximum at 1 A, IQ 25 µA, RθJA 100.8 °C/W (SBVS322C) |
| U (`part='TLV75519'`) | TLV75519PDBVR (TI), LCSC C2865381 | 1.9 V for PixArt sensors (VDD 1.8–2.1 V): 500 mA, ±1 %, VIN 1.45–5.5 V, IQ 25 µA, at least 1 µF in and 0.47 µF effective out (TLV755P data sheet) |
| CIN, COUT | 4.7 µF 25 V 0805, LCSC C1779 | at the pins |

- Pins (all three): 1 IN, 2 GND, 3 EN, 4 NC, 5 OUT. EN is tied to IN unless `en=` names a net. Any other `part=` raises an error.
- 5 V to 3.3 V at 600 mA dissipates 1.02 W, about 100 °C rise at the TLV757P's 100.8 °C/W (computed; the AP2112K's thermal resistance was not read): above about 300 mA average use the `Buck` block, and check the AP2112K with `engineering-calculators/scripts/thermal_calc.py`. ESP32 Wi-Fi bursts of about 350 mA are short; the average decides.
- From a Li-ion cell the AP2112K drops out below about 3.6 V during Wi-Fi bursts; the ESP32 itself runs to 3.0 V.

## 10. Buck

Wide-input buck to 3.3 V or 5.0 V: TI LMR51430XDDCR (SLUSEF4A), SOT-23-6, 4.5–36 V in, 3 A, 500 kHz.

| Role | 3.3 V (`volts=3.3`) | 5.0 V (`volts=5.0`) |
|---|---|---|
| L | 5.6 µH cjiang FNR5040S5R6MT, LCSC C167964 | 6.8 µH FNR5040S6R8MT, LCSC C167965 |
| RFBT / RFBB | 100 kΩ / 22 kΩ = 3.33 V (TI: 22.1 kΩ) | 22 kΩ / 3.0 kΩ = 5.00 V (TI: 100 k / 13.7 k; changed to parts with checked LCSC numbers) |
| COUTA, COUTB | 2 × 22 µF 10 V 1206 X5R, LCSC C5672 | same (TI lists 25 V parts: more DC-bias loss at 5 V) |
| CINA, CINB, CHF | 2 × 4.7 µF 50 V 1206 (C29823) + 100 nF | same |
| CB, REN | 100 nF bootstrap (CB to SW); 100 kΩ EN pull-up to VIN | same |

- Pins (SLUSEF4A Table 6-1): 1 GND, 2 SW, 3 VIN, 4 FB, 5 EN, 6 CB. VFB 0.6 V; VOUT = 0.6 V × (1 + RFBT / RFBB) (computed values above). Values follow TI Table 9-1 (500 kHz).
- VIN minimum 4.5 V and UVLO rising 3.89–4.5 V: a USB or diode-fed input may not start it (`engineering-calculators/scripts/power_stage.py source-check`). For a UVLO divider on EN use `power_stage.py uvlo` (EN rising 1.10–1.36 V).
- Layout (SLUSEF4A section 11): input capacitors at VIN / GND, short SW node, FB resistors at FB away from SW. `block.net_classes` suggests a 0.5 mm class for the SW net (wider does not enter the SOT-23-6 pads).
- `copper()` draws the SW node, so the autorouter never has to find a way out of pin 2 (it sits between GND and VIN, whose tracks go left to the input capacitors; before, it took 24 mm detours): from pin 2 under the package between the pin rows (0.5 mm, 0.22 mm from the pads on either side), up past pins 1 and 6, then 0.8 mm along the top through the bootstrap capacitor's SW pad into the inductor. CB sits beside pin 6 and the inductor level with it; FB and EN keep their way down to the resistors. Call `blocks.copper(BLOCKS, api)` from `placement.copper()`.

## 11. ReversePmos

Reverse-polarity protection for 5–12 V inputs.

| Role | Part | Notes |
|---|---|---|
| Q | AO3401A (AOS), P-channel, SOT-23, LCSC C15127 | VDS −30 V, VGS ±12 V, ID −4.0 A at 25 °C, RDS(on) ≤ 60 mΩ at VGS −4.5 V |
| RG | 10 kΩ | gate to GND |
| DZ | BZT52C10 (JSCJ), SOD-123, LCSC C2103 | cathode on the source, anode on the gate: clamps VGS above about 10 V input (drawn with the TVS symbol: the DSL has no zener symbol) |
| DT (`tvs=True`) | SMAJ15A (Littelfuse), LCSC C148216 | on the protected rail |

- Drain on the input, source on the protected rail: the body diode conducts first, then the channel shorts it out; with the input reversed VGS stays near 0 and the FET stays off (TI SLVA139, SNOAA23A section 3.2.1).
- 12 V input: zener current (12 − 10) / 10 kΩ = 0.2 mA; at 2 A the FET loses ≤ 0.24 W at VGS −4.5 V (computed, 125 °C/W steady state).
- Not for 24 V: a 24 V TVS clamps above the FET's 30 V. Use the LM74700 + 60 V N-FET input of `templates/esp32-s3-motion`. Once on, the channel conducts both ways (no reverse-current blocking from the load side).

## 22. CellProtection

Protection for one bare Li-ion / Li-Po cell: DW01A (PUOLOP, SOT-23-6, LCSC C351410) with two AO3400A N-MOSFETs drain to drain in the cell's negative lead. Use it when the cell has no protection board of its own (a charger such as the `Charger` block does not protect against over-discharge or short circuits).

| Role | Part | Notes |
|---|---|---|
| U | DW01A | 1 OD (discharge FET gate), 2 VM (current sense), 3 OC (charge FET gate), 4 TD (test pin), 5 VCC, 6 GND = cell − |
| QD, QC | AO3400A (C20917), 1 G, 2 S, 3 D | QD source on the cell −, QC source on the board GND (P−), drains joined |
| R1, C1 | 100 Ω from B+ to VCC, 100 nF VCC to cell − | DW01A application circuit |
| R2 | 1 k from VM to P− | DW01A application circuit |
| RTD | 0 Ω TD to cell −, not fitted | PUOLOP does not say how to wire TD |

- Wiring: the cell + is the board's battery net (`bplus`, P+); the cell − goes to `block.bminus` (an internal net); the board GND is the protected P−. Charge and load current both flow through QD and QC.
- Thresholds (PUOLOP, typical): over-charge 4.30 V (release 4.10 V), over-discharge 2.50 V (release 2.90 V), over-current 150 mV (130–170 mV) across both FETs, short circuit 1.36 V; 3 µA supply current.
- Trip current = VM threshold / (2 × RDS(on)) (computed from the AO3400A data sheet): about 3.9 A with a full cell (VGS about 4 V), 3.1 A typical with a nearly empty cell (VGS 2.5 V, 24 mΩ typical), 1.35 A worst case (130 mV, 48 mΩ maximum). Rate the load and the charge current at 1 A or less, or use FETs with lower RDS(on).
- Keep the cell connector, both FETs and the DW01A together, take DW01A pin 6 straight to the QD source, and size the cell-path tracks for the current (`block.net_classes` names them `BATT`).
- Not verified: the DW01A SOT-23-6 package against a maker drawing (PUOLOP publishes none; the KiCad footprint is the JEDEC one), the TD pin's intended use, and the DW01A delay values (garbled in the data sheet text).

## Sources

- https://www.st.com/resource/en/application_note/an5225-introduction-to-usb-typec-power-delivery-for-stm32-mcus-and-mpus-stmicroelectronics.pdf
- https://www.littelfuse.com/assetdocs/tvs-diodes-smaj-datasheet
- https://www.ti.com/lit/ds/symlink/bq24075.pdf (SLUS810N)
- https://www.ti.com/lit/ds/symlink/tlv757p.pdf (SBVS322C)
- https://www.diodes.com/part/view/AP2112
- https://www.ti.com/lit/ds/symlink/lmr51430.pdf (SLUSEF4A)
- https://www.ti.com/lit/an/slva139/slva139.pdf
- https://www.ti.com/lit/pdf/snoaa23
- https://www.aosmd.com/res/datasheets/AO3401A.pdf
- https://www.aosmd.com/res/datasheets/AO3400A.pdf
- https://www.ti.com/lit/ds/symlink/tlv755p.pdf (TI TLV755P)
- https://datasheet.lcsc.com/datasheet/pdf/0d2b2b5e8d1207bf276387cb4ff3a495.pdf?productCode=C351410 (PUOLOP DW01A Rev B, linked from the LCSC page; PUOLOP has no site of its own)
