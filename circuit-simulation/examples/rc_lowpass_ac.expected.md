# rc_lowpass_ac.cir: expected results

First-order RC low-pass, R = 10 kΩ, C = 10 nF, AC analysis 10 Hz to 1 MHz (50 points per decade).

Run: `python3 ../scripts/spice_run.py rc_lowpass_ac.cir --vec "vdb(out)" --vec "vp(out)" --png rc.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `fc` (−3.01 dB point) | 1 / (2π · 10 kΩ · 10 nF) = 1591.5 Hz | 1591.55 Hz | ±0.5 % |
| `g_10fc` (gain at 15.915 kHz) | −10 · log10(1 + 10²) = −20.04 dB | −20.042 dB | ±0.05 dB |
| `ph_fc_rad` (phase at fc) | −π/4 = −0.7854 rad (−45°) | −0.78534 rad | ±0.005 rad |

Notes

- `vp()` returns radians. Multiply by 180/π, or use `set units=degrees` in a control block.
- The `.save all` line is there so the `vdb()` measures also work in plain `ngspice -b`; `spice_run.py` does not need it.
- Measures interpolate between AC points. At 50 points per decade the interpolation error is far below the test tolerance; at 10 points per decade it is still under 0.1 %.
