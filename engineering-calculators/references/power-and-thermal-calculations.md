# Power and thermal calculations

Use this file when sizing a buck or boost power stage, checking an LDO for dropout and heat, picking a feedback divider or an EN-pin UVLO divider, checking that an input source (USB, a battery, a diode-OR) keeps a regulator inside its input range, estimating junction temperatures and heatsinks, adding up MOSFET losses, or predicting battery life from a load profile. Every procedure here has a calculator in `scripts/power_stage.py`, `scripts/thermal_calc.py`, `scripts/mosfet_calc.py` and `scripts/battery_life.py`. Topology choice, regulator and battery selection live in `electronics-fundamentals/references/power-and-batteries.md`; layout of hot loops, copper, thermal vias and trace currents in `pcb-design/references/power-and-thermal.md`; capacitor and inductor behaviour in `electronics-fundamentals/references/passives-and-rlc.md`; MOSFET and diode basics in `electronics-fundamentals/references/semiconductors.md`; tolerance stacking in `circuit-simulation/references/tolerance-and-worst-case.md`; E-series values come from `circuit-simulation/scripts/eseries.py`.

## Quick rules

- Take every limit from the datasheet of the part you will buy: Vref and its min/max, EN thresholds and currents, t_on(min), current limit, dropout, θ values. The calculators refuse to guess them.
- Size the buck inductor at the highest input voltage: ripple is largest there (TI SLVA477B Eq. 2 and 5).
- Aim for inductor ripple of 20–40 % of the output current as a start (TI SLVA477B Eq. 6, SLVA372D Eq. 6).
- Check two inductor ratings: saturation current above the peak (and above the switch current limit for overload), RMS rating above the RMS current. They are separate limits (Coilcraft Doc 361).
- Enter effective capacitance, not the marked value: X5R/X7R ceramics lose capacitance under DC bias (Murata).
- Check minimum on-time at maximum input and minimum output: t_on = Vout / (Vin_max × fsw) (computed).
- Check maximum duty (or minimum off-time) at minimum input, including switch and inductor resistance (TI TPS54560 Eq. 1).
- Input capacitor RMS current peaks at D = 0.5, at Iout / 2. If the input range crosses D = 0.5, design for that point, not for Vin min (TI TPS54560 Eq. 38).
- A boost needs a realistic efficiency in the duty-cycle formula; the switch current is Iout / (1 − D) plus half the ripple (TI SLVA372D).
- LDO dropout: use the maximum over temperature at your peak current, not the typical value on page 1 (TI TLV755P table: 150 mV typical at 25 °C, 238 mV maximum over −40–125 °C, 3.3 V option at 500 mA).
- LDO heat: P = (Vin_max − Vout) × Iout + Vin × Ignd (TI LM317 datasheet Eq. 9).
- Datasheet θJA comes from a JEDEC test board; on another board it can be far off (TI SPRA953D). Measure, or use a maker's θJA-versus-copper figure.
- Never estimate Tj from a case temperature with θJC; use ψJT: Tj = Tcase + P × ψJT (TI SPRA953D).
- Feedback divider worst case: resistor tolerance corners plus the reference min/max plus I_FB × R1 (computed). The reference tolerance usually dominates.
- EN-pin UVLO: compute start and stop over the threshold and current spread; with the TPS54560 limits (EN 1.1–1.3 V, hysteresis current 2.2–4.5 µA) a 6.5 V start moves between 5.6 and 7.5 V (section 5.2, computed).
- Subtract every series drop (diode, load switch, fuse, cable) from the source minimum before comparing with the regulator's VIN min and UVLO rising maximum.
- USB 2.0 gives 4.75–5.25 V at a high-power port connector and 4.40 V minimum at a low-power port; cable drops come on top (Maxim / ADI application note 3607).
- Battery life: average current over a full cycle, plus always-on currents, plus self-discharge; then derate capacity with the cell maker's curves.
- MOSFET: RDS(on) on page 1 is a 25 °C value; multiply by the normalised factor at your Tj from the datasheet curve.

## 1. Which calculator for which question

| Question | Command | Datasheet inputs it needs |
|---|---|---|
| Buck inductor, ripple, capacitors, on-time | `power_stage.py buck` | fsw, t_on(min), D_max or t_off(min), I_LIM(min/max), Isat, Irms |
| Boost duty, switch current, capacitors | `power_stage.py boost` | fsw, efficiency curve, I_LIM(min), D_max |
| LDO dropout, heat, current for a Tj limit | `power_stage.py ldo` | dropout (max, over temperature), Ignd, θJA |
| Feedback divider with E-series and worst case | `power_stage.py divider` | Vref typ/min/max, I_FB |
| EN-pin UVLO divider | `power_stage.py uvlo` | EN rising/falling thresholds, pull-up and hysteresis currents |
| Does the source keep the regulator in range? | `power_stage.py source-check` | VIN min, UVLO rising max, dropout |
| Tj, heatsink, derating, copper area | `thermal_calc.py tj / heatsink / derate / copper` | θJA, θJC, θCS, θSA, ψJT, Tj max |
| Resistor, LDO, MOSFET conduction heat | `thermal_calc.py resistor / ldo / conduction` | rated power and derating line, RDS(on) factor |
| MOSFET total loss and Tj | `mosfet_calc.py` | RDS(on) and its curve, Qg, Qgd, Qgs2, plateau, driver resistance, Rg(int) |
| Battery life of a duty-cycled node | `battery_life.py` | capacity, self-discharge, derating curves, regulator Iq and efficiency |

All four scripts print a readable report, or one JSON object with `--json`; exit code 0 is ok or warn, 1 a failed check, 2 a usage error. Defaults can sit in `boulder.toml` under `[power_stage]`, `[power_stage.buck]`, `[thermal_calc]`, `[mosfet_calc]` or `[battery_life]`; the command line wins.

## 2. Buck power stage

### 2.1 Formulas

| Quantity | Formula | Source |
|---|---|---|
| Duty | D = Vout / (Vin × η) | SLVA477B Eq. 1 |
| Inductance for a ripple target | L = Vout × (Vin − Vout) / (ΔI_L × Vin × fsw), at Vin max | SLVA477B Eq. 5 |
| Ripple with the chosen L | ΔI_L = (Vin − Vout) × D / (fsw × L) | SLVA477B Eq. 2 |
| Peak inductor / switch current | I_pk = Iout + ΔI_L / 2 | SLVA477B Eq. 4 |
| RMS inductor current | √(Iout² + ΔI_L² / 12) | TPS54560 Eq. 30 |
| Output current the IC can give | I_LIM(min) − ΔI_L / 2 | SLVA477B Eq. 3 |
| C_out for ripple | ΔI_L / (8 × fsw × ΔV_out) | SLVA477B Eq. 12 |
| ESR ripple | ESR × ΔI_L | SLVA477B Eq. 13 |
| C_out for load-release overshoot | L × ΔI_step² / (2 × Vout × V_os) | SLVA477B Eq. 14 |
| Input capacitor RMS current | Iout × √(D × (1 − D)), D = Vout / Vin | TPS54560 Eq. 38 |
| C_in for input ripple (worst case) | Iout × 0.25 / (fsw × ΔV_in) | TPS54560 Eq. 39 |
| Lowest input that still regulates | (Vout + V_F + Iout × R_dc) / D_max + Iout × R_DS(on) − V_F | TPS54560 Eq. 1 |
| Catch diode (asynchronous) | I_F = Iout, P = I_F × V_F × (1 − D) | SLVA477B Eq. 7–8 |

The script uses η = 1 unless `--efficiency` is given, and the ideal duty at Vin max for the on-time check (the shortest case). When ESR and capacitance share one ripple budget it subtracts ESR × ΔI_L first and sizes C for the rest (computed); the sum of the two parts is an upper bound because their peaks do not line up.

### 2.2 Worked example: 8–28 V to 5 V at 2 A, 500 kHz

These are the numbers of the TI TPS54202 datasheet design example (part limits: 4.5–28 V input, t_on(min) 110 ns, Vref 0.581/0.596/0.611 V min/typ/max).

```
power_stage.py buck --vin-min 8 --vin-max 28 --vout 5 --iout 2 --fsw 500k \
    --ripple-ratio 0.3 --inductance 15u --vripple 30m --ton-min 110n \
    --istep 1.5 --vovershoot 0.25 --isat 3 --irms-rating 2.5
```

| Step | Result |
|---|---|
| Duty | 0.179 at 28 V, 0.625 at 8 V (ideal) |
| L for 30 % ripple at 28 V | 13.69 µH, so 15 µH (the datasheet also lands on 13.7 µH and picks 15 µH) |
| Ripple with 15 µH | 0.548 A at 28 V, 0.25 A at 8 V |
| Inductor peak / RMS | 2.27 A / 2.01 A |
| C_out for 30 mV | 4.56 µF effective; ESR below 54.8 mΩ (both match the datasheet) |
| C_out for a 1.5 A release, 0.25 V overshoot | 13.5 µF (SLVA477B Eq. 14) |
| Input RMS current | 1.0 A (D = 0.5 falls at 10 V, inside the range) |
| Shortest on-time | 357 ns at 28 V, 3.25 × the 110 ns minimum; fsw could rise to 1.62 MHz before pulse skipping (computed) |

The datasheet example fits two 22 µF 25 V X7R capacitors, well above the 4.56 µF ripple minimum: the load-step requirement and DC-bias loss set the count, not the ripple.

### 2.3 Minimum on-time at high Vin and low Vout

A controller cannot make pulses shorter than t_on(min). Below that it skips pulses or lets the output rise. Example (computed): 36–48 V to 1.2 V at 2 MHz gives t_on = 1.2 / (48 × 2 MHz) = 12.5 ns. With a 100 ns t_on(min) the frequency must stay below 250 kHz, or the conversion must go in two steps.

```
power_stage.py buck --vin-min 36 --vin-max 48 --vout 1.2 --iout 1 --fsw 2M --ton-min 100n
# FAIL minimum on-time: t_on 12.5 ns at Vin 48 V vs 100 ns; fsw must stay below 250 kHz
```

The script also warns when t_on is within 20 % of t_on(min) (common practice), because switching frequency and t_on(min) both have spread, and t_on(min) is often a typical value (TPS54560 calls 135 ns "typical").

### 2.4 Maximum duty and dropout

At low input a buck runs out of duty cycle. TPS54560 Eq. 1 adds the switch and inductor drops: with Vout 5 V, Iout 5 A, R_dc 11.3 mΩ, V_F 0.5 V, R_DS(on) 0.12 Ω and D_max 0.99 the input must stay above 5.71 V. Give `--dmax`, or `--toff-min` (D_max = 1 − t_off(min) × fsw, computed), plus `--rdc`, `--rdson-hs` and `--vf` for asynchronous parts.

### 2.5 Input capacitor

The input capacitor carries the chopped switch current. Its RMS current is largest, Iout / 2, at D = 0.5 (TPS54560 Eq. 38). The TPS54560 example quotes 2.26 A at its 7 V minimum input with 5 A out, but its 7–60 V range passes through D = 0.5 at 10 V, where the RMS current is 2.5 A (computed). The script reports both. SLVA477B gives no input-capacitor formula: it points to the datasheet minimum and asks for X5R or better.

## 3. Boost power stage

| Quantity | Formula | Source |
|---|---|---|
| Duty at Vin min | D = 1 − Vin_min × η / Vout | SLVA372D Eq. 1 |
| Ripple | ΔI_L = Vin_min × D / (fsw × L) | SLVA372D Eq. 2 |
| Output current the IC can give | (I_LIM(min) − ΔI_L / 2) × (1 − D) | SLVA372D Eq. 3 |
| Switch peak | Iout / (1 − D) + ΔI_L / 2 | SLVA372D Eq. 4 |
| Inductance estimate | L = Vin × (Vout − Vin) / (ΔI_L × fsw × Vout), typical Vin | SLVA372D Eq. 5 |
| Ripple target | ΔI_L = (0.2–0.4) × Iout × Vout / Vin | SLVA372D Eq. 6 |
| Diode | I_F = Iout, P = I_F × V_F | SLVA372D Eq. 7–8 |
| C_out for ripple | Iout × D / (fsw × ΔV_out) | SLVA372D Eq. 12 |
| ESR ripple | ESR × (Iout / (1 − D) + ΔI_L / 2) | SLVA372D Eq. 13 |

SLVA372D asks for the efficiency in the duty formula because the converter also supplies its own losses; it suggests a conservative estimate or the datasheet curve. The script requires `--efficiency`.

Worked example (computed): one Li-ion cell, 3.0–4.2 V, to 5 V at 0.5 A, 1 MHz, η 0.85, 4.7 µH, a part with I_LIM(min) 2 A:

| Step | Result |
|---|---|
| Duty | 0.49 at 3.0 V |
| Input current | 0.98 A average |
| Ripple, switch peak | 0.313 A, 1.14 A |
| IC capability | (2 − 0.156) × 0.51 = 0.94 A, above 0.5 A |
| C_out for 50 mV | 4.9 µF effective |

A boost cannot regulate when Vin reaches Vout: the input then feeds the output through the diode or the synchronous switch's body diode. The script fails the design when Vin_max ≥ Vout. Use a buck-boost for a cell that spans the output voltage.

## 4. LDO: dropout, dissipation, junction temperature

- Dropout margin = Vin_min − Vout − V_dropout(max, at Iout, over temperature).
- P = (Vin_max − Vout) × Iout + Vin_max × Ignd (TI LM317 Eq. 9).
- Tj = Ta + P × θJA; largest Iout for a Tj limit = ((Tj_lim − Ta) / θJA − Vin × Ignd) / (Vin − Vout) (computed).
- In dropout a PMOS pass device behaves like a resistor, so dropout grows with load current (TI SLVA079). Ground current of a MOS LDO stays nearly flat with load; a bipolar pass device draws more ground current as load rises (SLVA079).

Worked example: USB 4.75–5.25 V to 3.3 V at 300 mA in a TLV755P (SOT-23-5, DBV). Dropout 238 mV max (500 mA, −40–125 °C), ground current 40 µA max at no load over temperature; use the value at your load if the datasheet gives one. Ambient 60 °C, Tj limit 125 °C.

| θJA used | Tj | Largest Iout for 125 °C |
|---|---|---|
| 231.1 °C/W (JEDEC 2s2p board, no vias) | 195 °C, fails | 144 mA |
| 100.8 °C/W (TI's EVM board) | 119 °C, passes | 331 mA |

```
power_stage.py ldo --vin-min 4.75 --vin-max 5.25 --vout 3.3 --iout 0.3 --dropout 238m \
    --ignd 40u --ta 60 --theta-ja 100.8 --tj-max 125
```

The dropout margin is 1.21 V; heat is the limit here. The same package has less than half the JEDEC θJA on TI's EVM board, which is why the JEDEC figure is a comparison number, not a design number (TI SPRA953D).

## 5. Feedback divider and EN-pin UVLO

### 5.1 Feedback divider

Vout = Vref × (1 + R1 / R2), R1 from Vout to FB, R2 from FB to ground (SLVA477B Eq. 10). Keep the divider current at least 100 × I_FB, so R2 ≤ Vref / (100 × I_FB) (SLVA477B Eq. 9 and 11). The worst case combines the four resistor corners, Vref min and max, and ±I_FB × R1 (computed).

Example with the TPS54202 reference (0.581/0.596/0.611 V) for 5 V, E96 1 % resistors, 10 k–200 k:

```
power_stage.py divider --vref 0.596 --vref-min 0.581 --vref-max 0.611 --vout 5 --rmin 10k --rmax 200k
# R1 78.7k R2 10.7k: 4.980 V nominal, 4.770-5.196 V worst case (±4.6 %)
```

The ±2.5 % reference contributes most of the ±4.6 %. Tighter resistors buy little; a part with a tighter reference buys a lot.

### 5.2 EN-pin UVLO divider

Many TI converters source a small current out of EN while disabled (Ip) and add a hysteresis current once enabled (Ih). The TPS54202 datasheet (Eq. 1–2, its R4 and R5) gives:

- R_top = (Vstart × VENf / VENr − Vstop) / (Ip × (1 − VENf / VENr) + Ih)
- R_bot = R_top × VENf / (Vstop − VENf + (Ip + Ih) × R_top)

With one EN threshold for both edges (VENf = VENr) this collapses to R_top = (Vstart − Vstop) / Ih, the TPS54560 form. The TPS54202 text uses VENr 1.21 V, VENf 1.19 V, Ip 0.7 µA, Ih 1.55 µA. A solution exists only when Vstart × VENf / VENr > Vstop and the part has hysteresis (Ih > 0 or VENf < VENr).

Worked example with the TPS54560 limits (EN 1.1/1.2/1.3 V, pull-up 0.58/1.2/1.8 µA, hysteresis 2.2/3.4/4.5 µA), start 6.5 V, stop 5 V:

```
power_stage.py uvlo --vstart 6.5 --vstop 5 --en-rising 1.1:1.2:1.3 \
    --ip 0.58u:1.2u:1.8u --ih 2.2u:3.4u:4.5u --source-min 7
```

| Result | Value |
|---|---|
| Ideal resistors | 441.2 kΩ and 90.82 kΩ (the datasheet picks 442 kΩ and 90.9 kΩ) |
| Typical window with E96 values | start 6.50 V, stop 5.00 V |
| Over all tolerance corners | start 5.56–7.49 V, stop 3.59–6.51 V (computed) |
| Smallest hysteresis in any corner | 0.96 V |

With a 7 V minimum source, one corner never starts. Lower Vstart, or pick a part with tighter EN limits. The divider also draws Vstart / (R_top + R_bot), 12 µA here, from the input all the time.

## 6. Input-source headroom (the diode-OR trap)

The lowest voltage the regulator sees is the source minimum minus every series drop at full load. It must clear the largest of: the regulator's specified VIN minimum, its UVLO rising threshold (maximum value), and Vout + dropout for an LDO or a buck in dropout.

Source figures: a USB 2.0 high-power port gives 4.75–5.25 V and a low-power port 4.40–5.25 V at the port connector; cable and connector drops are extra (Maxim / ADI AN3607, Table 1, quoting the USB 2.0 specification).

Real case: a board ORs USB VBUS and a second supply with Schottky diodes into a buck rated from 4.5 V. At the load current the Schottky drops 0.4 V.

```
power_stage.py source-check --source usb2-high-power --drop schottky:0.4 \
    --reg-vin-min 4.5 --uvlo-rising-max 4.5
# 4.75 - 0.4 = 4.350 V vs 4.500 V needed: margin -0.150 V  -> FAIL
```

For comparison, the TPS54202 is specified from 4.5 V with UVLO rising at 4.4 V maximum, so it fails the same way. Fixes, in order of preference:

| Fix | Effect (computed) |
|---|---|
| Ideal-diode controller or load switch (drop = R_DS(on) × I; 30 mV assumed here) | 4.75 − 0.03 − 0.1 (0.2 Ω cable at 0.5 A) = 4.62 V, passes 4.5 V by 0.12 V |
| Regulator specified from a lower VIN (and lower UVLO) | moves the requirement, not the source |
| Feed the low-voltage rail from VBUS before the OR | removes the drop from that path |
| Low-forward-voltage Schottky | needs V_F ≤ 0.25 V at full current to clear 4.5 V from 4.75 V, before any cable drop |

Also check the top end: drops shrink at light load, so compare the source maximum without drops against VIN max (`--reg-vin-max`).

## 7. Thermal: junction temperature, heatsinks, copper

### 7.1 Which thermal number to use (TI SPRA953D)

| Metric | What it is | Use it for |
|---|---|---|
| θJA | junction to still air on a JEDEC test board (JESD51-2 method; JESD51-3 low-K 1s board, JESD51-7 high-K 2s2p board) | comparing packages; a first estimate only |
| θJC | junction to the case surface a heatsink touches, measured with a cold plate | heatsink design: θJC + θCS + θSA |
| ψJT | junction to the top-centre thermocouple reading | Tj = Tcase + P × ψJT from a measurement |
| ψJB | junction to the board next to the package | Tj = Tboard + P × ψJB from a measurement |

SPRA953D gives these trends: the board alone can move θJA by up to about 50 %; ψJT of plastic packages is about 0.5–2 °C/W against θJC of 4–15 °C/W; at very low power θJA can be 2–3 × higher; at about 8000 ft a part runs about 20 % hotter than at sea level.

Design ambient: about 35–45 °C with a fan, 50–60 °C inside an enclosure (TI SLVA462). A sealed box in the sun is hotter (common practice).

### 7.2 Heatsink chain

Tj = Ta + P × (θJC + θCS + θSA), so θSA ≤ (Tj_limit − Ta) / P − θJC − θCS (TI SLVA462; TI LM317 Eq. 10–12). Example (illustrative numbers): 8 W in a TO-220 part with θJC 1.5 °C/W and a pad of 0.5 °C/W, Ta 50 °C, Tj limit 110 °C:

```
thermal_calc.py heatsink --power 8 --ta 50 --tj-limit 110 --theta-jc 1.5 --theta-cs 0.5
# allowed theta_JA 7.5 C/W -> heatsink theta_SA <= 5.5 C/W
```

When θJC + θCS alone exceed the budget no heatsink helps: cut the loss or change the package. Check which θJC the datasheet lists (the TI LM317 table has both RθJC(top) and RθJC(bot)); a heatsink on the tab needs the tab-side value (common practice).

### 7.3 Copper area instead of a heatsink

Use only θJA-versus-copper data that a maker publishes for the package. Richtek AN044 (SOT-223, still air) gives 135 °C/W on the 16 mm² footprint, 107 °C/W at 100 mm² and 50 °C/W at 2500 mm². The `copper` subcommand interpolates between such points linearly in log(area) (computed) and refuses to extrapolate.

```
thermal_calc.py copper --preset richtek-an044-sot223 --area 400 --power 0.6 --ta 50
# about 82.5 C/W at 400 mm2 -> Tj 99.5 C
thermal_calc.py copper --preset richtek-an044-sot223 --theta-target 60
# about 1421 mm2
```

Returns fall off fast: 25 × the area only gets from 107 to 50 °C/W. Layout of that copper and its thermal vias is in `pcb-design/references/power-and-thermal.md` sections 5.2–5.4.

### 7.4 Derating

- Largest power at an ambient: P_max = (Tj_max − Ta) / θJA; the derating slope is 1 / θJA. TI SLVA462 example: θJA 44.5 °C/W, Tj max 125 °C gives 2.25 W at 25 °C, 1.69 W at 50 °C (computed), 0.9 W at 85 °C, slope 22.5 mW/°C.
- Resistors: the rated power holds up to a knee temperature, then falls linearly to zero. Vishay D/CRCW e3 thick-film chips are rated as P70 (at 70 °C) with a 155 °C film-temperature limit. A 0.25 W part at 85 °C may dissipate 0.25 × (155 − 85) / (155 − 70) = 0.206 W (computed). A 50 mΩ shunt at 2 A (0.2 W) uses 97 % of that: legal, no margin. Common practice is 50–60 % of the derated value.

```
thermal_calc.py resistor --r 0.05 --i 2 --rated-power 0.25 --ta 85 --knee 70 --t-zero 155 --design-fraction 0.6
```

## 8. MOSFET losses

| Loss | Formula | Source |
|---|---|---|
| Conduction | I_on² × RDS(on)_25 °C × factor(Tj) × D | ROHM AEK59-D1-0065-2 |
| Switching (hard) | 0.5 × V_DS × I_D × (t_r + t_f) × fsw | ROHM; TI SLUA618A Eq. 13–14 |
| Edge times from gate charge | t = (Q_gs2 + Q_gd) / I_G, I_G(on) = (V_drv − V_plateau) / R_on, I_G(off) = V_plateau / R_off | TI SLUA618A Eq. 11–12 |
| Gate drive | Q_g × V_drv × fsw (mostly in driver and resistors) | TI SLUA618A Eq. 9 |
| Gate-drive share inside the FET | R_g(int) / (R_drv + R_g + R_g(int)) per edge | TI SLUA618A Eq. 10 |
| Dead time (body diode) | V_SD × I_D × t_dead × fsw | ROHM |

R_on and R_off include the driver output resistance, the external gate resistor and the MOSFET's internal gate resistance. SLUA618A points out that the gate current near the Miller plateau, not the driver's peak rating, sets the switching speed.

Worked example (illustrative part values): high-side switch of a 24 V synchronous buck, 6 A, D 0.42, 300 kHz, RDS(on) 8 mΩ with a curve factor of 1.6 at 100 °C, Q_gd 6 nC, Q_gs2 2 nC, plateau 3.2 V, 10 V drive, driver 2 Ω up / 1 Ω down, R_g 4.7 Ω, R_g(int) 1.2 Ω, Q_g 22 nC, θJA 35 °C/W, Ta 60 °C:

| Item | Result |
|---|---|
| Gate current at the plateau | 0.86 A on, 0.46 A off |
| Edge times | 9.3 ns rise, 17.3 ns fall |
| Switching loss | 573 mW |
| Conduction loss | 194 mW |
| Gate drive | 66 mW total, 10.8 mW inside the MOSFET |
| Total, Tj | 778 mW, 87 °C |

```
mosfet_calc.py --id 6 --duty 0.42 --rdson 8m --rdson-factor 1.6 --factor-temp 100 \
    --vds 24 --fsw 300k --qgd 6n --qgs2 2n --vplateau 3.2 --vdrive 10 \
    --rdrv-on 2 --rdrv-off 1 --rg 4.7 --rg-int 1.2 --qg 22n --ta 60 --theta-ja 35 --tj-max 150
```

Dropping R_g to 0 Ω cuts the total to 424 mW (computed) at the price of faster edges, more ringing and more EMI (common practice). With `--rdson-tc` (the %/°C slope of the datasheet curve) instead of a factor, the script solves Tj and RDS(on) together and reports thermal runaway when they do not converge. SLUA618A quotes about 0.7–1 %/°C as a typical slope; use the curve of your part. Not modelled: C_oss charging loss, reverse recovery, ringing.

## 9. Battery life

1. List each state per cycle: current at the rail and its duration (`--state sleep:3uA:rest` fills the period).
2. Convert to battery current: LDO adds Iq; a switcher scales by V_rail / (η × V_bat) and adds Iq; give a per-state efficiency because switcher efficiency drops at microamp loads.
3. Average = Σ(I × t) / period + always-on loads (`--extra`) + self-discharge as a current (capacity × %/year / 8766 h, computed).
4. Usable capacity = rated × derating factors from the cell maker's curves (temperature, cut-off voltage, pulse load, ageing).

Cell data: Energizer rates the CR2032 at 235 mAh to 2.0 V on a continuous 15 kΩ load (about 0.19 mA) at 21 °C, with about 1 % per year self-discharge and −30 to 60 °C operation. Its pulse test uses 400 Ω for 2 s; heavier pulses lower the usable capacity. Energizer gives the L91 lithium AA a 25-year shelf life at 21 °C and −40 to 60 °C operation, with capacity-versus-temperature curves but no table.

Worked example (computed; load currents illustrative): CR2032 sensor node waking every 60 s.

```
battery_life.py --period 60s --regulator none --capacity 235mAh --self-discharge 1 \
    --state sleep:3uA:rest --state measure:1.2mA:20ms --state radio:15mA:6ms \
    --derate temperature:0.8 --derate pulse:0.9
```

| State | Battery current | Time per cycle | Share of charge |
|---|---|---|---|
| sleep | 3 µA | 59.97 s | 58 % |
| radio | 15 mA | 6 ms | 29 % |
| measure | 1.2 mA | 20 ms | 7.7 % |
| self-discharge | 0.27 µA | always | 5.2 % |

Average 5.17 µA. Life 5.19 years without derating, 3.74 years with the two example factors (0.8 × 0.9). Sleep current dominates, so a 1 µA saving there is worth more than halving the measurement time. The derating factors above are placeholders: read them from the curves for your cell, temperature and pulse load.

Measure the profile on real hardware rather than trusting datasheet typicals. A small accumulator in firmware gives the time per state; `now_us()` stands for any free-running microsecond timer on the MCU (your own hook):

```c
#include <stdint.h>

typedef enum { ST_SLEEP, ST_MEASURE, ST_RADIO, ST_COUNT } pwr_state_t;

extern uint64_t now_us(void);              /* platform hook: monotonic microseconds */

static uint64_t time_in_state[ST_COUNT];
static pwr_state_t current_state = ST_SLEEP;
static uint64_t entered_at;

void pwr_state_set(pwr_state_t next)
{
    uint64_t t = now_us();
    time_in_state[current_state] += t - entered_at;
    current_state = next;
    entered_at = t;
}

/* Call once per reporting period, then feed the averages to battery_life.py. */
void pwr_state_report(uint64_t period_us, void (*out)(int state, uint64_t us))
{
    pwr_state_set(current_state);          /* close the running interval */
    for (int s = 0; s < ST_COUNT; s++) {
        out(s, time_in_state[s]);
        time_in_state[s] = 0;
    }
    (void)period_us;
}
```

If the timer stops in deep sleep, count only the awake states and let the `rest` state fill the period. Measure the currents themselves with a current meter or a shunt (`electronics-fundamentals/references/measurement-and-debug.md`).

## 10. Traps that break the numbers

| Trap | What happens | What to do |
|---|---|---|
| Inductor picked by one current rating | Isat is the current where inductance has dropped by a stated percentage; Irms is the current for a stated temperature rise (Coilcraft: typically 40 °C for power inductors, 15 °C for chip inductors). Either can be the lower one. Past Isat the ripple and peak current climb | Check Isat ≥ peak (and ≥ the switch current limit for overload, common practice) and Irms rating ≥ RMS current |
| Ceramic capacitance taken from the marking | X5R/X7R lose capacitance as DC voltage rises; C0G does not (Murata) | Read the maker's DC-bias curve at Vout; enter the effective value with `--cout` |
| Minimum on-time ignored | At high Vin and low Vout the part skips pulses or the output rises | Check t_on at Vin max; lower fsw or convert in two steps |
| LDO dropout typical at 25 °C | Dropout grows with temperature and current (TLV755P: 150 mV typical, 238 mV maximum over −40–125 °C, 500 mA) | Use the table maximum over the full temperature range |
| θJA from the datasheet used as a board value | JEDEC board results; TLV755P: 231.1 °C/W on JEDEC, 100.8 °C/W on the EVM | Use a maker figure for your copper, or measure with ψJT |
| Boost efficiency left out | Switch current underestimated, current limit hit at Vin min | Put the datasheet efficiency at Vin min and full load in D |
| Input range crosses D = 0.5 | Input capacitor RMS current is Iout / 2 there, above the Vin-min figure | Rate C_in for Iout / 2 |
| UVLO divider from typical values only | Start and stop move by volts over the EN spread | Run `uvlo` with MIN:TYP:MAX values |
| Series drops forgotten | Regulator below VIN min or UVLO at the low end of the source | Run `source-check` with every drop at full load |
| Ground current in dropout | Some LDOs draw much more Ignd as Vin approaches Vout (common practice) | Read the Ignd-versus-Vin plot for battery designs |

## 11. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Buck output rises or jitters at high input, light load fine | t_on below t_on(min) | Lower fsw; check with `buck --ton-min` |
| Buck drops out at low input under load | Duty limit plus R_DS(on) and DCR drops | `buck --dmax/--toff-min --rdc --rdson-hs`; raise Vin or lower fsw |
| Inductor hot but current within Isat | RMS (DCR plus core) loss above the Irms rating | Larger inductor, lower DCR, or lower ripple |
| Converter trips current limit at turn-on or load step | Peak = Iout + ΔI_L / 2 close to I_LIM(min); output capacitance charging | Check `I_LIM(min) − ΔI_L / 2`; add soft start |
| Output ripple higher than computed | DC-bias loss of ceramics, ESR, or ESL spikes | Effective C, ESR budget; measure with a short ground spring |
| Converter hiccups on USB with a diode-OR | Input below UVLO rising after the diode drop | `source-check`; ideal-diode controller |
| Never starts on the weakest supply | UVLO start voltage high in a tolerance corner | `uvlo --source-min`; lower Vstart |
| LDO goes into thermal shutdown on the bench | θJA of the real board higher than assumed, or Vin max higher | Measure Tcase, compute Tj with ψJT; buck pre-regulator |
| MOSFET hotter than the conduction estimate | Switching loss, slow gate drive, RDS(on) at hot Tj | `mosfet_calc.py` with gate-charge inputs and the curve factor |
| Battery dies far earlier than computed | Sleep current higher than datasheet typical, pulse derating, cold | Measure each state; add `--derate`; check `--max-current` |

## Corrections to common advice

- "Use the datasheet θJA to get Tj on your board." θJA is measured on a JEDEC test board and is meant for comparing packages; the board alone can shift it by about 50 % (TI SPRA953D). The TLV755P lists 231.1 °C/W (JEDEC) against 100.8 °C/W (its EVM) for the same package.
- "Tj = Tcase + P × θJC." SPRA953D calls this invalid for a measured case temperature, because most heat leaves through the board; use ψJT (Tj = Tcase + P × ψJT). θJC is for heatsink design.
- "An inductor's current rating is its saturation current." Saturation and RMS (temperature-rise) ratings are separate limits and either may be lower (Coilcraft Doc 361).
- "A 10 µF ceramic gives 10 µF." X5R/X7R capacitance falls with DC bias; only temperature-compensating types such as C0G avoid it (Murata).
- "Buck duty is Vout / Vin." TI SLVA477B divides by efficiency as well; for a boost, SLVA372D requires it in D because the converter also supplies its own losses.
- "Size the input capacitor's RMS current at Vin min." It is largest at D = 0.5, where it equals Iout / 2 (TI TPS54560 Eq. 38); a wide input range often passes through that point.
- "USB is 5 V." A USB 2.0 high-power port guarantees 4.75 V at its connector, a low-power port 4.40 V, before cable drops (Maxim / ADI AN3607 quoting USB 2.0).
- "A 0.25 W resistor can take 0.25 W." Only up to its derating knee; thick-film chips are rated at 70 °C with a 155 °C film limit (Vishay D/CRCW e3), so at 85 °C the same part allows about 0.21 W (computed).
- "Battery life = capacity / average current." Add self-discharge (about 1 %/year for a CR2032, Energizer) and derate capacity for temperature, cut-off voltage and pulse load; the rated 235 mAh is at a 15 kΩ continuous load to 2.0 V.
- "RDS(on) on page 1 is what you get." It is a 25 °C value; silicon MOSFETs typically rise about 0.7–1 %/°C (TI SLUA618A). Read the normalised curve at your Tj.

## Sources

- https://www.ti.com/lit/an/slva477b/slva477b.pdf
- https://www.ti.com/lit/an/slva372d/slva372d.pdf
- https://www.ti.com/lit/an/slta055/slta055.pdf
- https://www.ti.com/lit/ds/symlink/tps54560.pdf
- https://www.ti.com/lit/ds/symlink/tps54202.pdf
- https://www.ti.com/lit/ds/symlink/tps54331.pdf
- https://www.ti.com/lit/ds/symlink/lm317.pdf
- https://www.ti.com/lit/ds/symlink/tlv755p.pdf
- https://www.ti.com/lit/an/slva079/slva079.pdf
- https://www.ti.com/lit/an/spra953c/spra953c.pdf (served as revision D, March 2024)
- https://www.ti.com/lit/an/slva462/slva462.pdf
- https://www.ti.com/lit/an/slua618a/slua618a.pdf
- https://fscdn.rohm.com/en/products/databook/applinote/ic/power/switching_regulator/power_loss_appli-e.pdf
- https://www.richtek.com/~/media/AN PDF/AN044_EN.pdf
- https://www.vishay.com/docs/20035/dcrcwe3.pdf
- https://www.coilcraft.com/en-us/resources/application-notes/current-and-temperature-ratings/
- https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0005
- https://data.energizer.com/pdfs/cr2032.pdf
- https://data.energizer.com/pdfs/l91.pdf
- https://www-cce.cldnet.analog.com/media/en/technical-documentation/tech-articles/usb-battery-charging-overview--maxim-integrated.pdf
