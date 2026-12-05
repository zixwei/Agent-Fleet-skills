# Tolerance and worst-case analysis

Use this file to find out whether a circuit still meets its specification when every part is at the edge of its tolerance, over temperature and over life: which variations to include, how to stack them (worst case, corners, RSS, Monte Carlo, sensitivity), which E-series values and tolerances to pick, and how to report the result. The worked examples run with `scripts/what_if.py` and `scripts/eseries.py`. Elsewhere: running ngspice in `circuit-simulation/references/ngspice-guide.md`; resistor and capacitor types, derating, DC bias and ageing in `electronics-fundamentals/references/passives-and-rlc.md`; references, ADC front ends and offset budgets in `electronics-fundamentals/references/analog-and-opamps.md`; LDO and converter accuracy in `electronics-fundamentals/references/power-and-batteries.md`; part availability in `pcb-design/references/part-selection.md`.

## Quick rules

- Start from the specification: which output, which limits, over which temperature range and lifetime. A tolerance study without a pass/fail limit has no conclusion.
- Include every source of variation: initial tolerance, temperature coefficient, ageing, supply and reference accuracy, and for class II MLCCs DC bias. Initial tolerance is often not the largest term.
- Run a sensitivity pass first (2n + 1 runs). It shows which parts matter and which corners to run.
- Worst case (all parts at the extreme that hurts) is the guarantee. RSS and Monte Carlo describe a production spread under assumptions about the distributions.
- Manufacturers guarantee limits, not distributions. A Gaussian with tolerance = 3σ is an assumption; for a uniform spread σ = t/√3, and an RSS that assumes 3σ underestimates the 3σ spread by a factor √3.
- Corners find the extreme only when the output is monotonic in each parameter. For peaks, resonances and anything with a maximum inside the range, add a Monte Carlo or a sweep.
- Full corners grow as 2ⁿ. Keep n at 10 or below (1024 runs); `what_if.py` caps there and keeps the ten most sensitive parameters.
- Dividers: the ratio error is what matters. Sensitivity of a divider output to each resistor is R1/(R1 + R2) or less, so a 1 % pair gives at most ±2 × S % on the ratio.
- A ±5 % part covers the 10 % step between E24 values, a ±1 % part about the 2.4 % step of E96: E24 goes with 5 %, E96 with 1 %. E24 values are also sold in 1 %.
- Thick film: ±100 ppm/K at 1 % (±200 ppm/K at 5 % or below 10 Ω) and up to 1 % drift after 1000 h at rated power (Vishay CRCW). Thin film: down to ±10 ppm/K and 0.05 % after 1000 h (Vishay TNPW). Precision ratios need thin film.
- C0G is 0 ± 30 ppm/°C from −55 to +125 °C; X7R and X5R are ±15 % over their ranges before DC bias and ageing. Timing and filter capacitors are C0G unless the spread has been budgeted.
- An MCU supply used as an ADC reference is usually the largest error in the chain. Use a reference or a ratiometric measurement (`electronics-fundamentals/references/analog-and-opamps.md` section 9).
- Snap values to a series before the tolerance run (`--snap E96`), so the study covers the parts that will be bought.
- Report nominal, worst-case minimum and maximum, the corner that gives each, the RSS or Monte Carlo spread, the assumptions, and pass/fail against the limit.

## 1. What a tolerance study answers

A tolerance study answers one of three questions, and the method follows from it:

| Question | Method | Result |
|---|---|---|
| Will every unit meet the limit, always? | worst case: corners, or sensitivity-directed corners | guaranteed bounds |
| What spread will production show? | RSS estimate or Monte Carlo with stated distributions | σ and an expected range |
| Which part should be tighter or which value should change? | sensitivity table, then sweeps of the important parameter | ranking and a suggested value |

Write the question down with its limit before running anything, for example "ADC code at 12 V input stays within 3000 ± 3 % from 0 to 70 °C over 5 years". That sentence names the output (`code`), the limits, the temperature range (which TCR terms to include) and the life (which ageing term).

## 2. Sources of variation

| Source | Typical size | Notes and source |
|---|---|---|
| Thick-film resistor, initial | ±1 % or ±5 % | Vishay CRCW e3: E24/E96 at 1 %, E24 at 5 % |
| Thick-film TCR | ±100 ppm/K (1 %), ±200 ppm/K (5 %, or 1 Ω–9.76 Ω) | Vishay CRCW e3 |
| Thick-film drift | ≤ 1 % after 1000 h, ≤ 2 % after 8000 h at 70 °C and rated power | Vishay CRCW e3 endurance table; a lightly loaded part drifts less, but the datasheet guarantees only these limits |
| Thin-film resistor, initial | ±0.1 %, ±0.5 %, ±1 % | Vishay TNPW e3 |
| Thin-film TCR | ±50, ±25, ±15 or ±10 ppm/K (tighter grades in narrower value ranges) | Vishay TNPW e3 |
| Thin-film drift | ≤ 0.05 % after 1000 h, ≤ 0.1 % after 8000 h (general mode, 70 °C, rated power) | Vishay TNPW e3 |
| C0G capacitor | tolerance F 1 %, G 2 %, J 5 %; 0 ± 30 ppm/°C, −55 to +125 °C; no DC-bias effect | TDK commercial MLCC catalogue |
| X7R / X5R capacitor | K 10 % or M 20 %; ±15 % over −55…+125 °C (X7R) or −55…+85 °C (X5R); ageing about 2.5 % (X7R) and 6 % (X5R) after 1000 h; DC bias can remove most of the value | ADI/Maxim (X7R range), TDK catalogue (X5R range, tolerance codes); Würth SN011 ageing and ADI DC-bias data as summarised in `electronics-fundamentals/references/passives-and-rlc.md` section 2 |
| Voltage reference | REF3030: ±0.2 %, 75 ppm/°C | `electronics-fundamentals/references/analog-and-opamps.md` section 9 |
| MCU ADC | ESP32-S3: ±5 mV calibrated at 0 dB, ±50 mV at 12 dB attenuation | `electronics-fundamentals/references/analog-and-opamps.md` section 12 |
| Regulator output or reference pin | read the datasheet accuracy over line, load and temperature | the examples below use stated assumptions, not a specific part |
| Simulation model | as large as any part tolerance when a generic model is used | state the model's limits (header of each file in `models/`) |

Converting a temperature coefficient: ΔR/R = TCR × ΔT. A ±100 ppm/K resistor from 25 °C to 85 °C moves up to ±0.6 %; a ±25 ppm/K thin-film part ±0.15 % (computed). Two resistors of the same type in the same package family often drift in the same direction, which helps a ratio, but a datasheet TCR limit is per resistor and promises no tracking. Count tracking only for parts that specify it, such as resistor networks with a tracking TCR (common practice).

## 3. E-series and tolerance

IEC 60063 defines the preferred-number series. Their values per decade and the tolerances they are sold with:

| Series | Values per decade | Step between values | Usual tolerance | Values |
|---|---|---|---|---|
| E6 | 6 | 47 % | ±20 % | 1.0 1.5 2.2 3.3 4.7 6.8 |
| E12 | 12 | 21 % | ±10 % | E6 plus 1.2 1.8 2.7 3.9 5.6 8.2 |
| E24 | 24 | 10.1 % | ±5 % (also ±2 %, and E24 values in ±1 %) | E12 plus 1.1 1.3 1.6 2.0 2.4 3.0 3.6 4.3 5.1 6.2 7.5 9.1 |
| E48 | 48 | 4.9 % | ±2 % | every second E96 value |
| E96 | 96 | 2.4 % | ±1 % | 1.00 1.02 1.05 1.07 1.10 … 9.53 9.76 |
| E192 | 192 | 1.2 % | ±0.5 %, ±0.25 %, ±0.1 % | 1.00 1.01 1.02 1.04 … 9.88 |

- The step is 10^(1/n): 1.1007 for E24, 1.0243 for E96 (computed). A ±t % part spans 2t %, so ±5 % parts fill the E24 gaps and ±1 % parts fill most of the E96 gaps. That is why the series and tolerances are paired.
- E6, E12 and E24 are historical two-digit lists: 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7 and 8.2 differ from round(10^(i/24)). E48, E96 and E192 are round(10^(i/n)) to three digits, with one exception, 9.20 in E192 (the formula gives 9.19). `scripts/eseries.py` builds them this way and its tests compare E96 with Vishay's table.
- E96 does not contain most E24 values (4.75k, not 4.7k), but 1 % E24 values are stocked (`electronics-fundamentals/references/passives-and-rlc.md` section 1.2).
- Capacitors are mostly E6 or E12; inductors E6 to E12.

Finding values:

```bash
python3 scripts/eseries.py nearest 4.95k --series E96            # 4.99k, +0.81 %
python3 scripts/eseries.py divider --vin 15 --vout 2.85 --series E96 --rtotal 20k:100k
#   best R1 = 43.2k, R2 = 10.2k, ratio 0.19101 (+0.53 %), worst case +/-1.63 % with 1 % parts
python3 scripts/eseries.py ldo --vref 0.8 --vout 3.3 --series E96
#   best R1 = 3.57k, R2 = 1.15k (or 35.7k / 11.5k): 3.2835 V (-0.50 %)
```

The divider search reports the ratio's own worst case for the series tolerance (R1 high and R2 low, and the reverse). Add the reference or input tolerance on top.

## 4. Stack-up methods

Let an output y depend on parameters xᵢ with tolerances tᵢ (as a fraction). The normalised sensitivity is Sᵢ = (∂y/∂xᵢ)·(xᵢ/y): a 1 % change of xᵢ moves y by Sᵢ %.

| Method | Estimate of the output spread | Runs | Assumes |
|---|---|---|---|
| Linear worst case | Δy/y ≈ Σ \|Sᵢ\|·tᵢ | 2n + 1 | small, monotonic effects |
| Directed worst case | run the corner where every xᵢ sits at the end that raises y (and the one that lowers it) | 2n + 1 + 2 per output | monotonic in each xᵢ |
| Full corners | min and max over all 2ⁿ combinations of extremes | 2ⁿ + 1 | extremes occur at corners |
| RSS | Δy/y ≈ √(Σ (Sᵢ·tᵢ)²) | 2n + 1 | independent parameters, each tᵢ the same multiple of σ |
| Monte Carlo | statistics of N random runs | N (200–10 000) | the distributions you choose |

Examples of sensitivities (derived):

- Divider out = Vin·R2/(R1 + R2): S_R2 = R1/(R1 + R2), S_R1 = −R1/(R1 + R2), S_Vin = 1. For 39k/10k, |S| = 0.796.
- ADC code = Vadc/VREF × 2ᴺ: S_VREF = −1. The reference adds one for one.
- RC cut-off fc = 1/(2πRC): S_R = S_C = −1.
- Adjustable regulator Vout = VREF(1 + R1/R2): S_VREF = 1, S_R1 = −S_R2 = R1/(R1 + R2).

Statistics behind RSS: if each tolerance is 3σ of a Gaussian, the RSS of the tolerances is the 3σ spread of the output. If a part is uniformly spread inside ±t, its σ is t/√3 = 0.577t, and the 3σ spread of the output is √3 ≈ 1.73 times the RSS of the tolerances (computed). Use RSS as an expected spread, never as a guarantee.

Monte Carlo practice:

- Fix the seed so results can be repeated (`--seed`).
- Use the mean and σ of a few hundred runs and extrapolate ±3σ rather than reading the minimum and maximum of 200 runs: a 3σ tail event (0.135 % per side) appears about once in 740 runs.
- `what_if.py --dist gauss` draws a Gaussian with σ = t/3, truncated at ±t; `--dist uniform` is the pessimistic choice for parts with unknown distribution.
- Correlated parameters (two resistors from one reel, a capacitor bank on one temperature) are not independent. Model them as one parameter or accept a pessimistic result.

## 5. Choosing the corners that matter

1. List every parameter with its nominal and total tolerance (initial + TCR × ΔT + ageing for the life you need). Include supply, reference, temperature and load if they vary.
2. Run the sensitivity pass: `what_if.py --mode sensitivity`. It runs each parameter at −t and +t with the others at nominal, prints Δ per parameter, a linear worst-case estimate and an RSS half-span, then runs the two directed worst-case corners per measure.
3. Drop parameters whose share of every output's spread is below about 1 % (`--sensitivity-first --sensitivity-threshold 1`), or hold them at nominal and note it.
4. Run full corners on what remains (`--mode corners`), at most ten parameters. With more, `what_if.py` keeps the ten most sensitive and warns.
5. If an output is not monotonic (a filter's peak gain, a resonance, a loop's phase margin), add a Monte Carlo (`--mode montecarlo --runs 1000`) and compare.
6. Treat temperature as its own corner: run the cold and hot cases by changing the TCR-affected values (or `.temp`, if the models carry temperature coefficients) and combine the results in the report.

## 6. Temperature and ageing in the budget

Build the total tolerance of each part before the run. For a 1 % thick-film resistor on a 0–70 °C product with a 25 °C reference:

| Term | Value |
|---|---|
| initial | ±1.0 % |
| TCR ±100 ppm/K × 45 K | ±0.45 % |
| endurance limit (1000 h at rated power) | ±1.0 % (upper bound for a lightly loaded part) |
| worst-case total | ±2.45 % |

The same budget for a 0.1 %, ±25 ppm/K thin-film part: ±0.1 + 0.11 + 0.05 = ±0.26 % (computed from the Vishay TNPW limits). For a ratio that must hold to a fraction of a percent over life, only thin film (or a matched network) works.

Capacitors: a C0G filter capacitor adds ±30 ppm/°C × 45 K = ±0.14 % to its tolerance; an X7R in the same place adds up to ±15 % for temperature alone, plus ageing and DC bias (`electronics-fundamentals/references/passives-and-rlc.md` section 2.2).

## 7. Worked example: voltage divider into an ADC

Specification: read a 12 V nominal, 15 V maximum input with a 12-bit ADC; every unit must stay inside the ADC range at 15 V and read 12 V within ±2 %. Netlist: `examples/divider_adc_corners.cir` (R1V, R2V, VREF are `.param` values).

### 7.1 With the 3.3 V supply as reference (assumed ±1 %)

Nominal: Vadc = 12 × 10/49 = 2.4490 V, code = 2.4490/3.3 × 4096 = 3039.7; at 15 V, 3.061 V (computed and simulated).

```bash
python3 scripts/what_if.py examples/divider_adc_corners.cir --mode corners \
    --tol R1V=39k:1% --tol R2V=10k:1% --tol VREF=3.3:1% --only code vadc_15
```

| Output | Nominal | Worst-case min | Worst-case max | Corner at max |
|---|---|---|---|---|
| code at 12 V | 3039.7 | 2962.0 (−2.56 %) | 3119.6 (+2.63 %) | R1 −1 %, R2 +1 %, VREF −1 % |
| Vadc at 15 V | 3.0612 V | 3.0128 V | 3.1102 V | R1 −1 %, R2 +1 % |

Hand check of the maximum: 12 × 10.1/(38.61 + 10.1) / 3.267 × 4096 = 3119.6. The sensitivity run gives an RSS half-span of 45.8 codes (±1.5 %). Verdict: the ±2 % limit fails in the worst case (±2.6 %) although the typical spread looks fine. The reference is the largest single term (S = −1 against 0.8 for each resistor).

### 7.2 With a ±0.2 % 3.0 V reference

A REF3030-class reference halves the error but needs a new ratio: 15 V must stay below 3.0 V. `eseries.py divider --vin 15 --vout 2.85` gives R1 = 43.2k, R2 = 10.2k (ratio 0.19101).

```bash
python3 scripts/what_if.py examples/divider_adc_corners.cir --mode corners \
    --tol R1V=43.2k:1% --tol R2V=10.2k:1% --tol VREF=3.0:0.2% --only code vadc_15 headroom_15
```

| Resistors | code at 12 V: nominal, min, max | Vadc at 15 V max | Headroom at 15 V, min |
|---|---|---|---|
| 1 % thick film | 3129.5, 3073.1 (−1.80 %), 3186.9 (+1.83 %) | 2.912 V | 82 mV |
| 0.1 % thin film | 3129.5, 3118.2 (−0.36 %), 3140.9 (+0.36 %) | 2.870 V | 124 mV |

With 1 % parts a 1000-run Monte Carlo (Gaussian, t = 3σ, seed 1) gave σ = 12.1 codes (0.39 %) and a range of −1.24 % to +1.27 %, the RSS half-span 36.4 codes (1.16 %). Both meet ±2 %, but only worst case guarantees it, and the 1 % design passes the initial-tolerance budget with about 0.2 % to spare. Add the life terms from section 6 (±0.45 % TCR and up to ±1 % drift per resistor, ±2.45 % in total) and the 1 % design fails: 2 × 0.809 × 2.45 % + 0.2 % = ±4.2 % on the code (computed with S = R1/(R1 + R2) = 0.809). The thin-film divider gives 2 × 0.809 × 0.26 % = 0.42 %, plus the reference's 0.2 % initial and 75 ppm/°C × 45 K = 0.34 % drift: ±0.96 %, inside ±1 % but only just.

Still missing from the budget: the ADC's own gain and offset error (an ESP32-S3 needs 12 dB attenuation for a 2.9 V signal and is specified at ±50 mV there after calibration, 1.7 % of full scale, which would dominate everything above; use an ADC with an external reference input or an external ADC), the input's source impedance against the ADC's sampling time (R1 ∥ R2 = 8.2 kΩ; `electronics-fundamentals/references/analog-and-opamps.md` section 12), and the input divider's own leakage paths.

## 8. Worked example: RC low-pass cut-off spread

`examples/rc_lowpass_ac.cir`: R = 10 kΩ, C = 10 nF, fc = 1591.5 Hz. Since S_R = S_C = −1, the worst case is fc/((1 ± tR)(1 ± tC)).

| Capacitor | Hand worst case | Simulated corners (what_if.py) | Monte Carlo, 500 runs, uniform |
|---|---|---|---|
| X7R ±10 %, R ±1 % | 1/(1.01·1.10) = −10.0 %, 1/(0.99·0.90) = +12.2 % | 1432.5 to 1786.2 Hz (−9.99 % / +12.23 %) | −9.4 % / +11.9 %, σ = 92.8 Hz |
| C0G ±5 %, R ±1 % | −5.7 %, +6.3 % | 1500.8 to 1692.2 Hz (−5.71 % / +6.33 %) | — |

The spread is asymmetric because fc goes as 1/C. RSS (√(1² + 10²) = 10.05 %) hides that asymmetry and the larger upper excursion.

Temperature and bias, by hand: the X7R's ±15 % over temperature stacks with its ±10 % tolerance to a capacitance of 0.765 to 1.265 times nominal, so fc ranges from −21 % to +31 % (R at nominal) before DC bias and ageing (computed). The C0G version adds only ±0.14 % over 0–70 °C. For an anti-alias filter whose corner must stay above the signal band and below Nyquist, this decides the dielectric.

## 9. Worked example: LDO feedback divider

An adjustable LDO sets Vout = VREF·(1 + R1/R2) + I_FB·R1, with I_FB the feedback pin's bias current. Assumptions for the example (check your regulator's datasheet): VREF = 0.8 V ±1 % over temperature, I_FB within ±50 nA, 1 % resistors. Target 3.3 V; `eseries.py ldo --vref 0.8 --vout 3.3 --series E96` gives R1/R2 = 3.57/1.15 (3.2835 V, −0.50 %, the closest E96 ratio).

A test bench needs no regulator model, only the loop equation. Save as `ldo_fb.cir`:

```spice
LDO feedback divider: Vout = VREF*(1 + R1/R2) + IFB*R1
.param VREF=0.8 R1V=35.7k R2V=11.5k IFB=0
VR ref 0 DC {VREF}
EAMP out 0 ref fb 1e6
R1 out fb {R1V}
R2 fb 0 {R2V}
IB fb 0 DC {IFB}
VD dummy 0 DC 0
RD dummy 0 1k
.dc VD 0 1 0.5
.meas dc vout find v(out) at=0.5
.end
```

```bash
python3 scripts/what_if.py ldo_fb.cir --mode corners \
    --tol VREF=0.8:1% --tol R1V=35.7k:1% --tol R2V=11.5k:1% --tol IFB=0:50n
```

(`IFB=0:50n` is an absolute tolerance around a zero nominal.)

| Divider | Nominal | Worst case | RSS half-span | Monte Carlo, 1000 runs |
|---|---|---|---|---|
| 35.7k / 11.5k | 3.2835 V | 3.2002 to 3.3688 V (−2.54 % / +2.60 %) | 48.1 mV (1.46 %) | σ = 15.5 mV, range −1.40 % / +1.50 % |
| 357k / 115k | 3.2835 V | 3.1843 to 3.3850 V (−3.02 % / +3.09 %) | — | — |

Hand check: S_VREF = 1, S_R1 = −S_R2 = 35.7/47.2 = 0.756, so the linear worst case is 1 + 2 × 0.756 = 2.51 % (simulated 2.54 % with the bias current), and the RSS √(1 + 0.756² + 0.756²) = 1.46 %. The bias current adds I_FB·R1 = 50 nA × 35.7 kΩ = 1.8 mV, but 17.9 mV with ten times the resistance: high-value feedback dividers save quiescent current and cost accuracy. If the rail must stay within ±3 % (a 3.3 V logic rail, for instance), the 35.7k/11.5k design passes with margin and the 357k/115k design fails narrowly, before the regulator's own load and line regulation are added.

## 10. Reporting the result

Give the reader enough to repeat and to judge:

| Item | Example |
|---|---|
| Question and limit | code at 12 V within 3000 ± 2 %, 0–70 °C, 5 years |
| Circuit and models | `divider_adc_corners.cir`, ideal ADC, ngspice 42 |
| Parameters and tolerances | R1 43.2k ±1 %, R2 10.2k ±1 %, VREF 3.0 V ±0.2 % (initial only) |
| Method | 2³ corners + nominal; sensitivity pass; 1000-run Monte Carlo, Gaussian t = 3σ, seed 1 |
| Result | nominal 3129.5; worst case 3073.1 to 3186.9 (−1.80 % / +1.83 %) at R1+/R2−/VREF+ and R1−/R2+/VREF−; MC σ 0.39 % |
| Verdict | meets ±2 % on initial tolerance; fails once TCR and drift are added; use 0.1 % thin film |
| Not included | ADC gain/offset error, source impedance vs sampling, PCB leakage |

`what_if.py --csv runs.csv` writes one row per run for a table or plot; `--spec MEAS=MIN:MAX` turns the verdict into an exit code (1 = violated) for a regression test.

## 11. Corrections to common advice

- "RSS is the realistic worst case." RSS is a statistical estimate under independence and an assumed distribution; with uniform spreads it underestimates the 3σ spread by √3. The guarantee is the worst case.
- "Check the corners and you have the extremes." Only for monotonic outputs. Peak gain, resonance and phase margin can reach their extreme inside the box; add Monte Carlo or a sweep.
- "200 Monte Carlo runs give the min and max." They give a sample. A 3σ tail appears about once in 740 runs per side; extrapolate from σ.
- "Use 1 % resistors and the divider is 1 % accurate." The ratio can move by up to 2 × S × 1 %, then temperature and drift add their share; thick-film endurance alone allows 1 % after 1000 h at rated power.
- "4k7 in the netlist is 4.7 kΩ." Not in plain ngspice: it is read as 4 kΩ without a warning (`ngspice-guide.md` section 1.2). `what_if.py` and `spice_run.py` write plain numbers.
- "E96 contains the E24 values." It contains only 1.0, 1.1, 1.3, 1.5, 2.0 and 7.5 of them (checked with `eseries.py`); 1 % parts in E24 values are made anyway.

## Sources

- Vishay D/CRCW e3 thick-film chip resistors, document 20035, revision 14-Apr-2026: https://www.vishay.com/docs/20035/dcrcwe3.pdf (tolerance and TCR by range, endurance and damp-heat drift limits).
- Vishay TNPW e3 thin-film chip resistors, document 28758, revision 10-Apr-2026: https://www.vishay.com/docs/28758/tnpw_e3.pdf (tolerance and TCR options, long-term stability limits).
- Vishay, standard series values in a decade (E12, E24, E96, E192), document 31001: https://www.vishay.com/docs/31001/dectable.pdf (series values, tolerances per series, 92.0 in E192).
- E series of preferred numbers (summary of IEC 60063): https://en.wikipedia.org/wiki/E_series_of_preferred_numbers (E6 and E48 tolerances; secondary source).
- TDK, multilayer ceramic chip capacitors, commercial grade, general, catalogue dated August 2026: https://product.tdk.com/system/files/dam/doc/product/capacitor/ceramic/mlcc/catalog/mlcc_commercial_general_en.pdf (C0G 0 ± 30 ppm/°C, X5R ±15 %, tolerance codes).
- ADI/Maxim, temperature and voltage variation of ceramic capacitors: https://www.analog.com/en/resources/technical-articles/temperature-and-voltage-variation-ceramic-capacitor.html (class II code meaning; DC bias measurements via `passives-and-rlc.md`).
- `electronics-fundamentals/references/passives-and-rlc.md` (Würth SN011 MLCC ageing, ADI DC-bias data) and `electronics-fundamentals/references/analog-and-opamps.md` (REF3030 accuracy, ESP32-S3 ADC error), each with its own primary sources.
- ngspice User's Manual version 42, sections 2.9 and 17.8 (statistical functions `agauss`, `aunif`; parameters): https://ngspice.sourceforge.io/docs.html
- Simulation results: `scripts/what_if.py` and `scripts/eseries.py` runs on the example netlists with ngspice 42, October 2026 (all simulated numbers in sections 7–9).
