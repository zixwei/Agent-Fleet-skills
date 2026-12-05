# Analog circuits, op-amps and sensor front ends

Use this file to design or review an analog signal path on a microcontroller board: op-amp stages, comparators, filters, references, bridge and current-sense amplifiers, ADC input networks, PWM-to-analog, 4–20 mA loops and temperature sensors. Elsewhere: passives in `electronics-fundamentals/references/passives-and-rlc.md`, transistors and diodes in `electronics-fundamentals/references/semiconductors.md`, rails and LDOs in `electronics-fundamentals/references/power-and-batteries.md`, measurement technique in `electronics-fundamentals/references/measurement-and-debug.md`, sensor parts in `peripherals/references/environmental-and-analog-sensors.md` and `peripherals/references/optical-and-light-sensors.md`, layout in `pcb-design/references/stackups-and-routing.md`, connector ESD and surge in `pcb-design/references/protection-and-mains-safety.md`, ESP32-S3 ADC pins in `pcb-design/references/esp32-hardware.md`, ADC firmware in `embedded-firmware/references/io-patterns.md`.

## Quick rules

- For every op-amp check input common-mode range, output swing at the real load, and supply range. "Rail-to-rail output" says nothing about the input.
- Do not use LM358/LM324 where the input comes within 1.5–2 V of V+ or the output must reach V+. On 3.3 V use an RRIO CMOS part (MCP6002, TLV9002, TLV9062).
- Closed-loop bandwidth ≈ GBW / noise gain. Give at least 10× margin over the highest signal frequency, 100× for active filters (common practice).
- Full-power bandwidth = slew rate / (2π × Vpeak).
- Output offset = Vos × noise gain. Above a gain of about 50 on millivolt signals use a zero-drift part (OPA2333) or calibrate.
- Bipolar inputs (LM358, LM393) draw tens to hundreds of nA; CMOS inputs draw pA. Keep source impedance low or matched for bipolar parts.
- Put 10–100 Ω in series between an op-amp output and any capacitance above about 100 pF, including an ADC pin capacitor (common practice).
- Use a comparator, not an op-amp, to drive logic or switch fast. Add hysteresis whenever the input is slow or noisy.
- Tie unused op-amp sections as buffers with the input at mid-supply (common practice).
- Sallen-Key unity-gain low-pass with equal resistors: Q = ½ √(C_feedback / C_ground); Butterworth needs C_feedback = 2 × C_ground.
- Every ADC input gets an anti-alias low-pass with its corner well below half the sample rate; average in firmware afterwards.
- SAR ADC inputs need a low source impedance while sampling: keep the source below the datasheet limit, lengthen the sample time, or add a pin capacitor of at least 2^(N+1) × C_sample.
- Make measurements ratiometric: excite dividers, thermistors and bridges from the ADC reference.
- Size a shunt reference's resistor for minimum cathode current at minimum supply and maximum load. Give series references input headroom.
- Aim for 50–100 mV across a current shunt at full scale; Kelvin-route the sense lines (common practice).
- Sensing current on a PWM-switched node (motor phase, solenoid): use a PWM-rejecting amplifier such as INA240.
- Protect every off-board analog input with a series resistor and a clamp, and make sure the clamped rail can absorb the injected current.
- 4–20 mA into a 3.3 V ADC: 150 Ω (0.6–3.0 V); into 5 V: 250 Ω (1–5 V). Below 3.6 mA or above 21 mA is a fault (NAMUR NE 43).
- NTC: fixed resistor equal to the NTC value at the centre of the range; use Steinhart-Hart for better than about ±1 °C.
- Power dividers, thermistors and bridges from a GPIO or switched rail on battery boards.
- One solid ground plane; separate analog and digital by placement, never by splitting the plane.

## 1. Op-amp basics

With negative feedback and the output in its linear range, apply the golden rules: (1) the output drives the input difference to zero; (2) no current flows into the inputs. Rule 1 fails when the output saturates, an input leaves the common-mode range, or the signal outruns GBW or slew rate. Rule 2 is off by the bias current.

Noise gain is 1 + Rf / Rg for inverting and non-inverting stages alike. Bandwidth, offset error and noise scale with noise gain, not signal gain.

## 2. Configurations

| Circuit | Output | Input impedance | Notes |
|---|---|---|---|
| Inverting | −(Rf / Rin) × Vin | Rin | On single supply, bias + input at a mid-rail reference |
| Non-inverting | (1 + Rf / Rg) × Vin | very high | Input common mode equals the signal |
| Buffer | Vin | very high | Needs a unity-gain-stable part; worst case for capacitive loads |
| Difference | (R2 / R1) × (V2 − V1), ratios matched | R1 / R1 + R2 | Worst-case CMRR ≈ (1 + G) / (4t) for tolerance t (common practice): 1 % at G = 1 gives about 34 dB |
| Summing | −Rf × (V1/R1 + V2/R2 + …) | Rn | Inputs do not interact |
| Integrator | −(1 / RC) ∫ Vin dt | R | Put 10–100 × R across C or the output drifts to a rail |
| Transimpedance | −Iin × Rf | ~0 Ω | Needs Cf across Rf |

### Transimpedance amplifier for a photodiode

Zero-bias (photovoltaic) operation gives lowest dark current; reverse bias gives speed. On a single supply, hold the + input at 0.1–0.2 V so the output never has to reach 0 V, and connect the cathode to the − input and the anode to the + input reference so the output rises above the reference with light. Design equations (TI SBOA268):

- Rf = (Vout_max − Vout_min) / I_max
- Cf ≤ 1 / (2π Rf f_p) for bandwidth f_p
- GBW > (Ci + Cf) / (2π Rf Cf²), Ci = photodiode plus op-amp input capacitance

Example (computed): 0–20 µA, 0.1–3.2 V output, 1 kHz, 50 pF diode. Rf = 3.1 V / 20 µA = 155 kΩ, use 150 kΩ. Cf ≤ 1.06 nF, use 1 nF. GBW > 1.1 kHz, so any pA-input RRIO part (MCP6002, TLV9002) works.

## 3. Single-supply design and rail-to-rail

| Term | Meaning |
|---|---|
| Input common-mode range | Input voltages over which specs hold; check at your supply and temperature |
| Rail-to-rail input (RRI) | CM range includes both rails; many use two input pairs and the offset steps at the crossover |
| Ground-sensing input | CM includes V− but not V+ (LM358: V− to V+ − 1.5 V at 25 °C, V+ − 2 V over temperature) |
| Rail-to-rail output (RRO) | Output within tens of mV of the rails at light load; worse with load current |

LM358 output high stops about 1.35–2 V below V+ (TI datasheet), so on 3.3 V its usable input range is about 1.3 V. TI also states the output phase is undefined if both inputs leave the common-mode range, and input current must be limited to 1 mA if an input goes more than 0.3 V below V−.

- Make a mid-rail reference from 2 × 100 kΩ and 1–10 µF; buffer it if several stages share it (common practice).
- Plan signal ranges inside the swing limits, for example 0.1–3.2 V on 3.3 V.
- A non-inverting stage cannot amplify a signal around 0 V on a single supply; shift it with a reference or use an inverting stage referred to mid-rail.

## 4. DC errors: offset and bias current

- Output offset = Vos × (1 + Rf / Rg); drift = Vos drift × ΔT × noise gain.
- Bias current error ≈ IB × Rf (inverting) or IB × R_source × noise gain. For bipolar parts make the resistance seen by both inputs equal, so only the offset current matters.

Example (computed): 50 mV shunt signal × 61 (60 kΩ / 1 kΩ) to 3.05 V.

| Op-amp | Vos max | Output offset | Of 3.05 V |
|---|---|---|---|
| LM358 | 7 mV | 427 mV | 14 % |
| MCP6002 | 4.5 mV | 275 mV | 9 % |
| TLV9002 | 1.5 mV | 92 mV | 3 % |
| OPA2333 | 10 µV | 0.6 mV | 0.02 % |

Firmware calibration removes the 25 °C offset but not drift or the swing limit near 0 V. Use a zero-drift part or a current-sense amplifier (section 11).

## 5. Gain-bandwidth and slew rate

- Small-signal bandwidth ≈ GBW / noise gain.
- Full-power bandwidth = SR / (2π Vpeak).
- Settling to N bits takes about (N + 1) ln 2 time constants, τ = 1 / (2π f_−3dB) (common practice).

Example 1 (computed): MCP6002 (1 MHz, 0.6 V/µs) at gain 11: small-signal bandwidth 91 kHz; full-power bandwidth for 3 V p-p is 0.6 V/µs / (2π × 1.5 V) = 64 kHz. Gain error from finite loop gain is 2.4 % at 20 kHz; stay below about 9 kHz for 0.5 %.

Example 2 (computed): a buffer whose input steps 3 V when an ADC multiplexer changes channel. LM358 (0.3 V/µs) needs 10 µs to slew; TLV9062 (6.5 V/µs) about 0.5 µs.

## 6. Stability with capacitive loads

Output capacitance adds a pole with the op-amp's output resistance and erodes phase margin: ringing, oscillation, a warm op-amp.

- MCP6002 keeps about 45° phase margin with 500 pF at unity gain (Microchip); TI quotes 100 pF capacitive load drive for TLV906x.
- Fix with R_ISO = 10–100 Ω in series with the output, feedback from the op-amp side (common practice). DC error is R_ISO × load current.
- Higher noise gain helps; the unity-gain buffer is the worst case.
- ADC pin capacitors, cables and reference decoupling capacitors are all capacitive loads.

## 7. Comparators

| Item | Comparator | Op-amp as comparator |
|---|---|---|
| Output | Open collector (LM393) or push-pull (TLV3201), logic levels | Rails minus swing limit |
| Speed | Specified delay (LM393 1.3 µs, TLV3201 40 ns) | Saturation recovery rarely specified, often slow (ADI AN-849) |
| Large differential input | Designed for it | Some have input clamp diodes conducting at about ±0.6 V |
| Phase reversal | Rare | Possible outside the CM range |

Use an op-amp as a comparator only for slow signals with a spare section, after checking its differential input limit and phase-reversal behaviour (AN-849). Open-collector outputs can pull up to a different rail from the comparator supply, which makes them level translators (common practice).

### Hysteresis

Inverting comparator (input on −; Ra from Vcc and Rb to GND on +; Rf from output to +; output 0 to Vcc), by superposition (computed):

- Upper threshold (output high): V_TH+ = Vcc × Rb / (Rb + Ra ∥ Rf)
- Lower threshold (output low): V_TH− = Vcc × (Rb ∥ Rf) / (Ra + Rb ∥ Rf)

Example (computed): 3.3 V, Ra = Rb = 100 kΩ, Rf = 1 MΩ: 1.729 V and 1.571 V, 157 mV hysteresis. With an open-drain output the pull-up adds to Rf when high; keep it below Rf / 20.

Non-inverting comparator (signal through R1 to +; Rf output to +; V_REF on −; output 0 to Vo) (computed):

- Rising: V_H = V_REF (R1 + Rf) / Rf
- Falling: V_L = (V_REF (R1 + Rf) − Vo R1) / Rf
- Hysteresis = Vo × R1 / Rf; the source impedance adds to R1.

Example (computed): V_REF = 1.65 V, R1 = 10 kΩ, Rf = 200 kΩ, Vo = 3.3 V: 1.733 V and 1.568 V.

Make hysteresis at least 2–3 × the input noise peak-to-peak (common practice). For supply monitors see `embedded-firmware/references/persistence-and-power-fail.md`.

## 8. Active filters

### Sallen-Key unity-gain low-pass

R1 and R2 in series from input to the + input, C_ground from + input to ground, C_feedback from the R1–R2 junction to the output, output tied to − input. From TI SLOA024:

- f0 = 1 / (2π √(R1 R2 C_ground C_feedback))
- Q = √(R1 R2 C_ground C_feedback) / (C_ground (R1 + R2))
- R1 = R2 = R: f0 = 1 / (2π R √(C_ground C_feedback)), Q = ½ √(C_feedback / C_ground)

Choose GBW ≥ 100 × Q × f0 (common practice). Far above f0 the attenuation stops improving because the op-amp output impedance couples the input through C_feedback (SLOA024); follow with a passive RC when deep stop-band rejection matters.

Worked example, anti-alias filter for an MCU ADC (computed): 1 kSPS, signal below 20 Hz, about 40 dB at the 500 Hz Nyquist frequency. Second order falls 40 dB/decade, so f0 = 50 Hz.

- R1 = R2 = 10 kΩ: √(C_g C_f) = 318 nF; ideal 225 nF and 450 nF.
- C_g = 220 nF, C_f = 470 nF: f0 = 49.5 Hz, Q = 0.73.
- MCP6002 or TLV9002 (RRIO, unity-gain stable).
- Then 100 Ω series and 100 nF at the ADC pin (section 12).
- Use C0G or film capacitors when the corner matters; X7R drifts with bias and temperature.

For slow sensors with heavy averaging, one RC at the pin is often enough. Averaging is a low-pass filter but does not remove components already aliased; only the analog filter does.

## 9. Voltage references

| Type | Examples | Use when |
|---|---|---|
| Shunt, adjustable | TL431 (2.495 V to 36 V, 1–100 mA), TLV431 (1.24 V to 6 V, up to 15 mA) | Adjustable reference, supply monitor, crowbar, isolated-supply feedback |
| Shunt, fixed | LM4040 (2.048–10 V, 0.1–1 %) | Fixed reference; stable with any capacitive load |
| Series | REF30xx (REF3030: 3.0 V, ±0.2 %, 75 ppm/°C, 42 µA) | ADC reference, bridge excitation, battery operation |

Shunt resistor (computed): R_S = (V_supply_min − V_ref) / (I_load_max + I_K_min); check current and dissipation at maximum supply and zero load. Example: LM4040-2.5 from 3.3 V −5 %, 100 µA load: R_S = 0.63 V / 175 µA = 3.6 kΩ; at 3.47 V and no load the current is 270 µA.

TL431 (TI datasheet): minimum cathode current 0.4 mA typical, 1 mA maximum (standard grade), so design for 1 mA or more. It needs no output capacitor; if you add one, check the stability boundary chart, because some combinations of roughly 1 nF–1 µF and cathode current oscillate. V_KA = V_REF (1 + R1/R2) + I_REF R1 (the datasheet prints the I_REF term with both signs in different places); keep R1 near 10 kΩ so the 2 µA I_REF term stays at 20 mV or less (computed).

REF3030 from 3.3 V leaves 300 mV of headroom; check the datasheet dropout, or use REF3025 (common practice). TI lists REF30E as a newer drop-in (±0.1 %, 15 ppm/°C).

Never use the MCU supply as a precision reference (regulator tolerance, switching noise); use a reference or a ratiometric measurement.

## 10. Instrumentation amplifiers and bridges

| Part | Supply | Gain | Offset, drift (max) | CMRR min | Iq | Notes |
|---|---|---|---|---|---|---|
| INA333 | 1.8–5.5 V | 1 + 100 kΩ / RG | 25 µV, 0.1 µV/°C (G ≥ 100) | 100 dB | 50 µA | Inputs to 0.1 V from rails, output 50 mV |
| AD8237 | 1.8–5.5 V | 1 + R2 / R1 | 75 µV, 0.3 µV/°C | 106 dB | 115 µA | RRIO; 2 kHz (G = 100, low-BW mode), 10 kHz high-BW mode |

Three-op-amp in-amps (INA333 class) have internal nodes that limit the combination of input common mode and output voltage on a single supply; check the datasheet's common-mode-versus-output plot. The AD8237 datasheet states its output swing is independent of input common mode. Drive REF from a low impedance; a divider on REF degrades CMRR and gain in classic in-amps (AD8237 datasheet).

### Strain gauges and load cells

A load cell is a full bridge, typically 1–3 mV/V at full load (common practice): 6.6 mV full scale at 3.3 V and 2 mV/V, centred at mid-supply.

Example (computed): INA333 on 3.3 V, 2 mV/V cell, 0–3.3 V ADC. Gain 400 gives 2.64 V full scale; RG = 100 kΩ / 399 = 251 Ω (249 Ω, 0.1 %). REF at 0.3 V keeps zero load above the swing limit. 25 µV offset becomes 10 mV (0.4 %); tare it.

- Excite the bridge from the ADC reference.
- Use shielded 4-wire cable; 6-wire cells add sense lines for the excitation drop.
- Put equal RC filters on both inputs plus a differential capacitor about 10 × larger (common practice).
- HX711 (Avia): channel A gain 128 (±20 mV at AVDD = 5 V) or 64, channel B gain 32, 10 or 80 samples/s, input common mode AGND + 1.2 V to AVDD − 1.3 V.

## 11. Current sensing

| Method | Pros | Cons |
|---|---|---|
| Low-side shunt | Common mode near 0 V; any RRI op-amp works | Load ground lifts by I × R; misses load-to-ground shorts |
| High-side shunt | Load stays grounded; sees shorts | Amplifier must handle the supply as common mode |
| Hall sensor | Isolation, no loss | Offset, drift, stray fields |

| Part | Common mode | Gain | Offset max | Gain error | Notes |
|---|---|---|---|---|---|
| INA180 | −0.2 to 26 V | 20 / 50 / 100 / 200 V/V | ±150 µV | ±1 % | SOT-23-5, unidirectional, up to 350 kHz |
| INA181 | −0.2 to 26 V | 20 / 50 / 100 / 200 V/V | ±150 µV | ±1 % | REF pin, bidirectional |
| INA240 | −4 to 80 V | 20 / 50 / 100 / 200 V/V | ±25 µV | 0.20 % | PWM rejection, motor phases, 400 kHz |
| INA219 | 0–26 V | digital | 50–100 µV | 0.3–0.5 % | 12-bit I²C, current and bus voltage |
| INA226 | 0–36 V | digital | 10 µV | 0.1 % | 16-bit I²C, high or low side |

Example (computed): 5 A into a 3.3 V ADC with INA180A2 (G = 50). 3.0 V at 5 A needs 60 mV: 12 mΩ. Use 10 mΩ (2.5 V at 5 A, headroom to 6 A); 0.25 W at 5 A, so use a 1 W 2512.

- Kelvin-route sense lines from the inner pad edges. One square (1 mm × 1 mm) of 1 oz copper is about 0.5 mΩ, 5 % of a 10 mΩ shunt (common practice).
- Place the amplifier at the shunt; add input resistors only if the datasheet allows (bias current causes gain error).
- Bidirectional current: part with a REF pin, REF at mid-scale.

## 12. ADC front ends for microcontrollers

### Source impedance versus sample-and-hold

The sampling capacitor (a few pF to about 16 pF) must charge to within ½ LSB during the sample time. ST AN2834: T_S × f_ADC ≥ R_in × C_sh × ln(2^(N+1)) cycles, so R_in,max ≈ T_S / (C_sh ln(2^(N+1))).

Example (computed, AN2834's C_sh = 16 pF, 12 bits): T_S = 1 µs allows about 6.9 kΩ, minus the internal switch resistance. A 100 kΩ / 22 kΩ divider (18 kΩ Thevenin) is too high. Fixes:

1. Longer sample time or slower ADC clock.
2. A pin capacitor C_ext ≥ C_sh × 2^N / 0.5 (AN2834: 131 nF, use 150–220 nF). The cost is bandwidth (18 kΩ × 100 nF = 1.8 ms) and the need to space conversions.
3. An op-amp buffer, then 50–100 Ω and 1–100 nF at the pin.

The "0.1 µF on each ESP32 ADC pin" rule in `pcb-design/references/esp32-hardware.md` is fix 2.

### Attenuation and range

ESP32-family ADCs reach full range only with attenuation and are least accurate at the top: the ESP32-S3 gives ±5 mV calibrated error at 0 dB and ±50 mV at 12 dB (0–2900 mV) (`pcb-design/references/esp32-hardware.md`). Keep the signal inside the range with margin and read with the calibrated API (`embedded-firmware/references/io-patterns.md`). For better than about 1 %, use an external ADC such as ADS1115 (16-bit I²C, PGA ±0.256 to ±6.144 V, 8–860 samples/s, 150 µA).

### Scaling a 0–10 V input (computed, 3.3 V ADC)

- R1 = 22 kΩ top, R2 = 10 kΩ bottom: 10 V gives 3.125 V; Thevenin 6.9 kΩ; 100 nF at the pin.
- A miswired 24 V puts 7.5 V on the pin. Clamp with a dual Schottky (BAT54S) to 3.3 V and GND, with R1 as the series element.
- Injected current at 24 V: (24 − 3.6) / 22 k ≈ 0.93 mA, minus 0.36 mA in R2, so 0.57 mA flows into the 3.3 V rail. The rail load must exceed that or the rail rises; a sleeping battery board may not. Clamp to ground with a zener or TVS instead when the rail load is tiny.
- Add a TVS at the connector for field wiring (`pcb-design/references/protection-and-mains-safety.md`).

### 4–20 mA input

- 150 Ω (0.6–3.0 V) or 250 Ω (1–5 V), 0.1 %, at least 0.25 W; 60 mW at 20 mA in 150 Ω (computed).
- A wiring fault that puts 24 V across 150 Ω drives 160 mA and 3.8 W (computed): add a resettable fuse or current limiter, and a clamp at the ADC.
- 1 kΩ and 100 nF between the resistor and the pin.
- NAMUR NE 43: measurement 3.8–20.5 mA; failure ≤ 3.6 mA or ≥ 21 mA.

## 13. DACs and PWM-to-analog

Check that the MCU has a DAC at all; RP2040, ESP32-C3 and ESP32-S3 do not. The RP2040 product brief lists only ADC inputs (GPIO26–29), and ESP-IDF's peripheral API lists for the ESP32-C3 and ESP32-S3 have no DAC entry (both offer sigma-delta modulation, SDM, as a filtered-PWM alternative); the DAC driver covers the original ESP32 (two 8-bit channels, GPIO25 and GPIO26) and the ESP32-S2 (GPIO17 and GPIO18). Use PWM plus filtering for slow 8–10-bit setpoints, an I²C DAC such as MCP4725 (12-bit, with EEPROM) for stored setpoints, and an SPI DAC with its own reference for speed or accuracy.

PWM ripple (computed): first-order RC with period much shorter than RC: ripple p-p ≈ V_PWM × D (1 − D) / (f_PWM R C), worst at D = 0.5: V_PWM / (4 f R C).

Example (computed): 3.3 V, 20 kHz, ripple below 1 LSB of 10 bits (3.2 mV). One RC needs RC ≥ 13 ms (12 Hz corner) and settles in about 100 ms. Two RC stages at 194 Hz each (10 kΩ / 82 nF, then 100 kΩ / 8.2 nF so the second does not load the first) attenuate the 2.1 V peak fundamental by about 10⁻⁴ to 0.2 mV and settle in under 10 ms.

- The PWM amplitude is the GPIO supply; for accuracy, drive the filter from a logic buffer powered by a reference (common practice), or use a DAC.
- Buffer the output with an op-amp.
- Total error is ripple plus duty-cycle resolution, with an optimum PWM frequency (TI SPRAA88).

## 14. 4–20 mA transmitters and receivers

A two-wire transmitter runs from the loop on less than 4 mA. XTR115 (TI): loop 7.5–36 V, I_O = 100 × I_IN, 2.5 V reference and 5 V regulator for the sensor, external NPN carries the loop current. 4 mA zero = 40 µA into I_IN (62.5 kΩ from the 2.5 V reference); the datasheet example uses R_IN = 20 kΩ for 0.8–4 V → 4–20 mA. XTR116 has a 4.096 V reference.

Compliance (computed): V_loop_min ≥ V_transmitter_min + I_max × (R_receiver + R_wire) + protection drops. Example: XTR115 7.5 V + 20 mA × (250 + 2 × 25) Ω + 1.4 V bridge = 14.9 V, leaving 9 V margin on 24 V.

A three-wire transmitter can be an op-amp driving a transistor with a sense resistor; protect its output against shorts to the loop supply and reverse connection.

## 15. Thermistors and RTDs

### NTC divider

Murata: R(T) = R0 exp[B (1/T − 1/T0)], T in kelvin. B is defined between two temperatures (Murata: 25/50 °C); B values from different point pairs are not comparable.

Fixed resistor from the ADC reference (or a GPIO) to the pin, NTC to ground, 100 nF at the pin. Fixed resistor = NTC value at the centre of the range of interest (common practice).

10 kΩ NTC, B = 3950, 10 kΩ fixed, 3.3 V ratiometric, 12-bit (computed):

| Temperature | NTC | Pin voltage | Code |
|---|---|---|---|
| −20 °C | 105.4 kΩ | 3.014 V | 3740 |
| 0 °C | 33.6 kΩ | 2.543 V | 3156 |
| 25 °C | 10.0 kΩ | 1.650 V | 2048 |
| 50 °C | 3.59 kΩ | 0.871 V | 1081 |
| 85 °C | 1.09 kΩ | 0.323 V | 401 |
| 100 °C | 698 Ω | 0.215 V | 267 |

Sensitivity is −37 mV/°C at 25 °C but only −9 mV/°C at 85 °C and −16 mV/°C at −20 °C (computed). Self-heating at 25 °C: 0.27 mW; with Murata's 1 mW/°C bare-element constant (mounted parts dissipate 3–4 × better) the error is 0.07–0.27 °C. The divider draws 165 µA if left powered.

### Steinhart-Hart

1/T = A + B ln R + C (ln R)³. Fit A, B, C from three calibration points across the range (SRS note) or from the maker's R–T table.

```c
// NTC on the low side: r = R_FIXED * code / (FULL_SCALE - code)
float ntc_celsius(float r) {
    const float A = 1.1384e-3f, B = 2.3245e-4f, C = 9.489e-8f;  // SRS example fit; replace
    float lr = logf(r);
    return 1.0f / (A + B * lr + C * lr * lr * lr) - 273.15f;
}
```

The coefficients are the SRS note's fit for one 10 kΩ thermistor, not universal values.

### RTDs

Callendar-Van Dusen (MAX31865 datasheet): R(T) = R0 [1 + aT + bT² + c(T − 100)T³], a = 3.9083 × 10⁻³, b = −5.775 × 10⁻⁷, c = −4.183 × 10⁻¹² below 0 °C and 0 above. A PT100 changes about 0.39 Ω/°C: 0.39 mV/°C at 1 mA.

- 3-wire connection cancels lead resistance; 4-wire is best.
- Excitation 1 mA or less (common practice).
- MAX31865: excitation, 15-bit ADC, fault detection, SPI; R_REF = 4 × R0 (400 Ω for PT100, 4 kΩ for PT1000, 0.1 %); R_RTD = code × R_REF / 2¹⁵; 3.0–3.6 V supply; ±45 V input protection.

## 16. Noise and grounding

- Thermal noise √(4kTR): 4.1 nV/√Hz for 1 kΩ, 12.8 nV/√Hz for 10 kΩ at 25 °C (computed). RMS noise = density × √bandwidth; limit bandwidth.
- Compare op-amp voltage noise (TLV9062 16 nV/√Hz at 1 kHz, OPA2333 55 nV/√Hz) and current noise for high source impedances. Zero-drift parts have no 1/f noise (OPA2333: 1.1 µV p-p, 0.1–10 Hz).
- Averaging N samples cuts white noise by √N (common practice), not offset, drift or interference at the sample rate.
- Keep high-impedance nodes short; return the ADC pin capacitor to the plane next to the MCU ground pin.
- Keep analog traces away from switch nodes, inductors, crystals and PWM lines; one continuous ground plane (`pcb-design/references/stackups-and-routing.md`, ground and return paths, floor planning).
- 100 nF at every op-amp supply pin, 1–10 µF per rail section (common practice).
- Ground cable shields at the board end for low-frequency analog signals (common practice).

## 17. Part table

From manufacturer product pages and datasheets at 25 °C ("typ" where only typical values are published).

| Part | Supply | GBW / delay | Slew | Vos max | IB | Iq per ch | In / out | Notes |
|---|---|---|---|---|---|---|---|---|
| LM358 | 3–30 V | 0.7 MHz | 0.3 V/µs | 7 mV | 150 nA | 0.35 mA | V− / V− | Output high 1.4–2 V below V+ |
| LM358B | 3–36 V | 1.2 MHz | — | 3 mV | 35 nA | 0.3 mA | V− / V− | Drop-in upgrade |
| LMV358 | 2.7–5.5 V | 1 MHz | 1 V/µs | 7 mV | 250 nA | 0.105 mA | V− / RRO | CM to V+ − 0.8 V; LMV321 single |
| MCP6002 | 1.8–6 V | 1 MHz | 0.6 V/µs | 4.5 mV | 1 pA typ | 100 µA | RRIO | 500 pF at 45° margin |
| TLV9002 | 1.8–5.5 V | 1 MHz | 2 V/µs | 1.5 mV | 5 pA typ | 60 µA | RRIO | Many packages |
| TLV9062 | 1.8–5.5 V | 10 MHz | 6.5 V/µs | 1.6 mV | 0.5 pA typ | 538 µA | RRIO | Fast buffers, filters |
| OPA2333 | 1.8–5.5 V | 0.35 MHz | 0.16 V/µs | 10 µV | 200 pA | 17 µA | RRIO | Zero drift |
| LM393 | 2–36 V | 1.3 µs | — | 5 mV | 50 nA | 0.225 mA | to GND / OC | Comparator; LM393B 1 µs |
| TLV3201 | 2.7–5.5 V | 40 ns | — | 5 mV | 0.05 nA | 40 µA | RRI / push-pull | Comparator |

| Reference | Type | Voltage | Accuracy | Current |
|---|---|---|---|---|
| TL431 | Shunt, adjustable | 2.495–36 V | 0.5 / 1 / 2 % | 1–100 mA |
| TLV431 | Shunt, adjustable | 1.24–6 V | 0.5 / 1 / 1.5 % | about 55–80 µA min, 15 mA max |
| LM4040 | Shunt, fixed | 2.048 / 2.5 / 3 / 4.096 / 5 / 8.192 / 10 V | 0.1–1 % | 45–75 µA min, 15 mA max |
| REF3030 | Series | 3.0 V | ±0.2 %, 75 ppm/°C | 42 µA Iq, 25 mA out, 1.8–5.5 V in |

KiCad footprints: `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`, `Package_SO:VSSOP-8_3.0x3.0mm_P0.65mm`, `Package_SO:MSOP-8_3x3mm_P0.65mm`, `Package_TO_SOT_SMD:SOT-23-5`, `Package_TO_SOT_SMD:SOT-23`. TL431 and TL432 have different SOT-23 pinouts; check the datasheet.

## Sources

- https://www.ti.com/product/LM358
- https://www.ti.com/lit/ds/symlink/lm358.pdf
- https://www.ti.com/product/LMV358
- https://www.microchip.com/en-us/product/MCP6002
- https://au.element14.com/microchip/mcp6002t-e-mc/op-amp-1mhz-0-6v-us-dfn-8/dp/2851667RL
- https://www.ti.com/product/TLV9002
- https://www.ti.com/product/TLV9062
- https://www.ti.com/product/OPA2333
- https://www.ti.com/product/LM393
- https://www.ti.com/product/TLV3201
- https://www.ti.com/product/TL431
- https://www.ti.com/lit/ds/symlink/tl431.pdf
- https://www.ti.com/product/TLV431
- https://www.ti.com/product/LM4040
- https://www.ti.com/product/REF3030
- https://www.ti.com/product/INA333
- https://www.analog.com/en/products/ad8237.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/AD8237.pdf
- https://www.ti.com/product/INA180
- https://www.ti.com/product/INA181
- https://www.ti.com/product/INA240
- https://www.ti.com/product/INA219
- https://www.ti.com/product/INA226
- https://www.ti.com/product/ADS1115
- https://www.ti.com/product/XTR115
- https://www.ti.com/lit/ds/symlink/xtr115.pdf
- https://www.microchip.com/en-us/product/MCP4725
- https://www.analog.com/en/products/max31865.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX31865.pdf
- https://ti.com/lit/SBOA268
- https://ti.com/lit/SBOA313
- https://www.ti.com/lit/an/sloa024b/sloa024b.pdf
- https://ti.com/lit/SPRAA88
- https://wcm-cce.cldnet.analog.com/media/en/technical-documentation/application-notes/AN-849.pdf
- https://www.st.com/resource/en/application_note/cd00211314-how-to-get-the-best-adc-accuracy-in-stm32-microcontrollers-stmicroelectronics.pdf
- https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/73/HX711.pdf
- https://www.murata.com/products/thermistor/ntc/overview/basic/characteristic
- https://www.thinksrs.com/downloads/pdfs/applicationnotes/LDC%20Note%204%20NTC%20Calculator.pdf
- https://docs.vaisala.com/r/M212411EN-B/en-US/GUID-E40476FD-D92F-4BE2-ABBD-CF64B0D2D65A
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/adc/adc_oneshot.html
- https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008372-DS-1-rp2040-product-brief.pdf
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/index.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/peripherals/index.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/dac.html
