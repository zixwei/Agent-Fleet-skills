# Passives and RLC fundamentals

Use this file to choose resistors, capacitors, inductors, ferrite beads, crystals and potentiometers, and to size dividers, RC and LC networks, pull-ups and decoupling. Neighbouring topics live elsewhere: package sizes and LCSC library tiers in `pcb-design/references/part-selection.md`; decoupling and crystal layout in `pcb-design/references/stackups-and-routing.md`; fuses, PTCs, TVS and mains X/Y capacitors in `pcb-design/references/protection-and-mains-safety.md`; hold-up capacitors in `embedded-firmware/references/persistence-and-power-fail.md`; transistors and diodes in `electronics-fundamentals/references/semiconductors.md`; op-amp filters and ADC front ends in `electronics-fundamentals/references/analog-and-opamps.md`; regulators and inductor sizing for converters in `electronics-fundamentals/references/power-and-batteries.md`; bus electrical rules in `electronics-fundamentals/references/digital-interfaces.md`.

## Quick rules

- Run resistors at 50 % or less of rated power after derating above 70 °C ambient. Check the voltage limit too: in 0603 it governs above about 56 kΩ (computed).
- Default resistor: 1 % thick film. Use thin film only for precision ratios.
- Never sense current through solder joints or pour copper. Use a Kelvin footprint and take the sense traces from the shunt's own pads.
- Use C0G for timing, filters and crystal load; X7R or X5R for decoupling and bulk; never Y5V or Z5U.
- A small class II MLCC loses most of its capacitance at DC bias. A 4.7 µF 16 V X7R 0805 measured 1.5 µF at 12 V. Read the DC-bias curve or go up to 1206/1210.
- Derate MnO2 tantalum to 50 % of rated voltage; polymer tantalum to 80 % (above 10 V) or 90 % (10 V and below). MnO2 tantalum fails short and can ignite.
- Electrolytic life doubles per 10 °C cooler; polymer life rises 10× per 20 °C cooler.
- Inductors: Isat above the peak current (DC plus half the ripple), Irms above the RMS current at the hot ambient.
- Run ferrite beads at about 20 % of rated current. At 50 % a bead can lose 90 % of its impedance.
- A bead feeding a low-ESR capacitor is an LC filter that can peak 10–15 dB. Damp it or leave the bead out.
- τ = RC: 63 % at 1τ, 95 % at 3τ, 99.3 % at 5τ; ½ LSB at 12 bits needs about 9τ.
- fc = 1/(2πRC). 10 kΩ and 100 nF give 159 Hz.
- Keep a divider's Thevenin resistance under 1 % of its load for 1 % error. Give a divider feeding an ADC a capacitor at the pin.
- LC tanks ring at f0 = 1/(2π√(LC)); damp them with a resistance near Z0 = √(L/C).
- Above its self-resonant frequency an MLCC is an inductor: about 0.5 nH for the part plus about 0.5 nH per mm of trace.
- Crystal load capacitors: C = 2 × (CL − Cstray), Cstray 3–5 pF. CL 10 pF with 3 pF stray: 15 pF.
- I2C pull-ups at 3.3 V: 4.7 kΩ for 100 kHz, 2.2 kΩ for 400 kHz on short buses; check Rp(min) and Rp(max).
- LED resistor R = (Vsupply − VF)/I; check it at maximum and typical VF.
- Debounce: τ ≈ 1–10 ms into a Schmitt input, plus firmware debounce.
- Wire potentiometers as dividers into an ADC, never as rheostats.

## 1. Resistors

### 1.1 Types

| Type | Tolerance, TCR | Use |
|---|---|---|
| Thick-film chip | 1 % or 5 %; ±100 ppm/K (1 %), ±200 ppm/K (5 %, or below 10 Ω) (Vishay CRCW) | Default |
| Thin-film chip | 0.1–1 %, ±25 ppm/K or better (common practice) | Precision dividers, gain networks; not for surges |
| Metal-strip shunt | 0.5–1 %, low TCR | Current sensing in the mΩ range |
| Wirewound, MELF | various | Surge, inrush, pulses (common practice) |

### 1.2 E-series (IEC 60063)

| Series | Tolerance | Values per decade |
|---|---|---|
| E6 | 20 % | 1.0 1.5 2.2 3.3 4.7 6.8 |
| E12 | 10 % | adds 1.2 1.8 2.7 3.9 5.6 8.2 |
| E24 | 5 % | adds 1.1 1.3 1.6 2.0 2.4 3.0 3.6 4.3 5.1 6.2 7.5 9.1 |
| E96 | 1 % | 1.00 1.02 1.05 … 9.76 |

- E96 lacks most E24 values (2.21 instead of 2.2, 4.75 instead of 4.7). Makers stock E24 values in 1 % as well, so 1 % 4.7 kΩ exists.
- Capacitors and inductors come mostly in E6 or E12. Never specify a value no catalogue carries; make odd ratios from two standard parts.

### 1.3 Power, voltage and derating

Thick-film chip ratings (UNI-ROYAL data sheet; Vishay CRCW e3 in brackets where different):

| Size | Power at 70 °C | Max working voltage |
|---|---|---|
| 0402 | 1/16 W (0.1 W) | 50 V (75 V) |
| 0603 | 1/10 W (0.125 W) | 75 V |
| 0805 | 1/8 W (0.25 W) | 150 V |
| 1206 | 1/4 W | 200 V |
| 2512 | 1 W | 200 V (500 V) |

**Sources disagree** on 0805: LCSC lists the UNI-ROYAL 0805W8F1002T5E and Yageo RC0805FR-0751K1L at 125 mW; Vishay rates CRCW0805 at 0.25 W. **Default:** 1/8 W unless the BOM part says otherwise.

- Derate linearly from full power at 70 °C to zero at the 155 °C maximum film temperature (usual thick-film curve; check the figure). At 85 °C the factor is 0.82 (computed). Then apply the 50 % margin.
- Rated working voltage RCWV = √(P × R), capped at the maximum working voltage (UNI-ROYAL). The crossover R = Vmax²/P is 56 kΩ for 0603 and 180 kΩ for 0805 (computed); above it, voltage governs.
- High voltage: split the voltage across series resistors and keep creepage per `pcb-design/references/protection-and-mains-safety.md`. A 325 V mains peak needs at least two 1206 parts for working voltage alone; surges need more (computed; common practice).
- Pulses: small chips survive pulses only within the maker's single-pulse chart (Vishay publishes these for CRCW). Use anti-surge series, MELF, a larger case or wirewound for inrush, snubber and surge paths (common practice).

Example (computed): a 12 V indicator LED with 1 kΩ draws 10 mA and dissipates 0.1 W. That is 100 % of an 0603; use a 1206 or two 0805s in series.

### 1.4 Thermal noise

vn = √(4kTRB). At 300 K: 1 kΩ gives 4.07 nV/√Hz, 10 kΩ 12.9 nV/√Hz, 1 MΩ 129 nV/√Hz (computed). A 10 kΩ source over 10 kHz gives 1.3 µV RMS, far below one LSB of a 12-bit 3.3 V ADC (806 µV) (computed). It matters only in microphone, strain-gauge, thermocouple and photodiode front ends: keep resistances low there and use thin film, which lacks thick film's excess noise under DC (common practice).

### 1.5 Current-sense shunts and Kelvin connection

- Choose R for a 50–100 mV full-scale drop and P = I²R at or below 50 % of rating. 10 A through 5 mΩ: 50 mV, 0.5 W, so a 2512 of 1 W or more (computed).
- Solder matters at mΩ. ADI measured a 0.5 mΩ 2512 at 20 A: sensing across the main pads read 22.8 % high; the best Kelvin footprint was within 1 %. ROHM: sense lines taken outside the pads gave 10.5 % error on 2 mΩ, and unpopulated parallel-shunt pads left connected added 18 %.
- Connect the sense traces within the shunt's mounting pads, not to copper beyond them (ROHM), using the maker's land pattern; ADI's most accurate layout was a symmetrical split pad. Route the pair together, filter at the amplifier, and never connect it to unpopulated land patterns.
- Copper drifts about 0.385 %/°C (Coilcraft's copper coefficient), so a trace is a poor shunt.
- KiCad: `Resistor_SMD:R_Shunt_Vishay_WSK2512_6332Metric_T1.19mm` (four-terminal), or `Resistor_SMD:R_2512_6332Metric` with a custom split pad. High-current layout: `pcb-design/references/power-and-thermal.md`.

## 2. Capacitors

### 2.1 MLCC classes

EIA class II code: first letter is the low temperature (X = −55 °C, Y = −30 °C), digit the high temperature (5 = 85 °C, 6 = 105 °C, 7 = 125 °C), last letter the change over temperature (R = ±15 %, S = ±22 %, V = +22/−82 %) (ADI/Maxim tutorial).

| Dielectric | Range, change | Ageing | Use |
|---|---|---|---|
| C0G (NP0), class I | flat; no bias or ageing effect | none | Timing, filters, crystal load, RF |
| X7R | −55 to 125 °C, ±15 % | about 2.5 % after 1000 h (Würth) | Decoupling, bulk |
| X5R | −55 to 85 °C, ±15 % | about 6 % after 1000 h (Würth) | High values in small cases, boards at or below 85 °C |
| Y5V | −30 to 85 °C, +22/−82 % | high | Avoid |

Class I parts top out around 33 nF in practical sizes; class II reaches about 100 µF (Würth SN011).

### 2.2 DC bias, ageing and temperature

Measured at DC bias (ADI/Maxim):

| Part | Bias | Remaining |
|---|---|---|
| 4.7 µF X7R 16 V 0805 | 12 V | 1.53 µF (33 %) |
| 4.7 µF X7R 16 V 1206 | 12 V | 3.43 µF (73 %) |
| 4.7 µF X7R 16 V 1210 | 12 V | 4.16 µF (89 %) |
| 4.7 µF Y5V 6.3 V 0603 | 5 V | 0.33 µF (7 %) |

- Case size matters more than voltage rating; ADI found a higher rating in the same case often did not help, and the gain stops at 1210. The dielectric code says nothing about voltage coefficient: read the maker's curve (Murata SimSurfing and similar tools).
- Ageing is logarithmic and resets above the Curie point (about 125 °C), for example after reflow or 1 h at 150 °C (Würth SN011).
- Where a minimum capacitance matters (regulator output, compensation, hold-up), stack tolerance, temperature, DC bias and ageing.
- Class II parts are piezoelectric: they sing under audio-rate ripple and pick up vibration. Use C0G or film in audio and sensor signal paths (common practice).
- Large MLCCs crack under board flex. Keep 1210 and larger away from edges, V-scores and screw holes (common practice).

### 2.3 Voltage rating by type

| Type | Design rule |
|---|---|
| Class II MLCC | rating 1.5–2× working voltage, then check DC bias (common practice; `pcb-design/references/part-selection.md` 6.1) |
| Aluminium electrolytic | at or below rating with 1.25–1.5× margin; below rating, voltage affects life little (Chemi-con) |
| MnO2 tantalum | 50 % of rating (KEMET; NASA NEPP) |
| Polymer tantalum | 80 % above 10 V, 90 % at 10 V and below (KEMET) |
| Film | rating at or above peak; X2/Y classes on mains |
| Supercapacitor | at or below cell rating; Eaton HB 2.5 V, derated to 2.3 V at 85 °C |

### 2.4 ESR and ESL

- A capacitor is C in series with ESR and ESL. |Z| is lowest at the self-resonant frequency (SRF), where it equals ESR; above the SRF the part is inductive (Murata).
- MLCC and film ESR is very low; electrolytic impedance is much higher above about 1 kHz (Murata).
- MLCC ESL is about 0.5 nH; mounting adds about 0.5 nH per mm of trace and 0.1 nH per via over a plane 0.4 mm below (Murata).
- Low ESR is not always good: some LDOs need a minimum output ESR, and a lossy electrolytic damps input ringing (section 6).

### 2.5 Electrolytic and polymer life

- Liquid electrolyte: L = L0 × 2^((T0 − T)/10), with T the core temperature; Chemi-con gives 1.7–2.3× per 10 °C.
- Polymer: L = L0 × 10^((T0 − T)/20), estimate capped at 15 years (Vishay).
- Ripple heats the core: P = I²ripple × ESR, ΔT = P/(b × A), with A the can surface and b a size-dependent heat-transfer constant (Chemi-con). Stay within the rated ripple, corrected for frequency.
- AC plus DC must stay below rated voltage at the peak and above −1 V (Chemi-con). ESR rises steeply in the cold (common practice).

Example (computed): 2000 h at 105 °C with a 65 °C core gives 32 000 h (3.7 years continuous); at 45 °C, 128 000 h (14.6 years). A 2000 h polymer part at 65 °C hits the 15-year cap. For a 24/7 controller in a hot box, use 5000–10 000 h series or polymer.

### 2.6 Tantalum, film and supercapacitors

- MnO2 tantalum fails short; in a surge the hot MnO2 releases oxygen and the part can ignite (NASA NEPP). Old rules asked for series resistance (3 Ω/V in the 1960s, down to 0.1 Ω/V or 1 Ω by the 1990s); a battery or hot-plugged rail offers none. KEMET put the 100 ppm surge-failure level at about 68 % of rated voltage for MnO2 versus 126 % for higher-voltage polymer. Default: MLCC or polymer.
- Film (polypropylene, polyester): no bias loss, self-healing, bulky. Use for mains X2/Y, contact snubbers and audio (`pcb-design/references/protection-and-mains-safety.md` 8.3, 10.2).
- Supercapacitors: 2.5–3.0 V per cell by series (common practice). Eaton HB: 2.5 V, 3–110 F, 1000 h at 70 °C, end of life at −30 % capacitance or 200 % ESR, leakage 7–180 µA after 72 h. Balance series cells, since −10/+30 % tolerance splits voltage unevenly, and limit charge current, since an empty cell is a short (common practice). Energy E = ½C(V1² − V2²); hold-up sizing in `embedded-firmware/references/persistence-and-power-fail.md` 10, backup circuits in `electronics-fundamentals/references/power-and-batteries.md` 12.

## 3. Inductors and ferrite beads

### 3.1 Ratings and cores

- Isat: DC current at which inductance falls a stated percentage (makers use 10, 20 or 30 %). Irms: DC current giving a stated rise above 25 °C, typically 15 °C for chip inductors and 40 °C for power inductors (Coilcraft). Compare like with like.
- Hot part temperature: Tc = Ta + Tr × 0.00385 × (229.5 + Ta). At 85 °C ambient a 40 °C rating becomes about 48 °C, so the part runs at 133 °C (computed from Coilcraft's formula). DCR(T) = DCR25 × (1 + 0.00385 × (T − 25)).
- Ferrite cores saturate hard (inductance drops abruptly) with low core loss. Pressed-powder (molded composite) cores saturate softly, carry more current, are fully shielded and quiet, but lose more at high flux density (Coilcraft). Give ferrite parts more Isat margin (common practice).
- Unshielded drum cores radiate. Keep them away from crystals, antennas, Hall sensors and high-impedance inputs (common practice).

### 3.2 Ferrite beads

- Impedance is inductive at low frequency, resistive in the middle (absorbs noise as heat) and capacitive above. The headline figure is impedance at 100 MHz and zero DC (ADI).
- DC collapses it. At 50 % of rated current a TDK MPZ1608S101A fell from 100 Ω to 10 Ω at 100 MHz, and a Würth 742 792 510 from 70 Ω to 15 Ω. ADI advises about 20 % of rated current.
- When beads hurt: bead plus low-ESR capacitor is an underdamped LC. ADI's MPZ1608S101A with 10 nF peaked about 10 dB at 2.5 MHz and amplified a 2.4 MHz converter's ripple, worse at light load. Damp with a large capacitor plus series resistor beside the decoupling (ADI: 1 µF with 2 Ω), or a resistor across the bead.
- Never put a bead in ground, or between an IC and its own decoupling. Skip beads on rails with fast load steps (radio bursts, motor PWM); the inductance adds droop (common practice).
- KiCad: chip beads use `Inductor_SMD:L_0603_1608Metric` or `Inductor_SMD:L_0805_2012Metric`.

## 4. Time constants and RC filters

- Charging: V = Vs(1 − e^(−t/τ)); discharging: V = V0 e^(−t/τ); τ = RC, or L/R for current in an inductor.
- Time to a threshold: t = τ × ln(Vs/(Vs − Vth)). A 10 kΩ pull-up with 100 nF reaches a 0.7 × VDD threshold in 1.2 ms (computed).
- ½-LSB settling needs ln(2^(N+1)) time constants (ST AN2834): 7.6τ at 10 bits, 9.0τ at 12, 11.8τ at 16 (computed).
- Charging a capacitor through any resistor dissipates half the stored energy in the resistor (common practice).
- RC filter corner fc = 1/(2πRC), first order, −20 dB per decade.

| R | C | fc (computed) | Use |
|---|---|---|---|
| 10 kΩ | 100 nF | 159 Hz | Supply monitor, slow sensor |
| 1 kΩ | 10 nF | 15.9 kHz | Audio-rate anti-alias |
| 100 Ω | 1 nF | 1.6 MHz | Edge-rate limiting on long lines |
| 10 kΩ | 1 µF | 15.9 Hz | PWM to DC |
| 1 µF series, 10 kΩ to bias | | 15.9 Hz | AC coupling (high-pass) |

PWM-to-DC (computed): 3.3 V PWM at 20 kHz and 50 % into 10 kΩ/1 µF gives ripple ≈ Vpp × T/(4τ) ≈ 4 mV and settles in about 50 ms. Drive filters from low impedance and load them lightly; source and load impedances add to R. Active filters and better PWM DACs: `electronics-fundamentals/references/analog-and-opamps.md` 8 and 13.

## 5. Voltage dividers

Vout = Vin × R2/(R1 + R2); Thevenin resistance R1 ∥ R2.

- Loading error is about Rth/RL. 10 kΩ/10 kΩ from 5 V into 10 kΩ gives 1.67 V, not 2.5 V (computed). Never power anything from a divider.
- An ADC charges an internal capacitor (a few pF to about 16 pF) during sampling. AVR: "optimized for analog signals with an output impedance of 10 kΩ or less" (Microchip). STM32 (ST AN2834): either lengthen the sample time, TS ≥ (RAIN + RADC) × CADC × ln(2^(N+1)), or add Cext ≥ CSH × Umax/Ulsb at the pin, about 131 nF for 16 pF at 12 bits (ST rounds a refined value up to 220 nF). Buffer fast high-impedance signals with an op-amp (`electronics-fundamentals/references/analog-and-opamps.md` 12). MCU specifics: `microcontrollers/references/`; ESP32-S3 in `pcb-design/references/esp32-hardware.md` 5.3.

**Worked example: 12 V sense into a 3.3 V ADC (computed).**

1. Measure up to 16 V and keep the pin under 3.0 V.
2. R1 = 100 kΩ, R2 = 22 kΩ, ratio 0.180: 12 V → 2.16 V, 14.4 V → 2.60 V, 16 V → 2.89 V.
3. Rth = 18.0 kΩ; 98 µA and 1.2 mW at 12 V.
4. 220 nF X7R at the pin: τ = 4 ms, fc = 40 Hz. Average in firmware.
5. A 40 V spike drives about 0.2 mA into the pin clamp, usually within the injected-current limit (check it). Add a Schottky clamp to 3.3 V or a TVS for harsher inputs.
6. Two 1 % resistors give up to about 1.6 % ratio error. Calibrate in firmware if that is too much.

## 6. LC and RLC circuits

| Quantity | Formula |
|---|---|
| Resonance | f0 = 1/(2π√(LC)) |
| Characteristic impedance | Z0 = √(L/C) |
| Series Q, damping | Q = Z0/R, ζ = 1/(2Q) |
| Critical damping | R = 2Z0 |

- Q above 0.5 rings; a step into a high-Q tank overshoots to nearly twice the step.
- **Hot-plug (computed):** 1 µH of cable into 10 µF of ceramic gives f0 = 50 kHz and Z0 = 0.32 Ω; with 5 mΩ ESR, Q ≈ 63. ADI AN88 measured 40.8–57.2 V on a 24 V hot-plug with ceramic-only input and fixed it with a 47 µF electrolytic of about 0.44 Ω ESR, close to Z0 (`pcb-design/references/protection-and-mains-safety.md` 2.4).
- **Edge ringing** (switch nodes, gates, long traces) is trace or package inductance against device capacitance (common practice). Design an RC snubber in the lab (ADI):
  1. Measure the ring frequency f1.
  2. Add Cadd across the node until the frequency halves; parasitic C1 = Cadd/3.
  3. L = 1/((2πf1)² × C1); Rs ≈ √(L/C1); Cs = Cadd.
  4. Resistor power P ≈ Cs × Vpk² × (transitions per second).
  ADI example: 10 MHz fell to 5 MHz with 1500 pF, so C1 = 500 pF, L ≈ 500 nH, Rs ≈ 32 Ω, about 31 mW at 100 kHz.
- Contact snubbers on mains loads: `pcb-design/references/protection-and-mains-safety.md` 10.2.

## 7. Impedance and reactance with numbers

XC = 1/(2πfC), XL = 2πfL, |Z| = √(R² + X²). All values computed; "ind." marks frequencies above the mounted part's typical SRF.

| Part | 1 kHz | 100 kHz | 1 MHz | 10 MHz | 100 MHz |
|---|---|---|---|---|---|
| 100 nF | 1.59 kΩ | 15.9 Ω | 1.59 Ω | 0.16 Ω | ind. |
| 10 µF | 15.9 Ω | 0.16 Ω | near SRF | ind. | ind. |
| 22 pF | | 72 kΩ | 7.2 kΩ | 723 Ω | 72 Ω |
| 10 µH | 63 mΩ | 6.3 Ω | 63 Ω | 628 Ω | |
| 1 nH (trace, via) | | | 6.3 mΩ | 63 mΩ | 0.63 Ω |

Example: 1 kΩ in series with 100 nF at 1 kHz: |Z| = √(1000² + 1592²) = 1.88 kΩ, phase 58° (computed).

## 8. Decoupling capacitor theory

SRF = 1/(2π√(ESL × C)), ESL including mounting:

| C | ESL | SRF (computed) |
|---|---|---|
| 1 nF | 0.5 nH | 225 MHz |
| 100 nF | 0.5 nH | 22.5 MHz |
| 100 nF | 2 nH | 11.3 MHz |
| 10 µF | 1 nH | 1.6 MHz |

- Above their SRFs, capacitors of the same case and mounting have the same impedance, 2πf × ESL, whatever their value. HF decoupling is set by mounting inductance (Murata; `pcb-design/references/stackups-and-routing.md` 5). Murata: 1 Ω at 1 GHz needs about 0.2 nH, beyond any ordinary MLCC; above a few hundred MHz the planes and package decouple.
- **Anti-resonance.** Between the SRFs of two different parallel capacitors, the large one is inductive and the small one capacitive, and they resonate at f_ar ≈ 1/(2π√((L1 + L2) × C2)), C2 the smaller (computed). Example: 10 µF and 100 nF, 1 nH each: SRFs 1.6 and 15.9 MHz, anti-resonance 11.3 MHz, peak ≈ X²/(ESR1 + ESR2) ≈ 0.07²/0.01 ≈ 0.5 Ω, seven times either part alone (computed).
- Default: one value per rail in the smallest case, each with its own vias. If values must mix, a lossy bulk part damps the peak. Typical MCU practice: 100 nF per supply pin, 4.7–10 µF per rail near the chip, bulk at rail entry (common practice; the MCU's hardware guide wins).

## 9. Crystals and load capacitance

CL = (C1 × C2)/(C1 + C2) + Cstray (ST AN2867). With equal capacitors: **C = 2 × (CL − Cstray).** Cstray is typically 2–8 pF; ST and Suntsu estimate 5 pF, Raspberry Pi uses 3 pF. Use C0G, 5 % or better.

- **RP2040 (Raspberry Pi):** ABM8-272-T3, 12 MHz, CL 10 pF; 15 pF each gives 7.5 + 3 = 10.5 pF, "close enough". A 1 kΩ series resistor limits drive at 3.3 V, given the crystal's 50 Ω maximum ESR.
- **32.768 kHz, CL 12.5 pF, 3 pF stray (computed):** C = 19 pF, use 18 pF (CL = 12 pF). For CL 6 pF: C = 6 pF, use 6.8 pF or the nearest stocked value.
- Wrong CL pulls frequency: ST's example crystal pulls 45 ppm/pF, so ±0.175 pF gives about 7.8 ppm, roughly 0.7 s/day. More load lowers the frequency (common practice).
- Low-CL crystals need less drive but pull more; high-CL crystals resist noise but need more drive (AN2867).
- Gain margin gm/gmcrit, gmcrit = 4 × ESR × (2πF)² × (C0 + CL)², must exceed 5 for HSE and 3 for LSE. Keep drive level DL = ESR × I²rms below the crystal maximum; a series resistor lowers it and adds to ESR in gmcrit (AN2867).
- Some MCUs have internal load capacitors; read the oscillator section first (`microcontrollers/references/`). Layout: `pcb-design/references/stackups-and-routing.md`, "RF feed and crystals".
- KiCad: `Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm` (MHz), `Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm` (32.768 kHz); check pads against the crystal drawing.

## 10. Pull-ups and pull-downs

I2C (TI SLVA689 from the NXP specification): Rp(min) = (VDD − VOL)/IOL with VOL 0.4 V at 3 mA; Rp(max) = tr/(0.8473 × Cb); tr ≤ 1000 ns (Standard), 300 ns (Fast), 120 ns (Fast-mode Plus); Cb ≤ 400 pF (550 pF Fm+). Inputs switch at 0.3 and 0.7 × VDD (UM10204).

| Use | Value | Note |
|---|---|---|
| I2C 100 kHz, 3.3 V | 4.7 kΩ | Rp(max) 5.9 kΩ at 200 pF (computed) |
| I2C 400 kHz, 3.3 V | 2.2 kΩ | Rp(max) 3.5 kΩ at 100 pF, 1.77 kΩ at 200 pF |
| I2C minimum at 3.3 V / 5 V | 967 Ω / 1.53 kΩ | computed |
| Button, short wire | 10 kΩ | 0.33 mA pressed at 3.3 V |
| Contact on a long cable | 1–4.7 kΩ plus RC | common practice |
| Open-drain line | 10 kΩ | 10–90 % rise 2.2RC |
| MOSFET gate pull-down | 10–100 kΩ | holds the gate off at boot (common practice) |

- Count every pull-up on the bus: three breakout boards at 4.7 kΩ give 1.57 kΩ, barely legal at 5 V; a fourth breaks it (computed).
- Long I2C runs, address conflicts and bus recovery: `electronics-fundamentals/references/digital-interfaces.md` 3. MCU internal pull-ups (tens of kΩ) suit buttons, not I2C. ESP32 strapping resistors: `pcb-design/references/esp32-hardware.md` 4.
- RC debounce: pull-up R, C to ground at the pin, 100 Ω–1 kΩ between switch and capacitor to limit discharge current; τ ≈ 1–10 ms (10 kΩ with 100 nF gives 1 ms) into a Schmitt input, which a slow edge needs (common practice). Keep firmware debounce (`embedded-firmware/references/io-patterns.md` 3).

## 11. Potentiometers, trimmers, fuses

- Taper letters: Asian makers (most LCSC parts) use B = linear, A = log; older European marking A = linear, C = log (EEPower). Check the data sheet.
- Wire pots as ratiometric dividers into the ADC, so track tolerance (often ±20 %) drops out. 10 kΩ suits MCU ADCs; worst-case source impedance is R/4 at mid-travel (computed). Keep wiper current tiny (common practice).
- Trimmers drift and cost a manual step. Replace them with fixed resistors or firmware calibration in production; if needed, use a sealed multi-turn cermet part such as `Potentiometer_THT:Potentiometer_Bourns_3296W_Vertical` (common practice).
- Fuses are primary protection; PTCs are secondary only. Sizing: `pcb-design/references/protection-and-mains-safety.md` 2.5–2.6.

## 12. Passive selection table for common jobs

LCSC numbers were checked on their product pages (maker part and package matched); recheck stock before ordering.

| Job | Choice | Example part |
|---|---|---|
| MCU decoupling | 100 nF X7R, 0402 16 V or 0603 50 V | Samsung CL05B104KO5NNNC (C1525); Yageo CC0603KRX7R9BB104 (C14663) |
| Decoupling, hand assembly | 100 nF X7R 0805 50 V | Yageo CC0805KRX7R9BB104 (C49678) |
| Bulk on 3.3 V | 10 µF X5R 0603 10 V; expect well under 10 µF at bias | Samsung CL10A106KP8NNNC (C19702) |
| Bulk on 5–12 V | 10 µF X5R 0805 25 V; use 1206 on 12 V | Samsung CL21A106KAYNNNE (C15850) |
| 12–24 V input damping | electrolytic 35–50 V, 105 °C, ESR near Z0 | section 6 |
| I2C pull-ups | 4.7 kΩ (100 kHz) or 2.2 kΩ (400 kHz), 1 % 0603 | UNI-ROYAL 0603WAF4701T5E (C23162) |
| LED resistor, 3.3 V | 1 kΩ gives about 1.4 mA with red (computed); 270 Ω for 5 mA | UNI-ROYAL 0603WAF1001T5E (C21190) |
| 12 V sense divider | 100 kΩ / 22 kΩ 1 % plus 220 nF X7R | section 5 |
| RC debounce, pull-ups | 10 kΩ, 100 nF, 1 kΩ series | UNI-ROYAL 0603WAF1002T5E (C25804); 0805W8F1002T5E (C17414) |
| Crystal load | C0G 5 %, value from section 9 | Samsung CL10C220JB8NNNC (22 pF 0603, C1653); FH 0805CG270J500NT (27 pF 0805, C1808) |
| 10 A shunt | 5 mΩ 2512, 1 W or more, Kelvin layout | section 1.5 |

KiCad chip footprints: `Resistor_SMD:R_0402_1005Metric`, `R_0603_1608Metric`, `R_0805_2012Metric`, `R_1206_3216Metric`; `Capacitor_SMD:C_0402_1005Metric`, `C_0603_1608Metric`, `C_0805_2012Metric`, `C_1206_3216Metric`, `C_1210_3225Metric`.

## Sources

- Vishay CRCW e3: https://www.vishay.com/docs/20035/dcrcwe3.pdf
- UNI-ROYAL thick film chip resistors: https://datasheet.lcsc.com/datasheet/pdf/0a975aaa49b7c97f38a963127be4a823.pdf?productCode=C17414
- LCSC product pages: https://www.lcsc.com/product-detail/C17414.html, https://www.lcsc.com/product-detail/C276307.html, https://www.lcsc.com/product-detail/C25804.html, https://www.lcsc.com/product-detail/C23162.html, https://www.lcsc.com/product-detail/C21190.html, https://www.lcsc.com/product-detail/C14663.html, https://www.lcsc.com/product-detail/C49678.html, https://www.lcsc.com/product-detail/C1525.html, https://www.lcsc.com/product-detail/C15850.html, https://www.lcsc.com/product-detail/C19702.html, https://www.lcsc.com/product-detail/C1653.html, https://www.lcsc.com/product-detail/C1808.html
- E series (IEC 60063): https://en.wikipedia.org/wiki/E_series_of_preferred_numbers
- ADI, shunt pad layout: https://www.analog.com/en/resources/analog-dialogue/articles/optimize-high-current-sensing-accuracy.html
- ROHM, shunt layout guide: https://fscdn.rohm.com/en/products/databook/applinote/common/pcb_layout_guide_for_sensing_circuits_using_shunt_resistors_an-e.pdf
- ADI/Maxim, ceramic capacitor variation: https://www.analog.com/en/resources/technical-articles/temperature-and-voltage-variation-ceramic-capacitor.html
- Würth SN011, MLCC ageing: https://www.we-online.com/components/media/o189880v410%20SN011c%20EN.pdf
- Murata, capacitor impedance: https://article.murata.com/article/impedance-esr-frequency-characteristics-in-capacitors
- Murata, using capacitors: https://www.murata.com/en-eu/products/emc/emifil/knowhow/basic/chapter06-p8
- Chemi-Con, capacitor life: https://chemi-con.com/capacitor-life/
- Vishay, OS-CON reliability: https://www.vishay.com/docs/90017/reliabilityoscon.pdf
- KEMET, derating differences: https://www.kemet.com/content/dam/kemet/lightning/obsolete/technical-archive/2004-CARTS-Europe-Derating-Differences.pdf
- NASA NEPP, tantalum surge and derating: https://escies.org/download/webDocumentFile?id=60981
- Eaton HB supercapacitors: https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-hb-supercapacitor-data-sheet.pdf
- Coilcraft, current and temperature ratings: https://www.coilcraft.com/de-de/resources/application-notes/current-and-temperature-ratings/
- Coilcraft, ferrite vs pressed powder: https://www.coilcraft.com/en-us/resources/application-notes/ferrite-vs-pressed-powder-core-inductors/
- ADI, ferrite beads demystified: https://www.analog.com/en/resources/analog-dialogue/articles/ferrite-beads-demystified.html
- ADI, R-C snubbing for the lab: https://www.analog.com/en/resources/technical-articles/rc-snubbing-for-the-lab.html
- ST AN2834, ADC accuracy: https://www.st.com/resource/en/application_note/an2834-how-to-get-the-best-adc-accuracy-in-stm32-microcontrollers-stmicroelectronics.pdf
- Microchip, AVR analog input circuitry: https://onlinedocs.microchip.com/g/GUID-F670183D-C025-46C7-B7F5-9BAD389BF43F-en-US-3/GUID-085B188C-E869-4105-8411-EB13F0E66D65.html
- ST AN2867, oscillator design: https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf
- Suntsu, crystal load capacitance: https://suntsu.com/suntsu-application-notes/crystal-load-capacitance
- Raspberry Pi, Hardware design with RP2040: https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf
- TI SLVA689, I2C pull-up calculation: https://www.ti.com/lit/an/slva689/slva689.pdf
- NXP UM10204, I2C-bus specification: https://www.nxp.com/docs/en/user-guide/UM10204.pdf
- EEPower, potentiometer taper: https://eepower.com/resistor-guide/resistor-types/potentiometer-taper/
