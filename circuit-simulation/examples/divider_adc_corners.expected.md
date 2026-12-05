# divider_adc_corners.cir: expected results

12 V input divided by R1 = 39 kΩ over R2 = 10 kΩ into a 12-bit ADC with a 3.3 V reference. A DC sweep of the input from 0 to 15 V; the measures read the sweep at 12 V and 15 V.

Run nominal: `python3 ../scripts/spice_run.py divider_adc_corners.cir`
Run corners: `python3 ../scripts/what_if.py divider_adc_corners.cir --mode corners --tol R1V=39k:1% --tol R2V=10k:1% --tol VREF=3.3:1%`

## Nominal

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `vadc` | 12 · 10 / 49 = 2.44898 V | 2.448980 V | ±0.01 % |
| `code` | 2.44898 / 3.3 · 4096 = 3039.70 | 3039.703 | ±0.01 % |
| `vadc_15` | 15 · 10 / 49 = 3.06122 V | 3.061224 V | ±0.01 % |
| `headroom_15` | 3.3 − 3.06122 = 0.23878 V | 0.238776 V | ±0.1 % |

## Corners (1 % resistors, 1 % reference), 9 runs

| Measure | Hand worst case | what_if.py | Corner at the extreme |
|---|---|---|---|
| `vadc` min | 12 · 9.9 / (39.39 + 9.9) = 2.41022 V | 2.41023 V | R1 +1 %, R2 −1 % |
| `vadc` max | 12 · 10.1 / (38.61 + 10.1) = 2.48820 V | 2.48820 V | R1 −1 %, R2 +1 % |
| `code` min | 2.41022 / 3.333 · 4096 = 2961.98 | 2961.98 | R1+, R2−, VREF+ |
| `code` max | 2.48820 / 3.267 · 4096 = 3119.57 | 3119.57 | R1−, R2+, VREF− |

The code spread is −2.56 % / +2.63 %: the reference tolerance adds directly to the divider tolerance. An RSS estimate from `--mode sensitivity` gives ±45.8 codes (±1.5 %), the statistical spread a production lot would show; a 300-run Monte Carlo (seed 1, Gaussian with tol = 3σ) gave 3005.8 to 3078.4 (σ = 14.6 codes).

Notes

- The ADC is ideal here (no sampling capacitor, no leakage, no gain or offset error). Add ADC gain and offset errors from the MCU datasheet to the budget, as in `../references/tolerance-and-worst-case.md` section 7.
- The source resistance R1 ∥ R2 = 7.96 kΩ is above what many SAR ADCs sample in one short acquisition window; check the MCU's maximum source impedance or add a capacitor at the pin (`electronics-fundamentals/references/analog-and-opamps.md` section 12).
