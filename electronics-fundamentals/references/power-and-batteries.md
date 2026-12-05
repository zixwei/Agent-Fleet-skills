# Power supplies and batteries (circuit level)

Use this file to choose regulators, size their parts, pick a battery chemistry, charger, protection and power path, estimate battery life and cut sleep current. It covers the schematic. Layout of power circuits (hot loops, trace and via currents, LDO heat, thermal vias) is in `pcb-design/references/power-and-thermal.md`; reverse-polarity, TVS, fuses and inrush are in `pcb-design/references/protection-and-mains-safety.md`; ESP32-S3 supply needs and USB-C wiring are in `pcb-design/references/esp32-hardware.md`; hold-up capacitor sizing and brown-out handling in firmware are in `embedded-firmware/references/persistence-and-power-fail.md`. MOSFETs and diodes are in `electronics-fundamentals/references/semiconductors.md`, capacitor derating in `electronics-fundamentals/references/passives-and-rlc.md`, current measurement in `electronics-fundamentals/references/measurement-and-debug.md`, MCU sleep modes in the `microcontrollers/references/` files.

## Quick rules

- Budget average current (battery life) and peak current (regulator, battery, capacitor ratings) separately.
- Count every always-on microamp in sleep: regulator Iq, dividers, pull-ups, LEDs, USB-UART bridges, charger and protection ICs, sensors.
- LDO only when (Vin − Vout) × I fits the package (`pcb-design/references/power-and-thermal.md` section 7 and 10.2). Otherwise buck, or buck then LDO.
- Check LDO dropout at peak current and minimum input (flat battery, sagging USB).
- Never use AMS1117-class regulators on battery boards: about 1.1–1.3 V dropout and 5 mA quiescent current.
- 1117-class LDOs want a tantalum or electrolytic output capacitor with some ESR; modern CMOS LDOs (AP2112K, ME6211, XC6220, TPS7A02) are stable with 1 µF ceramics. Follow the datasheet.
- Buck inductor: ripple 20–40 % of output current (TI SLVA477); saturation current above the converter's current limit (common practice).
- Derate MLCCs for DC bias: a 10 µF X5R at its rated voltage may give a fraction of that (`electronics-fundamentals/references/passives-and-rlc.md`).
- Battery boards: use regulators with PFM / power-save mode; noise-sensitive boards: forced PWM.
- Li-ion and LiPo: charge to 4.20 V (±1 % or better), never charge below 0 °C, stop discharge at 2.5–3.0 V. LiFePO4: 3.65 V, 2.5 V.
- Default charge current 0.5C unless the cell datasheet allows more (common practice).
- Every bare Li-ion cell needs a protection circuit (DW01-class plus dual MOSFET) unless the cell already has one. Never put Li-ion cells in series without per-cell monitoring and balancing.
- TP4056-class chargers: linear (hot at high current), no power path, input limited to about 6 V. Put the system load on a power path, not directly on BAT, if termination matters.
- Coin cells cannot supply Wi-Fi peaks. CR2032: 235 mAh at 0.19 mA; pulses of a few mA sag the voltage. Never charge a primary cell.
- Battery voltage divider: at least 1 MΩ total plus 100 nF at the ADC pin, or switch it off between readings.
- Power USB-UART bridges and indicator LEDs from VBUS, not the battery (common practice).
- Switch sensor power with its pull-ups; a powered-down sensor back-powered through I/O pins draws current and may latch.
- USB-C sink: one 5.1 kΩ per CC pin; never back-feed VBUS; OR sources with diodes or ideal diodes.
- USB PD sink: rate everything after the connector for the highest voltage the sink controller can negotiate, plus transients.
- Supercapacitors: limit inrush, stay under rated cell voltage, balance series cells.

## 1. Power budget method

1. List each load per rail with its current in every state (sleep, idle, active, radio TX peak).
2. Define how long each state lasts per cycle.
3. Average current = Σ (I_state × t_state) / t_cycle.
4. Add always-on currents (regulator Iq, dividers, protection IC, charger reverse current).
5. Battery life = usable capacity / average current. Use 70–80 % of rated capacity to cover temperature, ageing and cutoff voltage (common practice).
6. Check peaks: regulator current rating, dropout at peak, battery internal resistance drop, bulk capacitance.

### Worked example: battery IoT node (computed, illustrative numbers)

ESP32-class node on a 1000 mAh LiPo, wakes every 10 min, active for 2 s at 80 mA average (Wi-Fi connect and publish, peaks around 350 mA), sleeps the rest. Sleep loads: MCU 8 µA, sensor 1 µA, battery divider 1 MΩ + 1 MΩ (2.1 µA at 4.2 V), DW01 protection about 4 µA.

- Active average: 80 mA × 2 s / 600 s = 267 µA.
- Sleep average with each regulator:

| 3.3 V regulator | Iq | Sleep total | Average total | Life at 800 mAh usable |
|---|---|---|---|---|
| XC6220 (power-save mode) | 8 µA | 23 µA | 290 µA | 115 days |
| ME6211 | 55 µA | 70 µA | 337 µA | 99 days |
| AMS1117 | 5 mA | 5.0 mA | 5.3 mA | 6 days |

Conclusions: once Iq is below about 20 µA the active phase dominates, so shorten connect time (static IP, batched uploads) before chasing microamps. The 350 mA peak excludes 200–300 mA LDOs (XC6206, MCP1700). An LDO also stops regulating when the cell falls below 3.3 V plus dropout, leaving the bottom of the discharge curve unused; a buck-boost (TPS63802, 11 µA Iq) uses the cell down to its cutoff.

## 2. Linear regulators (LDOs)

Selection parameters:

| Parameter | What to check |
|---|---|
| Dropout | At your peak current and temperature; Vin_min ≥ Vout + dropout |
| Quiescent current (Iq) | Matters in sleep; some parts rise sharply in dropout |
| Max current | Continuous, and thermal limit: P = (Vin − Vout) × I + Vin × Iq |
| Output capacitor | Minimum value, allowed ESR range, ceramic or not |
| PSRR | Rejection of upstream ripple, falls with frequency; matters behind a switcher or for RF and analog rails |
| Max input | Abs max with transients, not nominal |
| Enable, discharge, soft start | Useful for sequencing and switching rails off |

| Part | Iout | Dropout | Iq | Vin | Output capacitor | Package |
|---|---|---|---|---|---|---|
| AMS1117-3.3 (LCSC C6186) | 800 mA–1 A (see note) | 1.3 V max | 5 mA | 15 V abs max | Tantalum, 10–22 µF class | SOT-223 |
| AP2112K-3.3TRG1 (C51118) | 600 mA | 250 mV typ at 600 mA | 55 µA | 2.5–6 V | 1 µF (ceramic, tantalum or aluminium) | SOT-25 (SOT-23-5) |
| ME6211C33M5G-N (C82942) | 500 mA | 120 mV at 100 mA, 260 mV at 200 mA | 55 µA | 2–6.5 V | 1 µF ceramic (test condition) | SOT-23-5 |
| XC6220 | 1 A | 20 mV at 100 mA, 60 mV at 300 mA (3.0 V type) | 8 µA power-save, 50 µA high-speed | 1.6–6 V | Low-ESR ceramic | USP-6C |
| TPS7A02 | 200 mA | 270 mV max at 200 mA (3.3 V) | 25 nA | 1.5–6 V | ≥ 1 µF | SOT-23-5, X2SON, DSBGA |
| XC6206P332MR-G (C5446) | 200 mA | 250 mV at 100 mA | 1 µA | 6 V | Low-ESR ceramic, 1 µF or more | SOT-23 |
| MCP1700T-3302E/TT (C39051) | 250 mA | 178 mV at 250 mA (2.8 V type) | 1.6 µA | 2.3–6 V | Ceramic (unverified: Microchip datasheet blocked by robots.txt) | SOT-23 |

Sources disagree: LCSC lists AMS1117 at 1 A output; the 1117-class TI LM1117 is rated 800 mA. Design for 800 mA at most, and less where heat limits it. TI states LM1117 needs at least 10 µF tantalum on the output; the AMS1117 datasheet asks for 22 µF solid tantalum (unverified: AMS datasheet blocked by robots.txt). Use a 22 µF tantalum or a low-ESR electrolytic plus a ceramic for AMS1117 (common practice).

Rules:

- Battery and sleep: XC6220, TPS7A02, MCP1700 or XC6206 (within their current). Wi-Fi peaks: at least 500 mA (AP2112K, ME6211 only with margin, XC6220).
- From 5 V USB to 3.3 V at a few hundred mA, AMS1117 works but wastes heat; AP2112K or ME6211 save 5 mA of idle current.
- Iq figures are at no load; some LDOs draw much more when the input falls into dropout. Check the Iq-versus-Vin plot when the battery runs down.
- Place 1 µF (or the datasheet value) at input and output pins; add input capacitance after long cables or battery leads.
- Thermal limits and copper area: `pcb-design/references/power-and-thermal.md` sections 5 and 7.

## 3. Switching topologies

| Topology | Vout vs Vin | Use for | Notes |
|---|---|---|---|
| Buck | Vout < Vin | 12/24 V to 5/3.3 V; Li-ion to 1.8 V or lower | Pulsed input current: input capacitor is critical |
| Boost | Vout > Vin | 1–2 cells to 5 V; LED strings | Output current pulsed; no short-circuit protection in a basic boost (input connects through the diode to the output) |
| Buck-boost (4-switch) | either | Li-ion (3.0–4.2 V) to 3.3 V; supercap backup | TPS63802: 1.3–5.5 V in (start-up needs 1.8 V), 2 A at 3.3 V, 11 µA Iq |
| SEPIC | either, same polarity | Wide-range inputs (automotive 9–16 V to 12 V) | Two inductors or a coupled inductor; the coupling capacitor blocks DC from input to output when off (common practice) |
| Inverting buck-boost | negative output | −5 V for op-amps, LCD bias | Often a buck IC with ground and output swapped; check the datasheet's inverting application note |
| Flyback | any, isolated | Mains AC-DC, isolated DC-DC | Transformer design and safety spacing; prefer certified modules for mains (`pcb-design/references/protection-and-mains-safety.md`) |

Choose a buck when an LDO cannot dissipate (Vin − Vout) × I, or a battery feeds a much lower rail (common practice).

## 4. Designing a buck converter

Formulas (TI SLVA477):

- Duty cycle: D = Vout / (Vin_max × η)
- Inductor: L = Vout × (Vin − Vout) / (ΔI_L × Vin × f_s), with ΔI_L = 0.2–0.4 × I_out_max
- Ripple with the chosen L: ΔI_L = (Vin_max − Vout) × D / (f_s × L)
- Peak switch current: I_SW_max = I_out_max + ΔI_L / 2; IC capability: I_LIM_min − ΔI_L / 2 must exceed I_out_max
- Output capacitor for ripple: C_out_min = ΔI_L / (8 × ΔV_out × f_s); ESR ripple = ESR × ΔI_L
- Output capacitor for load-step overshoot: C_out = ΔI_out² × L / (2 × Vout × V_os); often the larger requirement
- Feedback divider: divider current ≥ 100 × I_FB; R1 (to Vout) = R2 × (Vout / V_FB − 1)
- Input capacitor: datasheet minimum, X5R or better. Input RMS current ≈ I_out √(D (1 − D)) (common practice).
- Use the datasheet's recommended values first; these formulas are for when it gives none.

### Worked example (computed): 24 V to 5 V at 2 A

LMR51430 class part (4.5–36 V in, 3 A, 500 kHz option, PFM or FPWM versions, SOT-23-6). Design for Vin_max = 28 V, η = 0.9.

| Step | Result |
|---|---|
| D | 5 / (28 × 0.9) = 0.20 |
| L for 30 % ripple (0.6 A) | 5 × 23 / (0.6 × 28 × 500 kHz) = 13.7 µH → 15 µH |
| Actual ripple | 0.55 A; peak switch current 2.27 A |
| Inductor | Saturation current above the IC's current limit, RMS rating ≥ 2.5 A, shielded |
| C_out for 25 mV ripple | 0.55 / (8 × 0.025 × 500 kHz) = 5.5 µF |
| C_out for 1 A step, 100 mV overshoot | 1² × 15 µH / (2 × 5 × 0.1) = 15 µF |
| Chosen C_out | 2 × 22 µF 10 V X7R 1206 (DC-bias derated to roughly half) |
| Input RMS current | about 0.8 A at 24–28 V; 2 × 10 µF 50 V X7R plus 100 nF at the pins |
| Feedback | V_FB from the datasheet; with 0.6 V (example) and R2 = 10 kΩ: R1 = 73.2 kΩ |
| Loss | 10 W out at 90 % is 1.1 W in the IC and inductor |

Check the minimum on-time: at 28 V in and 500 kHz the on-time is about 0.4 µs (D / f_s), well above the part's 70 ns minimum (computed).

### Boost formulas (TI SLVA372)

- D = 1 − (Vin_min × η) / Vout
- L = Vin × (Vout − Vin) / (ΔI_L × f_s × Vout), with ΔI_L = 0.2–0.4 × I_out × Vout / Vin
- I_SW_max = I_out / (1 − D) + ΔI_L / 2; IC capability: (I_LIM_min − ΔI_L / 2) × (1 − D)
- C_out_min = I_out × D / (f_s × ΔV_out)

Example (computed): Li-ion at 3.0 V to 5 V at 0.5 A, 1 MHz (TPS61023 class: 0.5–5.5 V in once started, 1.8 V start-up, 3.7 A valley current limit, 20 µA Iq). D = 0.49, battery current 0.98 A, ΔI_L = 0.25 A, L = 4.8 µH → 4.7 µH, C_out ≥ 4.9 µF for 50 mV.

### Light-load efficiency

Fixed-frequency PWM wastes switching and gate-drive loss at microamp loads. PFM / power-save mode skips cycles: TPS62840 has 60 nA Iq and 80 % efficiency at 1 µA (3.6 V to 1.8 V). PFM ripple is larger and its frequency moves with load, so use forced PWM for RF, audio and precision analog rails, or follow the switcher with an LDO. LMR51430 is sold in both PFM and FPWM versions; order the one you need.

### EMI

- Most emissions come from the input hot loop and the switch node; layout rules are in `pcb-design/references/power-and-thermal.md` section 6.
- Use shielded inductors; keep the switch node small and away from antennas and analog inputs.
- Add an input filter (ferrite or small inductor plus capacitor) on long supply cables (common practice).
- Higher frequency: smaller parts, more switching loss; 400 kHz–2 MHz is typical (common practice).

### Modules or discrete

Modules with integrated inductor cut layout risk and design time at higher unit cost; 78xx-footprint switching modules replace linear regulators on through-hole boards. Choose discrete for volume cost, odd voltages or height limits. Hobby buck boards suit prototypes only: unknown parts and margins (common practice).

## 5. Battery chemistries

| Chemistry | Nominal | Full charge | Discharge cutoff | Charge temperature | Notes |
|---|---|---|---|---|---|
| Li-ion / LiPo (LCO, NMC) | 3.6–3.7 V | 4.20 V (some NMC 4.30 V) | 2.5 V (use 3.0–3.3 V for life) | 0–45 °C | 500–2000 cycles; most capacity between 4.1 and 3.5 V (common practice) |
| LiFePO4 | 3.2–3.3 V | 3.65 V | 2.5 V (below 2 V damages) | 0–45 °C (common practice) | Flat curve: voltage barely tells state of charge; 2000+ cycles; thermal runaway 270 °C vs 150–210 °C for LCO/NMC |
| NiMH | 1.2 V (common practice) | Terminate on −ΔV ≤ 5 mV/cell, temperature, or timer | about 1.0 V (common practice) | 0–45 °C | Trickle 0.05C at most, not indefinitely |
| Alkaline AA | 1.5 V | not rechargeable | 0.8–1.0 V | — | 150–300 mΩ fresh; capacity falls sharply at high drain |
| CR2032 (Li/MnO2) | 3.0 V | not rechargeable | 2.0 V | — | 235 mAh at 0.19 mA; −30 to 60 °C; about 1 %/year self-discharge |

Sources: Battery University (Li-ion, LiFePO4, NiMH, temperatures), Energizer (alkaline, CR2032).

Rules:

- Never charge Li-ion below 0 °C: lithium plating causes permanent damage and a safety risk (Battery University BU-410).
- A 3.3 V LDO from Li-ion stops regulating around 3.4–3.6 V depending on dropout, so plan for a buck-boost or a 3.0 V rail if the last 10–20 % of capacity matters (common practice).
- Two alkaline or NiMH cells (1.8–3.2 V) need a boost or buck-boost for 3.3 V.

### Coin cells

Energizer's CR2032 datasheet gives 235 mAh to 2.0 V on a 15 kΩ load (0.19 mA); on 6.8 mA pulses the voltage falls to about 2.7 V. Capacity drops at higher current. A CR2032 cannot run Wi-Fi; it can run BLE or sub-GHz radios with a reservoir capacitor.

- Reservoir (computed): C = I × t / ΔV. A 10 mA, 5 ms radio burst with 0.3 V allowed droop needs 167 µF; use a low-leakage capacitor (its leakage is a permanent load).
- Energizer gives 1 µA maximum reverse charge. When a coin cell backs up another supply, isolate it with a low-leakage Schottky or an ideal diode; never let the main rail charge it.

## 6. Charging

### CC/CV for Li-ion

Pre-charge at about C/10 below about 2.9–3.0 V; constant current at the set rate; constant voltage at 4.20 V; terminate when the current falls to about C/10. Use 0.5C as the default rate (Battery University gives 0.7–1C as typical for LCO/NMC; small LiPo pouches vary) (common practice).

### TP4056-class linear chargers

TP4056-42-ESOP8 (TOP POWER, LCSC C16581) and second sources such as UMW's TP4056.

| Item | Value |
|---|---|
| Charge voltage | 4.2 V ±1 % |
| Charge current | I_BAT (mA) = 1200 / R_PROG (kΩ): 1.2 kΩ → 1000 mA, 2.4 kΩ → 500 mA, 4.0 kΩ → 300 mA, 12 kΩ → 100 mA |
| Trickle | Below 2.9 V, about 1/10 of set current |
| Termination | At 1/10 of set current |
| Recharge | When the cell falls about 100 mV below float |
| TEMP pin | Charging pauses outside 45–80 % of VCC; TEMP to GND disables |
| Thermal regulation | Current reduced above about 135 °C die temperature |
| Status | CHRG low while charging, STDBY low when done (open drain) |
| Input | UMW datasheet: 4.0–6.5 V operating, 6.5 V abs max; UVLO about 3.8 V |

Sources disagree: the LCSC listing for TOP POWER's TP4056-42-ESOP8 gives a 4–8 V operating range; UMW's TP4056 datasheet gives 6.5 V absolute maximum. Treat 6 V as the limit for any TP4056 and protect VBUS with a TVS.

Limits (computed and common practice):

- Linear dissipation: (Vin − Vbat) × I. 5 V to a 3.0 V cell at 1 A is 2 W; the chip throttles. Use 500 mA or less without a large thermal pad, or a switching charger.
- No power path: a system load on BAT takes part of the charge current, so the charger may never see C/10 and never terminate. Use load sharing (section 8) or a power-path charger.
- Charge current for a 500 mAh LiPo at 0.5C: 250 mA → R_PROG = 4.8 kΩ, use 4.7 kΩ (255 mA).

Worked example, TEMP window (computed): 10 kΩ NTC (B = 3950) from TEMP to GND with 47 kΩ in parallel, 4.87 kΩ from VCC to TEMP. TEMP reaches 80 % of VCC at 0 °C (cold) and 45 % at 45 °C (hot), matching the Li-ion charge window. Divider current is about 0.4 mA at 25 °C from 5 V. The NTC must touch the cell.

### Switching and power-path chargers

| Part | Type | Key data |
|---|---|---|
| BQ24074 | Linear with dynamic power-path management | 1.5 A; USB 100/500 mA or programmed input limit; 4.35–10.2 V recommended input, 10.5 V OVP, 28 V abs max; NTC input; safety timers |
| BQ25895 | Switching buck, NVDC power path, I²C | 3.9–14 V in (22 V abs max); 5 A charge; 1.5 MHz; BC1.2 detection; 5 V OTG boost up to 3.1 A; ADC |
| BQ24650 | Switching buck controller for solar | 5–28 V in; up to 10 A; input-voltage regulation for maximum power; Li-ion, LiFePO4, lead acid; 1–6 cells |

Use a switching charger above about 1 A, when the input is well above the cell voltage, or when you need OTG output. Use a power-path charger whenever the system must run from USB with a flat or missing battery.

### Solar input

A solar panel is a current source that collapses in voltage when overloaded. A plain linear charger pulls the panel below its maximum-power voltage and gets little energy. Use a charger with an input-voltage regulation loop that reduces charge current to hold the panel near its maximum-power point (BQ24650 for larger panels). Size the panel for the daily energy budget plus losses and the worst month (common practice), and add a reverse-current block (Schottky or ideal diode) so the battery does not discharge into the panel at night.

## 7. Protection and BMS

### Single cell: DW01-class plus dual MOSFET

The DW01 family (Fortune) drives two series N-MOSFETs (FS8205A-class dual MOSFET) in the negative lead.

| Item | Value (typical) |
|---|---|
| Overcharge detect / release | 4.25–4.35 V / 0.05–0.2 V lower (variant-dependent: DW01+ 4.30 / 4.10 V) |
| Over-discharge detect / release | 2.40 V / 3.00 V |
| Overcurrent | 150 mV across both MOSFETs (120–180 mV), 20 ms delay |
| Short circuit | 1.35 V, about 50 µs |
| Supply current | 3–6 µA operating |
| Application parts | R1 470 Ω and C1 100 nF on VCC; R2 1–2 kΩ on CS |

Overcurrent trip (computed from the datasheet relation R_ON = V_OI / (2 × I_T)): with two 25 mΩ MOSFETs (example value; check the MOSFET datasheet at the gate voltage the cell provides), I_T = 0.15 V / (2 × 25 mΩ) = 3 A. The trip current falls as the cell discharges, because R_DS(on) rises at lower gate drive.

Many hobby LiPo pouches and 18650 cells already carry a protection board; check before adding another.

### Multi-cell packs

- Use a BMS with per-cell voltage monitoring, protection FETs and balancing. BQ76920 (TI): 3–5 series cells, integrated balancing FETs, cell and thermistor ADC, coulomb-counter ADC, I²C to a host MCU that controls balancing and the FETs (check the datasheet for which protections act without the host).
- Passive balancing bleeds the highest cells through resistors during charge; active balancing moves charge between cells and suits large packs (common practice).
- Match cells (same model, batch and state of charge) before assembly (common practice).

## 8. Power path

| Method | How | Drop | Notes |
|---|---|---|---|
| Schottky OR | Diode from each source to the system | 0.3–0.5 V | Simple; the drop wastes too much of a 3.7 V cell feeding a 3.3 V LDO |
| P-MOSFET load sharing | VBUS feeds system through a Schottky; P-FET from battery to system, gate pulled up by VBUS and down by a resistor | Schottky drop from VBUS; I × R_DS(on) from battery | With VBUS present the P-FET is off and the charger sees only the cell, so termination works (common practice) |
| Ideal diode | LM66100: 1.5–5.5 V, 1.5 A, 79 mΩ at 5 V, 150 nA Iq, reverse blocking; two for ORing | mV | Best for battery plus USB on low-voltage rails |
| Charger with power path | BQ24074 (linear), BQ25895 (switching NVDC) | — | Runs the system with a dead or absent battery |

Check the P-FET body diode orientation in load sharing: its body diode must point from battery to system, so that VBUS cannot charge the cell through it (common practice).

## 9. Fuel gauges

| Method | Accuracy | Notes |
|---|---|---|
| Voltage via ADC divider | Poor under load and with temperature; useless for LiFePO4's flat curve | Sample at rest, after the radio is off; average |
| MAX17048 (ModelGauge) | Voltage model with temperature and load compensation, no sense resistor | 1 cell (MAX17049: 2 cells); 23 µA active, 3 µA hibernate; I²C; alerts on SoC and voltage; ±7.5 mV voltage accuracy |
| BQ27441-G1 (Impedance Track) | Coulomb counting plus impedance model | 1 cell, 10 mΩ sense resistor, I²C 400 kHz, 200–8000 mAh |
| Coulomb counting with a current monitor (INA226) | Drifts with offset; needs a resync at full charge | Firmware must integrate; see `electronics-fundamentals/references/analog-and-opamps.md` section 11 |

Gauge ICs need configuration (capacity, chemistry, termination voltage) and a learning cycle.

## 10. Low-power design for MCUs

Leak list (computed examples at 3.3 V unless noted):

| Leak | Typical size | Fix |
|---|---|---|
| Regulator Iq | 1 µA – 5 mA | Section 2 table |
| Battery divider, 100 k + 100 k at 4.2 V | 21 µA | 1 MΩ + 1 MΩ with 100 nF (2.1 µA), or switch the divider with a MOSFET |
| 10 kΩ pull-up held low | 330 µA | Larger pull-ups, or drive the line high in sleep |
| Power LED | 1–2 mA | Remove or put it on a GPIO |
| USB-UART bridge on the battery rail | mA | Power it from VBUS only (common practice) |
| Sensor left powered | µA to mA | Switch its supply |
| Protection IC | 3–6 µA (DW01) | Unavoidable; include in budget |
| Charger reverse current | check datasheet | Choose parts with low battery drain |

Switching sensor power:

- Drive a small load (a few mA) directly from a GPIO; check the pin's current limit and voltage drop (common practice).
- Larger loads: P-MOSFET high-side switch with a gate pull-up, or a load-switch IC; add a soft start if the load capacitance is large, or the inrush browns out the MCU.
- Put I²C pull-ups and sensor I/O on the switched rail or drive the lines low before switching off; otherwise the sensor is back-powered through its ESD diodes.

Wake sources: internal RTC timer, GPIO or external wake pins, ultra-low-power coprocessors, external RTC alarm outputs, accelerometer or comparator interrupts. Hold output pins in a defined state during deep sleep. Sleep-current figures for each MCU are in `microcontrollers/references/` (`esp-family.md`, `nrf52-nrf54.md`, `stm32.md`, `rp2040-rp2350.md`).

Measure sleep current on a µA range or a power profiler; a 10 µA design that measures 400 µA usually has one of the leaks above (`electronics-fundamentals/references/measurement-and-debug.md`).

## 11. USB power

- VBUS is nominally 5 V: 4.75–5.25 V at the host port (unverified: USB-IF specifications download as ZIP archives), less at the device after cable drop. USB 2.0 ports give 500 mA after enumeration (2.5 W), USB 3.x 900 mA (4.5 W), BC 1.2 chargers 1.5 A; Type-C sources advertise default USB current, 1.5 A or 3 A at 5 V on CC (TI SLYY109, ST AN5225).
- A USB-C sink needs one 5.1 kΩ resistor from each CC pin to GND; pin-level wiring and the ESP32-S3 example are in `pcb-design/references/esp32-hardware.md` section 6.2.
- A sink can read the advertised current from the CC voltage (ADC or Type-C detector IC); take thresholds from the specification or the detector datasheet. ST AN5225 lists the sink windows across 5.1 kΩ Rd: default USB 0.25–0.61 V, 1.5 A 0.70–1.16 V, 3.0 A 1.31–2.04 V; Rd must be within ±10 % to tell the levels apart.
- Never connect the board's own 5 V to VBUS; OR sources with a Schottky or ideal diode.
- Hot-plugging a long cable rings VBUS above its nominal value; add a TVS and a moderate input capacitance (`pcb-design/references/protection-and-mains-safety.md` section 2.4).

### USB PD sink controllers

| Part | Configuration | Max | Notes |
|---|---|---|---|
| STUSB4500 (ST) | 3 sink PDOs in on-chip NVM, no MCU needed | 20 V, 5 A | PMOS VBUS switch gate drivers, dead-battery support, QFN-24 |
| TPS25730 (TI) | Resistor pin strapping, no firmware | 20 V, 5 A | Integrated power path with OVP and reverse-current protection, dead-battery support |

Low-cost PD trigger ICs, for example the WCH CH224 family (unverified: WCH's product pages need JavaScript), are common on LCSC. Rate downstream parts for the highest voltage the controller can request, plus transients: 25 V or more for a 20 V contract (common practice).

## 12. Supercapacitor backup

- Energy between two voltages: E = ½ C (V1² − V2²). Constant-current discharge time: t = C (V1 − V2) / I.
- Example (computed): keep a 3.3 V, 100 mA load alive for 2 s through an 85 %-efficient buck-boost: 0.78 J. A 0.1 F supercap from 5.0 V down to 2.0 V holds 1.05 J; 1 F holds 10.5 J.
- A converter that runs from a low input extracts more energy: TPS61023 runs from 0.5 V once started (1.8 V start-up); TPS63802 runs from 1.3 V (1.8 V start-up) and TI publishes supercapacitor backup notes for it.
- Limit charge current: an empty supercap is a short circuit at power-up; use a resistor, current-limited charger or load switch with soft start (common practice).
- Stay below the rated cell voltage (commonly 2.5–2.7 V per cell, common practice); series cells need balancing resistors or an active balancer.
- Include supercap leakage current in the sleep budget.
- Hold-up sizing for flash saves, with a worked example: `embedded-firmware/references/persistence-and-power-fail.md` section 10.

## 13. Power-tree template

Fill one row per rail before drawing the schematic; keep it in the project README.

| Rail | Source | Regulator | Vout and tolerance | I typ / peak | Dissipation or efficiency | Iq | Enable / sequencing | Protection | Notes |
|---|---|---|---|---|---|---|---|---|---|
| VIN 24 V | Terminal block | — | 18–30 V | 0.3 / 1.5 A | — | — | — | Fuse, reverse block, TVS | `pcb-design/references/protection-and-mains-safety.md` |
| 5 V | VIN | Buck (LMR51430 class) | ±2 % | 0.4 / 2 A | 90 % | 40 µA | Always on | Input caps, current limit | Feeds relays, LEDs, 3.3 V LDO |
| 3.3 V | 5 V | LDO (AMS1117 or AP2112K) | ±2 % | 120 / 350 mA | 0.6 W at peak | 5 mA / 55 µA | After 5 V | — | MCU, logic |
| VBAT | Li-ion 1S | — | 3.0–4.2 V | — | — | DW01 4 µA | — | DW01 + dual FET | Charger TP4056 or BQ24074 |
| 3.3 V (battery node) | VBAT | Buck-boost (TPS63802) or LDO (XC6220) | ±2 % | 0.03 / 350 mA | 90 % / linear | 11 µA / 8 µA | Always on | — | Section 1 example |
| 3.3 V_SENS | 3.3 V | P-FET load switch | — | 2 / 5 mA | — | 0 | GPIO | — | Sensors and their pull-ups |

## Sources

- https://www.lcsc.com/product-detail/C6186.html (AMS1117-3.3)
- https://www.lcsc.com/product-detail/C6187.html (AMS1117-5.0)
- https://www.ti.com/product/LM1117
- https://www.diodes.com/part/view/AP2112
- https://www.lcsc.com/product-detail/C51118.html (AP2112K-3.3TRG1)
- https://jlcpcb.com/partdetail/C82942 (ME6211C33M5G-N)
- https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2201121200_MICRONE-Nanjing-Micro-One-Elec-ME6211C25M5G_C2835813.pdf (ME6211 datasheet)
- https://www.lcsc.com/product-detail/C5835052.html (XC6220)
- https://www.ti.com/product/TPS7A02
- https://www.lcsc.com/product-detail/C5446.html (XC6206P332MR-G)
- https://product.torexsemi.com/system/files/series/xc6206.pdf (XC6206 datasheet: ceramic output capacitor, 1 µF or more)
- https://www.microchip.com/en-us/product/MCP1700
- https://www.lcsc.com/product-detail/C39051.html (MCP1700T-3302E/TT)
- https://www.ti.com/lit/an/slva477b/slva477b.pdf (buck power stage)
- https://www.ti.com/lit/an/slva372d/slva372d.pdf (boost power stage)
- https://www.ti.com/product/LMR51430
- https://www.ti.com/product/TPS61023
- https://www.ti.com/product/TPS63802
- https://www.ti.com/product/TPS62840
- https://batteryuniversity.com/article/bu-205-types-of-lithium-ion
- https://batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures
- https://batteryuniversity.com/article/bu-408-charging-nickel-metal-hydride
- https://data.energizer.com/pdfs/cr2032.pdf
- https://data.energizer.com/pdfs/e91.pdf
- https://www.lcsc.com/product-detail/C16581.html (TP4056-42-ESOP8)
- https://www.promelec.ru/fs/sources/ae/af/4e/4b/3eb61510954595f8c8c88d01.pdf (UMW TP4056 datasheet)
- https://www.ti.com/product/BQ24074
- https://www.ti.com/product/BQ25895
- https://www.ti.com/product/BQ24650
- https://atta.szlcsc.com/upload/public/pdf/source/20160616/1466072038371.pdf (Fortune DW01 datasheet)
- https://www.ti.com/product/BQ76920
- https://www.ti.com/product/LM66100
- https://www.analog.com/en/products/max17048.html
- https://www.ti.com/product/BQ27441-G1
- https://www.st.com/en/interfaces-and-transceivers/stusb4500.html
- https://www.ti.com/product/TPS25730
- https://www.ti.com/lit/wp/slyy109b/slyy109b.pdf (USB power levels)
- https://www.st.com/resource/en/application_note/an5225-introduction-to-usb-typec-power-delivery-for-stm32-mcus-and-mpus-stmicroelectronics.pdf (Type-C current levels and CC thresholds)
