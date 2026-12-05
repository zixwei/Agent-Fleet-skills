# IMUs and motion sensors

Use this file when you choose, wire, lay out, calibrate or fuse accelerometers, gyroscopes, magnetometers and IMUs, or when you need a magnetic shaft-angle sensor. Optical distance (ToF) sensors are in `peripherals/references/optical-and-light-sensors.md`; motor encoders in a drive context in `electronics-fundamentals/references/motors-and-actuators.md`; I2C/SPI electrical rules and level shifters in `electronics-fundamentals/references/digital-interfaces.md`; pulse counting in `embedded-firmware/references/io-patterns.md`; lifecycle and second-source rules in `pcb-design/references/part-selection.md`.

Markers: **(common practice)** widely used without an authoritative source; **(unverified: reason)** could not be checked in a primary document; **(computed)** arithmetic from cited values.

## Quick rules

- Do not start a new design with MPU-6050, MPU-9250, ICM-20948, BMI160, BNO055, LSM9DS1, LIS3MDL, MMA8452Q, HMC5883L or BMM150; all are EOL, obsolete or not recommended for new designs (section 2).
- Default 6-axis choices: ICM-42688-P (low noise), ICM-42670-P (low power, APEX features), LSM6DSO/LSM6DSOX, BMI270. Drones: ICM-42688-P or BMI088.
- Every IMU, accelerometer and magnetometer here is a 1.6-3.6 V device: never connect it to 5 V supplies or 5 V logic. (The magnetic angle sensors in section 9 also run at 5 V.)
- Compute RMS noise = noise density x sqrt(1.57 x bandwidth) before promising a resolution.
- Set ODR at least twice the signal bandwidth and enable the chip's anti-alias or low-pass filter; vibration above ODR/2 aliases into your data.
- Use SPI above about 1 kHz ODR, for vibration logging, or when the I2C bus is shared with slow devices.
- Use the FIFO and a watermark interrupt instead of polling data registers.
- Check I2C address clashes: 0x68 (MPU-6050, ICM-426xx, BMI gyro) also belongs to common RTCs; 0x18/0x19 is shared by LIS3DH, LIS2DW12 and the BMI088 accelerometer.
- Calibrate gyro bias at every start-up (or whenever stationary). Uncalibrated, 0.5 dps bias integrates to 30° per minute (computed).
- Calibrate accelerometers with the 6-position tumble after soldering; offsets change with board stress.
- Calibrate magnetometers in the finished product (battery, speaker, screws installed) with a hard/soft-iron ellipsoid fit.
- Place the IMU near the centre of rotation, away from board edges, screws (more than 2 mm), connectors and buttons (more than 10 mm).
- No routing or vias on the top layer under MEMS LGA packages; keep magnetometers away from ferrous parts, inductors and high-current traces.
- Decouple per datasheet, at the pins: for example 0.1 µF + 2.2 µF on VDD and 10 nF on VDDIO for ICM-42688-P.
- 6-axis fusion cannot hold yaw; add a magnetometer or accept drift.
- Use on-chip features (wake-on-motion, tap, step count) to keep the MCU asleep.
- For shaft angle use a magnetic encoder (AS5600, AS5048, TLE5012B) with a diametrically magnetised magnet centred within 0.25 mm.

## 1. Concepts and specifications

| Term | Meaning | Design use |
|---|---|---|
| Range (FSR) | Maximum measurable value, ±g or ±dps | Pick with margin over the highest shock or rotation rate; clipping corrupts filters |
| Sensitivity | LSB per unit; MPU-6050: 16,384 LSB/g at ±2 g, 16.4 LSB/dps at ±2000 dps | Convert raw counts; check the tolerance |
| Noise density | µg/√Hz or mdps/√Hz | RMS noise = density x sqrt(ENBW) |
| Zero-g / zero-rate offset | Output at rest | Calibrate; varies with temperature and stress |
| Bias instability | Floor of the Allan deviation | Sets long-term gyro drift; rarely specified for consumer parts |
| ODR | Output data rate | At least 2x bandwidth; higher for vibration work |
| Bandwidth | Digital or analog filter corner | Below ODR/2 to prevent aliasing |
| FIFO | On-chip sample buffer | Burst reads, fewer MCU wake-ups |
| Interrupts | Data-ready, watermark, motion, tap | Route to interrupt-capable GPIOs |

ENBW for a first-order filter is π/2 x f(-3 dB) (common practice).

Worked example (computed): ICM-42688-P accelerometer, 70 µg/√Hz, 100 Hz bandwidth: ENBW = 157 Hz, noise = 70 x sqrt(157) = 877 µg rms. As tilt, asin(0.000877) = 0.05° rms. Gyro at 2.8 mdps/√Hz gives 35 mdps rms in the same bandwidth.

FIFO sizing (computed): accel plus gyro at 16 bits is 12 bytes per sample. At 100 Hz a 1024-byte FIFO holds about 85 samples (0.85 s), less any packet headers. Set the watermark at half and read in one burst.

## 2. Parts and status

Status as published by the manufacturer, checked October 2026; recheck before ordering.

### 2.1 Accelerometer plus gyroscope IMUs

| Part | Gyro range, noise | Accel range, noise | Interface, supply, package | Status |
|---|---|---|---|---|
| MPU-6050 (TDK) | ±250-2000 dps, 0.005 dps/√Hz; ZRO ±20 dps | ±2-16 g, 400 µg/√Hz | I2C 400 kHz only; VDD 2.375-3.46 V, VLOGIC 1.71 V-VDD; QFN-24 4x4; FIFO 1024 B | No longer on TDK's product site; distributors list it obsolete / not for new designs. Breakouts carry recycled or cloned chips (common practice) |
| MPU-9250 | Adds AK8963 magnetometer | | | EOL (reported since early 2019; TDK no longer lists it) |
| ICM-20948 | 9-axis (gyro, accel, compass), DMP | | QFN-24 3x3x1 | EOL (TDK product page) |
| ICM-42688-P | ±15.6-2000 dps, 2.8 mdps/√Hz; ZRO ±0.5 dps | ±2-16 g, 70 µg/√Hz; ±20 mg | SPI 24 MHz, I2C 1 MHz, I3C; 1.71-3.6 V; LGA-14 2.5x3x0.91; ODR to 32 kHz; FIFO 2 KB; AAF 42-3979 Hz; 0.88 mA | Production |
| ICM-42670-P | ±250-2000 dps, 0.007 dps/√Hz | ±2-16 g, 100 µg/√Hz | SPI 24 MHz, I2C 1 MHz, I3C; 1.71-3.6 V; LGA-14 2.5x3x0.76; ODR to 1.6 kHz; FIFO 1 KB (2.25 KB without APEX); 0.55 mA, sleep 3.5 µA | Production |
| BMI160 (Bosch) | ±125-2000 dps, 0.007 dps/√Hz | ±2-16 g, 180 µg/√Hz | VDD 1.71-3.6 V; FIFO 1024 B; 925 µA | Not recommended for new designs; Bosch recommends BMI270 |
| BMI270 | ±125-2000 dps, 0.007 dps/√Hz | ±2-16 g, 160 µg/√Hz | VDD 1.7-3.6 V, VDDIO 1.2-3.6 V; LGA-14 2.5x3.0x0.8; accel ODR to 1.6 kHz, gyro to 6.4 kHz; FIFO 2 KB; 685 µA | Active; needs an 8 KB config upload after every power-on or soft reset |
| BMI088 | ±125-2000 dps, 0.014 dps/√Hz | ±3-24 g, 160 (X/Y) to 190 (Z) µg/√Hz | Separate accel and gyro dies; VDD 2.4-3.6 V; LGA 3x4.5x0.95; ODR to 2 kHz; 5.15 mA | Active; built for drones and robotics |
| LSM6DSO (ST) | ±125-2000 dps, 3.8 mdps/√Hz; ZRO ±1 dps | ±2-16 g, 70 µg/√Hz at ±2 g; ±20 mg | SPI, I2C, I3C; VDD 1.71-3.6 V, VDDIO 1.62-3.6 V; LGA-14 2.5x3x0.86; ODR to 6.66 kHz; FIFO 9 KB; 0.55 mA | Active |
| LSM6DSOX | As LSM6DSO | As LSM6DSO | Adds machine learning core and finite state machine | Active |
| LSM6DS3TR-C | ±125-2000 dps | ±2-16 g | SPI, I2C; 1.71-3.6 V; FIFO 4 KB; 0.90 mA | Active |
| LSM9DS1 | ±245/500/2000 dps | ±2-16 g; mag ±4-16 gauss | 1.9-3.6 V | Obsolete; ST recommends LSM6DSO |

BMI270 init (datasheet): for SPI, read any register once to select SPI; clear `PWR_CONF.adv_power_save`; wait 450 µs; write `INIT_CTRL = 0x00`; burst-write the 8 KB file (from Bosch's Sensor API) to `INIT_DATA`, in chunks if needed; write `INIT_CTRL = 0x01`; wait up to 20 ms for `INTERNAL_STATUS` = 0b0001. At 10 MHz SPI the upload takes about 6.6 ms. Budget 8 KB of flash for the file.

BMI088 quirks (datasheet): the accelerometer starts in suspend; wait 1 ms after power-up, write 0x04 to `ACC_PWR_CTRL` (0x7D), wait 450 µs. Accelerometer SPI reads return one dummy byte first; read N+1 bytes and drop the first. Chip IDs: accel 0x1E, gyro 0x0F. Sources disagree: Bosch's product page gives 175 µg/√Hz accelerometer noise, the datasheet 160 µg/√Hz (X/Y) and 190 µg/√Hz (Z); use the datasheet values.

### 2.2 Accelerometers

| Part | Range, noise | Interface, supply, package | Features | Status |
|---|---|---|---|---|
| ADXL345 (ADI) | ±2-16 g, 13-bit, 4 mg/LSB | I2C 400 kHz, SPI 5 MHz; VS 2.0-3.6 V, VDDIO 1.7 V-VS; LGA-14 3x5x1; FIFO 32; ODR to 3200 Hz | Tap, double tap, activity, free-fall; 23 µA; DEVID 0xE5 | Production |
| ADXL355 | ±2/4/8 g, 22.5 µg/√Hz, 20-bit; offset drift 0.15 mg/°C max | I2C, SPI 10 MHz; 2.25-3.6 V; hermetic LCC-14 6x5.6x2.2; FIFO 96; ODR 3.9-4000 Hz; -40 to 125 °C | Precision tilt, vibration; 200 µA | Recommended for new designs |
| LIS3DH (ST) | ±2-16 g, 220 µg/√Hz (high-res) | I2C 400 kHz, SPI 10 MHz; 1.71-3.6 V; LGA-16 3x3x1; FIFO 32 | Three aux ADC inputs (800-1600 mV); 2 µA ultra-low power; WHO_AM_I 0x33 | Active |
| LIS2DW12 | ±2-16 g, 90 µg/√Hz (low-noise HP) | I2C, SPI 10 MHz; 1.62-3.6 V; LGA-12 2x2x0.7; FIFO 32 | 0.38 µA at 1.6 Hz; tap, free-fall, 6D, wake-up; WHO_AM_I 0x44 | Active |
| MMA8452Q (NXP) | ±2/4/8 g, 12-bit, 99 µg/√Hz | I2C; 1.95-3.6 V; QFN-16 3x3x1 | Needs repeated-start reads; WHO_AM_I 0x2A | No longer manufactured; NXP names FXLS8971CF / FXLS8974CF; NXP's MEMS line moved to ST in February 2026 |

ADXL345 at 400 kHz I2C tops out at 800 Hz ODR; 1600 and 3200 Hz need SPI at 2 MHz or more.

### 2.3 Magnetometers

| Part | Range, resolution | Interface, address | Notes | Status |
|---|---|---|---|---|
| HMC5883L (Honeywell) | 12-bit | I2C 0x1E (8-bit 0x3C/0x3D) | Design licensed to QST | Discontinued; boards labelled HMC5883L often carry a QMC5883L |
| QMC5883L (QST) | ±2 or ±8 gauss, 16-bit; ODR 10-200 Hz | I2C 0x0D, fixed | Different register map: HMC code does not work. Chip marked "5883" is QMC, "L883" is HMC | Sold on GY-271 boards |
| QMC5883P (QST) | ±2/8/12/30 gauss, 16-bit; ODR 10-200 Hz (to 1500 Hz in continuous mode) | I2C 0x2C default (other addresses to order), 400 kHz; 2.5-3.6 V; LGA-16 3x3 | Chip ID 0x80 at register 00h; register map differs from QMC5883L. A generic GY-271 board can carry either chip: scan for 0x0D or 0x2C | Listed on QST's site |
| LIS3MDL (ST) | ±4/8/12/16 gauss, 16-bit | I2C 400 kHz, SPI; 1.9-3.6 V | | Obsolete; ST recommends LIS2MDL |
| LIS2MDL | ±50 gauss, 16-bit | I2C up to 3.4 MHz, SPI; 1.71-3.6 V | | Active |
| MMC5603NJ (MEMSIC) | ±30 G, 20-bit, 0.0625 mG/LSB, about 2 mG rms | I2C 0x30, 400 kHz; 1.62-3.6 V | SET/RESET degaussing (keep Auto_SR_en on); ODR to 255 Hz, 1000 Hz with hpower; 0.8x0.8 mm WLP | Listed on MEMSIC's site; lifecycle not stated |
| BMM150 (Bosch) | ±1300 µT (x, y), ±2500 µT (z), 0.3 µT | I2C, SPI; 1.62-3.6 V; WLCSP 1.56x1.56 | | Not available for new designs; Bosch recommends BMM350 |

### 2.4 Fusion IMUs

| Part | What it is | Interfaces | Notes | Status |
|---|---|---|---|---|
| BNO055 (Bosch) | 9-axis plus Cortex-M0 fusion; 100 Hz fused output in IMU/NDOF modes | I2C, UART, HID-I2C; VDD 2.4-3.6 V, VDDIO 1.7-3.6 V | I2C violates the protocol at times: poor with ESP32, ESP32-S3 and I2C muxes, better with SAMD51, RP2040, STM32F4, nRF52840 (Adafruit); addresses 0x28 and 0x29 (Bosch driver); Adafruit's breakout answers at 0x28 and moves to 0x29 with ADR high | Not recommended for new designs |
| BNO085 / BNO086 (CEVA, co-developed with Bosch) | 9-axis plus Cortex-M0+ running MotionEngine; rotation vectors, dynamic calibration, activity classification | PS1/PS0: 00 I2C, 01 UART-RVC, 10 UART, 11 SPI; I2C 0x4A, 0x4B with SA0/DI high; 400 kHz; 2.4-3.6 V | INT and RST needed (required for SPI); SparkFun calls its I2C timing finicky, so prefer SPI or UART-RVC in products (common practice) | Lifecycle not stated |
| BHI260AP (Bosch) | Programmable sensor hub: 32-bit MCU plus 6-axis IMU, BSX fusion firmware, self-learning activity AI | Host I2C (default, to 3.4 Mbit/s; 0x28 with HSDO low, 0x29 high) or SPI (4- or 3-wire, to 20 Mbit/s, 50 Mbit/s in turbo mode; HCSB low selects SPI until reset); master SPI/I2C ports for extra sensors; QSPI for external flash | 1.8 V; 8 µA standby; LGA-44 3.6x4.1x0.83. Firmware runs from RAM: with HOSTBOOT high the host uploads it after every reset; with HOSTBOOT low it boots from external QSPI flash and falls back to host boot if the image is invalid | Listed; lifecycle not stated |

## 3. Interfaces, addresses and wiring

### 3.1 I2C addresses

| Part | Addresses | Select pin |
|---|---|---|
| MPU-6050, ICM-42688-P, ICM-42670-P | 0x68 / 0x69 | AD0 / AP_AD0 low / high |
| BMI160, BMI270 | 0x68 / 0x69 (Bosch's BMI270 Sensor API defines both; its BMI160 driver defines only 0x68) | SDO low / high (unverified: Bosch datasheet text cuts off before the interface section) |
| BMI088 | Accel 0x18 / 0x19; gyro 0x68 / 0x69 | SDO1, SDO2 |
| LSM6DSO, LSM6DSOX, LSM6DS3TR-C | 0x6A / 0x6B | SDO/SA0 low / high (WHO_AM_I: LSM6DSO and LSM6DSOX 0x6C, LSM6DS3TR-C 0x6A) |
| ADXL345 | 0x53 / 0x1D | ALT ADDRESS low / high |
| ADXL355 | 0x1D / 0x53 | MISO/ASEL low / high (opposite to ADXL345) |
| LIS3DH, LIS2DW12 | 0x18 / 0x19 | SA0 low / high |
| MMA8452Q | 0x1C / 0x1D | SA0 low / high |
| QMC5883L / QMC5883P / HMC5883L / MMC5603NJ | 0x0D / 0x2C / 0x1E / 0x30 | Fixed (QMC5883P and MMC5603NJ variants with other addresses exist) |
| BNO055, BHI260AP | 0x28 / 0x29 | ADR on Adafruit's BNO055 board; HSDO low / high on BHI260AP |
| BNO08x | 0x4A / 0x4B | SA0 (DI on Adafruit boards) |
| AS5600 / AS5600L | 0x36 fixed / 0x40 programmable | |

Resolve clashes with the select pin, a second bus, or an I2C mux. 0x68 is also used by common RTCs (common practice): an MPU-6050 next to an RTC needs AD0 high.

### 3.2 I2C or SPI

- I2C: two wires, fine for 100-400 Hz orientation work. The ICM-426xx parts accept 1 MHz.
- SPI: needed for kHz ODRs, high-rate FIFO drains and flight controllers. Many sensors select SPI when CS goes low; for I2C operation tie CS high (ADXL345 has no default CS state).
- Register reads over SPI set the MSB of the address byte on TDK, ST and Bosch parts (common practice). Check the SPI mode per datasheet.
- Hold off other traffic during FIFO bursts; long I2C transactions block slow peripherals sharing the bus.

### 3.3 Wiring and level shifting

- Power the sensor from a clean 3.3 V or 1.8 V rail; use VDDIO for the MCU logic level where the part has it.
- Breakout boards such as GY-521 carry an LDO and 3.3 V pull-ups (common practice). With a 5 V AVR this works only marginally (ATmega VIH is 0.6 x VCC = 3.0 V, common practice); use a BSS138 or PCA9306 I2C shifter for products. SPI from 5 V logic needs a 74LVC buffer at 3.3 V.
- Route INT pins to interrupt-capable GPIOs; configure push-pull or open-drain and the active level to match.
- Decoupling (datasheets): ICM-42688-P 0.1 µF + 2.2 µF X7R on VDD, 10 nF on VDDIO; LSM6DSO 100 nF on VDD and VDDIO; ADXL345 1 µF tantalum at VS and 0.1 µF ceramic at VDDIO.

## 4. Sensor fusion

### 4.1 Tilt from the accelerometer

roll = atan2(ay, az); pitch = atan2(-ax, sqrt(ay² + az²)) (common practice). Valid only when the device is not accelerating. Skip or down-weight the accelerometer correction when |a| differs from 1 g by more than about 10 % (common practice).

### 4.2 Complementary filter

θ(k) = α x (θ(k-1) + ω(k) x Δt) + (1 - α) x θacc(k), with α = τ / (τ + Δt).

The gyro term follows fast motion; the accelerometer term removes drift slower than τ. Worked example (computed): 100 Hz (Δt = 0.01 s), τ = 0.5 s gives α = 0.5 / 0.51 = 0.980. Use it for single-axis balance or tilt; switch to quaternions for full 3D orientation.

### 4.3 Madgwick, Mahony, Kalman

- **Madgwick**: quaternion filter with one gain (β) that pulls the gyro integration toward the accelerometer (and magnetometer) solution. 6-axis (IMU) and 9-axis (AHRS) forms. The algorithm is now maintained by x-io as the Fusion library. Start with β around 0.03-0.1 and tune (common practice).
- **Mahony**: proportional-integral correction on the error between measured and estimated gravity (and magnetic) directions; the integral term estimates gyro bias. Typical Kp 0.5-2, small Ki (common practice).
- **Kalman (EKF/ESKF)**: models gyro bias and noise covariances explicitly; best when you need bias estimation and uncertainty (aircraft, robots). Heavier and harder to tune; reuse an existing implementation (common practice).
- **On-chip fusion**: BNO085/BNO086 or BHI260AP when firmware effort must be minimal.
- 6-axis fusion cannot observe yaw. Heading needs a calibrated magnetometer: tilt-compensate the magnetic vector with roll and pitch, compute atan2 of the horizontal components, then add local declination (common practice).
- Run fusion at a fixed rate from FIFO timestamps or the data-ready interrupt; jitter in Δt appears as angle error.

## 5. Calibration

### 5.1 Gyroscope bias

- Hold still, average 2-5 s of samples, subtract (common practice). Repeat at each start-up or when a stationary detector (low variance on all axes) fires.
- Initial offsets justify it: MPU-6050 ZRO ±20 dps, LSM6DSO ±1 dps, ICM-42688-P ±0.5 dps (board level).
- Bias drifts with temperature (ICM-42688-P ±5 mdps/°C, LSM6DSO ±0.010 dps/°C). For wide temperature ranges, store bias against temperature (common practice).

### 5.2 Accelerometer 6-position tumble (ST DT0053)

Model: measured = M x true + offset, where M holds gains (diagonal) and cross-axis terms. Place the board with gravity along +X, -X, +Y, -Y, +Z, -Z, averaging each position.

- Offset per axis = (reading at +1 g + reading at -1 g) / 2.
- Gain per axis = (reading at +1 g - reading at -1 g) / 2.
- Full 12-parameter fit: augment each true vector with 1, stack N >= 4 positions, solve Unknowns (3 x 4) = Acc x trueAccᵀ x inv(trueAcc x trueAccᵀ). On an MCU accumulate only the 3 x 4 and 4 x 4 sums.

Worked example (computed): X reads +1.020 g at +X and -0.990 g at -X: offset = 0.015 g, gain = 1.005; corrected = (raw - 0.015) / 1.005.

Calibrate after reflow and in the enclosure; datasheet offsets (±20 mg on LSM6DSO and ICM-42688-P, ±50-80 mg on MPU-6050) shift with mounting stress.

### 5.3 Magnetometer hard and soft iron (NXP AN4246)

Model: Bp = W x R x B + V. V (hard iron) is a constant offset from magnetised parts and sensor offset; W (soft iron) is a 3 x 3 matrix from induced fields, gain mismatch and misalignment. Raw readings over all orientations lie on an ellipsoid centred at V; corrected = W⁻¹ x (Bp - V).

Procedure:
1. Assemble the final product (battery, speaker, screws, cables in place).
2. Rotate it through as many orientations as possible; use the accelerometer to confirm coverage of roll and pitch. Ten readings at one orientation differ only by noise and give a poor fit.
3. Fit: 4 parameters (V and field magnitude, W = identity) by linear least squares, at least 4 points; 7 parameters (diagonal W); or the full 10-parameter ellipsoid, taking W⁻¹ as the symmetric matrix square root of the fitted shape matrix.
4. Check the residual; reject fits with poor coverage or a field magnitude far from local Earth field (roughly 25-65 µT, common practice).
5. Store V and W⁻¹ in non-volatile memory (`embedded-firmware/references/persistence-and-power-fail.md`).

Quick min/max approach (computed example, diagonal soft iron only): X spans -20 to 60 µT, Y -55 to 35 µT, Z -70 to 10 µT. Offsets are the midpoints: 20, -10, -30 µT. Half-ranges 40, 45, 40 µT, average 41.7 µT; scale factors 1.04, 0.93, 1.04.

AN4246's worked example found a hard-iron offset of about 289 µT against a 47 µT geomagnetic field: board offsets can be several times Earth's field.

## 6. PCB layout and mounting

- **Centre of rotation**: off-centre placement adds centripetal acceleration a = ω²r. At 2 rev/s (ω = 12.6 rad/s) and r = 5 cm, a = 7.9 m/s², about 0.8 g (computed).
- **Axes**: align sensor axes with the product axes, mark the pin-1 orientation on silkscreen, and record the axis mapping in firmware.
- **Stress (ST TN0018)**: no routing or vias on the top layer under the package; bottom-layer planes and traces only for accelerometer, gyro and pressure sensors; symmetric pad connections; screw holes more than 2 mm away and the sensor between fasteners; at least 10 mm from external force points (connectors, buttons); avoid board edges, hot spots and batteries; no underfill near or opposite the MEMS; stencil 90-150 µm; do not reuse desoldered parts.
- **Magnetometers**: no planes or traces under them; keep away from screws, shields, battery cans, inductors, speakers and motors. A wire carrying 1 A at 10 mm makes B = µ0 I / (2π r) = 20 µT (computed), comparable to Earth's field. Route supply and return together so fields cancel; keep switching regulators and motor wiring far away; drones mount the compass on a mast with the GPS (common practice).
- **Thermal**: keep away from regulators and the MCU; temperature gradients drive bias drift.
- **Vibration mounting**: mount rigidly to measure structure motion; soft-mount flight controllers to cut motor vibration (common practice).

KiCad footprints (standard library; compare pad geometry with each datasheet land pattern):

| Package | Footprint | Parts |
|---|---|---|
| LGA-14 2.5 x 3 mm, 0.5 mm | `Package_LGA:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y`, `Package_LGA:Bosch_LGA-14_3x2.5mm_P0.5mm` | LSM6DSO, ICM-42688-P, ICM-42670-P, BMI270 |
| LGA-16 3 x 3 mm | `Package_LGA:LGA-16_3x3mm_P0.5mm_LayoutBorder3x5y` | LIS3DH |
| LGA-12 2 x 2 mm | `Package_LGA:LGA-12_2x2mm_P0.5mm` | LIS2DW12 |
| LGA-14 3 x 5 mm, 0.8 mm | `Package_LGA:LGA-14_3x5mm_P0.8mm_LayoutBorder1x6y` | ADXL345 |
| QFN-24 4 x 4 mm | `Sensor_Motion:InvenSense_QFN-24_4x4mm_P0.5mm` | MPU-6050 (legacy) |
| SOIC-8 | `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | AS5600, AS5600L |
| TSSOP-14 | `Package_SO:TSSOP-14_4.4x5mm_P0.65mm` | AS5048A/B |

## 7. Vibration and filtering

- **Aliasing**: content above ODR/2 folds into the passband and looks like slow drift or tilt. Use the hardware anti-alias filter (ICM-42688-P AAF 42-3979 Hz) or the digital low-pass (MPU-6050 DLPF 5-260 Hz), or sample fast and decimate in firmware.
- **Clipping**: vibration peaks that hit full scale rectify into an offset. Leave headroom (±16 g or more on drones; BMI088 reaches ±24 g) (common practice).
- **Measure first**: log FIFO data at the highest ODR, run an FFT, find motor or fan frequencies, then add low-pass or notch filters (common practice).
- **Mechanics**: board resonances amplify vibration; stiffen or damp the mount rather than filtering harder.

## 8. Built-in motion features

| Feature | Parts with it |
|---|---|
| Step counter / detector | BMI270, LSM6DSO/LSM6DSOX, LSM6DS3TR-C, ICM-42670-P and ICM-42688-P (APEX), BHI260AP |
| Tap / double tap | ADXL345, LIS2DW12, LSM6DSO, ICM-42688-P |
| Free-fall | ADXL345, LIS2DW12, LSM6DSO, ICM-42670-P |
| Wake-on-motion, significant motion | ICM-42670-P, ICM-42688-P, LSM6DSO, LIS2DW12 |
| 6D/4D orientation | LSM6DSO, LIS2DW12 |
| Programmable FSM, machine learning core | LSM6DSOX (FSM also on LSM6DSO) |

Pattern for battery products: leave a LIS2DW12 (0.38 µA) or ICM-42670-P in a low-power motion-detect mode, route its interrupt to an RTC-domain GPIO, keep the MCU in deep sleep until it fires (common practice).

## 9. Magnetic angle sensors and encoders

| Part | Resolution | Interfaces | Supply | Key facts |
|---|---|---|---|---|
| AS5600 | 12-bit | I2C 0x36 (to 1 MHz, no clock stretching); OUT pin analog 0-100 % or 10-90 % VDD, or PWM 115/230/460/920 Hz | 4.5-5.5 V on VDD5V, or 3.0-3.6 V with VDD5V and VDD3V3 tied | ZPOS/MPOS burn at most 3 times, settings once; minimum programmed range 18°; tie DIR, never leave it floating |
| AS5600L | 12-bit | I2C 0x40, address programmable; PWM | As AS5600 | 100 nF on VDD5V and 1 µF on VDD3V3 in 5 V mode |
| AS5048A / AS5048B | 14-bit (0.0219°), PWM 12-bit at about 1 kHz | A: SPI (100 ns minimum clock period); B: I2C, address from OTP plus A1/A2 | 4.5-5.5 V, or 3.0-3.6 V with VDD3V tied to VDD | TSSOP-14; 10 µF on VDD3V in 5 V mode |
| TLE5012B (Infineon) | 15-bit, 0.01° | SSC (SPI-compatible) up to 8 Mbit/s; incremental IIF, PWM, HSM, SPC | Per datasheet | GMR; 1.0° maximum error over life and temperature with autocalibration; Tj -40 to 150 °C; automotive qualified |

Magnet and mechanics: diametrically magnetised two-pole magnet, typically 6 mm diameter; air gap 0.5-3 mm (AS5600) or 0.5-2.5 mm (AS5048); axial field 30-90 mT (AS5600) or 30-70 mT (AS5048); centre within 0.25 mm of the IC; non-ferromagnetic holder. Check the magnitude/status register at start-up and flag magnet-too-weak or too-strong as faults.

Ownership: ams OSRAM sold its non-optical sensor business to Infineon (closed mid-2026); AS5600 and AS5048 datasheets are now published by Infineon. Recheck part numbers and ordering codes.

Optical and mechanical quadrature encoders: count edges with hardware (ESP32 PCNT, STM32 timer encoder mode) rather than interrupts (common practice); wiring and debouncing are in `embedded-firmware/references/io-patterns.md`, motor feedback in `electronics-fundamentals/references/motors-and-actuators.md`.

## 10. ToF distance (brief)

Time-of-flight ranging sensors are optical parts with their own cover-glass, crosstalk and ambient-light rules. Use `peripherals/references/optical-and-light-sensors.md`; do not size them from this file.

## 11. Selection table

| Need | First choice | Alternatives | Avoid for new designs |
|---|---|---|---|
| General 6-axis orientation | ICM-42670-P | LSM6DSO, BMI270 | MPU-6050, BMI160 |
| Low-noise 6-axis (balancing robots, stabilisers) | ICM-42688-P | LSM6DSO | MPU-6050 |
| Drone flight controller | ICM-42688-P on SPI | BMI088 (vibration robust) | ICM-20948, MPU-9250 |
| Wearable, step counting | BMI270 | LSM6DSOX (MLC), ICM-42670-P (APEX), BHI260AP | BMI160 |
| Wake on motion at microamps | LIS2DW12 | LIS3DH, ADXL345 | MMA8452Q |
| Precision tilt, vibration monitoring | ADXL355 | LSM6DSO at low ODR | Consumer IMUs for 0.01° work |
| Absolute orientation with little firmware | BNO085 / BNO086 | BHI260AP | BNO055 |
| Compass heading | LIS2MDL or MMC5603NJ plus 6-axis IMU and own fusion | QMC5883L for hobby builds | HMC5883L, LIS3MDL, BMM150, LSM9DS1 |
| Shaft or knob angle | AS5600 | AS5048A (14-bit SPI) | Potentiometers in high-cycle uses (common practice) |
| Automotive or high-temperature angle | TLE5012B | AS5048A | |

When the selection is final, record the part, status date and second source in the part table (`pcb-design/references/part-selection.md`) and verify JLCPCB stock before layout.

## Sources

- https://www.rapidonline.com/news/mpu6050-alternatives-equivalents
- https://adm.invensense.tdk.com/mpu-6050-not-new-design
- https://community.sparkfun.com/t/mpu6050-obsolete/63218
- https://canada.newark.com/invensense/mpu-6050/gyroscope-accelerometer-mems-3axis/dp/37T8113
- https://alliance.seas.upenn.edu/~medesign/wiki/uploads/Guides/MPU6050_datasheet.pdf
- https://cdn.sparkfun.com/datasheets/Sensors/Accelerometers/RM-MPU-6000A.pdf
- https://discuss.px4.io/t/mpu-9250-end-of-life-migrate-to-icm-20948/9262
- https://invensense.tdk.com/products/motion-tracking/9-axis/icm-20948/
- https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42688-p/
- https://invensense.tdk.com/products/motion-tracking/6-axis/icm-42670-p/
- https://www.farnell.com/datasheets/3045877.pdf
- https://static.chipdip.ru/lib/617/DOC014617647.pdf
- https://www.farnell.com/datasheets/3432384.pdf
- https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi270/
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf
- https://community.bosch-sensortec.com/t5/MEMS-sensors-forum/What-is-the-reasoning-behind-the-BMI270-requiring-an-8KB-upload/m-p/19913
- https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi160/
- https://community.bosch-sensortec.com/mems-sensors-forum-jrmujtaw/post/bmi160-succsessor-GIM5CWwvsZdka5t
- https://www.bosch-sensortec.com/products/motion-sensors/imus/bmi088/
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi088-ds001.pdf
- https://www.st.com/en/mems-and-sensors/lsm6dso.html
- https://www.st.com/resource/en/datasheet/lsm6dso.pdf
- https://www.st.com/en/mems-and-sensors/lsm6dsox.html
- https://www.st.com/en/mems-and-sensors/lsm6ds3tr-c.html
- https://www.st.com/en/mems-and-sensors/lsm9ds1.html
- https://www.st.com/en/mems-and-sensors/lis3dh.html
- https://www.st.com/resource/en/datasheet/lis3dh.pdf
- https://www.st.com/en/mems-and-sensors/lis2dw12.html
- https://www.st.com/resource/en/datasheet/lis2dw12.pdf
- https://www.analog.com/en/products/adxl345.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/adxl345.pdf
- https://www.analog.com/en/products/adxl355.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/adxl354_adxl355.pdf
- https://nxp.com/products/sensors/accelerometers/2g-4g-8g-low-g-12-bit-digital-accelerometer:MMA8452Q
- https://www.nxp.com/docs/en/data-sheet/MMA8452Q.pdf
- https://community.nxp.com/t5/Sensors/NXP-Exiting-the-Accelerometer-Business/m-p/1222223
- https://www.best-microcontroller-projects.com/hmc5883L.html
- https://api.riot-os.org/group__drivers__qmc5883l.html
- https://flowcode.co.uk/forums/viewtopic.php?p=21555
- https://www.st.com/en/mems-and-sensors/lis3mdl.html
- https://www.st.com/en/mems-and-sensors/lis2mdl.html
- https://www.espruino.com/files/MMC5603NJ.pdf
- https://www.bosch-sensortec.com/products/motion-sensors/magnetometers/bmm150/
- https://www.bosch-sensortec.com/products/smart-sensor-systems/bno055/
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bno055-ds000.pdf
- https://community.bosch-sensortec.com/mems-sensors-forum-jrmujtaw/post/bno055-production-status-VdgcISVCgV9vkm1
- https://learn.adafruit.com/adafruit-bno055-absolute-orientation-sensor/pinouts
- https://www.ceva-ip.com/product/bno-9-axis-imu/
- https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085/pinouts
- https://docs.sparkfun.com/SparkFun_VR_IMU_Breakout_BNO086_QWIIC/hardware_overview/
- https://www.bosch-sensortec.com/products/smart-sensor-systems/bhi260ap/
- https://www.nxp.com/docs/en/application-note/AN4246.pdf
- https://www.st.com/resource/en/design_tip/dt0053-6point-tumble-sensor-calibration-stmicroelectronics.pdf
- https://www.st.com/resource/en/technical_note/tn0018-surface-mounting-guidelines-for-mems-sensors-in-an-lga-package-stmicroelectronics.pdf
- https://x-io.co.uk/open-source-imu-and-ahrs-algorithms/
- https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf
- https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600l-datasheet-en.pdf
- https://www.farnell.com/datasheets/3723584.pdf
- https://esphome.io/components/sensor/as5600/
- https://www.infineon.com/row/public/documents/24/49/infineon-as5048a-as5048b-datasheet-en.pdf
- https://www.infineon.com/cms/jp/product/sensor/magnetic-sensors/magnetic-position-sensors/angle-sensors/tle5012b-e1000
- https://evertiq.com/news/2026-07-02-infineon-completes-eur-570-million-acquisition-of-ams-osram-sensor-business
- https://www.qstcorp.com/en_comp_prod/QMC5883P
- https://www.qstcorp.com/upload/pdf/202512/2C939E5AA0704285BC3BE71132B8629B.pdf
- https://www.memsic.com/magnetometer-2
- https://www.memsic.com/Public/Uploads/uploadfile/files/20220119/MMC5603NJDatasheetRev.B.pdf
- https://raw.githubusercontent.com/boschsensortec/BNO055_driver/master/bno055.h
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bhi260ap-ds000.pdf
- https://www.bosch-sensortec.com/media/boschsensortec/downloads/product_flyer/bst-bhi260ap-fl000.pdf
- https://raw.githubusercontent.com/boschsensortec/BMI270_SensorAPI/master/bmi2_defs.h
- https://raw.githubusercontent.com/boschsensortec/BMI160_driver/master/bmi160_defs.h
- https://www.st.com/resource/en/datasheet/lsm6dsox.pdf
- https://raw.githubusercontent.com/STMicroelectronics/lsm6ds3tr-c-pid/master/lsm6ds3tr-c_reg.h
