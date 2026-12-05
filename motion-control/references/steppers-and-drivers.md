# Steppers and drivers

Use this file when a design moves something with a stepper motor: choosing the motor and driver, reading their datasheets, setting the current limit, wiring STEP/DIR/EN and TMC UART, laying out the driver, generating steps in firmware, and debugging missed steps, heat and noise. The short overview (types, driver table, Vref example) is in `electronics-fundamentals/references/motors-and-actuators.md` sections 4 and 11, and acceleration profiles, the real-time step recurrence and the TMC2209 register table are in `embedded-firmware/references/motor-control-firmware.md` section 3; this file goes deeper and does not repeat them. Steps per mm, torque and inertia sizing, homing and limit switches are in `motion-control/references/mechanics-homing-and-sizing.md`; hobby and bus servos in `motion-control/references/servos.md`; trace widths, copper and thermal vias in `pcb-design/references/power-and-thermal.md`; MCU pin rules in `microcontrollers/references/esp-family.md`, `microcontrollers/references/stm32.md` and `microcontrollers/references/rp2040-rp2350.md`. Numbers: `scripts/stepper_calc.py` (current and VREF, TMC IRUN, steps/mm, step rate, speed estimate). ADI-Trinamic UART, StallGuard, CoolStep and the step-generation firmware are in `motion-control/references/stepper-tmc-and-firmware.md`.

## Quick rules

- Set the current limit before the motor runs, from the formula of the exact driver: A4988 and DRV8825 formulas give the peak (full-scale) current, TMC22xx formulas give RMS. Peak = RMS × √2.
- Read the sense resistor on the board you have; module makers fit different values. Never copy a VREF number from another module.
- Keep the peak current at or below the motor's rated phase current unless the maker allows more (common practice); size the driver for that current with margin for heat.
- Give a 3.3 V MCU a 3.3 V logic supply on the driver: the A4988 needs VIH ≥ 0.7 × VDD, which is 3.5 V when VDD is 5 V.
- Wait out the wake time before the first STEP (A4988 1 ms, DRV8825 1.7 ms, DRV8434 up to 1.2 ms) and respect the minimum STEP high and low times (A4988 1 µs, DRV8825 1.9 µs, DRV8434 970 ns).
- Pull EN (active low on A4988, DRV8825 and TMC22xx) up to the logic rail with a resistor so the driver stays off while the MCU boots (common practice).
- Use a supply voltage well above the winding's I × R: torque at speed comes from voltage headroom against the winding inductance (Oriental Motor). Stay below the driver's maximum with margin for regeneration.
- Put a low-ESR bulk capacitor (100 µF or more for TMC22xx, per ADI) plus a 100 nF ceramic at every driver's motor supply; keep supply slopes below 1 V/µs (DRV8825 absolute maximum, TMC22xx layout notes).
- Never connect or disconnect a motor while the driver is powered (common practice).
- Accelerate through the resonance region near 200 full steps/s instead of dwelling there (Oriental Motor).
- Solder the driver's exposed pad to a ground plane with many thermal vias; above about 1 A RMS (TMC2208), 1.4 A RMS (TMC2209) or 1.6 A RMS (TMC2226) the thermal design decides whether the current is reachable.
- Route the sense resistors with short, wide connections to the driver's ground; keep the motor current return out of the logic ground.
- Count lost position: a two-phase stepper that stalls loses steps in multiples of four full steps; other counts point at missing or extra STEP pulses (Oriental Motor).
- TMC UART, StallGuard, CoolStep, DIAG / INDEX and step-generation firmware: `motion-control/references/stepper-tmc-and-firmware.md`.

## 1. Motor types and frame sizes

| Type | Construction | Step angle | Drive | Where it fits |
|---|---|---|---|---|
| Hybrid, bipolar 4-wire | Toothed rotor cups (50 teeth, 7.2° pitch) around a magnet, 8 stator poles | 1.8° (200 steps/rev); 0.9° high-resolution versions with 100 teeth | Two H-bridges with current chopping | 3D printers, CNC, positioning; the normal choice |
| Hybrid, 6- or 8-wire | As above with centre taps or split windings | 1.8° / 0.9° | Bipolar (series or half winding) or unipolar | Older and industrial motors |
| Can-stack (permanent magnet) | Stamped claw poles, magnet rotor | Typically 7.5° to 18° (common practice) | Bipolar or unipolar | Low cost, low precision: valves, gauges, small mechanisms |
| Geared PM (28BYJ-48 class) | Can-stack motor with a plastic reduction gearbox, 5 wires (unipolar) | Output angle per step depends on the gear ratio: take it from the maker's datasheet or measure it | ULN2003A low-side switches | Toys, blinds, slow indicators; backlash and low speed |

Hybrid construction and step angles are from Oriental Motor's stepper basics page; step accuracy is ±3 arcmin (0.05°) and does not accumulate from step to step.

Bipolar versus unipolar: a unipolar drive energises half of each winding at a time, so the same copper gives less low-speed torque than a bipolar drive of the whole winding (common practice). A 6-wire motor runs bipolar with the centre taps left open (series: more torque at low speed, more inductance) or between a centre tap and one end (half winding: less inductance, better at speed) (common practice).

Frame size: the NEMA number names the mounting-face size in tenths of an inch (NEMA ICS 16; unverified: the standard was not read). Makers state the real size; a NEMA 17 body is 42 × 42 mm in StepperOnline's 17HS19-2004S1 data. Within a frame size, body length sets most of the torque (common practice).

## 2. Reading a motor datasheet and finding the coils

### 2.1 The numbers that matter

Worked example: StepperOnline 17HS19-2004S1 (product page): 1.8°, 2.0 A per phase, 1.6 Ω, 3.0 mH ± 20 % at 1 kHz, 59 N·cm holding torque, 4 leads, 42 × 42 × 48 mm, class B insulation. Rotor inertia and detent torque are not listed for this motor; other makers list them.

| Parameter | Meaning | How to use it |
|---|---|---|
| Rated current per phase | Current the motor is specified at (holding torque measured at it) | Upper limit for the driver's peak current setting (common practice) |
| Phase resistance R | DC resistance of one winding | I × R = voltage needed at standstill: 2.0 A × 1.6 Ω = 3.2 V (computed); choose a supply many times higher |
| Phase inductance L | Sets how fast the current can change | Main limit on speed (section 7); time constant L/R = 3.0 mH / 1.6 Ω = 1.9 ms (computed) |
| Holding torque | Torque at standstill with rated current in the windings (Oriental Motor) | Not the torque available while moving; use the pull-out curve |
| Detent torque | Torque with no current, from the magnet | Holds lightly when the driver is off; adds to cogging |
| Rotor inertia | Moment of inertia of the rotor, g·cm² | Inertia ratio and acceleration torque (mechanics file) |
| Pull-out torque curve | Torque available while running, for a stated driver, voltage and microstep setting | The sizing curve; only valid with the stated driver and voltage |

Oriental Motor defines the speed–torque curve regions: the start/stop region (start, stop and reverse without ramps, roughly up to 1000 pulses/s for most motors at no load), pull-in torque and pull-out torque. Above about 2 × rated current the iron saturates and torque stops rising; near 10 × the rotor magnet can be demagnetised. Class B insulation tolerates 130 °C inside, so keep the case at 100 °C or less (all Oriental Motor).

### 2.2 Finding the coil pairs

1. Measure resistance between every pair of leads. Two leads with a few ohms between them are one coil; leads of different coils read open (common practice). A 4-wire motor gives two pairs.
2. With 6 wires, each coil has three leads: end to end reads twice the end-to-centre value. The centre tap is the lead with the lower reading to both others.
3. Without a meter: short two leads and turn the shaft by hand; if it becomes harder to turn, the two leads belong to one coil (common practice).
4. Connect one coil to A1/A2 (or 1A/1B) and the other to B1/B2. Polarity within a coil only sets direction: swapping the two leads of one coil reverses the motor.
5. Colour codes differ between makers and even between models of one maker: StepperOnline warns that its 17HE19-2004S and 17HS19-2004S1 have different wiring sequences. Measure, do not trust colours.

## 3. How a chopper driver works

### 3.1 Constant-current chopping

A stepper winding is an inductor with a small resistance, driven from a supply many times higher than I × R. The driver switches the H-bridge on; current rises at about (V − I × R − back-EMF) / L until the voltage across the sense resistor reaches the reference; then the bridge decays the current for a fixed off-time (A4988: about 30 µs with ROSC tied to VDD or GND, or ROSC / 825 µs with a resistor; DRV8434: 7, 16, 24 or 32 µs by pin) or until the next fixed-frequency cycle (DRV8825: 30 kHz; DRV8833: 50 kHz), and repeats. A blanking time after each turn-on ignores the switching spike: A4988 1 µs typical, DRV8825 3.75 µs in the text and 4 µs in the table, DRV8833 3.75 µs. Blanking also sets the minimum on-time, and so the smallest current the chopper can regulate.

| Decay | Bridge state in the off-time | Effect |
|---|---|---|
| Slow | Winding shorted through both low-side (or high-side) switches | Small ripple, quiet; falling current is tracked badly at speed, distorting the sine |
| Fast | Bridge reversed, energy returns to the supply | Follows falling current quickly; larger ripple and supply pumping |
| Mixed | Fast for part of the off-time, then slow | The usual compromise |

Per driver: A4988 mixed decay runs fast decay for 31.25 % of tOFF. ROSC tied to VDD gives automatic mixed decay (slow decay in full step); ROSC to GND forces mixed decay always, which Allegro recommends only for very slow microstepping that misses steps. DRV8825 selects decay with the DECAY pin: low = slow, open = mixed (default through internal resistors), high = fast; mixed decay applies only while the current is falling. DRV8434 adds "smart tune" modes (Dynamic Decay, Ripple Control) that adjust decay automatically; DECAY1 left open selects Dynamic Decay. DRV8833 regulates (if a sense resistor is fitted) in slow decay only.

### 3.2 Microstepping and the real torque per microstep

The translator sets each phase's current to a point on a sine table: phase A = I × cos θ, phase B = I × sin θ. In the A4988 table both phases sit at 70.71 % of the trip current at the 45° position, so the current vector stays at 100 % at every microstep; the DRV8825 runs full step at 71 %. The DRV8434 offers both a 71 % and a 100 % full-step mode.

Two consequences:

- Torque. Oriental Motor notes that microstepping typically gives about 30 % less torque. The current profile explains it: full step with both phases at 100 % gives a 141 % current vector, the sine gives 100 % (computed from the tables above). Compare drivers and modes at the same vector, not the same per-phase number.
- Incremental torque. A hybrid stepper's restoring torque is roughly sinusoidal in rotor displacement, one electrical cycle per four full steps. One microstep of 1/n full step moves the magnetic target by 90°/n electrical, so it produces only about sin(90°/n) of holding torque against a load (computed; common practice):

| Microsteps | sin(90°/n) | 59 N·cm motor: largest load that still moves one microstep (computed) |
|---|---|---|
| 2 | 0.707 | 41.7 N·cm |
| 4 | 0.383 | 22.6 N·cm |
| 8 | 0.195 | 11.5 N·cm |
| 16 | 0.098 | 5.8 N·cm |
| 32 | 0.049 | 2.9 N·cm |
| 256 | 0.0061 | 0.36 N·cm |

Microstepping makes motion smooth and quiet; it does not make positioning more accurate under load. Static friction or load larger than the incremental torque makes the rotor wait several microsteps and then jump.

### 3.3 StealthChop and SpreadCycle (ADI-Trinamic)

- SpreadCycle is cycle-by-cycle current control with hysteresis decay: good dynamic response and high-speed torque; audible at low speed.
- StealthChop (StealthChop2 on TMC22xx) is voltage-mode PWM regulated to the target current: almost silent at standstill and low speed. On TMC2208/2209/2226, TPWMTHRS (0x13) sets the velocity above which the driver switches to SpreadCycle; the SPREAD pin (TMC2209, TMC2226, TMC2224) or `en_SpreadCycle` (GCONF bit 2) selects the mode.
- StealthChop tunes itself after power-up: AT#1 needs standstill at the run current for more than 130 ms; AT#2 needs motion at a speed with real back-EMF, typically 60–300 rpm, for up to about 400 full steps. Changing VS or VREF invalidates the result. Make a short move before trusting StealthChop current or StallGuard4 readings (TMC2209 datasheet section 6).
- Lower current limit in StealthChop: I ≈ tBLANK × fPWM × VM / RCOIL. ADI's example gives 225 mA for a 5 Ω coil at 24 V; keep IRUN at 8 or more and use `vsense` = 1 for small currents.

## 4. Driver comparison

| Driver | VM | Current | Microsteps | Interface | Current setting | Package | LCSC |
|---|---|---|---|---|---|---|---|
| A4988 | 8–35 V (35 V absolute maximum) | ±2 A absolute maximum output | Full to 1/16 (MS1–MS3) | STEP/DIR | VREF / (8 × RS), VREF 0–4 V | QFN-28 5 × 5 mm (A4988SETTR-T) | C38437 |
| DRV8825 | 8.2–45 V (47 V abs.) | 2.5 A at 24 V, 25 °C with heat sinking; RMS ≈ 0.7 × full scale | Full to 1/32 (MODE0–2) | STEP/DIR | VREF / (5 × RSENSE), VREF 1–3.5 V | HTSSOP-28 PowerPAD | check stock |
| DRV8434 | 4.5–48 V (50 V abs.) | 2.5 A full scale, 1.8 A RMS | Full to 1/256 (tri/quad-level M0, M1) | STEP/DIR | VREF / 1.32 V/A, integrated sensing, VREF 0.05–3.3 V | HTSSOP-28, VQFN-24 | check stock |
| DRV8833 | 2.7–10.8 V | 1.5 A RMS, 2 A peak per bridge (PWP, RTY) | None: firmware drives IN1–IN4 | PWM inputs | Optional chopping at 0.2 V / RSENSE | HTSSOP-16 (DRV8833PWPR) | C50506 |
| TMC2208 | 4.75–36 V | 1.4 A RMS, 2 A peak | 2, 4, 8, 16 by pins; up to 256 by UART | STEP/DIR + UART (address fixed 0) | VREF or UART; no StallGuard | QFN-28 | check stock |
| TMC2209 | 4.75–29 V | 2 A RMS, 2.8 A peak | 8, 16, 32, 64 by pins; up to 256 by UART | STEP/DIR + UART (addresses 0–3) | VREF or UART; StallGuard4, CoolStep | QFN-28 5 × 5 mm (TMC2209-LA-T, reel) | C2150710 (the tray part TMC2209-LA, C465949, showed "not available" on 10 October 2026) |
| TMC2226 | 4.75–29 V | 2 A RMS, 2.8 A peak | As TMC2209 | As TMC2209 | As TMC2209 | HTSSOP-28 | check stock |
| TMC2130 | 4.75–46 V | 1.2 A RMS (QFN), 1.4 A RMS (TQFP), 2.5 A short peak | Up to 256 | SPI + STEP/DIR | SPI; StallGuard2, CoolStep, DcStep | QFN-36 5 × 6 mm, TQFP-48 | check stock |
| TMC5160 | 8–60 V | External N-MOSFETs: "several 10 A" per ADI | Up to 256 | SPI, UART, STEP/DIR, internal ramp generator | Sense resistors + global scaler; StallGuard2, CoolStep, encoder input | TQFP-48, QFN 8 × 8 mm | check stock |
| ULN2003A | 50 V | 500 mA per channel, −2.5 A total emitter current | — (firmware sequence) | 7 Darlington inputs, 3.3 V or 5 V logic | None (unipolar coils) | SOIC-16 (ULN2003ADR) and others | C7512 |

ADI lists the TMC2130, TMC2208, TMC2209, TMC2225, TMC2226 and TMC5160 as "recommended for new designs" (product pages, October 2026). TI's orderable addendum (July 2026) lists DRV8833PW and DRV8833RTYT as obsolete while DRV8833PWR, DRV8833PWPR and DRV8833RTYR are active. Check stock and status before ordering.

Choice: TMC2209 for quiet printers and anything that wants UART diagnostics or sensorless homing; DRV8434 for 24–48 V machines with simple STEP/DIR and accurate current without sense resistors; A4988 or DRV8825 for cheap, well-known modules; TMC5160 when the motor needs more than about 2 A RMS or the MCU should hand the ramps to the driver; ULN2003A only for small unipolar motors.

## 5. Setting the current

### 5.1 Formulas exactly as the datasheets give them

| Driver | Formula | What the result is | Range of VREF |
|---|---|---|---|
| A4988 | ITripMAX = VREF / (8 × RS) | Peak trip current (100 % table point); full step 70.71 % per phase | 0–4 V recommended; SENSEx must stay within ±0.5 V |
| DRV8825 | I_FS = VREF / (5 × R_SENSE) (internal gain 5 V/V) | Full-scale current; RMS ≈ 0.7 × I_FS | 1–3.5 V (0–1 V works with reduced accuracy); 4 V absolute maximum |
| DRV8434 | I_FS = VREF / K_V, K_V = 1.32 V/A (1.254–1.386 V/A) | Full-scale current, ±4 % at 1–2.5 A | 0.05–3.3 V |
| DRV8833 | R_SENSE = 0.2 V / I_CHOP (trip 160–240 mV) | Chopping limit per bridge | — |
| TMC2208/2209/2226 | I_RMS = (CS + 1) / 32 × (VREF / 2.5 V) × V_FS / (R_SENSE + 20 mΩ) / √2 | RMS coil current; CS = IRUN (0–31) | 0–2.5 V; above 2.5 V acts as 2.5 V (AN-047) |

The TMC row is the TMC21xx/22xx family formula as printed in the TMC2100 datasheet chapter 8 (whose table it reproduces); the TMC22xx datasheets give it in chapter 9 ("Motor Current Control"), and V_FS = 0.325 V (vsense = 0) or 0.180 V (vsense = 1) plus the 20 mΩ term are unverified for those parts (chapter 9 lies past what could be read). The (CS + 1)/32 scaling is the documented IRUN/IHOLD range. Check chapter 9 of the exact datasheet before committing a sense resistor.

### 5.2 Worked examples (computed; `scripts/stepper_calc.py current ...`)

| Case | Inputs | Result |
|---|---|---|
| A4988 module, motor 1.2 A, run at 1.0 A peak | RS read as R068 = 0.068 Ω | VREF = 8 × 0.068 × 1.0 = 0.544 V |
| DRV8825 module, 1.0 A full scale | R_SENSE 0.1 Ω | VREF = 5 × 0.1 × 1.0 = 0.50 V: below 1 V, so reduced accuracy; a 0.2 Ω resistor gives 1.0 V |
| DRV8434, 1.2 A full scale | — | VREF = 1.2 × 1.32 = 1.58 V |
| TMC2209 standalone, 0.8 A RMS | R_SENSE 0.11 Ω, vsense 0 | Full scale 0.325 / 0.13 / √2 = 1.77 A RMS at 2.5 V; VREF = 2.5 × 0.8 / 1.77 = 1.13 V |
| TMC2209 UART, 0.8 A RMS, hold 0.4 A | R_SENSE 0.11 Ω | vsense 0 would give CS 13; vsense 1 gives IRUN 25 (0.80 A RMS) and IHOLD 12 (0.40 A RMS); IHOLD_IRUN = 0x0000190C |

### 5.3 Measuring and setting VREF

1. Power the logic and motor supply with the motor disconnected or idle and EN asserted as in normal use (common practice).
2. Measure between the VREF test point or trimmer wiper and the driver's ground, not the MCU ground at the other end of a cable.
3. Turn the trimmer with an insulated screwdriver; a metal screwdriver can short the wiper to a neighbouring pin.
4. Run the motor, then check the driver and motor temperature after 10 minutes at the worst duty. Lower the current if the driver approaches thermal shutdown (A4988 165 °C, DRV8825 150–180 °C, TMC2209 over-temperature 143–157 °C by OTTRIM, pre-warning 120 °C).
5. For a TMC driver in UART mode, set GCONF `I_scale_analog` = 0 to use the internal reference and ignore the trimmer, or keep 1 and treat VREF as a global scale.

## 6. STEP, DIR and EN: timing and logic levels

| Driver | STEP high / low min | Max STEP rate | DIR / mode setup and hold | Wake to first STEP | VIH min / VIL max | Enable |
|---|---|---|---|---|---|---|
| A4988 | 1 µs / 1 µs | 500 kHz (computed from the pulse times) | 200 ns / 200 ns | 1 ms after SLEEP high (charge pump) | 0.7 × VDD / 0.3 × VDD; VDD 3–5.5 V | ENABLE high = outputs off; translator keeps counting |
| DRV8825 | 1.9 µs / 1.9 µs | 250 kHz | 650 ns / 650 ns; 650 ns from nENBL | 1.7 ms after nSLEEP high | 2.2 V / 0.7 V | nENBL high = bridges off, STEP ignored |
| DRV8434 | 970 ns / 970 ns | 500 kHz | 200 ns / 200 ns | 0.8–1.2 ms after nSLEEP high | 1.5 V / 0.6 V | ENABLE pin also selects latched or retry fault response |
| TMC22xx | Not checked (datasheet chapter 13); use ≥ 1 µs high and low (common practice) | — | Use ≥ 1 µs DIR setup (common practice) | — | Set by VCC_IO (3.3–5 V) | ENN high = power stage off, outputs float |

Rules:

- Change DIR only while STEP is low and wait the setup time before the next rising edge.
- Keep STEP pulses well inside the limits: a 2–5 µs high time suits every driver here and is still short against a 20 µs period at 50 kHz (common practice).
- Tie RESET and SLEEP high on A4988 modules if unused (RESET low ignores STEP; SLEEP low turns everything off). DRV8825 needs both nSLEEP and nRESET high.
- DRV8825 and DRV8434 inputs have internal pull-downs (DRV8825 about 100 kΩ, nSLEEP 1 MΩ): an open DIR reads low.
- After a DRV8825 over-current trip (3 A typical, 3 µs deglitch) the bridge stays off until nRESET or a supply cycle; DRV8434 can latch or retry every 4 ms depending on ENABLE.

## 7. Speed limits, resonance and why voltage helps

### 7.1 Inductance and supply voltage

Torque is proportional to current, and current can only change at about V / L. At low speed the chopper reaches the set current every step; as the step rate rises, the time per step shrinks below what the inductance needs, the current stops reaching its set value, and torque falls. Oriental Motor puts it as the L/R time constant (63 % of final current after one time constant) and recommends a higher driver voltage relative to the motor's rated voltage for better high-speed torque. Back-EMF, which rises with speed, eats further into the voltage available.

Estimate (`scripts/stepper_calc.py max-speed`): in full step each phase reverses every two full steps; a swing of 2 × I through L at about (V − I × R) takes 2 × L × I / (V − I × R); asking that to fit into one full-step period gives f ≈ (V − I × R) / (2 × L × I) full steps/s. It ignores back-EMF and load, so treat it as a corner speed for comparing voltages and motors and take the real limit from the maker's pull-out curve.

17HS19-2004S1 at 1.5 A (computed estimates):

| Supply | Estimated corner | rpm (200 steps/rev) |
|---|---|---|
| 12 V | (12 − 2.4) / (2 × 0.003 × 1.5) = 1067 steps/s | 320 |
| 24 V | 2400 steps/s | 720 |
| 36 V (DRV8825, DRV8434 only) | 3733 steps/s | 1120 |

### 7.2 Resonance

Oriental Motor places the main resonance of two-phase motors around 200 full steps/s (about 60 rpm at 1.8°), where overshoot and missed steps rise sharply; load inertia shifts it. Remedies: start above it or accelerate through it quickly, use finer microsteps, a properly sized motor and load, or a mechanical damper. StealthChop and microstepping reduce the excitation; mid-band instability at higher speed is a separate effect that SpreadCycle and higher supply voltage usually help (common practice).

## 8. Supply design

- Bulk capacitance: TI's DRV8825 datasheet ties the size to the supply type, acceptable ripple, wiring inductance, motor current and braking method, shows 100 µF in its typical application and asks for system testing; ADI asks for at least 100 µF low-ESR near each TMC22xx. Add 100 nF ceramic at every VM / VS pin.
- Supply slope: the DRV8825 absolute maximum limits the VM ramp to 1 V/µs and ADI asks the TMC22xx supply to stay below 1 V/µs. A long cable to a ceramic-only input can ring far above the supply when plugged in; an electrolytic at the input damps it (common practice).
- Regeneration: a decelerating motor drives current back into the supply. TI notes that too little bulk capacitance turns regeneration into supply swings. A bench supply or a diode-fed rail cannot absorb it, so the voltage climbs. Limit deceleration, add capacitance, and fit a TVS or a brake chopper on large axes (common practice).
- Margin: the A4988's absolute maximum (35 V) equals the top of its operating range, the DRV8825 has 2 V (45 V operating, 47 V absolute) and the DRV8434 2 V (48 / 50 V). Run 24 V on these parts, not their maximum (computed from the datasheet limits).
- TVS choice (common practice): unidirectional, standoff voltage above the highest supply including tolerance, clamping voltage at the expected surge current below the driver's absolute maximum.
- Logic supply: feed the MCU from its own regulator so motor inrush and regeneration do not reset it (`electronics-fundamentals/references/motors-and-actuators.md` section 11).
- Hot-plugging: none of the datasheets read here covers connecting a motor under power. Interrupting a winding current forces the inductance to drive the output pins outside their ratings; disconnect power first (common practice).

## 10. PCB layout

- Sense resistors: next to the sense pins (BRA/BRB, SENSE1/2, ISENA/B), with short, wide connections to the driver's ground pin; ADI calls for low-inductance SMD parts such as 1206, 0.5 W. Take the sense trace from the resistor pad itself (Kelvin), not from a shared ground path (common practice). Dissipation P = I_RMS² × R: 1.5 A RMS in 0.11 Ω is 0.25 W (computed).
- Power loop: the VM / VS ceramic and bulk capacitor, the supply pins and the driver ground form the switching loop: keep it small, on one layer, with the ground plane underneath (common practice).
- Ground: Allegro asks for a heavy ground plane, a star point under the A4988 at the pad, and its GND pins 3 and 18 tied to the pad (they are fused internally for heat). Bring the motor supply return straight to the supply; join logic ground at one point (`pcb-design/references/power-and-thermal.md` section 8.1).
- Thermal pad: solder the exposed pad (A4988 QFN, DRV8825/DRV8434 PowerPAD, TMC QFN/HTSSOP) to a ground plane with as many vias as fit. TI: heatsinking improves quickly up to about 20 cm² of copper for the DRV8825, then levels off. Allegro gives RθJA 32 °C/W for the A4988 on a JEDEC four-layer board: 1 W of loss is a 32 °C rise above ambient (computed); two-layer modules do worse.
- Dissipation estimate (DRV8825): P ≈ 4 × RDS(on) × I_RMS². At 1.5 A full scale (I_RMS ≈ 1.05 A) and 0.25 Ω at 85 °C: 1.1 W (computed). RDS(on) rises about 50 % per 100 °C on TMC drivers (ADI), so check at temperature.
- Charge pump and regulator capacitors at the pins: A4988 0.1 µF CP1–CP2 and VCP–VBB, 0.22 µF VREG; DRV8825 0.01 µF 50 V CP1–CP2, 0.1 µF 16 V VCP–VMA (with 1 MΩ), 0.47 µF V3P3OUT; TMC2209 22 nF 50 V CPI–CPO, 100 nF VCP–VS, 2.2–4.7 µF 5VOUT.
- EMC on long motor cables (ADI TMC2209 section 3.7): 100 pF–1 nF (470 pF / 100 V example) from each output to ground, ferrites, and a varistor on the supply.
- Keep STEP and DIR traces away from the motor outputs; add a series resistor (22–100 Ω) at the MCU end of long STEP lines to slow edges (common practice).

## 11. Wiring tables

### 11.1 Arduino Uno, CNC-shield style (GRBL 1.1 pin map)

| Signal | Uno pin (port) | Driver pin |
|---|---|---|
| X STEP / Y STEP / Z STEP | D2 / D3 / D4 (PD2–PD4) | STEP |
| X DIR / Y DIR / Z DIR | D5 / D6 / D7 (PD5–PD7) | DIR |
| Stepper enable, all axes | D8 (PB0) | EN (active low) |
| X / Y limit | D9 / D10 (PB1 / PB2) | Switch to GND (mechanics file section 4) |
| Z limit | D11 (PB3), or D12 with variable spindle | Switch to GND |
| Probe | A5 (PC5) | Probe contact |
| Reset / feed hold / cycle start | A0 / A1 / A2 | Panel buttons |
| 5 V | 5 V | VDD (logic) of A4988 / DRV8825 / VCC_IO of TMC |
| GND | GND | GND (logic) |

Motor supply goes straight to each driver's VMOT / VS with its own bulk capacitor; the Uno never carries motor current.

### 11.2 ESP32 and ESP32-S3 (ESP-IDF or Arduino), TMC2209 in UART mode

| Signal | ESP32 (WROOM) | ESP32-S3 | TMC2209 pin (QFN) |
|---|---|---|---|
| STEP | GPIO25 | GPIO4 | STEP (16) |
| DIR | GPIO26 | GPIO5 | DIR (19) |
| EN, 10 kΩ pull-up to 3V3 | GPIO27 | GPIO6 | ENN (2) |
| UART TX through 1 kΩ | GPIO32 (UART2 via GPIO matrix) | GPIO17 (UART1) | PDN_UART (14) |
| UART RX direct | GPIO33 | GPIO18 | PDN_UART (14) |
| DIAG (StallGuard) | GPIO35 (input-only, no internal pull) | GPIO15 | DIAG (11) |
| Endstop, 10 kΩ pull-up | GPIO34 (input-only: external pull-up) | GPIO7 | — |
| Address | — | — | MS1_AD0 (9), MS2_AD1 (10) to GND or VCC_IO |
| 3V3 | 3V3 | 3V3 | VCC_IO (15) |

Avoid strapping, flash and PSRAM pins (ESP32: GPIO0, 2, 5, 12, 15 strapping, GPIO6–11 flash, GPIO16/17 on WROVER; ESP32-S3: GPIO0, 3, 45, 46): `microcontrollers/references/esp-family.md` section 3. For STEP use FastAccelStepper (MCPWM/PCNT or RMT) or the RMT/MCPWM peripheral directly.

### 11.3 STM32 (HAL)

| Signal | STM32 | Driver |
|---|---|---|
| STEP | A TIMx_CHy pin in alternate-function mode (from the datasheet AF table or CubeMX) | STEP |
| DIR, EN | Any GPIO, push-pull; EN with external pull-up | DIR, EN |
| UART to TMC | USART1 TX PA9 through 1 kΩ, RX PA10 direct (F1/F4 pinout), or TX alone in single-wire half-duplex mode (`HAL_HalfDuplex_Init`) with the 1 kΩ kept | PDN_UART |
| DIAG, endstops | GPIO with EXTI, pull-up; check the pin is 5 V tolerant (FT) before using 5 V sensors | DIAG, switches |
| Logic level | 3.3 V | VCC_IO 3.3 V, A4988 VDD 3.3 V |

### 11.4 RP2040 / RP2350 (Pico SDK)

| Signal | Pico GPIO | Driver |
|---|---|---|
| STEP | GP2 (PIO or PWM) | STEP |
| DIR | GP3 | DIR |
| EN, pull-up | GP4 | EN |
| Endstop | GP5 (pull-up) | — |
| DIAG | GP6 | DIAG |
| UART0 TX through 1 kΩ / RX | GP0 / GP1 | PDN_UART |
| 3V3 | 3V3(OUT) | VCC_IO |

RP2040 GPIOs are not 5 V tolerant: run VCC_IO and every sensor at 3.3 V (`microcontrollers/references/rp2040-rp2350.md` section 7).

## 13. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Motor buzzes or shakes, does not turn | Coils mis-paired (A and B mixed) or one coil open | Find pairs by resistance (section 2.2); check connector crimps |
| Turns the wrong way | One coil reversed or DIR polarity | Swap the two leads of one coil or invert DIR in firmware |
| Nothing happens with a 3.3 V MCU and an A4988 on 5 V VDD | VIH 0.7 × VDD = 3.5 V not reached | Power the A4988 VDD from 3.3 V |
| First steps after enable or wake are lost | Wake time not respected | Wait 1 ms (A4988), 1.7 ms (DRV8825), 1.2 ms (DRV8434) |
| Random lost steps at high step rate | STEP pulse shorter than the driver minimum, or noise on STEP | 2–5 µs pulses; series resistor and short STEP traces |
| Stalls when accelerating | Pull-out torque at that speed exceeded; supply too low | Lower acceleration, raise supply voltage, check `max-speed` estimate |
| Rough running and lost steps near 60 rpm | Resonance (about 200 full steps/s) | Accelerate through it; finer microsteps; StealthChop; damper |
| Position lost by multiples of 4 full steps | Mechanical stall | Torque margin, acceleration, binding |
| Position lost by other amounts | Missing or extra STEP pulses, DIR timing | Scope STEP/DIR; check setup times and ground |
| Driver shuts down after minutes | Over-temperature: current too high, poor copper | Lower current, standstill reduction (IHOLD, TPOWERDOWN), vias and copper |
| Motor case above 100 °C | Current above what the motor dissipates | Reduce current; class B motors need the case ≤ 100 °C (Oriental Motor) |
| Motor twitches at power-up or MCU reset | EN floating while the MCU boots | Pull-up on EN, enable only after configuration |
| DRV8825 stops and nFAULT low | Over-current (3 A typical) latched | Find the short; pulse nRESET or cycle VM |
| Driver dies when the supply is plugged in | Supply overshoot on a ceramic-only input with long leads | Electrolytic bulk capacitor at the input; TVS |
| Supply rises and the board resets during fast stops | Regeneration into a supply that cannot sink current | Slower deceleration, more capacitance, TVS or brake circuit |
| High-pitched whine at standstill | Chopper frequency audible in SpreadCycle | StealthChop, standstill current reduction |

## Corrections to common advice

- "Set VREF to the motor's rated current with any formula." The A4988 and DRV8825 formulas give the peak (trip, full-scale) current; the TMC22xx formula gives RMS. A TMC VREF copied into an A4988 calculation is wrong by √2 and by a different constant (A4988, DRV8825 and TMC datasheets).
- "VREF = I × 8 × 0.1 for every A4988 board." The 0.1 Ω value is a module choice, not part of the chip; read the resistor (Allegro gives only the formula).
- "Any A4988 works with 3.3 V logic." VIH is 0.7 × VDD, so a 5 V VDD needs 3.5 V inputs; power VDD from 3.3 V (A4988 datasheet).
- "Microstepping makes the axis more accurate." It makes motion smoother; a single microstep produces only about sin(90°/n) of holding torque, so under load the rotor lags several microsteps (computed). Full-step accuracy is ±3 arcmin and does not accumulate (Oriental Motor).
- "Microstepping costs 30 % torque, so run full step." Full step with both phases at 100 % uses a 141 % current vector; at the same vector the torque is the same, and drivers such as the DRV8434 offer a 100 % full-step mode (A4988 and DRV8434 step tables; Oriental Motor for the 30 % figure).
- "Run the driver at its maximum voltage for the most speed." The A4988's absolute maximum equals its highest operating voltage, and deceleration pumps the supply up; keep margin (A4988, DRV8825 and DRV8434 limits).
- "Higher supply voltage makes the motor run hotter." The chopper regulates the current, so standstill heating stays I² × R; the voltage buys speed (Oriental Motor). Chopping and iron losses do rise somewhat (common practice).
- "A stepper is safe to unplug while it is not moving." A powered driver holds current in the windings at standstill; disconnecting interrupts it (common practice; not covered by the datasheets read).

## Sources

- https://www.allegromicro.com/-/media/files/datasheets/a4988-datasheet.pdf
- https://www.ti.com/lit/ds/symlink/drv8825.pdf
- https://www.ti.com/lit/ds/symlink/drv8434.pdf
- https://www.ti.com/lit/ds/symlink/drv8833.pdf
- https://www.ti.com/lit/ds/symlink/uln2003a.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf (sections 1–6 read; chapters 8 onward not readable through the fetch tool)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2202_TMC2208_TMC2224_datasheet_rev1.14.pdf (sections 1–6)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2226_datasheet_rev1.10.pdf (sections 1–6)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2130_datasheet_rev1.16.pdf (sections 1–6)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2100_datasheet_rev1.13.pdf (chapters 7, 8 and 15: family current formula and VSRT)
- https://www.analog.com/en/resources/app-notes/an-047.html (TMC2224 VREF range, DIAG and INDEX outputs)
- https://www.analog.com/en/products/tmc2209.html
- https://www.analog.com/en/products/tmc2208.html
- https://www.analog.com/en/products/tmc2226.html
- https://www.analog.com/en/products/tmc2225.html
- https://www.analog.com/en/products/tmc2130.html
- https://www.analog.com/en/products/tmc5160.html
- https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html
- https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1
- https://www.lcsc.com/product-detail/C38437.html
- https://www.lcsc.com/product-detail/C465949.html
- https://www.lcsc.com/product-detail/C2150710.html
- https://www.lcsc.com/product-detail/C50506.html
- https://www.lcsc.com/product-detail/C7512.html
