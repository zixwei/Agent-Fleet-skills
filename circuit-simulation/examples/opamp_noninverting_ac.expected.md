# opamp_noninverting_ac.cir: expected results

Non-inverting amplifier with RF = 91 kΩ and RG = 10 kΩ around the single-pole `OPAMP_1P` model (GBW = 1 MHz, AOL = 100 dB, VOS = 1 mV), ±5 V supplies, AC analysis 10 Hz to 10 MHz.

Run: `python3 ../scripts/spice_run.py opamp_noninverting_ac.cir --vec "vdb(out)" --png ni.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| `g_100` (gain at 100 Hz) | 20 · log10(1 + 91/10) = 20.087 dB; finite AOL lowers it by 20·log10(1 + 10.1/10⁵) ≈ 0.001 dB | 20.0856 dB | ±0.02 dB |
| `f3db` | GBW / noise gain = 1 MHz / 10.1 = 99.0 kHz | 98.95 kHz | ±1 % |
| `ph_f3db_rad` (phase at 99 kHz) | −π/4 = −0.785 rad | −0.7855 rad | ±0.01 rad |

Notes

- With a single-pole op-amp the closed loop is first order, so the −3 dB point is exactly where the loop gain falls to 1 (GBW / noise gain), and the phase there is −45°.
- A real op-amp has more poles. Use the vendor model to check phase margin, peaking with a capacitive load, and slew-rate limits at large amplitude (`../models/opamp_ideal.lib` lists what the model leaves out).
- The 1 mV offset gives 10.1 mV at the output in the operating point (`spice_run.py opamp_noninverting_ac.cir --op` prints it; the test checks it); it does not appear in the AC result.
