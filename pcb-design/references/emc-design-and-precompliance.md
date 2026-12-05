# EMC by design and pre-compliance testing

Use this file to design a board and its cables so they pass radiated and conducted emissions and the immunity tests the first time, to estimate emissions from loop areas, cable currents and edge rates, to set up bench pre-compliance scans, and to read the FCC and CISPR 32 limits. Elsewhere: stackups, return paths, decoupling and stitching basics in `pcb-design/references/stackups-and-routing.md` (sections 3, 5 and 10; this file adds the numbers behind them); TVS, fuse, MOV, Y-capacitor classes and mains spacing in `pcb-design/references/protection-and-mains-safety.md`; switching regulator hot loops and thermal layout in `pcb-design/references/power-and-thermal.md`; ESP32 antenna keep-out in `pcb-design/references/esp32-hardware.md`; bench probing technique in `electronics-fundamentals/references/measurement-and-debug.md` section 5; which directives and standards apply and how to certify in `pcb-design/references/compliance-ce-fcc.md`.

Markers: **(computed)** is calculated from a formula in this file. **(common practice)** is widely used without an authoritative source. **(analysis)** is reasoning from numbers in this file. **(unverified: reason)** could not be checked against a primary source, for the reason given. Limits from FCC rules were read on eCFR in October 2026; CISPR 32 is paywalled, so its limits come from official and test-lab reproductions, named per table.

## Quick rules

1. Treat every cable as the main antenna. 8 µA of common-mode current on a 1 m cable at 30 MHz reaches the FCC Class B limit at 3 m (computed, section 1.3). Filter or shield every cable where it leaves the board.
2. Keep every signal over an unbroken reference plane, including at connectors and layer changes. A return path detour turns a 10 mm² loop into a 500 mm² loop: 34 dB more radiation (computed, section 1.2).
3. Put all connectors on one edge or one corner so cable-to-cable voltage across the board is small (LearnEMC).
4. Use the slowest edge each signal tolerates. Above 1/(π·tr) the clock spectrum falls at 40 dB/decade; a 2 ns edge instead of 0.5 ns lowers a 25 MHz clock's 475 MHz harmonic by about 9.5 dB (computed, section 4).
5. Stitch ground pours and plane edges with vias at λ/20 of the highest frequency you must control: about 7 mm for 1 GHz and 3 mm for 2.45 GHz in FR-4 (computed, section 3.3).
6. Do not rely on the 20H rule. The one controlled measurement found slightly higher radiation with it (Hubing and Shim, 2001).
7. Make the switching regulator hot loop the smallest loop on the board, on one layer, with the input capacitor at the pins. Size the input filter and damp it (section 7).
8. Choose ferrite beads from their impedance curve at your DC current, not from the 100 MHz headline value: a 100 Ω bead can drop to 10 Ω at half its rated current (ADI).
9. Damp every LC filter. An undamped bead plus ceramic capacitor peaks 10–15 dB, often near a switcher's frequency (ADI).
10. Size Y capacitors from leakage: I = 2π·f·C·V gives 0.34 mA for 4.7 nF at 230 V, 50 Hz (computed). The product safety standard sets the limit.
11. Put ESD and surge parts at the connector, with the shortest path from the protection part to the ground or chassis the current must reach.
12. Design for ESD of 4 kV contact and 8 kV air as the residential minimum (EN 55035); industrial products usually need 6 kV contact (`protection-and-mains-safety.md` section 3).
13. Pre-scan with a peak detector at the CISPR bandwidth for the band (9 kHz from 150 kHz to 30 MHz, 120 kHz from 30 MHz to 1 GHz, 1 MHz above). Measure quasi-peak or average only on the frequencies that come close.
14. Measure the common-mode current on every cable with a current probe before going to a lab; it predicts radiated emissions within a few dB below the cable's half-wave frequency (section 10.4).
15. CISPR 32 Class B is not stricter than FCC Class B everywhere: FCC is 1 dB stricter from 230 to 960 MHz at 3 m (section 11.3). Check both when you sell in both markets.
16. Book the test lab with a test plan: modes, exercise software, cables, highest internal frequency and pass criteria (section 10.5).

## 1. What radiates: loops, cables and slots

A board radiates through three structures: small current loops (differential-mode radiation), conductors driven by a common-mode voltage (cables, long ground tails, heatsinks), and apertures (slots in enclosures and in planes). The first two can be estimated with closed-form formulas. Use them to decide where to spend effort, not to predict a test result to the decibel.

### 1.1 Formulas

Differential-mode radiation from a small loop (loop circumference much less than the wavelength), maximum far-field value in free space (Paul, *Introduction to Electromagnetic Compatibility*; the same constant is used in Clemson CVEL-13-052):

```text
E_DM = 1.316e-14 · f² · I · A / r        [V/m]
f  frequency in Hz          I  loop current in A (rms or peak, matching your limit)
A  loop area in m²          r  distance in m (far field)
```

Over a reflecting ground plane, as on a test site, the measured field can be up to twice this (+6 dB), so the constant becomes 2 × 1.316e-14 = 2.63e-14 (computed). This doubled form is the one usually credited to Ott's *Electromagnetic Compatibility Engineering* (unverified: the book is not openly available).

Common-mode radiation from a short cable carrying a common-mode current (Ott; Paul; restated with variables in the EMC FastPass paper cited below):

```text
E_CM = 1.257e-6 · f · I_CM · L / r       [V/m]
I_CM  total common-mode current on the cable in A (what a current probe clamped round the whole cable reads)
L     cable length in m (use L ≤ λ/2; see below)
```

The constant is µ0 = 4π × 10⁻⁷. It is the far field of a short monopole of length L over a ground plane carrying I_CM, or equivalently of a free-space two-wire cable with I_CM/2 in each wire (Paul writes it with the per-wire current) (analysis). Both formulas assume uniform current, so they over-predict once the cable is longer than about half a wavelength. Use the plateau method: above the frequency where L = λ/2, hold L at λ/2 (EMC FastPass, "Method #3").

Check of the constants (computed): a Hertzian dipole gives E = η0·I·L/(2λr) = 6.28e-7·f·I·L/r in free space; doubling for the image or the ground reflection gives 1.257e-6. A small loop gives E = η0·π·I·A/(λ²·r) = 1.316e-14·f²·I·A/r.

### 1.2 Worked example: one loop, with and without a plane

A 125 MHz harmonic of 1 mA flows from a driver to a receiver 5 cm away (computed, r = 3 m, free space):

| Return path | Loop area | E at 3 m | With +6 dB ground reflection |
|---|---|---|---|
| Plane 0.2 mm under the trace | 5 cm × 0.2 mm = 10 mm² | 0.69 µV/m (−3.3 dBµV/m) | 2.7 dBµV/m |
| Return trace 1 cm away (2-layer board without a plane) | 5 cm × 1 cm = 500 mm² | 34 µV/m (30.7 dBµV/m) | 36.7 dBµV/m |

The CISPR 32 Class B limit at 3 m is 40 dBµV/m below 230 MHz. One loop over a plane is 37 dB under it; the same loop without a plane is 3 dB under it, and a board has many such loops.

### 1.3 Worked example: a cable

The same 125 MHz harmonic as 1 µA of common-mode current on a 1 m cable gives 52 µV/m (34.4 dBµV/m) at 3 m (computed). One microamp on a cable radiates as much as one milliamp in a 5 cm² loop. That is why cables, not traces, fail most radiated tests (analysis).

Current that reaches the limit on a 1 m cable at 3 m, L capped at λ/2 above 150 MHz (computed with the formula in 1.1):

| Frequency | L used | CISPR 32 Class B limit, 3 m | I_CM at that limit | FCC Class B limit, 3 m | I_CM at that limit |
|---|---|---|---|---|---|
| 30 MHz | 1.0 m | 40.0 dBµV/m | 8.0 µA (18.0 dBµA) | 40.0 dBµV/m | 8.0 µA |
| 50 MHz | 1.0 m | 40.0 | 4.8 µA (13.6 dBµA) | 40.0 | 4.8 µA |
| 100 MHz | 1.0 m | 40.0 | 2.4 µA (7.6 dBµA) | 43.5 | 3.6 µA (11.1 dBµA) |
| 200 MHz | 0.75 m | 40.0 | 1.6 µA (4.0 dBµA) | 43.5 | 2.4 µA (7.5 dBµA) |
| 300 MHz | 0.5 m | 47.0 | 3.6 µA (11.0 dBµA) | 46.0 | 3.2 µA (10.0 dBµA) |
| 1000 MHz | 0.15 m | 47.0 | 3.6 µA (11.0 dBµA) | 54.0 | 8.0 µA (18.0 dBµA) |

The 8 µA at 30 MHz agrees with Adamczyk's statement in In Compliance (August 2020) that 8 µA of common-mode current exceeds the FCC Class B limit at 3 m for a 1 m cable, and with Com-Power's "5 to 8 µA" rule of thumb. Plan for a few microamps per cable as the budget, with 6 dB of margin (common practice).

### 1.4 What creates common-mode current

- A voltage difference between the points where two cables attach. Return current from a noisy circuit crossing the ground between two connectors makes that voltage (LearnEMC; analysis). Fix: connectors on one edge, noisy circuits away from the connector area, and a solid plane between connectors.
- A signal trace or its return near the board edge or running past a connector couples to the cable (TI SZZA009; `stackups-and-routing.md` section 3).
- Imbalance in a differential pair (skew, unequal loading) converts differential to common mode (common practice).
- A heatsink or metal bracket tied to a noisy node, or floating, acts as a short monopole (common practice).

## 2. Current loops and return paths

The rules are in `stackups-and-routing.md` section 3 (no route over plane gaps, a ground via within 5 mm of each layer change, one unsplit ground). The numbers behind them:

- Loop radiation scales with area (×10 area = +20 dB) and with frequency squared (+40 dB/decade); cable radiation only with frequency (+20 dB/decade) (computed from 1.1).
- High-frequency return current flows directly under the trace. A gap in the plane forces it round the gap, and the loop area becomes the detour area (TI SPRAAR7). If a crossing is unavoidable, put a stitching capacitor of 1 µF or less across the gap at the crossing (TI SPRAAR7).
- At a connector, give each fast signal an adjacent ground pin; one ground pin for many signals makes them share one large loop (common practice).

## 3. Board edges, plane pairs and stitching

### 3.1 Edge radiation and the 20H rule

The 20H rule says to pull the power plane back from the ground plane edge by 20 times the plane spacing to reduce edge radiation. The evidence for it is weak:

- Hubing and Shim (2001) built boards with and without the rule and compared them with numerical models. Near fields were more contained, but "the radiation from a board implementing the 20-H rule is actually slightly higher".
- LearnEMC (Hubing) summarises four studies, including one written to support the rule, and finds that pulling back the power plane does not reduce peak emissions from a plane pair. It calls the rule more likely to cause problems than prevent them.
- No primary source in this review shows a general benefit. Default: do not pull planes back for the 20H rule. Keep the plane pair closely spaced, decouple it, and stitch the edge where outer ground pours exist (`stackups-and-routing.md` sections 2 and 10).

### 3.2 Plane cavity resonance

Two planes form a cavity that resonates where the board dimension is a multiple of half a wavelength in the dielectric:

```text
f_mn = c / (2·√εr) · √((m/a)² + (n/b)²)
```

A 100 × 80 mm board in FR-4 (εr 4.4) resonates at 715 MHz (1,0), 893 MHz (0,1), 1144 MHz (1,1) and 1429 MHz (2,0) (computed). A clock harmonic on one of these frequencies is amplified. Decoupling capacitors and ground vias spread over the board, and a closer plane spacing, damp the cavity (analysis). On SIG / GND / GND / SIG builds stitch the two ground planes together with vias over the whole board.

### 3.3 Stitching via spacing (λ/20)

Use λ/20 at the highest frequency you must control as the default spacing between stitching vias along plane and pour edges, around RF sections and in via fences (Altium documentation gives λ/10 as the maximum and λ/20 as preferred; `stackups-and-routing.md` section 3).

```text
λ = c / (f · √εr)        spacing ≤ λ / 20
```

Worked example (computed):

| Frequency | εr 4.4 (fields inside FR-4, between planes) | εr 3.0 (outer pour, part of the field in air) |
|---|---|---|
| 1 GHz | λ = 143 mm, λ/20 = 7.1 mm | λ = 173 mm, λ/20 = 8.7 mm |
| 2.45 GHz (Wi-Fi, BLE) | λ = 58.3 mm, λ/20 = 2.9 mm | λ = 70.6 mm, λ/20 = 3.5 mm |
| 5.5 GHz (Wi-Fi 5 GHz) | λ = 26.0 mm, λ/20 = 1.3 mm | λ = 31.5 mm, λ/20 = 1.6 mm |

How to pick the frequency:
- The highest radio band on the board, if any (2.45 GHz for an ESP32-S3 board, so about 3 mm around the module and the RF feed).
- Otherwise the second corner of your fastest edge, 1/(π·tr) (section 4): 159 MHz for a 2 ns edge, 637 MHz for 0.5 ns. Spacing at 1 GHz (7 mm) covers most MCU boards without a radio.
- Never let a ground pour finger longer than λ/4 stick out without a via at its end; an unstitched patch is a resonant antenna (common practice).

KiCad: use a zone with "Remove islands", then add stitching vias with the via stitching or array tool and check spacing visually.

## 4. Clocks, edge rates and harmonics

### 4.1 The trapezoid spectrum bound

A periodic trapezoid of amplitude A, period T, pulse width τ (at 50% amplitude) and equal rise and fall time tr has harmonic amplitudes bounded by an envelope with two corners (Paul; University of Illinois ECE 498 notes; In Compliance, "Spectra of Digital Clock Signals"):

```text
Level below f1:        2·A·τ / T
f1 = 1 / (π·τ)         envelope falls 20 dB/decade above f1
f2 = 1 / (π·tr)        envelope falls 40 dB/decade above f2
```

With a 50% duty cycle the even harmonics vanish, but the envelope still bounds the odd ones.

### 4.2 Worked example

A 25 MHz, 3.3 V, 50% duty clock (T = 40 ns, τ = 20 ns) (computed):

| Item | tr = 2 ns | tr = 0.5 ns |
|---|---|---|
| Low-frequency level, 2Aτ/T = 3.3 V | 130.4 dBµV | 130.4 dBµV |
| f1 = 1/(πτ) | 15.9 MHz | 15.9 MHz |
| f2 = 1/(π·tr) | 159 MHz | 637 MHz |
| Envelope at 125 MHz (5th harmonic) | 112.5 dBµV | 112.5 dBµV |
| Envelope at 475 MHz (19th) | 91.4 dBµV | 100.9 dBµV |
| Envelope at 975 MHz (39th) | 78.9 dBµV | 90.9 dBµV |

The faster edge adds about 9.5 dB at 475 MHz and 12 dB near 1 GHz and changes nothing at 125 MHz. Edge rate decides the upper part of the spectrum, frequency and duty cycle the lower part.

### 4.3 What to do

- Set MCU GPIO drive strength or slew rate to the lowest that meets timing (common practice; the MCU reference manual names the register).
- Put a 22–33 Ω series resistor at the driver of every clock and fast parallel bus that leaves the chip's immediate area (`stackups-and-routing.md` section 6). With the trace and load capacitance it slows the edge and damps ringing.
- Route clocks short, on an inner layer next to ground where the stackup allows, away from board edges and connectors.
- Use spread-spectrum clocking where a part offers it; it spreads a harmonic over a band and lowers the quasi-peak and average readings (common practice; check the part's datasheet for the modulation it allows with USB or Ethernet).
- Turn off clock outputs that nothing uses (MCO pins, unused SPI clocks running in idle).

## 5. Cables and connectors

(common practice throughout this section)
- Filter or shield every cable where it leaves the board, referenced to the ground the shield or enclosure connects to. A filter a few centimetres inside the board lets the trace between filter and connector pick up noise again.
- Terminate cable shields 360° to the connector shell, and the shell to chassis or I/O ground at the entry. A pigtail loses most of the shield's effect at hundreds of MHz.
- Run each signal with its return in the same cable, twisted where possible; a cable whose return runs elsewhere is a loop antenna.
- Unshielded sensor or relay cables: series resistor or ferrite plus a capacitor to ground at the connector on every line, and slow edges at the driver.
- Differential links (USB, Ethernet, CAN): keep the pair balanced; add a common-mode choke only where the measured cable current needs it.
- Measure each cable's common-mode current (section 10.4) and fix the worst cable first.

## 6. Filter parts

### 6.1 Ferrite beads

From ADI's "Ferrite Beads Demystified" (Analog Dialogue 50-02, 2016):
- A bead is inductive at low frequency, resistive above its crossover frequency (where X = R), and capacitive at the top. The resistive region is where it absorbs noise. Example: MPZ1608S101A crosses over at 40.3 MHz.
- DC current saturates the core. MPZ1608S101A falls from 100 Ω to 10 Ω at 100 MHz at 50% of rated current; a Würth 742 792 510 falls from 70 Ω to 15 Ω. Read the impedance-versus-DC-bias curve, and operate near 20% of the rated current when filtering matters.
- A bead and a ceramic decoupling capacitor form an LC resonance, typically 0.1–10 MHz, below the bead's crossover. Undamped, it peaks 10–15 dB. ADI's example peaks about 10 dB at 2.5 MHz, next to the 2.4 MHz switching frequency of the converter it filters.
- Damping: a large capacitor with a series resistor in parallel with the small one (ADI's example: 1 µF + 2 Ω, 5 dB lower peak, high-frequency bypassing kept); or a resistor across the bead (lowers the crossover and the high-frequency attenuation); or a series resistor in the capacitor path (weakens bypassing).

Rules:
- Put the bead in the supply line only, never in the ground return (TI SZZA009, `stackups-and-routing.md` section 5).
- Never split a ground plane and rejoin it with a bead (Altium, `stackups-and-routing.md` section 2).
- Check the resonance with the actual capacitor values in a SPICE model before relying on a bead filter for an ADC or RF supply (common practice; ngspice is available in the workspace).

### 6.2 Common-mode chokes

- Pick a choke from its common-mode impedance curve at the failing frequencies; check that its differential-mode (leakage) impedance does not distort the signal, and for mains filters check rated current, temperature rise and saturation (common practice).
- On data lines use chokes specified for that interface (USB, CAN, Ethernet) (common practice).

### 6.3 π filters and LC input filters

- Power entry: series ferrite bead or inductor on the supply, 0.01–0.1 µF on the board side, about 1000 pF on the cable side (TI SZZA009, `stackups-and-routing.md` section 5).
- Put the filter corner at least a decade below the noise frequency you need to attenuate, and damp it (section 7.3).
- Cable I/O lines: about 470 pF to the I/O ground, with a series resistor or bead (TI SZZA009). Check that the capacitance does not slow a signal beyond its timing budget.

### 6.4 Y capacitors

A Y capacitor from the secondary ground to the primary (or to protective earth) returns common-mode current locally and is the main common-mode fix in mains supplies. Its cost is leakage current through a person or the protective conductor:

```text
I_leak = 2π · f · C · V
```

| Total Y capacitance | 230 V, 50 Hz | 253 V (230 V + 10%), 50 Hz | 264 V, 60 Hz |
|---|---|---|---|
| 1.0 nF | 0.072 mA | 0.079 mA | 0.100 mA |
| 2.2 nF | 0.16 mA | 0.18 mA | 0.22 mA |
| 4.7 nF | 0.34 mA | 0.37 mA | 0.47 mA |
| 10 nF | 0.72 mA | 0.80 mA | 1.0 mA |

(computed)

- The touch-current and protective-conductor-current limits come from the product safety standard (IEC 62368-1, IEC 60335-1 or the product's own); look them up there before choosing the value. Class II (double-insulated) products have the tightest limits (common practice; values not reproduced here because they could not be checked against the standards' text).
- Use the class that matches the insulation it bridges: Y1 across reinforced, Y2 across basic, never X2 across a barrier (`protection-and-mains-safety.md` section 8.3).
- Add up every Y capacitor and the EMI filter's line-to-earth capacitors when computing leakage, and check the installation's RCD budget (`protection-and-mains-safety.md` section 8.4).

## 7. Switching regulator layout for EMI

Section 4 of `stackups-and-routing.md` and `power-and-thermal.md` give the layout order. For EMI specifically:

### 7.1 The hot loop

- The input capacitor, switch and rectifier (or the two switches) form the loop that carries the full switched current with nanosecond edges. Make it the smallest loop on the board: small ceramic at the pins on the same layer, no vias in the loop (TI SLYT614; LM61495 datasheet).
- On a 4-layer board put a solid ground plane directly under the hot loop; the image current shrinks the effective loop (analysis based on 1.2).
- Keep the switch-node copper only as large as current and heat need. It is the E-field source; a larger area is a larger antenna and couples to nearby traces (TI; common practice).

### 7.2 Edge control

- Converters with a separate boot pin can take a small resistor in series with the boot capacitor to slow the switch-node rise time; this trades efficiency for EMI (common practice; check that the datasheet allows it).
- An RC snubber from switch node to ground damps the ringing after each edge. Start with a capacitor about three times the switch output capacitance and a resistor equal to the ring's characteristic impedance, then tune on the bench (common practice).
- Use a shielded inductor and orient the start of the winding (the dot) to the switch node so the outer turns sit at the quiet end (common practice; check the inductor datasheet for the marking).
- Use the converter's spread-spectrum mode if it has one.

### 7.3 Input filter for conducted emissions (TI AN-2162)

From TI's application report AN-2162 (SNVA489C):
1. Estimate the required attenuation: |Att| (dB) = 20·log(Vripple,p-p / 1 µV) − limit (dBµV). The report's example needs 40 dB.
2. Choose the filter inductor, typically 1–10 µH at low and medium power.
3. Choose the filter capacitor so the filter resonance is at least a decade below the switching frequency (the report's examples sit near 73 kHz for 800 kHz and 25 kHz for 370 kHz).
4. Damp it: an electrolytic of at least 4 × the converter's input capacitance in parallel, with ESR about √(Lf / Cin), rated at least 25% above the maximum source voltage. Without damping the filter's output impedance peaks and can destabilise the converter.

Measure conducted emissions with a LISN (section 10.3) before and after.

## 8. Shielding

- Solder a board-level shield can on a continuous ground ring stitched to the plane at λ/20 (section 3.3) (common practice).
- A slot of length L shields roughly SE ≈ 20·log(λ / (2L)) for L < λ/2 (approximation, common practice): a 30 mm slot gives about 14 dB at 1 GHz and nothing near 5 GHz, where it is half a wavelength (computed). Many small holes leak less than one long slot; seams need continuous contact.
- An unfiltered cable through a shield carries the noise out; filter or shield-terminate it at the wall. A metal enclosure also blocks an on-board antenna (`peripherals/references/communication-modules.md` section 15).

## 9. Immunity: ESD, EFT, surge and RF

### 9.1 Test levels

IEC 61000-4-2 (ESD) levels (TI SSZT871; AMETEK CTS waveform table):

| Level | Contact | Air | First peak current (contact) | Current at 30 ns | Current at 60 ns |
|---|---|---|---|---|---|
| 1 | 2 kV | 2 kV | 7.5 A | 4 A | 2 A |
| 2 | 4 kV | 4 kV | 15 A | 8 A | 4 A |
| 3 | 6 kV | 8 kV | 22.5 A | 12 A | 6 A |
| 4 | 8 kV | 15 kV | 30 A | 16 A | 8 A |

The rise time is 0.8 ns ±25% (AMETEK); the generator network is typically 150 pF and 330 Ω (Wikipedia summary of the standard). IEC 61000-4-2 Edition 3.0 was published on 7 March 2025 (IEC webstore); its listed changes concern calibration, test setups and annexes, not the levels. Product standards may still call up the 2008 edition; use the edition the test plan names.

IEC 61000-4-4 (EFT/burst) levels (AMETEK CTS; GigaDevice AN128):

| Level | Power ports | Signal and control ports |
|---|---|---|
| 1 | 0.5 kV | 0.25 kV |
| 2 | 1 kV | 0.5 kV |
| 3 | 2 kV | 1 kV |
| 4 | 4 kV | 2 kV |

Pulses of 5 ns rise and 50 ns width, in bursts of 75 pulses (15 ms at 5 kHz or 0.75 ms at 100 kHz) every 300 ms, for 1 minute (GigaDevice AN128).

IEC 61000-4-5 (surge): 1.2/50 µs open-circuit voltage and 8/20 µs short-circuit current from a generator with 2 Ω effective source impedance; 42 Ω total (2 Ω + 40 Ω coupling network) on signal lines; 10/700 µs generator for symmetrical telecom lines (TI SBAA548A). Levels (AMETEK CTS):

| Level | Line to line | Line to ground |
|---|---|---|
| 1 | — | 0.5 kV |
| 2 | 0.5 kV | 1 kV |
| 3 | 1 kV | 2 kV |
| 4 | 2 kV | 4 kV |

### 9.2 What a multimedia or IoT product is tested to (EN 55035)

EN 55035:2017 with A11:2020 (CISPR 35:2016 with European changes) sets these levels, per IB-Lenhardt (test lab, page reviewed September 2026) and Intertek:

| Test | Level |
|---|---|
| ESD | ±4 kV contact, ±8 kV air |
| Radiated RF | 3 V/m, 80 MHz–1 GHz, plus spot frequencies 1.8, 2.6, 3.5 and 5 GHz |
| EFT | ±1 kV AC mains; ±0.5 kV DC power, signal and wired network ports |
| Surge, AC mains | ±1 kV line to line, ±2 kV line to earth |
| Conducted RF | 3 V from 150 kHz to 10 MHz, falling to 1 V at 30 MHz, 1 V to 80 MHz |
| Dips and interruptions | 0% for 0.5 period, 70% for 25 periods (50 Hz), 0% for 250 periods |

Industrial products use IEC 61000-6-2 levels instead (typically 6 kV contact / 8 kV air, 2 kV EFT on power; `protection-and-mains-safety.md` section 3). Radio products use EN 301 489-x, which calls up the same basic tests (`compliance-ce-fcc.md` section 5).

Performance criteria (EN 55035 and the generic standards, common wording): A, normal operation during and after the test; B, temporary degradation that recovers by itself; C, loss of function that needs an operator or a reset. Each test names the criterion; ESD and EFT usually require B. Decide with the user, before testing, what "normal operation" means for each function and how the lab will observe it.

### 9.3 Design for immunity

(common practice unless a source is named)
- Put the TVS or ESD array at the connector, before any series resistor or filter, with the shortest, widest path to the ground the current returns through (`protection-and-mains-safety.md` section 3). Route ESD from a connector shell or exposed metal to chassis or I/O ground, not through the logic ground under the MCU.
- In plastic enclosures keep circuitry away from seams and holes an ESD tip can reach; an 8 kV air discharge jumps several millimetres.
- Keep reset, enable and boot lines short, with their RC at the MCU and away from connectors and edges; a long reset trace is a frequent cause of criterion C failures.
- Debounce and validate every input that can change an output (`embedded-firmware/references/io-patterns.md`); enable the hardware watchdog and brown-out detection, re-initialise displays and peripherals that can latch up, and return outputs to safe states after any reset (`embedded-firmware/references/architecture.md`).
- Radiated RF immunity follows the emission rules in reverse: small loops, filtered cables, solid planes, and an RC low-pass at sensitive analog inputs.

## 10. Pre-compliance testing

Bench measurements find problems and compare fixes; they do not replace an accredited test. Keep the setup identical between runs and compare before and after (`electronics-fundamentals/references/measurement-and-debug.md` section 5).

### 10.1 Near-field probes

- H-field loop probes find current loops (hot loops, clock traces, cable entries); E-field probes find high-dv/dt nodes (switch nodes, heatsinks).
- Scan with the product in its noisiest mode: radio transmitting, motors and relays switching, display at full brightness, every cable attached.
- Near-field levels do not convert to a far-field result. Use them to find which frequency comes from which part, then confirm with a cable current probe (section 10.4) or a radiated scan.

### 10.2 Spectrum analyser settings

CISPR 16-1-1 bandwidths and quasi-peak detector time constants (In Compliance, "EMI Measurement Receiver Requirements"):

| Band | Frequency | 6 dB resolution bandwidth | QP charge / discharge |
|---|---|---|---|
| A | 9–150 kHz | 200 Hz | 45 ms / 500 ms |
| B | 150 kHz–30 MHz | 9 kHz | 1 ms / 160 ms |
| C, D | 30 MHz–1 GHz | 120 kHz | 1 ms / 550 ms |
| E | 1–18 GHz | 1 MHz (FCC 15.35(b) minimum) | average and peak, no QP |

Procedure (common practice unless noted):
1. Sweep with the peak detector and max-hold at the band's resolution bandwidth. Peak reads at or above quasi-peak, which reads at or above average, so a peak reading under the QP and AV limits passes both.
2. List every peak within 6–10 dB of the limit. Measure those frequencies with the QP (and, for conducted, AV) detector with a dwell long enough for the detector to settle.
3. Above 1 GHz, FCC limits are average with a peak limit 20 dB higher (47 CFR 15.35(b)); CISPR 32 gives both an average and a peak limit.
4. Check the noise floor: with the antenna or probe connected and the product off, the floor must sit at least 6 dB under the limit after corrections, or the scan proves nothing.
5. Convert readings: E (dBµV/m) = V (dBµV) + antenna factor (dB/m) + cable loss (dB) − preamplifier gain (dB).
6. A bench scan at 1 m is not a 3 m result. Inverse-distance scaling (−9.5 dB from 1 m to 3 m) holds only in the far field, roughly above 50 MHz at 1 m, and ignores the ground reflection of a test site (analysis).

### 10.3 Conducted emissions with a LISN

- Conducted emissions are measured from 150 kHz to 30 MHz on the mains port through a 50 µH / 50 Ω LISN (47 CFR 15.107; CISPR 16-1-2 calls it an artificial mains network).
- Measure each line (L and N, or + and −) and keep the higher result (TI AN-2162).
- For a DC product with an AC adapter, the CISPR 32 and FCC mains limits apply on the adapter's AC side, so test with the adapter the product ships with (common practice; confirm with the lab, since the DC power port limits are being revised in the CISPR 32 Edition 3 draft per Mean Well's summary).
- For bench work on DC supplies, a DC LISN and a battery source give repeatable results; disconnect the analyser when switching lines, because the LISN's blocking capacitors pass the switching transient (TI AN-2162).
- Lay the power cable flat and in the same position every time; coiling it changes the result (TI AN-2162).

### 10.4 Current probe on cables: estimating the field

A clamp-on RF current probe converts cable current to a voltage through its transfer impedance Zt:

```text
I (dBµA) = V (dBµV) − Zt (dBΩ)          (Com-Power, "Using the Current Probe")
E (V/m)  ≈ 1.257e-6 · f · I · L / r      (section 1.1, L capped at λ/2)
```

Worked example (computed): a probe with Zt = 17 dBΩ reads 23 dBµV at 100 MHz on a 1 m USB cable. I = 23 − 17 = 6 dBµA = 2.0 µA. E = 1.257e-6 × 1e8 × 2.0e-6 × 1 / 3 = 84 µV/m = 38.5 dBµV/m at 3 m. That is 1.5 dB under the CISPR 32 Class B limit (40 dBµV/m) and 5 dB under FCC Class B (43.5 dBµV/m): too close, fix it before the lab.

- Clamp the probe around the whole cable to read common-mode current; slide it along the cable and use the highest reading, because standing waves move the maximum (EMC FastPass paper).
- The estimate is within about ±15 dB of a radiated measurement in the EMC FastPass comparison, better below the cable's half-wave frequency. Use it to rank cables and fixes, not as a pass/fail result.

### 10.5 Preparing for the test house

Prepare and send with the booking (common practice):
- A test plan: standards and classes, block diagram, every clock and oscillator frequency (the highest sets the upper measurement frequency, 47 CFR 15.33), ports with cable types and lengths, power supply, operating modes and the worst case, and pass criteria for each immunity test.
- Firmware with test modes: continuous transmission on low, middle and high channels (the module vendor's RF test tool), a mode that exercises every output, and a status the lab can watch during immunity tests (LED pattern, display counter, log over an isolated link).
- Two or three samples, spare cables, the production enclosure, the real power adapter, and support equipment with its own EMC documents.
- Your pre-scan results, and rework parts (clip-on and SMD ferrites, capacitors, copper tape) to try fixes during the booking.

## 11. Limits

### 11.1 FCC Part 15 Subpart B (47 CFR, read on eCFR, October 2026)

Radiated, §15.109(a), all unintentional radiators except Class A digital devices (Class B), at 3 m:

| Frequency | µV/m | dBµV/m (computed) |
|---|---|---|
| 30–88 MHz | 100 | 40.0 |
| 88–216 MHz | 150 | 43.5 |
| 216–960 MHz | 200 | 46.0 |
| Above 960 MHz | 500 | 54.0 |

Radiated, §15.109(b), Class A digital devices, at 10 m:

| Frequency | µV/m | dBµV/m (computed) |
|---|---|---|
| 30–88 MHz | 90 | 39.1 |
| 88–216 MHz | 150 | 43.5 |
| 216–960 MHz | 210 | 46.4 |
| Above 960 MHz | 300 | 49.5 |

- The tighter limit applies at a band edge (§15.109(c)).
- At or below 1000 MHz the limits assume a CISPR quasi-peak detector; a peak detector with the same bandwidth may be used instead (§15.35(a)). Above 1000 MHz the limits are average, measured with at least 1 MHz resolution bandwidth, and the peak limit is 20 dB above the average limit (§15.35(b)).
- Upper measurement frequency (§15.33(b)(1)): highest frequency generated or used below 1.705 MHz → 30 MHz; 1.705–108 MHz → 1 GHz; 108–500 MHz → 2 GHz; 500–1000 MHz → 5 GHz; above 1 GHz → 5th harmonic or 40 GHz, whichever is lower. A board whose highest clock is a 240 MHz MCU core is measured to 2 GHz (computed from the table). A radio on the board changes what counts as the highest frequency; agree the range with the lab.
- §15.109(g) allows digital devices to show compliance with the CISPR 22 (Third Edition) limits instead, with the FCC test procedure; above 1 GHz the FCC limits still apply.

Conducted, §15.107, 150 kHz–30 MHz, 50 µH / 50 Ω LISN:

| Frequency | Class B QP | Class B AV | Class A QP | Class A AV |
|---|---|---|---|---|
| 0.15–0.5 MHz | 66 → 56 dBµV | 56 → 46 dBµV | 79 dBµV | 66 dBµV |
| 0.5–5 MHz | 56 dBµV | 46 dBµV | 73 dBµV | 60 dBµV |
| 5–30 MHz | 60 dBµV | 50 dBµV | 73 dBµV | 60 dBµV |

The Class B limit falls linearly with the logarithm of frequency from 0.15 to 0.5 MHz.

### 11.2 CISPR 32 / EN 55032 (Edition 2.0, 2015, with Amendment 1)

Source quality: the standard is paywalled. Values below come from the Japanese Ministry of Internal Affairs and Communications' draft translation of CISPR 32 Edition 2 (soumu.go.jp, 2015, reproduces Tables A.2–A.5, A.9 and A.10) and agree with IB-Lenhardt's EN 55032 page (test lab, updated September 2026) and Mean Well's CISPR 32 summary. The EU harmonised version is EN 55032:2015 with A11:2020 (EUR-Lex consolidated Decision 2019/1326). CISPR 32 Edition 2.0 shows a stability date of 2026 on the IEC webstore and an Edition 3 is in drafting (Mean Well): check the edition the lab will apply.

Radiated, 30 MHz–1 GHz, quasi-peak, 120 kHz bandwidth, open-area test site or semi-anechoic chamber:

| Frequency | Class B, 10 m | Class B, 3 m | Class A, 10 m | Class A, 3 m |
|---|---|---|---|---|
| 30–230 MHz | 30 dBµV/m | 40 dBµV/m | 40 dBµV/m | 50 dBµV/m |
| 230–1000 MHz | 37 dBµV/m | 47 dBµV/m | 47 dBµV/m | 57 dBµV/m |

- The 3 m limits are the 10 m limits plus 10 dB (the exact inverse-distance factor would be 10.46 dB, computed).
- Fully anechoic room limits differ (Class B at 3 m: 42 falling to 35 dBµV/m over 30–230 MHz, 42 dBµV/m over 230–1000 MHz; Japanese MIC draft).

Radiated, above 1 GHz, at 3 m, 1 MHz bandwidth:

| Frequency | Class B average | Class B peak | Class A average | Class A peak |
|---|---|---|---|---|
| 1–3 GHz | 50 dBµV/m | 70 dBµV/m | 56 dBµV/m | 76 dBµV/m |
| 3–6 GHz | 54 dBµV/m | 74 dBµV/m | 60 dBµV/m | 80 dBµV/m |

Conducted, AC mains power port, 150 kHz–30 MHz: the same values as FCC §15.107 for both classes (Class B 66→56 / 56 / 60 dBµV QP and 56→46 / 46 / 50 dBµV AV; Class A 79 / 73 QP and 66 / 60 AV). Telecom and network ports have separate common-mode limits not reproduced here.

### 11.3 FCC Class B and CISPR 32 Class B side by side at 3 m

| Frequency | FCC Class B | CISPR 32 Class B | Stricter |
|---|---|---|---|
| 30–88 MHz | 40.0 dBµV/m QP | 40 dBµV/m QP | equal |
| 88–216 MHz | 43.5 | 40 | CISPR by 3.5 dB |
| 216–230 MHz | 46.0 | 40 | CISPR by 6 dB |
| 230–960 MHz | 46.0 | 47 | FCC by 1 dB |
| 960–1000 MHz | 54.0 | 47 | CISPR by 7 dB |
| 1–3 GHz (average) | 54.0 | 50 | CISPR by 4 dB |
| 3–6 GHz (average) | 54.0 | 54 | equal |

(comparison computed from 11.1 and 11.2)

Design to the lower of the two in each band when the product is sold in both markets, with 6 dB of margin at the pre-scan (common practice).

## 12. EMC review checklist

- [ ] Every cable exit has a filter or shield termination at the connector; connectors grouped on one edge.
- [ ] No fast signal crosses a plane gap; ground vias at every layer change; decoupling between different reference planes.
- [ ] Hot loops smallest on the board; switch node small; input filter damped; spread spectrum enabled where offered.
- [ ] Clock and bus drivers have series resistors and the lowest drive strength that meets timing; unused clock outputs off.
- [ ] Pours and plane edges stitched at λ/20 of the highest frequency; no unstitched pour fingers.
- [ ] Ferrite beads chosen at their DC current; bead-capacitor resonances checked and damped.
- [ ] Y capacitance and leakage computed and within the product safety standard.
- [ ] ESD parts at connectors with a short return path; reset and boot lines short and filtered; firmware watchdog and recovery in place.
- [ ] Pre-scan done: conducted with a LISN, cable currents with a probe, near-field hot spots; worst frequencies listed with margin.
- [ ] Test plan written: standards, classes, modes, clocks, cables, pass criteria.

## Corrections to common advice

- **"Use 120 kHz RBW for CISPR band B."** Band B (150 kHz–30 MHz) uses 9 kHz; 120 kHz is for bands C and D (30 MHz–1 GHz), and 1 MHz above 1 GHz (CISPR 16-1-1 per In Compliance; 47 CFR 15.35(b)).
- **"The 20H rule reduces radiation."** The measured evidence does not support it; one controlled study found slightly higher radiation (Hubing and Shim, 2001; LearnEMC). `stackups-and-routing.md` calls the rule "debunked"; "unsupported by evidence" is the more accurate wording.
- **"CISPR 32 is always stricter than FCC."** From 230 to 960 MHz at 3 m, FCC Class B (46.0 dBµV/m) is 1 dB stricter than CISPR 32 Class B (47 dBµV/m) (section 11.3).
- **"The 3 m CISPR limit is the 10 m limit plus 10.5 dB."** CISPR 32's 3 m table adds exactly 10 dB; FCC extrapolates at 20 dB/decade where its rules allow distance scaling (47 CFR 15.109(g)(2)).
- **"E_CM = 1.257e-6·f·I·L/r works at any frequency."** It assumes a uniform current on an electrically short cable; above the frequency where the cable is half a wavelength it over-predicts. Cap L at λ/2 (EMC FastPass).
- **"I in the common-mode formula is the current in each wire."** In Paul's form it is; with a current probe around the whole cable use the total current with the 1.257e-6 constant, which then includes the test-site ground reflection (analysis, section 1.1).
- **"A 100 Ω bead gives 100 Ω."** Only at 100 MHz and zero DC current; at half its rated current it can fall to 10 Ω, and with a ceramic capacitor it can amplify noise near the LC resonance (ADI).
- **"Stitching vias every λ/10 are enough."** Altium gives λ/10 as the maximum and λ/20 as preferred; use λ/20 by default.
- **"ESD level 4 means 8 kV."** It means 8 kV contact and 15 kV air; the residential EN 55035 requirement is 4 kV contact and 8 kV air.

## Sources

- eCFR 47 CFR 15.109, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.109 (Class B 3 m and Class A 10 m radiated limits, band edges, CISPR 22 alternative)
- eCFR 47 CFR 15.107, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-B/section-15.107 (conducted limits, LISN)
- eCFR 47 CFR 15.35, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.35 (detectors, 1 MHz bandwidth, peak 20 dB above average)
- eCFR 47 CFR 15.33, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.33 (upper measurement frequency)
- MIC Japan, CISPR 32 Edition 2 draft translation (資料6-5-2, 2015), https://www.soumu.go.jp/main_content/000494570.pdf (CISPR 32 Tables A.2–A.5, A.9, A.10)
- IB-Lenhardt, EN 55032 (CISPR 32), https://ib-lenhardt.com/kb/glossary/en-55032-cispr-32 (cross-check of CISPR 32 limits, EN 55032 + A11 citation; test-lab source, updated September 2026)
- Mean Well, EMC CISPR 32 summary, https://expo.meanwell.com/upload/data/SafetyNews/EN/EMC-CISPR32.pdf (above-1 GHz Class B values, Edition 3 draft changes)
- IEC webstore, CISPR 32:2015, https://webstore.iec.ch/en/publication/22046 (edition 2.0, stability date)
- EUR-Lex, consolidated Implementing Decision (EU) 2019/1326 as of 13 April 2022, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02019D1326-20220413 (EN 55032:2015/A11:2020 and EN 55035:2017/A11:2020 citations under the EMC Directive)
- ISED, ICES-003 Issue 7, https://ised-isde.canada.ca/site/spectrum-management-telecommunications/en/devices-and-equipment/interference-causing-equipment-standards-ices/ices-003-information-technology-equipment-including-digital-apparatus (CAN/CSA-CISPR 32:17 reference, Canadian limit tables)
- Zhu and Hubing, CVEL-13-052, https://cecas.clemson.edu/cvel/Reports/CVEL-13-052.pdf (differential-mode constant 1.316e-14, citing Paul)
- EMC FastPass, common-mode current to radiated emission methods, https://emcfastpass.com/wp-content/uploads/2019/09/mat-cmi.pdf (Ott's common-mode formula, λ/2 plateau, accuracy)
- Adamczyk, In Compliance, August 2020, https://digital.incompliancemag.com/issue/august-2020/measuring-differential-and-common-mode-current-radiation-from-cables/ (8 µA on 1 m exceeds FCC Class B)
- Com-Power, Using the Current Probe, https://www.com-power.com/uploads/technote/UsingtheCurrentProbe.pdf (transfer impedance, 5–8 µA rule of thumb)
- University of Illinois ECE 498 homework solutions, https://courses.grainger.illinois.edu/ece498ys3/fa2024/Homework/498fa24hw2solutions.pdf (trapezoid spectrum bound and corner frequencies)
- In Compliance, Spectra of Digital Clock Signals, https://incompliancemag.com/spectra-of-digital-clock-signals/ (duty cycle and even harmonics, 40 dB/decade region)
- LearnEMC, EMC Design Myths, https://www.learnemc.com/emc-design-myths (20H rule evidence)
- Hubing and Shim, 20-H Rule Modeling and Measurements (2001), https://scholarsmine.mst.edu/faculty_work/1604 (measured result for the 20H rule)
- Limjoco and Eco, Ferrite Beads Demystified, Analog Dialogue 50-02, https://www.analog.com/en/resources/analog-dialogue/articles/ferrite-beads-demystified.html (bead regions, DC bias, resonance, damping)
- TI AN-2162 (SNVA489C), https://www.ti.com/lit/an/snva489c/snva489c.pdf (conducted EMI input filter and damping, LISN practice)
- TI SSZT871, ESD Fundamentals Part 2, https://edgeworker.ti.com/lit/pdf/sszt871 (IEC 61000-4-2 levels)
- AMETEK CTS, IEC 61000-4-2, -4-4, -4-5 pages, https://www.ametek-cts.com/know-how/iec-transient-pulse-immunity/iec61000-4-2-esd (ESD waveform table; EFT and surge level tables on the sibling pages)
- IEC webstore, IEC 61000-4-2:2025, https://webstore.iec.ch/en/publication/68954 (Edition 3.0 date and changes)
- Wikipedia, IEC 61000-4-2, https://en.wikipedia.org/wiki/IEC_61000-4-2 (rise time and generator RC, secondary)
- GigaDevice AN128, IEC 61000-4-4 system-level EFT test, https://www.gigadevice.com.cn/Public/Uploads/uploadfile/files/20240418/AN128_IEC61000_4_4_System_level_EFT_Test_Rev1.0.pdf (EFT pulse and burst timing)
- TI SBAA548A, EMC Compliance Testing for Precision ADC Systems, https://ti.com/document-viewer/lit/html/SBAA548A/GUID-BE0F1BFD-F523-4725-B76D-1822F3FCDCAD (surge waveforms and 2 Ω / 42 Ω)
- IB-Lenhardt, EN 55035 (CISPR 35), https://ib-lenhardt.com/kb/glossary/en-55035-cispr-35 (EN 55035 immunity levels, A11:2020)
- Intertek, EN 55035, https://www.intertek.com.hk/electrical/wireless-testing-certification/radio-equipment-directive-red/en55035/ (cross-check of EN 55035 levels)
- In Compliance, EMI Measurement Receiver Requirements (CISPR 16-1-1), https://incompliancemag.com/emi-measurement-receiver-requirements-cispr-16-1-1/ (band bandwidths and QP time constants)
- TI SSZT671, A Review of EMI Standards Part 2, https://ti.com/lit/pdf/sszt671 (detector and bandwidth context)
- Ott, Electromagnetic Compatibility Engineering (Wiley, 2009) and Paul, Introduction to Electromagnetic Compatibility (Wiley, 2nd ed. 2006): origin of the radiation formulas, cited through the sources above (books not opened for this file)
