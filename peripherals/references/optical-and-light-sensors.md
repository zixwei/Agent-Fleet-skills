# Optical and light sensors

Use this file to choose, wire and place sensors for light, infrared, reflection, optical distance, PIR motion and optical pulse. Neighbouring topics: transimpedance amplifier maths in `electronics-fundamentals/references/analog-and-opamps.md`; photodiode and LED physics in `electronics-fundamentals/references/semiconductors.md`; I2C pull-ups in `electronics-fundamentals/references/digital-interfaces.md`; optocouplers for isolated inputs in `pcb-design/references/protection-and-mains-safety.md` (section 11); ESP32-S3 pins in `pcb-design/references/esp32-hardware.md`; pulse counting in `embedded-firmware/references/io-patterns.md`; ultrasonic distance in `peripherals/references/environmental-and-analog-sensors.md`.

## Quick rules

- For "how bright is it in lux", use a digital ambient light sensor (OPT3001, VEML7700, BH1750), not an LDR or bare photodiode.
- Do not use CdS LDRs in products sold in the EU: cadmium is restricted and the only photoresistor exemption (Annex III point 40, professional audio optocouplers) expired on 31 December 2013.
- Integrate light readings over 100 ms (or a multiple): that holds exactly 10 flicker cycles at 100 Hz and 12 at 120 Hz (computed).
- Run photodiodes at 0 V bias into a transimpedance amplifier for low-light precision; reverse-bias them when you need speed.
- Size a phototransistor load resistor for the datasheet minimum on-current, then check speed: switching time grows roughly in proportion to the resistor (common practice).
- Feed slotted and reflective sensors into a Schmitt-trigger input; their edges are slow.
- Modulate IR emitters and subtract a dark reading; a daylight filter does not stop direct sun.
- Use a TSOP38238-class receiver for 38 kHz remotes, with 100 Ω + 4.7 µF on its supply (values from older Vishay datasheets; current ones show the filter without values).
- Drive IR LEDs through a transistor, within the pulse rating (TSAL6200: 100 mA DC, 200 mA at 50 % duty with 100 µs pulses).
- Watch I2C address 0x29: VL53L0X/L1X/L4CD/L5CX (0x52 in ST's 8-bit notation), TCS34725 and TSL2591 all use it. 0x39 is shared by APDS-9960, AS7341 and TCS34721/3. VEML7700 (fixed 0x10) clashes with the TFmini-S I2C default.
- Use XSHUT (LPn on the VL53L5CX) to re-address ST ToF sensors one at a time at every boot; the new address is lost at power-down (common practice).
- Mount ToF sensors right under the window (VL53L1X air gap < 0.4 mm without gasket; VL53L0X and VL53L4CD < 0.6 mm) and calibrate crosstalk on the finished assembly.
- Design ToF range for sunlight: a VL53L1X in long mode drops from 360 cm (dark) to 73 cm (strong ambient).
- Ignore PIR output for 30 s (Panasonic EKMC maximum) to about 60 s (HC-SR501) after power-up.
- PIR does not see through glass or acrylic; the polyethylene Fresnel lens must be the window.
- The AS7341 and the MAX30102 core need 1.7–2.0 V; plan a 1.8 V rail and I2C level compatibility.
- For cameras use an ESP32-S3 with PSRAM (8-bit DVP, PCLK up to 40 MHz); only the ESP32-P4 has MIPI-CSI.
- Keep optical sensors at least twice the height of nearby parts away from them (TI OPT3001 guidance).
- Correct lux for the window: lux_true = lux_raw / T (a 7.3 % window multiplies by 13.7, computed).

## 1. Photodiodes

A photodiode turns light into a current proportional to irradiance. It is the most linear and fastest discrete detector, but it needs an amplifier.

### 1.1 Photovoltaic versus photoconductive

| Mode | Bias | Dark current | Capacitance | Speed | Use for |
|---|---|---|---|---|---|
| Photovoltaic | 0 V across the diode (TIA virtual ground) | effectively zero, so lowest noise and offset | highest | slower | precision low-light, lux, UV index |
| Photoconductive | reverse bias, typically 3–10 V | flows and doubles roughly every 10 °C (common practice) | lower | faster | pulse detection, optical links, ToF-style receivers |

Reference data for the Vishay BPW34 (7.5 mm² area, 430–1100 nm, peak 900 nm):

| Parameter | Value | Condition |
|---|---|---|
| Dark current | 2 nA typ, 30 nA max | VR = 10 V |
| Capacitance | 70 pF | VR = 0 V |
| Capacitance | 25 pF typ, 40 pF max | VR = 3 V |
| Short-circuit current | 70 µA | 1 klx |
| Rise/fall time | 100 ns | VR = 10 V, RL = 1 kΩ, 820 nm |
| Maximum reverse voltage | 60 V | |

A 3 V reverse bias cuts capacitance from 70 pF to 25 pF, nearly tripling bandwidth for the same load. Vishay's speed note lists the levers: shorter wavelength (slower above 850 nm), higher reverse voltage, lower load resistance (τ = RC).

### 1.2 Transimpedance amplifier

Photodiode from the inverting input to ground (or bias), feedback resistor Rf: Vout = I_ph × Rf. Use a CMOS-input, rail-to-rail op-amp with picoamp bias current. Always fit the feedback capacitor Cf; without it the diode capacitance makes the stage ring or oscillate. Cf and bandwidth maths are in `electronics-fundamentals/references/analog-and-opamps.md`.

Worked example (computed): a BPW34 at 1 klx gives about 70 µA; for 2.3 V full scale, Rf = 2.3 V / 70 µA ≈ 33 kΩ. At 100 lx the output is 0.23 V, far above a 12-bit LSB (0.8 mV at 3.3 V). One resistor cannot cover 10 lx to 100 klx; switch Rf or use a digital ALS.

Footprint for the SMD BPW34S variant (Osram): `OptoDevice:Osram_BPW34S-SMD`.

## 2. Phototransistors

A phototransistor is a photodiode driving its own base: 100 to 1000 times more current, less linearity, much lower speed. Use it for presence, slot and reflective detection.

Load resistor for switching use:

1. Take the minimum on-current at your LED drive (ITR9606: IC(on) 0.5 mA minimum at IF = 20 mA).
2. Common-emitter output (RL from VCC to collector, low when lit): RL ≥ (VCC − VOL) / IC(on,min) = (3.3 − 0.4) / 0.5 mA = 5.8 kΩ; choose 10 kΩ (computed).
3. Check speed: ITR9606 tr = tf = 15 µs at RL = 1 kΩ, so expect about 150 µs at 10 kΩ (computed, common-practice scaling).
4. If too slow, lower RL and raise LED current, or use an emitter-follower output. Vishay AN41: turn-off time rises with load resistance, and common-collector circuits avoid Miller multiplication and are often much faster.

For analog light level, keep VCE above about 1 V at the brightest light (common practice).

## 3. LDRs (photoresistors)

- Slow (tens of ms to rise, seconds to recover from bright light) with wide spread and light-history effects (common practice). Fine for a dusk switch only.
- RoHS restricts cadmium to 0.01 % (100 ppm) by weight in homogeneous materials, ten times stricter than the 0.1 % limit for lead and the other listed substances (Directive 2011/65/EU Annex II, as replaced by Delegated Directive (EU) 2015/863). Directive 2012/51/EU added Annex III point 40, "Cadmium in photoresistors for analogue optocouplers applied in professional audio equipment", expiring 31 December 2013; nothing covers a CdS cell in a consumer product.
- Replace with a phototransistor or a digital ALS. For a hobby build KiCad has `OptoDevice:R_LDR_5.0x4.1mm_P3mm_Vertical` and similar.

## 4. Ambient light sensors

| Part | Maker | Range | Resolution / channels | Supply | I2C address | Notes |
|---|---|---|---|---|---|---|
| BH1750FVI | Rohm | 1–65535 lx (about 0.11–100000 lx with sensitivity adjust) | 1 lx (H-res, 120 ms), 0.5 lx (H-res2), 4 lx (L-res, 16 ms); peak 560 nm | VCC 2.4–3.6 V, DVI 1.65 V to VCC | 0x23 (ADDR low), 0x5C (ADDR high) | DVI is an asynchronous reset: hold it low at least 1 µs after VCC rises |
| VEML7700 | Vishay | up to 140000 lx (gain 1/8, 25 ms) | 0.0042 lx/step (gain 2, 800 ms); gains ×1, ×2, ×1/8, ×1/4; IT 25–800 ms | 2.5–3.6 V | 0x10 fixed | Shutdown 0.5 µA; side-view (-TR) and top-view (-TT) packages; resolution tables in Vishay's application note |
| TSL2591 | ams OSRAM | 188 µlx to 88000 lx (Adafruit; not stated in the ams datasheet); 600M:1 dynamic range | CH0 visible+IR, CH1 IR; gains 1×, ~25×, ~400×, ~9200×; IT 100–600 ms | 2.7–3.6 V | 0x29 (also answers 0x28) | Lux from an empirical formula in the driver; TSL25913 variant has a 1.8 V bus |
| OPT3001 | TI | 0.01–83865 lx, automatic ranging | 23-bit effective; IT 100 or 800 ms; > 99 % IR rejection | 1.6–3.6 V, 5.5 V-tolerant I/O | 0x44 (ADDR GND), 0x45 (VDD), 0x46 (SDA), 0x47 (SCL) | 1.8 µA active; best photopic match of the group; USON-6 2 × 2 mm |
| LTR-390UV-01 | Lite-On | ALS dynamic range 1:18,000,000 plus a UV channel | 13–20-bit, 12.5–400 ms | 1.7–3.6 V | 0x53 | UV index = counts / 2300 × WFAC at gain 18, 20-bit; ±20 % above UVI 5 |

- Default for a product: OPT3001 (auto-ranging, four addresses) or VEML7700 (cheap, one address). BH1750 suits hobby modules but 1 lx resolution is weak at night. TSL2591 for very low light or IR correction. LTR-390 for UV index; calibrate WFAC behind any non-clear window.
- KiCad footprint for the TSL2591: `OptoDevice:AMS_TSL25911FN`.

## 5. Colour and spectral sensors

| Part | Channels | Supply | I2C address | Notes |
|---|---|---|---|---|
| TCS34725 | R, G, B, clear; IR-block filter; 16-bit; gains 1/4/16/60×; IT 2.4–614 ms | 2.7–3.6 V | 0x29 (TCS34721 and TCS34723 are 0x39; '23 and '27 have a 1.8 V bus) | 3.8M:1 dynamic range; use a white LED and a shroud for object colour |
| AS7341 | 8 visible bands F1–F8 (415, 445, 480, 515, 555, 590, 630, 680 nm), clear, NIR, flicker; 6 parallel 16-bit ADCs via SMUX | VDD 1.7–2.0 V | 0x39 | 11 channels need two SMUX passes; LED driver sink 4–258 mA; OLGA-8 3.1 × 2 mm, footprint `Package_LGA:AMS_OLGA-8_2x3.1mm_P0.8mm` |
| APDS-9960 | RGB+clear, proximity, gesture (four directional photodiodes and built-in IR LED) | VDD 2.4–3.6 V, LED supply 3.0–4.5 V | 0x39 | LED current 12.5–100 mA plus boost to 300 %; footprint `Sensor:Avago_APDS-9960` |

Rules:

- Measure object colour with a controlled light source, a black shroud and a fixed distance.
- AS7341 flicker detection: the datasheet text says 50/60 Hz, the registers say 100/120 Hz; lamp ripple is at twice mains.
- APDS-9960: Broadcom recommends separate supplies (1 µF at VDD, 1 µF at LEDA, ≥ 10 µF at the LED regulator); with one supply, 22 Ω in series with VDD plus 1 µF, and a separate LED supply above 100 mA.

## 6. IR remote receivers

### 6.1 Parts

| Part | Supply | Current | Carrier | Notes |
|---|---|---|---|---|
| TSOP38238 (Vishay, AGC2) | 2.0–5.5 V | 0.35 mA typ | 38 kHz | Legacy, tolerant of long-burst codes; MINICAST package, pins 1 OUT, 2 GND, 3 VS, 2.54 mm pitch; footprint `OptoDevice:Vishay_MINICAST-3Pin` |
| TSOP38438 (AGC4) | 2.0–5.5 V | 0.35 mA typ | 38 kHz | Better suppression of LED lamps and LCD backlights; shorter allowed bursts |
| Other TSOP382xx / 384xx | | | 30, 33, 36, 40, 56 kHz | Match the remote: RC-5 uses 36 kHz, NEC 38 kHz (common practice) |
| VS1838B and similar clones | about 2.7–5.5 V (unverified: no maker datasheet found) | | 38 kHz | No authoritative datasheet; sensitivity and noise immunity vary by batch. Use for hobby builds only |

TSOP382 burst rules: at least 10 carrier cycles per burst; after 10–70 cycles, a gap of at least 12 cycles; longer bursts need a gap above 5 × burst length; at most 1700 short bursts per second. TSOP384: 35 cycles and 15 × burst length. A home-made protocol (an IR beam-break, for example) that breaks these rules gets muted by the AGC.

### 6.2 Circuit

- Output is active low while the carrier is present (VOL 100 mV at 0.5 mA); connect it straight to a GPIO.
- Supply filter: 100 Ω series and 4.7 µF from VS to GND at the pins. The values come from Vishay's older TSOP11.. datasheet ("R1 + C1 recommended to suppress power supply disturbances"); current TSOP322/382/45 datasheets show R1 and C1 without values. 0.45 mA maximum drops 45 mV across 100 Ω (computed).
- Keep the receiver away from switching regulators, relay coils and the antenna (common practice).

### 6.3 NEC protocol basics

| Element | Timing |
|---|---|
| Carrier | 38 kHz, 1/4 to 1/3 duty |
| Leader | 9 ms burst, 4.5 ms space |
| Bit | 560 µs burst, then space; "0" = 1.125 ms total, "1" = 2.25 ms total |
| Frame | 8-bit address, inverted address, 8-bit command, inverted command; LSB first; final 560 µs trailer burst |
| Extended NEC | 16-bit address (no inverted address check), command still inverted |
| Repeat | 9 ms burst, 2.25 ms space, 560 µs burst, while the key is held |

Sources disagree: Vishay's IR data-format note builds each NEC burst from 22 carrier cycles of 26.3 µs (about 580 µs, computed) and repeats frames in 108 ms slots; SB-Projects gives 560 µs bursts and a 110 ms repeat period; 562.5 µs (half of 1.125 ms) is also widely quoted (common practice). Decode with ±25 % windows and all of these work (common practice). A standard frame lasts about 68 ms (computed).

Decode with a capture peripheral (ESP32 RMT, STM32 input capture) or Arduino-IRremote; see `microcontrollers/references/esp-family.md`.

## 7. IR LEDs and driving them

Reference part: Vishay TSAL6200 (5 mm, 940 nm, ±17°).

| Parameter | Value |
|---|---|
| Continuous IF | 100 mA |
| Peak IF | 200 mA at tp/T = 0.5, tp = 100 µs |
| Surge IF | 1.5 A at tp = 100 µs |
| VF | 1.35 V typ at 100 mA; 2.2 V typ at 1 A pulsed |
| Radiant intensity | 72 mW/sr typ at 100 mA; 600 mW/sr at 1 A pulsed |
| Rise/fall | 15 ns |

Driver:

- Low-side NPN (2N3904 class, 1 kΩ base resistor from 3.3 V) or logic-level N-MOSFET, with the LED and series resistor from the supply.
- Resistor for 100 mA peak from 5 V: (5 − 1.35 − 0.2) / 0.1 = 34.5 Ω, use 33 Ω. At 1/3 carrier duty and 50 % code duty the average is about 17 mA (computed).
- Put 10–100 µF at the LED supply so bursts come from the capacitor (common practice).
- Generate the carrier in hardware (ESP32 RMT carrier modulation, or a gated PWM timer), not by bit-banging.
- Use 940 nm LEDs with TSOP receivers (tested at 950 nm, response falling off below about 800 nm); 850 nm LEDs glow faintly red.

## 8. Reflective and slotted optical sensors

### 8.1 Reflective (TCRT5000 and similar)

Vishay TCRT5000: 950 nm emitter (table: 940 nm at 100 mA), IF 60 mA maximum (3 A surge for 10 µs), VF 1.25–1.5 V at 60 mA; phototransistor IC 1 mA typ (0.5–2.1 mA) at IF = 10 mA, VCE = 5 V; peak operating distance 2.5 mm; usable range 0.2–15 mm (collector current above 20 % of peak); daylight-blocking filter; VCEO 70 V.

- Use for line following, paper-present and edge detection; it is not a distance sensor.
- Emitter resistor at 3.3 V for 20 mA: (3.3 − 1.2) / 0.02 ≈ 100 Ω (computed).
- Ambient rejection: read the detector with the LED on and off and subtract (common practice).
- Footprint for the related Vishay CNY70: `OptoDevice:Vishay_CNY70`.

### 8.2 Slotted opto-interrupters and encoders

Everlight ITR9606: IF 50 mA continuous (1 A at 100 µs, 1 %), VF 1.2 V typ at 20 mA, IC(on) 0.5–10 mA at IF = 20 mA, dark current 100 nA maximum, tr = tf = 15 µs at RL = 1 kΩ, VCEO 30 V, 940 nm. KiCad has the related fork sensor `OptoDevice:Everlight_ITR9608-F`; the ITR9606 package differs, so draw or verify against the datasheet.

- Code wheels: two interrupters a quarter slot pitch apart give quadrature; count with a hardware decoder (ESP32 PCNT, STM32 timer encoder mode).
- Keep the edge rate (slots × rev/s) below about one fifth of 1 / (tr + tf) at your RL (common practice): roughly 600 Hz for the 10 kΩ example in section 2.
- Add a Schmitt buffer (74LVC1G17 class) or input hysteresis (see `embedded-firmware/references/io-patterns.md`).
- Dust and water in the slot cause missed counts in wash-bay or outdoor machines; shroud it (common practice).

## 9. Time-of-flight distance sensors

| Part | Range | FoV | Rate | Supply | Notes |
|---|---|---|---|---|---|
| VL53L0X | up to 2 m (1.2 m typical profiles; outdoors 80 cm white, 50 cm grey) | 25° | timing budget 20–200 ms, default 33 ms | AVDD 2.6–3.5 V; IOVDD 1.8 V default or 2.8 V mode | Active, longevity to 12/2029; peak 40 mA; footprint `OptoDevice:ST_VL53L0X` |
| VL53L1X | up to 4 m (dark long mode 360 cm; strong ambient 73 cm) | 27°, programmable ROI down to 4 × 4 SPADs (~15°) | up to 50 Hz; budget 20–1000 ms | AVDD 2.6–3.5 V; 2.8 V nominal | I2C up to 400 kHz; 16 mA average ranging; footprint `Sensor_Distance:ST_VL53L1x` |
| VL53L4CD | 1–1200 mm | 18° | up to 100 Hz | 2.8 V | Short range and proximity; I2C up to 1 MHz |
| VL53L5CX | up to 4 m; 4 × 4 or 8 × 8 zones | 65° diagonal | up to 60 Hz (specs at 30 Hz 4 × 4, 15 Hz 8 × 8) | AVDD 2.8 or 3.3 V, IOVDD 1.8/2.8/3.3 V | About 45 mA AVDD + 50 mA IOVDD while ranging; LPn pin with 47 kΩ pull-up; I2C up to 1 MHz |
| TMF8801 (ams OSRAM) | 20–2500 mm | receiver 24–37° | | 2.7–3.3 V, I/O levels for 1.8 V pull-ups | 0x41; needs a firmware patch loaded by the host for full performance; calibration data stored on the host and written back at every power-up |

All the ST parts default to 7-bit address 0x29 (written 0x52 in ST documents).

### 9.1 Several sensors on one bus

1. Wire each XSHUT (VL53L5CX: LPn) to its own GPIO with a 10 kΩ pull-up (LPn: 47 kΩ). ST requires XSHUT to be driven, never floating, and raised only after AVDD is present.
2. At boot hold all XSHUT low.
3. Raise one, wait for boot (VL53L0X: up to 1.2 ms), set the new address through the driver, move to the next.
4. Repeat after any brown-out; the address is lost at power-down (common practice).
5. Short of GPIOs, use an I2C multiplexer (TCA9548A class); see `electronics-fundamentals/references/digital-interfaces.md`.

### 9.2 Cover window

ST AN5231 (single-zone ToF cover glass):

| Item | Guideline |
|---|---|
| Material | Single material, transmission above 85 %: PMMA 94 %, acrylic 92 %, tempered glass or polycarbonate 85–88 %. PET (80 %) not recommended |
| Transmittance at 940 nm | above 87 % over 930–950 nm |
| Haze | below 2 % visible, below 1 % at 940 nm |
| Long range (> 2 m) | cover thickness < 0.6 mm, air gap < 0.4 mm, total ≤ 1 mm |
| Below 1 m | thickness < 1.5 mm, air gap < 0.5 mm, total ≤ 2 mm, gasket required |
| Air gap without gasket | VL53L0X < 0.6 mm, VL53L4CD < 0.6 mm, VL53L1X < 0.4 mm |
| Air gap with gasket | VL53L0X < 1.0 mm, VL53L4CD < 1.0 mm, VL53L1X ≤ 1.0 mm |
| Tilt | below 10°, roll below 5° |
| Best topology | two-hole window or two-glass adapter with a barrier between emitter and receiver |

- Size the window holes from the datasheet cones plus assembly tolerance (ST supplies a calculator).
- Calibrate offset (10 cm target) and crosstalk on the finished product, store the values in flash and load them at boot (`embedded-firmware/references/persistence-and-power-fail.md`).
- Fingerprints and dust increase crosstalk; other 940 nm emitters nearby reduce range, so time-multiplex them.

### 9.3 Lidar modules

Benewake TFmini-S: 0.1–12 m at 90 % reflectivity, 0.1–7 m at 10 %; ±6 cm to 6 m, ±1 % beyond; 1–1000 Hz (default 100 Hz); 850 nm; 2° FoV; 70 klx ambient immunity; 5 V ± 0.1 V, 140 mA average, 200 mA peak; UART 115200 baud at 3.3 V LVTTL, or I2C at default 0x10. Take the frame format from the TFmini-S user manual. Add 100 µF bulk at its connector (common practice).

## 10. PIR motion sensors

| Part | Supply | Idle current | Output | Hold time | Range | Warm-up |
|---|---|---|---|---|---|---|
| HC-SR501 module (BISS0001-based) | 4.5–20 V (spec list says 5–20 V) | < 50 µA | 3.3 V high / 0 V | adjustable, about 0.3 s to 5 min (one section says 5–300 s) | 3–7 m, adjustable; < 110–120° cone | about 1 min, output may pulse 0–3 times |
| AM312 mini module | 2.7–12 V | 0.1 mA | digital | 2 s fixed, repeatable trigger | 3–5 m, ≤ 100° | not stated |
| Panasonic EKMC (PaPIRs VZ, e.g. EKMC1600100) | 3.0–6.0 V | 170 µA typ, 300 µA max | digital, ≥ VDD − 0.5 V, 100 µA max | none, follows motion | depends on lens variant | 30 s maximum; output undefined meanwhile |

HC-SR501 settings:

- Jumper H (default): retriggerable, each motion restarts the hold timer. Jumper L: output drops when the timer ends even if motion continues.
- Potentiometers: sensitivity (clockwise, up to about 7 m) and hold time (clockwise, longer). Block time 2.5 s after the output drops.
- Mount it so people cross the field sideways; dual-element sensors respond poorly to motion straight toward the lens.
- Supply range is 4.5–20 V because of the on-board regulator; do not feed it 3.3 V.

False triggers and misses (Panasonic list, applies to all PIRs): small animals, sunlight, incandescent lamps, car headlights, HVAC air, humidifier vapour, glass or acrylic in front of the sensor, very slow or very fast motion, and low contrast when the room is near body temperature. Pyroelectric elements also give rare spurious pulses; if a false alarm is costly, require two pulses within a window.

- Power PIRs from a quiet rail; Panasonic gives noise immunity of only ±20 V square waves and ESD damage at ±200 V. Add 10 µF + 100 nF at the module (common practice).
- For battery sensors use an AM312 or a Panasonic EKMB-series PIR (1, 2 or 6 µA standby versions, against 170 µA for EKMC) and wake the MCU on the output edge.

## 11. Heart rate and SpO2 (MAX30102)

| Parameter | Value |
|---|---|
| I2C address | 0x57 (write 0xAE, read 0xAF), up to 400 kHz |
| VDD (core) | 1.7–2.0 V |
| VLED+ | 3.1–5.0 V |
| LEDs | red 660 nm, IR 880 nm, 0–50 mA each |
| ADC | 15–18 bit depending on pulse width (69–411 µs), 50–3200 samples/s |
| FIFO | 32 samples |
| INT | open-drain, active low, pull-up up to 5 V |
| Package | 14-pin OESIP, 5.6 × 3.3 × 1.55 mm; footprint `OptoDevice:Maxim_OLGA-14_3.3x5.6mm_P0.8mm` |

- Two rails: 1.8 V VDD and 3.3 V VLED. Logic thresholds follow VDD (VIH ≥ 0.7 × VDD); many cheap modules pull SDA/SCL to 1.8 V, which some 3.3 V MCUs read unreliably (common practice).
- Ambient light cancellation handles up to 200 µA; still shade the sensor with a finger clip or dark housing.
- SpO2 needs an algorithm and calibration against a reference oximeter; a hobby build is not a medical device.

## 12. Camera modules (brief)

- DVP (8-bit parallel data, PCLK, VSYNC, HREF, XCLK, SCCB control) on ESP32, ESP32-S2 and ESP32-S3; MIPI-CSI only on ESP32-P4. Only 8-bit DVP is supported; take the upper 8 bits of a 10-bit sensor.
- ESP32-S3: PCLK up to 40 MHz; XCLK is divided from 80 MHz, so use 20 or 10 MHz. Lower XCLK on frame-buffer overflow (FB-OVF) errors.
- esp32-camera supports OV2640 (2 MP), OV5640 (5 MP), GC2145, GC0308 and others. Espressif lists OV5640 at 1600 × 1200, 25 fps JPEG on the S3. The S3 has no hardware JPEG encoder, so above about 1024 × 720 use a sensor with JPEG output.
- Use a module with PSRAM and set `fb_count` to at least 2.
- Camera sensors need clean low-voltage rails: Espressif's ESP32-S3-EYE feeds its camera from a 2.8 V LDO and a 1.5 V LDO on the main board, separate from the other supplies. Some modules carry these LDOs themselves; read the module schematic to see which rails the host must provide. Give PWDN and RESET their own GPIOs.
- A DVP camera takes 16 GPIOs (8 data, PCLK, VSYNC, HREF, XCLK, SIOD, SIOC, PWDN, RESET; computed); plan pins early (`pcb-design/references/esp32-hardware.md`, section 10).

## 13. Flame, UV, smoke and fibre (brief)

- "Flame sensor" modules are an IR phototransistor and a comparator that also respond to sun and lamps; demonstrators only, never safety devices (common practice).
- UV: GUVA-S12SD (Genicom), 240–370 nm, about 113 nA per mW/cm² at 352 nm, 0 V bias into a TIA. For calibrated UV index use the LTR-390UV.
- Optical smoke: ADI ADPD188BI integrates the front end, a blue and an IR LED and two photodiodes (3.8 × 5 × 0.9 mm) for UL-217 and EN-54 designs. A smoke alarm needs the chamber, algorithm and certification; do not improvise one.
- Isolation: optocouplers and creepage rules are in `pcb-design/references/protection-and-mains-safety.md`, section 11. For long noisy runs, plastic optical fibre gives galvanic isolation; KiCad has `OptoDevice:Toshiba_TOTX170_TOTX173_TOTX193_TOTX194`, `OptoDevice:Toshiba_TORX170_TORX173_TORX193_TORX194` and `OptoDevice:AGILENT_HFBR-152x` / `OptoDevice:AGILENT_HFBR-252x`.

## 14. Ambient light and sunlight

Full sunlight reaches roughly 100 klx with strong near-IR; indoor lighting is 100–1000 lx (common practice).

| Sensor type | What sunlight does | Mitigation |
|---|---|---|
| Digital ALS | Saturates at its range limit (BH1750 65535 lx default, OPT3001 83 klx) | Use auto-range (OPT3001) or low gain; add a neutral-density window and scale |
| Photodiode + TIA | Output clips | Smaller Rf, AC coupling for pulsed signals, IR-cut or optical filter |
| Reflective IR (TCRT5000) | Detector saturates, reads "object present" | Modulate the emitter and subtract, shroud, or sync detection |
| IR receiver (TSOP) | Supply current rises (0.45 mA typ at 40 klx), sensitivity falls | Recess the receiver, add a dark IR-pass window |
| ToF | Ambient photons raise noise; VL53L1X long mode 360 cm drops to 73 cm | Short distance mode, longer timing budget, shade |
| PIR | Direct sun and moving shadows cause triggers | Aim away from windows, hood the lens |
| Lidar (TFmini-S) | Rated to 70 klx | Expect reduced range above that |

Mains lamps ripple at twice line frequency; integrate over multiples of 10 ms and 8.33 ms (100 ms satisfies both, computed).

## 15. Enclosure windows and IR-transmissive plastics

- Visible-light sensors: clear PMMA or polycarbonate, or a light tint. TI notes dark windows pass 5–30 % of visible light, some below 1 %; use the lightest window allowed and scale by 1/T measured on the real part.
- Give an ALS at least ±35°, ideally ±45° field of view (OPT3001 half-power angle 47°). Avoid grilles and light pipes unless characterised.
- IR parts behind a black window: use IR-transmitting, visibly opaque plastic (for example ACRYLITE IR-transmitting black grades 8C42, 9C20, 8C042, 9K020) or IR ink, and get the transmission curve at 850 or 940 nm from the supplier.
- PIR: polyethylene Fresnel lenses pass far IR (about 5–14 µm, common practice); glass, PMMA and polycarbonate block it.
- Put a black barrier (gasket or foam) between emitter and detector under a shared window, and keep status LEDs and backlights away from light sensors.
- Clean optical faces only with deionised water or isopropyl alcohol (TI); wash flux off before fitting windows (common practice).

## 16. Selection table

| Need | First choice | Alternatives | Avoid |
|---|---|---|---|
| Lux, mains-powered product | OPT3001 | VEML7700 | CdS LDR |
| Lux, hobby module | BH1750 | VEML7700 breakout | |
| Very low light, IR separate | TSL2591 | photodiode + switched-gain TIA | |
| UV index | LTR-390UV | GUVA-S12SD + TIA | |
| Object colour | TCS34725 with white LED and shroud | AS7341 | APDS-9960 for precise colour |
| Spectrum (8 bands) | AS7341 | | |
| Gesture or proximity at a few cm | APDS-9960 | VL53L4CD | |
| IR remote receive | TSOP38438 (or TSOP38238 for old remotes) | VS1838B for hobby | Bare photodiode |
| IR transmit | TSAL6200 + transistor | | GPIO-driven LED |
| Line or edge detection, 1–10 mm | TCRT5000 with modulated LED | | |
| Slot / encoder | ITR9606 class + Schmitt buffer | Hall sensor (see environmental file) | |
| Distance 0–1.2 m | VL53L4CD | VL53L0X | HC-SR04 for soft targets (see environmental file) |
| Distance to 4 m, indoor | VL53L1X | TMF8801 (to 2.5 m) | |
| Multizone depth 8 × 8 | VL53L5CX | | |
| Distance to 12 m | TFmini-S | | |
| People presence, mains | Panasonic EKMC | HC-SR501 | |
| People presence, battery | Panasonic EKMB or AM312 | | HC-SR501 (regulator and 1 min warm-up) |
| Pulse / SpO2 demo | MAX30102 | | |
| Camera on MCU | OV2640 / OV5640 on ESP32-S3 with PSRAM | ESP32-P4 for MIPI | |

## Sources

- https://www.vishay.com/docs/82491/tsop382.pdf
- https://www.vishay.com/docs/82489/tsop322.pdf
- https://www.vishay.com/docs/82460/tsop45.pdf
- https://webpages.charlotte.edu/~jmconrad/ECGR6090-2004-01/labs/82006.pdf (Vishay TSOP11.. datasheet)
- https://www.vishay.com/docs/84286/veml7700.pdf
- https://www.mouser.com/datasheet/2/348/bh1750fvi-e-186247.pdf
- https://www.ti.com/lit/ds/symlink/opt3001.pdf
- https://cdn-learn.adafruit.com/assets/assets/000/078/658/original/TSL2591_DS000338_6-00.pdf
- https://www.adafruit.com/products/1980
- https://www.mouser.com/datasheet/2/239/LTR-390UV_Final_%20DS_V1%201-1145336.pdf
- https://cdn-shop.adafruit.com/datasheets/TCS34725.pdf
- https://cdn.sparkfun.com/assets/f/a/5/1/2/AS7341_DS-Spect_Datasheet.pdf
- https://cdn.sparkfun.com/assets/learn_tutorials/3/2/1/Avago-APDS-9960-datasheet.pdf
- https://www.sbprojects.net/knowledge/ir/nec.php
- https://www.vishay.com/docs/81010/tsal6200.pdf
- https://www.epfl.ch/campus/associations/robopoly/wp-content/uploads/2018/09/TCRT5000.pdf (Vishay TCRT5000 datasheet)
- https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/Everlight-Elec-ITR9606_C264271.pdf
- https://www.vishay.com/docs/81521/bpw34.pdf
- https://www.vishay.com/docs/83590/fastswit.pdf (Vishay AN41, phototransistor switching)
- https://www.vishay.com/docs/48454/48454.pdf (Vishay photodiode speed note)
- https://www.legislation.gov.uk/eudr/2012/51/adopted
- https://www.st.com/en/imaging-and-photonics-solutions/vl53l0x.html
- https://www.st.com/resource/en/datasheet/vl53l0x.pdf
- https://www.st.com/en/imaging-and-photonics-solutions/vl53l1x.html
- https://www.st.com/resource/en/datasheet/vl53l1x.pdf
- https://www.st.com/en/imaging-and-photonics-solutions/vl53l4cd.html
- https://www.st.com/en/imaging-and-photonics-solutions/vl53l5cx.html
- https://www.st.com/resource/en/datasheet/vl53l5cx.pdf
- https://www.st.com/resource/en/application_note/an5231-cover-glass-guidelines-for-the-singlezone-timeofflight-sensor-stmicroelectronics.pdf
- https://cdn.sparkfun.com/assets/c/6/2/0/d/TMF8801_Datasheet.pdf
- https://en.benewake.com/uploadfiles/2024/04/20240426140025367.pdf (TFmini-S datasheet)
- https://courses.ece.cornell.edu/ece5990/ECE5725_Spring2020_Projects/May_15_Demo/Smart%20Lock/W_pp445_yl656/datasheet/31227sc.pdf (HC-SR501 datasheet)
- https://oldshop.soldered.com/productdata/2022/03/Soldered_AM312_datasheet.pdf
- https://www.tti.com/content/dam/tti-commons/supplier/panasonic/ecom/panasonic-ekmc160511-datasheet.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX30102.pdf
- https://docs.espressif.com/projects/esp-techpedia/en/latest/esp-friends/solution-introduction/camera/dvp-mipi-csi-camera-solution.html
- https://docs.espressif.com/projects/esp-faq/en/latest/application-solution/camera-application.html
- https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2312271900_Genicom-GUVA-S12SD_C7200747.pdf
- https://www.analog.com/en/products/adpd188bi.html
- https://www.acplasticsinc.com/media/documents/UACI_150033_Infrared_Transmitting_Extruding_Acrylic_Product_Data_HR.PDF
- https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32015L0863
- https://www.legislation.gov.uk/eudr/2011/65/annex/II
- https://www.vishay.com/docs/80071/dataform.pdf
- https://na.industrial.panasonic.com/products/sensors/sensors-automotive-industrial-applications/lineup/pir-motion-sensor-papirs
- https://raw.githubusercontent.com/espressif/esp-who/master/docs/en/get-started/ESP32-S3-EYE_Getting_Started_Guide.md
