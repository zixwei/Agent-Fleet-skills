# ADI-Trinamic driver features and stepper firmware

Use this file when a stepper axis uses ADI-Trinamic driver features or needs its firmware: single-wire UART (TMC2208, TMC2209, TMC2226) with datagrams, CRC and addressing, the register set, StallGuard sensorless homing, CoolStep, DIAG and INDEX, and the step-generation firmware (timers, PWM, RMT / MCPWM, PIO, libraries, homing sequences). Motor and driver choice, current setting, wiring, layout and troubleshooting are in `motion-control/references/steppers-and-drivers.md`; acceleration profiles and the real-time step recurrence in `embedded-firmware/references/motor-control-firmware.md` section 3. Sections keep their numbers from the stepper file.

## Quick rules

- StallGuard4 (TMC2209, TMC2226) works only in StealthChop; StallGuard2 (TMC2130, TMC5160) only in SpreadCycle (ADI AN-002). The TMC2208 has no StallGuard.
- In TMC UART mode set `pdn_disable` (GCONF bit 6), put 1 kΩ in the MCU TX line to PDN_UART, connect RX directly, and discard the echo of every byte you send.
- Read back IFCNT (0x02) after writes: it counts only correctly received write datagrams.
- Generate steps with a timer, PWM, RMT/MCPWM or PIO above a few kHz; the step rate is rpm / 60 × steps per rev × microsteps.

## 9. ADI-Trinamic features: UART, StallGuard, CoolStep, DIAG and INDEX

### 9.1 Single-wire UART (TMC2208, TMC2209, TMC2226)

- PDN_UART is a bidirectional pin with a Schmitt trigger at VCC_IO level. Baud rate 9600 to 500 k, detected automatically from the sync pattern of each datagram (minimum 9000 baud at a 20 MHz clock; maximum f_CLK / 16). 8 data bits, no parity, LSB first.
- Address: TMC2209 and TMC2226 take it from MS1_AD0 (bit 0) and MS2_AD1 (bit 1): four drivers per wire. The TMC2208 address is always 0. For more nodes ADI shows analog switches (74HC4066 class) selecting one driver at a time; for write-only use, drivers can share the line and receive the same data.
- Write datagram, 8 bytes: `0x05`, node address, register | 0x80, data bits 31..24, 23..16, 15..8, 7..0, CRC. The first byte is 0x05 because the sync bits 1010 go out LSB first with the reserved bits at 0 (computed).
- Read request, 4 bytes: `0x05`, node address, register (bit 7 = 0), CRC. The reply is 8 bytes: `0x05`, `0xFF` (master address), register, 4 data bytes, CRC, sent after SENDDELAY (NODECONF bits 11..8; default 8 bit times; use ≥ 2 with several nodes).
- CRC: CRC-8 with polynomial x⁸ + x² + x + 1, initial value 0, data bits taken LSB first, covering every byte before the CRC.
- Errors: a pause of more than 63 bit times between bytes resets the receiver; wait 12 idle bit times before retrying. IFCNT (0x02) increments only on correctly received writes and wraps at 255.
- Wiring (datasheet figure 4.1): MCU TX through 1 kΩ to PDN_UART, MCU RX directly to PDN_UART, VCC_IO at the MCU's logic level. Everything the MCU sends also arrives on its RX: read and drop those bytes before reading a reply. At 250 kbaud a write takes 320 µs.
- Set GCONF `pdn_disable` (bit 6) in UART mode: idle UART is high, so PDN_UART cannot also act as the standstill power-down input. Set `mstep_reg_select` (bit 7) to take the microstep resolution from CHOPCONF MRES instead of the pins.

### 9.2 Registers used most

From the TMC2209 datasheet register map (write address = read address + 0x80):

| Register | Address | Fields used here |
|---|---|---|
| GCONF | 0x00 | bit 0 I_scale_analog, bit 1 internal_Rsense, bit 2 en_SpreadCycle, bit 3 shaft, bit 6 pdn_disable, bit 7 mstep_reg_select, bit 8 multistep_filt |
| GSTAT | 0x01 | Reset and error flags |
| IFCNT | 0x02 | Write counter |
| IHOLD_IRUN | 0x10 | IHOLD bits 4..0, IRUN bits 12..8 (default 31), IHOLDDELAY bits 19..16 |
| TPOWERDOWN | 0x11 | Standstill to power-down delay (default 20, up to about 5.6 s; minimum 2 for automatic tuning) |
| TSTEP | 0x12 | Measured time between 1/256 microsteps, in clock cycles |
| TPWMTHRS | 0x13 | Upper TSTEP-velocity limit for StealthChop |
| TCOOLTHRS | 0x14 | Velocity window for StallGuard output and CoolStep |
| VACTUAL | 0x22 | Internal step generator (motion by UART instead of STEP) |
| SGTHRS | 0x40 | StallGuard4 threshold, 0–255 |
| SG_RESULT | 0x41 | StallGuard4 load value, 0–510, updated every full step; higher = less load |
| COOLCONF | 0x42 | SEMIN, SEUP, SEMAX, SEDN, SEIMIN |
| CHOPCONF | 0x6C | TOFF bits 3..0, vsense bit 17, MRES bits 27..24 (0 = 256 ... 8 = full step), intpol bit 28; reset default 0x10000053 |
| DRV_STATUS | 0x6F | Temperature flags (120, 143, 150, 157 °C), short and open-load flags, CS_ACTUAL, StealthChop indicator |
| PWMCONF | 0x70 | StealthChop amplitude settings, autoscale and autograd |

TSTEP conversion (computed): TSTEP = f_CLK / (step rate × 256 / microsteps). With the internal 12 MHz clock, 1/16 microstepping and 3200 steps/s (1 rev/s): 12 000 000 / 51 200 = 234.

### 9.3 StallGuard and sensorless homing

| Chip | StallGuard | Works in | Threshold and result | Output |
|---|---|---|---|---|
| TMC2209, TMC2226 | StallGuard4 | StealthChop only | SGTHRS 0–255; stall when SG_RESULT ≤ 2 × SGTHRS; SG_RESULT 0–510 | DIAG high, within TCOOLTHRS ≥ TSTEP > TPWMTHRS |
| TMC2130, TMC5160 | StallGuard2 | SpreadCycle only | SGT −64 to +63 (higher = less sensitive); SG_RESULT 10 bits, 0 = highest load | DIAG0 or DIAG1 (open-drain option: pull-up ≤ 47 kΩ) |
| TMC2208 | none | — | — | DIAG reports driver errors only |

Tuning StallGuard4 (ADI AN-002 and the TMC2209 datasheet):

1. Finish StealthChop tuning (section 3.3) at the operating supply voltage.
2. Pick a homing speed of a few revolutions per second: back-EMF is too small for a usable reading at very low speed (AN-002). Compute its TSTEP; set TCOOLTHRS above it and TPWMTHRS below it so the homing speed lies inside the window.
3. Move at that speed without load and read SG_RESULT; then load the axis by hand until it nearly stalls and read again. Start with SGTHRS = half of the lowest SG_RESULT seen just before stall (AN-002).
4. Arm the DIAG input only after the axis has reached homing speed; the acceleration phase reads as load.
5. Tune StallGuard2 at the maximum supply voltage with CoolStep off (SEMIN = 0); start at SGT = 0 and search about −10 to +10 (AN-002).

Limits and homing practice: `motion-control/references/mechanics-homing-and-sizing.md` section 5.

### 9.4 CoolStep, DIAG and INDEX

- CoolStep lowers the current when the StallGuard value shows little load and raises it as load returns. SEMIN = 0 turns it off; current rises when SG_RESULT < SEMIN × 32 and falls when SG_RESULT > (SEMIN + SEMAX + 1) × 32; SEIMIN sets the floor at ½ or ¼ of IRUN. On the TMC2209 it runs in StealthChop and only above the TCOOLTHRS velocity. Halving the current cuts winding dissipation to about 25 % (AN-002).
- DIAG goes high on a stall (StallGuard4) or a driver error; driver errors clear when ENN goes high.
- INDEX gives one pulse per electrical revolution (every four full steps, at microstep 0); `index_otpw` and `index_step` re-purpose it for the over-temperature pre-warning or the internal step pulses. AN-047 describes DIAG and INDEX as push-pull, active-high outputs (TMC2224).

### 9.5 TMC2130 and TMC5160 (SPI)

- SPI datagram: 40 bits (address byte plus 32 data bits); write = address | 0x80; every transfer returns a status byte in bits 39..32; SPI mode 3; SCK at most half the clock (8 MHz with a 16 MHz external clock; add 10 % margin on the internal oscillator) (TMC2130 datasheet).
- TMC5160: 8–60 V, external N-MOSFETs for large motors, built-in SixPoint ramp generator, two reference-switch inputs and an encoder interface; the MCU sends target positions over SPI or UART instead of STEP pulses.

## 12. Firmware

Step-rate arithmetic, trapezoid planning, the Austin step recurrence, the library comparison and the TMC2209 sensorless-homing condition are in `embedded-firmware/references/motor-control-firmware.md` sections 3.1–3.5.

### 12.1 AccelStepper (slow axes, polled)

```cpp
#include <AccelStepper.h>

AccelStepper axis(AccelStepper::DRIVER, 2, 5);      // STEP D2, DIR D5 (GRBL X pins)

void setup() {
  axis.setEnablePin(8);
  axis.setPinsInverted(false, false, true);         // EN is active low
  axis.setMinPulseWidth(3);                         // us; covers DRV8825's 1.9 us
  axis.enableOutputs();
  axis.setMaxSpeed(2000);                           // steps/s: keep polled rates low
  axis.setAcceleration(4000);                       // steps/s^2
  axis.moveTo(16000);
}

void loop() {
  axis.run();                                       // call as often as possible; no delay()
}
```

### 12.2 FastAccelStepper (ESP32, RP2040, AVR; interrupt or hardware driven)

```cpp
#include <FastAccelStepper.h>

FastAccelStepperEngine engine;
FastAccelStepper *axis = nullptr;

void setup() {
  engine.init();
  axis = engine.stepperConnectToPin(4);             // STEP; NULL if the pin cannot be used
  if (axis == nullptr) { for (;;) {} }
  axis->setDirectionPin(5);
  axis->setEnablePin(6);                            // check the polarity argument for your driver
  axis->setAutoEnable(true);
  axis->setSpeedInHz(20000);                        // steps/s
  axis->setAcceleration(50000);                     // steps/s^2
  axis->move(32000);                                // relative move, returns at once
}

void loop() {}
```

FastAccelStepper's README lists 50 k steps/s on AVR, 200 k on ESP32 variants (MCPWM/PCNT or RMT) and RP2040 / RP2350; the number of steppers depends on the chip (ESP32-S3: 4 MCPWM/PCNT plus 4 RMT).

### 12.3 Hardware-timer step generator (STM32, register level)

The timer makes the STEP pulse in PWM mode 1 (high while CNT < CCR1), so the pulse width is exact; the update interrupt only loads the next period. ARR and CCR1 are preloaded and change at the next update event (AN4013).

```c
#include "stm32g4xx.h"              /* any family; register names are the same for TIM2 */

#define TICK_HZ   1000000u          /* 1 us ticks */
#define PULSE_TK  3u                /* 3 us STEP high */

extern uint32_t ramp_next_period(uint32_t done, uint32_t total);  /* ticks; see firmware file 3.4 */
static volatile uint32_t s_total, s_done;

void step_timer_init(uint32_t f_tim) {
    __HAL_RCC_TIM2_CLK_ENABLE();    /* STEP pin set to TIM2_CH1 alternate function elsewhere */
    TIM2->PSC   = f_tim / TICK_HZ - 1u;
    TIM2->CCMR1 = TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2 | TIM_CCMR1_OC1PE;   /* PWM 1, preload */
    TIM2->CR1   = TIM_CR1_ARPE;
    TIM2->CCER  = TIM_CCER_CC1E;
    TIM2->DIER  = TIM_DIER_UIE;
    NVIC_EnableIRQ(TIM2_IRQn);
}

void step_move(uint32_t n) {        /* n >= 1; DIR set and settled before the call */
    s_total = n;
    s_done = 0;
    TIM2->ARR  = ramp_next_period(0, n) - 1u;
    TIM2->CCR1 = PULSE_TK;
    TIM2->EGR  = TIM_EGR_UG;        /* load ARR and CCR1 now */
    TIM2->SR   = ~TIM_SR_UIF;
    if (n == 1u) TIM2->CCR1 = 0u;   /* preloaded: no pulse in the period after the first */
    TIM2->CR1 |= TIM_CR1_CEN;       /* first pulse starts at once */
}

void TIM2_IRQHandler(void) {        /* one update = one finished period = one pulse done */
    TIM2->SR = ~TIM_SR_UIF;
    if (++s_done >= s_total) {
        TIM2->CR1 &= ~TIM_CR1_CEN;
        return;
    }
    TIM2->ARR = ramp_next_period(s_done, s_total) - 1u;
    if (s_done + 1u == s_total) TIM2->CCR1 = 0u;   /* silence the period after the last pulse */
}
```

At 1 µs ticks the period resolution limits smoothness at high rates (a 50-tick period can only step to 49 or 51); use a faster tick there.

### 12.4 RP2040 PIO idea

A state machine turns a stream of periods from its TX FIFO into STEP pulses; DMA feeds a precomputed ramp table so the CPU does nothing during the move. When the FIFO runs dry, `pull block` stalls with STEP low.

```
.program step_pulse
; each 32-bit FIFO word = extra low time x; period = x + 36 state-machine cycles
.wrap_target
    pull block
    mov x, osr
    set pins, 1 [31]    ; STEP high for 32 cycles
    set pins, 0
low:
    jmp x-- low
.wrap
```

With a clock divider of 12.5 at 125 MHz (0.1 µs per cycle) the pulse is 3.2 µs high and a period of p µs needs x = 10 × p − 36 (computed). Use `set` pins for STEP, a second state machine or a GPIO for DIR, and count words to know the position.

### 12.5 TMC2209 UART setup in C

```c
#include <stdint.h>

extern void uart_write(const uint8_t *b, int n);     /* platform UART on PDN_UART */
extern int  uart_read(uint8_t *b, int n, int timeout_ms);

static uint8_t tmc_crc(const uint8_t *d, int n) {
    uint8_t crc = 0;
    for (int i = 0; i < n; i++) {
        uint8_t byte = d[i];
        for (int b = 0; b < 8; b++) {
            if ((crc >> 7) ^ (byte & 1u)) crc = (uint8_t)((crc << 1) ^ 0x07u);
            else                          crc = (uint8_t)(crc << 1);
            byte >>= 1;
        }
    }
    return crc;
}

void tmc_write(uint8_t node, uint8_t reg, uint32_t v) {
    uint8_t b[8] = {0x05, node, (uint8_t)(reg | 0x80u),
                    (uint8_t)(v >> 24), (uint8_t)(v >> 16), (uint8_t)(v >> 8), (uint8_t)v, 0};
    uint8_t echo[8];
    b[7] = tmc_crc(b, 7);
    uart_write(b, 8);
    uart_read(echo, 8, 5);                           /* single wire: drop our own bytes */
}

int tmc_read(uint8_t node, uint8_t reg, uint32_t *v) {
    uint8_t q[4] = {0x05, node, (uint8_t)(reg & 0x7Fu), 0}, r[8], echo[4];
    q[3] = tmc_crc(q, 3);
    uart_write(q, 4);
    uart_read(echo, 4, 5);
    if (uart_read(r, 8, 10) != 8 || r[1] != 0xFF || tmc_crc(r, 7) != r[7]) return -1;
    *v = ((uint32_t)r[3] << 24) | ((uint32_t)r[4] << 16) | ((uint32_t)r[5] << 8) | r[6];
    return 0;
}

int tmc_setup(uint8_t node) {                        /* 0.8 A RMS run, 0.4 A hold at 0.11 ohm */
    uint32_t gconf, cnt0, cnt1;
    if (tmc_read(node, 0x02, &cnt0) || tmc_read(node, 0x00, &gconf)) return -1;
    gconf |= (1u << 6) | (1u << 7);                  /* pdn_disable, mstep_reg_select */
    gconf &= ~1u;                                    /* I_scale_analog = 0: ignore VREF */
    tmc_write(node, 0x00, gconf);
    tmc_write(node, 0x10, (4u << 16) | (25u << 8) | 12u);  /* IHOLDDELAY 4, IRUN 25, IHOLD 12 */
    tmc_write(node, 0x6C, 0x10000053u | (4u << 24) | (1u << 17)); /* 1/16 + intpol, vsense 1 */
    tmc_write(node, 0x11, 20u);                      /* TPOWERDOWN */
    if (tmc_read(node, 0x02, &cnt1)) return -1;
    return ((cnt1 - cnt0) & 0xFFu) == 4u ? 0 : -1;   /* every write arrived */
}
```

IRUN/IHOLD/vsense come from `scripts/stepper_calc.py current --driver tmc2209 --uart --rsense 0.11 --current 0.8 --hold-current 0.4`. Re-run the setup whenever the motor supply returns: the TMC22xx logic runs from its internal regulator fed by VS (common practice: watch IFCNT or GSTAT).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| TMC2209 UART never answers | VS off; TX/RX wiring; address pins; echo not discarded; bad CRC | VS on, 1 kΩ in TX, RX direct, MS1/MS2 levels, drop echo bytes, check CRC |
| TMC settings revert | Motor supply dropped and the driver reset | Re-write registers when VS returns; poll IFCNT or GSTAT |
| StallGuard triggers at the start of every homing move | DIAG armed during acceleration | Arm after reaching homing speed |
| StallGuard never triggers | Speed outside TCOOLTHRS/TPWMTHRS window; wrong chopper mode; StealthChop not tuned | Recompute TSTEP; StealthChop for SG4, SpreadCycle for SG2; make the AT#2 move first |

## Corrections to common advice

- "StallGuard works in any mode." StallGuard4 (TMC2209, TMC2226) needs StealthChop; StallGuard2 (TMC2130, TMC5160) needs SpreadCycle (ADI AN-002). The TMC2208 has no StallGuard at all.
- "Put 1 kΩ in both TX and RX for TMC UART." ADI's figure shows the resistor in the TX path only, RX on the wire, and the MCU receives its own transmission (TMC2209 datasheet section 4).

## Sources

- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf (sections 1–6 read; chapters 8 onward not readable through the fetch tool)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2202_TMC2208_TMC2224_datasheet_rev1.14.pdf (sections 1–6)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2226_datasheet_rev1.10.pdf (sections 1–6)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2130_datasheet_rev1.16.pdf (sections 1–6)
- https://www.analog.com/en/resources/app-notes/an-002.html (StallGuard2, StallGuard4, CoolStep tuning)
- https://www.analog.com/en/resources/app-notes/an-047.html (TMC2224 VREF range, DIAG and INDEX outputs)
- https://www.analog.com/en/products/tmc2209.html
- https://www.analog.com/en/products/tmc5160.html
- https://www.st.com/resource/en/application_note/an4013-introduction-to-timers-for-stm32-mcus-stmicroelectronics.pdf
- https://github.com/gnea/grbl/blob/master/grbl/cpu_map.h
- https://github.com/gin66/FastAccelStepper
