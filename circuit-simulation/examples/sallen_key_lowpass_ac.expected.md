# sallen_key_lowpass_ac.cir: expected results

Unity-gain Sallen-Key low-pass with R1 = R2 = 10.7 kΩ (E96), C1 = 22 nF (to the output), C2 = 10 nF (to ground), `OPAMP_1P` with GBW = 1 MHz and ROUT = 50 Ω.

Run: `python3 ../scripts/spice_run.py sallen_key_lowpass_ac.cir --vec "vdb(out)" --png sk.png`

| Measure | Hand calculation | ngspice 42 | Test tolerance |
|---|---|---|---|
| f0 (not measured directly) | 1 / (2π · 10.7 kΩ · √(22 nF · 10 nF)) = 1002.8 Hz | — | — |
| Q | 0.5 · √(22/10) = 0.742 | — | — |
| `g_100` | 0 dB | +0.0075 dB | ±0.02 dB |
| `g_peak` | Q / √(1 − 1/(4Q²)) = 1.0041 → +0.035 dB at f0 · √(1 − 1/(2Q²)) = 302 Hz | +0.037 dB at 302 Hz | ±0.01 dB |
| `f3db` | f0 · √(1 − 1/(2Q²) + √((1 − 1/(2Q²))² + 1)) = 1049.4 Hz | 1049.3 Hz | ±0.5 % |
| `g_10k` | 40 · log10(f0/f) = −40.0 dB (asymptote) | −39.96 dB | ±0.2 dB |
| `g_100k` | ideal −80 dB; real floor ≈ \|Zout\| / R1 | −66.5 dB | −62 to −72 dB |

The 100 kHz result shows the Sallen-Key stopband rebound. Above f0 the signal reaches the output through R1 and C1 and only the op-amp's output impedance holds it down. That impedance rises as the loop gain falls: Zout ≈ ROUT · f / GBW = 50 Ω · 0.1 = 5 Ω at 100 kHz, so the floor is about 5 Ω / 10.7 kΩ = −66.6 dB. Real op-amps show the same effect; when the stopband matters, add a passive RC after the filter or use a multiple-feedback stage (`electronics-fundamentals/references/analog-and-opamps.md` section 8).
