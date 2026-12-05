# Analog and timing calculations

Use this file when a design needs numbers for a small analog or timing detail: a voltage divider into an ADC (scaling, source impedance against the sample-and-hold, a pin capacitor, fault current), a passive or active filter (RC, LC, unity-gain Sallen-Key, multiple-feedback, Butterworth / Bessel / Chebyshev from tables), crystal load capacitors with the oscillator gain margin and drive level, an LED series resistor with a GPIO current check, or an RC delay (charge time, reset delay, switch debounce, NE555). Each section gives the procedure, the formulas with their sources and a worked example run with this skill's scripts: `scripts/divider_calc.py`, `scripts/filter_calc.py`, `scripts/crystal_caps.py`, `scripts/led_calc.py` and `scripts/rc_timing.py`. The basics behind them are explained once, elsewhere, and not repeated here: time constants, dividers and crystals in `electronics-fundamentals/references/passives-and-rlc.md` (sections 4, 5 and 9), MLCC DC bias in the same file (2.2), op-amp bandwidth and the Sallen-Key anti-alias example in `electronics-fundamentals/references/analog-and-opamps.md` (5, 8 and 12), LEDs in `electronics-fundamentals/references/semiconductors.md` (1.5), Schmitt inputs in `electronics-fundamentals/references/digital-interfaces.md` (2). The STM32 ADC formula and HAL calls are in `microcontrollers/references/stm32.md` (9), worst-case methods in `circuit-simulation/references/tolerance-and-worst-case.md`, E-series picks in `circuit-simulation/scripts/eseries.py`, firmware debouncing in `embedded-firmware/references/io-patterns.md` (3), and power-stage and thermal sizing in `engineering-calculators/references/power-and-thermal-calculations.md`.

## Quick rules

- Never guess the numbers that decide the answer: the ADC sampling capacitor and sample time, the Schmitt thresholds, the crystal CL, ESR and C0, the oscillator gm, the LED Vf. The scripts refuse to run, or skip that check with a warning, without them.
- A divider into an ADC is a source resistance R1 ∥ R2. It must charge the sampling capacitor to within ½ LSB in the sample time: ts ≥ (Rsrc + Rsw) × Csh × ln(2^(N+1)) (ST AN2834).
- At 12 bits that is 9.0 time constants; at 16 bits 11.8 (computed).
- A pin capacitor fixes a high source resistance only if it is at least Csh × (2^N − 1) / 0.5 (131 nF for 16 pF at 12 bits) and conversions on that pin are spaced by the recharge time tC (AN2834).
- Design the divider for the worst case: R1 high and R2 low (and the reverse) at the resistor tolerance, plus the reference tolerance. Keep the worst-case top below the ADC full scale.
- Inputs that swing below 0 V need a bias resistor to a clean reference (three-resistor network) or an op-amp; a two-resistor divider cannot shift a level.
- Check the injected current into the pin clamp at the worst fault voltage against the datasheet limit (STM32F103: ±5 mA on ordinary pins, −5/+0 mA on 5 V tolerant pins, DS5319 Table 7).
- Filter parts: C0G capacitors and 1 % tolerance (TI SLOA049D, section 12). X7R loses capacitance with bias and temperature and moves f0.
- Unity-gain Sallen-Key low-pass needs C2/C1 ≥ 4Q²; MFB needs C2/C1 ≥ 4Q²(1 + |gain|) (from the SLOA049 ratio forms, computed).
- Op-amp: open-loop gain at f0 at least 20 dB above the stage response |H| × Q (ADI MT-220); with a single-pole op-amp that is GBW ≥ 10 × |H| × Q × f0 (computed).
- High-Q stages need tolerance corners before layout: Sallen-Key Q is very sensitive to element values in high-Q sections (ADI MT-222).
- Crystal capacitors: C = 2 × (CL − Cs), not C = CL (AN2867, IQD). Cs is pins plus PCB, typically 3–7 pF (IQD).
- Crystal gain margin gm / gmcrit must exceed 5, or gmcrit must stay below the datasheet's Gm_crit_max (AN2867). Recheck after adding a series resistor.
- Keep the crystal drive level below its maximum; measure it with a ≤ 1 pF probe (AN2867).
- LED resistor: compute the current at Vf typ and at Vf max, with the supply and resistor tolerance. Compare the high corner with the GPIO pin limit, not with the absolute maximum.
- RC reset delays assume the rail steps up. With a slow ramp the delay shrinks or vanishes: use a supervisor (Espressif, CHIP_PU guidance).
- RC debounce: size both edges against the bounce time with the worst-case Schmitt thresholds (VT+ min, VT− max) and the low tolerance corner.
- NE555 astable: the output-high time is always longer than the low time; duty below 50 % needs another circuit (TI NE555 equations).

## 1. The calculators

| Script | Modes | You must supply | Formula source |
|---|---|---|---|
| `scripts/divider_calc.py` | `forward`, `design`, `adc` | Vin; for `adc` the input and ADC ranges, and N, Csh, Rsw, ts for the sampling check | Ohm's law; ST AN2834 |
| `scripts/filter_calc.py` | `rc`, `rlc`, `sk`, `mfb`, `design`, `table` | component values, or f0 and Q, or response, order and fc | TI SLOA024B, SLOA049D; ADI MT-220 |
| `scripts/crystal_caps.py` | one mode | CL; optionally Cs, F, ESR, C0, gm or Gm_crit_max, Vpp, probe C, DL max, Cm | ST AN2867; IQD |
| `scripts/led_calc.py` | one mode | supply, Vf (typ, max), current; optionally the pin and LED limits | Ohm's law; LED datasheet |
| `scripts/rc_timing.py` | `charge`, `discharge`, `reset`, `debounce`, `astable`, `mono` | voltages, thresholds, bounce time, minimum delay | RC step response; TI NE555 |

All five print a readable report or, with `--json`, one object with `status` ok / warn / fail / error. Exit codes: 0 ok or warn, 1 a check failed, 2 usage error. Settings come from the command line, then the `[<script name>]` section of `boulder.toml`, then built-in defaults (only E-series, search ranges and the AN2834 ½-LSB criterion have defaults). Component values take SI prefixes: `4k7`, `100n`, `16p`, `8M` (mega), `10m` (milli).

## 2. Dividers and ADC inputs

### 2.1 Procedure

1. Write down the input range to measure (including over-range you want to see), the fault voltage it must survive, and the usable ADC input range (full scale, or the attenuation range of the ESP32 family).
2. Read the ADC input model from the MCU datasheet: resolution N, sampling capacitor (CADC or Csh), switch resistance (RADC), and the sample time (cycles ÷ ADC clock). If the datasheet gives no model, buffer the signal or measure.
3. Run `divider_calc.py adc`. It picks the E-series set whose worst-case output stays inside the ADC range, then checks the source resistance against the sample time.
4. If the sampling check fails, choose one fix: a longer sample time, lower resistor values (more current), an op-amp buffer, or a pin capacitor with spaced conversions (`--cext`, `--rate`).
5. Add the fault check (`--vfault`, `--vclamp`, `--iinj-max`) and decide whether the pin clamp is enough or an external clamp or TVS is needed (`pcb-design/references/protection-and-mains-safety.md`).
6. Record the network, its worst-case output and its source resistance in the design notes; recheck after any change to the ADC clock.

### 2.2 Formulas

| Quantity | Formula | Source |
|---|---|---|
| Divider output | Vout = Vin × R2 / (R1 + R2) | Ohm's law |
| Source resistance | Rth = R1 × R2 / (R1 + R2) | Thevenin |
| Loading by RL | error ≈ −Rth / RL (for RL ≫ Rth) | computed |
| Three-resistor network (R1 from input, R2 to ground, R3 to Vref) | Vout = (Vin/R1 + Vref/R3) / (1/R1 + 1/R2 + 1/R3) | superposition |
| Sample time for e LSB | ts ≥ (Rsrc + Rsw) × Csh × ln(2^N / e) | AN2834 3.2.7, 4.4.3 (e = ½) |
| Largest source resistance | Rsrc,max = ts / (Csh × ln(2^N / e)) − Rsw | rearranged |
| Pin capacitor, minimum | Cext ≥ Csh × Umax / Ulsb, Umax = 2^N − 1 LSB, Ulsb = e | AN2834 4.4.3 |
| Pin capacitor, ST's choice | about 1.58 × the minimum (the wait then equals one time constant) | AN2834 4.4.3 |
| Wait between conversions | tC = −Rsrc × Cext × ln(1 − Csh × Umax / (Cext × Ulsb)) | AN2834 4.4.3 |
| Clamp current at a fault | I = (Vfault × ratio − Vclamp) / Rth | Thevenin, computed |

With e = ½ LSB the log term is AN2834's ln(2^(N+1)); many STM32 datasheets use ¼ LSB, which gives their ln(2^(N+2)) form (`microcontrollers/references/stm32.md` 9). Pass `--settle-lsb 0.25` to match a datasheet table.

Settling factor ln(2^(N+1)) and the largest source resistance for Csh = 16 pF (the AN2834 example value), Rsw = 0 and ts = 1 µs, all computed:

| Resolution | Time constants | Rsrc,max at 1 µs |
|---|---|---|
| 8 bit | 6.24 | 10.0 kΩ |
| 10 bit | 7.62 | 8.2 kΩ |
| 12 bit | 9.01 | 6.9 kΩ |
| 14 bit | 10.40 | 6.0 kΩ |
| 16 bit | 11.78 | 5.3 kΩ |

AN2834's charge-sharing example: Csh 16 pF, 12 bits, ½ LSB gives Cext ≥ 131 nF (ST uses 150 nF); the 1.58 × value is 207 nF (ST uses 220 nF); with a 150 kΩ source the wait is about 29.9 ms. In continuous conversion the pin capacitor never recovers and the error grows, so run single conversions spaced by tC (AN2834).

### 2.3 Worked example: 0–16 V into a 3.0 V ADC

Input 0–16 V (a 12 V system with margin), ADC range 0–3.0 V, 12 bits, Csh 16 pF, ts 1 µs, E96 1 % resistors. Example values only: use your MCU's model.

```
divider_calc.py adc --vin-min 0 --vin-max 16 --adc-max 3.0 --bits 12 --csh 16p --rsw 0 --ts 1u
```

Result (computed): R1 = 27.4 kΩ, R2 = 6.19 kΩ, ratio 0.1843; 16 V gives 2.948 V nominal and at most 2.997 V at the tolerance corners; 98 % of the ADC span is used. Rth = 5.05 kΩ against a limit of 6.94 kΩ, so 1 µs is enough. The divider draws 0.48 mA at 16 V.

To save current, force larger values with `--r-range 47k:1M`: the tool picks 274 kΩ / 61.9 kΩ (Rth 50.5 kΩ) and fails the sampling check, because 7.3 µs would be needed. Two fixes (computed):

- Longer sample time: 7.3 µs or more at this Rth.
- Pin capacitor: `--cext 220n --rate 50` passes. 220 nF is above the 131 nF minimum, the wait between conversions is 10.1 ms (at most 99 conversions/s on this pin) and the input corner is 14 Hz. Fine for a battery or supply monitor, wrong for anything that changes quickly.

Fault check with the 274 k / 61.9 k divider (`--vfault 40 --vclamp 3.6 --iinj-max 5m`): 40 V at the input is 7.37 V open-circuit behind 50.5 kΩ, so 0.075 mA flows into the clamp (computed), well inside the 5 mA STM32F103 limit for an ordinary pin. A 5 V tolerant (FT) pin of the same part allows no positive injection at all (DS5319 Table 7): clamp it externally or keep the divided fault voltage within the pin's input-voltage rating (DS5319 Table 6).

### 2.4 Worked example: ±10 V into 0–3.3 V

A two-resistor divider cannot map −10 V to a positive voltage. `divider_calc.py adc --vin-min -10 --vin-max 10 --adc-max 3.3 --vref 3.3 --vref-tol 1 --r-range 10k:1M` builds a three-resistor network: R1 = 43.2 kΩ from the input, R2 = 20.5 kΩ to ground, R3 = 13.7 kΩ to the 3.3 V reference. Vout = 0.1597 × Vin + 1.662 V; the worst case over 1 % resistors and a 1 % reference stays inside 0.016–3.298 V; Rth = 6.9 kΩ; the source sees 51 kΩ (computed). The reference must be clean and stiff: its noise enters the measurement through R3 (common practice: use the ADC's own reference and measure ratiometrically).

### 2.5 Pin wiring

| From | To | Part | Note |
|---|---|---|---|
| Measured voltage | node A | R1 | Takes the fault voltage: check its voltage rating and power |
| Node A | GND | R2 | Close to the MCU |
| Node A (bipolar inputs) | Vref | R3 | Same reference as the ADC |
| Node A | ADC pin | short trace, or 50–100 Ω | Series R adds to Rsrc (`--r-series`) |
| ADC pin | GND (analog) | Cext | Only with spaced conversions; C0G or X7R, close to the pin |

Firmware for the charge-sharing case: one conversion, then wait at least tC before the next conversion on that pin (STM32 HAL; the wait comes from the script):

```c
/* tC from divider_calc.py --cext ... (10.1 ms here), rounded up */
#define VBAT_WAIT_MS 11u

uint16_t vbat_read_raw(ADC_HandleTypeDef *hadc)
{
    static uint32_t last_ms;
    while ((HAL_GetTick() - last_ms) < VBAT_WAIT_MS) {
        /* let Cext recharge through the divider */
    }
    HAL_ADC_Start(hadc);                      /* single conversion mode */
    HAL_ADC_PollForConversion(hadc, 5);
    uint16_t raw = (uint16_t)HAL_ADC_GetValue(hadc);
    HAL_ADC_Stop(hadc);
    last_ms = HAL_GetTick();
    return raw;
}
```

## 3. Filters

### 3.1 Choosing a topology

| Need | Topology | Script mode | Note |
|---|---|---|---|
| One pole, slow signal, light load | RC | `rc` | Source and load resistance move fc: pass `--rs`, `--rl` |
| Power filtering, no op-amp, low loss | LC / RLC | `rlc` | Damping comes only from R, ESR, DCR and the load |
| Low to moderate Q, unity gain, non-inverting | Sallen-Key | `sk` | Few parts; Q sensitive to parts at high Q (MT-222); stop band limited by op-amp output impedance (SLOA024B) |
| Gain and filtering in one inverting stage | MFB low-pass | `mfb` | ADI MT-220: used for Q below 20 |
| Defined response of order 2–6 | cascade | `design` | Stages from TI SLOA049D tables |

### 3.2 Stage wiring and formulas

Names follow TI SLOA024B and SLOA049D so the formulas can be checked against them.

| Stage | Part | From | To |
|---|---|---|---|
| Sallen-Key low-pass | R1 | input | node X |
| | R2 | node X | op-amp + input |
| | C1 | op-amp + input | GND |
| | C2 | node X | op-amp output |
| | (unity gain) | op-amp output | op-amp − input |
| Sallen-Key high-pass | C1 | input | node X |
| | C2 | node X | op-amp + input |
| | R1 | op-amp + input | GND |
| | R2 | node X | op-amp output |
| MFB low-pass | R1 | input | node X |
| | R2 | node X | op-amp output |
| | R3 | node X | op-amp − input |
| | C1 | op-amp − input | op-amp output |
| | C2 | node X | GND |
| | (+ input) | bias: GND or mid-rail | |

| Stage | f0 | Q | Gain |
|---|---|---|---|
| RC low-pass | 1 / (2π C ((Rs + R) ∥ RL)) | — | RL / (Rs + R + RL) |
| RLC low-pass (series R, L; C to ground; RL across C) | √((R + RL) / (L C RL)) / 2π | √(L C RL (R + RL)) / (L + R RL C) | RL / (R + RL) |
| Sallen-Key low-pass, unity | 1 / (2π √(R1 R2 C1 C2)) | √(R1 R2 C1 C2) / (C1 (R1 + R2)) | 1 |
| Sallen-Key high-pass, unity | 1 / (2π √(R1 R2 C1 C2)) | √(R1 R2 C1 C2) / (R2 (C1 + C2)) | 1 |
| MFB low-pass | 1 / (2π √(R2 R3 C1 C2)) | √(R2 R3 C1 C2) / (C1 (R2 + R3 + R2 R3 / R1)) | −R2 / R1 |

Without a load the RLC Q is √(L/C) / R; driven from zero resistance into RL it is RL × √(C/L). With equal parts, unity-gain Sallen-Key low-pass and high-pass both give Q = 0.5 (SLOA024B).

Design search used by the script: for each capacitor pair from the series, solve the resistors from the SLOA049 ratio forms (R1 = mR, C2 = nC; unity-gain low-pass Q = √(mn) / (m + 1); high-pass Q = √(mn) / (n + 1); MFB Q = √(mn) / (1 + m (1 + |gain|))), snap to E-series and recompute f0 and Q. A real m exists only when C2/C1 ≥ 4Q² (Sallen-Key low-pass) or ≥ 4Q²(1 + |gain|) (MFB), computed from those forms. Errors below 0.2 % are treated as equal; ties go to resistors near the middle of `--r-range` and to less capacitance.

### 3.3 Response tables (TI SLOA049D, Tables 9-1 to 9-4)

Each second-order stage has f0 = FSF × fc (low-pass) or fc / FSF (high-pass; the low-pass to high-pass transform keeps Q). "RC" marks the first-order section of odd orders. Print any row with `filter_calc.py table --response <name> --order <n>`.

| Response | Order | Stage 1 (FSF, Q) | Stage 2 | Stage 3 |
|---|---|---|---|---|
| Butterworth | 2 | 1.000, 0.7071 | | |
| | 3 | 1.000, 1.0000 | RC 1.000 | |
| | 4 | 1.000, 0.5412 | 1.000, 1.3065 | |
| | 5 | 1.000, 0.6180 | 1.000, 1.6181 | RC 1.000 |
| | 6 | 1.000, 0.5177 | 1.000, 0.7071 | 1.000, 1.9320 |
| Bessel | 2 | 1.2736, 0.5773 | | |
| | 3 | 1.4524, 0.6910 | RC 1.3270 | |
| | 4 | 1.4192, 0.5219 | 1.5912, 0.8055 | |
| | 5 | 1.5611, 0.5635 | 1.7607, 0.9165 | RC 1.5069 |
| | 6 | 1.6060, 0.5103 | 1.6913, 0.6112 | 1.9071, 1.0234 |
| 1 dB Chebyshev | 2 | 1.0500, 0.9565 | | |
| | 3 | 0.9971, 2.0176 | RC 0.4942 | |
| | 4 | 0.5286, 0.7845 | 0.9932, 3.5600 | |
| | 5 | 0.6552, 1.3988 | 0.9941, 5.5538 | RC 0.2895 |
| | 6 | 0.3532, 0.7608 | 0.7468, 2.1977 | 0.9953, 8.0012 |
| 3 dB Chebyshev | 2 | 0.8414, 1.3049 | | |
| | 3 | 0.9160, 3.0678 | RC 0.2986 | |
| | 4 | 0.4426, 1.0765 | 0.9503, 5.5770 | |
| | 5 | 0.6140, 2.1380 | 0.9675, 8.8111 | RC 0.1775 |
| | 6 | 0.2980, 1.0441 | 0.7224, 3.4597 | 0.9771, 12.7899 |

Computed from these rows: Butterworth orders 2–6 sit at −3.01 dB at fc; Bessel orders 2, 3, 5 and 6 are within 0.02 dB of −3 dB; the order-4 Bessel row puts −3 dB at 0.992 × fc (−3.06 dB at fc). `--normalise-3db` rescales a Butterworth or Bessel table so its −3 dB point lands on fc. For the Chebyshev rows fc is the edge of the ripple band: the computed gain at fc is −1 dB or −3 dB (the ripple) for odd orders, and back at the DC level for even orders, whose DC gain sits at the bottom of the ripple.

Stages are often ordered by rising Q (common practice); whatever the order, check that no stage output clips on its own peaking (a stage with Q above 0.707 has gain above 1 near f0).

### 3.4 Procedure

1. Set the pass-band edge, the attenuation needed at a frequency (for an ADC, the Nyquist frequency) and whether step response matters (Bessel) or flat gain (Butterworth) or steepness (Chebyshev).
2. Find the order: a second-order section falls 40 dB per decade far above f0, each order adds 20 dB per decade (computed). Check with `--f`.
3. Run `filter_calc.py design` with your capacitor series (C0G stock, often E12 or E6) and resistor range.
4. Add `--tol-r` and `--tol-c` and read the f0 and Q corners of each stage.
5. Add `--gbw` with the op-amp's guaranteed gain-bandwidth and check each stage.
6. Simulate the chosen values with the op-amp model (`circuit-simulation` skill) before layout.

### 3.5 Worked example: fourth-order Butterworth at 100 Hz

```
filter_calc.py design --type lp --response butterworth --order 4 --fc 100 --f 500 \
    --gbw 1M --tol-r 1 --tol-c 5
```

Result (computed, E96 resistors, E12 capacitors):

| Stage | Target | Values | Realised | Corners (1 % R, 5 % C) |
|---|---|---|---|---|
| 1 | 100 Hz, Q 0.5412 | R1 7.15 kΩ, R2 28.7 kΩ, C1 82 nF, C2 150 nF | 100.2 Hz, Q 0.5404 | 94.5–106.5 Hz, Q 0.511–0.572 |
| 2 | 100 Hz, Q 1.3065 | R1 5.23 kΩ, R2 12.7 kΩ, C1 68 nF, C2 560 nF | 100.1 Hz, Q 1.3044 | 94.4–106.4 Hz, Q 1.24–1.38 |

Overall: −3.02 dB at 100 Hz, −55.9 dB at 500 Hz. The ADI rule needs only 0.5 kHz and 1.3 kHz of GBW; any general-purpose op-amp passes. The capacitor tolerance moves f0 by about ±6 %, over thirty times the E-series error (computed), so the capacitor class matters more than the search.

A steep filter shifts the burden to the op-amp and the parts: a 6th-order 3 dB Chebyshev at 1 kHz has a third stage with Q 12.8. By the ADI rule it needs 125 kHz of GBW, and with 1 % resistors and 5 % capacitors its Q spreads over 12.1–13.5 and its f0 over 922–1040 Hz (computed). Prefer a lower order with a passive RC after the active stage when that is enough.

### 3.6 Op-amp and part limits

- **GBW.** ADI MT-220: open-loop gain at f0 at least 20 dB above |H| × Q. `--gbw` applies it assuming a single-pole op-amp (computed form GBW ≥ 10 × |H| × Q × f0). Leave more margin for distortion and drift (common practice).
- **Sallen-Key stop band.** Far above f0 the capacitors are short circuits and the output follows the op-amp's closed-loop output impedance, so the attenuation stops improving (SLOA024B 3.5). Add a passive RC after the stage when deep rejection matters.
- **High-pass becomes band-pass.** A Sallen-Key high-pass follows the op-amp's open-loop roll-off once loop gain runs out (SLOA024B 4.5).
- **Gain-set Sallen-Key.** With equal parts Q = 1/(3 − K): K close to 3 makes Q extremely sensitive to the gain resistors and K ≥ 3 oscillates (SLOA024B). The script designs unity-gain stages only.
- **Capacitors.** C0G for anything that sets f0 (SLOA049D section 12); X7R loses capacitance with DC bias (`electronics-fundamentals/references/passives-and-rlc.md` 2.2).
- **Impedance level.** Resistors that are too low load the previous stage and the op-amp output; too high adds noise and bias-current error. The default search range of 1–100 kΩ is common practice.

### 3.7 LC example

A 10 µH, 22 µF output filter with 50 mΩ of series resistance into a 4 Ω load: f0 = 10.8 kHz, Q = 4.15, +12.4 dB peaking, −38.6 dB at 100 kHz (computed; `filter_calc.py rlc --l 10u --c 22u --r 0.05 --rl 4 --f 100k`). The script warns above Q 0.707. Damping: series resistance near Z0 = √(L/C) = 0.67 Ω, or an R–C branch across the capacitor (`electronics-fundamentals/references/passives-and-rlc.md` 6). With no load the only damping is R: a light load makes the peak much worse.

## 4. Crystal load capacitors and oscillator margin

### 4.1 Procedure (after AN2867 section 4.2)

1. Choose a fundamental-mode crystal and note CL, maximum ESR, C0, maximum drive level and, if given, Cm or pullability.
2. Read gm (or Gm_crit_max) of the oscillator from the MCU datasheet, for the drive setting you will use.
3. Check gmcrit = 4 × (ESR + Rext) × (2πF)² × (C0 + CL)²: gain margin gm/gmcrit above 5, or gmcrit ≤ Gm_crit_max. If it fails, pick a crystal with lower ESR, lower CL or lower C0.
4. Compute C1 = C2 = 2 × (CL − Cs). Estimate Cs from the pin capacitance plus layout, or use the 3–7 pF typical range (IQD); fine-tune on the first boards against a calibrated frequency.
5. Measure the drive level and add Rext if it is too high; then recheck the gain margin with ESR + Rext.
6. Optional: budget the frequency error, crystal tolerance plus load error × pullability.

### 4.2 Formulas (ST AN2867 Rev 24)

| Quantity | Formula | Section |
|---|---|---|
| Load seen by the crystal | CL = C1 × C2 / (C1 + C2) + Cs | 3.3 |
| Equal capacitors | C = 2 × (CL − Cs) | 3.3 |
| Critical transconductance | gmcrit = 4 × (ESR + Rext) × (2πF)² × (C0 + CL)² (C1 = C2) | 3.4 |
| Gain margin | gm / gmcrit > 5; or gmcrit ≤ Gm_crit_max (= gm / 5) | 3.4, 4.2 |
| Drive level | DL = ESR × Irms² | 3.5.1 |
| Current from a voltage measurement | Irms = 2πF × Vpp / (2√2) × Ctot, Ctot = C1 + Cs/2 + Cprobe | 3.5.2 |
| Current limits | Irms,max = √(DLmax / ESR); Ipp,max = 2 √(2 DLmax / ESR) | 3.5.1 |
| Series resistor, starting value | Rext = 1 / (2πF × C2) | 3.5.3 |
| Load resonance | Fp = Fs × (1 + Cm / (2 (C0 + CL))) | 3.7 |
| Pullability | Cm / (2 (C0 + CL)²) × 10⁶ ppm/pF | 3.7 |

AN2867 also gives a negative-resistance safety factor (oscillator negative resistance / ESR) of at least 5 for HSE and 3 for LSE. That is a separate, measured criterion; it does not lower the gain-margin requirement.

### 4.3 Worked examples

| Case | Command | Result (computed) |
|---|---|---|
| AN2867 example: 8 MHz, ESR 80 Ω, C0 7 pF, CL 10 pF, gm 25 mA/V, Cs 5 pF | `crystal_caps.py --cl 10p --cstray 5p --freq 8M --esr 80 --c0 7p --gm 25m` | 10 pF each; gmcrit 0.234 mA/V; margin 107 (AN2867 quotes 0.23 mA/V and 107) |
| Same crystal on an STM32G0 HSE (Gm_crit_max 1.5 mA/V, AN2867) | `... --gm-crit-max 1.5m` | passes |
| 32.768 kHz, CL 12.5 pF, Cs 3 pF | `crystal_caps.py --cl 12.5p --cstray 3p` | ideal 19 pF; 18 pF each gives 12.0 pF (−0.5 pF); 18 + 22 pF gives 12.9 pF (+0.4 pF) |
| CL 10 pF, stray unknown | `crystal_caps.py --cl 10p` | 14 pF (3 pF stray), 10 pF (5 pF), 6 pF (7 pF): warns |
| Drive level, 2 V p-p measured, 1 pF probe, DL max 50 µW (example inputs) | `... --vpp 2 --cprobe 1p --dl-max 50u` | Ctot 13.5 pF, Irms 0.48 mA, DL 18.4 µW: within the limit |

The unknown-stray row shows why the stray matters: for the AN2867 Table 2 crystal (Cm 0.027 pF, C0 5.57 pF) at CL 10 pF, pullability is 56 ppm/pF, so the 4 pF stray uncertainty alone spans about 220 ppm (computed, `--c0 5.57p --cm 0.027p`). Measure the frequency on the first boards (with a probe that does not load the oscillator, or on a buffered clock output) and adjust the capacitors.

Layout and part choice: `electronics-fundamentals/references/passives-and-rlc.md` 9 and `pcb-design/references/stackups-and-routing.md`.

## 5. LED resistors and GPIO drive

R = (Vsupply − Vdrive − n × Vf) / I, with n LEDs in series and Vdrive the voltage lost in the GPIO (VDD − VOH from the output table) or a transistor. `led_calc.py` picks the next E-series value up by default, so the typical current does not exceed the target, then computes the current at the corners: highest supply, lowest Vf and resistor at −tolerance for the maximum; the opposite for the minimum.

| Case (LED data: Kingbright, at 20 mA) | Result (computed, E24 5 %) |
|---|---|
| APT2012SURCK red (Vf 1.95 V typ, 2.5 V max) from 3.3 V at 5 mA, pin limit 8 mA | 270 Ω; 5.0 mA typ, 2.8–5.3 mA; 7 mW in the resistor; pin passes |
| APT2012ZGCK green (Vf 3.3 V typ, 4.1 V max, 25 mA max) from 5 V ± 5 % at 5 mA | 360 Ω; 4.7 mA typ, 1.7–5.7 mA |
| Three red LEDs in series from 12 V at 10 mA, 0.1 W resistor | 620 Ω; 9.9 mA typ, 6.9–10.4 mA; 64 mW: warns (over half the rating) |
| Green from 3.3 V | Vf typ equals the supply: no headroom, fails |

Points to watch:

- The Kingbright datasheets above give Vf typ and max only, which is common. Without a minimum the high corner uses Vf typ and the tool says so.
- Vf is specified at the test current; at 2–5 mA the real Vf is lower and the current a little higher than computed (read the IF–VF curve).
- Use the GPIO's recommended output current, not its absolute maximum. The STM32F103 absolute maximum is 25 mA per pin and 150 mA for the whole VDD supply (DS5319 Table 7); design well below it and check the total with `--pins` and `--total-limit`.
- A small headroom (supply barely above n × Vf) makes the current track Vf and supply: the green row varies by more than 3:1.

## 6. RC timing, reset and debounce

### 6.1 Formulas

V(t) = Vf + (V0 − Vf) × e^(−t/RC). The time to reach a threshold between V0 and Vf is t = RC × ln((V0 − Vf) / (Vth − Vf)): charging from 0 V on VDD, t = RC × ln(VDD / (VDD − Vth)); discharging from VDD, t = RC × ln(VDD / Vth). `rc_timing.py charge` and `discharge` give the time, the voltage after a time, or the R or C for a target time.

### 6.2 Reset and enable delays

The delay range spans the threshold window and the R and C tolerances. Example: Espressif recommends 10 kΩ and 1 µF on the ESP32 CHIP_PU pin and asks for at least 50 µs between a stable supply and CHIP_PU going high (t_STBL), while warning that slow, unstable or frequently cycled supplies need a supervisor (Espressif schematic checklist). Take the CHIP_PU threshold from the ESP32 datasheet. To show the method with a Schmitt buffer in front of a reset input, a TI SN74LVC1G17 at VCC 3 V switches at VT+ 1.48–1.92 V:

```
rc_timing.py reset --vdd 3.0 --vth-min 1.48 --vth-max 1.92 --r 10k --c 1u \
    --tol-r 1 --tol-c 10 --t-min 50u --ramp 1m
```

Result (computed): 6.06–11.35 ms with a step supply; with a 1 ms linear ramp, at least 5.56 ms after the rail is up. With a 20 ms ramp the capacitor trails the rail and crosses the threshold before the rail is complete: the script fails and asks for a supervisor. The ramp model integrates the RC driven by a linear supply exactly (computed).

### 6.3 Debounce

Circuit: switch to ground; R1 from VDD to the switch node; R2 from the switch node to the capacitor; capacitor to ground; Schmitt input on the capacitor. The criteria used (common practice): with the worst-case thresholds and the low tolerance corner, the release charge to VT+ through R1 + R2 and the press discharge to VT− through R2 must both take longer than the bounce time.

| Edge | Earliest crossing (sizing) | Latest crossing (latency) |
|---|---|---|
| Release (charge) | (R1 + R2)(1 − tR) C (1 − tC) ln(VDD / (VDD − VT+min)) | with VT+max and +tolerance |
| Press (discharge) | R2 (1 − tR) C (1 − tC) ln(VDD / VT−max) | with VT−min and +tolerance |

Example with the SN74LVC1G17 at 3 V (VT− 0.89–1.20 V) and a 5 ms bounce (example input; take yours from the switch datasheet or measure it), C = 100 nF, 1 % resistors, 10 % capacitor: `rc_timing.py debounce ... --bounce 5m --c 100n` sizes R1 = 22 kΩ and R2 = 62 kΩ. Release then takes 5.09–9.53 ms and press 5.06–8.37 ms, and 136 µA flows while the button is held (computed). With R2 = 0 the switch shorts the capacitor: the press edge is not filtered and the contact carries the discharge current; the script warns. Firmware debouncing or edge latching is often the better choice for buttons read by an MCU (`embedded-firmware/references/io-patterns.md` 3).

### 6.4 NE555 (TI SLFS022K)

| Mode | Formula | Limits checked |
|---|---|---|
| Monostable | tw = 1.1 × RA × C | pulses under about 10 µs unreliable; supply 4.5–16 V |
| Astable high time | tH = 0.693 × (RA + RB) × C | RA + RB up to about 3.4 MΩ at 5 V, 10 MΩ at 15 V |
| Astable low time | tL = 0.693 × RB × C | |
| Frequency | f = 1.44 / ((RA + 2 RB) × C) | 100 kHz recommended maximum |
| Output-high duty | (RA + RB) / (RA + 2 RB), always above 50 % | |

TI's figure values RA = 5 kΩ, RB = 3 kΩ, C = 0.15 µF give tH = 0.83 ms, tL = 0.31 ms, 873 Hz and 73 % duty; with 1 % resistors and a 10 % capacitor the frequency spans 786–980 Hz (computed). The datasheet no longer specifies an initial timing error (removed in revision J), so calibrate or trim when the frequency matters, and use the capacitor tolerance in the budget. A 1 s monostable from 10 µF needs RA = 91 kΩ (E24); a 20 % electrolytic gives 0.79–1.21 s (computed). CMOS 555 versions have different limits: read their datasheet.

## 7. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| ADC reads low through a high-value divider, worse at short sample times | Source resistance too high for ts | `divider_calc.py adc` with the real model; longer ts, lower R, buffer or Cext |
| One channel's reading depends on the channel converted before it | Sampling capacitor not settled from the previous voltage | Same; add a dummy conversion or longer ts |
| Reading sags when sampled quickly with a pin capacitor | Conversions closer than tC (charge sharing) | Space conversions by tC; single mode (AN2834) |
| ADC reading clips just below the expected top | Worst-case divider output above full scale | Design for the tolerance corners; add `--headroom` |
| MCU rail rises when the input is over-driven | Fault current through the clamp diode into a lightly loaded rail | Larger R1, external clamp to ground or a TVS |
| Active low-pass rejection stops improving far above f0 | Sallen-Key feedthrough through the op-amp output impedance (SLOA024B) | Passive RC after the stage, or MFB |
| Active high-pass loses gain at high frequency | Op-amp open-loop limit (SLOA024B) | Faster op-amp |
| Filter corner 10–20 % off | X7R capacitance loss with bias, or capacitor tolerance | C0G parts; check corners with `--tol-c` |
| Peaking higher than designed | High-Q stage sensitivity or too little GBW | `--tol-r`, `--tol-c`, `--gbw`; lower order or Bessel / Butterworth |
| Crystal does not start, or only when touched or warm | Gain margin too small | Lower-ESR or lower-CL crystal; check gmcrit and Rext |
| Clock off by tens of ppm | Load capacitance wrong (stray guessed) | Measure, then adjust C1 = C2 by 2 × the load error |
| Oscillator stops when probed | Probe capacitance and resistance load the circuit | ≤ 1 pF probe (AN2867), or measure a buffered clock output |
| LEDs differ in brightness between boards | Small headroom, Vf spread | More headroom, lower current spread, or a current sink |
| Random resets on slow power-up | RC delay collapses with a slow supply ramp | Supervisor IC (Espressif guidance); `rc_timing.py reset --ramp` |
| Button counts twice | RC shorter than bounce, or R2 = 0 | Size with `rc_timing.py debounce`; firmware debounce |
| 555 frequency off target | Capacitor tolerance; very large timing resistors | Film or C0G capacitor; keep RA + RB within the TI limit |

## Corrections to common advice

- **"Use load capacitors equal to the crystal's CL."** Wrong: the two capacitors are in series and the stray adds to them, so each must be 2 × (CL − Cs) (AN2867 3.3). With C1 = C2 = CL the load is CL/2 + Cs, right only by coincidence; for a 20 pF crystal and 5 pF stray it is 15 pF and the crystal runs fast (computed). IQD lists this as a myth, together with two capacitors that add up to CL.
- **"A gain margin of 3 is fine for a 32.768 kHz crystal."** AN2867 asks for gm/gmcrit above 5 for HSE and LSE alike (3.4). The 3 belongs to a different, measured criterion: negative resistance over ESR (3.8.3).
- **"Any divider works into an ADC if the ratio is right."** The divider's Thevenin resistance must charge the sampling capacitor within the sample time (AN2834). A 100 kΩ / 22 kΩ divider is 18 kΩ, well above the 6.9 kΩ that 1 µs allows with 16 pF at 12 bits (computed).
- **"Put a big capacitor on the ADC pin and impedance no longer matters."** Only if the capacitor exceeds Csh × (2^N − 1) / ½ and each conversion waits the recharge time tC; in continuous mode the error grows (AN2834 4.4.3).
- **"An op-amp with GBW above f0 is enough for an active filter."** ADI MT-220 wants open-loop gain 20 dB above |H| × Q at f0: about 10 × |H| × Q × f0 of GBW for a single-pole op-amp (computed).
- **"Filter tables give exact −3 dB points."** The order-4 Bessel row of SLOA049D puts −3 dB at 0.992 × fc (computed from the table); check the realised response, which `filter_calc.py design` reports.
- **"Set any duty cycle on a 555 astable with RA and RB."** In the standard circuit the high time charges through RA + RB and the low time discharges through RB only, so duty is always above 50 % (TI NE555 equations).
- **"A 3.3 V rail drives any LED through a resistor."** A green InGaN LED such as the APT2012ZGCK has Vf 3.3 V typ and 4.1 V max at 20 mA (Kingbright): no headroom on 3.3 V. Use a higher rail or a red LED.

## Sources

- https://www.st.com/resource/en/application_note/an2834-how-to-get-the-best-adc-accuracy-in-stm32-microcontrollers-stmicroelectronics.pdf
- https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- https://www.ti.com/lit/an/sloa049b/sloa049b.pdf
- https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
- https://www.analog.com/media/en/training-seminars/tutorials/MT-220.pdf
- https://www.analog.com/media/en/training-seminars/tutorials/MT-222.pdf
- https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf
- https://www.iqdfrequencyproducts.com/blog/2020/08/03/myths-around-load-capacitance-how-to-choose-the-right-capacitors/
- https://www.ti.com/lit/ds/symlink/ne555.pdf
- https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf
- https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html
- https://www.kingbrightusa.com/images/catalog/SPEC/APT2012SURCK.pdf
- https://www.kingbrightusa.com/images/catalog/SPEC/APT2012ZGCK.pdf
