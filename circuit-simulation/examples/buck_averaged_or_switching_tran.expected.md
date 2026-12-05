# buck_averaged_or_switching_tran.cir: expected results

Open-loop asynchronous buck: 12 V in (ramped over 300 µs), D = 0.45 at 500 kHz, ideal switch with RON = 50 mΩ, `D1N5819_GEN` freewheeling diode, L = 22 µH with 50 mΩ DCR, C = 22 µF with 10 mΩ ESR, 5 Ω load. A switching stage and an averaged stage of the same design run side by side; 2 ms transient with a 10 ns maximum step, about 1.2 s.

Run: `python3 ../scripts/spice_run.py buck_averaged_or_switching_tran.cir --vec "v(out)" --vec "v(outa)" --png buck.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `vout_sw_avg` (1.8–2 ms) | D · (Vin − I·RON) − (1 − D) · VF − I · DCR ≈ 0.45 · 11.95 − 0.55 · 0.6 − 0.05 = 4.997 V | 4.993 V | ±1 % |
| `vout_avg_model` | same equation | 4.998 V | ±1 % |
| `il_avg` | Vout / R = 0.999 A | 0.9986 A | ±1 % |
| `il_pp` | (Vin − Vout) · D / (f · L) = 7 · 0.45 / (500 kHz · 22 µH) = 0.286 A | 0.282 A | ±5 % |
| `vout_ripple_pp` | √((ΔIL / (8·f·C))² + (ΔIL · ESR)²) = √(3.25² + 2.86²) mV = 4.3 mV | 3.83 mV | 2.5 to 5.5 mV |
| `vout_peak_startup` | with the 300 µs input ramp the LC (f0 = 7.2 kHz, Q = 5) overshoots little | 5.25 V | below 5.6 V |

Notes

- The switching and averaged outputs agree within 5 mV: the averaged model is the right tool for start-up, load steps and control-loop work; the switching model is needed for ripple, switch stress and losses.
- The ripple is below the quadrature sum because the capacitor and ESR components are not exactly 90° apart for a triangular current.
- `D1N5819_GEN` follows the datasheet maximum VF, so the real converter needs a slightly smaller duty cycle. A real buck closes the loop; this example is open loop on purpose so the result can be checked by hand.
