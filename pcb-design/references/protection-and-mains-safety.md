# Input protection, ESD and 230 VAC mains safety

Reference data for protecting 12/24 V DC inputs and connectors, and for laying out boards that carry 230 VAC: insulation, clearance, creepage, relays, snubbers, optocouplers and markings.

Markers: **(computed)** means calculated from the formula given in the same section. **(common practice)** means widespread practice without a primary source; treat it as a default, not a hard rule. **(unverified: reason)** means the figure could not be checked against a primary source, for the reason given, and needs checking before use. Unmarked values come from the sources at the end.

For trace widths, via arrays and thermal design, see `power-and-thermal.md`.

---

## 1. Caution: design aid, not certification

The numbers in this file are a design aid for layout. They do not make a product safe or compliant.

- A certified product needs the applicable standard itself and testing by a test lab. Tell the user this whenever a board touches mains.
- The product standard decides clearance, creepage and test levels: IEC 62368-1, 60335-1, 60730-1, 61010-1 or 61131-2, depending on the product.
- Decide per product, and write down before routing: overvoltage category, pollution degree, material group, maximum altitude, EMC immunity levels (IEC 61000-6-x) and the installation's RCD leakage limit.
- When an input is unknown, take the larger value and state the assumption to the user.

---

## 2. DC input protection (12/24 V)

### 2.1 Order of the protection chain

Connector → fuse → TVS → reverse-polarity stage → input and damping capacitors → regulators.

- Put the fuse first. It limits the fault current the TVS has to carry.
- A unidirectional TVS conducts forward on reverse polarity, so the fuse must come before it (common practice). On a reversed connection the TVS conducts and the fuse clears.
- Put the TVS physically at the connector (common practice).

### 2.2 Reverse-polarity protection (TI SLVAE57)

| Method | Loss at 10 A | Trade-offs |
|---|---|---|
| Schottky in series | 465 mV, 4.65 W | Simplest. Leakage at high temperature can reach about 6 W at −60 V. |
| P-FET in the high side | low | No reverse-current blocking. Poor below about 4 V (cold crank). Larger footprint (140 mm² vs 37 mm²). On 24 V systems the gate needs a 12–15 V Zener plus resistor because VGS max is ±20 V (common practice). |
| N-FET + ideal-diode controller (LM74700 class) | 13–35 mV, about 0.35 W | Blocks reverse current with about 0.77 µs turn-off. Shutdown current 1.5 µA max. |
| Back-to-back FETs (LM7480x class) | low | Adds overvoltage cutoff and load disconnect, and can let you use a smaller TVS. |

How to choose:

- Schottky: only where its loss (P = VF × I) passes the thermal check in `power-and-thermal.md`.
- P-FET: low loss without reverse-current blocking. Always add the gate Zener on 24 V.
- N-FET ideal-diode controller: several amps, or where reverse current must be blocked.
- Back-to-back FETs: when you also need overvoltage cutoff or a load switch.

### 2.3 TVS selection

| Parameter | Rule |
|---|---|
| VRWM (standoff) | at or above the maximum continuous input. For 24 V +20% (28.8 V), use a 30–33 V part. |
| VC (clamp) at the expected IPP | below the absolute maximum of everything downstream (TI SSZT363) |
| PPP (peak pulse power) | above the surge energy, rated on the 10/1000 µs or 8/20 µs waveform (ROHM) |

Example: an SMBJ33A clamps at VC 53.3 V at 11.3 A (600 W). Everything downstream must be rated for at least 60 V.

- Place the TVS after the fuse so the fuse limits the fault current.

### 2.4 Hot-plug overshoot (ADI AN88)

- With only ceramics at the input, a 24 V hot-plug peaks at 40.8 V (22 µF) to 57.2 V (10 µF), with 1–10 µH of cable inductance.
- Fix: a 47 µF / 35 V electrolytic with about 0.44 Ω ESR damps the peak to about 25 V.
- A 30 V TVS clamps it to about 32 V, too close to the 24 V operating point. Handle hot-plug with the damping electrolytic, not the TVS.

### 2.5 Inrush and fuse I²t

- Inrush current: I = C × dV/dt. Limit it with an NTC, an eFuse or hot-swap controller, or a MOSFET dV/dt ramp.
- Keep the inrush I²t at or below 20% of the fuse's melting I²t (Littelfuse).
- For repeated pulses, apply the pulse-withstand factor to the melting I²t:

| Number of pulses | Factor |
|---|---|
| 100 | 48% |
| 1 000 | 38% |
| 10 000 | 29% |
| 100 000 | 22% |

- Use time-lag fuses where there are capacitive loads.

### 2.6 Fuse vs PTC

| | Fuse | PTC (polyfuse) |
|---|---|---|
| Role | primary or safety protection | secondary protection only |
| Sizing | run at no more than 75% of rating at 25 °C, with further rerating for ambient (for example 80% at 75 °C) | hold current at least 1.25–1.4 × the load at the hot ambient; trip current below the minimum fault current |
| Holder | fuseholders at no more than 60% of rating | n/a |
| After a fault | replace | resets, but resistance drifts upward after each trip |

---

## 3. ESD, EFT and surge at connectors

Typical industrial immunity levels (PR electronics EMC data):

| Test | Level |
|---|---|
| ESD | 6 kV contact / 8 kV air |
| EFT (burst) | 2 kV on power ports, 1 kV on signal ports |
| Surge, DC power ports | 1 kV differential / 2 kV common-mode |

- Confirm the levels in IEC 61000-6-2 or the product standard before choosing parts.
- Place the TVS or ESD diode right at the connector, before the signal reaches anything else (common practice).

---

## 4. 230 VAC: the terms you must fix first

### 4.1 Insulation types

| Type | Where it applies | Notes |
|---|---|---|
| Functional | between conductors on the same side, such as L to N | needed for operation, not for shock protection |
| Basic | between mains and parts protected by a second measure, such as earthed metal | one level of protection |
| Reinforced | between mains and circuits a person can touch, such as SELV field wiring, USB or a display | one impulse step above basic in the clearance table |

### 4.2 Overvoltage category (OVC)

| OVC | Rated impulse at 230 V | When |
|---|---|---|
| I | 1.5 kV | used here only for the functional clearance figure |
| II | 2.5 kV | equipment that is not part of the fixed installation |
| III | 4 kV | equipment that is part of the fixed installation |

OVC II vs III depends on whether the board is part of the fixed installation, and it changes reinforced clearance from 3.0 mm to 5.5 mm. Default: if the board is hard-wired into the building supply, use OVC III.

### 4.3 Pollution degree (PD)

| PD | Typical situation |
|---|---|
| PD1 | under a qualified Type 1 conformal coating (section 7.2) |
| PD2 | the baseline the clearance table assumes; a board kept dry inside its enclosure |
| PD3 | wet or condensing locations, such as wash bays, unless the enclosure or coating keeps the board at PD2 |

PD2 vs PD3 depends on the enclosure, condensation and coating qualification.

### 4.4 Material group (MG)

- Standard FR-4 has a CTI of 175–249, which is MG IIIa. Use MG IIIb when the CTI is unknown.
- Use MG I or II values only when the laminate datasheet states a CTI high enough for that group; put the CTI in the fabrication notes.

### 4.5 Altitude

The clearance table below holds up to 2000 m. Above that, multiply clearance by 1.14 at 3000 m and by 1.29 at 4000 m. Example: 5.5 mm reinforced clearance becomes about 6.3 mm at 3000 m (computed).

---

## 5. Clearance (through air)

**IEC 60664-1 Table F.2, inhomogeneous field, up to 2000 m, PD2**

| Insulation | OVC II (2.5 kV) | OVC III (4 kV) |
|---|---|---|
| Functional | 0.5 mm (OVC I, 1.5 kV, per TI SLUAAR5) | n/a |
| Basic | 1.5 mm | 3.0 mm |
| Reinforced (one impulse step up) | 3.0 mm (4 kV) | 5.5 mm (6 kV) |

**Sources disagree:** TI SLUP421 shows somewhat higher IEC 62368-1 clearances than IEC 60664-1: about 1.8 mm vs 1.5 mm basic and 3.8 mm vs 3.0 mm reinforced. The legacy IEC 60950-1 values for 300 V primary circuits were 1.5 / 2.0 / 4.0 mm, which is where the common "4 mm / 8 mm" folklore comes from. **Default:** until the product standard is known, use the larger figure: 1.8 mm basic and 3.8 mm reinforced at OVC II; 3.0 mm basic and 5.5 mm reinforced at OVC III.

- Clearance is never reduced by conformal coating or slots.

---

## 6. Creepage (along the surface)

**Creepage at 250 Vrms, IEC 60664-1 Table F.4 (same values in IEC 60950-1 / IEC 62368-1), mm**

| | MG I | MG II | MG III (IIIa / IIIb) |
|---|---|---|---|
| PD1 (all material groups) | 0.56 | 0.56 | 0.56 |
| PD2, basic | 1.25 | 1.8 | 2.5 |
| PD2, reinforced | 2.5 | 3.6 | 5.0 |
| PD3, basic | 3.2 | 3.6 | 4.0 |
| PD3, reinforced | 6.4 | 7.2 | 8.0 |

Rules:

- **Creepage must never be less than clearance.** Where the creepage table gives less than the clearance, raise creepage to the clearance value.
- Measure creepage along every surface path across the barrier, not only the shortest straight line.

### 6.1 Practical targets for 230 VAC on FR-4 (MG III)

| Barrier | Clearance | Creepage |
|---|---|---|
| Basic, PD2, OVC II | 1.5 mm (1.8 mm per 62368-1) | at least 2.5 mm; round up to 3 mm |
| Basic, PD2, OVC III | 3.0 mm | 3.0 mm (raised to clearance) |
| Reinforced, PD2, OVC II | 3.0 mm (3.8 mm per 62368-1) | at least 5.0 mm |
| Reinforced, PD2, OVC III | 5.5 mm | 5.5 mm (raised to clearance) |
| Basic, PD3 | per OVC as above | 4.0 mm |
| Reinforced, PD3 | per OVC as above | 8.0 mm |

- Designers commonly use 6–8 mm for reinforced mains-to-SELV spacing (common practice). Use 8 mm when space allows; it covers PD3 reinforced.

### 6.2 Functional spacing (L to N)

IPC-2221 spacing is functional only and is not a safety standard. For 171–300 V:

| IPC-2221 case | Spacing |
|---|---|
| B2, bare external conductors | 1.25 mm |
| B4, coated | 0.4 mm |
| A6, assembled component leads | 0.8 mm |

**Sources disagree:** IEC functional clearance is 0.5 mm (OVC I), IPC-2221 B2 is 1.25 mm. **Default:** keep at least 1.25 mm between L and N on bare outer layers.

---

## 7. Slots, coating and the HV/LV barrier

### 7.1 Slots and cutouts (TI SLUP421, TI SDAA268)

| Pollution degree | Minimum slot width |
|---|---|
| PD1 | 0.25 mm |
| PD2 | 1.0 mm |
| PD3 | 1.5 mm |

- A narrower groove is assumed to be bridged by contamination or moisture, so creepage is measured straight across it.
- Slots increase board creepage only. They do not increase clearance, and they do not increase a component's own creepage.
- Use slots under optocouplers and relays, and between a relay's coil and contact pin rows.
- Extend the slot past the ends of the pin rows so the surface path has to go around it.

### 7.2 Conformal coating and potting (IEC 60664-3, TI SDAA268)

- A Type 1 coating lets you use PD1 creepage (0.56 mm) under the coating. Clearance is never reduced.
- Pinholes or bubbles void the benefit. Do not rely on coating unless the process is qualified.
- Potting (Type 2) replaces air insulation with solid insulation and needs certification testing.

### 7.3 Separate the HV and LV zones (common practice)

- Draw a keep-out barrier on every layer, including inner-layer pours, stitching vias and plated mounting holes.
- Only isolation parts may straddle it: optocouplers, relays, isolated DC/DC converters, transformers and Y1 capacitors.
- Keep all mains copper (including bottom-layer copper of parallel high-current tracks) on the mains side of the barrier.

### 7.4 KiCad 10 implementation

**Net classes.** Create a `Mains` class and assign every 230 V net to it: L, N, fused L, relay common and contact nets, MOV and snubber nodes. A net class clearance applies against every neighbour, including other mains nets (KiCad uses the larger of the two class values), so set class-to-class spacing with custom rules instead.

**Custom rules** (Board Setup → Design Rules → Custom Rules). In this example, 3.0 mm is IEC 60664-1 reinforced clearance at OVC II (or basic at OVC III), 5.0 mm is PD2 MG III reinforced creepage, and 1.25 mm is the L-to-N default:

```
(version 1)

(rule "230V clearance"
  (constraint clearance (min 3.0mm))
  (condition "A.NetClass == 'Mains' && B.NetClass != 'Mains'"))

(rule "230V creepage"
  (constraint creepage (min 5.0mm))
  (condition "A.NetClass == 'Mains' && B.NetClass != 'Mains'"))

(rule "Mains L-N functional"
  (constraint clearance (min 1.25mm))
  (condition "A.NetClass == 'Mains' && B.NetClass == 'Mains'"))
```

- Change the values from section 6.1 for your OVC, PD and insulation type: 3.8 mm for the IEC 62368-1 default at OVC II, 5.5 mm for reinforced at OVC III.
- If protective earth has its own class, add a separate rule with basic-insulation values between `Mains` and that class.
- If DRC rejects the `creepage` constraint, measure creepage by hand along every path across the barrier.

**Rule areas.** Place a rule area along the barrier on all copper layers, keeping out tracks, vias and copper pours, so pours and stitching vias cannot enter the gap.

**Slots.** Draw slots as closed shapes on Edge.Cuts inside the board outline. Make them at least 1.0 mm wide at PD2 and 1.5 mm at PD3. Check the copper-to-edge clearance around each slot.

---

## 8. Mains wiring, terminals and fusing

### 8.1 Fusing

- Put the fuse in the Line conductor, first in the chain after the terminal.
- Check breaking capacity: a 5×20 ceramic "H" fuse breaks 1500 A at 250 VAC (Schurter); some 5×20 fuses are rated as low as 35 A (Littelfuse). Use an "H" (high breaking capacity) type on mains.
- Use time-lag fuses for motor, transformer or capacitive inrush, and add per-output fuses (common practice). Derate as in section 2.6.

### 8.2 Terminals and mains copper

- Label every terminal L, N and PE on the silkscreen.
- Terminal pads count in clearance and creepage like any other copper. Place mains terminals on the mains side of the barrier with the full spacing to the nearest SELV pad.
- Keep plated mounting holes out of the barrier; they are copper and count in the spacing.
- Size contact and terminal tracks from the no-plane rows of IPC-2152 (mains copper has no plane underneath):

| Current | 1 oz, 20 °C rise | 2 oz, 20 °C rise |
|---|---|---|
| 5 A | about 2.8 mm | about 1.4 mm |
| 10 A | about 9.5 mm | about 4.7 mm |

- Use 2 oz copper or parallel top and bottom tracks, and keep the runs short.

### 8.3 Y and X capacitors

| Class | Use | Impulse rating |
|---|---|---|
| Y1 | may bridge reinforced insulation | 8 kV |
| Y2 | may bridge basic insulation | 5 kV |
| X2 | line to line | 2.5 kV |

Never use an X2 capacitor across an insulation barrier.

### 8.4 RCD (installation level)

- 30 mA RCD protection is required for sockets up to 32 A and for outdoor mobile equipment (BS 7671 411.3.3, derived from IEC 60364).
- Type A is the realistic minimum where electronics are present, because DC components can blind a Type AC device.
- Sum the EMI-filter and Y-capacitor leakage on the board. BS 7671 regulation 531.3.2 (unwanted tripping) asks for RCDs to be chosen and circuits divided so that the leakage expected in normal operation does not trip them (IET Wiring Matters 91, July 2022, read October 2026). Keep the total protective-conductor current at or below about 30% of IΔn (unverified: the 30% figure is not in the IET article and BS 7671 is paywalled; check it against the local installation rules).

---

## 9. Relays

### 9.1 Choosing a relay for a mains barrier

| Relay | Coil-to-contact insulation | Contact rating |
|---|---|---|
| Omron G5Q | 8 kV impulse, 6.4 mm creepage, 5.5 mm clearance; rated insulation 250 V, PD2, OVC III | 10 A NO / 3 A NC at 277 VAC |
| Omron G5RL | 8 mm creepage, 10 kV impulse | 16 A; TV-8 version rated for 117 A inrush |

For a reinforced coil-to-contact barrier, pick relays with clearance of at least 5.5 mm, creepage of at least 6.4–8 mm and impulse rating of at least 6–10 kV.

### 9.2 Relay layout

- Keep the PCB pads, traces and inner layers at the same distances as the relay itself (common practice). A relay with 8 mm internal creepage gives no benefit if the coil and contact tracks run 3 mm apart.
- Cut a slot between the coil and contact pin rows (section 7.1).
- Run contact tracks from the table in section 8.2; keep them short.

### 9.3 Coil suppression

| Method | Effect |
|---|---|
| None | a 12 V coil kicks back 1–1.5 kV (TE) |
| Diode only | slows release; can tack-weld NO contacts on inductive or inrush loads |
| Diode + Zener (Zener ≈ supply voltage), or a bidirectional TVS | fastest release; TE calls the TVS the best choice for NO contacts |

- Rate the diode for a reverse voltage of at least 10× the supply, or 2–3× in low-voltage electronics (Omron).
- Default: diode + Zener or a bidirectional TVS when the relay switches inductive or inrush loads.

### 9.4 Driver choice (TI SLVA674)

| | ULN2003A | TPL7407L |
|---|---|---|
| VOL at 100 mA | about 0.9 V | 0.2 V |
| VOL at 200 mA | about 1 V | 0.42 V |
| Chip dissipation, 1 A total over 7 channels | 0.9 W | 0.24 W |
| Output off leakage | 100 µA | 0.5 µA |
| Max output voltage | 50 V | 40 V |
| Max current per channel | 500 mA | 600 mA |

- The ULN parts have built-in clamp diodes. Connect COM to the coil supply (common practice).

---

## 10. MOVs and RC snubbers

### 10.1 MOV across the mains input

- Choose a continuous voltage 10–25% above the maximum system voltage: a 275 VRMS part for 230 V (Littelfuse).
- MOVs fail short. Put a fuse in series, or use a thermally protected TMOV.
- Place the MOV after the fuse.

### 10.2 Snubbing inductive AC loads (Omron)

| Part | Starting value |
|---|---|
| RC snubber capacitor | 0.5–1 µF per amp of load current, AC-rated (X2) (common practice) |
| RC snubber resistor | 0.5–1 Ω per volt |
| Varistor across the contacts (100–240 V supplies) | Vc > 1.5 × V × √2, about 490 V or more for 230 V |

**Off-state leakage through an RC across open contacts, 230 V / 50 Hz (computed)**

| Capacitor | Leakage |
|---|---|
| 0.1 µF | about 7 mA |
| 0.47 µF | about 34 mA |
| 1 µF | about 72 mA |

That current can keep small loads lit or make an "off" load shock. Check it against the smallest load the output drives; if too high, use the varistor instead.

**Example (computed):** a 1 A inductive load at 230 V gives C = 0.5–1 µF X2 and R = 115–230 Ω. At 0.5 µF the off-state leakage is about 36 mA, enough to matter for a small load.

---

## 11. Optocouplers

### 11.1 24 V field inputs (IEC 61131-2)

| Type | ON | OFF |
|---|---|---|
| Type 1 | 15–30 V at 2–15 mA | below 5 V (or below 15 V with current at or below 0.5 mA) |
| Type 3 | 11–30 V at 2–15 mA | below 5 V, current at or below 1.5 mA |

Series resistor example (computed): R = (24 − 1.2) / 5 mA ≈ 4.7 kΩ. That dissipates 0.12 W at 24 V and 0.17 W at 30 V, so use at least 0.25 W or two 1206 resistors in series. At the Type 1 minimum ON voltage of 15 V the LED current is about 2.9 mA, still above the 2 mA ON level (computed).

Input protection (common practice):

- An anti-parallel diode across the LED, because LED reverse voltage is typically only 5–6 V.
- A shunt resistor across the LED to set the OFF threshold.
- A TVS whose clamp stays below the input's absolute maximum (ADI MAX22191 note).
- An RC filter with τ around 1 ms.

### 11.2 CTR derating

- Vishay AN45 worst case: 100% nominal × 0.71 (75 °C, 7 mA) × 0.8 (10-year aging) × 0.75 (tolerance) ≈ 43%.
- Würth ANO006 aging: at most 5% average loss over 25 years at 5 mA / 80 °C, and at least 87% remaining at 2σ.

**Sources disagree:** Vishay assumes 20% aging loss, Würth about 13%. **Default:** design for about 40–50% of the minimum CTR bin, which matches the Vishay worst case.

Pull-up sizing: **RL ≥ (VCC − VCEsat) / (IF × CTRmin)**, with CTRmin already derated.

Example (computed): IF = 2.9 mA at the 15 V input minimum, 100% nominal CTR derated to 43% → collector current about 1.26 mA. With VCC = 3.3 V and VCEsat ignored (which errs on the safe side), RL ≥ about 2.6 kΩ. The 0.71 temperature factor was given at 7 mA and 75 °C; check the datasheet CTR curve at your actual IF.

### 11.3 Isolation layout

- The optocoupler straddles the barrier. Its package creepage and clearance must meet the barrier requirement, because a slot does not increase a component's own creepage.
- Cut a slot under the body to raise board creepage between the pin rows, and keep pads and tracks on each side at full barrier spacing.

---

## 12. Silkscreen and documentation

Silkscreen on every mains board:

- A dashed barrier line along the HV/LV boundary.
- The IEC 60417-5036 "dangerous voltage" symbol on the mains side.
- L, N and PE labels at the terminals.
- Fuse markings at each fuse, for example "T2.5A H 250V".

Write into the design notes and fabrication drawing:

- The product standard assumed, and that a test lab must confirm compliance.
- Per barrier: insulation type, OVC, PD, MG, required clearance and creepage.
- Laminate CTI (if MG I or II values were used), maximum altitude (2000 m unless corrected), slot widths, coating type.
- Fuse type, rating and breaking capacity; relay and optocoupler part numbers, noting that substitutes must meet the same insulation ratings.

---

## 13. Worked example: relay output board for a wash bay

Conditions: hard-wired into the building supply (OVC III), wet location (PD3), FR-4 (MG IIIa), 230 VAC loads up to 5 A, 24 V SELV logic.

| Item | Value |
|---|---|
| Reinforced clearance, mains to SELV | 5.5 mm |
| Reinforced creepage at PD3 | 8.0 mm |
| Basic clearance / creepage, mains to PE | 3.0 mm / 4.0 mm |
| Slot width at PD3 | at least 1.5 mm |
| Contact tracks, 5 A, 1 oz, 20 °C | about 2.8 mm |

- An Omron G5Q has 6.4 mm coil-to-contact creepage and is rated at PD2, so it does not meet 8.0 mm at PD3. Either keep the board at PD2 with the enclosure (then 5.5 mm clearance and creepage apply, which the G5Q meets), or choose a relay with at least 8 mm creepage, such as the G5RL, and confirm its clearance and pollution-degree rating in the datasheet.
- A Type 1 coating would allow PD1 creepage under the coating, but only with a qualified process, and clearance stays at 5.5 mm.
- Fuse in L first, 275 VRMS MOV after it, snubbers from section 10.2 checked for leakage.

---

## 14. Mains-board checklist

**Before routing**

- [ ] Product standard identified; user told that certification needs the standard and a test lab.
- [ ] OVC, PD, MG and altitude chosen and written down.
- [ ] Insulation type assigned to every barrier.

**Spacing**

- [ ] Clearance from section 5, using the larger value where sources disagree.
- [ ] Creepage from section 6, never less than clearance.
- [ ] Wet or condensing location treated as PD3 unless the enclosure or a qualified coating keeps it at PD2.
- [ ] Barrier kept clear on every layer, including pours, stitching vias and plated holes.
- [ ] Only isolation parts straddle the barrier; their own ratings meet the barrier.
- [ ] Slots at least 1.0 mm (PD2) or 1.5 mm (PD3) wide where used.

**Parts and protection**

- [ ] Fuse in L, first, H type, time-lag for inrush loads, derated to 75% (holder 60%).
- [ ] MOV 275 VRMS after the fuse, or a TMOV.
- [ ] Relays meet 5.5 mm clearance, 6.4–8 mm creepage, 6–10 kV impulse for reinforced barriers; PCB spacing matches.
- [ ] Coil suppression fitted; diode or TVS rated correctly.
- [ ] RC snubber leakage checked against the smallest load.
- [ ] Y capacitors of the right class across barriers; no X2 across a barrier.
- [ ] Optocoupler CTR derated to 40–50% of the minimum bin.

**DC side**

- [ ] Fuse before TVS; VRWM above max input; VC below downstream absolute maximum; damping electrolytic on hot-plugged inputs.
- [ ] Reverse-polarity method suits the current; inrush I²t at or below 20% of fuse melting I²t.
- [ ] ESD/surge parts at each connector; levels checked against IEC 61000-6-2 or the product standard.

**KiCad and documentation**

- [ ] `Mains` net class, clearance and creepage rules, barrier rule area on all copper layers, slots on Edge.Cuts; DRC clean.
- [ ] Silkscreen: barrier line, IEC 60417-5036 symbol, L/N/PE, fuse markings; design notes list the section 12 assumptions.

---

## Sources

- https://resources.altium.com/p/pcb-trace-width-vs-current-table-high-voltage-design
- https://www.protoexpress.com/blog/high-voltage-circuit-boards/
- https://smps.us/pcb-calculator.html
- https://www.ti.com/lit/pdf/slvae57
- https://ti.com/lit/pdf/sszt363
- https://fscdn.rohm.com/en/products/databook/applinote/discrete/diodes/selection_method_and_usage_of_tvs_diodes_an-e.pdf
- https://www.digikey.gr/en/products/detail/littelfuse-inc/SMBJ33A/286006
- https://www-cce.cldnet.analog.com/media/en/technical-documentation/application-notes/an88f.pdf
- https://www.ti.com/lit/pdf/slta021
- https://info.littelfuse.com/hubfs/Fuseology%20Design%20Guide.pdf
- https://passive-components.eu/pptc-resettable-fuses-fundaments-and-applications/?amp=1
- https://www.farnell.com/datasheets/2349118.pdf
- https://www.prelectronics.com/filearkiv/pdf-ftp/certificates/emc/3225_emc_data.pdf
- https://www.ti.com/lit/pdf/SLUP421
- https://ti.com/lit/pdf/sluaar5
- https://www.ti.com.cn/document-viewer/cn/lit/html/SDAA268/GUID-23870099-E956-4237-82CB-24DAEF405CE8
- https://www.analog.com/en/resources/technical-articles/comparative-tracking-index-and-working-voltage.html
- https://www.we-online.com/files/pdf1/creepage-and-clearance-of-connector.pdf
- https://www.xppower.com/Portals/0/trainingslides/SafetyBasics-Module15.pdf
- https://pcbdesign.smps.us/creepage.html
- https://www.mouser.in/en/new/omron-electronics/omron-g5q/
- https://www.mouser.in/en/new/omron-electronics/omron-g5rl-relays/
- https://www.ia.omron.com/support/faq/answer/36/faq02804/index.html
- https://www.littelfuse.com/%7E/media/electronics_technical/application_notes/varistors/littelfuse_the_abcs_of_movs_application_note.pdf
- https://www.we-online.com/components/media/o724730v410%20WE_eiSos_Infoblatt_Capacitors_RZ.pdf
- https://electrical.theiet.org/media/3021/wiring-matters-issue-91-july-2022.pdf (BS 7671 531.3.2 and 314.1(iv) on unwanted tripping; re-read October 2026)
- https://www.analog.com/en/resources/design-notes/industrial-digital-inputs-with-the-max22191.html
- https://www.vishay.com/docs/83706/applicationnote45.pdf
- https://www.we-online.com/components/media/o303314v410%20ANO006b%20EN.pdf
- https://www.te.com/en/products/relays-and-contactors/electromechanical-relays/intersection/relay-coil-suppression-dc-relays.html
- https://ti.com/lit/pdf/slva674
