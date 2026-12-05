# BLDC and PMSM firmware, control loops and tuning

Use this file for the firmware of three-phase motors and closed loops: six-step and sensorless commutation, field-oriented control (Clarke, Park, SVPWM, current sampling), discrete PID with anti-windup and cascaded current / speed / position loops, and a tuning procedure on the bench. PWM generation with dead time, brushed DC drive, steppers, RC servos, encoder inputs, protection and the library overview are in `embedded-firmware/references/motor-control-firmware.md`. Sections keep their numbers from that file.

## Quick rules

- Run the inner loop (current) at the PWM rate or a fixed fraction of it, the speed loop 5 to 10 times slower, the position loop slower again (common practice).
- Discretise PID with a fixed sample period, put the derivative on the filtered measurement, and use back-calculation or conditional integration against the real, saturated output.
- Distinguish electrical from mechanical angle and speed: electrical = pole pairs × mechanical.
- Tune with a current-limited supply, the motor unloaded and clamped, and the lowest current limit; raise limits only after every protection has tripped once on the bench.

## 6. BLDC and PMSM motors

### 6.1 Electrical and mechanical speed

The number of electrical revolutions per mechanical revolution equals the number of pole pairs p (AN0816). f_electrical = p × rpm / 60.

Worked example (computed): a 14-pole gimbal motor (p = 7) at 3000 rpm: f_mech = 50 Hz, f_electrical = 350 Hz; six-step commutation happens 6 × 350 = 2100 times per second, every 476 µs. Back from Hall timing: rpm = 60 / (6 × p × t_step) = 60 / (6 × 7 × 476 µs) = 3000 rpm. An encoder or angle sensor must be read and converted to electrical angle (θ_e = p × θ_mech + offset, wrapped to 0..2π) every control period.

### 6.2 Six-step (trapezoidal) with Hall sensors

1. Read the Hall code (three GPIOs or the timer's Hall interface).
2. Look up the drive state: one phase PWM-high, one phase low, one floating.
3. Apply it at the Hall edge; on STM32 advanced timers preload the next state and fire a COM event so all outputs change together (AN4013).
4. Speed loop: PI on the Hall-edge rate, output = PWM duty.

Example sequence for one motor (the mapping from code to drive state differs between motors and sensor placements; take it from the motor datasheet or measure it):

| Hall code (C B A) | 101 | 100 | 110 | 010 | 011 | 001 |
|---|---|---|---|---|---|---|
| Next code forward | 100 | 110 | 010 | 011 | 001 | 101 |

To find the drive table when the datasheet lacks it (common practice): turn the rotor slowly by hand and record the Hall code sequence for the forward direction. The drive table is then the six-step sequence of drive states with an unknown offset; with a current-limited supply and low duty, try each of the six offsets and keep the one that gives the highest no-load speed at that duty (or the lowest current at a given speed). For reverse, swap the high and low phase of every entry (a 180° shift).

### 6.3 Sensorless six-step with back-EMF

From ST AN4220:

- Two phases are energised and the third floats; the floating phase voltage crosses zero (relative to the neutral, about half the DC bus) in the middle of each 60° step.
- Sample the floating phase during the PWM off-time against a threshold near zero, or during the on-time against half the DC bus.
- Commutate 30 electrical degrees after the zero crossing, which is half a step time; adjust for phase advance at high speed.
- Ignore the floating phase for a blanking time after each commutation while the winding current decays: about 25 % of a step time, never more than half, 40 % as a practical upper limit.
- Start-up: align (DC current into one phase to park the rotor), ramp open-loop with commutation on a fixed schedule, then switch to zero-crossing commutation once the back-EMF is large enough.

At 3000 rpm with p = 7 (section 6.1): step 476 µs, commutation delay 238 µs, blanking about 119 µs (computed). Sensorless control cannot see the rotor at standstill, so starting under load is rough (hardware file section 3).

### 6.4 Field-oriented control

Each control period:

1. Sample two or three phase currents at the PWM-synchronised instant (6.5).
2. Get the electrical angle θ_e from the encoder or angle sensor, or from an observer (sensorless).
3. Clarke (amplitude-invariant, with i_a + i_b + i_c = 0): i_α = i_a, i_β = (i_a + 2 i_b) / √3.
4. Park: i_d = i_α cos θ_e + i_β sin θ_e; i_q = −i_α sin θ_e + i_β cos θ_e.
5. PI controllers: i_d → 0 (no field weakening), i_q → torque command (i_q = τ / K_t). Outputs v_d, v_q.
6. Inverse Park: v_α = v_d cos θ_e − v_q sin θ_e; v_β = v_d sin θ_e + v_q cos θ_e.
7. Inverse Clarke: v_a = v_α; v_b = −v_α / 2 + (√3 / 2) v_β; v_c = −v_α / 2 − (√3 / 2) v_β.
8. Space-vector modulation, then write the three compare registers.

Transforms as given in the SimpleFOC FOC theory page. Space-vector PWM reaches a phase-voltage amplitude of V_bus / √3 = 0.577 × V_bus against 0.5 × V_bus for sine PWM, 15 % more (SimpleFOC; the ratio 2/√3 also follows from TI SPRA524). The usual implementation adds a common-mode offset (min-max injection), which gives the same line voltages as the sector-based SVPWM of SPRA524.

```c
/* FOC current loop, float (Cortex-M4F and up). Runs once per PWM period after the ADC sample. */
typedef struct { float kp, ki, integ, lim; } pi_t;

static float pi_run(pi_t *c, float err, float dt) {
    float i = c->integ + c->ki * err * dt;
    float u = c->kp * err + i;
    if (u > c->lim)       { u =  c->lim; if (err < 0.0f) c->integ = i; }   /* integrate only if it */
    else if (u < -c->lim) { u = -c->lim; if (err > 0.0f) c->integ = i; }   /* leads out of saturation */
    else                  { c->integ = i; }
    return u;
}

void foc_step(float ia, float ib, float theta_e, float iq_ref, float vbus, float dt,
              pi_t *pid_d, pi_t *pid_q, float duty[3]) {
    const float k = 0.57735027f;                         /* 1 / sqrt(3) */
    float s = sinf(theta_e), c = cosf(theta_e);          /* CORDIC on STM32G4 */
    float i_al = ia, i_be = (ia + 2.0f * ib) * k;
    float id =  i_al * c + i_be * s;
    float iq = -i_al * s + i_be * c;
    float vmax = vbus * k;                               /* linear SVPWM limit */
    pid_d->lim = pid_q->lim = vmax;
    float vd = pi_run(pid_d, 0.0f - id, dt);
    float vq = pi_run(pid_q, iq_ref - iq, dt);
    float mag2 = vd * vd + vq * vq;
    if (mag2 > vmax * vmax) { float g = vmax / sqrtf(mag2); vd *= g; vq *= g; }
    float v_al = vd * c - vq * s, v_be = vd * s + vq * c;
    float va = v_al;
    float vb = -0.5f * v_al + 0.8660254f * v_be;
    float vc = -0.5f * v_al - 0.8660254f * v_be;
    float hi = fmaxf(va, fmaxf(vb, vc)), lo = fminf(va, fminf(vb, vc));
    float off = -0.5f * (hi + lo);                       /* min-max injection = SVPWM */
    duty[0] = 0.5f + (va + off) / vbus;                  /* 0..1, then x ARR into CCR1..3 */
    duty[1] = 0.5f + (vb + off) / vbus;
    duty[2] = 0.5f + (vc + off) / vbus;
}
```

When the voltage vector is scaled back (fast operation), the PI integrators do not see that limit; switch to back-calculation against the limited v_d, v_q there (section 7.2).

### 6.5 Sampling synchronised to PWM

- Low-side shunts carry phase current only while their low-side switch conducts. With centre-aligned PWM mode 1, that is around the counter peak (section 1.3). SimpleFOC triggers the ADC at that point, when all low-side MOSFETs are on (SimpleFOC low-side current sense page).
- STM32: route a timer trigger to the ADC's injected (or regular) trigger. TRGO2 is intended for timer and ADC synchronisation, and can pulse on OC4REF edges, so CCR4 sets the sample instant within the period (AN4013). Set CCR4 just before the peak so the conversion straddles it, and account for the ADC sample time.
- Minimum window: at high duty a phase's low-side on-time shrinks below the ADC sampling plus settling time. Measure the two phases with the longest low-side on-time and compute the third from i_a + i_b + i_c = 0, or limit the maximum duty (common practice).
- Offsets: measure each channel's zero-current reading at boot with outputs at 50 % (or off) and subtract it; repeat if the temperature changes much (common practice).
- Put all phase PWM channels on one timer and all current channels on one ADC where the part allows (SimpleFOC recommendation).
- On ESP32 the sample is started from an MCPWM callback (software, with jitter); SimpleFOC lists low-side sensing as supported on STM32 F1 / F4 / G4 / L4 / F7 / H7, ESP32 with MCPWM, SAMD21 and Teensy 4, and not on Raspberry Pi Pico.

### 6.6 Loop rates and time budget

| Loop | Typical rate (common practice) | Notes |
|---|---|---|
| Current (FOC) | 10 to 40 kHz, every PWM period or every second | SimpleFOC rule of thumb: PWM around 20 kHz |
| Speed | 1 to 5 kHz | 5 to 10 times slower than the current loop |
| Position | 0.2 to 2 kHz | Feed-forward of speed improves tracking |
| Brushed DC speed | 0.1 to 1 kHz | Limited by encoder resolution (5.2) |
| Stepper planner | 0.5 to 1 kHz, plus the step ISR | Planner computes segments; ISR times steps |

Budget (computed): at 20 kHz the period is 50 µs, 8500 CPU cycles at 170 MHz, for the ADC readout, angle, transforms, two PI loops, modulation and register writes. Measure the ISR with the DWT cycle counter (`embedded-firmware/references/edge-ai.md` section 11.1 shows the setup) and keep it well under the period so the speed loop and communication still run (common practice). Use the STM32G4 CORDIC for sine and cosine and run speed and position loops at a lower interrupt priority than the current loop.

## 7. Control loops

### 7.1 Discrete PID

From the Lund University real-time systems lecture on PID implementation (sample period h):

- P = K × (β r − y), with setpoint weight β (0 to 1) to soften setpoint steps.
- I(k+1) = I(k) + (K h / T_i) × e(k), forward difference, so I can be updated after the output is sent.
- D(k) = T_d / (T_d + N h) × D(k−1) − K T_d N / (T_d + N h) × (y(k) − y(k−1)): derivative on the measurement only, filtered; N is often 5 to 20.
- Parallel-form equivalents: K_p = K, K_i = K / T_i, K_d = K × T_d.

Worked example (computed): K = 2, T_i = 50 ms, T_d = 5 ms, N = 10, h = 1 ms: integral gain per sample K h / T_i = 0.04; derivative coefficients 0.005 / 0.015 = 0.333 and 2 × 0.005 × 10 / 0.015 = 6.67.

### 7.2 Anti-windup

When the actuator saturates (duty at 100 %, voltage vector at its limit), a plain integrator keeps growing and causes overshoot when the error reverses.

- Back-calculation (tracking): I += K h / T_i × e + h / T_t × (u − v), where v is the unsaturated controller output and u the applied, saturated one. Common choices T_t = T_i or T_t = sqrt(T_i T_d) (Lund FRTN05 lecture); T_t = T_i / 2 for a PI (Lund FRTN01 lecture). Too small a T_t lets noise reset the integrator; too large reacts too slowly.
- Conditional integration (clamping): stop integrating while saturated unless the error drives the output back into range (the `pi_run()` above).
- Feed back the real limit: if a later stage limits further (vector scaling, current limit, driver chopping), the anti-windup must use that final value.

```c
typedef struct {
    float K, Ti, Td, Tt, N, beta, h, umin, umax;   /* Ti = 0 disables the integral part */
    float I, D, y_old;
} pid_t;

float pid_step(pid_t *c, float r, float y) {
    float P  = c->K * (c->beta * r - y);
    float ad = c->Td / (c->Td + c->N * c->h);
    float bd = c->K * c->Td * c->N / (c->Td + c->N * c->h);
    c->D = ad * c->D - bd * (y - c->y_old);                 /* filtered derivative on y */
    float v = P + c->I + c->D;
    float u = v < c->umin ? c->umin : (v > c->umax ? c->umax : v);
    if (c->Ti > 0.0f)
        c->I += c->K * c->h / c->Ti * (r - y) + c->h / c->Tt * (u - v);   /* back-calculation */
    c->y_old = y;
    return u;
}
```

Rules:

- Call the loop from a timer interrupt or a task released by a timer, at a fixed h; jitter in h is noise in the derivative and integral.
- Changing K or T_i on the fly with the I-term stored as above causes a bump in u; adjust I so that P + I stays the same at the moment of the change (Lund FRTN01 lecture).
- Initialise I to the current output when switching from manual to automatic (bumpless transfer) and after a fault reset.
- Use float on Cortex-M4F and up; on Cortex-M0 and AVR use Q15 / Q31 fixed point and check every product for overflow.

## 10. Tuning procedure

1. **Bench.** Current-limited supply at the lowest voltage that runs the motor, motor unloaded and clamped, scope on the gate signals, a phase node and the current-sense output. Check PWM frequency, alignment and dead time with the power stage unpowered, then powered without a motor.
2. **Protection first.** Trip the overcurrent path on purpose (lower the threshold or inject a test signal); outputs must go off at once and stay off until reset.
3. **Current sensing.** Measure offsets; apply a small DC voltage vector and compare the current with V / R to check gain and sign.
4. **Motor parameters.** R by meter (line to line divided by 2 for star) or V / I; L by LCR meter or the step time constant τ = L / R; pole pairs by counting electrical turns of a slow open-loop vector per mechanical turn; sensor direction and electrical offset by aligning the rotor with a d-axis voltage at θ_e = 0. SimpleFOC's `characteriseMotor()` estimates R and L.
5. **Current loop.** K_p = L × 2π f_bw, K_i = R × 2π f_bw, f_bw about 5 to 10 % of the loop rate and below half of it; current filter time constant about 1 / (2π × 5 f_bw) (SimpleFOC; `motor.tuneCurrentController()` automates it). Step i_q with the rotor locked: oscillation means lower f_bw.
6. **Speed and position.** Speed bandwidth 5 to 10 times below the current loop (common practice): P first, then I until the steady-state error goes without overshoot; filter the speed estimate no more than noise requires. Position: P with speed feed-forward. Brushed DC and steppers follow the same order.
7. **Release.** Repeat the protection tests at full voltage (overcurrent, stall, overvoltage in the fastest deceleration, overtemperature), log loop variables at a fixed rate and keep the plots, and record every gain, limit and threshold with units in `config.h`.

## Corrections to common advice

- "Commutate a sensorless BLDC at the zero crossing." Commutate 30 electrical degrees later, after a blanking time (AN4220).
- "SVPWM gives 15 % more torque." It gives about 15 % more usable phase voltage (0.577 against 0.5 × V_bus); torque rises only where the drive is voltage-limited, at high speed.
- "Electrical frequency = rpm × poles / 60." Use pole pairs: f_e = p × rpm / 60 with p = poles / 2.

## Sources

- ST STM32G4 series page: https://www.st.com/en/microcontrollers-microprocessors/stm32g4-series.html — 170 MHz, HRTIM 184 ps on G4x4, ADCs, comparators, motor-control kits.
- ST AN4220, Sensorless six-step BLDC commutation: https://www.st.com/resource/en/application_note/an4220-sensorless-sixstep-bldc-commutation-stmicroelectronics.pdf — zero-crossing sampling, 30° delay, blanking, start-up.
- ST X-CUBE-MCSDK: https://www.st.com/en/embedded-software/x-cube-mcsdk.html — version 6.4.2, features.
- Silicon Labs AN0816, EFM32 brushless DC motor control: https://www.silabs.com/documents/public/application-notes/an0816-efm32-brushless-dc-motor-control.pdf — Hall spacing, pole pairs, 30° after zero crossing.
- TI SPRA524, Space-vector PWM with TMS320C24x: https://www.ti.com/lit/an/spra524/spra524.pdf — SVPWM sectors, voltage limit, symmetric PWM.
- TI C2000Ware MotorControl SDK: https://www.ti.com/tool/C2000WARE-MOTORCONTROL-SDK — version, devices, algorithms.
- TI MotorWare: https://www.ti.com/tool/MOTORWARE and C2000 legacy software guide https://software-dl.ti.com/C2000/docs/software_guide/others.html — legacy status, supported devices.
- SimpleFOC: https://github.com/simplefoc/Arduino-FOC (v2.4.0, platforms), https://docs.simplefoc.com/foc_theory (transforms), https://docs.simplefoc.com/pwm_modulation (SVPWM 0.577 V_bus), https://docs.simplefoc.com/low_side_current_sense (ADC sync, MCU support), https://docs.simplefoc.com/bldcdriver6pwm (dead_zone, PWM defaults), https://docs.simplefoc.com/tuning_current_loop (PI gains, bandwidth).
- M. Maggio, "Approximation of analog controllers, PID control", Real-Time Systems lecture 8, Lund University (2020): https://www.control.lth.se/fileadmin/control/Education/EngineeringProgram/FRTN01/lectures/L08_slides1.pdf — discrete PID, filtered derivative, tracking anti-windup, bumpless changes.
- Lund University FRTN05 lecture 7, anti-windup: https://www.control.lth.se/fileadmin/control/Education/EngineeringProgram/FRTN05/2019/lec07eight.pdf — tracking time choices.
