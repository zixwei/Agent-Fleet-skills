# RFID and NFC antenna design

Use this file when a 13.56 MHz reader needs its antenna and matching (or a 125 kHz reader its coil): loop size and read range, inductance, system Q and damping, the EMC low-pass filter, the matching network, the RX path, measuring the antenna, metal and ferrite, differential or single-ended antennas, symmetric or asymmetric tuning, and the LF coil with its tuning capacitor. The calculator is `peripherals/scripts/rfid_antenna.py` (inductance, filter, Q, matching, LF tuning); tag types, reader ICs, wiring, layout, firmware and regulation are in `peripherals/references/rfid-and-nfc.md`; the generator's `NfcReader` block in `kicad-generator/references/circuit-blocks-data-radio.md` section 18 uses these numbers. Sections keep their numbers from the RFID file.

Markers: **(computed)** is derived here from the cited numbers; **(common practice)** is how designers usually work without a datasheet or standard behind it; **(unverified: reason)** could not be checked against a primary source in October 2026.

## Quick rules

- Antenna: about 1 µH, 1–4 turns, loop radius about equal to the read distance (NXP AN11019, AN11740). ST25R readers: 200–1500 nH (ST AN5276).
- Measure the antenna (L, R, self-resonance) in its final housing with any ferrite and metal in place before calculating the matching. Calculated inductance is only a starting point.
- System Q: 20 is the usual NFC start, 10 for 848 kbit/s, 25 for 106 kbit/s only, 30 nominal for MIFARE Classic (AN11019). Set it with damping resistors; a resistor cannot raise Q.
- The EMC filter cut-off belongs to the IC vendor: NXP 14.5–22 MHz and above 14.4 MHz; ST 8–17 MHz and never 13–14 MHz. Do not mix vendor recipes.
- Use C0G/NP0 capacitors for the filter, matching and crystal; the filter inductor must carry the TX current without saturating (AN11740).
- Tune by measuring the impedance at the TX pins with the IC unpowered, then check the TVDD current with and without a card against the IC limit.
- No copper pour inside or under the loop on any layer. Keep batteries, displays, large ground planes and metal away; on metal, add a ferrite sheet that covers the whole antenna (AN13219).

## 5. Antenna design for 13.56 MHz

Signal chain of a typical NXP or ST reader, per TX leg: TX pin → EMC low-pass filter (L0 in series, C0 to ground) → series matching capacitor C1 → antenna node, with parallel capacitor C2 to ground → damping resistor RQ → antenna loop. The RX input taps the antenna or the filter through a resistor (NXP) or a capacitive divider (ST). The script `peripherals/scripts/rfid_antenna.py` follows these steps.

### 5.1 Loop size and read range

- Optimum loop radius ≈ operating distance: about 4 cm radius for 4 cm (AN11019, AN11740).
- Examples at the 7.5 A/m maximum field: a 4 cm diameter antenna reaches almost 3 cm; a 10 cm diameter antenna almost 7 cm (AN11740).
- Small antennas can have zero points where no tag reads; check the whole operating volume (AN11740).
- A bigger loop needs more current to reach the 1.5 A/m minimum at its centre and picks up more noise; size the loop for the distance, not as large as possible.

### 5.2 Inductance

- NXP: about 1 µH optimum, 300 nH–4 µH workable, typically 1–4 turns; production tolerance ±3% (AN11019, AN13219).
- ST25R: 200–1500 nH (AN5276).
- Antenna capacitance 1–30 pF; self-resonance above 25 MHz (AN13219).
- The antenna's own Q should be above about 20 so damping sets the final value (AN13219); ST: design the antenna Q above the system Q (AN5276).

Estimate before layout with `rfid_antenna.py inductance`. Rectangles use Rosa's 1908 segment superposition (self terms with the geometric mean distance 0.2235 × (w + t) of the trace, mutual terms between all parallel segments); square and circular spirals also use ST AN2866's modified Wheeler formulas. Example: 40 × 40 mm, 4 turns, 0.5 mm trace and gap gives 1.43 µH (superposition) and 1.36 µH (AN2866) (computed); NXP's 40 × 40 mm, 4-turn example in AN13219 measured 1.52 µH. Expect the measurement to differ; measure before matching.

```
rfid_antenna.py inductance --shape rect --width 40 --height 40 --turns 4 --trace-width 0.5 --spacing 0.5
```

### 5.3 Q, data rate and damping

Q = 2πfL / R. Higher Q gives more field; lower Q gives wider bandwidth, cleaner pulses and less sensitivity to detuning.

| System Q | Use (NXP AN11019) |
|---|---|
| 10 | NFC with 212 / 424 / 848 kbit/s |
| 15 | NFC with 212 / 424 kbit/s |
| 20 | Typical NFC reader start value |
| 25 | NFC limited to 106 kbit/s |
| 30 | MIFARE Classic nominal |

ST bounds Q ≤ 41 for ISO 14443 A at 106 kbit/s (13.56 MHz × 3 µs, AN5276). NXP finalises Q from pulse-shape measurements (AN11019, AN11740).

Damping: R_Q,total = 2πfL / Q_target − R_antenna, split into one resistor per leg for a differential antenna (computed from the Q definition). Example: 1.253 µH and 2.7 Ω have Q 39.5; Q 10 needs 7.98 Ω in total, 3.99 Ω per leg (computed). AN11019 lists 4.24 Ω for its sheet's version of the same case and suggests nudging Q so RQ lands on a standard value. ST models the loss as a parallel resistance: R_T = Q × 2πfL, R_Q = 1 / (1/R_T − 1/R_P). Its example gives 631 Ω for Q 8 and R_Q = 818 Ω, fitted as 820 Ω (AN5276).

### 5.4 EMC low-pass filter

The filter keeps the square-wave TX harmonics off the antenna. Its cut-off is f_c = 1 / (2π√(L0·C0)): 470 nH with 56 pF + 68 pF gives 20.9 MHz (AN11019; computed check).

| Vendor note | L0 | Cut-off |
|---|---|---|
| NXP AN11019 (CLRC663) | 330–560 nH, 470 nH used | 14.5–22 MHz, 20.9 MHz used |
| NXP AN11740 (PN5180) | 470 nH, must carry 200 mA without saturation | Symmetric tuning 14.5–15.5 MHz (needs DPC); asymmetric 17–22 MHz |
| NXP AN13219 (PN7160) | 160–560 nH, 160 nH recommended | 14.4–22 MHz; above 14.4 MHz for the 848 kHz sideband |
| ST AN5276 (ST25R3916) | Coil ESR above 1 Ω only for mid and low power | 8–17 MHz; never between 13 and 14 MHz |

```
rfid_antenna.py emc --l0 470n --fc 20.9M      # C0 = 123.4 pF per leg (computed)
```

### 5.5 Matching network

C1 (series) and C2 (parallel) transform the antenna plus RQ into the real target impedance that the TX driver expects at its pins. The script solves the L-section (Pozar, Microwave Engineering, section 5.1) behind the EMC filter, per half-circuit for a differential antenna. Targets come from the IC's antenna note:

| IC | Target at TX pins | Driver limit |
|---|---|---|
| CLRC663 / CLRC663 plus | 20 Ω / 15 Ω; 50–80 Ω for battery devices (AN11019) | ITVDD 250 mA / 350 mA |
| PN5180 | About 18–20 Ω; 50–80 Ω for low current (AN11740) | 250 mA, TVDD 5 V |
| PN7160 | 13 Ω (asymmetric) / 11 Ω (symmetric) at TVDD ≤ 3.3 V; 20 / 16 Ω at ≥ 3.6 V (AN13219) | Never above 250 mA |
| ST25R (AN5592 example) | 20 Ω differential, 10 Ω single-ended | Measured TX 181 mA / 91 mA |
| MFRC522 | The datasheet gives TVDD current for a 40 Ω antenna; start there and verify the current | 100 mA max |

Worked example from AN11019 (La 1253 nH, Ra 2.7 Ω, Ca 0.1 pF, RQ 4.24 Ω, L0 470 nH, C0 124 pF, 25 Ω): the vendor sheet gives C1 = 58.9 pF and C2 = 134.6 pF. The script gives 61.1 pF and 133.8 pF and lists E24 values and E12 parallel pairs with the impedance they produce (computed):

```
rfid_antenna.py match --la 1.253 --ra 2.7 --ca 0.1 --rq 4.24 --l0 470n --c0 124 --rmatch 25
```

A lower target impedance gives more field and more current. A higher one saves power and range (AN5276, AN11019). Use 2% capacitors: ±2–5% on C1/C2 moved a 20 Ω match to 17–21 Ω in AN13219.

### 5.6 RX path

| IC | RX network | Target |
|---|---|---|
| CLRC663 | R2A/R2B (AN11019 names; R1A/R1B in the generator's `NfcReader` block) 7–15 kΩ, start 11 kΩ | RxP/RxN 1.2–1.7 Vpp, typically 1.5 V, with and without a card (AN11019) |
| PN5180 | R1A/R1B 1–10 kΩ, start 4.7 kΩ | AGC_VALUE about 300 (full NFC) or 600 (reader only) (AN11740) |
| PN7160 | Rrx 1–10 kΩ (2.2 kΩ at the filter tap, 6.8 kΩ at the antenna tap), Crx 1 nF | Antenna tap below about 800 mm² of antenna, filter tap above (AN13219) |
| ST25R3916 | Capacitive divider at the antenna | RFI ≤ 3 Vpp, 2.8 Vpp recommended (AN5276) |

Probe RX with an active probe under 3 pF input capacitance (AN11019, AN11740).

### 5.7 Measuring

- Instrument: a VNA showing impedance magnitude and phase or a Smith chart. NXP mentions an R&S ZVL or a miniVNA Pro (AN11019).
- Antenna alone: calibrate open/short/load at the antenna terminals (pin-header fixture), sweep 5–25 MHz with 801 points, marker at 13.56 MHz, no matching parts fitted, in the final housing (AN13219). ST reads L and R at 1 MHz and finds the self-resonance with a 1–300 MHz sweep (AN5276).
- Matched circuit: S11 between TX1 and TX2 in front of the EMC inductors, IC unpowered (TVDD = 0 V), 0 dBm or less, sweep 10–20 MHz (AN11019, AN11740).
- Loop: measure, adapt the simulation to the measurement, correct C1/C2, re-measure (AN11740 steps 6–8). Then check TVDD current with a phone or card on the antenna: in AN11019 a smartphone pulled 25 Ω down to about 21 Ω and raised the current.

### 5.8 Metal, ferrite and detuning

- Metal near the loop carries eddy currents that lower L and Q and detune the match (AN13219).
- A ferrite sheet between antenna and metal must cover at least the whole antenna; choose µr′ 40–150 and µr″ below 3 at 13.56 MHz (AN13219).
- Ferrite changes L and R too: measure with the ferrite in place before matching (AN13219).
- A tag, a phone or a second reader on the antenna also detunes it; check the worst case.

### 5.9 Differential or single-ended; symmetric or asymmetric tuning

- **Differential (balanced)** antennas use both TX pins: best range, more parts. **Single-ended** uses one TX pin: fewer parts, less area, more noise pickup. In ST's AN5592 example it drew 91 mA against 181 mA for the differential one. A single-ended antenna can sit at the end of a cable with a 50 Ω match at the antenna (AN5592 has a cable example).
- NXP's **asymmetric tuning** (filter about 20–22 MHz) is robust to detuning but gives less power. **Symmetric tuning** (filter about 14.4–15.5 MHz) gives more power and suits small antennas. Detuning lowers its impedance and raises the current, so it needs Dynamic Power Control (AN11740, AN13219).

### 5.10 LF coil and tuning capacitor

- EM4095 antennas are typically 300–800 µH; AN404's example: 725 µH with about 2.24 nF for 125 kHz (C = 1 / ((2πf)² × L)) and antenna Q 40 (R = 14.23 Ω).
- Practical Q with the full receiver chain is 10–15. A series resistor R_SER lowers Q, limits current and voltage, and does not cut read distance (AN404).
- Keep the antenna current below 250 mA peak; high-Q tanks reach a few hundred volts (EM4095 datasheet). Without R_SER, AN404's example reached about 315 mA and 182 V peak; 33 Ω brought it to 120 mA and 69 V.
- DEMOD_IN must stay between VSS + 0.5 V and VDD − 0.5 V: use the capacitive divider (AN404 example 47 pF / 1.5 nF) and subtract it from C_res.
- Use 1% coils and 2% capacitors to hold f0 within about ±1.5% (AN404). The EM4095 PLL adapts the carrier to the antenna resonance, so it tolerates some drift.

```
rfid_antenna.py lf --l 725 --f 125k --r 14.23 --target-q 15    # 2236 pF, R_SER 23.7 ohm (computed)
```

## Corrections to common advice

- "Maximise Q for range." Q limits the data rate and stretches modulation pulses: NXP uses Q 10–30 depending on bit rate (AN11019), and ST bounds Q ≤ 41 at 106 kbit/s (AN5276).
- "A bigger antenna always reads further." The optimum radius is about the read distance, and at the 7.5 A/m limit a 10 cm loop reaches about 7 cm (AN11740).
- "Put the EMC filter cut-off just above 13.56 MHz" or "use the ST values with an NXP chip." Cut-offs are vendor-specific: NXP above 14.4 MHz and up to 22 MHz, ST 8–17 MHz but never 13–14 MHz (AN13219, AN11740, AN5276).
- "Copy the matching values from a reference design." Every app note matches from measured antenna values in the final housing and corrects after measuring the assembled board (AN11740, AN13219, AN5276).

## Sources

- https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf
- https://www.nxp.com/docs/en/data-sheet/CLRC663.pdf
- https://www.nxp.com/docs/en/application-note/AN11019.pdf
- https://www.nxp.com/docs/en/application-note/AN11740.pdf
- https://www.nxp.com/docs/en/application-note/AN13219.pdf
- https://www.st.com/resource/en/application_note/an5276-antenna-design-for-st25r391616b-st25r391717b-st25r3918-st25r3919b-and-st25r392020b-devices-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/dm00755008-st25r-single-ended-antenna-matching-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an2866-how-to-design-a-1356-mhz-customized-antenna-for-st25-nfc--rfid-tags-stmicroelectronics.pdf
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/em4095_ds.pdf
- https://www.emmicroelectronic.com/sites/default/files/products/datasheets/an404.pdf
- https://nvlpubs.nist.gov/nistpubs/bulletin/04/nbsbulletinv4n2p301_A2b.pdf
- Textbook: D. M. Pozar, Microwave Engineering, 4th ed., Wiley, 2012, section 5.1 (L-section matching), used for the matching formula in `peripherals/scripts/rfid_antenna.py`
