# mosfet_lowside_inductive_tran.cir: expected results

A 3.3 V GPIO drives the generic `NMOS_GEN_30V` (AO3400A-like) through 100 Ω. The load is a 12 V solenoid, 24 Ω and 10 mH, switched on for 3 ms. Circuit 1 has a `D1N5819_GEN` flyback diode across the coil; circuit 2 has none, so the MOSFET's body diode avalanches at the model's BV = 30 V.

Run: `python3 ../scripts/spice_run.py mosfet_lowside_inductive_tran.cir --vec "v(d1)" --vec "v(d2)" --vec "i(VS2)" --png flyback.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `i_on` (at 3.0 ms) | 12 / (24 + 0.02) · (1 − e^(−2.9 ms / 0.417 ms)) = 0.4996 · 0.99905 = 0.4991 A | 0.4991 A | ±1 % |
| `vd_peak_diode` | 12 + VF(0.5 A) = 12 + 0.496 = 12.50 V | 12.499 V | ±0.1 V |
| `vd_peak_nodiode` | BV + n·Vt·ln(I/IBV) = 30 + 0.026 · ln(0.5/250 µA) = 30.20 V | 30.24 V | ±0.3 V |
| `t_decay_diode` (to 0.05 A) | τ · ln((I0 + VF/R)/(0.05 + VF/R)), τ = 0.417 ms, VF ≈ 0.4 V → 0.85 ms | 0.864 ms | ±5 % |
| `t_decay_nodiode` (to 0.05 A) | τ · ln((a + I0·R)/(a + 0.05·R)), a = 30.24 − 12 = 18.24 V → 0.184 ms | 0.1845 ms | ±3 % |
| `e_aval` (energy into the FET) | Vclamp · (L/R) · (I0 − (a/R) · ln((a + I0·R)/a)) = 1.46 mJ | 1.455 mJ | ±3 % |

What it shows

- The diode keeps the drain at 12.5 V but the current decays slowly (0.86 ms), which delays the release of a relay or valve.
- Without the diode the current falls about 4.7 times faster, but the drain rises to the avalanche voltage and the MOSFET absorbs 1.46 mJ every time it turns off. The usual formula E = ½ · L · I² · Vclamp / (Vclamp − Vdd) = 2.1 mJ ignores the coil resistance and is an upper bound.
- The middle way (diode plus Zener or TVS) is in `electronics-fundamentals/references/semiconductors.md` section 5.
- After the avalanche ends (about 3.3 ms) the drain of circuit 2 rings around 12 V: the 10 mH coil resonates with the MOSFET's output capacitance (1/(2π√(LC)) with about 80 pF gives 180 kHz; the simulation shows 170 kHz) and only the 24 Ω winding damps it. A real coil's winding capacitance and core losses change the frequency and damping; the ringing is physical, not numerical.

Limits: the model's BV is the datasheet minimum (30 V); a real AO3400A avalanches a few volts higher, and whether it survives 1.46 mJ repeatedly is a datasheet (EAS, avalanche rating) and thermal question that SPICE does not answer.
