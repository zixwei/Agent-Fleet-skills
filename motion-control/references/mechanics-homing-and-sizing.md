# Mechanics, homing and sizing

Use this file when a motion axis needs numbers or a reference point: steps per mm for belts, lead screws, racks and rotary stages; motor torque and inertia sizing with safety factors; acceleration limits; homing with mechanical, optical or Hall endstops or sensorless; limit-switch safety; and backlash. Motors and drivers are in `motion-control/references/steppers-and-drivers.md` (pull-out torque, speed estimate, StallGuard) and `motion-control/references/servos.md`; trapezoid and S-curve profiles, step timing and the Austin recurrence in `embedded-firmware/references/motor-control-firmware.md` section 3; input conditioning, Schmitt triggers and debouncing in `electronics-fundamentals/references/digital-interfaces.md` and `embedded-firmware/references/io-patterns.md`; slotted optical sensors in `peripherals/references/optical-and-light-sensors.md`; magnetic angle sensors in `peripherals/references/imu-and-motion.md`; ESD on cables that leave the board in `pcb-design/references/protection-and-mains-safety.md`. Numbers: `scripts/stepper_calc.py steps-per-mm`, `step-rate` and `max-speed`.

## Quick rules

- Steps per mm = full steps per rev × microsteps / travel per motor revolution; for a lead screw use the lead (pitch × starts), never the thread pitch alone.
- Size the motor against its pull-out torque at the highest speed of the move, at the supply voltage and driver you will use, not against holding torque (Oriental Motor).
- Required torque = (load torque + acceleration torque) × safety factor 1.5–2 (common practice); Oriental Motor asks for a load of 30–70 % of the available torque.
- Keep the load-to-rotor inertia ratio at or below 10:1, and at 1:1 to 3:1 for short, fast moves (Oriental Motor).
- Include the rotor's own inertia in the acceleration torque; for small loads it dominates.
- Do not cruise near 200 full steps/s on a two-phase stepper: that is the main resonance region (Oriental Motor).
- Wire limit switches normally closed (NC) to ground with a pull-up, so a broken wire reads as "triggered" (common practice).
- Filter endstop inputs with an RC and a Schmitt-trigger input; latch the first edge instead of debouncing it with a delay, because delay × speed is position error.
- Home in two passes: seek fast, back off, approach slowly, latch; bound every seek by distance and time.
- Treat hard limits as a safety layer that stops the drivers independently of the motion code; re-home after any hard-limit stop.
- A machine that can hurt someone needs a safety-rated stop that removes motor power, designed to the machine-safety standards (not covered here).
- Vertical axes fall or creep when the driver is disabled unless a brake, counterweight or self-locking drive holds them.
- Measure backlash with a dial indicator approaching from both sides; compensate in firmware only when it is constant.
- Calibrate steps per mm by measuring a long move; geometry gives the number, measurement catches the pulley or screw that is not what its label says.

## 1. Steps per mm and resolution

| Drive | Travel per motor revolution | Steps per mm |
|---|---|---|
| Timing belt and pulley | belt pitch × pulley teeth | spr × µ / (pitch × teeth) |
| Lead or ball screw | lead = thread pitch × number of starts | spr × µ / lead |
| Rack and pinion | π × module × pinion teeth | spr × µ / (π × m × z) |
| Gearbox in between | divide travel by the ratio | multiply by the ratio |
| Rotary stage | 360° / ratio | steps per degree = spr × µ × ratio / 360 |

spr = full steps per revolution (200 at 1.8°, 400 at 0.9°); µ = microsteps per full step.

Worked examples (computed; `stepper_calc.py steps-per-mm`):

| Axis | Inputs | Steps/mm | Resolution |
|---|---|---|---|
| Belt X/Y | 2 mm pitch belt, 20-tooth pulley, 1.8°, 1/16 | 80 | 12.5 µm per microstep, 0.2 mm per full step |
| Lead screw Z | 8 mm lead (2 mm pitch, 4 starts), 1.8°, 1/16 | 400 | 2.5 µm per microstep |
| Single-start screw | 2 mm lead, 1.8°, 1/16 | 1600 | 0.625 µm per microstep |
| Ball screw | 5 mm lead, 1.8°, 1/16 | 640 | 1.56 µm per microstep |
| Rack | module 1, 20 teeth, 1.8°, 1/16 | 50.93 (not a whole number) | 19.6 µm per microstep |
| Rotary table | 5:1 reduction, 1.8°, 1/16 | 44.44 per degree | 0.0225° per microstep |

- Resolution is not accuracy: microsteps divide the full step electrically, but under load the rotor lags by up to several microsteps (`motion-control/references/steppers-and-drivers.md` section 3.2). Hybrid stepper full-step accuracy is ±3 arcmin, non-cumulative (Oriental Motor): 0.05° of 360° is 0.006 mm on a 40 mm/rev belt (computed).
- Non-integer steps per mm (racks, odd ratios) are fine if firmware keeps positions in steps or as floating point; rounding steps per mm to an integer adds an error proportional to distance.
- Calibration (common practice): command a long move (≥ 100 mm), measure it with a caliper or dial indicator, and correct: new steps/mm = old × commanded / measured. A change above about 1 % usually means the wrong pulley, screw lead or microstep setting rather than stretch.

## 2. Torque and inertia sizing

### 2.1 Formulas

Derived from Newton's laws for rigid bodies (no source needed beyond mechanics; all symbols SI):

| Quantity | Belt / pulley | Lead or ball screw |
|---|---|---|
| Radius / lead | r = pitch × teeth / (2π) | L = lead in m per rev |
| Linear force | F = m × a + F_friction + m × g × sin(incline) | same |
| Load torque at the motor | T = F × r / η | T = F × L / (2π × η) |
| Angular acceleration | α = a / r | α = 2π × a / L |
| Load inertia seen by the motor | J = m × r² | J = m × (L / 2π)² |
| Rotating parts | pulley J = ½ × m_p × r_p² (solid disc) | screw J = ½ × m_s × r_s² (solid cylinder) |
| Acceleration torque of rotating parts | (J_rotor + J_pulley) × α | (J_rotor + J_screw) × α |

- η is the drive efficiency: take it from the screw or belt maker. Lead screws vary widely with lead, material and lubrication; ball screws are much higher. Use the maker's figure or measure the drive torque.
- Friction F_friction: measure it with a spring scale pulling the carriage at constant speed (common practice); guide makers state friction for their rails.
- Unit trap: makers give inertia in g·cm² or kg·cm² (1 g·cm² = 10⁻⁷ kg·m²); Oriental Motor uses oz-in² in US data.

Required torque = (T_load + T_acc) × SF, SF = 1.5–2 (common practice), checked against the pull-out torque at the move's top speed, supply voltage and driver.

### 2.2 Worked example: belt-driven X axis (computed)

Inputs: carriage 1.5 kg, measured friction 2 N, acceleration 3 m/s², top speed 200 mm/s; 2 mm pitch belt on a 20-tooth pulley (aluminium, about 10 g, 8 mm radius, assumed); motor rotor inertia 70 g·cm² (assumed for the example: take it from your motor's datasheet).

| Step | Calculation | Result |
|---|---|---|
| Pulley radius | 40 mm / 2π | 6.366 mm |
| Force | 1.5 × 3 + 2 | 6.5 N |
| Load torque (η = 1 for the belt) | 6.5 × 0.006366 | 0.0414 N·m |
| Pulley inertia | ½ × 0.010 × 0.008² | 3.2 g·cm² |
| Angular acceleration | 3 / 0.006366 | 471 rad/s² |
| Rotor + pulley torque | (70 + 3.2) × 10⁻⁷ × 471 | 0.0034 N·m |
| Total × SF 2 | (0.0414 + 0.0034) × 2 | 0.090 N·m = 9.0 N·cm |
| Top speed | 200 mm/s / 40 mm per rev | 5 rev/s = 300 rpm = 1000 full steps/s |
| Load inertia | 1.5 × 0.006366² | 608 g·cm²; ratio (608 + 3) / 70 = 8.7:1 |

Check: the motor's pull-out curve at 300 rpm, at the planned voltage and driver, must show at least 9 N·cm. The inertia ratio is inside Oriental Motor's 10:1 but above the 3:1 they suggest for short, fast moves: a motor with a larger rotor, or a smaller pulley (which also raises torque per newton), brings it down. The acceleration phase lasts 200 / 3000 = 67 ms over 6.7 mm.

Maximum acceleration from a known torque: a_max = (T_avail / SF − F_friction × r) / (m × r + (J_rotor + J_pulley) / r). With 20 N·cm available at 300 rpm (assumed) and SF 2: (0.10 − 0.0127) / (0.00955 + 0.00115) = 8.2 m/s² (computed).

### 2.3 Worked example: vertical lead-screw Z axis (computed)

Inputs: 3 kg moving up, 8 mm lead screw, steel, Ø8 mm × 400 mm, efficiency 0.35 (assumed for the example: use the maker's value), acceleration 0.5 m/s², top speed 10 mm/s, rotor 70 g·cm² (assumed).

| Step | Calculation | Result |
|---|---|---|
| Force (gravity + acceleration) | 3 × (9.81 + 0.5) | 30.9 N |
| Load torque | 30.9 × 0.008 / (2π × 0.35) | 0.1125 N·m |
| Screw mass | 7850 kg/m³ × π × 0.004² × 0.4 | 0.158 kg |
| Screw inertia | ½ × 0.158 × 0.004² | 12.6 g·cm² |
| Angular acceleration | 2π × 0.5 / 0.008 | 393 rad/s² |
| Rotor + screw torque | (70 + 12.6) × 10⁻⁷ × 393 | 0.0032 N·m |
| Total × SF 2 | (0.1125 + 0.0032) × 2 | 0.23 N·m = 23 N·cm |
| Top speed | 10 mm/s / 8 mm per rev | 1.25 rev/s = 75 rpm = 250 full steps/s |
| Load inertia | 3 × (0.008 / 2π)² | 48.6 g·cm²; ratio (48.6 + 12.6) / 70 = 0.9:1 |

Notes: the load torque dominates and gravity is present at standstill, so the hold current (IHOLD, standstill reduction) must still keep the axis up: lower it on the bench until the axis slips, then add margin (common practice). 250 full steps/s sits in the resonance region; a different lead or a faster cruise moves it out. Whether the screw back-drives when the driver is off depends on its efficiency: check the maker's data and add a brake or counterweight where a falling axis is a hazard. A 2 mm lead single-start screw would cut the load torque by four but raise the step rate four times for the same speed.

## 3. Acceleration and speed limits

- Torque falls with speed (`motion-control/references/steppers-and-drivers.md` section 7); the acceleration a motor can give at the end of a ramp is lower than at its start. Size with the torque at the top of the ramp, or use a profile that lowers acceleration as speed rises (common practice).
- Oriental Motor: a motor starts, stops and reverses in sync without a ramp only inside the start/stop region (roughly up to 1000 pulses/s for most motors at no load, lower with load); above it, accelerate along a ramp.
- Trapezoid arithmetic, triangular moves and S-curves: `embedded-firmware/references/motor-control-firmware.md` sections 3.3 and 3.4. Acceleration distance n = v² / (2a): the belt example needs 6.7 mm to reach 200 mm/s at 3 m/s² (computed).
- Resonance: 200 full steps/s is 1 rev/s, which is 40 mm/s on a 40 mm/rev belt axis and 8 mm/s on an 8 mm lead screw (computed). Plan cruise speeds outside it or pass through it under acceleration.
- Jerk: an S-curve or a junction-deviation planner reduces the shock at the start and end of acceleration on belts and long gantries (common practice).
- Step rate: check the result against the driver and step generator (`stepper_calc.py step-rate`).

## 4. Endstops and their wiring

| Sensor | Principle | Strengths | Weaknesses |
|---|---|---|---|
| Mechanical microswitch | Contact closes or opens at a lever position | Cheap, no power, simple | Bounce, wear, repeatability depends on lever and approach speed (common practice) |
| Slotted optical (interrupter) | LED and phototransistor across a slot, a flag blocks the beam | Non-contact, repeatable, no bounce | Needs LED current; dust and strong ambient light; `peripherals/references/optical-and-light-sensors.md` |
| Hall switch | Magnetic field from a magnet on the moving part | Sealed, tolerant of dirt | Trigger point depends on magnet gap and temperature; open-drain output needs a pull-up |
| Inductive proximity | Detects metal | Industrial, robust | Usually 10–30 V supplies and NPN/PNP outputs: translate to logic levels (common practice) |
| Sensorless (StallGuard) | Driver detects the stall against a hard stop | No wiring | See section 5.4 |

### 4.1 Input circuit

```
 3V3 ──[10 kΩ]──┬──[1 kΩ]──┬── MCU input (Schmitt trigger)
                │          │
          NC switch     100 nF
                │          │
 GND ───────────┴──────────┴── GND (at the MCU end)
```

- Switch NC to ground, pull-up at the board. Normal state reads low; a trigger or a broken wire reads high (common practice).
- RC values (computed): falling edge through the 1 kΩ into 100 nF, τ = 0.1 ms; rising edge through 10 kΩ + 1 kΩ, τ = 1.1 ms. Both are short against homing speeds below about 50 mm/s (1.1 ms at 50 mm/s is 55 µm).
- Use a Schmitt-trigger input or a single-gate Schmitt buffer so the slow RC edge cannot make the input toggle (common practice).
- MCU internal pull-ups are weak (tens of kΩ): use an external pull-up on cables longer than a few tens of centimetres (common practice). ESP32 GPIO34–39 have no internal pulls at all (`microcontrollers/references/esp-family.md`).
- Add ESD protection on connectors that leave the enclosure (`pcb-design/references/protection-and-mains-safety.md`).
- Route the endstop cable away from motor cables or use twisted pairs with the ground (common practice); motor PWM couples into long sensor wires.
- Hall and open-collector sensors: pull-up to the MCU's logic rail even if the sensor runs from 5 V or more, as long as the output is open-drain (common practice; check the sensor datasheet).
- Optical interrupters: set the LED current from its datasheet; the phototransistor output with a pull-up usually goes high when the beam is blocked; choose a flag that blocks fully (common practice).

### 4.2 NC or NO

| Wiring | Normal | Triggered | Broken wire | Use |
|---|---|---|---|---|
| NC to GND, pull-up | Low | High | High (reads as triggered) | Limit switches; homing switches (common practice) |
| NO to GND, pull-up | High | Low | High (never triggers) | Only where a missed trigger cannot crash anything |

Several NC limit switches can be wired in series as one "any limit" chain (common practice); add a separate input per switch if the firmware must know which one opened.

## 5. Homing

### 5.1 Sequence (common practice)

1. Check the switch state first: if it already reads triggered, move away before seeking.
2. Seek towards the switch at a moderate speed, with a maximum travel (axis length plus margin) and a timeout; fault if neither the switch nor the limit arrives.
3. On the trigger, stop with a controlled deceleration.
4. Back off until the switch releases, then a fixed distance more (2–5 mm).
5. Approach again at a slow speed (about one tenth of the seek speed).
6. Latch the position at the first trigger edge: capture the step count in the edge interrupt or with a timer capture input, not in a polled loop.
7. Move to the home offset and set the coordinate system; enable soft limits.

### 5.2 Repeatability

Position error from latency = speed × latency (computed): 5 mm/s × 1 ms = 5 µm; 100 mm/s × 1 ms = 0.1 mm. The slow second approach exists to make this small. A software debounce delay adds directly to the latency: latch the first edge and ignore further edges for the rest of the move instead.

### 5.3 Homing switch versus index

For better repeatability than the switch alone, home to the switch and then to the next driver INDEX pulse or full-step position (the TMC INDEX output marks microstep 0, every four full steps) or to an encoder index (common practice). The switch picks the cycle; the index picks the exact position within it.

### 5.4 Sensorless homing caveats

StallGuard setup is in `motion-control/references/stepper-tmc-and-firmware.md` section 9.3. Before relying on it:

- It needs a speed window: back-EMF is too small at low speed (ADI AN-002 suggests starting around a few revolutions per second), so homing is fast and the final position less repeatable than a slow switch approach (common practice).
- The axis must hit a hard stop that survives the impact at homing speed and current; reduce the run current during homing (common practice).
- The threshold depends on supply voltage, temperature, speed and mechanics; tune on the real axis at the operating voltage and re-check after mechanical changes (AN-002 for the voltage dependence).
- The acceleration phase reads as load: arm the stall detection only at constant speed.
- Belts and flexible couplings soften the stall and blur detection; heavy carriages store energy that drives into the stop (common practice).
- Do not home vertical axes with a load sensorlessly where a false trigger or a missed stall drops or crushes something (common practice).

## 6. Limit-switch safety

- Hard limits stop motion independently of the motion code (common practice): route the NC limit chain to an interrupt input and, through a gate, to the drivers' enable (EN active high = disabled on A4988, DRV8825 and TMC22xx), so an open chain disables the drivers even if firmware hangs.
- After a hard-limit stop the position is unknown (the axis may have overrun): latch a fault and require re-homing (common practice).
- Soft limits (after homing) stop moves before they reach the switches; hard limits are the backup, not the working limit.
- Test the switches at start-up: read every input, and during homing confirm each switch changes state when expected (common practice).
- Disabling a stepper driver removes holding torque: vertical axes need a brake or counterweight, and an emergency stop that cuts motor power must account for falling loads.
- A machine that can injure people needs a safety-rated emergency stop and safety functions designed to the machine-safety standards (for example ISO 13849-1 and IEC 60204-1; not read for this file). A microcontroller input is not a safety function.

## 7. Backlash and mechanical errors

| Source | Effect | Remedy (common practice) |
|---|---|---|
| Lead screw nut clearance | Lost motion on reversal | Anti-backlash (spring-preloaded) nut; preloaded ball screw |
| Gearbox | Lost motion, compliance | Low-backlash gearbox, or approach from one side |
| Belt stretch and tooth clearance | Lag under acceleration, ringing | Correct tension, wider belt, shorter spans |
| Coupling windup | Lag, resonance | Stiffer coupling; check set screws |
| Pulley or coupling slip on the shaft | Drift that accumulates | Flat on the shaft, thread locker, clamp hubs |
| Missed steps | Error that accumulates, in multiples of four full steps for a stall (Oriental Motor) | Torque margin, acceleration, current |

- Measure backlash (common practice): mount a dial indicator on the axis, approach a position from one direction, zero, move away and come back from the other direction; the difference is the backlash. Repeat at several positions and loads.
- Firmware backlash compensation adds a fixed move on each direction reversal; it works only when the backlash is constant along the axis (common practice).
- Unidirectional approach: for critical positions, always arrive from the same side so backlash is always taken up the same way (common practice).
- Backlash does not accumulate; missed steps do. A drift that grows with every cycle is slipping or missed steps, not backlash.

## 8. Detecting lost position

An open-loop stepper does not know when it loses steps. Pick a check that matches the cost of a lost position:

| Method | What it catches | Notes |
|---|---|---|
| Pass over the home switch at a known position and compare the step count at its edge | Accumulated loss since homing | A difference in multiples of four full steps points at a stall (Oriental Motor); other values at lost pulses |
| StallGuard (TMC drivers) | Stall events while moving inside its speed window | Not a position measurement; see `motion-control/references/stepper-tmc-and-firmware.md` section 9.3 |
| Incremental encoder on the motor shaft | Lost steps and following error | Read it with a hardware counter (`embedded-firmware/references/motor-control-firmware.md` section 5); fault when the error exceeds about two full steps (common practice) |
| Magnetic angle sensor on the rear shaft | Absolute angle within one turn | `peripherals/references/imu-and-motion.md` |
| Encoder or magnetic scale on the axis | Lost steps, belt slip and backlash together | Closes the loop around the mechanics; highest cost |

Resolution check (computed): a 1000-line encoder counted ×4 gives 4000 counts per revolution, finer than the 3200 microsteps per revolution of a 1.8° motor at 1/16, so one microstep spans 1.25 counts. Compare positions in a common unit (for example 1/3200 rev scaled to counts) and allow for the rotor lag under load (section 1).

## 9. Sizing checklist

- [ ] Steps per mm from the real pulley, lead and microstep setting; checked by a measured long move.
- [ ] Load force includes friction, gravity on inclined or vertical axes, and acceleration.
- [ ] Acceleration torque includes the rotor, pulley or screw inertia.
- [ ] Required torque × 1.5–2 is below the pull-out torque at the top speed, supply voltage and driver.
- [ ] Inertia ratio ≤ 10:1 (≤ 3:1 for short, fast moves).
- [ ] Top step rate within the driver's STEP limit and the step generator's capacity.
- [ ] Cruise speeds outside the resonance region near 200 full steps/s.
- [ ] Hold current keeps vertical axes up; brake or counterweight where a fall is a hazard.
- [ ] Homing method, endstop wiring (NC) and hard-limit path decided and tested.

## 10. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Parts four times too long or short on Z | Thread pitch used instead of lead (4-start screw) | steps/mm = spr × µ / lead |
| Dimensions off by a few percent | Pulley tooth count or microstep setting differs from the config | Check parts and pins; calibrate with a long move |
| Axis stalls only at high speed | Pull-out torque at speed too low | Lower top speed, raise supply voltage, re-size with the curve |
| Axis stalls when accelerating, fine at constant speed | Acceleration torque underestimated (rotor inertia forgotten) | Include J_rotor; lower acceleration |
| Homing position varies by tenths of a millimetre | Fast final approach, debounce delay, polled input | Slow second approach, latch the first edge in an interrupt |
| Homing triggers at once | NO switch with a broken pull-up, or the switch already pressed | Check input state before homing; NC wiring |
| Limit never triggers after a cable was cut | NO wiring | Rewire NC |
| Random limit triggers during moves | Motor noise on long sensor cables | RC filter, Schmitt input, twisted pair, route away from motor cables |
| Sensorless homing stops short | Stall threshold too sensitive, detection armed during acceleration | Tune SGTHRS at operating voltage; arm at constant speed |
| Z drops when the drivers are disabled | Screw back-drives | Brake, counterweight, keep hold current |
| Position drifts over many cycles | Slipping pulley or missed steps | Fix the hub; add torque margin |

## Corrections to common advice

- "Choose the motor by holding torque." Holding torque is at standstill; the move needs the pull-out torque at its top speed with the chosen driver and voltage (Oriental Motor).
- "Lead screw steps/mm = 200 × microsteps / pitch." Use the lead: a 4-start screw with 2 mm pitch advances 8 mm per turn (computed).
- "Inertia does not matter for steppers." Oriental Motor recommends a load-to-rotor inertia ratio of 10:1 or less, and 1:1 to 3:1 for short, fast moves; unloaded or badly matched motors ring and stall.
- "Normally open switches are fine for limits." A broken NO wire never triggers; NC wiring reads a break as a trigger (common practice).
- "Debounce endstops with a 20–50 ms software delay." During homing the delay becomes position error (speed × delay); filter in hardware and latch the first edge (computed).
- "Sensorless homing replaces switches." It needs a speed window, a hard stop and per-axis tuning, and is less repeatable than a slow switch approach (ADI AN-002; common practice).
- "More microsteps make the axis more accurate." They make it smoother; accuracy under load is limited by the incremental torque per microstep (`motion-control/references/steppers-and-drivers.md` section 3.2).

## Sources

- https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html
- https://www.orientalmotor.com/technology/motor-sizing-calculations.html (sizing workflow and units; its formulas are images and were not used)
- https://www.analog.com/en/resources/app-notes/an-002.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf (INDEX output, StallGuard4 registers)
- https://www.omc-stepperonline.com/nema-17-bipolar-59ncm-84oz-in-2a-42x48mm-4-wires-w-1m-cable-connector-17hs19-2004s1
