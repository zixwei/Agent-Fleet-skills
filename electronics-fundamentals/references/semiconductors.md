# Semiconductors: diodes, transistors and switching

Use this file to choose and size diodes, LEDs, BJTs, MOSFETs, load switches, transistor arrays, opto-triacs and level shifters, and to check their dissipation. Elsewhere: protection chains, TVS, reverse polarity, relay suppression and optocoupler CTR in `pcb-design/references/protection-and-mains-safety.md`; copper and θJA corrections in `pcb-design/references/power-and-thermal.md`; output firmware in `embedded-firmware/references/io-patterns.md`; passives, power, motors and bus levels in `electronics-fundamentals/references/` (`passives-and-rlc.md`, `power-and-batteries.md`, `motors-and-actuators.md`, `digital-interfaces.md`).

## Quick rules

- For a 3.3 V GPIO, pick a MOSFET with RDS(on) specified at VGS ≤ 2.5 V. VGS(th) is the turn-on edge, not the working point. IRLZ44N (specified to 4 V) and 2N7002 (VGS(th) up to 2.5 V) fail this.
- Check VGS(max): AO3400A and AO3401A ±12 V, Si2302CDS ±8 V.
- Put 10–100 kΩ gate to source on every MCU-driven MOSFET so the load stays off at boot (common practice).
- Drive BJT switches at IB = IC/10, the ratio data sheets use for VCE(sat).
- Drive a P-FET high-side switch on a rail above the MCU supply through an NPN or N-FET level shift, never straight from a GPIO.
- Give every inductive load a flyback path: diode only (slow release) or diode plus Zener or TVS (fast). The switch must withstand supply plus clamp voltage.
- Schottky leakage rises about 10× from 25 °C to 100 °C (1N5819 at 40 V: 1 mA to 10 mA). Check it in hot and battery circuits.
- Use 1N4148-class diodes (4 ns) for signals and small flyback duty; never put a 1N4007 in a fast switching path.
- Size LED resistors at typical and maximum VF. InGaN (green, blue, white) LEDs at 3.3 V typical, 4.1 V max have no headroom on 3.3 V.
- Compute TJ = TA + P × θJA at the hot ambient with hot RDS(on) (1.5× at 125 °C). A SOT-23 FET on a modest pad handles about 0.3–0.5 W: plan 2 A for AO3400A, not its 5.7 A headline (computed).
- Switching time t ≈ Qg/Ig. A TO-220 FET driven from a GPIO takes microseconds per edge; use a gate driver for PWM.
- Bridges need dead time so both switches in a leg are never on together. Bootstrap drivers cannot hold 100 % duty.
- Switch mains loads with a zero-cross opto-triac (MOC3063M class) driving a power TRIAC, under the mains rules.
- AC solid-state relays cannot turn off DC. Use MOSFET-output relays for DC.
- Level shifting: BSS138 per line for open-drain I2C (to 400 kHz); 74AHCT for push-pull 3.3 V to 5 V; 74LVC (5.5 V-tolerant inputs) for 5 V to 3.3 V.
- For several relays prefer DMOS arrays (TBD62083A, 0.2 V at 100 mA) to Darlingtons (ULN2003A, 0.9 V).
- Check SOT-23 and TO-92 pinouts for every maker. The 2N3904 (onsemi) is E-B-C; the P2N2222A (onsemi) is C-B-E.

## 1. Diodes

### 1.1 Types and key numbers

| Part | Type, package | VRRM | IF | VF | Speed, leakage |
|---|---|---|---|---|---|
| 1N4148 (onsemi) | signal, DO-35 | 100 V | 300 mA DC, 200 mA avg | 1.0 V max at 10 mA | trr 4 ns; 4 pF |
| 1N4148W (ST(Semtech), LCSC C81598) | signal, SOD-123 | 75 V | 150 mA | 1 V at 50 mA | trr 4 ns |
| 1N4007 (Vishay) | rectifier, DO-41 | 1000 V | 1 A | 1.1 V at 1 A | trr not specified (slow); IR 5 µA, 50 µA at 125 °C |
| 1N5819 (onsemi) | Schottky, DO-41 | 40 V | 1 A | 0.34 V at 0.1 A, 0.6 V at 1 A, 0.9 V at 3 A | IR 1 mA (25 °C), 10 mA (100 °C) at 40 V; TJ max 125 °C |
| B5819W (JSCJ, LCSC C8598) | Schottky, SOD-123 | 40 V | 1 A | 0.6 V at 1 A | |
| SS34 (MDD, LCSC C8678) | Schottky, SMA | 40 V | 3 A | 0.55 V at 3 A | |
| SS34 (onsemi) | Schottky, SMC | 40 V | 3 A | 0.5 V at 3 A (family table) | IR 0.5 mA at 25 °C; 20 mA at 100 °C for the SS32–SS34 group (10 mA for SS35–S310) |
| BAT54 (onsemi) | small Schottky, SOT-23 | 30 V | 200 mA | 0.24 V at 0.1 mA, 0.32 V at 1 mA, 0.40 V at 10 mA, 0.8 V at 100 mA | trr 5 ns; IR 2 µA at 25 V |

- The same part name can come in different packages: onsemi's SS34 is SMC, while most LCSC SS34 parts are SMA. Match the footprint to the exact maker part.

### 1.2 Reverse recovery and leakage

- A PN diode conducts in reverse for trr after forward current stops: 4 ns for a 1N4148; not even specified for a 1N4007, which belongs at mains frequency only. Catch and freewheel paths in converters need Schottky or ultrafast diodes (common practice).
- Schottkys do not store charge but leak, more so when hot. 1N5819 at 40 V and 100 °C leaks 10 mA, 0.4 W of reverse dissipation (computed), comparable to its forward loss, and it can run away thermally. Keep reverse voltage well below rating in hot places, and count leakage in battery OR-ing and sample-and-hold paths.
- For OR-ing supplies and reverse blocking without the drop, use an ideal diode (section 4) or the FET methods in `pcb-design/references/protection-and-mains-safety.md` 2.2.

### 1.3 Zener diodes

onsemi MMSZ52xxB (SOD-123, 500 mW, ±5 %, RθJA 340 °C/W):

| Part | VZ at 20 mA | ZZT | ZZK at 0.25 mA | IR |
|---|---|---|---|---|
| MMSZ5226B | 3.3 V (3.14–3.47) | 28 Ω | 1600 Ω | 25 µA at 1 V |
| MMSZ5231B | 5.1 V (4.85–5.36) | 17 Ω | 1600 Ω | 5 µA at 2 V |
| MMSZ5242B | 12 V (11.4–12.6) | 30 Ω | 600 Ω | 1 µA at 9.1 V |

- Low-voltage Zeners have a soft knee (the 3.3 V part: 1600 Ω at 0.25 mA, 25 µA at 1 V). As an ADC or GPIO clamp it leaks and distorts readings; clamp with a Schottky to the rail or a TVS instead (common practice).
- Shunt regulator (computed): 12 V to 5.1 V for a 5 mA load, with 5 mA minimum Zener current: R = (12 − 5.1)/10 mA = 690 Ω, use 680 Ω. With no load the Zener dissipates 51 mW. Use a regulator for anything larger.
- Gate protection: a 12–15 V Zener from gate to source protects a ±20 V MOSFET on a 24 V high-side switch (`pcb-design/references/protection-and-mains-safety.md` 2.2).

### 1.4 TVS basics

A TVS is a Zener built for surge energy. Choose standoff VRWM at or above the maximum continuous voltage, check the clamp VC at the expected surge current against everything downstream, and size peak pulse power for the waveform (10/1000 µs or 8/20 µs). Unidirectional parts conduct forward on reverse polarity, so a fuse must come first. Full rules and an SMBJ33A example: `pcb-design/references/protection-and-mains-safety.md` 2.3 and 3.

### 1.5 LEDs and series resistors

Kingbright 0805 LEDs at 20 mA: APT2012SURCK red (AlGaInP) 1.95 V typ, 2.5 V max, 30 mA max; APT2012ZGCK green (InGaN) 3.3 V typ, 4.1 V max, 25 mA max; both 5 V reverse. Blue and white are InGaN too, with VF near the green value: APT2012QBC/D blue and APT2012QWF/D white are both 3.3 V typ, 4.0 V max at 20 mA, 30 mA max, 5 V reverse.

R = (Vsupply − VF)/IF, worked at typical and maximum VF (computed):

| Supply | LED | Target | R | Current at VF max |
|---|---|---|---|---|
| 3.3 V | red | 5 mA | 270 Ω | 3.0 mA |
| 5 V | red | 10 mA | 330 Ω (9.2 mA typ) | 7.6 mA |
| 3.3 V | green | any | no headroom | may not light |
| 5 V | green | 5 mA | 330 Ω (5.2 mA typ) | 2.7 mA |
| 12 V | red | 10 mA | 1 kΩ, 0.1 W: use 1206 | 9.5 mA |

- Run status LEDs at 2–5 mA; modern parts are bright there (common practice). Check the MCU's per-pin and total current limits (`microcontrollers/references/`) and use a transistor above them. For constant brightness use a current source (section 2.3) or an LED driver; strips are in `electronics-fundamentals/references/motors-and-actuators.md` 10.

## 2. BJTs

### 2.1 As a switch

- Saturate it: IB ≥ IC/10. onsemi specifies 2N3904 VCE(sat) at IC/IB = 10 (0.2 V at 10 mA, 0.3 V at 50 mA). Never design on typical hFE.
- RB = (VGPIO − VBE(sat))/IB, with VBE(sat) 0.85 V max at 10 mA and 0.95 V max at 50 mA (2N3904). Add 10–47 kΩ base to emitter to hold it off at boot (common practice).

**Worked example (computed): a 12 V relay coil of 400 Ω (30 mA) from a 3.3 V GPIO.**

1. IC = 30 mA. MMBT3904 (the SOT-23 version of the 2N3904): VCEO 40 V, IC 200 mA; 2N3904 hFE is at least 60 at 50 mA, so βforced = 10 leaves 6× margin.
2. IB = 3 mA. RB = (3.3 − 0.9)/3 mA = 800 Ω, use 820 Ω (E12): IB = 2.9 mA.
3. VCE(sat) ≤ 0.3 V (2N3904 at 50 mA/5 mA), P ≈ 9 mW, fine against 225 mW (onsemi MMBT3904, FR-5 board).
4. 47 kΩ base-emitter pull-down takes 19 µA.
5. 1N4148W across the coil; the collector sees 12.7 V at turn-off.

At 300 mA the base would need 30 mA, more than a GPIO gives. Use a MOSFET (section 3) or a transistor array (section 11) instead.

### 2.2 Darlington

A Darlington needs well under 1 mA of base current, but its VCE(sat) is about 1 V because the output transistor cannot saturate below the driver's VBE (ULN2003A: 0.9 V typ, 1.1 V max at 100 mA). That costs supply margin and heat; section 11 compares DMOS arrays.

### 2.3 BJT amplifier and source circuits (brief)

Textbook circuits (common practice); analog design detail is in `electronics-fundamentals/references/analog-and-opamps.md`.

| Circuit | Key relation | Use |
|---|---|---|
| Common emitter with emitter resistor RE | gain ≈ −RC/RE; bias set by divider | small-signal gain stage |
| Emitter follower | Vout ≈ Vin − 0.65 V; current gain ≈ hFE | buffer, cheap pass element |
| Current mirror | Iout ≈ Iref; use a matched dual transistor | bias currents, LED strings |
| Two-transistor current limiter | I ≈ 0.6 V/Rsense | LED current source, short-circuit limit |

Example (computed): a 20 mA LED source uses Rsense ≈ 0.6/0.02 = 30 Ω; VBE drifts about −2 mV/°C, so the current falls as it warms (common practice).

## 3. MOSFETs

### 3.1 N-channel and P-channel

- N-channel has lower RDS(on) for its size: the default for low-side switches and for driven high-side switches. P-channel makes a simple high-side switch (gate pulled below source) at about twice the RDS(on) (AO3401A 60 mΩ against AO3400A 32 mΩ at 4.5 V).
- Most SOT-23 MOSFETs use 1 = G, 2 = S, 3 = D (common practice); verify each maker's drawing.

### 3.2 Threshold versus RDS(on) at a given VGS

- VGS(th) is measured at a tiny current (250 µA for AO3400A), where the FET is barely on. Design only with RDS(on) at a stated VGS. AO3400A: 26.5 mΩ at 10 V, 32 mΩ at 4.5 V, 48 mΩ at 2.5 V. IRLZ44N: 22 mΩ at 10 V, 25 mΩ at 5 V, 35 mΩ at 4 V, nothing lower.
- Threshold falls about 7 mV/°C (TI SLUA618), so hot FETs turn on more easily from noise. RDS(on) rises: AO3401A 50 to 75 mΩ max at 125 °C, Nexperia's example 1.55×. Use 1.5× for hot RDS(on).

### 3.3 Gate charge, gate current and the Miller plateau

- Turn-on (TI SLUA618): VGS rises to threshold, drain current rises, VGS then sits on the Miller plateau while VDS falls and all gate current discharges CGD, then rises to the drive voltage.
- Rough switching time t ≈ Qg/Ig, with Ig the current available near the plateau voltage, not at full drive.
- Gate drive power: P = VDRV × Qg × f (TI SLUA618).
- A gate resistor limits driver current and damps ringing between source inductance and Ciss (TI SLUA618); 22–100 Ω suits small FETs on MCU pins (common practice).

**Worked example (computed).** AO3400A (Qg 6 nC) from a 3.3 V GPIO through 100 Ω, about 10–20 mA near the plateau: 0.3–0.6 µs per edge, 1–2 % of a 20 kHz period. IRLZ44N (Qg 48 nC) from the same pin: about 5 µs per edge, 20 % of the period. Switching loss P ≈ ½ × V × I × (tr + tf) × f: at 12 V, 5 A, 20 kHz, 0.6 W with 1 µs of edges and 6 W with 10 µs. Drive large FETs with a gate-driver IC.

### 3.4 Gate pull-down and dv/dt turn-on

- A fast-rising drain couples current through CGD into the gate and can turn the FET on (TI SLUA618). Hot parts are more vulnerable because the threshold falls.
- Hold the gate with a low impedance when off: the driver itself, plus a gate-source resistor for power-up when the driver is not yet active (TI SLUA618). On MCU-driven FETs, fit 10–100 kΩ from gate to source on either type; on a P-FET that ties the gate to its supply rail (common practice). Strapping and boot-glitch behaviour: `embedded-firmware/references/io-patterns.md` 2.

### 3.5 Safe operating area and linear mode

- The SOA chart gives allowed VDS, ID and pulse time from a 25 °C mounting base. Its DC line can be optimistic: uneven die heating causes local thermal runaway (the Spirito effect) at high VDS, low current and pulses of 100 µs or longer (Nexperia AN11158).
- Keep switching FETs out of the linear region (slow soft-start ramps, analogue current limits, dimming by gate voltage). For linear duty (eFuse, hot-swap, active load), choose a part rated for it.

### 3.6 Body diode

- Every power MOSFET has a body diode (AO3400A VSD 0.7 V typ at 1 A), so it blocks in one direction only. A single FET does not isolate a back-fed source, and a load switch can back-feed its input when output capacitance exceeds input capacitance (TPS22918 data sheet). Use back-to-back FETs or an ideal-diode part to block.
- In bridges the body diode freewheels during dead time, and its reverse recovery limits turn-on speed (TI SLUA618).

### 3.7 Low-side and high-side switching

- Low-side N-FET: GPIO-driveable and cheapest, but the load sits at supply voltage when off.
- High-side P-FET with level shift: load stays grounded; higher RDS(on).
- High-side N-FET: lowest loss, needs a bootstrap or charge-pump driver. Integrated load switches cover low voltages (section 4).

**P-FET high-side with NPN level shift (computed).** Switch a 12 V load with AO4407A (−30 V, ±25 V VGS, 17 mΩ at −6 V, 13 mΩ at −10 V):

1. Source to +12 V; R1 = 10 kΩ gate to source. MMBT3904 collector to the gate through R2 = 10 kΩ; base from the GPIO through 4.7 kΩ, 47 kΩ base pull-down.
2. NPN on: VGS = −12 × 10/20 = −6 V, where RDS(on) is specified. On 24 V it becomes −12 V, inside ±25 V; for ±12 V parts such as AO3401A change the ratio or add a Zener.
3. Turn-off through R1 at about 0.6 mA with Qg about 30 nC takes about 50 µs: fine for on/off, too slow for PWM.

Driving AO3401A directly from a 3.3 V pin on a 5 V rail leaves VGS = −1.7 V when the pin is high. |VGS(th)| is at most 1.3 V, so the FET stays at least partly on (computed). Always use the level shift.

### 3.8 Part classes for 3.3 V MCU drive

| Load | Choice | Reason |
|---|---|---|
| up to about 50 mA (LED, opto, buzzer) | BSS138 or a BJT | BSS138 VGS(th) ≤ 1.5 V, but RDS(on) is specified only from 4.5 V (6 Ω); fine at this current |
| 0.1–2 A | AO3400A (48 mΩ at 2.5 V) or Si2302CDS (75 mΩ at 2.5 V, VGS ±8 V) | RDS(on) specified at 2.5 V |
| 2–10 A | logic-level SOIC-8/DFN part specified at 2.5 V, or a gate driver from 5–12 V | heat and Qg |
| above 10 A, or fast PWM of large FETs | gate-driver IC and a 10 V-class FET | Qg tens of nC |
| avoid at 3.3 V | 2N7002 (VGS(th) up to 2.5 V), IRLZ44N (specified only to 4 V) | |

### 3.9 Reverse-polarity FET

A P-FET in the positive line (gate to ground through a resistor, Zener gate clamp above about 15 V) or an N-FET ideal-diode controller replaces the lossy series diode. Methods, losses and trade-offs: `pcb-design/references/protection-and-mains-safety.md` 2.2.

## 4. Load switches and ideal diodes

| Part (TI) | Range | Current | RON | Notable |
|---|---|---|---|---|
| TPS22918 load switch | 1–5.5 V | 2 A | 52 mΩ typ at 3.3–5 V | slew SR(µs/V) = 0.55 × CT(pF) + 30; output discharge; no reverse blocking; SOT-23-6 |
| LM66100 ideal diode | 1.5–5.5 V | 1.5 A | 79 mΩ at 5 V | with CE tied to VOUT, turns off at about 35 mV reverse within 2 µs; Iq 150 nA; SC-70-6 |

- Use a load switch to power-cycle a peripheral with controlled inrush and to cut sleep current.
- Use an ideal diode to OR USB and battery without a Schottky drop. Two LM66100s, each with CE tied to the other's input, pass the higher supply and block reverse current (TI data sheet).
- Above 5.5 V, use discrete FETs or a higher-voltage ideal-diode controller (`pcb-design/references/protection-and-mains-safety.md` 2.2).
- KiCad: `Package_TO_SOT_SMD:SOT-23-6`, `Package_TO_SOT_SMD:SOT-363_SC-70-6`.

## 5. Inductive loads and flyback

At turn-off the inductor forces current to keep flowing: V = L × di/dt. Without a path, a 12 V coil kicks back 1–1.5 kV (TE, in the protection file).

| Clamp | Switch sees | Release | Notes |
|---|---|---|---|
| Diode across the load | V + 0.7 V | slow, τ = L/R | slow release can weld relay contacts |
| Diode + Zener across the load | V + VZ + 0.7 V | fast, di/dt = Vclamp/L | default for relays on inductive or inrush loads |
| Bidirectional TVS across the load | V + VC | fast | also handles reverse transients |
| TVS or Zener drain to source | VC | fast | energy dumped at the switch |

- Diode current at turn-off equals the coil current. A 1N4148W (150 mA) suits small relays; use a 1 A diode for solenoids and contactors (common practice).
- Energy per turn-off is ½LI². Example (computed): 100 mH at 0.5 A gives 12.5 mJ; at 10 operations per second the clamp dissipates 125 mW.
- Example (computed): a 24 V solenoid with an 18 V Zener plus diode puts 24 + 18 + 0.7 ≈ 43 V on the switch. Choose a 60 V FET.
- Relay suppression and diode voltage rules: `pcb-design/references/protection-and-mains-safety.md` 9.3. Motors, relays and solenoids: `electronics-fundamentals/references/motors-and-actuators.md` 1.3, 6, 7.

## 6. Half-bridges and H-bridges

- **Shoot-through.** Both switches of a leg on together short the supply: "Overlapping gate drive signals would be fatal" (TI SLUA618). Insert dead time sized from driver skew and FET turn-off time plus margin, typically hundreds of ns to about 1 µs in discrete stages (common practice). Body diodes or Schottkys carry the load current meanwhile. Integrated drivers set it internally.
- **Bootstrap.** A capacitor charged through a diode while the low side is on supplies the high-side driver (TI SLUA618). It must deliver gate charge, diode recovery charge and quiescent and leakage current through the on-time without falling below the driver's UVLO: start from C ≥ Qtotal/ΔV with several-fold margin (common practice). It needs regular low-side on-time to recharge, so 100 % duty cannot be held. The diode must block the bus voltage and recover fast. A switch node swinging negative can overcharge the capacitor; TI suggests a Schottky and a series gate resistor.
- Below a few amps and 40 V, use an integrated H-bridge driver instead of discrete FETs (common practice): `electronics-fundamentals/references/motors-and-actuators.md`.

## 7. IGBTs

An IGBT adds a p+ collector layer to the MOSFET structure; injected minority carriers lower the on-voltage at high current, at the price of a turn-off tail current that limits switching frequency (Toshiba). Use IGBTs for high voltage and current at low frequency (inverters, large motor drives) and MOSFETs for low and medium voltage and fast switching (Toshiba). Its diode-like offset makes it poor at light load.

## 8. Thyristors, TRIACs and zero-cross opto-triacs

- A triggered TRIAC conducts until the current passes zero, so it cannot turn off mid-cycle. It drops about 1–1.5 V and needs a heatsink above about 1 A (common practice).
- onsemi MOC3061M/62M/63M opto-triacs (600 V VDRM, 4170 VAC isolation):

| Parameter | Value |
|---|---|
| IFT max (LED trigger current) | 15 mA (3061M), 10 mA (3062M), 5 mA (3063M) |
| Recommended IF | between IFT max and 60 mA |
| Zero-cross inhibit voltage | 12 V typ, 20 V max |
| Static dv/dt | 600 V/µs min |
| Output surge | 1 A peak, single cycle |
| LED reverse voltage | 6 V |

- Drive the LED above IFT max to cover ageing (common practice): from 3.3 V at 10 mA, R = (3.3 − VF)/10 mA, about 180 Ω with VF at its 1.5 V maximum (onsemi: 1.3 V typ, 1.5 V max at 30 mA); at typical VF the same resistor passes about 11 mA (computed).
- The opto-triac must not drive the load directly (onsemi). It triggers a power TRIAC through a gate resistor; the data sheet circuit shows 360 Ω resistors and a 39 Ω + 0.01 µF snubber, "often, but not always, necessary".
- Zero-cross parts only fire near the zero crossing, so they cannot phase-dim. Use random-phase opto-triacs for phase control (common practice).
- Everything on the mains side, including creepage, snubbers, MOVs and fusing: `pcb-design/references/protection-and-mains-safety.md` 4–10.

## 9. Optocouplers and solid-state relays

- Optocoupler input design (24 V field inputs to IEC 61131-2), CTR derating to about 40–50 % of the minimum bin, pull-up sizing and isolation layout: `pcb-design/references/protection-and-mains-safety.md` 11. Firmware polarity: `embedded-firmware/references/io-patterns.md` 6.
- Solid-state relays (common practice): TRIAC or SCR outputs switch AC only, because they turn off at a current zero; zero-cross types switch at the crossing, random-turn-on types allow phase control. MOSFET-output (photovoltaic) relays switch AC or DC at low current. AC SSRs leak milliamps through their snubber when off, enough to light small loads (leakage table in `pcb-design/references/protection-and-mains-safety.md` 10.2), and drop 1–1.5 V, so they need heat sinking above a few amps.

## 10. Level shifting

| Method | Direction, signals | Speed | Notes |
|---|---|---|---|
| BSS138 per line (NXP AN10441) | bidirectional open-drain (I2C, 1-Wire) | to 400 kHz | gate to the lower supply, source to the low side, pull-ups on both sides; VDD2 ≥ VDD1 |
| Resistor divider | high to low only | slow (pin capacitance) | 5 V to 3.3 V on slow inputs: 10 kΩ/20 kΩ (common practice) |
| 74AHCT buffer at 5 V | 3.3 V push-pull to 5 V | ns | VIH 2.0 V, VIL 0.8 V; tpd 3.8 ns typ; each input at 3.4 V adds 1.35 mA typ supply current (TI) |
| 74LVC buffer at 3.3 V | 5 V to 3.3 V | ns | inputs accept 5.5 V; ±24 mA outputs at 3 V (TI SN74LVC125A) |

- 5 V inputs with VIH = 0.7 × VDD (3.5 V) do not reliably see 3.3 V highs; buffer with 74AHCT (common practice; check the receiver, for example addressable LEDs). Quad buffers: `Package_SO:SOIC-14_3.9x8.7mm_P1.27mm`. Logic thresholds and translator ICs: `electronics-fundamentals/references/digital-interfaces.md` sections 1 and 14.

## 11. Transistor arrays

| | ULN2003A (TI) | TBD62083A (Toshiba) |
|---|---|---|
| Channels, type | 7, Darlington | 8, DMOS sink |
| Output voltage | 50 V | 50 V |
| Current per channel (abs max) | 500 mA | 500 mA |
| Output on voltage at 100 mA | 0.9 V typ, 1.1 V max | 0.2 V typ, 0.325 V max |
| at 350 mA | 1.2 V typ, 1.6 V max | 0.7 V typ, 1.14 V max |
| Input | 2.7 kΩ series; needs 2.4 V at 200 mA | VIN(ON) 2.5 V min, VIN(OFF) 0.6 V max |
| Clamp diodes | 50 V, to COM | 50 V, to COMMON |
| Packages | SOIC-16, PDIP-16, TSSOP-16 | DIP-18 (PG), SOP18 (FG), SSOP18 (FNG) |

- 7 channels at 100 mA dissipate about 0.63 W in ULN2003A and 0.14 W in TBD62083A (computed). TPL7407L is compared in `pcb-design/references/protection-and-mains-safety.md` 9.4.
- Derate with many channels on: with all 8 on at 85 °C, Toshiba allows 390 mA per channel at 10 % duty but 170 mA at 50 % (DIP-18).
- TBD62083A pinout (Toshiba): inputs I1–I8 on pins 1–8, GND 9, COMMON 10, outputs O8 to O1 on pins 11–18, so each input sits opposite its output. ST describes the ULN2803A the same way (18 pins, inputs opposite outputs), but its GND and COM pin numbers (unverified: ST gives them only in a figure and TI's datasheet did not load) must be compared before substituting.
- Tie COM/COMMON to the coil supply to enable the clamp diodes.
- KiCad: `Package_SO:SOIC-16_3.9x9.9mm_P1.27mm` (ULN2003A D package), `Package_SO:SOIC-18W_7.5x11.6mm_P1.27mm` and `Package_DIP:DIP-18_W7.62mm` (18-pin parts; check the SOP18 body width against the Toshiba drawing).

## 12. Thermal calculation

TJ = TA + P × θJA; PDmax = (TJmax − TA)/θJA. θJA is measured on a JEDEC board; correct it for your copper (`pcb-design/references/power-and-thermal.md` 5).

Data-sheet θJA: 2N7002 (onsemi) 625 °C/W; MMBT3904 (onsemi) 556 °C/W; BSS138 (onsemi, minimum pad) 350 °C/W; Si2302CDS 175 °C/W max; AO3400A and AO3401A 125 °C/W max steady state; AO4407A (SOIC-8) 75 °C/W max; IRLZ44N (TO-220) 62 °C/W free air, 1.4 °C/W junction to case.

**AO3400A from a 3.3 V GPIO, 50 °C ambient (computed).** Use the 2.5 V figure (48 mΩ max) as a conservative value for 3.3 V drive, times 1.5 hot = 72 mΩ.

| Load | P = I² × 72 mΩ | TJ |
|---|---|---|
| 2 A | 0.29 W | 86 °C |
| 3 A | 0.65 W | 131 °C (too close to 150 °C) |
| 5 A | 1.8 W | not possible |

**BSS138 at 200 mA (computed):** 0.04 A² × 6 Ω = 0.24 W, +84 °C at 350 °C/W. It is a signal part, not a load switch.

**IRLZ44N at 10 A from a 10 V gate (computed):** 100 × 22 mΩ × 1.5 = 3.3 W. Free air: +205 °C, impossible. On a heatsink with 1.4 (junction-case) + 0.5 (interface) + 5 (sink) °C/W: +23 °C. Add switching loss (section 3.3).

**Schottky (computed):** SS34 at 2 A and 0.5 V dissipates 1 W, +55 °C on onsemi's 55 °C/W test pad; check leakage at that temperature (section 1.2).

## 13. Jellybean parts

Diodes are in section 1.1, arrays in section 11. LCSC numbers were checked on their product pages (maker part and package matched). Many LCSC parts are second sources with different ratings: read the exact data sheet. BAT54 A/C/S variants change the pin configuration.

| Part | Package | Key ratings | Notes |
|---|---|---|---|
| 2N3904 / MMBT3904 | TO-92 (E-B-C) / SOT-23 (1 B, 2 E, 3 C) | 40 V 200 mA; hFE 100–300 at 10 mA | MMBT3904: JSCJ LCSC C20526 |
| P2N2222A | TO-92 (C-B-E) | 40 V 600 mA; 0.3 V at 150 mA | |
| S8050 | SOT-23 (1 B, 2 E, 3 C) | 25 V 500 mA; hFE 120–400 at 50 mA; 0.6 V at 500 mA | JCET; LCSC C2146 is the J3Y 200–350 bin |
| 2N7002 | SOT-23 | 60 V; 115 mA, 7.5 Ω max (onsemi) or 300 mA, 5 Ω at 10 V (Nexperia); VGS(th) 1–2.5 V | JSCJ LCSC C8545: 115 mA |
| BSS138 | SOT-23 | 50 V 220 mA; 3.5 Ω at 10 V, 6 Ω at 4.5 V; VGS(th) 0.8–1.5 V | onsemi LCSC C52895 |
| AO3400A | SOT-23 | N 30 V 5.7 A; 26.5/32/48 mΩ at 10/4.5/2.5 V; ±12 V; Qg 6 nC | LCSC C20917 |
| AO3401A | SOT-23 | P −30 V −4 A; 50/60/85 mΩ at −10/−4.5/−2.5 V; ±12 V | LCSC C15127 |
| Si2302CDS | SOT-23 | N 20 V 2.6 A; 57/75 mΩ at 4.5/2.5 V; ±8 V | Vishay |
| AO4407A | SOIC-8 | P −30 V −12 A; 13/17 mΩ at −10/−6 V; ±25 V; Qg 30 nC | |
| IRLZ44N | TO-220 | N 55 V 47 A; 22/25/35 mΩ at 10/5/4 V; ±16 V; Qg 48 nC | not for 3.3 V drive |

KiCad footprints (KiCad 10 library, checked in 10.0.6): `Diode_SMD:D_SOD-123`, `Diode_SMD:D_SOD-323`, `Diode_SMD:D_SMA`, `Diode_SMD:D_SMB`, `Diode_SMD:D_SMC`, `Package_TO_SOT_SMD:SOT-23`, `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`, `Package_TO_SOT_THT:TO-92_Inline`, `Package_TO_SOT_THT:TO-220-3_Vertical`, `Package_DIP:DIP-6_W7.62mm` (MOC306xM). Map pins to the maker's drawing, not to the footprint's numbering habit.

## Sources

- onsemi 1N914/1N4148: https://www.onsemi.com/download/data-sheet/pdf/1n914-d.pdf
- Vishay 1N4001–1N4007: https://www.vishay.com/docs/88503/1n4001.pdf
- onsemi 1N5817–1N5819: https://www.onsemi.com/download/data-sheet/pdf/1n5817-d.pdf
- onsemi SS32–SS310: https://www.onsemi.com/download/data-sheet/pdf/ss39-d.pdf
- onsemi BAT54L: https://www.onsemi.com/download/data-sheet/pdf/bat54lt1-d.pdf
- onsemi MMSZ5221B series: https://www.onsemi.com/download/data-sheet/pdf/mmsz5221bt1-d.pdf
- Kingbright APT2012SURCK: https://www.kingbrightusa.com/images/catalog/SPEC/APT2012SURCK.pdf
- Kingbright APT2012ZGCK: https://www.kingbrightusa.com/images/catalog/SPEC/APT2012ZGCK.pdf
- Kingbright APT2012QBC/D: https://www.kingbrightusa.com/images/catalog/SPEC/APT2012QBC-D.pdf
- Kingbright APT2012QWF/D: https://www.kingbrightusa.com/images/catalog/SPEC/APT2012QWF-D.pdf
- onsemi 2N3903/2N3904: https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf
- onsemi MMBT3904L: https://www.onsemi.com/download/data-sheet/pdf/mmbt3904lt1-d.pdf
- onsemi P2N2222A: https://www.onsemi.com/download/data-sheet/pdf/p2n2222a-d.pdf
- JCET S8050 (SOT-23): https://atta.szlcsc.com/upload/public/pdf/source/20170415/1492237762328.pdf
- onsemi NDS7002A/2N7002: https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf
- Nexperia 2N7002: https://assets.nexperia.com/documents/data-sheet/2N7002.pdf
- onsemi BSS138: https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf
- AOS AO3400A: https://www.aosmd.com/res/datasheets/AO3400A.pdf
- AOS AO3401A: https://www.aosmd.com/res/datasheets/AO3401A.pdf
- AOS AO4407A: https://www.aosmd.com/res/datasheets/AO4407A.pdf
- Vishay Si2302CDS: https://www.vishay.com/docs/68645/si2302cds.pdf
- Infineon IRLZ44NPbF: https://www.infineon.com/assets/row/public/documents/24/49/infineon-irlz44npbf-datasheet-en.pdf
- TI SLUA618, Fundamentals of MOSFET and IGBT gate driver circuits: https://www.ti.com/lit/ml/slua618a/slua618a.pdf
- Nexperia AN11158, Understanding power MOSFET data sheet parameters: https://assets.nexperia.com/documents/application-note/AN11158.pdf
- TI TPS22918: https://www.ti.com/lit/ds/symlink/tps22918.pdf
- TI LM66100: https://www.ti.com/lit/ds/symlink/lm66100.pdf
- Toshiba, MOSFET and IGBT differences: https://toshiba.semicon-storage.com/tw/semiconductor/knowledge/faq/mosfet_igbt/igbt-002.html
- onsemi MOC3061M–MOC3163M: https://www.onsemi.com/download/data-sheet/pdf/moc3163m-d.pdf
- NXP AN10441, Level shifting techniques in I2C-bus design: https://www.mouser.com/pdfDocs/AN10441.pdf
- TI SN74AHCT125: https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf
- TI SN74LVC125A: https://www.ti.com/lit/ds/symlink/sn74lvc125a.pdf
- TI ULN2003A: https://www.ti.com/lit/ds/symlink/uln2003a.pdf
- Toshiba TBD62083A series: https://toshiba.semicon-storage.com/info/docget.jsp?did=29893
- ST ULN2801A–ULN2805A: https://www.st.com/resource/en/datasheet/uln2801a.pdf
- LCSC product pages: https://www.lcsc.com/product-detail/C20917.html, https://www.lcsc.com/product-detail/C15127.html, https://www.lcsc.com/product-detail/C8545.html, https://www.lcsc.com/product-detail/C52895.html, https://www.lcsc.com/product-detail/C81598.html, https://www.lcsc.com/product-detail/C8678.html, https://www.lcsc.com/product-detail/C8598.html, https://www.lcsc.com/product-detail/C20526.html, https://www.lcsc.com/product-detail/C2146.html
