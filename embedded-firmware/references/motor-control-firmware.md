# Motor control firmware

Use this file to write and review the firmware side of motor control: PWM generation with dead time, brushed DC drive and ramps, step generation and acceleration profiles for steppers, six-step and field-oriented control for BLDC / PMSM motors, encoder and Hall inputs, RC servo pulses, discrete PID loops with anti-windup, protection paths and a tuning procedure. Elsewhere: drivers, stall currents, supply sizing, decoupling, regeneration and encoder wiring in `electronics-fundamentals/references/motors-and-actuators.md` (read it first, this file does not repeat it); MOSFETs and gate drive in `electronics-fundamentals/references/semiconductors.md`; timer peripherals per family in `microcontrollers/references/stm32.md`, `microcontrollers/references/esp-family.md` and `microcontrollers/references/rp2040-rp2350.md`; magnetic angle sensors in `peripherals/references/imu-and-motion.md`; power-stage layout in `pcb-design/references/power-and-thermal.md`; output enable and boot states in `embedded-firmware/references/io-patterns.md`; task and interrupt priorities in `embedded-firmware/references/rtos-and-zephyr.md`. Six-step and field-oriented control, the control loops and the tuning procedure are in `embedded-firmware/references/bldc-foc-and-control-loops.md`.

## Quick rules

- Generate motor PWM with a timer peripheral (STM32 advanced timer, ESP32 MCPWM, RP2040 PWM slice), never with `delay()` loops or a software toggle.
- Use centre-aligned PWM for three-phase drives and for any drive that samples current: it gives a fixed instant to sample and symmetric switching.
- Insert dead time in hardware, from the switch and gate-driver datasheets, and check it on the gate signals with a scope before connecting a motor.
- Put overcurrent shutdown in hardware: a comparator or the gate driver's fault output into the timer's break / fault input. Firmware checks are a second layer.
- Write PWM compare values through the preload registers so a new duty takes effect at the period boundary, never in the middle of a pulse.
- Trigger current sampling from the PWM timer, at the centre of the low-side on-time for low-side shunts, not from a free-running ADC.
- Ramp every speed and current command. Pass through zero with a brake or coast interval before reversing a brushed motor.
- Read encoders with a timer encoder mode, PCNT or PIO, and extend 16-bit counters in software with a signed difference.
- Stepper step rates above a few kHz need a timer interrupt or hardware step generator, not a polled loop.
- Detect stalls (no Hall edges, no encoder counts, current at its limit with no speed) and latch a fault that needs a deliberate reset.
- After reset, a fault or a watchdog bite, all gate outputs must be off; hardware pull-downs on gate-driver inputs keep them off while the MCU is not driving them.
- Lock the timer's dead-time and break configuration (STM32 LOCK bits) once set, so a runaway write cannot disable protection.
- Tune with a current-limited supply, the motor unloaded and clamped, and the lowest current limit; raise limits only after every protection has tripped once on the bench.
- BLDC / PMSM commutation and FOC, PID loops with anti-windup and the tuning procedure: `embedded-firmware/references/bldc-foc-and-control-loops.md`.

## 1. PWM generation

### 1.1 Edge-aligned and centre-aligned counting

| Mode | Counter | Frequency | Use |
|---|---|---|---|
| Edge-aligned | 0 up to ARR, then restarts | f = f_tim / ((PSC + 1) × (ARR + 1)) | Brushed DC, fans, LEDs, servos |
| Centre-aligned | 0 up to ARR, then down to 0 | f = f_tim / ((PSC + 1) × 2 × ARR) | Three-phase inverters, current sampling, SVPWM |

STM32 timers select centre-aligned counting with non-zero CMS bits; the counter then raises update events at both overflow and underflow, and the repetition counter (RCR) divides the update rate: update = f_tim / ((PSC + 1) × (ARR + 1) × (RCR + 1)) (ST AN4013). Set RCR = 1 in centre-aligned mode to get one update per PWM period; which end of the period it lands on depends on when the counter starts, so check it once on a scope.

PWM resolution: bits = log2(number of counter steps per period).

Worked example (computed), STM32G4 timer clock 170 MHz, PSC = 0:

| PWM frequency | Edge-aligned ARR + 1 | Bits | Centre-aligned ARR | Bits |
|---|---|---|---|---|
| 20 kHz | 8500 | 13.1 | 4250 | 12.1 |
| 40 kHz | 4250 | 12.1 | 2125 | 11.1 |
| 100 kHz | 1700 | 10.7 | 850 | 9.7 |

Twelve bits at 20 kHz is more than a motor drive needs (common practice). The HRTIM on STM32G4x4 parts (184 ps resolution, ST) matters for high-frequency digital power rather than 20 kHz motor PWM.

ESP32 MCPWM: `MCPWM_TIMER_COUNT_MODE_UP` gives edge-aligned and `MCPWM_TIMER_COUNT_MODE_UP_DOWN` centre-aligned PWM. In both modes the frequency is `resolution_hz / period_ticks`; in up-down mode the counter peaks at `period_ticks / 2` (ESP-IDF MCPWM timer documentation). Example (computed): 10 MHz resolution, 500 period ticks gives 20 kHz with a peak of 250, so duty steps of 0.4 % (about 8 bits). MCPWM has no fractional divider, so pick a resolution that divides the clock evenly (ESP-FAQ).

### 1.2 Preload and update timing

- Enable preload on the compare registers (OCxPE) and the auto-reload register (ARPE) on STM32. Firmware writes the preload register; the hardware copies it into the active register at the update event (AN4013).
- On ESP32 MCPWM, choose when a new compare value applies with the comparator's `update_cmp_on_tez`, `update_cmp_on_tep` or `update_cmp_on_sync` flags; and when a new period applies with the timer's `update_period_on_empty` / `update_period_on_sync` flags.
- Six-step commutation on STM32 advanced timers: preload the next output configuration (CCxE, CCxNE, OCxM) and let a COM event transfer it in one step (AN4013), so all three phases change together.

### 1.3 Complementary outputs and dead time on STM32 advanced timers

TIM1 / TIM8 (and TIM20 on larger G4 parts) drive up to three complementary pairs (CHx and CHxN). Dead time is inserted when both CCxE and CCxNE are set together with MOE (AN4013).

Dead-time encoding in TIMx_BDTR.DTG[7:0], with t_DTS the dead-time clock period (1 / f_tim with CKD = 1). The ranges below follow ST's LL driver macro `__LL_TIM_CALC_DEADTIME` (masks DT_RANGE_x / DT_DELAY_x):

| DTG[7:5] | Dead time | Step | Range at 170 MHz (t_DTS = 5.88 ns) |
|---|---|---|---|
| 0xx | DTG[6:0] × t_DTS | 5.88 ns | 0 to 747 ns |
| 10x | (64 + DTG[5:0]) × 2 × t_DTS | 11.8 ns | 753 ns to 1.49 µs |
| 110 | (32 + DTG[4:0]) × 8 × t_DTS | 47.1 ns | 1.51 to 2.97 µs |
| 111 | (32 + DTG[4:0]) × 16 × t_DTS | 94.1 ns | 3.01 to 5.93 µs |

Worked examples (computed): 500 ns needs 500 / 5.882 = 85 steps, so DTG = 85 (0x55), giving 500.0 ns. 2 µs falls in the third range: 2000 / 47.06 = 42.5, so 32 + DTG[4:0] = 42 gives DTG = 0xC0 | 10 = 0xCA and 1.976 µs (43 would give 2.024 µs; take the longer value if margin matters).

Choosing the dead time (common practice): take the gate driver's worst-case propagation-delay mismatch plus the MOSFET's turn-off delay and fall time at the gate resistance you use, add margin, then confirm on the scope that the low-side gate is fully off before the high-side gate starts to rise, at the hottest and coldest operating temperature.

Dead time costs output voltage. Average error per phase (derived): ΔV ≈ V_bus × t_dead × f_PWM, with the sign set by the current direction. Example: 24 V × 500 ns × 20 kHz = 0.24 V (1 % of the bus). FOC firmware often adds this back as dead-time compensation at low speed.

Register-level setup (STM32G4 CMSIS names; HAL or LL calls do the same):

```c
/* TIM1 at 170 MHz: 20 kHz centre-aligned, complementary CH1..CH3, 500 ns dead time, break active high. */
#define PWM_ARR 4250u                                  /* 170 MHz / (2 x 4250) = 20 kHz */

void pwm_init(void) {
    RCC->APB2ENR |= RCC_APB2ENR_TIM1EN;
    TIM1->CR1   = TIM_CR1_CMS_0 | TIM_CR1_ARPE;        /* centre-aligned mode 1, ARR preload */
    TIM1->PSC   = 0;
    TIM1->ARR   = PWM_ARR;
    TIM1->RCR   = 1;                                   /* one update event per PWM period */
    TIM1->CCMR1 = TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2 | TIM_CCMR1_OC1PE     /* PWM mode 1 + preload */
                | TIM_CCMR1_OC2M_1 | TIM_CCMR1_OC2M_2 | TIM_CCMR1_OC2PE;
    TIM1->CCMR2 = TIM_CCMR2_OC3M_1 | TIM_CCMR2_OC3M_2 | TIM_CCMR2_OC3PE;
    TIM1->CCR1 = TIM1->CCR2 = TIM1->CCR3 = PWM_ARR / 2;                      /* 50 %: zero volts */
    TIM1->CCER  = TIM_CCER_CC1E | TIM_CCER_CC1NE | TIM_CCER_CC2E | TIM_CCER_CC2NE
                | TIM_CCER_CC3E | TIM_CCER_CC3NE;
    TIM1->BDTR  = (85u << TIM_BDTR_DTG_Pos)            /* 85 x 5.88 ns = 500 ns */
                | TIM_BDTR_BKE | TIM_BDTR_BKP          /* break input on, active high */
                | TIM_BDTR_OSSI | TIM_BDTR_OSSR        /* drive idle levels (OISx = 0: low) when off */
                | TIM_BDTR_LOCK_0;                     /* LOCK level 1: DTG and break bits frozen */
    TIM1->EGR   = TIM_EGR_UG;                          /* load the preloaded registers */
    TIM1->CR1  |= TIM_CR1_CEN;
}
/* Configure pins (alternate function) and the break source first; set MOE only when ready to drive. */
static inline void pwm_outputs_on(void)  { TIM1->BDTR |= TIM_BDTR_MOE; }
static inline void pwm_outputs_off(void) { TIM1->BDTR &= ~TIM_BDTR_MOE; }
```

With PWM mode 1 and centre-aligned counting, the high-side output is active while CNT < CCRx. All three low-side switches are therefore on around the counter peak (CNT near ARR), which is where low-side shunts are sampled (`embedded-firmware/references/bldc-foc-and-control-loops.md` section 6.5).

### 1.4 ESP32 MCPWM

Each MCPWM group has timers, operators (each with comparators, two generators, dead time, carrier and fault handling), fault detectors, sync and capture (ESP-IDF MCPWM documentation). ESP32-S3 has two MCPWM groups with three operators each, so 12 independent outputs (ESP-FAQ). Espressif measured complementary outputs at 10 kHz on ESP32-S3 with about 1 µs duty accuracy and 100 ns dead-band accuracy (ESP-FAQ).

One complementary half-bridge pair with dead time and a hardware fault input (ESP-IDF 5.x / 6.x MCPWM API; check names against the API reference of your IDF version):

```c
#include "driver/mcpwm_prelude.h"

#define PWM_RES_HZ  10000000u       /* 100 ns tick; dead-time ticks use the same resolution */
#define PWM_TICKS   500u            /* 20 kHz; up-down peak = 250 */
#define DEAD_TICKS  5u              /* 500 ns */

static mcpwm_cmpr_handle_t s_cmp;

void halfbridge_init(int pin_hi, int pin_lo, int pin_fault) {
    mcpwm_timer_handle_t tmr; mcpwm_oper_handle_t op; mcpwm_gen_handle_t hi, lo; mcpwm_fault_handle_t flt;
    mcpwm_timer_config_t tc = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
        .resolution_hz = PWM_RES_HZ, .count_mode = MCPWM_TIMER_COUNT_MODE_UP_DOWN, .period_ticks = PWM_TICKS };
    ESP_ERROR_CHECK(mcpwm_new_timer(&tc, &tmr));
    mcpwm_operator_config_t oc = { .group_id = 0 };
    ESP_ERROR_CHECK(mcpwm_new_operator(&oc, &op));
    ESP_ERROR_CHECK(mcpwm_operator_connect_timer(op, tmr));
    mcpwm_comparator_config_t cc = { .flags.update_cmp_on_tez = true };   /* new duty at counter zero */
    ESP_ERROR_CHECK(mcpwm_new_comparator(op, &cc, &s_cmp));
    mcpwm_generator_config_t gh = { .gen_gpio_num = pin_hi }, gl = { .gen_gpio_num = pin_lo };
    ESP_ERROR_CHECK(mcpwm_new_generator(op, &gh, &hi));
    ESP_ERROR_CHECK(mcpwm_new_generator(op, &gl, &lo));
    /* High while the counter is below the compare value: a pulse centred on counter zero. */
    ESP_ERROR_CHECK(mcpwm_generator_set_action_on_compare_event(hi,
        MCPWM_GEN_COMPARE_EVENT_ACTION(MCPWM_TIMER_DIRECTION_UP, s_cmp, MCPWM_GEN_ACTION_LOW)));
    ESP_ERROR_CHECK(mcpwm_generator_set_action_on_compare_event(hi,
        MCPWM_GEN_COMPARE_EVENT_ACTION(MCPWM_TIMER_DIRECTION_DOWN, s_cmp, MCPWM_GEN_ACTION_HIGH)));
    /* Dead time: delay the rising edge of HI; derive LO from HI, delay its edge and invert it. */
    mcpwm_dead_time_config_t dh = { .posedge_delay_ticks = DEAD_TICKS, .negedge_delay_ticks = 0 };
    ESP_ERROR_CHECK(mcpwm_generator_set_dead_time(hi, hi, &dh));
    mcpwm_dead_time_config_t dl = { .posedge_delay_ticks = 0, .negedge_delay_ticks = DEAD_TICKS,
                                    .flags.invert_output = true };
    ESP_ERROR_CHECK(mcpwm_generator_set_dead_time(hi, lo, &dl));
    /* Fault pin from the overcurrent comparator: one-shot brake, stays off until software recovers. */
    mcpwm_gpio_fault_config_t fc = { .group_id = 0, .gpio_num = pin_fault, .flags.active_level = 1 };
    ESP_ERROR_CHECK(mcpwm_new_gpio_fault(&fc, &flt));
    mcpwm_brake_config_t bc = { .fault = flt, .brake_mode = MCPWM_OPER_BRAKE_MODE_OST };
    ESP_ERROR_CHECK(mcpwm_operator_set_brake_on_fault(op, &bc));
    ESP_ERROR_CHECK(mcpwm_generator_set_action_on_brake_event(hi,
        MCPWM_GEN_BRAKE_EVENT_ACTION(MCPWM_TIMER_DIRECTION_UP, MCPWM_OPER_BRAKE_MODE_OST, MCPWM_GEN_ACTION_LOW)));
    /* ...repeat the brake action for MCPWM_TIMER_DIRECTION_DOWN and for the LO generator. */
    ESP_ERROR_CHECK(mcpwm_comparator_set_compare_value(s_cmp, 0));     /* start at 0 % */
    ESP_ERROR_CHECK(mcpwm_timer_enable(tmr));
    ESP_ERROR_CHECK(mcpwm_timer_start_stop(tmr, MCPWM_TIMER_START_NO_STOP));
}
/* duty 0..1 -> compare 0..250; high time = 2 x compare ticks of 500 */
```

- Brake modes: CBC (cycle-by-cycle) recovers by itself once the fault clears; OST (one-shot) stays off until `mcpwm_operator_recover_from_fault()` (ESP-IDF). Use OST for overcurrent and short circuit; CBC suits a peak-current limit.
- ADC sampling is started from the timer's `on_full` / `on_empty` callbacks or a comparator's `on_reach` callback (ESP-FAQ), that is in software. Expect interrupt latency jitter in the sample instant and keep the PWM frequency moderate (SimpleFOC uses this method on ESP32).
- Avoid pins with defined boot states for gate signals (SimpleFOC driver notes; strapping pins in `microcontrollers/references/esp-family.md`).

### 1.5 RP2040 / RP2350 PWM

The RP2040 PWM block has 8 slices and the RP2350 12; each slice drives two outputs (A and B), or measures an input's frequency or duty, and offers a phase-correct (up-down) mode (Pico SDK `hardware/pwm.h`). The counter wrap value is 16 bits (`pwm_set_wrap(uint slice, uint16_t wrap)`); GPIO 2n is channel A and 2n + 1 channel B of the same slice.

There is no dead-time generator and no break input. A half-bridge pair with dead time can still be built in phase-correct mode (derived from the counter behaviour): invert channel B and set its level higher than channel A by the dead time in counter ticks.

```c
#include "hardware/pwm.h"
#include "hardware/gpio.h"

/* pin_hi must be even: pin_hi = channel A (high side), pin_hi + 1 = channel B (low side).
   top must be below 65535 so that top + 1 (switch never on) fits in 16 bits. */
uint halfbridge_init(uint pin_hi, uint16_t top) {
    gpio_set_function(pin_hi, GPIO_FUNC_PWM);
    gpio_set_function(pin_hi + 1, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(pin_hi);
    pwm_set_wrap(slice, top);
    pwm_set_phase_correct(slice, true);            /* count up to top, then down */
    pwm_set_output_polarity(slice, false, true);   /* B inverted: high while counter >= level_b */
    pwm_set_both_levels(slice, 0, top + 1u);       /* both switches off; pull-downs hold them until here */
    pwm_set_enabled(slice, true);                  /* for 3 phases use pwm_set_mask_enabled() */
    return slice;
}
/* A high while counter < level; B high while counter >= level + dead; both off in between, twice per period. */
void halfbridge_set(uint slice, uint16_t level, uint16_t dead, uint16_t top) {
    uint32_t lim = (uint32_t)top + 1u;
    uint32_t la = level > lim ? lim : level;
    uint32_t lb = la + dead > lim ? lim : la + dead;
    pwm_set_both_levels(slice, (uint16_t)la, (uint16_t)lb);
}
```

Phase-correct frequency: f = f_sys / (div × 2 × (top + 1)) (computed from the Pico SDK `pwm.h` notes: the free-running counter advances at clk_sys / div, counts 0 to TOP before wrapping, and phase-correct mode halves the output frequency). Start all three slices together with `pwm_set_mask_enabled()` so their counters stay in phase. Without a break input, route the overcurrent comparator to the gate driver's enable or shutdown pin in hardware, and also to a GPIO interrupt that stops the PWM (common practice).

## 2. Brushed DC motors

### 2.1 Drive modes

The driver truth tables (coast, brake, forward, reverse) and the fast versus slow decay behaviour are in `electronics-fundamentals/references/motors-and-actuators.md` section 2. Firmware choices:

| Mode | How | Behaviour |
|---|---|---|
| Sign-magnitude, slow decay | One input fixed for direction, PWM on the other so the off-time brakes (both low sides on) | Speed close to linear in duty; low current ripple; the usual choice |
| Sign-magnitude, fast decay | PWM between drive and coast | Current falls fast in the off-time; poorer low-speed linearity |
| Locked anti-phase | Both legs complementary from one PWM; 50 % = zero | Direction and magnitude from one duty value; holds at 50 %; highest ripple current and losses (common practice) |

Current ripple (derived, sign-magnitude, winding resistance ignored): ΔI_pp ≈ V × D × (1 − D) / (L × f), largest at D = 0.5: ΔI_pp ≈ V / (4 L f). Example: 24 V, 1 mH, 20 kHz gives 0.3 A peak to peak. Raise f or add inductance if the ripple heats the motor or upsets current sensing.

### 2.2 Current sensing

- Low-side shunt in the bridge: the shunt only carries current while its leg conducts; sample in the middle of that on-time, triggered by the PWM timer (common practice).
- Shunt in the supply return of the whole driver, or a driver's current-sense output, filtered: gives average supply current, not motor current, during slow decay. Use it for overcurrent and power limits.
- Integrated chopping (DRV8833 xISEN, DRV8871 ILIM) limits current in hardware without firmware; set it below the motor's and driver's limits and treat it as protection, not as torque control.

### 2.3 Ramps and soft start

```c
typedef struct { float duty, step_max; } ramp_t;        /* step_max = loop period / ramp time */

float ramp_update(ramp_t *r, float target) {           /* call at a fixed rate */
    float d = target - r->duty;
    if (d >  r->step_max) d =  r->step_max;
    if (d < -r->step_max) d = -r->step_max;
    r->duty += d;
    return r->duty;
}
```

Example (computed): a 1 kHz loop and 0 to 100 % in 250 ms gives step_max = 0.001 s / 0.25 s = 0.004 per call.

- Reversal: ramp to zero, brake for a fixed time (50 to 200 ms, common practice), then change direction and ramp up. A direct jump from +100 % to −100 % drives roughly twice the supply voltage across the winding resistance at first and returns kinetic energy to the supply (regeneration; hardware file section 11).
- Minimum duty: below some duty the motor does not overcome static friction. Measure it and map commands to start just above it.
- With an encoder, run a speed PI that commands duty, or current when a current sensor is fitted (`embedded-firmware/references/bldc-foc-and-control-loops.md` section 7).

## 3. Steppers

Driver choice, current setting, TMC wiring, layout, homing and sizing: `motion-control` skill (`motion-control/references/steppers-and-drivers.md`, `motion-control/references/mechanics-homing-and-sizing.md`).

### 3.1 Step and direction drivers

Driver timing, current setting and microstep pins: `electronics-fundamentals/references/motors-and-actuators.md` section 4. Firmware rules:

- Set DIR, wait the datasheet setup time, then pulse STEP from a timer, not from `delayMicroseconds()` loops.
- Step rate = rpm / 60 × full steps per revolution × microsteps. Example (computed): 600 rpm, 200-step motor, 1/16 microstepping: 10 × 200 × 16 = 32 000 steps/s.
- Where the driver interpolates (TMC2209 MicroPlyer to 256 microsteps, CHOPCONF bit `intpol`), use 8 or 16 microsteps at the STEP pin and let the driver smooth the motion.
- Keep enable (EN) under firmware control, off at boot; use the driver's standstill current reduction when holding.

### 3.2 TMC2209 over UART

Register addresses and behaviour from the TMC2209 datasheet:

| Register | Address (read / write) | Use |
|---|---|---|
| GCONF | 0x00 / 0x80 | bit 7 `mstep_reg_select` = 1 to set microsteps by register instead of MS pins |
| IHOLD_IRUN | 0x10 / 0x90 | run and hold current |
| TPWMTHRS | 0x13 / 0x93 | upper velocity for StealthChop; above it SpreadCycle |
| TCOOLTHRS | 0x14 / 0x94 | lower velocity limit for StallGuard output and CoolStep |
| SGTHRS | 0x40 / 0xC0 | stall threshold |
| SG_RESULT | 0x41 | load value, updated every full step |
| CHOPCONF | 0x6C / 0xEC | MRES bits 27..24 (0 = 256 microsteps ... 8 = full step), `intpol` bit 28 |

- Datagrams: a write is 8 bytes (sync nibble, node address 0 to 3, register address with bit 7 set, 32 data bits high byte first, CRC8); a read is a 4-byte request answered after SENDDELAY. CRC is CRC8-ATM (x⁸ + x² + x + 1), initial value 0, bits processed LSB first.
- Sensorless homing with StallGuard4: it is intended for StealthChop mode only; a stall is flagged when SG_RESULT ≤ 2 × SGTHRS, while the step period TSTEP lies in the window TCOOLTHRS ≥ TSTEP > TPWMTHRS; DIAG goes high on a stall. Home at a moderate constant speed, tune SGTHRS on the real axis, and back off before re-homing.
- Read back every register you write (GCONF, CHOPCONF) at boot and after a driver power cycle; a driver that lost its motor supply returns to pin defaults.

### 3.3 Acceleration profiles

| Profile | Velocity | Acceleration | Notes |
|---|---|---|---|
| Trapezoidal | Linear ramps, constant cruise | Steps between 0 and ±a | Simple; jerk is unbounded at the corners, which excites resonance |
| Triangular | Ramp up then down | ±a | A trapezoid whose move is too short to reach cruise speed |
| S-curve (jerk-limited) | Smooth | Ramps at ±j | Less vibration and overshoot on stiff or high-inertia axes; needs more computation or a precomputed table |

Trapezoid arithmetic (computed from constant-acceleration kinematics): steps to reach speed v at acceleration a: n = v² / (2a); time t = v / a. If the move L < 2n (equal acceleration and deceleration), the profile is triangular with peak speed sqrt(a × L).

### 3.4 Real-time step timing

The step interval is a timer count c. D. Austin's method ("Generate stepper-motor speed profiles in real time", Embedded, 30 Dec 2004) updates it per step without a square root: c_n = c_(n−1) − 2 × c_(n−1) / (4n + 1), with negative n for deceleration. The first interval from rest follows from kinematics: c_0 = f_timer × sqrt(2 / a), with a in steps/s²; the approximation is poor at step 1 (relative error 0.45), so the article multiplies c_0 by 0.676; from step 2 the error falls below 1.4 %.

Worked example (computed): f_timer = 1 MHz, a = 50 000 steps/s², v_max = 20 000 steps/s (375 rpm at 1/16 microstepping on a 200-step motor):

- c_0 = 0.676 × 10⁶ × sqrt(2 / 50 000) = 4275 ticks (4.3 ms).
- c_min = 10⁶ / 20 000 = 50 ticks.
- Acceleration distance 20 000² / (2 × 50 000) = 4000 steps, in 0.4 s.
- At c = 50 the next possible intervals are 49 and 51 ticks, a 2 % speed step: use a faster timer (10 MHz gives 500 ticks) for smooth high speeds.

```c
/* One step per timer interrupt. Symmetric acceleration and deceleration. Float needs an FPU;
   use the integer form of the same recurrence on AVR / Cortex-M0. */
static volatile uint32_t s_done, s_len, s_decel_steps;
static float s_c, s_cmin;
static int32_t s_n;

void move_start(uint32_t len, float a, float vmax, float f_timer) {
    uint32_t n_acc = (uint32_t)(vmax * vmax / (2.0f * a));
    s_decel_steps = (len / 2 < n_acc) ? len / 2 : n_acc;      /* triangular if the move is short */
    s_c = 0.676f * f_timer * sqrtf(2.0f / a);
    s_cmin = f_timer / vmax;
    s_n = 0; s_done = 0; s_len = len;
    timer_start((uint32_t)s_c);                                /* first STEP after c0 */
}

void step_timer_isr(void) {
    step_pulse();                                              /* width from the driver datasheet */
    if (++s_done >= s_len) { timer_stop(); return; }
    uint32_t left = s_len - s_done;
    if (left <= s_decel_steps) {                               /* decelerate: n = -left .. -1 */
        s_n = -(int32_t)left;
        s_c -= 2.0f * s_c / (4.0f * s_n + 1.0f);
    } else if (s_c > s_cmin) {                                 /* accelerate */
        ++s_n;
        s_c -= 2.0f * s_c / (4.0f * s_n + 1.0f);
        if (s_c < s_cmin) s_c = s_cmin;
    }
    timer_set_interval((uint32_t)s_c);
}
```

### 3.5 Library or timer

| Approach | Step rate | Notes |
|---|---|---|
| AccelStepper (polled `run()`) | "About 4 kHz" since version 1.5; `setSpeed()` docs call above 1000 steps/s unreliable | Austin's algorithm; blocking code in the loop stalls the motor; `runToPosition()` blocks |
| FastAccelStepper (interrupt / hardware driven) | 50 k steps/s on ATmega328 / 2560, 100 k on SAMD51, 200 k on ESP32 variants (MCPWM / PCNT or RMT) and RP2040 / RP2350 (PIO) | No polling; acceleration ramps |
| Own timer ISR (section 3.4) | Limited by ISR cost; tens of kHz on a Cortex-M4 (common practice) | Full control; multi-axis coordination is your job |
| Motion controller IC or a driver with an internal ramp generator | Set by the IC | Offloads timing; configure over SPI / UART |

## 4. RC servo pulses

Timer settings per MCU, PCA9685, bus servos and servo power: `motion-control/references/servos.md` and `motion-control/scripts/servo_calc.py`.

- 50 Hz frame, 1.0 to 2.0 ms pulse (hardware file section 5), one timer channel per servo.
- STM32 (computed): PSC = 169 gives a 1 MHz tick at 170 MHz, ARR = 19 999 gives 50 Hz, CCR = 1000 to 2000 sets the pulse in 1 µs steps.
- ESP32-S3 LEDC (up to `LEDC_TIMER_14_BIT`): at 50 Hz one count is 20 ms / 16 384 = 1.22 µs, so 1 ms = 819 and 2 ms = 1638 counts (computed). MCPWM gives 12 independent outputs (ESP-FAQ).
- Limit the slew rate of the command, calibrate end points per servo, and clamp to the linkage's mechanical range.
- Decide and document the fault behaviour: stop the pulses (many servos then go limp; varies by model, common practice) or hold a safe position.

## 5. Encoders and Hall inputs

### 5.1 Quadrature decoding in hardware

- STM32: encoder interface mode. Encoder mode 3 counts every edge of TI1 and TI2 (×4); modes 1 and 2 count one input (×2); direction follows which phase leads (AN4013). Use the input filter against motor noise.

```c
/* TIM3 as a x4 quadrature counter on CH1 / CH2 (pins in alternate function mode). */
TIM3->CCMR1 = TIM_CCMR1_CC1S_0 | TIM_CCMR1_CC2S_0                  /* IC1 <- TI1, IC2 <- TI2 */
            | (3u << TIM_CCMR1_IC1F_Pos) | (3u << TIM_CCMR1_IC2F_Pos); /* filter: 8 samples */
TIM3->SMCR  = TIM_SMCR_SMS_0 | TIM_SMCR_SMS_1;                     /* encoder mode 3 */
TIM3->ARR   = 0xFFFF;
TIM3->CR1   = TIM_CR1_CEN;

static uint16_t s_last;  static int32_t s_pos;
void encoder_poll(void) {                       /* call faster than half the counter range */
    uint16_t now = (uint16_t)TIM3->CNT;
    s_pos += (int16_t)(now - s_last);          /* signed difference is correct across the wrap */
    s_last = now;
}
```

- ESP32 PCNT: the hardware counter is at most 16 bits and resets at its limits; set `flags.accum_count` and add the high and low limits as watch points so the driver accumulates overflows; a glitch filter (`max_glitch_ns`) rejects short pulses; two channels combining edge and level actions form a quadrature decoder (ESP-IDF PCNT documentation, example `peripherals/pcnt/rotary_encoder`).
- RP2040 / RP2350: the `pio_quadrature_encoder` example keeps counts in PIO independently of the CPU; `pio_quadrature_encoder_substep` adds high-resolution speed measurement (pico-examples).

Poll-rate check (computed): 1000-line encoder (4000 counts/rev) at 6000 rpm = 400 000 counts/s; a 16-bit counter wraps by half its range in 32 768 / 400 000 = 82 ms, so poll at least every 80 ms (in practice every control period).

### 5.2 Speed from position

| Method | Formula | Good at |
|---|---|---|
| Count difference per period (M method) | speed = Δcounts / (counts_per_rev × T_s) | High speed |
| Time between edges (T method, input capture) | speed = 1 / (counts_per_rev × t_edge) | Low speed |

Resolution of the M method (computed): 4000 counts/rev at T_s = 1 ms gives one count = 0.25 rev/s = 15 rpm. Below a few hundred rpm switch to edge timing, or low-pass filter the count difference and accept the delay.

### 5.3 Hall sensors

- Three sensors 120 electrical degrees apart, each high for 180 electrical degrees (Silicon Labs AN0816), give six valid codes per electrical revolution. Codes 000 and 111 cannot occur with 120° placement: treat them as a sensor or wiring fault.
- Capture each Hall edge with a timer input capture or a GPIO interrupt with a timestamp; the time between edges gives speed (`embedded-firmware/references/bldc-foc-and-control-loops.md` section 6.1).
- Pull-ups and filtering for open-drain Hall outputs: hardware file section 12.

## 8. Safety and protection

### 8.1 Hardware overcurrent trip

- STM32 advanced timers: on a break event MOE clears and each output goes to its OISx idle level (AN4013). BRK can disable the outputs or force a predefined safe state (applied after dead time); BRK2 only disables them; BRK has priority (AN4277).
- Break sources: BKIN / BKIN2 pins, internal comparators (on STM32G4 all comparators can feed TIM1 / TIM8 / TIM20 break, some with selectable polarity), plus system break sources: clock security system, Cortex-M lockup, PVD, SRAM and flash ECC errors (AN4277). Sources are ORed, so check their polarities.
- Filter: BRK and BRK2 have a digital filter; AN4277 gives 7.1 µs for BKF = 1111 at f_DTS = 36 MHz. A filter adds delay; keep it short and filter in the analog front end instead where possible. (AN4277's text does not list G4 among the series with the filter; check RM0440.)
- Lock: set at least LOCK level 1 to freeze the dead-time and break bits (AN4277).
- Restart: with AOE set, the outputs re-enable at the next update event after the break clears (AN4277); for overcurrent leave AOE clear and re-enable MOE only from the fault-reset path.
- ESP32 MCPWM: GPIO fault from an external comparator, OST brake for trips, CBC for peak-current limiting (section 1.4).
- RP2040 / RP2350 and parts without a break input: comparator to the gate driver's shutdown pin (common practice). Many three-phase gate drivers also detect overcurrent across the MOSFET and pull a fault pin; route that pin to the break input as well.

### 8.2 Firmware protection layers

| Fault | Detection | Action |
|---|---|---|
| Overcurrent (slow) | Filtered current above the continuous limit for a time (I²t) | Reduce the current limit, then fault |
| Stall, brushed DC | Current near limit and encoder speed below a threshold for 0.2 to 1 s (common practice) | Outputs off, latch fault |
| Stall, Hall BLDC | No Hall edge within a timeout while driving | Outputs off, latch fault |
| Stall, sensorless | Zero crossings lost or out of the expected window | Stop; restart via the start-up sequence a limited number of times |
| Stall, FOC | i_q at limit and speed estimate near zero | Outputs off, latch fault |
| Stall, stepper | StallGuard (TMC22xx) or encoder following error | Stop, re-home |
| Hall code 000 or 111 | Invalid code | Fault (sensor or wiring) |
| Bus overvoltage | V_bus sampled each control period above a limit (regeneration) | Limit deceleration, enable braking resistor or stop |
| Overtemperature | NTC on the power stage | Derate current, then fault |
| Control task overrun | ISR or task missed its deadline | Outputs off |

- Latch faults: the drive restarts only from a deliberate command (production rule 2 in `SKILL.md`), with the fault cause logged.
- Watchdog: feed it from the control loop only when the loop ran. A watchdog reset leaves the timer outputs inactive; the gate driver inputs need pull-downs (or internal ones in the driver) so the switches stay off until firmware configures the timer (`embedded-firmware/references/io-patterns.md`).
- Order at boot: timer configured with outputs off, break source armed and LOCK set, current offsets measured, bus voltage in range, then MOE on.

## 9. Libraries and SDKs (status as of October 2026)

| Library | Status | Targets | Use for |
|---|---|---|---|
| SimpleFOC (Arduino-FOC) | v2.4.0, MIT | Arduino boards, STM32, ESP32 family, Teensy, RP2040 / RP2350, SAMD | FOC for BLDC and steppers, 3PWM / 6PWM, encoder, Hall and magnetic sensors; `dead_zone` default 0.02 of the period (0.8 µs at 25 kHz, computed); default PWM 25 kHz (STM32), 30 kHz (ESP32) |
| ST X-CUBE-MCSDK | 6.4.2; request form with export-control terms | STM32 (G4 kits such as B-G431B-ESC1) | Single / dual FOC, sensorless observer, Hall, encoder, 1-shunt / 3-shunt / ICS, MTPA, flux weakening, six-step; Motor Control Workbench and motor profiler |
| TI C2000Ware MotorControl SDK | 6.00.00.00 (31 March 2026) | C2000 F28002x to F28P65x, F28E12x and others | Sensorless FOC and trapezoidal, eSMO, InstaSPIN-FOC (FAST observer), sensored FOC |
| TI MotorWare | Legacy, "no further revisions" | F2802x, F2805x, F2806x | Existing designs only; TI points to the MotorControl SDK |
| AccelStepper | 1.66 (2026-01-21) | Arduino | Polled moves at low step rates |
| FastAccelStepper | Version not checked | AVR, ESP32 family, SAM Due, SAMD51, RP2040 / RP2350, Teensy 4 | High step rates with ramps (section 3.5) |
| ESP-IDF MCPWM driver | IDF v6.1 docs | Chips with MCPWM (ESP32, ESP32-S3, others) | Complementary PWM, dead time, fault / brake, sync, capture |

## 11. Corrections to common advice

- "Make dead time with a software delay between switching the high side off and the low side on." Interrupts, debug halts and resets break software timing; use the timer's dead-time generator.
- "Check overcurrent in the ADC interrupt." A bridge short exceeds device ratings in microseconds; the trip belongs in hardware (comparator to break / fault), with firmware checks as backup.
- "AccelStepper is fine for fast steppers." It is polled; its own notes put the limit around 4 kHz and call speeds above 1000 steps/s unreliable. Use a timer-driven generator.
- "Higher PWM frequency is always better." Switching loss and dead-time distortion grow with frequency and the current-sampling window shrinks; about 20 kHz is a common starting point for small motors (SimpleFOC).

## Sources

- ST AN4013, Introduction to timers for STM32 MCUs: https://www.st.com/resource/en/application_note/an4013-introduction-to-timers-for-stm32-mcus-stmicroelectronics.pdf — centre-aligned mode, RCR, preload, complementary outputs, break, encoder modes, TRGO2 and OC4REF, COM event.
- ST AN4277, Using STM32 device PWM shut-down features: https://www.st.com/resource/en/application_note/an4277-using-stm32-device-pwm-shutdown-features-for-motor-control-and-digital-power-conversion-stmicroelectronics.pdf — BRK / BRK2, system break sources, G4 comparators, filter, LOCK, AOE.
- ST STM32G4 series page: https://www.st.com/en/microcontrollers-microprocessors/stm32g4-series.html — 170 MHz, HRTIM 184 ps on G4x4, ADCs, comparators, motor-control kits.
- ST LL driver `stm32g4xx_ll_tim.h` (DT_RANGE / DT_DELAY masks): https://github.com/STMicroelectronics/stm32g4xx-hal-driver/blob/master/Inc/stm32g4xx_ll_tim.h — dead-time encoding; the body of ST's `__LL_TIM_CALC_DEADTIME` macro in that file was read through a third-party code browser (https://sourcevu.sysprogs.com/stm32/HAL/macros/__LL_TIM_CALC_DEADTIME) because the GitHub page truncates long files.
- ESP-IDF MCPWM (ESP32-S3, v6.1): https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/mcpwm.html — operators, dead time, fault and brake modes, comparator update flags.
- ESP-IDF MCPWM timer page: https://docs.espressif.com/projects/esp-idf/en/latest/api-reference/peripherals/mcpwm/mcpwm_timer.html — count modes, frequency formula.
- ESP-FAQ MCPWM: https://docs.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/mcpwm.html — ADC triggering in callbacks, ESP32-S3 output count, measured dead-band accuracy, no fractional divider.
- ESP-IDF PCNT (ESP32-S3): https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/pcnt.html — 16-bit counter, accum_count, glitch filter, quadrature.
- ESP-IDF LEDC (ESP32-S3): https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/ledc.html — duty resolution, clock sources.
- Pico SDK `hardware/pwm.h`: https://github.com/raspberrypi/pico-sdk/blob/master/src/rp2_common/hardware_pwm/include/hardware/pwm.h — slices, channels, phase-correct mode, function signatures; counter rate clk_sys / div, wrap after TOP and the halved output frequency in phase-correct mode.
- pico-examples README: https://github.com/raspberrypi/pico-examples/blob/master/README.md — PIO quadrature encoder examples.
- TMC2209 datasheet rev 1.09: https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf — registers, UART datagrams, CRC, StallGuard4, MRES.
- "Generate stepper-motor speed profiles in real time" (Embedded, 30 Dec 2004): https://www.embedded.com/?p=4006438 — step-interval recurrence, 0.676 factor, error table.
- AccelStepper: https://www.airspayce.com/mikem/arduino/AccelStepper/ and https://www.airspayce.com/mikem/arduino/AccelStepper/classAccelStepper.html — version, speed limits, blocking calls, algorithm.
- FastAccelStepper: https://github.com/gin66/FastAccelStepper — platforms, step rates, drivers.
