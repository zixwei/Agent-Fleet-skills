# UART, RS-232 and RS-485

Use this file when you design or debug an asynchronous serial link: choosing a baud rate and checking the clock error of both ends, receiving with DMA and idle detection, flow control, an RS-232 port with a MAX3232-type shifter, or an RS-485 field bus with termination, failsafe bias, direction control, isolation, surge protection and Modbus RTU. Elsewhere: logic levels, the short overview of every bus and level translators in `electronics-fundamentals/references/digital-interfaces.md`; logic-analyser and oscilloscope work, Modbus RTU timing tables, Python Modbus tools and DE timing on the scope in `embedded-firmware/references/bus-tools.md`; ready-made RS-485 modules in `peripherals/references/communication-modules.md`; surge, TVS and isolation basics in `pcb-design/references/protection-and-mains-safety.md`; cable and connector EMC in `pcb-design/references/emc-design-and-precompliance.md`; MCU pin maps in `microcontrollers/references/stm32.md`, `microcontrollers/references/esp-family.md`, `microcontrollers/references/avr-and-arduino.md` and `microcontrollers/references/rp2040-rp2350.md`; CAN and LIN in `interfaces-and-protocols/references/can-and-lin.md`. Calculators: `interfaces-and-protocols/scripts/uart_baud.py` (divider, baud error, two-end budget) and `interfaces-and-protocols/scripts/rs485_bus.py` (termination, bias, unit loads, rate × length, stubs, resistor power).

## Quick rules

- Compute the real baud rate of both ends and add their clock tolerances: for 8N1 at 16× oversampling the total mismatch must stay under about 2 % on a link with slow edges and 3.3 % on a short clean link (ADI). Run `uart_baud.py`.
- 8× oversampling (AVR U2X, STM32 OVER8) halves the timing resolution: the limits drop to about 1.3 % and 2.6 % (computed). Prefer 16× unless the baud rate needs 8×.
- A UART idles high. Cross TX to RX, name nets from the MCU's view (`MCU_TX`), and give the RX input a pull-up when its driver can be off or unplugged.
- Receive with DMA plus idle-line or receive-timeout detection; per-byte interrupts lose data at high baud rates while the CPU is busy.
- Use RTS/CTS flow control towards modems and radio modules that buffer data; XON/XOFF only for text.
- RS-232 swings ±5 V or more and is inverted: always a MAX3232-class transceiver, never a GPIO.
- RS-485 is a daisy-chained 120 Ω twisted pair, terminated at the two physical ends only, with short stubs (L ≤ 0.1 × tr × v × c).
- An idle terminated RS-485 bus sits near 0 V, inside the ±200 mV undefined band. Use failsafe receivers (THVD14xx, SN65HVD7x, ADM2587E) or one bias pair for the whole bus.
- On a 3.3 V bus with two 120 Ω terminators the bias pair must be about 340 Ω, which costs about 35 unit loads by TI's criterion (computed): use failsafe transceivers there.
- RS-485 is not isolated: run a ground reference conductor with the pair, keep every node inside −7 to +12 V common mode, and isolate between buildings or separately earthed machines.
- Keep the unit-load sum at 32 or less; 1/8-UL transceivers allow 256 nodes.
- Length × bit rate under 10^7 m·bit/s is safe; up to 10^8 works on good cable; about 1200 m is the ceiling at low rates (TI). Run `rs485_bus.py`.
- Enable the driver before the start bit and release it after the last stop bit has left the shift register (transmit complete). Prefer hardware direction control: STM32 DE output, ESP32 RS-485 half-duplex mode.
- Pull DE low with a resistor so a resetting MCU cannot jam the bus (TI recommends 1–10 kΩ on enable lines).
- Vendors label A and B differently. TI's A is the non-inverting line; the Modbus guide calls the line that is positive for a binary 1 "D1" and maps it to TIA-485 "B". If nothing decodes, swap the pair.
- Protect the bus pins with a TVS that stays off over −7 to +12 V (asymmetric SM712 type), with the series resistors and TVS rating the transceiver datasheet shows.
- Modbus RTU defaults to 19200 baud, 8 data bits, even parity, 1 stop bit, with at least 3.5 character times of silence between frames (`embedded-firmware/references/bus-tools.md` section 7).
- RS-422 drivers cannot release the line: use RS-485 transceivers for any bus with more than one driver.

## 1. UART frame and timing

### 1.1 Frame

The line idles high (mark). A character is a low start bit, 5 to 9 data bits sent LSB first, an optional parity bit and 1, 1.5 or 2 stop bits (high). The receiver resynchronises on every start edge, so clock error accumulates only over one character.

Character time (computed, 10 bits for 8N1, 11 bits for 8E1 or 8N2):

| Baud | Bit time | 8N1 character | 8E1 character | Characters/s (8N1) |
|---|---|---|---|---|
| 9600 | 104.2 µs | 1.042 ms | 1.146 ms | 960 |
| 19200 | 52.1 µs | 521 µs | 573 µs | 1920 |
| 115200 | 8.68 µs | 86.8 µs | 95.5 µs | 11 520 |
| 921600 | 1.085 µs | 10.9 µs | 11.9 µs | 92 160 |
| 1 000 000 | 1.0 µs | 10.0 µs | 11.0 µs | 100 000 |

### 1.2 Oversampling and receiver tolerance

Analog Devices' analysis (8N1, 16× oversampling): the receiver detects the start edge with up to one sample of uncertainty and must sample the first stop bit inside the reliable part of the bit. On a short, fast-edged link that is the middle 75 % of a bit; on a long or capacitive link with slow edges only the middle 50 %. The centre of the stop bit is 9.5 bits after the start edge (152 samples), which gives ±5/152 = 3.3 % (clean) and ±3/152 = 2.0 % (slow edges) of total mismatch between the two ends. ADI's example budgets ±1 % per side for a ceramic resonator (±0.5 % initial plus ±0.5 % drift) and treats a 100 ppm crystal as nearly zero.

The same method for other frames and 8× oversampling (computed; `uart_baud.py` uses it):

| Frame | Oversampling | Clean link | Slow edges |
|---|---|---|---|
| 8N1, 7E1 | 16× | 3.29 % | 1.97 % |
| 8E1, 9N1 | 16× | 2.98 % | 1.79 % |
| 8N1, 7E1 | 8× | 2.63 % | 1.32 % |
| 8E1, 9N1 | 8× | 2.38 % | 1.19 % |

Budget the clock tolerance of both oscillators on top of the divider errors. ST gives about ±1 % at room temperature and ±3 % over temperature for STM32 internal RC oscillators and asks for ±1.5 % on UARTs, from a trimmed HSI or a crystal (AN6363). An untrimmed RC oscillator at one end uses the whole budget by itself.

### 1.3 Baud-rate generators

| MCU | Formula | Register range | Source |
|---|---|---|---|
| AVR (ATmega328P) | BAUD = fOSC / (16 × (UBRR + 1)); U2X: fOSC / (8 × (UBRR + 1)) | UBRR 0–4095 | Microchip ATmega8A online datasheet 24.3.1 (same USART) |
| STM32 USART (BRR type) | OVER8 = 0: baud = fck / USARTDIV; OVER8 = 1: baud = 2 × fck / USARTDIV with BRR[3] = 0 and BRR[2:0] = USARTDIV[3:0] >> 1; fck = kernel clock / PRESC | USARTDIV 16–65535 | ST HAL `stm32g0xx_hal_uart.c` |
| ESP32 | baud = 16 × sclk / clk_div; integer part in UART_CLKDIV (20 bits), 4-bit fraction; ESP-IDF truncates | max 5 Mbaud | ESP-IDF `uart_ll.h`, `soc_caps.h` |
| ESP32-S3 | as ESP32 with an extra sclk divider 1–256 and a 12-bit integer part | max 5 Mbaud | ESP-IDF `uart_ll.h`, `uart_struct.h` |
| RP2040 (PL011) | divisor = clk_peri / (16 × baud) = IBRD + FBRD / 64 | IBRD 1–65535, FBRD 6 bits | pico-sdk `uart.c` |

Examples (computed with `uart_baud.py`):

| MCU and clock | Requested | Setting | Actual | Error |
|---|---|---|---|---|
| ATmega328P 16 MHz | 9600 | UBRR 103 | 9615.4 | +0.16 % |
| ATmega328P 16 MHz | 57600 | normal, UBRR 16 (what Arduino uses) | 58 823.5 | +2.12 % |
| ATmega328P 16 MHz | 57600 | U2X, UBRR 34 | 57 142.9 | −0.79 % |
| ATmega328P 16 MHz | 115200 | U2X, UBRR 16 | 117 647.1 | +2.12 % |
| ATmega328P 16 MHz | 250000 | UBRR 3 | 250 000 | 0 % |
| ATmega328P 8 MHz | 57600 | U2X, UBRR 16 | 58 823.5 | +2.12 % |
| STM32 64 MHz | 115200 | OVER16, BRR 0x022C | 115 107.9 | −0.08 % |
| STM32 64 MHz | 921600 | OVER16, BRR 0x0045 | 927 536.2 | +0.64 % |
| STM32 72 MHz | 115200 | OVER16, BRR 0x0271 | 115 200 | 0 % |
| ESP32 APB 80 MHz | 115200 | 694 + 7/16 | 115 201.2 | +0.001 % |
| ESP32 APB 80 MHz | 921600 | 86 + 12/16 | 922 190.2 | +0.06 % |
| RP2040 125 MHz | 115200 | IBRD 67, FBRD 52 | 115 207.4 | +0.006 % |
| RP2040 125 MHz | 921600 | IBRD 8, FBRD 31 | 920 810.3 | −0.09 % |

Pitfalls:

- STM32 OVER8: the ST HAL macro rounds 2 × fck / baud and then drops bit 0, so it can pick a divider one step below the nearest one; `uart_baud.py` reports when that happens.
- STM32 USARTs with a PRESC register (the STM32G0 HAL, for example): fck is the kernel clock divided by PRESC (1, 2, 4, 6, 8, 10, 12, 16, 32, 64, 128, 256). Older families have no PRESC.
- An AVR at 16 MHz cannot make 115200 well in either mode; 250000, 500000 and 1 000 000 baud are exact. A UART crystal (14.7456 or 18.432 MHz) makes the standard rates exact (computed).

### 1.4 Break, idle and receive timeouts

- Break: the line held low for at least a whole frame. The STM32 USART flags a break when it receives zeros for a full frame and sends one with two stop bits after it (ST USART training). ESP-IDF: `uart_write_bytes_with_break()` with the break length in bit times. pico-sdk: `uart_set_break(uart, true/false)`. LIN and DMX512 start every frame with a break.
- Idle line: STM32 sets IDLE after a full frame of ones. The receiver-timeout counter (RTO) starts at the end of the stop bit (ST training).
- ESP32: `uart_set_rx_timeout()` takes the threshold in symbol times (about 11 bits each); the maximum is 126 and 0 disables it. The hardware FIFO holds 128 bytes (ESP-IDF docs, `soc_caps.h`).
- RP2040: the PL011 receive-timeout interrupt fires when data waits in the FIFO and the line stays idle; pico-sdk enables it together with the RX interrupt (`uart_set_irq_enables(uart, true, false)`).
- AVR: no idle detection in hardware; restart a timer in the RX-complete interrupt.

STM32 HAL receive-to-idle with DMA (variable-length frames, one callback per frame):

```c
static uint8_t rx_buf[256];

void uart_rx_start(void)
{
    HAL_UARTEx_ReceiveToIdle_DMA(&huart2, rx_buf, sizeof rx_buf);
    __HAL_DMA_DISABLE_IT(huart2.hdmarx, DMA_IT_HT);      /* no half-transfer events */
}

void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t size)
{
    if (huart == &huart2) {
        frame_received(rx_buf, size);                     /* copy out quickly */
        HAL_UARTEx_ReceiveToIdle_DMA(&huart2, rx_buf, sizeof rx_buf);
        __HAL_DMA_DISABLE_IT(huart2.hdmarx, DMA_IT_HT);
    }
}
```

For Modbus RTU the idle flag (one character of silence) is shorter than the 3.5-character frame gap: use the receiver timeout (RTO) set to 3.5 characters, or check the gap with a timer.

### 1.5 Flow control

- RTS/CTS: the receiver drives RTS (active low) while it can accept data; the transmitter sends only while its CTS input is asserted. STM32: nRTS and nCTS, both active low (ST training). ESP-IDF: `UART_HW_FLOWCTRL_CTS_RTS` with `rx_flow_ctrl_thresh` setting the FIFO level that releases RTS. pico-sdk: `uart_set_hw_flow(uart, cts, rts)`.
- On ESP32 RS-485 mode the RTS pin becomes the driver enable, so hardware flow control must be off (ESP-IDF docs).
- XON/XOFF: the receiver sends DC3 (0x13) to pause and DC1 (0x11) to resume (common practice). It fails with binary data and adds the latency of a character each way.
- Use flow control when the peer buffers data (cellular and Wi-Fi modules, BLE bridges) or when your CPU can stall longer than the FIFO lasts: 128 bytes at 921600 baud last 1.4 ms (computed).

## 2. RS-232

### 2.1 Levels (TI SLLA037A)

| Item | Value |
|---|---|
| Driver output | +5 to +15 V for logic 0 (space), −5 to −15 V for logic 1 (mark); idle is mark |
| Connector maximum | ±25 V |
| Receiver input | 3–7 kΩ; above +3 V reads 0, below −3 V reads 1; ±3 V undefined |
| Slew rate | 30 V/µs maximum |
| Load capacitance | 2500 pF maximum including the receiver, about 15 m of cable |
| Data rate | 20 kbit/s in the standard; about 120 kbit/s in practice |

### 2.2 MAX3232 (TI datasheet)

3–5.5 V supply, two drivers and two receivers, 250 kbit/s, at least ±5 V into 3 kΩ, receiver inputs ±25 V with a 5 kΩ (3–7 kΩ) load to ground, 15 kV HBM on RIN, DOUT and GND.

| Supply | C1 | C2, C3, C4 |
|---|---|---|
| 3.3 V ±0.3 V | 0.1 µF | 0.1 µF |
| 5 V ±0.5 V | 0.047 µF | 0.33 µF |
| 3–5.5 V | 0.1 µF | 0.47 µF |

Add 0.1 µF bypass at VCC. Receiver thresholds at 3.3 V: rising 1.5–2.4 V, falling 0.6–1.2 V, so ROUT is a clean logic level even for a TTL-level input.

16-pin pinout: 1 C1+, 2 V+, 3 C1−, 4 C2+, 5 C2−, 6 V−, 7 DOUT2, 8 RIN2, 9 ROUT2, 10 DIN2, 11 DIN1, 12 ROUT1, 13 RIN1, 14 DOUT1, 15 GND, 16 VCC.

### 2.3 DE-9 pinout (TI SLLA037A, DTE side)

| Pin | Signal | Direction at the DTE |
|---|---|---|
| 1 | DCD | in |
| 2 | RD (RXD) | in |
| 3 | TD (TXD) | out |
| 4 | DTR | out |
| 5 | Signal ground | — |
| 6 | DSR | in |
| 7 | RTS | out |
| 8 | CTS | in |
| 9 | RI | in |

A PC port is DTE (male connector); a modem is DCE with the directions reversed. A null-modem cable crosses 2–3, 7–8 and 4–6 (common practice); SLLA037A also shows RTS looped to CTS at each end.

Wiring for an MCU that acts as DTE: MCU TX → DIN1 (11); DOUT1 (14) → DE-9 pin 3; DE-9 pin 2 → RIN1 (13); ROUT1 (12) → MCU RX; DE-9 pin 5 → GND. Add DIN2/ROUT2 for RTS/CTS when the peer uses flow control.

## 3. RS-422 and RS-485

### 3.1 The standards side by side (TI SLLA070D)

| Parameter | RS-422 | RS-485 |
|---|---|---|
| Drivers / receivers | 1 driver, 10 receivers | 32 unit loads (drivers and receivers) |
| Driver output | 2–10 V differential into 100 Ω | 1.5–5 V differential into 54 Ω |
| Common-mode range | ±7 V | −7 to +12 V |
| Receiver input resistance | 4 kΩ | 12 kΩ (1 unit load) |
| Receiver sensitivity | ±200 mV | ±200 mV |
| Short-circuit current | 150 mA | 250 mA |
| Length | 1200 m | 1200 m |

RS-422 drivers cannot release the line, so RS-422 is point-to-multipoint with one talker; RS-485 transceivers work in RS-422 systems, not the reverse (ADI). Half duplex uses one pair and a driver enable; full duplex uses two pairs (Y/Z out, A/B in) and suits a single master polling many slaves.

### 3.2 Unit loads

One unit load draws at most 1 mA at +12 V and 0.8 mA at −7 V on its bus pins (ADI); it behaves like about 12 kΩ. A standard driver handles 32 UL (375 Ω). nMAX = 32 UL / Σ(UL of each node) (ADI). Datasheets quote fractions: SN65HVD72/75 3/20 UL (213 nodes), THVD14xx and ISO308x 1/8 UL (256 nodes), MAX13487E 1/4 UL (128 nodes); the MAX3485 and SP3485 datasheets give 12 kΩ, that is 1 UL (32 nodes).

### 3.3 Receiver thresholds and failsafe

A standard receiver switches somewhere between −200 mV and +200 mV, so an idle (undriven, terminated) bus at 0 V gives random output and false start bits. Failsafe receivers move both thresholds below zero:

| Part | Rising threshold | Falling threshold | Failsafe cases |
|---|---|---|---|
| THVD1450 | −100 to −20 mV | −200 to −130 mV | open, short, idle |
| SN65HVD72/75/78 | −70 to −20 mV | −200 to −150 mV | open, short, idle |
| ADM2587E | ≥ −30 mV gives high | ≤ −200 mV gives low | open, short |
| MAX3485, SP3485 | ±200 mV | ±200 mV | open and shorted inputs (SP3485 truth table); not an idle terminated bus |

With an idle-failsafe receiver on every node no bias resistors are needed. Mixed buses (an old MAX485 somewhere) still need bias.

## 4. Topology, termination, bias and stubs

### 4.1 Topology and termination

- Daisy-chain the trunk; no stars (common practice). Long branches need repeaters.
- Terminate each end of the trunk with a resistor equal to the cable impedance, normally 120 Ω (SLLA272D). Not on the nodes in between.
- Split termination for noisy sites: two Z0/2 resistors (1 %) with a capacitor from the midpoint to ground (SLLA272D). Unequal halves turn common-mode noise into differential noise.
- SLLA070D allows no termination below 200 kbit/s or when the signal's rise time at the far end exceeds four times the one-way cable delay; the idle bus then floats near the bias level instead of 0 V.
- Modbus allows 150 Ω (0.5 W) or 120 Ω (0.25 W) in series with 1 nF, and prefers the RC version when the line is polarised (Modbus serial line guide 1.02): the capacitor keeps the DC bias current out of the terminators (computed).

### 4.2 Failsafe bias calculation

Network: RB from A to the supply and RB from B to ground at one node, the two terminators in parallel (Z0/2) across A–B, and the receivers' input resistance (12 kΩ per UL on each line). Solving the two-node network (computed):

V_AB = VS / (1 + 2 × RB / (Z0/2) + RB × UL / 12 kΩ)

RB(max) = (VS(min) / V_AB − 1) / (4 / Z0 + UL / 12 kΩ)

Choose V_AB = 200 mV threshold + measured noise; SLLA272D uses 250 mV. Worked values (computed with `rs485_bus.py`; bias current at the nominal supply, ignoring receiver input current):

| Supply (min) | Load on the bus | RB(max) | Standard value | Bias current | Bias unit loads (12 kΩ / RB) |
|---|---|---|---|---|---|
| 5 V −5 % (4.75 V) | no receivers | 540 Ω | 536 Ω | 4.4 mA | 22.4 |
| 4.75 V | 32 UL of receivers | 500 Ω | 499 Ω | 4.8 mA | 24.0 |
| 3.3 V −5 % (3.135 V) | 1.25 UL | 345 Ω | 340 Ω | 4.5 mA | 35.3 |

SLLA272D prints 528 Ω for the 4.75 V case and fits 523 Ω. TI's article SLYT324 (Kugelstadt) keeps RB in parallel with the receivers' input resistance at or above 375 Ω (eq. 2), that is bias UL + node UL ≤ 32; its 5 V example (549 Ω bias, 133 Ω terminator at the biased end so that RT2 ∥ 2 RB = Z0) leaves room for 10 standard nodes or 80 eighth-UL nodes. The Modbus guide asks for 450–650 Ω to 5 V and says polarisation reduces the device count by 4: TI's criterion is stricter. Either way, at 3.3 V a bias pair is a poor fit: use failsafe transceivers.

Fit the bias pair at one node (often the master). Two bias pairs halve RB and double the loading.

### 4.3 Stubs and node spacing

- Maximum stub: L ≤ 0.1 × tr × v × c, tr = driver 10–90 % rise time (SLLA272D; THVD14xx). With v = 0.78 (computed): 100 ns gives 2.3 m, 250 ns gives 5.8 m, 500 ns gives 11.7 m. A 50 Mbit/s part with a few-ns edge allows only centimetres: choose slew-limited parts (MAX3483, MAX13487E, SN65HVD72: 250–500 kbit/s) for buses with real stubs.
- Modbus: a derivation (stub) is never longer than 20 m; with a multi-port tap of n branches each is at most 40/n m.
- Node spacing (SLLA272D): keep the loaded impedance above 0.4 × Z0, which needs d > C_L / (5.25 × C′), with C_L the lumped capacitance of one node (transceiver about 7 pF at 5 V or 16 pF at 3 V, 0.5–0.8 pF/cm of trace, plus connector and TVS) and C′ about 40 pF/m for low-capacitance cable. Example (computed): C_L = 16 + 5 + 30 pF (a 30 pF TVS) = 51 pF gives d > 0.24 m.

## 5. Cable, ground and shield

- Cable: twisted pair, 120 Ω, 22–24 AWG (SLLA272D; its example Belden 3109A: 22 AWG, 11 pF/ft, 78 % velocity). Modbus: 1000 m at 9600 baud needs AWG 26 or thicker; Category 5 cable is limited to 600 m; a 4-wire cable used as 2-wire halves the length.
- Ground reference: the receivers need every node's ground within the common-mode range. SLLA070D notes that systems drawn without a ground wire still need a solid ground connection; the standard suggests some resistance between logic ground and chassis to limit loop current. SLLA272D warns against earth as the return and against tying remote grounds directly. Run a signal-common conductor (Modbus "Common") with the pair; a 100 Ω resistor in series at each node limits loop current (common practice).
- Isolation: for ground differences up to kilovolts, isolate signal and supply (SLLA272D); one non-isolated node may provide the reference.
- Shield: tie it to chassis at one end, or at both ends when the earths are bonded, and never use it as the signal common (common practice).

## 6. Data rate and length

SLLA272D plots length against rate for conventional RS-485 cable at 10 % jitter: at high rates the driver's rise time limits; in the middle, cable loss limits and length falls with rate; at low rates the loop resistance of 22 AWG equals the termination near 1200 m (−6 dB). Its rule of thumb, length (m) × rate (bit/s) < 10^7, is conservative; TI SLLA070D gives 10^8. The guide's own end points, 4000 ft at 100 kbit/s and 40 ft at 10 Mbit/s, both sit near 1.2 × 10^8.

| Length | Rate at 10^7 (safe) | Rate at 10^8 (good cable) |
|---|---|---|
| 10 m | 1 Mbit/s | 10 Mbit/s |
| 50 m | 200 kbit/s | 2 Mbit/s |
| 100 m | 100 kbit/s | 1 Mbit/s |
| 300 m | 33 kbit/s | 333 kbit/s |
| 600 m | 16.7 kbit/s | 167 kbit/s |
| 1200 m | 8.3 kbit/s | 83 kbit/s |

(Computed.) Above 1200 m or 32 UL use a repeater; `rs485_bus.py` warns there.

## 7. Direction control

### 7.1 What the timing must achieve

Enable the driver (DE high) before the start bit; release it after the last stop bit has left the shift register: the STM32 TC flag, the AVR TXC flag, not "buffer empty". Releasing early truncates the CRC; releasing late collides with the first byte of the reply (`embedded-firmware/references/bus-tools.md` section 7.2). Modbus slaves may answer within a few character times, so the master must turn around quickly.

Transceiver switching times (datasheets):

| Part | Driver enable, receiver on | Driver enable from shutdown | Driver disable |
|---|---|---|---|
| THVD1450 | 20–50 ns | 2.5–10 µs | 15–25 ns |
| SN65HVD72 (250 kbit/s) | 0.5–1 µs | 3–9 µs | 0.1–0.4 µs |
| SN65HVD75 (20 Mbit/s) | 10–20 ns | 3–7 µs | 12–50 ns |
| MAX3485 | 45 / 90 ns | 650 / 900 ns | 40 / 80 ns |

A transceiver is in shutdown when DE is low and /RE is high. With DE and /RE tied together it never enters shutdown and the fast enable time applies; with separate pins and /RE parked high for power saving, the first character after wake needs microseconds of lead time.

When /RE is high the receiver output RO is high-impedance: the MCU's RX pin floats while the node transmits. Fit a 10 kΩ pull-up on RX (common practice), or tie /RE low and filter the echo in firmware.

### 7.2 Hardware driver enable

- STM32 USART: the DE output shares the pin with nRTS (ST training). `HAL_RS485Ex_Init(&huart, UART_DE_POLARITY_HIGH, assertion, deassertion)` takes 5-bit assertion and deassertion times (0–31, HAL), counted in sample-time units: 1/16 of a bit with 16× oversampling, 1/8 with 8× (ST HAL `stm32g0xx_hal_uart_ex.c`).
- ESP32: `uart_set_mode(port, UART_MODE_RS485_HALF_DUPLEX)` drives RTS high while data leaves the FIFO and releases it after the last bit; hardware flow control must be disabled. ESP-IDF shows three circuits: RTS to DE with /RE low (collision detection, echo suppressed), RTS to DE and /RE (manual switching), and an auto-switching isolated circuit. `uart_get_collision_flag()` reports collisions in `UART_MODE_RS485_APP_CTRL`.
- RP2040: the PL011 has no driver-enable output; pico-sdk connects only TX, RX, RTS and CTS. Drive DE from a GPIO and release it after `uart_tx_wait_blocking()`, which polls the BUSY flag (busy until the last bit is out), or generate the frame and DE together in PIO.
- AVR: no DE output. Arduino `Serial.flush()` waits for TXC (the frame has left the shift register), so DE can drop right after it.

### 7.3 Code examples

ESP-IDF, RS-485 half duplex with automatic DE on RTS:

```c
#include "driver/uart.h"

#define RS485_UART  UART_NUM_1
#define PIN_TX      4
#define PIN_RX      5
#define PIN_DE      18          /* RTS drives DE and /RE */

void rs485_init(void)
{
    const uart_config_t cfg = {
        .baud_rate = 19200,
        .data_bits = UART_DATA_8_BITS,
        .parity    = UART_PARITY_EVEN,            /* Modbus RTU default 8E1 */
        .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE,    /* required in RS-485 mode */
        .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_driver_install(RS485_UART, 512, 0, 0, NULL, 0));
    ESP_ERROR_CHECK(uart_param_config(RS485_UART, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(RS485_UART, PIN_TX, PIN_RX, PIN_DE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_set_mode(RS485_UART, UART_MODE_RS485_HALF_DUPLEX));
    ESP_ERROR_CHECK(uart_set_rx_timeout(RS485_UART, 4));   /* ~3.5 characters */
}
```

STM32 HAL with the DE pin (configured as the USART's RTS/DE alternate function):

```c
void rs485_init(void)
{
    huart2.Instance = USART2;
    huart2.Init.BaudRate = 19200;
    huart2.Init.WordLength = UART_WORDLENGTH_9B;     /* 8 data bits + parity */
    huart2.Init.Parity = UART_PARITY_EVEN;
    huart2.Init.StopBits = UART_STOPBITS_1;
    huart2.Init.Mode = UART_MODE_TX_RX;
    huart2.Init.OverSampling = UART_OVERSAMPLING_16;
    /* assertion and deassertion times 0-31 each, in sample-time units (check the RM) */
    if (HAL_RS485Ex_Init(&huart2, UART_DE_POLARITY_HIGH, 8, 8) != HAL_OK) {
        Error_Handler();
    }
}
```

Arduino (AVR) and RP2040, GPIO-driven DE:

```c
const int PIN_DE = 2;                 /* DE and /RE tied, 10 k pull-down */

void rs485_send(const uint8_t *buf, size_t len)
{
    digitalWrite(PIN_DE, HIGH);
    delayMicroseconds(2);             /* covers the slowest enable time in use */
    Serial.write(buf, len);
    Serial.flush();                   /* AVR: waits for TXC, the last stop bit is out */
    digitalWrite(PIN_DE, LOW);
}

/* pico-sdk */
void rs485_send_pico(uart_inst_t *u, const uint8_t *buf, size_t len)
{
    gpio_put(PIN_DE, 1);
    uart_write_blocking(u, buf, len);
    uart_tx_wait_blocking(u);         /* BUSY clear: shift register empty */
    gpio_put(PIN_DE, 0);
}
```

Note the parity setting on STM32: with parity enabled the word length includes the parity bit, so 8E1 needs the 9-bit word length (common practice; check the HAL comment for your family).

### 7.4 Auto-direction transceivers

MAX13487E/MAX13488E (5 V, 1/4 UL, 500 kbit/s and 16 Mbit/s): a low on DI drives the bus low; on a rising DI the driver drives high only until the differential voltage passes 0.6–1 V and then releases, so the bias resistors hold the high level. A pull-up on A and pull-down on B are required, sized to keep the idle bus above 200 mV (datasheet). Every high bit therefore depends on the bias and the cable capacitance: keep the baud rate modest on long cables, or use DE control. Cheap "automatic" RS-485 modules use the same principle with discrete parts (`peripherals/references/communication-modules.md` section 10).

## 8. Isolation

| Part | Isolation | Rate | Supplies | Bus side | Notes |
|---|---|---|---|---|---|
| ADM2587E | 2500 V rms 1 min (UL 1577), VIORM 524 V peak | 500 kbit/s (ADM2582E: 16 Mbit/s) | 3.0–5.5 V, integrated isoPower DC-DC | 96 kΩ input (256 nodes), failsafe open and short, ±15 kV HBM | 98 mA at 5 V or 125 mA at 3.3 V at full rate into 54 Ω; SOIC-20W; 7.5 mm creepage and clearance |
| ISO3082 / ISO3088 | 2500 V rms (UL 1577), VIORM 560 V peak | 200 kbit/s / 20 Mbit/s | VCC1 3.15–5.5 V, VCC2 4.5–5.5 V | 1/8 UL, failsafe open, short, idle; ±12 kV HBM to GND2 | Needs an isolated 5 V supply (TI suggests an SN6501 transformer driver); SOIC-16W |

ADM2587E layout (datasheet): decouple VCC with 0.1 µF plus 0.01 µF and 0.1 µF plus 10 µF; VISOOUT with 10 µF plus 0.1 µF; VISOIN with 0.1 µF plus 0.01 µF, the smaller capacitor nearest the pin; connect VISOOUT to VISOIN with a trace through a ferrite, never a plane; ferrites of about 2 kΩ at 100 MHz–1 GHz on VISOOUT and GND2 for the 180 MHz converter; stitching capacitance between GND1 and GND2 (embedded in a 4-layer board or a high-voltage capacitor on 2 layers). Expect radiated-emission work: ADI publishes AN-0971 and AN-1349 for it.

Keep the isolation barrier free of copper on every layer under the part and keep the bus-side TVS, terminator and connector on the isolated ground (`pcb-design/references/protection-and-mains-safety.md` section 7).

## 9. Surge and ESD protection

- Integrated ESD differs widely: THVD1450 ±18 kV IEC 61000-4-2 contact, ±30 kV HBM, ±4 kV EFT; SN65HVD72 ±12 kV IEC contact; MAX13487E ±15 kV HBM; SP3485 only ±2 kV HBM. Field wiring needs the IEC rating or an external TVS.
- TVS: the bus legitimately swings from −7 to +12 V, so a symmetric 5 V or 6.8 V TVS conducts during normal common-mode excursions. SM712 is asymmetric for this range: 12 V working, 13.3 V breakdown, 26 V clamping, 17 A peak pulse current, 400 W, SOT-23, two lines (MDD version, LCSC page).
- TI's surge suggestion for THVD14xx (1 kV): a 10 Ω pulse-proof resistor and a bidirectional 400 W TVS on each bus line. Put the TVS at the connector and the resistor between it and the transceiver, so the TVS takes the energy and the transceiver's own clamps see only the remainder (common practice).
- Outdoor lines and lines between buildings: GDT plus PTC or resistor plus TVS stages, and isolation (`pcb-design/references/protection-and-mains-safety.md` section 3).
- Check the TVS capacitance against the node-spacing budget (section 4.3).

## 10. Connectors

Modbus serial line guide 1.02 (2-wire):

| Signal | RJ45 pin | DE-9 pin | Required |
|---|---|---|---|
| D1 (B/B', positive for binary 1) | 4 | 5 | yes |
| D0 (A/A') | 5 | 9 | yes |
| Common | 8 | 1 | yes |
| VP (5–24 V DC) | 7 | 2 | recommended |
| PMC (port mode control) | 3 | 3 | optional |

4-wire adds RXD0 (RJ45 1 / DE-9 8), RXD1 (2 / 4), TXD1 (4 / 5) and TXD0 (5 / 9). Screw terminals have no standard order: print the names on the board. Label terminals D+/D− or D1/D0 and state in the manual which one is the non-inverting output; "A/B" alone means opposite things to different vendors.

## 11. Modbus RTU essentials

Timing tables, sniffing and Python clients are in `embedded-firmware/references/bus-tools.md` section 7. The essentials (Modbus serial line guide 1.02; Application Protocol V1.1b3):

- Addresses: 1–247 for slaves, 0 broadcast (no reply), 248–255 reserved.
- Frame: address, function code, data, CRC-16 (low byte first). The PDU is at most 253 bytes, the RTU frame 256 bytes.
- Character: 11 bits; even parity is the required default; no parity needs 2 stop bits. Required rates 9600 and 19200, default 19200.
- Gaps: at least 3.5 character times between frames; a gap of more than 1.5 characters inside a frame invalidates it; above 19200 baud use fixed 1.75 ms and 750 µs.
- Data model: coils (bit, read-write), discrete inputs (bit, read-only), input registers (16-bit, read-only), holding registers (16-bit, read-write). Element n is addressed as n − 1 in the PDU: "register 1" is address 0, and manuals mix the two conventions.
- Exception reply: function code + 0x80 with an exception code: 01 illegal function, 02 illegal data address, 03 illegal data value, 04 server device failure, 06 server busy.

| Code | Function | Maximum per request |
|---|---|---|
| 0x01 | Read Coils | 2000 |
| 0x02 | Read Discrete Inputs | 2000 |
| 0x03 | Read Holding Registers | 125 |
| 0x04 | Read Input Registers | 125 |
| 0x05 | Write Single Coil (0xFF00 on, 0x0000 off) | 1 |
| 0x06 | Write Single Register | 1 |
| 0x0F | Write Multiple Coils | 1968 |
| 0x10 | Write Multiple Registers | 123 |
| 0x17 | Read/Write Multiple Registers | read 125, write 121 |
| 0x2B / 0x0E | Read Device Identification | — |

CRC-16 (initial 0xFFFF, reflected polynomial 0xA001):

```c
uint16_t modbus_crc16(const uint8_t *p, size_t n)
{
    uint16_t crc = 0xFFFF;
    while (n--) {
        crc ^= *p++;
        for (int i = 0; i < 8; i++)
            crc = (crc & 1) ? (crc >> 1) ^ 0xA001 : crc >> 1;
    }
    return crc;                 /* send crc & 0xFF first, then crc >> 8 */
}
/* 01 03 00 00 00 02 -> CRC 0x0BC4, sent as C4 0B (computed) */
```

## 12. DMX512 in brief

DMX512-A is ANSI E1.11; the current edition is E1.11-2024 (ESTA). It runs on RS-485 hardware, one transmitter to many receivers, and each packet starts with a break followed by a start code and up to 512 slots. The bit rate (250 kbit/s, 8N2) and the break and mark-after-break timing come from the standard (unverified: ANSI E1.11 is not openly readable). Use the same transceivers, termination and failsafe rules as for any RS-485 bus; generate the break with the UART break function (section 1.4).

## 13. Wiring tables (MCU UART + half-duplex transceiver)

Transceivers with the 75176-style pinout (MAX3485, SP3485, THVD1450, SN65HVD72/75): 1 RO, 2 /RE, 3 DE, 4 DI, 5 GND, 6 A, 7 B, 8 VCC.

ESP32 (ESP-IDF or Arduino-ESP32; any GPIO through the matrix, the pins below are ESP-IDF's example):

| ESP32 | Transceiver (3.3 V: SP3485, THVD1450, SN65HVD72) |
|---|---|
| GPIO4 (UART1 TX) | DI (4) |
| GPIO5 (UART1 RX), 10 kΩ pull-up to 3.3 V | RO (1) |
| GPIO18 (UART1 RTS, RS-485 mode) | DE (3) and /RE (2), 10 kΩ pull-down |
| 3.3 V, GND | VCC (8) with 100 nF, GND (5) |

STM32 (HAL):

| STM32 | Transceiver |
|---|---|
| USARTx_TX (USART1: PA9 on many parts, see `microcontrollers/references/stm32.md`) | DI (4) |
| USARTx_RX (USART1: PA10), 10 kΩ pull-up | RO (1) |
| USARTx_RTS/DE pin (alternate function from the datasheet table) | DE (3) and /RE (2), 10 kΩ pull-down |
| 3.3 V, GND | VCC (8), GND (5) |

AVR (Arduino Uno, 5 V):

| ATmega328P | Transceiver (5 V: THVD1450 at 5 V, MAX485-class) |
|---|---|
| PD1 TXD (D1) | DI (4) |
| PD0 RXD (D0), 10 kΩ pull-up | RO (1) |
| PD2 (D2), any GPIO | DE (3) and /RE (2), 10 kΩ pull-down |
| 5 V, GND | VCC (8), GND (5) |

D0/D1 also carry the USB bridge on an Uno: disconnect the transceiver while uploading, or use a second UART on another MCU.

RP2040 (pico-sdk):

| RP2040 | Transceiver (3.3 V) |
|---|---|
| GPIO0 (UART0 TX) | DI (4) |
| GPIO1 (UART0 RX), 10 kΩ pull-up | RO (1) |
| GPIO2, any GPIO | DE (3) and /RE (2), 10 kΩ pull-down |
| 3.3 V, GND | VCC (8), GND (5) |

Bus side for all: A (6) and B (7) through the TVS to the connector; 120 Ω across A–B only on end nodes (a jumper or switch); bias resistors only on one node, and only if some receiver lacks idle failsafe; Common to the connector's common pin.

## 14. PCB layout

- Place the transceiver within a few centimetres of the connector; put the TVS at the connector pins with the shortest path to the ground it returns to (`pcb-design/references/protection-and-mains-safety.md` section 3).
- Order from the connector: TVS, series resistors (if used), termination and bias footprints, transceiver.
- Route A and B as a pair, side by side and equal in length; keep them away from switching regulators and clock lines (common practice).
- Decouple VCC with 100–220 nF at the pin and use at least two vias for the ground of decoupling and protection parts (THVD14xx datasheet).
- Put the termination resistor and bias resistors on footprints with jumpers so end nodes and the bias node can be set in the field (common practice).
- Isolated transceivers: keep the barrier clear on all layers, respect the datasheet creepage (7.5 mm for ADM2587E), and keep bus-side parts on the isolated ground.
- Give terminal blocks for field wiring a labelled common terminal, not only A and B.

## 15. Parts

| Part | Type | Supply | Rate | UL | Failsafe | Bus ESD | LCSC |
|---|---|---|---|---|---|---|---|
| SP3485EN-L/TR (MaxLinear) | half duplex | 3.3 V ±5 % | 10 Mbit/s | 1 (12 kΩ) | open | ±2 kV HBM | C8963 |
| MAX3485 (ADI/Maxim) | half duplex | 3.0–3.6 V | 10 Mbit/s | 1 (12 kΩ) | open | not stated | check stock |
| THVD1450 (TI) | half duplex | 3–5.5 V | 50 Mbit/s | 1/8 | open, short, idle | ±18 kV IEC contact | check stock |
| SN65HVD72 (TI) | half duplex, slew limited | 3–3.6 V | 250 kbit/s | 3/20 | open, short, idle | ±12 kV IEC contact | check stock |
| MAX13487E (ADI/Maxim) | half duplex, auto direction | 4.75–5.25 V | 500 kbit/s | 1/4 | none (needs bias) | ±15 kV HBM | check stock |
| ADM2587E (ADI) | isolated, isoPower | 3.0–5.5 V | 500 kbit/s | 96 kΩ input | open, short | ±15 kV HBM | check stock |
| ISO3082 (TI) | isolated, needs 5 V iso supply | 3.15–5.5 / 4.5–5.5 V | 200 kbit/s | 1/8 | open, short, idle | ±12 kV HBM | check stock |
| MAX3232 (TI) | RS-232, 2 + 2 channels | 3–5.5 V | 250 kbit/s | — | — | 15 kV HBM | check stock |
| SM712 (MDD) | asymmetric TVS −7/+12 V, 2 lines | — | — | — | — | 400 W | C502564 |

"check stock" without a number: no LCSC page was checked for that part; search LCSC by the full manufacturer part number and confirm the package.

## 16. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Garbage at one baud rate, fine at a lower one | Divider error plus clock tolerance beyond the receiver limit | `uart_baud.py` with both ends; change crystal, PRESC or baud |
| Works at room temperature, fails hot or cold | Internal RC oscillator drift | Crystal, or HSI trimming against a reference |
| Random bytes while the RS-485 bus is idle | No failsafe: idle bus at 0 V | Failsafe transceivers or one bias pair; check the idle V_AB with a meter |
| Last byte or CRC corrupted at the slave | DE released at "TX empty", before the stop bit left | Release on TC/TXC; use hardware DE |
| First byte of the reply missing | Master releases DE late or enables its receiver late | Hardware DE; shorten the deassertion time |
| Every node echoes its own frame | /RE tied low (intended) and echo not discarded | Discard echoed bytes, or drive /RE with DE |
| Spurious characters while transmitting | RO high-impedance with /RE high, MCU RX floating | Pull-up on RX |
| Nothing decodes at all | A and B swapped (vendor naming), parity mismatch (8N1 vs 8E1) | Swap the pair; set parity explicitly |
| Errors only with many nodes or long cable | Unit loads above 32 with bias, rate × length too high, stubs too long | `rs485_bus.py`; slew-limited parts; repeater |
| Works on the bench, fails on site | Ground offset beyond −7/+12 V, no common conductor | Common conductor or isolation |
| Transceiver dies after a thunderstorm or welding nearby | No surge protection, earth differences | TVS + series resistors, isolation, GDT on outdoor runs |
| RS-232 port reads only framing errors | TTL UART wired to an RS-232 port (inverted, ±V) | MAX3232; never connect directly |

## Corrections to common advice

- "Add 10 kΩ pull-up and pull-down resistors to A and B for failsafe." With two 120 Ω terminators that gives V_AB = 5 V / (1 + 2 × 10 kΩ / 60 Ω) = 15 mV (computed), far below the 200 mV threshold. A biased, terminated bus needs about 500 Ω at 5 V (SLLA272D), or failsafe receivers.
- "The same bias resistors work at 3.3 V." At 3.3 V the bias pair must be about 340 Ω for 250 mV, which by TI's 375 Ω criterion (SLYT324) uses more than the 32-unit-load budget on its own (computed). Use idle-failsafe transceivers on 3.3 V buses.
- "A is plus, B is minus." TI's transceivers drive A high for a logic 1, while the Modbus guide maps the positive line for a binary 1 to TIA-485 B (D1). Name the lines by function and swap the pair if nothing decodes.
- "An Uno at 57600 baud is only −0.8 % off." Arduino's HardwareSerial switches to normal speed at 57600 on 16 MHz for bootloader compatibility: UBRR 16, +2.1 % (HardwareSerial.cpp, computed). Against an accurate peer that is fine on a short clean link and marginal on a long one.
- "RS-485 reaches 1200 m." Only at low rates: length × rate under 10^7 (SLLA272D) or 10^8 (SLLA070D). 115200 baud is safe to about 87 m and works to about 870 m on good cable (computed).
- "Terminate every node so the bus is always terminated." Exactly two terminators at the trunk ends (SLLA272D); each extra one loads the driver and shrinks the signal.
- "RS-485 is differential, so no ground wire is needed." The receivers work only within −7 to +12 V of common mode; carry a common conductor or isolate (SLLA070D, SLLA272D).
- "Toggle DE in software after `uart_wait_tx_done()`." ESP-IDF documents that call as waiting for the TX FIFO to empty; the RS-485 half-duplex mode is the one documented to release RTS after the last bit (ESP-IDF UART docs). On STM32 wait for TC, not TXE.
- "Any TVS on the data lines will do." A symmetric low-voltage TVS conducts on legitimate −7/+12 V common-mode swings; use an asymmetric −7/+12 V device (SM712) or one rated for the full range, with the series resistors from the transceiver datasheet.
- "Slew rate does not matter below 1 Mbit/s." The stub limit scales with rise time (SLLA272D): a 50 Mbit/s part on a 9600 baud bus allows centimetre stubs and radiates more; slew-limited parts suit slow buses.

## Sources

- https://www.analog.com/en/resources/technical-articles/determining-clock-accuracy-requirements-for-uart-communications.html
- https://www.st.com.cn/resource/en/application_note/an6363-introduction-to-clock-requirements-and-calibration-for-stm32-mcus-stmicroelectronics.pdf
- https://onlinedocs.microchip.com/oxy/GUID-80B1922D-872B-40C8-A8A5-0CBE009FD908-en-US-3/GUID-39FC7EB8-6D8E-4659-B343-EEBF4133B2EE.html
- https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/cores/arduino/HardwareSerial.cpp
- https://raw.githubusercontent.com/STMicroelectronics/stm32g0xx-hal-driver/master/Inc/stm32g0xx_hal_uart.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32g0xx-hal-driver/master/Src/stm32g0xx_hal_uart.c
- https://raw.githubusercontent.com/STMicroelectronics/stm32g0xx-hal-driver/master/Inc/stm32g0xx_hal_uart_ex.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32g0xx-hal-driver/master/Src/stm32g0xx_hal_uart_ex.c
- https://www.st.com/resource/en/product_training/stm32l4_peripheral_usart.pdf
- https://www.st.com/resource/en/product_training/STM32F7_Peripheral_USART.pdf
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/hal/esp32/include/hal/uart_ll.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/hal/esp32s3/include/hal/uart_ll.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32/register/soc/uart_reg.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32s3/register/soc/uart_reg.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32s3/register/soc/uart_struct.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32/include/soc/soc_caps.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32s3/include/soc/soc_caps.h
- https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/uart.html
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/rp2_common/hardware_uart/uart.c
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/rp2_common/hardware_uart/include/hardware/uart.h
- https://www.ti.com/lit/an/slla037a/slla037a.pdf
- https://www.ti.com/lit/ds/symlink/max3232.pdf
- https://www.ti.com/lit/an/slla070d/slla070d.pdf
- https://www.ti.com/lit/an/slla272d/slla272d.pdf
- https://www.ti.com/lit/pdf/slyt324
- https://www.analog.com/en/resources/technical-articles/rs485-eiatia485-differential-data-transmission-system-basics.html
- https://www.analog.com/en/resources/technical-articles/calculating-the-maximum-number-of-nodes-on-an-rs485-bus.html
- https://www.ti.com/lit/ds/symlink/thvd1450.pdf
- https://www.ti.com/lit/ds/symlink/sn65hvd72.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX3483-MAX3491.pdf
- https://www.maxlinear.com/ds/sp3485.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX13487E-MAX13488E.pdf
- https://www.analog.com/en/products/adm2587e.html
- https://www.analog.com/media/en/technical-documentation/data-sheets/adm2582e-2587e.pdf
- https://www.ti.com/lit/ds/symlink/iso3082.pdf
- https://www.lcsc.com/product-detail/C502564.html
- https://www.lcsc.com/product-detail/C8963.html
- https://www.modbus.org/file/secure/modbusoverserial.pdf
- https://www.modbus.org/file/secure/modbusprotocolspecification.pdf
- https://tsp.esta.org/tsp/documents/published_docs.php
