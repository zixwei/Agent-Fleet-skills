# Servos: hobby PWM servos and bus servos

Use this file when a design positions something with an RC (hobby) servo or a serial bus servo: understanding the pulse interface, calibrating end points, powering many servos without resetting the MCU, driving them from a PCA9685 or an MCU timer (ESP32 LEDC, STM32, RP2040, AVR), and talking to Dynamixel or Feetech bus servos over half-duplex TTL or RS-485. The short overview is in `electronics-fundamentals/references/motors-and-actuators.md` section 5 and the firmware rules (slew limiting, fault behaviour) in `embedded-firmware/references/motor-control-firmware.md` section 4; this file goes deeper and does not repeat them. Steppers are in `motion-control/references/steppers-and-drivers.md`; mechanism sizing and limit switches in `motion-control/references/mechanics-homing-and-sizing.md`; RS-485 transceivers, termination and logic levels in `electronics-fundamentals/references/digital-interfaces.md`; separate supplies and brown-out handling in `electronics-fundamentals/references/power-and-batteries.md`. Numbers: `scripts/servo_calc.py` (angle and pulse, PCA9685 prescale and counts, timer settings, supply budget).

## Quick rules

- Generate servo pulses with hardware: a timer channel, ESP32 LEDC or MCPWM, RP2040 PWM, or a PCA9685. Software delays and interrupt-shared libraries jitter.
- Calibrate the end points of every servo model on the bench; 1000–2000 µs is a common nominal range, not a standard, and many servos travel further (common practice).
- Never command a pulse beyond the calibrated end points: a servo pushing against its stop draws stall current until it overheats.
- Power servos from their own rail sized for all of them stalling at once, with bulk capacitance at the connectors; join grounds at one point; keep the MCU on its own regulator (common practice).
- Hobby servo makers rarely publish stall current: measure it with a current-limited bench supply. Bus servo makers do (Dynamixel XL430-W250: 1.0 A at 9 V, 1.4 A at 12 V).
- Keep analog servos at about 50 Hz frames unless the datasheet allows faster (common practice).
- Hold the signal line low with a pull-down, or switch servo power on after the MCU has started, so servos do not twitch at power-up (common practice).
- PCA9685: PRE_SCALE = round(25 MHz / (4096 × f)) − 1, writable only in SLEEP; 121 gives 50.03 Hz and 4.88 µs per tick. Measure the real frame: NXP gives no tolerance for the internal oscillator.
- PCA9685 address 0x70 is the All Call address, enabled at power-up: do not give a board that address.
- ESP32-S3 LEDC at 50 Hz: 14 bits, 1.22 µs per count; ESP32 LEDC reaches 20 bits. Use `ledc_set_duty_and_update()` from more than one task (the set/update pair is not thread-safe).
- STM32: f = f_TIM / ((PSC + 1) × (ARR + 1)); 1 µs ticks need PSC = f_TIM / 1 MHz − 1 and ARR = 19 999 for 50 Hz. Read f_TIM from the clock tree.
- Arduino Servo on AVR takes Timer1 and disables PWM on its pins (D9, D10 on an Uno); 12 servos per timer are pulsed one after another.
- Bus servos share one data wire: control the direction (tri-state buffer, MCU half-duplex mode or an RS-485 transceiver) and switch back to receive before the servo's return delay ends.
- Dynamixel Protocol 2.0 uses CRC-16 (polynomial 0x8005, initial value 0); Feetech FT-SCS packets end in an inverted 8-bit sum.
- Feetech byte order differs by series: potentiometer servos (SCS) send 16-bit values high byte first, magnetic-encoder servos (STS) low byte first.
- Change EEPROM items of a Dynamixel (ID, baud, operating mode, return delay) only with Torque Enable = 0.

## 1. How a hobby servo works

### 1.1 Pulse interface and internal loop

A hobby servo is a small DC motor, a gearbox, a position sensor on the output (a potentiometer in most hobby servos, a magnetic encoder in better ones) and a control board. The control board measures the width of each input pulse, compares it with the sensor reading and drives the motor through an H-bridge until they match. The pulse width carries the command; the repetition rate (frame) only has to be regular.

| Property | Typical value | Source |
|---|---|---|
| Frame | 20 ms (50 Hz) | Common practice; the Arduino Servo library refreshes at 20 ms minimum |
| Pulse | about 1000 µs at one end, 1500 µs centre, 2000 µs other end; many servos travel further with about 500–2500 µs | Common practice |
| Library default end points | 544 µs and 2400 µs | Arduino Servo.h `MIN_PULSE_WIDTH`, `MAX_PULSE_WIDTH` (a library choice, not a servo spec) |
| Dead band | 1 µs (TowerPro SG90) | Maker spec page |
| Connector | 3-pin, signal / + / −, supply on the centre pin | Common practice (JR / Futaba plugs) |

Analog versus digital servos (common practice): an analog servo's amplifier drives the motor once per received pulse, so its holding stiffness depends on the frame rate; a digital servo samples the pulse with an MCU and drives the motor at a much higher internal PWM rate, so it holds harder, responds faster and draws more current at standstill. Digital servos often accept higher frame rates; check the datasheet before going above 50 Hz.

Continuous-rotation servos have the position feedback removed: about 1500 µs stops them, the offset from the stop point sets speed and direction, and the stop point varies from unit to unit. Trim it in firmware and expect speed to be non-linear in pulse width (common practice).

### 1.2 Calibrating end points

1. Power the servo from a bench supply at its working voltage with the current limit near its expected stall current (start at 1–2 A for a standard size; common practice).
2. Command 1500 µs and note the horn position.
3. Step the pulse down in 10 µs steps until the horn stops moving or the supply current jumps (the servo is at its mechanical stop). Back off 20–50 µs and record this as `min_us`. Repeat upwards for `max_us` (common practice).
4. Measure the angle between the two end points with a protractor or the linkage geometry; this is `range_deg`.
5. Store the three numbers per servo model (or per unit for precise linkages) and convert with `scripts/servo_calc.py angle --min-us ... --max-us ... --range-deg ... --angle ...`.

Example (computed): end points 600 and 2400 µs over 180° give 10 µs per degree; 1500 µs is 90°.

### 1.3 Supply ranges and stall current

- Standard hobby servos are specified at 4.8–6 V (TowerPro SG90: 1.8 kg·cm at 4.8 V, 0.1 s/60°). HV servos are specified for higher voltages by their makers; check the exact model rather than assuming a class (no HV maker data was read for this file).
- Stall current is the number that sizes the rail. Robotis publishes it for bus servos: XL430-W250 stalls at 1.0 A at 9 V, 1.3 A at 11.1 V and 1.4 A at 12 V, with 1.0–1.5 N·m stall torque. Hobby servo makers often do not; measure it: clamp the horn, command a position away from the clamp, read the bench supply current, and release within a few seconds (common practice).
- A servo that holds against a load draws a large part of its stall current continuously; a servo commanded into its own stop does the same.

### 1.4 Power design

| Item | Rule | Basis |
|---|---|---|
| Rail capacity | n × stall current for the servos that can stall together | Common practice; `servo_calc.py supply` |
| Separate rail | Buck converter or BEC for the servos; the MCU on its own regulator from the raw input | Common practice; brown-out handling in `embedded-firmware/references/persistence-and-power-fail.md` |
| Bulk capacitance | Larger of 470 µF and 100 µF per amp of peak current, low ESR, at the servo connectors | Common practice starting point; confirm the rail dip on a scope |
| Grounding | Servo current returns to the supply on its own wires; join logic ground at one point | Common practice |
| Wire gauge | Compute the drop: 7.2 A over a 1 m loop (0.5 m out and back) of 0.5 mm² copper drops 0.25 V; 1.0 mm² drops 0.12 V | Computed with copper resistivity 1.72 × 10⁻⁸ Ω·m |
| Fusing | One fuse per servo group below the wire rating | Common practice |

Example (computed, `servo_calc.py supply --count 6 --stall-current 1.2`): 7.2 A worst case; a 5–6 V rail rated 7.2 A or more and about 720 µF at the connectors.

MCU brown-out: servo start-up current and stalls pull a shared 5 V rail down and lift the ground between the servo connector and the MCU. Symptoms are resets when several servos move together. Fix the supply first (separate rail, star ground, bulk capacitance); do not raise the brown-out threshold to hide it.

### 1.5 Signal levels

- Most hobby servos accept 3.3 V pulses (common practice). If one does not, buffer with a 74AHCT1G125-class gate powered from 5 V (common practice).
- When the servo rail is up and the MCU is not, the signal pin can be driven or back-fed through the servo's input; a 220–470 Ω series resistor limits that current (common practice).
- PCA9685 outputs swing to its VDD; power it at 3.3 V for 3.3 V pulses or at 5 V for 5 V pulses (its I2C inputs are 5.5 V tolerant).

## 2. PCA9685: 16-channel 12-bit PWM over I2C

### 2.1 Datasheet facts

| Item | Value (NXP PCA9685 datasheet) |
|---|---|
| Supply | VDD 2.3–5.5 V; inputs 5.5 V tolerant |
| I2C | Up to 1 MHz (Fast-mode Plus); SDA 30 mA drive; up to 62 devices per bus |
| Address | 1, A5, A4, A3, A2, A1, A0: 0x40–0x7F 7-bit (computed from the fixed leading 1); A pins have no pull-ups, tie each high or low |
| Reserved addresses | All Call 0x70 (enabled at power-up), Sub Call 0x71, 0x72, 0x74 (disabled at power-up), software reset via General Call 0x00 + data 0x06 |
| Oscillator | Internal 25 MHz typical, no tolerance given; EXTCLK pin DC–50 MHz |
| PWM | 12-bit (4096 steps) per channel, programmable ON and OFF counts |
| PRE_SCALE | Register 0xFE, default 0x1E; prescale = round(osc / (4096 × f)) − 1; 0x03 (about 1526 Hz) to 0xFF (about 24 Hz); writable only with SLEEP = 1 |
| Outputs | Totem pole (default): sink 25 mA, source 10 mA at 5 V; open-drain option; 400 mA total per package |
| OE | Active low; with OE high, OUTNE = 00 forces outputs low, 01 high (totem pole) or high-impedance, 1x high-impedance |
| Packages | TSSOP-28 (PCA9685PW), HVQFN-28 (PCA9685BS) |
| LCSC | PCA9685PW,118: C2678753 (check stock) |

### 2.2 Registers

| Register | Address | Default | Notes |
|---|---|---|---|
| MODE1 | 0x00 | 0x11 | bit 7 RESTART, 6 EXTCLK, 5 AI (auto-increment), 4 SLEEP (1 = oscillator off), 3..1 SUB1–3, 0 ALLCALL |
| MODE2 | 0x01 | 0x04 | bit 4 INVRT, 3 OCH (0 = outputs change on STOP, 1 = on ACK), 2 OUTDRV (1 = totem pole), 1..0 OUTNE |
| LEDn_ON_L / ON_H / OFF_L / OFF_H | 0x06 + 4 × n to 0x09 + 4 × n | OFF_H bit 4 = 1 | 12-bit ON and OFF counts; bit 4 of ON_H = full on, bit 4 of OFF_H = full off (full off wins) |
| ALL_LED_ON / OFF | 0xFA–0xFD | — | Same values to all 16 channels |
| PRE_SCALE | 0xFE | 0x1E | Frame rate |

The output goes high when the counter equals ON and low when it equals OFF, so the high time is (OFF − ON) mod 4096 ticks. NXP's examples: ON = 409 (0x199), OFF = 1228 (0x4CC) for a 10 % delay and 20 % duty; ON = 3685 (0xE65) with 90 % duty wraps to OFF = 3275 (0xCCB). Outputs start in full off after reset, so servos see no pulses until firmware writes a channel.

### 2.3 Frame rate and resolution

| Target | PRE_SCALE | Real frame (25 MHz, computed) | Tick |
|---|---|---|---|
| 50 Hz | 121 (0x79) | 50.03 Hz | 4.88 µs |
| 60 Hz | 101 (0x65) | 59.84 Hz | 4.08 µs |
| 100 Hz | 60 (0x3C) | 100.06 Hz | 2.44 µs |
| Default | 30 (0x1E) | 196.89 Hz (the datasheet calls it 200 Hz) | 1.24 µs |
| 330 Hz (digital servos that allow it) | 17 (0x11) | 339.08 Hz | 0.72 µs |

At 50 Hz a 1000 µs span is 205 ticks, about 0.88° per tick over 180° (computed). That is coarse for precise linkages; an MCU timer gives 1 µs or better (section 3).

Oscillator correction: measure the frame period on a scope, then osc = measured frequency × 4096 × (PRE_SCALE + 1), and recompute with `servo_calc.py pca9685 --osc-mhz <value>`.

### 2.4 Start-up sequence and code

1. Write MODE1 = 0x10 | 0x20 (SLEEP, AI) to stop the oscillator and enable auto-increment.
2. Write PRE_SCALE.
3. Write MODE1 = 0x20 (SLEEP cleared); wait at least 500 µs for the oscillator.
4. If MODE1 bit 7 (RESTART) reads 1 after a sleep, write it with 1 to restart the PWM channels.
5. Set MODE2 (0x04 keeps totem-pole outputs).

```c
#include <stdint.h>

#define PCA_ADDR   0x40u
#define MODE1      0x00u
#define MODE2      0x01u
#define LED0_ON_L  0x06u
#define PRE_SCALE  0xFEu

extern int  i2c_write(uint8_t addr, const uint8_t *buf, int len);   /* platform I2C */
extern void delay_us(uint32_t us);

static int pca_reg(uint8_t reg, uint8_t val) {
    uint8_t b[2] = {reg, val};
    return i2c_write(PCA_ADDR, b, 2);
}

int pca_init(uint8_t prescale) {               /* 121 for about 50 Hz at 25 MHz */
    if (pca_reg(MODE1, 0x30u)) return -1;      /* SLEEP + AI */
    if (pca_reg(PRE_SCALE, prescale)) return -1;
    if (pca_reg(MODE1, 0x20u)) return -1;      /* wake, keep AI */
    delay_us(500);
    return pca_reg(MODE2, 0x04u);              /* totem-pole outputs */
}

int pca_pulse(uint8_t ch, uint16_t on, uint16_t off) {   /* counts 0..4095 */
    uint8_t b[5] = {(uint8_t)(LED0_ON_L + 4u * ch),
                    (uint8_t)(on & 0xFFu), (uint8_t)(on >> 8),
                    (uint8_t)(off & 0xFFu), (uint8_t)(off >> 8)};
    return i2c_write(PCA_ADDR, b, 5);          /* AI writes all four registers */
}

/* 1500 us at 4.88 us per tick: on = 0, off = 307 (servo_calc.py pca9685 --pulse-us 1500) */
```

Staggering ON counts between channels spreads the output edges; it matters more for LEDs than servos but costs nothing.

## 3. MCU timers for 50 Hz with fine resolution

`scripts/servo_calc.py timer --platform <p> --clock-mhz <f> --freq 50 --pulse-us <us>` computes all of these.

### 3.1 ESP32 LEDC (ESP-IDF)

| Chip | Speed modes | Clock sources | Max resolution | 50 Hz result (computed, 80 MHz APB) |
|---|---|---|---|---|
| ESP32 | High-speed and low-speed groups, 8 channels each | APB 80 MHz, REF_TICK 1 MHz, RC_FAST about 8 MHz | 20 bits (`ledc_timer_bit_t`) | 20 bits, divider 1.53, 0.019 µs per count |
| ESP32-S3 | Low-speed only, 8 channels, 4 timers | APB 80 MHz, XTAL 40 MHz, RC_FAST about 20 MHz | 14 bits | 14 bits, divider 97.7, 1.22 µs per count; 1 ms = 819, 1.5 ms = 1229, 2 ms = 1638 counts |

ESP-IDF rejects a combination when the divider would fall below 1 (its example: 20 MHz with 3 bits fails with `div_param=128`, 2 bits works) and warns that at a timer's maximum resolution the duty must stay below 2^bits. `ledc_find_suitable_duty_resolution(src_clk_freq, timer_freq)` returns the largest usable resolution.

```c
#include "driver/ledc.h"

#define SERVO_GPIO   4
#define SERVO_BITS   LEDC_TIMER_14_BIT          /* ESP32-S3 maximum */
#define FRAME_HZ     50

void servo_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE, .duty_resolution = SERVO_BITS,
        .timer_num = LEDC_TIMER_0, .freq_hz = FRAME_HZ, .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ledc_channel_config_t c = {
        .gpio_num = SERVO_GPIO, .speed_mode = LEDC_LOW_SPEED_MODE, .channel = LEDC_CHANNEL_0,
        .timer_sel = LEDC_TIMER_0, .duty = 0, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&c));
    ESP_ERROR_CHECK(ledc_fade_func_install(0));  /* the thread-safe setter below uses it */
}

void servo_write_us(uint32_t us) {               /* 1 count = 1e6 / (50 x 16384) us */
    uint32_t duty = (us * FRAME_HZ * (1u << 14) + 500000u) / 1000000u;
    ESP_ERROR_CHECK(ledc_set_duty_and_update(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, duty, 0));
}
```

MCPWM is the alternative when many servos need their own timers: the ESP32-S3 has two MCPWM groups with 12 outputs in total (`embedded-firmware/references/motor-control-firmware.md` section 4).

### 3.2 STM32 timers (HAL)

f = f_TIM / ((PSC + 1) × (ARR + 1)) (ST AN4013 section 2.2); PSC is 16 bits, ARR 16 bits (32 bits on TIM2/TIM5-class timers of some families). PWM mode 1 keeps the output active while CNT < CCRx. f_TIM comes from the clock tree in the reference manual (it can be twice the APB clock).

| Timer clock | Finest exact (16-bit) | Resolution | 1 µs ticks |
|---|---|---|---|
| 64 MHz | PSC 19, ARR 63 999 | 0.3125 µs | PSC 63, ARR 19 999 |
| 72 MHz | PSC 23, ARR 59 999 | 0.333 µs | PSC 71, ARR 19 999 |
| 84 MHz | PSC 27, ARR 59 999 | 0.333 µs | PSC 83, ARR 19 999 |
| 170 MHz | PSC 63, ARR 53 124 | 0.376 µs | PSC 169, ARR 19 999 |

All values computed with `servo_calc.py timer --platform stm32`.

```c
/* CubeMX: TIMx channel 1 in PWM mode 1, Prescaler = 71, Period = 19999 for a 72 MHz timer clock. */
extern TIM_HandleTypeDef htim3;

void servo_start(void) {
    HAL_TIM_PWM_Start(&htim3, TIM_CHANNEL_1);
}

void servo_write_us(uint16_t us) {                /* 1 count = 1 us with these settings */
    __HAL_TIM_SET_COMPARE(&htim3, TIM_CHANNEL_1, us);
}
```

A four-channel timer drives up to four servos at the same frame. Enable compare preload (CubeMX "Output compare preload: Enable") so a new pulse width starts at the next frame, never mid-pulse.

### 3.3 RP2040 / RP2350 PWM (Pico SDK)

The PWM counter runs at clk_sys / div and counts 0..TOP, so f = clk_sys / (div × (TOP + 1)); phase-correct mode halves it. The divider is 8.4 fixed point (1.0 to 255 + 15/16) and TOP is 16 bits (Pico SDK `hardware/pwm.h`). Read the real clk_sys with `clock_get_hz(clk_sys)`; the table shows two common settings.

| clk_sys | Finest exact | Resolution | 1 µs ticks |
|---|---|---|---|
| 125 MHz | div 39 + 1/16 (39.0625), TOP 63 999 | 0.3125 µs | div 125, TOP 19 999 |
| 150 MHz | div 46 + 14/16 (46.875), TOP 63 999 | 0.3125 µs | div 150, TOP 19 999 |

```c
#include "pico/stdlib.h"
#include "hardware/pwm.h"

#define SERVO_PIN 2

void servo_init(void) {                          /* 125 MHz clk_sys: 1 us ticks, 50 Hz */
    gpio_set_function(SERVO_PIN, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(SERVO_PIN);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_clkdiv_int_frac(&cfg, 125, 0);
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
}

void servo_write_us(uint16_t us) {
    pwm_set_gpio_level(SERVO_PIN, us);           /* double-buffered: applies at the next wrap */
}
```

GPIOs 16 apart share a slice and channel (SDK note), and the two channels of a slice share its frame; plan pins so that servos on one slice can share a frame rate.

### 3.4 AVR Timer1 and the Arduino Servo library

The library (arduino-libraries/Servo, AVR code):

- Uses Timer1 on the Uno and Leonardo (the Mega allocates Timer5, 1, 3, 4 in that order) in normal mode with a prescaler of 8: 0.5 µs ticks at 16 MHz. Each compare-A interrupt ends one servo's pulse and starts the next, so up to 12 servos per timer are pulsed one after another; after the last one the timer waits until 20 ms have passed.
- Disables `analogWrite()` PWM on the timer's pins once a servo is attached (OC1A/OC1B are D9/D10 on an Uno).
- `write(v)` treats v below 200 as degrees, mapped linearly from 0–180 to the attach limits; larger values are microseconds. One degree is (2400 − 544) / 180 = 10.3 µs with the defaults (computed): use `writeMicroseconds()` for finer steps.
- `attach(pin, min, max)` stores the limits as 4 µs steps relative to 544 and 2400 µs; keep them within a few hundred microseconds of those defaults and check `readMicroseconds()` after attaching (computed from Servo.cpp).
- Twelve servos at 2.4 ms each need 28.8 ms, so the frame stretches beyond 20 ms (computed). Other interrupts (serial, `millis()`) delay the compare interrupt and move pulse edges by microseconds, which shows as jitter (common practice).

Register-level alternative for one or two servos (unverified: the ATmega328P datasheet could not be read, robots.txt): Timer1 mode 14 (fast PWM, TOP = ICR1), f = f_clk / (N × (1 + ICR1)); at 16 MHz with N = 8, ICR1 = 39 999 gives 50 Hz with 0.5 µs steps, and OCR1A = 2 × pulse_us on D9.

## 4. Bus servos

### 4.1 Physical layer and direction control

| Type | Wires | Signal | Examples |
|---|---|---|---|
| TTL half-duplex multidrop | Ground, supply, data | One data line, 5 V logic, both directions | Dynamixel X-series "TTL" models (XL430-W250: "TTL Multidrop Bus (5V Logic)"), Feetech TTL servos |
| RS-485 | Ground, supply, D+ and D− | Differential, half-duplex | Dynamixel RS-485 models, Feetech RS-485 servos |

Frames are 8 data bits, 1 stop bit, no parity (Robotis XL430-W250, Feetech FT-SCS). The master drives the line only while sending, then releases it so the addressed servo can answer:

1. Tri-state buffer: a direction GPIO enables a buffer from MCU TX onto the data line and disables it to receive; MCU RX listens through a second buffer. A dual buffer with opposite enable polarities (74LVC2G241 class) does both with one GPIO. Robotis shows its recommended circuit in each model's e-Manual "Communication Circuit" section. For a 3.3 V MCU, the receive path must turn the 5 V data line into 3.3 V: use a buffer powered from 3.3 V whose inputs tolerate 5 V (check its datasheet).
2. MCU half-duplex UART: STM32 USART single-wire mode (`HAL_HalfDuplex_Init`, TX pin open-drain with a pull-up to the bus level), or ESP-IDF `uart_set_mode(UART_NUM_x, UART_MODE_RS485_HALF_DUPLEX)`, which drives RTS as the direction signal for a buffer or transceiver.
3. RS-485: a half-duplex transceiver with DE and /RE on the direction GPIO, 120 Ω termination at the two ends of the bus (`electronics-fundamentals/references/digital-interfaces.md`).

Timing: switch to receive after the last stop bit has left the shift register (UART "transmission complete", not "FIFO empty"), and before the servo answers. Dynamixel X-series wait the Return Delay Time (address 9, unit 2 µs, default 250 = 500 µs) before replying; lower it for throughput only when the direction switch is fast and deterministic (common practice).

### 4.2 Dynamixel Protocol 2.0

Instruction packet (Robotis e-Manual):

| Field | Bytes | Content |
|---|---|---|
| Header | 3 | `FF FF FD` |
| Reserved | 1 | `00` |
| Packet ID | 1 | 0–252; 254 (0xFE) = broadcast |
| Length | 2 | Low byte first; number of parameters + 3 (instruction + CRC) |
| Instruction | 1 | See table |
| Parameters | n | Multi-byte values low byte first |
| CRC | 2 | CRC-16, low byte first |

Status packet: same layout with instruction 0x55 followed by an error byte (bit 7 = alert; 0x01 result fail, 0x02 instruction error, 0x03 CRC error, 0x04 data range, 0x05 data length, 0x06 data limit, 0x07 access error); the length includes the error byte.

| Code | Instruction | Code | Instruction |
|---|---|---|---|
| 0x01 | Ping | 0x82 | Sync Read |
| 0x02 | Read | 0x83 | Sync Write |
| 0x03 | Write | 0x8A | Fast Sync Read |
| 0x04 | Reg Write | 0x92 | Bulk Read |
| 0x05 | Action | 0x93 | Bulk Write |
| 0x06 | Factory Reset | 0x9A | Fast Bulk Read |
| 0x08 | Reboot | 0x10 | Clear |
| 0x20 | Control Table Backup | 0x55 | Status (reply) |

- Byte stuffing: when `FF FF FD` appears inside a packet the sender inserts `FD` after it; the receiver removes it after the CRC check.
- CRC: polynomial x¹⁶ + x¹⁵ + x² + 1 (0x8005), initial value 0, over every byte from the header to the last parameter.
- Broadcast: only Ping, Sync Read and Bulk Read produce replies when sent to ID 254.
- Robotis examples: Ping ID 1 = `FF FF FD 00 01 03 00 01 19 4E`; Write 512 to Goal Position (116) on ID 1 = `FF FF FD 00 01 09 00 03 74 00 00 02 00 00 CA 89`.

XL430-W250 facts (e-Manual): 6.5–12 V (11.1 V recommended), 9600 bps to 4.5 Mbps (default 57 600), default ID 1, Protocol 2.0 by default, 4096 positions per revolution. Control table: Return Delay Time 9, Operating Mode 11 (1 velocity, 3 position (default), 4 extended position, 16 PWM), Torque Enable 64, Status Return Level 68, Goal Position 116 (4 bytes), Present Position 132 (4 bytes). EEPROM items change only while Torque Enable = 0.

```c
#include <stdint.h>
#include <stddef.h>

uint16_t dxl_crc(const uint8_t *d, size_t n) {   /* CRC-16, poly 0x8005, init 0, MSB first */
    uint16_t crc = 0;
    for (size_t i = 0; i < n; i++) {
        crc ^= (uint16_t)d[i] << 8;
        for (int b = 0; b < 8; b++)
            crc = (crc & 0x8000u) ? (uint16_t)((crc << 1) ^ 0x8005u) : (uint16_t)(crc << 1);
    }
    return crc;
}

/* Write a 4-byte value; returns the packet length. No stuffing needed for these fields
   unless the value bytes form FF FF FD. */
size_t dxl_write4(uint8_t *p, uint8_t id, uint16_t addr, uint32_t v) {
    size_t n = 0;
    p[n++] = 0xFF; p[n++] = 0xFF; p[n++] = 0xFD; p[n++] = 0x00;
    p[n++] = id;
    p[n++] = 9; p[n++] = 0;                          /* 6 parameters + 3 */
    p[n++] = 0x03;                                   /* Write */
    p[n++] = (uint8_t)addr; p[n++] = (uint8_t)(addr >> 8);
    for (int i = 0; i < 4; i++) p[n++] = (uint8_t)(v >> (8 * i));
    uint16_t c = dxl_crc(p, n);
    p[n++] = (uint8_t)c; p[n++] = (uint8_t)(c >> 8);
    return n;                                        /* id 1, addr 116, 512 -> ... CA 89 */
}
```

The CRC routine reproduces all three Robotis example packets (checked for this file).

### 4.3 Feetech SCS / STS (FT-SCS protocol)

From Feetech's servo wiki (linked from feetechrc.com):

| Field | Content |
|---|---|
| Header | `FF FF` |
| ID | 0–253; 254 (0xFE) broadcast |
| Length | Number of parameters + 2 |
| Instruction | PING 0x01, READ 0x02, WRITE 0x03, REG WRITE 0x04, ACTION 0x05, parameter restore 0x06, reboot 0x08, parameter backup 0x09, reset turn count 0x0A, position calibration 0x0B, SYNC READ 0x82, SYNC WRITE 0x83 |
| Checksum | ~(ID + Length + Instruction + parameters), low byte |
| Reply | Header, ID, Length, ERROR (0 = no error), parameters, checksum |

- Byte order: potentiometer-type servos (SCS series) send 16-bit values high byte first; magnetic-encoder servos (STS series) low byte first. Check each model's memory table.
- Physical layer: TTL or RS-485; 1 start, 8 data, 1 stop bit, no parity. STS servos ship at 1 Mbit/s; the baud register at address 6 selects 1 Mbit/s (value 0) down to 38 400 bit/s (value 7) (STS memory table). Other series have their own memory tables.
- Examples: PING ID 1 = `FF FF 01 02 01 FB`, reply `FF FF 01 02 00 FC`; read present position (address 0x38, 2 bytes) = `FF FF 01 04 02 38 02 BE`, reply `FF FF 01 04 00 18 05 DD` (0x0518 = 1304, little-endian STS).
- Feetech advises against a broadcast PING with several servos on the bus; set IDs one servo at a time (the EPROM lock must be off for the change to persist).

```c
uint8_t scs_checksum(const uint8_t *pkt, int len) {   /* pkt starts at FF FF; len excludes checksum */
    uint8_t s = 0;
    for (int i = 2; i < len; i++) s += pkt[i];
    return (uint8_t)~s;                                 /* FF FF 01 02 01 -> 0xFB */
}
```

## 5. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| MCU resets when servos move | Shared rail sags, ground bounce | Separate servo rail, bulk capacitance at connectors, star ground |
| Servo jitters at rest | Pulse edges jitter (software PWM, ISR latency) or noisy supply | Hardware timer or PCA9685; scope the pulse; capacitors at the servo |
| Servo buzzes and gets hot at one end | Pulse beyond the mechanical stop | Recalibrate end points; clamp commands in firmware |
| Servo twitches at power-up | Signal floats while the MCU boots | Pull-down on the signal; power servos after the MCU |
| Travel is less than expected | End points narrower than the servo can do | Calibrate with `writeMicroseconds()`; widen within the stops |
| PCA9685 frame is 48 or 52 Hz | Oscillator off nominal | Measure and pass the real oscillator frequency |
| PCA9685 ignores PRE_SCALE | Written while awake | Set SLEEP, write PRE_SCALE, clear SLEEP, wait 500 µs |
| Two PCA9685 boards fight | Same address, or one set to 0x70 (All Call) | Distinct A5..A0; avoid 0x70–0x74 combinations in use |
| Servos limp when OE is high | OUTNE = 00 forces outputs low | Expected: use OE as a quick disable |
| Arduino PWM on D9/D10 stops | Servo library took Timer1 | Move PWM to other pins or servos to a PCA9685 |
| Continuous servo creeps at "stop" | Neutral differs per unit | Trim the stop pulse per unit |
| Bus servo never answers | Direction not switched back in time; wrong baud or ID; protocol mismatch | Switch on TX complete; scan baud rates and IDs; check protocol version |
| Bus replies are garbled | Both ends driving the line; missing level translation | Tri-state buffer or half-duplex mode; buffer with 5 V-tolerant inputs |
| Dynamixel rejects writes to ID or baud | Torque Enable is 1 | Write Torque Enable = 0 first |
| Feetech position reads 0x1805 instead of 0x0518 | Wrong byte order for the series | SCS high byte first, STS low byte first |

## Corrections to common advice

- "1 ms to 2 ms is 0° to 180° on every servo." There is no standard; travel per microsecond and the usable range vary by model. Calibrate (common practice; the Arduino library's 544–2400 µs defaults are another guess).
- "Power the servos from the Arduino 5 V pin." A single XL430-W250 stalls at 1.0–1.4 A (Robotis) and hobby servos can draw similar currents; that exceeds what USB and on-board regulators supply. Use a separate rail (common practice).
- "PCA9685 prescale 121 gives exactly 50 Hz." It gives 50.03 Hz with an exact 25 MHz clock, and NXP specifies no tolerance for the internal oscillator; measure and correct (PCA9685 datasheet).
- "Prescale = 25 MHz / (4096 × f), no rounding." The datasheet formula is round(osc / (4096 × f)) − 1 (PCA9685 datasheet).
- "The Servo library gives 1 µs resolution with write()." `write()` takes whole degrees, about 10 µs each with the defaults; `writeMicroseconds()` gives finer steps (Servo.h, computed).
- "Run analog servos at 300 Hz for faster response." Faster frames are a digital-servo feature; check the datasheet first (common practice).
- "Tie TX and RX together for a bus servo." Without direction control the MCU's TX fights the servo's reply; use a tri-state buffer, a half-duplex UART mode or an RS-485 transceiver (Robotis "Communication Circuit"; common practice).
- "Dynamixel packets end in an inverted-sum checksum." That is how Feetech FT-SCS packets end; Dynamixel Protocol 2.0 uses CRC-16 with polynomial 0x8005 (Robotis e-Manual, Feetech wiki).
- "All Feetech servos are little-endian." Potentiometer-type SCS servos are big-endian, magnetic-encoder STS servos little-endian (Feetech wiki).

## Sources

- https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf
- https://www.lcsc.com/product-detail/C2678753.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/ledc.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html
- https://www.st.com/resource/en/application_note/an4013-introduction-to-timers-for-stm32-mcus-stmicroelectronics.pdf
- https://github.com/raspberrypi/pico-sdk/blob/master/src/rp2_common/hardware_pwm/include/hardware/pwm.h
- https://github.com/arduino-libraries/Servo
- https://github.com/arduino-libraries/Servo/blob/master/src/Servo.h
- https://github.com/arduino-libraries/Servo/blob/master/src/avr/Servo.cpp
- https://github.com/arduino-libraries/Servo/blob/master/src/avr/ServoTimers.h
- https://emanual.robotis.com/docs/en/dxl/protocol2/
- https://emanual.robotis.com/docs/en/dxl/crc/
- https://emanual.robotis.com/docs/en/dxl/x/xl430-w250/
- https://www.feetechrc.com/
- https://ftservo.github.io/ftservo-wiki/
- https://ftservo.github.io/ftservo-wiki/reference/protocol/ft-scs/
- https://ftservo.github.io/ftservo-wiki/reference/parameter/memory-sts/
- https://www.towerpro.com.tw/product/sg90-7/
