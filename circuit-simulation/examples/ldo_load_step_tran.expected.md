# ldo_load_step_tran.cir: expected results

Two `LDO_BEHAV` instances (3.3 V, RON = 0.8 Ω, ILIM = 0.45 A, RREG = 5 mΩ, ROPEN = 1 Ω, BW = 200 kHz). Regulator 1: 5 V in, 1 µF + 10 mΩ out, load step 10 mA → 200 mA at 100 µs (1 µs edge) and back at 301 µs. Regulator 2: 3.4 V in, 16.5 Ω load (about 200 mA): in dropout.

Run: `python3 ../scripts/spice_run.py ldo_load_step_tran.cir --vec "v(out)" --vec "v(out2)" --png ldo.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `v_before` | 3.3 − 0.01 · 5 mΩ = 3.29995 V | 3.29994 V | ±1 mV |
| `dip` | upper estimate ΔI · t_loop / Cout = 0.19 · 0.8 µs / 1 µF = 0.15 V | 0.0924 V | 0.05 to 0.15 V |
| `v_loaded` | 3.3 − 0.2 · 5 mΩ = 3.2990 V | 3.29891 V | ±1 mV |
| `v_max_release` | overshoot on release, same order as the dip | 3.391 V | 3.33 to 3.45 V |
| `i_in` | −(0.2 + 50 µA) = −0.20005 A (current into the source is negative) | −0.200050 A | ±0.1 % |
| `v_dropout` | 3.4 · 16.5 / (16.5 + 0.8) = 3.2428 V | 3.2414 V | ±3 mV |

Notes

- The dropout result is 1.4 mV under the formula because the model blends the set-point and the dropout limit over about 10 mV to keep the derivative smooth.
- The dip depends on ROPEN and BW, which are fitted to a datasheet's load-transient plot, not derived. Before trusting the number, fit them to your LDO.
- The model cannot predict instability from the wrong output capacitor; check the datasheet's stable Cout and ESR range (`../models/ldo_behav.lib` header).
- Pass dissipation at 200 mA: (5 − 3.3) · 0.2 = 0.34 W. Check it against the package's θJA (`pcb-design/references/power-and-thermal.md`).
