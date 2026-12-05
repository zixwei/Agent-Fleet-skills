# Motors and actuators

Use this file when a design drives something that moves, clicks, buzzes, blows or lights up in quantity: brushed and brushless motors, steppers, servos, relays, solenoids and valves, vibration motors, buzzers, fans and LED strips, plus the power and grounding they need. Elsewhere: relay coil suppression, relay creepage and mains loads in `pcb-design/references/protection-and-mains-safety.md` (sections 9 and 10); trace widths and thermal pads in `pcb-design/references/power-and-thermal.md`; MOSFET and diode selection in `electronics-fundamentals/references/semiconductors.md`; supplies and batteries in `electronics-fundamentals/references/power-and-batteries.md`; logic-level translation in `electronics-fundamentals/references/digital-interfaces.md`; output sequencing, interlocks and buzzer firmware in `embedded-firmware/references/io-patterns.md`; PWM with dead time, step profiles, BLDC commutation and FOC, encoder inputs and PID loops in `embedded-firmware/references/motor-control-firmware.md`.

## Quick rules

- Size every motor supply, driver and fuse for stall current (supply voltage divided by winding resistance), not running current.
- Every inductive load switched by one transistor needs a freewheeling path: a diode across a DC motor, solenoid or relay coil. H-bridges freewheel through their FETs.
- Use an integrated MOSFET H-bridge (DRV8833, DRV8871, TB6612FNG). Avoid L298N and L293D: bipolar outputs drop about 2 to 5 V and turn it into heat.
- PWM brushed motors above 20 kHz to keep them silent, unless the driver or the motor's losses argue for less (common practice).
- Put bulk capacitance (tens to hundreds of µF, low ESR) at each motor driver's supply pins plus 100 nF ceramic (common practice), and expect the supply to rise when a motor brakes.
- Return motor current to the supply on its own copper; never through the logic ground path.
- Steppers: set the driver current limit before connecting the motor; never disconnect a stepper while powered.
- RC servos: 50 Hz frame, 1 to 2 ms pulse (common practice). Power them from a separate 5 to 6 V rail sized for all servos stalling.
- Relays: drive coils through a transistor or driver array, check the DC contact rating separately from the AC rating, and suppress the coil.
- Solenoids and valves: pull in at full current, then hold at a reduced PWM current (DRV110-type peak-and-hold) to cut heat.
- Active buzzers need DC; passive buzzers and piezo transducers need a square wave.
- 4-wire fans: 25 kHz PWM (21 to 28 kHz), pin 4 never above 5.25 V; tach is open-collector, two pulses per revolution.
- WS2812-class LEDs: up to 60 mA each at full white; 5 V data levels (VIH 0.7 × VDD); 300 to 500 Ω in the data line; 500 to 1000 µF across the strip input; inject power so no pixel is more than about 1 m from a feed.
- Limit LED brightness in firmware to what the supply and wiring can carry.
- Read quadrature encoders with hardware (timer encoder mode, PCNT), not GPIO interrupts, above a few kHz.

## 1. Brushed DC motors

### 1.1 What sets the currents

- Stall current: I_stall = V / R_winding. Measure R with a meter across the terminals (rotate slightly and take the lowest reading). A small 6 V motor with 2 Ω windings stalls at 3 A (computed).
- Inrush: at start the motor is a stall; current falls as speed builds. Starting current equals stall current for milliseconds to seconds depending on load inertia.
- Back-EMF: E = Ke × ω. Running current = (V − E) / R. At no load, E is close to V and the current is small.
- Torque is proportional to current; speed roughly to voltage.

### 1.2 PWM frequency

| Range | Effect |
|---|---|
| Under 1 kHz | Audible, rough torque, but works with slow drivers and very small motors |
| 1 to 20 kHz | Audible whine; lower switching losses |
| 20 to 50 kHz | Silent; switching losses higher; usual choice for integrated drivers (common practice) |

Keep the PWM period well below the winding's electrical time constant L/R so the current stays continuous (common practice). Check the driver's maximum input PWM: TB6612FNG 100 kHz; DRV8871 recommends 0 to 200 kHz in one table and 0 to 100 kHz in another (Sources disagree: use 100 kHz or less).

### 1.3 Flyback and freewheeling

- Low-side MOSFET, one direction: put a Schottky diode across the motor (cathode to the supply side), rated for the motor current. Without it, the switch-off spike avalanches the MOSFET.
- H-bridge: current recirculates through the bridge FETs. Slow decay (both low-side FETs on: brake) gives smoother speed control; fast decay (outputs off: coast) returns energy to the supply.
- Bipolar bridges need external diodes: ST's L298 datasheet requires an external bridge of fast diodes (trr ≤ 200 ns, preferably Schottky) for inductive loads; the L293D includes clamp diodes.
- A 100 nF ceramic across the motor terminals suppresses brush noise (common practice).

## 2. Brushed DC drivers

| Driver | VM | Current | RDS(on) HS+LS | Notes |
|---|---|---|---|---|
| DRV8833 | 2.7 to 10.8 V | 1.5 A RMS, 2 A peak per bridge (PWP/RTY packages); bridges can be paralleled for 3 A RMS | about 360 mΩ at 5 V, 25 °C | Two bridges; xISEN chopping at 0.2 V / R_SENSE; nSLEEP needs 20 to 75 kΩ pull-up if tied to VM; TI's orderable list (July 2026) marks DRV8833PW and DRV8833RTYT obsolete, while DRV8833PWR (TSSOP reel) is active |
| DRV8871 | 6.5 to 45 V | 3.6 A peak | 565 mΩ | Current limit I_TRIP = 64 kV / R_ILIM (32 kΩ gives 2 A; minimum 15 kΩ); sleeps after about 1 ms with both inputs low; HSOP-8 PowerPAD |
| TB6612FNG | 2.5 to 13.5 V (15 V abs. max); logic 2.7 to 5.5 V | 1.2 A average, 3.2 A peak (10 ms pulse) per channel | 0.5 Ω | Two bridges; IN1/IN2 set direction, PWM pin modulates; PWM low = short brake; STBY low = standby |
| BTS7960 modules | about 5.5 to 27 V | marketed as 43 A | — | Module figures (unverified: no BTS7960 datasheet found on infineon.com). Two Infineon half-bridges; BTN8982TA is the active successor (8 to 18 V operating, 55 A current limit minimum, planned availability to 2032) |
| L298N | up to 46 V | 2 A per channel | Bipolar: total drop 1.8 V typ, 3.2 V max at 1 A; 4.9 V typ at 2 A | Needs external diodes; at 2 A, 10 W lost in the chip (computed) |
| L293D | 4.5 to 36 V | 600 mA, 1.2 A peak | Bipolar: VOH VCC2 − 1.4 V typ, VOL 1.2 V typ | Built-in clamp diodes |

DRV8833 control (DRV8871 is the same):

| IN1 | IN2 | Result |
|---|---|---|
| 0 | 0 | Coast (fast decay) |
| 0 | 1 | Reverse |
| 1 | 0 | Forward |
| 1 | 1 | Brake (slow decay) |

PWM IN1 with IN2 low for forward with fast decay; hold IN1 high and PWM IN2 for forward with slow decay, where the drive time is the low time of IN2 (derived from the truth table).

Why not the L298N (computed): a 12 V supply into a motor at 1.5 A through an L298N loses about 2.5 V in the bridge; the motor sees about 9.5 V and the chip dissipates about 3.7 W. A DRV8871 at 565 mΩ loses about 0.85 V and 1.3 W at the same current.

Solder every PowerPAD to a ground copper area with thermal vias (`pcb-design/references/power-and-thermal.md` section 5.3). The DRV8833 PWP package is HTSSOP-16 (KiCad `Package_SO:HTSSOP-16-1EP_4.4x5mm_P0.65mm_EP3.4x5mm_Mask2.46x2.31mm_ThermalVias`; compare the pad and mask opening with TI's land pattern before use).

## 3. Brushless DC (BLDC) motors and ESCs

- Three-phase motors need commutation from a three-half-bridge driver. Hobby ESCs (electronic speed controllers) do this and accept an RC servo pulse (50 Hz, 1 to 2 ms, common practice) or a digital protocol.
- Sensored motors have hall sensors (open-drain outputs: add pull-ups) and start under load smoothly. Sensorless control uses back-EMF zero crossings and cannot sense position at standstill, so starting under load is rough (common practice).
- Field-oriented control (FOC) gives smooth torque at low speed (gimbals, robot joints). SimpleFOC is an open-source Arduino library supporting BLDC and stepper motors with 3PWM/6PWM drivers, magnetic sensors (SPI, I2C, analog, PWM), encoders and hall sensors on Arduino, STM32, ESP32, RP2040/RP2350, SAMD and others. Its SimpleFOCShield uses a DRV8313 (8 to 35 V, 2 A per phase, 3 A peak) and the SimpleFOCMini a DRV8316.
- Size the supply and wiring for the ESC's peak current, keep the battery-to-ESC wiring short (long leads cause voltage spikes; add low-ESR capacitance at the ESC, common practice), and fuse the battery.

## 4. Stepper motors

Depth (driver current formulas, TMC UART and StallGuard, layout, step generation, homing, sizing) and the calculator: `motion-control/references/steppers-and-drivers.md`, `motion-control/references/mechanics-homing-and-sizing.md`, `motion-control/scripts/stepper_calc.py`.

### 4.1 Types

| Type | Wires | Drive | Notes |
|---|---|---|---|
| Bipolar | 4 | Two H-bridges | Standard for NEMA 17; use with A4988, DRV8825, TMC22xx |
| Unipolar | 5 or 6 | Four low-side switches (ULN2003) | 28BYJ-48 class; a 6-wire motor runs bipolar if the centre taps are left open (common practice) |

Steppers are rated by phase current; their resistance is low, so drive them from a higher voltage with chopper current control. Higher supply voltage gives more torque at speed.

### 4.2 Drivers

| Driver | VM | Current | Microstepping | Current setting | Notes |
|---|---|---|---|---|---|
| A4988 | 8 to 35 V | ±2 A | Full to 1/16 (MS1 to MS3) | ITripMAX = VREF / (8 × RS); VREF 0 to 4 V | Logic 3 to 5.5 V; STEP high and low 1 µs minimum; 1 ms after wake before stepping |
| DRV8825 | 8.2 to 45 V | 2.5 A at 24 V with heatsinking | Full to 1/32 (MODE0 to 2) | I = VREF / (5 × RSENSE) | STEP pulses 1.9 µs minimum, 250 kHz max; DECAY pin open = mixed; allow 1.7 ms after wake |
| TMC2208 | 4.75 to 36 V | 1.4 A RMS, 2 A peak | Up to 256 interpolated | VREF or UART | QFN thermal limits matter above 1 A RMS |
| TMC2209 | 4.75 to 29 V (28 V in the order table) | 2 A RMS, 2.8 A peak | 8 to 64 by pins, interpolated to 256 | VREF or UART (IRUN/IHOLD) | Single-wire UART on PDN_UART, 9600 to 500k baud, addresses 0 to 3 via MS1_AD0/MS2_AD1; StealthChop2 (quiet) or SpreadCycle (SPREAD pin); StallGuard4 for sensorless homing; CoolStep |

Full-step mode runs each phase at about 71 % of the set full-scale current (DRV8825 step table).

### 4.3 Current limit (Vref) worked example

Motor rated 1.2 A per phase; run it at about 1.0 A to stay cool (common practice). Read the sense resistor value on the actual driver module; 0.1 Ω is used here.

| Driver | Formula | VREF (computed) |
|---|---|---|
| A4988 | VREF = 8 × RS × I | 8 × 0.1 × 1.0 = 0.80 V |
| DRV8825 | VREF = 5 × RSENSE × I | 5 × 0.1 × 1.0 = 0.50 V |
| TMC2209, 0.11 Ω sense | I_RMS = (VREF / 2.5 V) × 0.325 V / (RSENSE + 0.02 Ω) / √2 (unverified: datasheet chapter 9 lies past the fetch limit); check it before relying on it | Full scale 1.77 A RMS at 2.5 V; for 0.8 A RMS, VREF = 1.13 V |

Measure VREF between the trim pot wiper (or VREF test point) and ground with the motor supply on and the motor disconnected or idle. For TMC drivers configured over UART, set the current in software instead and leave VREF alone (I_scale_analog = 0 uses the internal reference).

Rules: add 100 µF or more at the motor supply of each driver module (common practice); never plug or unplug a motor with power on (the voltage spike destroys the driver; common practice); enable StealthChop for quiet low-speed moves and SpreadCycle for high speed and torque; use standstill current reduction (TMC2209 drops below 33 % standstill dissipation).

## 5. RC servos

Depth (timers per MCU, PCA9685, bus servos, power design) and the calculator: `motion-control/references/servos.md`, `motion-control/scripts/servo_calc.py`.

- Signal: 50 Hz (20 ms) frame; 1.0 ms pulse = one end, 1.5 ms = centre, 2.0 ms = other end; many servos travel further with 0.5 to 2.5 ms (common practice). Use a hardware PWM or timer peripheral, not software delays.
- Logic: most hobby servos accept 3.3 V signals (common practice); add a 74AHCT1G125-class buffer if one does not.
- Continuous-rotation servos: 1.5 ms stops, the pulse width sets speed and direction; trim the neutral point in firmware.
- Power: 4.8 to 6 V for standard servos (common practice). A stalled standard-size servo can draw over 1 A (TowerPro MG996R: 1.4 A stall, 170 mA running unloaded, 10 mA idle, 4.8 to 6.6 V); size the rail for all servos stalling together, run it separately from the logic supply, join grounds at one point, and put 470 to 1000 µF near the servo connectors (common practice).
- Servos twitch at power-up while the signal floats: hold the signal line low with a pull-down or switch servo power after the MCU starts (common practice).

## 6. Relays

- Coil current = coil voltage / coil resistance. Drive through an N-MOSFET or NPN with a base resistor, or through a ULN2003A/TPL7407L array (built-in clamps; COM to the coil supply). Driver comparison and coil suppression: `pcb-design/references/protection-and-mains-safety.md` sections 9.3 and 9.4.
- A diode alone slows release and wears contacts on inductive loads; diode plus Zener or a bidirectional TVS releases fastest.
- Contact ratings differ for AC and DC because a DC arc does not self-extinguish. Omron G5LE standard type: 10 A at 120 VAC but 8 A at 30 VDC resistive; inductive (cos φ 0.4): 5 A at 120 VAC, 4 A at 30 VDC; 30 VDC maximum where UL/CSA apply. Above 30 VDC check the datasheet's switching-capacity curve.
- Latching relays hold their state with no coil power: pulse the coil (single-coil types reverse polarity with an H-bridge; dual-coil types use one coil per direction) for the datasheet pulse width. Use them on battery products and where state must survive power loss; plan what happens after a brown-out mid-pulse.
- Solid-state relays (common practice): AC (triac) SSRs cannot switch DC and do not turn off until current zero; they leak milliamps when off (enough to light LED lamps) and drop about 1 to 1.6 V when on, so they need heatsinking above a few amps. Zero-cross SSRs suit heaters, not phase control. Use MOSFET-output SSRs for DC.

## 7. Solenoids and valves

- Pull-in needs full current; holding needs much less. TI DRV110: a PWM current controller with an external MOSFET and fast freewheeling diode; peak current set by RPEAK (about 300 mA default with 1 Ω sense), peak time by CKEEP (100 ms per 1 µF), hold current by RHOLD (14-pin version; about 50 mA default on the 8-pin), PWM about 20 kHz by default; runs from 6 to 15 V directly or from higher supplies through a series resistor.
- Firmware peak-and-hold with a MOSFET (common practice): full on for 50 to 200 ms, then PWM at 20 kHz or more to hold. Measure the hold current that keeps the plunger in under vibration and add margin.
- The freewheeling diode keeps hold current flowing between PWM pulses but slows release; add a Zener in series with the diode if release time matters.
- Mains-powered valves and contactors: see `pcb-design/references/protection-and-mains-safety.md` section 10 for snubbers.

## 8. Vibration motors and buzzers

- ERM vibration motors (small DC motors with an eccentric mass): drive with a logic-level N-MOSFET and a Schottky freewheeling diode, at their rated 2.5 to 3.3 V (common practice). LRAs (linear resonant actuators) need AC drive at resonance from a haptic driver IC (common practice).
- Active buzzers contain an oscillator: apply DC through a transistor. Passive magnetic buzzers need a square wave near their resonant frequency (typically 2 to 4 kHz, common practice) and a flyback diode across the coil. Piezo transducers are capacitive: a GPIO drives them quietly; an H-bridge or push-pull pair doubles the voltage swing for more volume (common practice).
- Firmware patterns: `embedded-firmware/references/io-patterns.md` section 10.

## 9. Fans

| Type | Control | Feedback |
|---|---|---|
| 2-wire | Supply voltage or low-side PWM | None |
| 3-wire | Supply voltage (linear or buck); PWM of the supply chops the tach signal (common practice) | Tach |
| 4-wire | PWM on pin 4 | Tach |

4-wire pinout: 1 ground, 2 +12 V, 3 tach, 4 PWM (common practice); header `Connector:FanPinHeader_1x04_P2.54mm_Vertical`. Noctua's PWM white paper (Intel specification):

- PWM: 25 kHz target, 21 to 28 kHz allowed; low level 0.8 V or less; pin 4 open-circuit voltage up to 5.25 V, short-circuit current 5 mA maximum; the fan has its own pull-up to 3.3 V or 5 V. Never connect 12 V to pin 4.
- Duty: speed roughly linear from 20 % to 100 %; below 20 % behaviour is undefined (most Noctua fans stop at 0 %); no signal means full speed.
- Driver: Noctua prefers a push-pull (CMOS-inverter-type) driver to open-collector stages because slow open-collector edges distort the waveform. The common MCU circuit is still an N-MOSFET with its drain on pin 4, using the fan's internal pull-up; it inverts the signal, so write 100 % minus the wanted duty (common practice). Check the edges at 25 kHz on a scope either way.
- Tach: open collector, two pulses per revolution, RPM = f × 60 / 2; maximum 5 mA (2 mA for 24 V fans). A 10 kΩ pull-up to 3.3 V suits an MCU input (common practice). A locked rotor leaves tach stuck high or low: detect "no pulses for 2 s" as a fault.

## 10. LEDs and LED strips

### 10.1 Single LEDs

R = (V_supply − V_f) / I. Example (computed): 3.3 V, red LED at V_f 2.0 V and 5 mA: 260 Ω, use 270 Ω. White and blue LEDs (V_f about 2.8 to 3.2 V, common practice) are dim and inconsistent from 3.3 V: power them from 5 V through a resistor and a transistor. Indicator LEDs need only 1 to 5 mA with modern parts.

### 10.2 Addressable strips

| Type | Interface | Notes |
|---|---|---|
| WS2812B | One wire, 800 kbit/s | VDD 4.5 to 5.5 V; VIH 0.7 × VDD (3.5 V at 5 V); 0 = 0.4 µs high, 1 = 0.8 µs high (±150 ns); reset low above 50 µs |
| SK6812 | One wire, WS2812-compatible timing (unverified: maker's site blocked by robots.txt) | RGBW versions add a white channel |
| APA102 | Clock plus data (SPI) | No tight timing, since data is clocked; faster refresh (unverified: no maker datasheet reachable) |

Sources disagree: the older WS2812B datasheet gives a reset time above 50 µs; Worldsemi's current WS2812B-V5 datasheet asks for more than 280 µs, changes the bit timing (T0H 220–380 ns, T1H 580 ns–1 µs) and lowers VIH to 0.63 × VDD. Use 300 µs.

Current: up to 60 mA per pixel at full white; 20 mA per pixel is a rough average for mixed animations (Adafruit). Supply = pixels × 20 mA minimum, × 60 mA for full white.

Worked example (computed): 2 m of 144 LED/m strip = 288 pixels. Full white: 17.3 A. Typical: 5.8 A. With a firmware brightness cap of 40 % of full white: 6.9 A; choose a 5 V, 8 A supply and inject power at both ends and the middle (no pixel more than about 1 m from a feed).

Rules (Adafruit NeoPixel guide unless marked):

- Capacitor: 500 to 1000 µF, 6.3 V or higher, across the strip supply where it enters. The datasheet circuit adds 100 nF per LED (built into most strips).
- Data resistor: 300 to 500 Ω in series, at the end of the wire closest to the first pixel.
- Level: a 3.3 V MCU needs a level shifter for 5 V pixels, such as 74AHCT125 or 74HCT245; or power the first pixel from a lower voltage. Use a 74AHCT1G125 at 5 V right at the strip input for long data wires (common practice).
- Connection order: ground first, then 5 V, then data; power the pixels before or with the MCU so they are not powered through the data line. Join grounds of all supplies; connect each supply's 5 V to only its own strip section.
- Wire gauge: at 6 A, size wires and connectors per `pcb-design/references/power-and-thermal.md`; thin JST leads on strips are often the bottleneck (common practice).
- Fuse each injection feed (common practice).

## 11. Power, decoupling and grounding for motor loads

- Size the supply for the sum of stall currents of the loads that can start together, or soft-start them in firmware. Stagger relay and motor starts by 50 to 100 ms (common practice).
- Bulk capacitance at each driver: low-ESR electrolytic or polymer, 100 µF or more per amp of motor current is a common starting point (common practice); check the capacitor ripple-current rating. Add 100 nF ceramic at each supply pin.
- Regeneration: a decelerating or back-driven motor pumps current back into the supply. A supply that cannot sink current rises; batteries absorb it, bench supplies and diodes do not. Add capacitance, a TVS or a braking resistor circuit, and limit deceleration rate (common practice).
- Grounding: route the motor return straight from the driver to the supply negative terminal; join logic ground to it at one point near the supply or the driver's ground pin (`pcb-design/references/power-and-thermal.md` section 8.1). Keep the high-current loop (supply capacitor, driver, motor connector) small.
- Brown-outs: motor inrush can sag a shared rail below the MCU's brown-out threshold. Feed logic through a diode and its own capacitor or a separate regulator from the raw input (common practice) and see `embedded-firmware/references/persistence-and-power-fail.md`.
- Fuse every motor branch below the wiring rating.

## 12. Encoders and position feedback

- Quadrature encoders give two square waves 90° apart; direction comes from which leads. Counting every edge of both channels (4× decoding) gives four counts per cycle.
- Required count rate = CPR × 4 × rev/s. Example (computed): 500 CPR at 3000 rpm = 500 × 4 × 50 = 100 000 counts/s: use hardware (STM32 timer encoder mode, ESP32 PCNT; see `microcontrollers/references/*.md`), not GPIO interrupts.
- Open-collector encoder and hall outputs need pull-ups (4.7 to 10 kΩ, common practice) and an RC filter or Schmitt input against motor noise; 5 V encoders need level translation for 3.3 V MCUs.
- Mechanical rotary encoders (user knobs) bounce: filter with 10 kΩ / 10 nF RC or debounce in software (common practice).
- Magnetic angle sensors (I2C, SPI, PWM or analog output) give absolute position for FOC and servos; see `peripherals/references/imu-and-motion.md`.

## 13. Driver selection

| Load | Typical choice | Avoid |
|---|---|---|
| Small DC motor, 3 to 10 V, under 1.5 A | DRV8833 (two motors) or TB6612FNG | L293D, L298N |
| DC motor 6.5 to 45 V, under about 3 A | DRV8871 | L298N |
| DC motor, tens of amps | BTN8982TA half-bridges or a discrete MOSFET bridge with gate driver | Cheap modules without fusing |
| One-direction DC motor, pump or fan | Logic-level N-MOSFET plus Schottky diode | BJT at amps |
| BLDC | ESC (hobby) or FOC driver (DRV8313/DRV8316 class with SimpleFOC) | Driving phases from GPIOs |
| Bipolar stepper, quiet | TMC2209 (UART) | — |
| Bipolar stepper, simple | A4988, DRV8825 | — |
| Unipolar 28BYJ-48 | ULN2003A | — |
| RC servo | Timer PWM plus separate 5 to 6 V rail | Powering from the MCU regulator |
| Relays | ULN2003A / TPL7407L or N-MOSFET plus suppressor | GPIO directly |
| Solenoid, valve | N-MOSFET with peak-and-hold PWM, or DRV110 | Continuous full current |
| 4-wire fan | 25 kHz PWM via N-MOSFET, tach with pull-up | 12 V on pin 4 |
| WS2812 strip | Level shifter, series resistor, bulk capacitor, power injection | 3.3 V data on long wires |

## Sources

- https://www.ti.com/lit/ds/symlink/drv8833.pdf
- https://www.ti.com/lit/ds/symlink/drv8871.pdf
- https://toshiba.semicon-storage.com/info/TB6612FNG_datasheet_en_20141001.pdf?did=10660&prodName=TB6612FNG
- https://www.infineon.com/part/BTN8982TA
- https://www.st.com/resource/en/datasheet/l298.pdf
- https://www.ti.com/lit/ds/symlink/l293d.pdf
- https://docs.simplefoc.com/
- https://www.allegromicro.com/-/media/files/datasheets/a4988-datasheet.pdf
- https://www.ti.com/lit/ds/symlink/drv8825.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2202_TMC2208_TMC2224_datasheet_rev1.14.pdf
- https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5le.pdf
- https://www.ti.com/lit/ds/symlink/drv110.pdf
- https://cdn.noctua.at/preview/media/Noctua_PWM_specifications_white_paper.pdf
- https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf
- https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices
- https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels
- https://www.towerpro.com.tw/product/mg996r/
- http://www.world-semi.com/ws2812-family/
- https://www.world-semi.com/web/userfiles/productfile/WS2812B_V5WDatasheet_V6.1_EN.pdf
