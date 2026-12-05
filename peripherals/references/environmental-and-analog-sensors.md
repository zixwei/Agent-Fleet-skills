# Environmental and analog sensors

Use this file to choose and wire sensors for temperature, humidity, pressure, gas and air quality, current, voltage and energy, external ADCs and load cells, ultrasonic distance and level, GNSS, magnetic switches and flow meters. Neighbouring topics: thermistor maths (Steinhart-Hart, Beta), dividers and op-amp front ends in `electronics-fundamentals/references/analog-and-opamps.md`; I2C pull-ups, level shifting and multiplexers in `electronics-fundamentals/references/digital-interfaces.md`; MCU ADC quirks in `microcontrollers/references/esp-family.md` and `embedded-firmware/references/io-patterns.md` (section 9); pulse inputs in `embedded-firmware/references/io-patterns.md` (section 4); mains isolation in `pcb-design/references/protection-and-mains-safety.md`; optical and ToF distance in `peripherals/references/optical-and-light-sensors.md`; microphones in `peripherals/references/storage-audio-and-timekeeping.md`.

## Quick rules

- Temperature by job: NTC for cheap 0–100 °C, digital I2C chips for board and room air, DS18B20 for cabled probes, PT100/PT1000 with MAX31865 for precision to a few hundred °C, thermocouples above that.
- Keep temperature and humidity sensors away from the MCU, radio, regulators and LEDs: board edge, slotted thermal island, or a cable.
- Read register 0xD0 on any "BME280": 0x60 is a BME280, 0x58 is a BMP280 with no humidity.
- DHT11 (±2 °C, ±5 %RH) is a demo part. Use SHT4x, SHT3x or AHT20 for real work.
- Measure CO2 with NDIR (SCD40/SCD41). eCO2 from VOC sensors (SGP30, CCS811, BME680) is an estimate, not CO2.
- MQ gas sensors are threshold demonstrators: 5 V heater near 0.8 W (computed), 48 h preheat, strong temperature and humidity dependence.
- Measure DC current with a shunt monitor (INA226 to 36 V, INA228 to 85 V). Use Hall sensors only when you need isolation, and expect their noise.
- Size the shunt so full-scale current uses 50–80 % of the monitor's range; Kelvin-connect it and check I²R.
- Fit the burden resistor to a current-output CT (SCT-013-000) before it goes round a live cable.
- HLW8012/BL0937 boards put the MCU at mains potential. Never attach USB or a debugger while mains is connected.
- Keep ADC inputs between GND and VDD whatever the PGA range (ADS1115: never above VDD + 0.3 V).
- Divide the HC-SR04 5 V echo to 3.3 V (1 kΩ over 2 kΩ gives 3.33 V, computed); ping no faster than every 60 ms.
- Check capacitive soil sensors for an NE555, a missing regulator and unsealed edges before use at 3.3 V (common practice).
- GNSS needs sky view, a ground plane or a biased active antenna, a backup supply for hot starts, and distance from radios and switchers.
- Plan I2C addresses early; hot spots are 0x40, 0x44, 0x48 and 0x76/0x77 (section 11).
- Calibrate in place (offset for temperature, two points for humidity and load cells) and store constants in non-volatile memory.
- Use insulated-junction thermocouple probes; MAX31855-class converters flag a short to GND as a fault.

## 1. Temperature

### 1.1 Choosing

| Method | Range | Typical accuracy | Interface | Use for |
|---|---|---|---|---|
| NTC thermistor | −40 to 125 °C | ±0.5–2 °C, part and calibration dependent | ADC + divider | Cheap probes, batteries, heatsinks |
| PT100/PT1000 + MAX31865 | sensor-limited, to several hundred °C | MAX31865 0.5 °C total | SPI | Liquids, process, food |
| Thermocouple + MAX31855/31856/MCP9600 | type-limited, −270 to 1800 °C | K-type ±2 °C (MAX31855, −200 to 700 °C) | SPI or I2C | Ovens, kilns, exhausts |
| DS18B20 | −55 to 125 °C | ±0.5 °C (−10 to 85 °C) | 1-Wire | Cabled, multi-point |
| TMP117 | −55 to 150 °C | ±0.1 °C (−20 to 50 °C) | I2C | Reference-grade air or surface |
| TMP102 / LM75 / MCP9808 | −40 to 125 °C | 0.5–3 °C | I2C | Board temperature |
| MCU internal sensor | die only | several °C | internal | Chip protection only |

### 1.2 NTC thermistors

- Feed the divider from the ADC reference so supply variation cancels (ratiometric, common practice). Make the fixed resistor equal to the NTC resistance at the middle of the range of interest.
- Convert with Beta or Steinhart-Hart (`electronics-fundamentals/references/analog-and-opamps.md`), or a lookup table.
- Add 100 nF at the ADC pin; SAR ADCs need a low source impedance while sampling (common practice).

Worked example (computed): 10 kΩ NTC with 10 kΩ at 3.3 V and 25 °C gives 1.65 V, 165 µA and 0.27 mW in the NTC. At an assumed dissipation constant of 1.5 mW/°C (read your part's datasheet) the self-heating error is 0.18 °C. Power the divider from a GPIO only while reading, or use a 100 kΩ NTC.

### 1.3 RTDs with MAX31865

| Item | Value |
|---|---|
| RTDs | PT100 to PT1000, 2-, 3- or 4-wire |
| ADC | 15-bit, 0.03125 °C nominal |
| Accuracy | 0.5 °C total maximum |
| Reference resistor | 4 × R0: 400 Ω (PT100), 4 kΩ (PT1000); allowed 350 Ω–10 kΩ |
| Mains filter | 50 or 60 Hz, 82 dB |
| Conversion | 52–66 ms single shot, 21 ms continuous |
| Supply / interface | 3.0–3.6 V; SPI modes 1 and 3 at 5 MHz |
| Protection, faults | ±45 V on RTD pins; open, short, cable and over/undervoltage faults |
| Packages | 20-pin TQFN 5 × 5 mm, 20-pin SSOP |

- The reference resistor's tolerance and drift go straight into the reading: use 0.1 %, low tempco, and enter its exact value in firmware (Adafruit's PT100 breakout fits 430 Ω 0.1 %, not 400 Ω).
- Use 3- or 4-wire for PT100 on any cable: 1 Ω of lead resistance is about 2.6 °C (computed from 0.385 Ω/°C, common practice).

### 1.4 Thermocouples

| Part | Types | Resolution | Interface | Notes |
|---|---|---|---|---|
| MAX31855 | one type per part (K, J, N, T, S, R, E) | 14-bit, 0.25 °C | SPI, read-only | Cold-junction compensation; detects open, short to GND, short to VCC |
| MAX31856 | K, J, N, E, T, R, S, B selectable | 19-bit, 0.0078125 °C | SPI | 50/60 Hz rejection; ±45 V protection; ±0.15 % full scale, cold junction ±0.7 °C (−20 to 85 °C) |
| MCP9600 | K, J, T, N, S, E, B, R | 12–18 bit selectable; 0.0625 °C at 18 bit | I2C, 0x60–0x67 (ADDR pin voltage: GND, VDD or a divider) | Cold-junction compensation; 2.7–5.5 V; 18-bit conversion 320 ms |

- Run matching extension wire and same-alloy connectors to the board. Put the converter next to the connector on a shared copper area so the parasitic copper junctions sit at the cold-junction temperature (common practice).
- A grounded-tip probe touching earthed metal reads as a short-to-GND fault on the MAX31855; buy insulated-junction probes (common practice).

### 1.5 DS18B20 (1-Wire)

| Item | Value |
|---|---|
| Accuracy | ±0.5 °C (−10 to 85 °C), ±1 °C (−30 to 100 °C), ±2 °C (−55 to 125 °C) |
| Conversion | 9 bit 93.75 ms, 10 bit 187.5 ms, 11 bit 375 ms, 12 bit 750 ms (default) |
| Supply / current | 3.0–5.5 V; 1 mA converting, 750 nA standby |
| Pull-up / family code | 4.7 kΩ (datasheet figures); 0x28 |

- Parasite power (VDD tied to GND): within 10 µs of Convert T the master must switch on a strong pull-up (a MOSFET to the rail) for the whole conversion. Not recommended above 100 °C. Use three wires where you can.
- Many sensors in waterproof probes and hobby modules are clones with different accuracy, parasite-power behaviour and ROM codes (common practice). Buy production stock from authorised distribution and check samples in an ice bath.
- A reading of exactly 85 °C usually means the conversion never ran (power-on register value; common practice): check supply and strong pull-up.
- Long runs: daisy-chain, not star, and lower the pull-up toward 2.2 kΩ (common practice).
- KiCad: `Package_TO_SOT_THT:TO-92_Inline`; check the pin order against the datasheet.

### 1.6 Digital I2C temperature sensors

| Part | Accuracy (max) | Resolution | Supply | Addresses |
|---|---|---|---|---|
| TMP117 | ±0.1 °C (−20 to 50 °C), ±0.2 °C (−40 to 100 °C), ±0.3 °C (−55 to 150 °C) | 0.0078 °C | 1.8–5.5 V (1.7 V allowed up to 70 °C) | 4, 0x48–0x4B |
| TMP102 | 2.0 °C (−25 to 85 °C), 3.0 °C (−40 to 125 °C) | 0.0625 °C | 1.4–3.6 V | 4, 0x48–0x4B |
| LM75 family | ±2 °C (−25 to 100 °C), ±3 °C (−55 to 125 °C) | TI LM75B/C 9 bit (0.5 °C); NXP LM75B 11 bit (0.125 °C) | TI 3.0–5.5 V; NXP 2.8–5.5 V | 8, 0x48–0x4F |
| MCP9808 | ±0.5 °C (−20 to 100 °C), ±1.0 °C (−40 to 125 °C) | 0.0625 °C default (0.5–0.0625 °C selectable) | 2.7–5.5 V | 8, 0x18–0x1F |

- TMP117: 3.5 µA at 1 Hz, NIST-traceable production test, WSON-6 2 × 2 mm. TMP102 marketing says ±0.5 °C but the specification table says 2.0 °C maximum; design with 2.0 °C.
- For air, isolate the chip thermally (section 10). For a surface, clamp the board to it and put thermal vias under the pad (common practice).

### 1.7 Internal MCU sensors

The ESP32-S3 sensor measures the die; Espressif says it is not precise and not recommended for ambient temperature. Use it for thermal protection (`temperature_sensor_install()`, `temperature_sensor_enable()`, `temperature_sensor_get_celsius()`).

## 2. Humidity and temperature

| Part | RH accuracy | Temperature | Supply | Address | Notes |
|---|---|---|---|---|---|
| SHT45 | ±1.0 %RH | ±0.1 °C | 1.08–3.6 V | 0x44 (only -AD1B/-AD1F are listed) | τ63 4 s |
| SHT41 / SHT40 | ±1.8 %RH typ (max 2.5 / 3.5) | ±0.2 °C typ | 1.08–3.6 V | SHT40: 0x44 (-AD1B), 0x45 (-BD1B), 0x46 (-CD1B); SHT41: 0x44 only | `Sensor_Humidity:Sensirion_DFN-4_1.5x1.5mm_P0.8mm_SHT4x_NoCentralPad` |
| SHT31 | ±2 %RH typ | ±0.2 °C typ (0–90 °C) | 2.15–5.5 V | 0x44 (ADDR low), 0x45 (ADDR high) | `Sensor_Humidity:Sensirion_DFN-8-1EP_2.5x2.5mm_P0.5mm_EP1.1x1.7mm` |
| AHT20 | ±2 %RH typ (±3 % full range) | ±0.3 °C typ (±1 °C full range) | 2.0–5.5 V (3.3 V recommended) | 0x38 only | One per bus |
| Si7021 | ±3 %RH max | ±0.4 °C max | (unverified: datasheet no longer served by silabs.com) | 0x40 | End of life (Silicon Labs) |
| HTU21D | see note | see note | see note | 0x40 | Whole row (unverified: TE datasheet blocked by robots.txt); TE lists the part as not currently available |
| BME280 | ±3 %RH | ±0.5 °C (0–65 °C) | 1.71–3.6 V | 0x76 / 0x77 | Adds pressure |
| DHT22 / AM2302 | ±2 %RH (max ±5) | ±0.5 °C | 3.3–5.5 V | proprietary bus | ≥ 2 s between reads |
| DHT11 | ±5 %RH (20–90 %) | ±2 °C (0–50 °C) | 3–5.5 V | proprietary bus | ≥ 1 s; 1 % / 1 °C steps |

DHT pitfalls:

- Bit-banged microsecond timing (start pulse ≥ 18 ms for DHT11, 1–10 ms for AM2302; 40 bits with checksum). WiFi interrupts on an ESP32 corrupt reads; decode with RMT or timer capture and retry on checksum errors (common practice).
- Not Dallas 1-Wire compatible. Pull-up 5 kΩ for cables under 20 m (DHT11); 100 nF at VDD (AM2302).
- They drift and fail in long-term high humidity (common practice); use an SHT4x on a cable outdoors.

Handling: keep the sensor opening free of coating, glue and flux; protect it with a PTFE membrane cap; let boards rest at room conditions after reflow before calibrating, because the polymer needs to rehydrate (all common practice). RH changes by roughly 3 %RH per °C near room conditions (common practice), so self-heating matters even more than for temperature alone.

## 3. Pressure

| Part | Range | Accuracy | Supply | Address | Notes |
|---|---|---|---|---|---|
| BMP280 | 300–1100 hPa | ±1.0 hPa abs (0–65 °C), ±0.12 hPa rel | VDD 1.71–3.6 V, VDDIO 1.2–3.6 V | 0x76 (SDO GND), 0x77 (SDO VDDIO); never leave SDO floating | Chip ID 0x58; 2.0 × 2.5 mm; `Package_LGA:Bosch_LGA-8_2x2.5mm_P0.65mm_ClockwisePinNumbering` |
| BME280 | 300–1100 hPa | ±1.0 hPa abs, ±0.12 hPa rel | VDD 1.71–3.6 V, VDDIO 1.2–3.6 V | 0x76 (SDO GND), 0x77 (SDO VDDIO) | Chip ID 0x60; 2.5 × 2.5 mm; `Package_LGA:Bosch_LGA-8_2.5x2.5mm_P0.65mm_ClockwisePinNumbering` |
| BMP390 | 300–1250 hPa | ±0.50 hPa abs, ±0.03 hPa rel (about ±25 cm) | 1.65–3.6 V (VDDIO 1.2–3.6 V) | 0x76 (SDO GND), 0x77 (SDO VDDIO) | 0.02 Pa RMS, 3.2 µA at 1 Hz, FIFO; chip ID 0x60 in register 0x00 |
| DPS310 | 300–1200 hPa | ±0.06 hPa rel | 1.7–3.6 V | 0x77 default, 0x76 with SDO to GND | 0.002 hPa precision |
| LPS22HH | 260–1260 hPa | ±0.5 hPa abs | 1.7–3.6 V | 0x5C (SA0 GND), 0x5D (SA0 VDD) | I2C, SPI, I3C; WHO_AM_I 0xB3 |
| MS5611 | 10–1200 mbar | ±1.5 mbar | 1.8–3.6 V | 0x76/0x77 | 24-bit, 5 × 3 mm; range and addresses (unverified: TE datasheet blocked by robots.txt); TE lists the part as not currently available |

- Many "BME280" modules carry a BMP280 (common practice); check the chip ID at boot and disable humidity code on 0x58.
- Bosch notes the BME280 temperature includes PCB heat and self-heating. Use forced mode for weather: 0.16 µA at one sample per minute.
- BMP388: check status before use; Bosch's current pressure line lists BMP390, BMP581, BMP585 and BMP384.
- Near sea level 1 hPa is about 8.3 m (common practice). Relative accuracy matters for height, absolute for weather.
- Shield the port from drafts and direct sun (common practice).

## 4. Gas and air quality

| Part | Measures | Principle | Interface | Notes |
|---|---|---|---|---|
| SCD41 | CO2, 400–5000 ppm specified | Photoacoustic NDIR | I2C 0x62 | ±(50 ppm + 2.5–3.0 %) to 2000 ppm, ±(40 ppm + 5 %) above; 2.4–5.5 V; single shot; built-in SHT4x; `Sensor:Sensirion_SCD4x-1EP_10.1x10.1mm_P1.25mm_EP4.8x4.8mm` |
| SCD40 | CO2, 400–2000 ppm specified | Photoacoustic NDIR | I2C 0x62 | ±(50 ppm + 5 %); no single shot |
| SGP41 / SGP40 | VOC index 0–500 (SGP41 adds NOx) | MOX + Sensirion Gas Index Algorithm | I2C 0x59 | 1.7–3.6 V; SGP41: τ63 < 10 s, DFN 2.44 × 2.44 mm |
| SGP30 | eCO2, TVOC | MOX | I2C 0x58 | Older; 1.8 V part (1.62–1.98 V), so a 3.3 V design needs a 1.8 V rail and level shifting (common practice); store the IAQ baseline regularly and write it back after each iaq_init (get and set use opposite word order); first 15 s read 400 ppm / 0 ppb |
| BME680 / BME688 | T, RH, P, gas resistance | MOX | I2C 0x76/0x77 | IAQ needs Bosch BSEC library; `Package_LGA:Bosch_LGA-8_3x3mm_P0.8mm_ClockwisePinNumbering` |
| CCS811 | eCO2, TVOC | MOX | I2C 0x5A (ADDR GND), 0x5B (ADDR VDD) | Discontinued and not for new designs; ScioSense names ENS160 as successor |
| PMS5003 | PM1.0, 2.5, 10 and counts | Laser, fan | UART 9600, 3.3 V logic | 5 V, ≤ 100 mA, ≤ 200 µA standby |
| SPS30 | PM1.0, 2.5, 4, 10 | Laser, fan | UART (SEL floating) or I2C 0x69 (SEL to GND at power-up) | 4.5–5.5 V; 0–1000 µg/m³; PM1.0/PM2.5 precision ±(5 µg/m³ + 5 %) to 100 µg/m³, ±10 % above; > 10 years; MCERTS |
| MQ-2 | Combustibles, smoke, 300–10000 ppm | Heated SnO2 | Analog | 5 V, 31 Ω heater, ≤ 900 mW |

- Ventilation and occupancy control: use SCD4x. MOX eCO2 follows VOCs from people, cooking and cleaning, not CO2 (common practice).
- SCD4x draws current pulses during measurement; give it a stiff supply and local bulk capacitance (common practice). Its automatic self-calibration (ASC) is on by default and assumes the sensor sees fresh outdoor air (400 ppm) for more than 3 minutes at least once per accumulated week, while measuring for at least 4 hours at a stretch; the first correction comes after 44 h, later ones every 156 h. Where that never happens, turn ASC off and use forced recalibration against a reference in a steady CO2 level after at least 3 minutes of operation.
- MOX sensors stabilise over minutes to hours and their algorithms learn baselines over days (common practice). Feed SGP4x humidity and temperature from an SHT4x.
- PMS5003: wait 30 s after wake; 32-byte frames start 0x42 0x4D with a byte-sum checksum; active mode reports about every 2.3 s, passive mode reads with command 0xE2; mount the inlet and outlet flush with the enclosure or separated so air does not recirculate; at least 20 cm above the floor; MTTF 3 years or more, so sleep the fan between readings.
- MQ-2: about 160 mA heater current at 5 V (computed from 31 Ω); preheat over 48 h; poisoned by silicone vapour. Never run the heater from 3.3 V, never use MQ parts for safety; a certified gas alarm is required for that.

## 5. Current, voltage and energy

### 5.1 Shunt monitors

| Part | Bus voltage | ADC | Shunt full scale | Addresses | Notes |
|---|---|---|---|---|---|
| INA219 | 0–26 V maximum | 12-bit; 10 µV shunt, 4 mV bus LSB | ±40/80/160/320 mV | 16, 0x40–0x4F | No alert pin; ±0.5 % (A) or ±0.3 % (B) at 25 °C; 3–5.5 V |
| INA226 | 0–36 V | 16-bit; 2.5 µV shunt, 1.25 mV bus LSB | ±81.92 mV | 16, 0x40–0x4F | Alert pin; 0.1 % gain error; averaging to 1024; 2.7–5.5 V |
| INA228 | 0–85 V | 20-bit | ±163.84 or ±40.96 mV | 16 | Energy and charge accumulators |
| INA3221 | 0–26 V, 3 channels | 13-bit; 40 µV shunt, 8 mV bus LSB | ±163.84 mV | 4, 0x40–0x43 | Critical, warning, power-valid and timing-control outputs; 2.7–5.5 V |

Worked example (computed), INA226 at 10 A:

1. Largest shunt: 81.92 mV / 10 A = 8.2 mΩ. Choose 5 mΩ for headroom: 50 mV at 10 A, current LSB 2.5 µV / 5 mΩ = 0.5 mA.
2. Dissipation 10² × 0.005 = 0.5 W: use a 1 W or larger 2512 metal-strip shunt (common practice).
3. Route Kelvin sense lines from the inner pad edges to IN+ and IN−, away from the high-current path (`pcb-design/references/power-and-thermal.md`).

Footprints: INA219 `Package_TO_SOT_SMD:SOT-23-8` or `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`; INA226 and ADS1115 `Package_SO:VSSOP-10_3x3mm_P0.5mm`. Match the package suffix you order.

### 5.2 Hall-effect current sensors

| Part | Supply | Sensitivity | Bandwidth | Isolation | Status |
|---|---|---|---|---|---|
| ACS712 | 4.5–5.5 V (5.0 V nominal) | 185 mV/A (-05B, ±5 A), 100 mV/A (-20A, ±20 A), 66 mV/A (-30A, ±30 A) | 80 kHz | 2.4 kVrms for 60 s per UL 62368-1 (datasheet rev. 22; the product page still also quotes 2.1 kVrms) | not stated on Allegro's page |
| ACS723 | 4.5–5.5 V | per variant | 20 or 80 kHz | 2.4 kVrms (LLC), 4.8 kVrms (KMA) | Not for new design; Allegro suggests ACS37002, ACS725, ACS71240, ACS37010 |

- Output idles near VCC/2 and swings toward 5 V (common practice); divide it for a 3.3 V ADC.
- Noise sets the floor. With the ±5 A ACS712 and a 2/3 divider one ESP32 ADC LSB is about 6.5 mA (computed), but tens of millivolts of noise dominate (common practice). Use the filter pin and averaging; expect tens of milliamps resolution.
- Keep magnets, motors and other current paths away (common practice).

### 5.3 AC current with CT clamps (SCT-013)

SCT-013-000 is a current-output CT, 100 A : 50 mA, 2000 turns. Versions with a built-in burden give a voltage; omit the external burden for those.

Burden (OpenEnergyMonitor method), 100 A on a 3.3 V ADC:

1. Peak primary 100 × 1.414 = 141.4 A; peak secondary 141.4 / 2000 = 70.7 mA.
2. Burden = (VREF / 2) / 70.7 mA = 1.65 / 0.0707 = 23.3 Ω; use 22 Ω (OpenEnergyMonitor's 3.3 V boards use 22 Ω). Reduce about 5 % for tolerance.
3. Bias the ADC input at mid-rail with two 10 kΩ resistors and 10 µF; the CT and burden sit between the bias point and the ADC pin.

Never leave a current-output CT open-circuited round a live conductor; the secondary voltage becomes dangerous (common practice). Real power needs simultaneous voltage sampling and phase calibration.

### 5.4 Mains voltage and energy ICs

- ZMPT101B modules (small voltage transformer plus op-amp, output usually centred near VCC/2; unverified: generic boards with no maker schematic) are prototypes; many have poor creepage (common practice). For a product, use an isolated method and the creepage rules in `pcb-design/references/protection-and-mains-safety.md`.
- HLW8012 and BL0937 output pulse trains: CF for active power, CF1 for RMS current or voltage selected by SEL. On the BL0937, SEL low (its default, internal pull-down) gives current and SEL high gives voltage; it runs from 3.0–3.6 V and CF also signals over-current. Check the HLW8012 SEL polarity in its own datasheet (unverified: maker site blocked by robots.txt). In smart plugs the shunt, IC and MCU sit at mains potential behind a non-isolated supply (common practice). Program them from low voltage with mains disconnected, or add a digital isolator and isolated supply.
- ATM90E26 (Microchip): single-phase metering IC for active and reactive energy, anti-tamper meters.
- Count pulses in hardware and calibrate each unit against a reference meter with a resistive load.

## 6. External ADCs

| Part | Resolution | Rate | Inputs | Interface | Notes |
|---|---|---|---|---|---|
| ADS1115 | 16-bit | 8–860 SPS | 4 SE / 2 diff | I2C 0x48 (ADDR GND), 0x49 (VDD), 0x4A (SDA), 0x4B (SCL) | PGA ±0.256 to ±6.144 V; 2.0–5.5 V; ALERT/RDY; 150 µA |
| ADS1015 | 12-bit | to 3300 SPS | as ADS1115 | as ADS1115 | |
| MCP3008 | 10-bit SAR | 200 ksps at 5 V, 75 ksps at 2.7 V | 8 SE / 4 pseudo-diff | SPI modes 0,0 and 1,1 | 2.7–5.5 V; speed over resolution |
| HX711 | 24-bit | 10 or 80 SPS | A gain 128/64, B gain 32 | two-wire, not I2C | Excitation regulator with external PNP |
| ADS1232 | 24-bit, 19.2 noise-free bits at gain 64 | 10 or 80 SPS | 2 diff | pin-controlled serial | Gains 1/2/64/128; 100 dB 50/60 Hz rejection |
| ADS1220 | 24-bit, up to 20 effective bits | to 2 kSPS | 2 diff / 4 SE | SPI mode 1 | PGA 1–128; 2.048 V ref; IDACs 10 µA–1.5 mA for RTDs |

- The PGA does not widen the input range: ±6.144 V full scale on a 3.3 V ADS1115 still reads only 0–3.3 V.
- Add an external ADC when the MCU ADC is too nonlinear (the original ESP32 is the usual case), or for differential and bridge inputs.

Load cells with HX711:

- Channel A full scale is about ±20 mV (gain 128) or ±40 mV (gain 64) at AVDD = 5 V, scaling with AVDD: ±12.9 mV at 3.3 V (computed).
- A 1 mV/V cell at 5 V gives 5 mV at full load, a quarter of the gain-128 range (computed).
- Protocol: DOUT low means ready; clock 24 bits MSB first, then extra pulses pick the next conversion (25 total: A/128, 26: B/32, 27: A/64). PD_SCK high for more than 60 µs powers down, so do not let an interrupt stretch a clock pulse (common practice).
- Settling: about 400 ms at 10 SPS, 50 ms at 80 SPS.
- Tare and calibrate with known masses; cells creep and drift with temperature (common practice). KiCad: `Package_SO:SOIC-16_3.9x9.9mm_P1.27mm` (check the SOP-16 body width), `Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm` for ADS1232.

## 7. Distance and level

| Part | Supply | Range | Notes |
|---|---|---|---|
| HC-SR04 | 5 V, 15 mA | 2 cm–4 m, 15° | 10 µs trigger; echo µs / 58 = cm; ≥ 60 ms cycle; target ≥ 0.5 m² for full range |
| 3.3 V variants (HC-SR04P and others) | 3–5.5 V | similar | Check the echo level on your board (unverified: no maker datasheet found) |
| JSN-SR04T | 5 V | blind zone about 20–25 cm | Sealed transducer for wet places (unverified: no maker datasheet found) |

- Speed of sound ≈ 331.3 + 0.606 × T m/s (common practice): 331 m/s at 0 °C, 349 m/s at 30 °C, 5 % error if uncompensated (computed).
- Soft, angled or small targets give weak echoes; tanks need a stilling tube (common practice). Time the echo with timer capture.

Capacitive soil moisture boards (v1.2, v2.0): a 555 oscillator drives the probe; output voltage falls as moisture rises. Known quirks (common practice; unverified: no maker datasheet): some use an NE555 that needs about 4.5 V instead of a CMOS TLC555; some omit the regulator or let it drop out at 3.3 V; some have the output discharge resistor miswired, giving slow or floating readings; edges and electronics are unsealed. Read the IC marking, seal the board, and calibrate in dry air and water.

Liquid level: float switches for binary levels (debounce, add hysteresis); 4–20 mA submersible pressure transmitters through a 150 Ω resistor give 0.6–3.0 V (computed); ultrasonic or ToF from above.

## 8. GNSS modules

| Module | Constellations | Notes |
|---|---|---|
| u-blox NEO-6M | GPS L1 plus SBAS (WAAS, EGNOS, MSAS); 2.7–3.6 V | Legacy; most cheap boards are clones or recycled (common practice) |
| u-blox NEO-M8N | up to 3 of GPS/QZSS, Galileo, GLONASS, BeiDou; −167 dBm | u-blox marks it NRND / no longer available; 12.2 × 16 mm |
| u-blox NEO-M9N, MAX-M10S, NEO-F10N | multi-GNSS | MAX-M10S 25 mW continuous tracking, 9.7 × 10.1 mm; check lifecycle at order time |
| ATGM336H (Zhongke) | set by suffix: -6N22/-7N22 BeiDou only, -5N BeiDou + GPS + GLONASS, -6N74/-7N76 add Galileo | Low cost; check the full part number |

- NMEA over UART at 9600 baud is the default on NEO-6, NEO-M8 and MAX-M10S, but the NEO-M9N starts at 38400 baud; read the default in your module's data sheet. Configure rate and baud with UBX on u-blox parts and save to the module (common practice).
- PPS gives a 1 Hz UTC-aligned edge once fixed; capture it with a timer for time-keeping (`peripherals/references/storage-audio-and-timekeeping.md`).
- Keep V_BCKP powered (coin cell or supercapacitor) for hot starts in seconds rather than a cold start (common practice).
- Passive patches need a ground plane and a 50 Ω feed; active antennas need DC bias on the RF line (check the module manual; 50 Ω routing in `pcb-design/references/stackups-and-routing.md`).
- Keep GNSS away from WiFi antennas, SD cards, HUB75 panels and switchers (common practice). KiCad: `RF_GPS:ublox_NEO`, `RF_GPS:ublox_MAX`.

## 9. Magnetic switches and flow meters

- Hall switches: unipolar, omnipolar or latching; most are open-drain and need a pull-up. TI DRV5032: 1.65–5.5 V, 0.54 µA at 5 Hz sampling, 1.3 µA at 20 Hz, 5.2 µA at 80 Hz; omnipolar or unipolar; BOP from 3.4 mT to 63 mT by version; X2SON, SOT-23, TO-92. The classic A3144 is widely cloned; buy a current part for products (common practice).
- Reed switches need no power, but the glass cracks if leads are bent close to the body; they bounce, and a magnet passing sideways can give two pulses (common practice).
- YF-S201-class flow meters: Hall pulse output, often quoted as F = 7.5 × Q (L/min), about 450 pulses per litre, 1–30 L/min, 5–18 V (unverified: no maker datasheet found). The output is often pulled up to the supply; level-shift for 3.3 V. Count with a hardware counter (ESP32 PCNT) and calibrate by filling a known volume.

## 10. Placement and self-heating

- An ESP32 with WiFi on, an LDO dropping 12 V or a backlight warms the whole board by several degrees (common practice). Place air sensors at the edge nearest a vent, upstream of heat.
- Isolate the sensor: routed slots on three sides, no copper pour around it, thin traces in (common practice). A short cable or daughterboard outside the enclosure is better still.
- Use forced or single-shot modes (BME280 forced, SCD41 single shot) to cut self-heating.
- Vent low and high so air flows past the sensor; shade it from sun. In wash-bay and outdoor units face humidity sensors downward under a membrane (common practice).

## 11. I2C address table

| Address | Parts | Set by |
|---|---|---|
| 0x18–0x1F | MCP9808 (a 0x48–0x4F code exists only to special order) | A0–A2 |
| 0x38 | AHT20 | fixed |
| 0x40 | Si7021; HTU21D (unverified: TE datasheet blocked) | fixed |
| 0x40–0x4F | INA219, INA226, INA228 | A0, A1 to GND/VS/SDA/SCL |
| 0x40–0x43 | INA3221 | A0 to GND/VS/SDA/SCL |
| 0x44–0x46 | SHT3x (0x44/0x45); SHT40 (0x44/0x45/0x46 by suffix -A/-B/-C); SHT41, SHT45 (0x44 only); SHT43 (0x44/0x45) | ADDR pin (SHT3x) or part number (SHT4x) |
| 0x48–0x4B | ADS1115, ADS1015; TMP117, TMP102 | ADDR / ADD0 to GND/V+/SDA/SCL |
| 0x48–0x4F | LM75 | A0–A2 |
| 0x58 / 0x59 | SGP30 / SGP40, SGP41 | fixed |
| 0x5A, 0x5B | CCS811 | ADDR (GND / VDD) |
| 0x5C, 0x5D | LPS22HH | SA0 (GND / VDD) |
| 0x60–0x67 | MCP9600 | ADDR voltage (GND, VDD or divider) |
| 0x62 | SCD40, SCD41 | fixed |
| 0x69 | SPS30 | fixed (SEL to GND selects I2C) |
| 0x76, 0x77 | BMP280, BME280, BME680/688, BMP390, DPS310 (0x77 default); MS5611 (unverified: TE datasheet blocked) | SDO (MS5611: its own address pin, see the TE datasheet) |

- Strap INA2xx parts away from 0x40 when an HTU21D or Si7021 is present, and away from 0x44–0x46 when an SHT is present.
- Give ADS1115, TMP102, TMP117 and LM75 different address straps; all default near 0x48.
- Only two parts from the 0x76/0x77 group fit on one bus.
- Duplicate fixed-address parts need an I2C multiplexer (TCA9548A class) or a second bus (`electronics-fundamentals/references/digital-interfaces.md`). The optical file lists the 0x29 and 0x39 clashes.
- Scan the bus at boot and log what answers (common practice).

## 12. Calibration

- Temperature: offset at the operating point, or two points (stirred crushed-ice bath at 0 °C plus a reference thermometer) (common practice).
- Humidity: saturated salt solutions in a sealed jar, for example sodium chloride about 75 %RH and magnesium chloride about 33 %RH at 25 °C; allow hours to settle (common practice).
- Pressure: a reference barometer or a nearby station report (common practice).
- Load cells: tare plus known masses across the range. Current: resistive load and a calibrated meter.
- Store constants with a version and checksum, editable from the service page (`embedded-firmware/references/persistence-and-power-fail.md`, `embedded-firmware/references/webui-and-ota.md`).

## 13. Selection table

| Need | First choice | Alternative | Avoid |
|---|---|---|---|
| Room T and RH | SHT40 / SHT45 | AHT20, BME280 | DHT11 |
| Outdoor or wet RH | SHT4x on a cable, membrane cap | AM2302 (hobby) | DHT on long wires |
| Cabled probe | DS18B20 from authorised source | NTC | |
| Precision temperature | TMP117 | PT1000 + MAX31865 | MCU die sensor |
| Up to a few hundred °C | PT100/PT1000 + MAX31865 | thermocouple | |
| Ovens, kilns | K-type + MAX31856 or MAX31855K | MCP9600 | grounded-tip probes |
| Weather pressure | BME280 | BMP390, LPS22HH | "BME280" modules with an unchecked chip ID |
| Altitude | BMP390 | DPS310, MS5611 (check TE availability) | |
| CO2 | SCD41 | SCD40 | eCO2 parts |
| VOC index | SGP41 | BME688 + BSEC | CCS811 |
| Particulates | SPS30 | PMS5003 | |
| DC current and power | INA226 | INA228 (85 V), INA219 | Hall sensors for small currents |
| Isolated current | ACS37002 / ACS725 class | ACS712 for prototypes | ACS723 in new designs |
| AC current | SCT-013 + burden | | open-circuit CTs |
| Extra ADC | ADS1115 | MCP3008 (speed), ADS1220 (precision) | |
| Load cell | HX711 | ADS1232 | |
| Ultrasonic distance | HC-SR04 with divider | JSN-SR04T outdoors | |
| Soil moisture | capacitive, checked and sealed | | resistive forks |
| GNSS | current u-blox M9/M10/F10 module | ATGM336H | new NEO-6M designs |
| Battery door sensing | DRV5032 | reed switch | |
| Water flow | YF-S201 class + PCNT | | |

## Sources

- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX31865.pdf
- https://www.analog.com/en/products/max31855.html
- https://www.analog.com/en/products/max31856.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf
- https://www.ti.com/product/TMP117
- https://www.ti.com/product/TMP102
- https://www.microchip.com/en-us/product/MCP9808
- https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/MCP9808-0.5C-Maximum-Accuracy-Digital-Temperature-Sensor-Data-Sheet-DS20005095B.pdf
- https://www.microchip.com/en-us/product/MCP9600
- https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/MCP960X-Data-Sheet-20005426.pdf
- https://www.adafruit.com/product/3328
- https://www.ti.com/lit/ds/symlink/tmp117.pdf
- https://www.ti.com/lit/ds/symlink/tmp102.pdf
- https://www.ti.com/lit/ds/symlink/lm75b.pdf
- https://www.nxp.com/docs/en/data-sheet/LM75B.pdf
- https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/temp_sensor.html
- https://sensirion.com/products/catalog/SHT45
- https://sensirion.com/resource/datasheet/sht4x
- https://sensirion.com/file/datasheet_sht3x_digital
- https://www.aosong.com/userfiles/files/media/AHT20%20%E8%8B%B1%E6%96%87%E7%89%88%E8%AF%B4%E6%98%8E%E4%B9%A6%20A0%2020201222.pdf
- https://www.silabs.com/sensors/humidity/si7006-13-20-21-34/device.si7021-a20-gm
- https://docs.silabs.com/wiseconnect/3.1.2/wiseconnect-api-reference-guide-si91x-drivers/si70-xx
- https://www.te.com/en/product-CAT-HSC0004.html
- https://www.adafruit.com/product/4566
- https://cdn-shop.adafruit.com/datasheets/Digital+humidity+and+temperature+sensor+AM2302.pdf
- https://www.mouser.com/datasheet/2/758/DHT11-Technical-Data-Sheet-Translated-Version-1143054.pdf
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bme280-ds002.pdf
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf
- https://www.bosch-sensortec.com/products/environmental-sensors/pressure-sensors/bmp390/
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp390-ds002.pdf
- https://www.infineon.com/cms/en/product/sensor/pressure-sensors/pressure-sensors-for-iot/dps310/
- https://raw.githubusercontent.com/Infineon/sensor-xensiv-dps3xx/master/xensiv_dps3xx.h (Infineon's own DPS3xx driver; used for the I2C addresses because the datasheet PDF did not render as text)
- https://www.st.com/en/mems-and-sensors/lps22hh.html
- https://www.st.com/resource/en/datasheet/lps22hh.pdf
- https://www.te.com/en/product-MS561101BA03-50.html
- https://sensirion.com/products/catalog/SCD41
- https://sensirion.com/resource/datasheet/scd4x
- https://sensirion.com/products/catalog/SGP41
- https://sensirion.com/resource/datasheet/sgp41
- https://sensirion.com/resource/datasheet/sgp40
- https://sensirion.com/resource/datasheet/sgp30
- https://github.com/sciosense/CCS811_driver
- https://sensirion.com/products/catalog/SPS30
- https://sensirion.com/resource/datasheet/sps30
- https://cdn-shop.adafruit.com/product-files/3686/plantower-pms5003-manual_v2-3.pdf
- https://www.pololu.com/file/0J309/MQ2.pdf
- https://www.ti.com/lit/ds/symlink/ina219.pdf
- https://www.ti.com/lit/ds/symlink/ina226.pdf
- https://www.ti.com/product/INA228
- https://www.ti.com/product/INA3221
- https://www.ti.com/lit/ds/symlink/ina3221.pdf
- https://www.allegromicro.com/en/products/sense/current-sensor-ics/zero-to-fifty-amp-integrated-conductor-sensor-ics/acs712
- https://www.allegromicro.com/-/media/files/datasheets/acs712-datasheet.ashx
- https://www.allegromicro.com/en/products/sense/current-sensor-ics/zero-to-fifty-amp-integrated-conductor-sensor-ics/acs723
- https://docs.openenergymonitor.org/electricity-monitoring/ct-sensors/interface-with-arduino.html
- https://www.belling.com.cn/media/file_object/bel_product/BL0937/datasheet/BL0937_V1.02_en.pdf
- https://www.microchip.com/en-us/product/ATM90E26
- https://www.ti.com/lit/ds/symlink/ads1115.pdf
- https://www.microchip.com/en-us/product/MCP3008
- https://www.microchip.com/content/dam/mchp/documents/MSLD/ProductDocuments/DataSheets/MCP3004-MCP3008-Data-Sheet-DS20001295.pdf
- https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf
- https://www.ti.com/product/ADS1232
- https://www.ti.com/product/ADS1220
- https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf
- https://www.u-blox.com/en/product/neo-m8-series
- https://content.u-blox.com/sites/default/files/products/documents/NEO-6_DataSheet_(GPS.G6-HW-09005).pdf
- https://content.u-blox.com/sites/default/files/NEO-M8-FW3_DataSheet_UBX-15031086.pdf
- https://content.u-blox.com/sites/default/files/NEO-M9N-00B_DataSheet_UBX-19014285.pdf
- https://www.u-blox.com/en/product/max-m10-series
- https://content.u-blox.com/sites/default/files/MAX-M10S_DataSheet_UBX-20035208.pdf
- https://www.icofchina.com/daohang/danpin/
- https://www.ti.com/product/DRV5032
