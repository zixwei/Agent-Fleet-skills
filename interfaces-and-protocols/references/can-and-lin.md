# CAN, CAN FD and LIN

Use this file when you add a CAN, CAN FD or LIN node to a board: choosing the controller and transceiver, termination and protection, bit timing and oscillator tolerance, CAN FD data-phase settings, error handling, frame formats and filters, and the LIN physical layer and frame. Elsewhere: the one-page bus overview and logic levels in `electronics-fundamentals/references/digital-interfaces.md`; bench debugging, SocketCAN, can-utils, error frames and bus-load arithmetic in `embedded-firmware/references/bus-tools.md` section 6 (do not repeat them here); the command-line CAN tool `embedded-firmware/scripts/can_tool.py`; CAN modules (MCP2515 boards, SN65HVD230 boards) in `peripherals/references/communication-modules.md` section 11; surge and TVS basics in `pcb-design/references/protection-and-mains-safety.md`; differential routing in `pcb-design/references/stackups-and-routing.md`; UART-based buses in `interfaces-and-protocols/references/uart-rs232-rs485.md`. Calculator: `interfaces-and-protocols/scripts/can_bittiming.py` (valid bit-timing sets, the best one with register values, oscillator tolerance, propagation check).

## Quick rules

- A CAN node is a controller plus a transceiver. ESP32 (TWAI), STM32 (bxCAN, FDCAN) need only the transceiver; AVR and RP2040 need an SPI controller (MCP2515 for classical CAN, MCP2518FD for CAN FD).
- On a 3.3 V MCU use a 3.3 V transceiver (SN65HVD230, classical CAN only) or a 5 V transceiver with a VIO pin tied to the MCU rail (TJA1051T/3, TJA1441A, TCAN1042V).
- Terminate the two ends of the trunk with 120 Ω each; an unpowered bus measures about 60 Ω between CANH and CANL.
- Daisy-chain; keep stubs under 0.3 m at 1 Mbit/s (TI SLLA270); lower rates allow longer buses: 40 m at 1 Mbit/s, 100 m at 500 kbit/s, 500 m at 100 kbit/s.
- Every node uses the same bit rate and sample point. Default sample points: 87.5 % up to 500 kbit/s, 80 % to 800 kbit/s, 75 % above (CiA table in Linux); follow CANopen, J1939 or the OEM where they apply. Compute with `can_bittiming.py`.
- Use the highest CAN clock you have (CiA: 20, 40 or 80 MHz for CAN FD), the same prescaler in both CAN FD phases, SJW as large as allowed, and transmitter delay compensation above 1 Mbit/s data rate.
- Clock with a crystal. Microchip allows ceramic resonators on the MCP2515 only up to about 125 kbit/s and at most 1.7 % node-to-node oscillator variation.
- Cheap MCP2515 modules often carry an 8 MHz crystal while libraries assume 16 MHz: set the library clock or every bit rate halves (`peripherals/references/communication-modules.md`).
- Tie the transceiver mode pin (S, STB, RS) to its normal level with a resistor and never leave it floating: a high S/STB/RS pin leaves the node silent or in standby.
- A transceiver's TXD dominant timeout sets a minimum bit rate: 20 kbit/s for TJA1051, about 9.2 kbit/s for TCAN1042.
- On 12 V and 24 V machines use a transceiver with ±58 V bus-fault protection (TJA1051, TCAN1042), not SN65HVD230 (−4 to 16 V absolute maximum).
- Nodes need a common ground within the transceiver's common-mode range (−2 to 7 V for SN65HVD230 and the classic ISO range; ±30 V receivers on TJA1051/TCAN1042), or galvanic isolation.
- Protect CANH/CANL with a 24 V-class TVS (NUP2105L) at the connector; a common-mode choke is optional.
- On a CAN FD bus every node must be FD-capable or silent; check the transceiver's rated data rate (5 Mbit/s TJA1051, TJA1441, TCAN1042G; 8 Mbit/s TCAN1462 with signal improvement).
- Handle bus-off deliberately: recovery takes 128 sequences of 11 recessive bits; restart with a back-off, not in a tight loop.
- LIN: one commander with 1 kΩ plus a series diode to the battery, responders with internal 30–45 kΩ pull-ups, at most 20 kbit/s, break of at least 13 bits, enhanced checksum except for diagnostic IDs 60 and 61.

## 1. CAN physical layer

CAN uses wired-AND signalling on a terminated twisted pair. Recessive (logic 1): the transceiver lets both lines float to about half its supply. Dominant (logic 0): CANH is pulled up and CANL down. A dominant bit from any node overwrites recessive bits, which is how arbitration works.

Levels from the TJA1051 datasheet (5 V VCC, 45–65 Ω load):

| Quantity | Value |
|---|---|
| Recessive, each line | 2–3 V (typical 0.5 × VCC), differential −50 to +50 mV |
| Dominant CANH | 2.75–4.5 V, typical 3.5 V |
| Dominant CANL | 0.5–2.25 V, typical 1.5 V |
| Dominant differential | 1.5–3 V |
| Receiver threshold | 0.5–0.9 V differential; below 0.5 V recessive, above 0.9 V dominant |

A 3.3 V SN65HVD230 drives 1.5–3 V differential into 60 Ω with CANH at least 2.45 V; TI states it interoperates with 5 V transceivers, with a dominant common-mode level a few hundred millivolts lower.

The high-speed physical layer is ISO 11898-2; the 2016 edition was withdrawn in March 2024 and replaced by ISO 11898-2:2024 (iso.org lists a 2026 edition too).

## 2. Transceivers

| Part | VCC | VIO | Rate | Bus fault | Receiver CM range | Mode pin (8) | TXD timeout | Loop delay | Bus ESD |
|---|---|---|---|---|---|---|---|---|---|
| SN65HVD230 (TI) | 3.0–3.6 V | none (pin 5 = Vref output) | 1 Mbit/s, no FD rating | −4 to 16 V abs. max | −2 to 7 V | RS: GND fast, 10–100 kΩ slope, high standby (370 µA) | none | 70–135 ns at RS = 0 | ±16 kV HBM |
| TJA1051T/3 (NXP) | 4.5–5.5 V | 2.8–5.5 V | CAN FD 5 Mbit/s | ±58 V | ±30 V specified | S: high = silent | 0.3–5 ms (min 20 kbit/s) | 40–250 ns | ±8 kV IEC 61000-4-2 |
| TJA1441A (NXP) | 4.5–5.5 V | 2.95–5.5 V | CAN FD 5 Mbit/s | not stated | not read | S: normal / silent | 0.8–9 ms | ≤ 215 ns | ±8 kV IEC |
| TCAN1042V (TI) | 4.5–5.5 V | 3–5.5 V | CAN FD 2 Mbit/s (G: 5 Mbit/s) | ±58 V (H: ±70 V) | ±30 V | STB: high = standby with wake-up | 1.2–3.8 ms (about 9.2 kbit/s min) | 100–175 ns | ±15 kV IEC unpowered contact (SOIC), ±8 kV powered |
| TCAN1462V (TI) | 4.5–5.5 V | 1.7–5.5 V | CAN FD 8 Mbit/s, CAN SIC | ±58 V | not read | STB: standby | 1.2–4 ms | 95–150 ns at VIO 5 V | ±8 kV IEC contact |

Common 8-pin pinout: 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO / NC / Vref, 6 CANL, 7 CANH, 8 mode. Pins 5 and 8 differ by part:

- Pin 5 is an output on SN65HVD230 (Vref = VCC/2) but a supply input on TJA1051T/3, TJA1441A and TCAN1042V. A footprint wired for VIO feeds 3.3 V into the SN65HVD230's Vref output if that part is fitted instead (computed from the pinouts): fit a 0 Ω link or choose one family.
- Pin 8: TJA1051/TJA1441 S high = silent (receive only); TCAN1042/TCAN1462 STB high = standby (no transmit, bus wake-up only); SN65HVD230 RS high = standby, a resistor to GND sets the slope. Pull it to the normal level with a resistor and drive it from a GPIO if you need the low-power mode.
- TJA1441 is a pin-compatible replacement for TJA1051 (NXP); TCAN1462 is pin-compatible with TCAN1042 (TI).
- CAN SIC (CiA 601-4, TCAN1462): the driver actively holds the recessive level for 230–530 ns after a dominant-to-recessive edge to damp ringing, which helps CAN FD on networks with unterminated stubs.

Choosing: SN65HVD230 for a 3.3 V-only board with short classical-CAN wiring; TJA1051T/3, TJA1441A or TCAN1042V(G) with VIO = 3.3 V for anything on a vehicle, machine or 24 V supply, or for CAN FD; TCAN1462V for CAN FD at 5 Mbit/s and above on imperfect topologies.

## 3. Termination, topology and cable

- Cable: shielded or unshielded twisted pair, 120 Ω; about 5 ns/m (SLLA270).
- Termination: 120 Ω at each end of the trunk, not on removable nodes. A 1/4 W 5 % resistor is usually fine, but a short of CANH to a 24 V supply can destroy it (SLLA270): about (24 − 2.5)² / 120 ≈ 3.9 W in each terminator (computed). Use 1206 or larger parts on 24 V systems and accept that a hard short is a fault condition.
- Split termination: two 60 Ω (1 %) resistors with a capacitor from the midpoint to ground; 4.7 nF gives a corner near 1.1 MHz (SLLA270). It filters common-mode noise; TI's TCAN1042 test circuit uses the same 4.7 nF. A switchable split termination must break both halves (a jumper or switch in each line): breaking only CANH leaves 60 Ω plus the capacitor on CANL at every node that is not at a bus end (computed).
- Length versus rate (SLLA270 table 1):

| Bus length | Bit rate |
|---|---|
| 40 m | 1 Mbit/s |
| 100 m | 500 kbit/s |
| 200 m | 250 kbit/s |
| 500 m | 100 kbit/s |
| 1000 m | 50 kbit/s |

Beyond 100 m SLLA270's rule of thumb is rate (Mbit/s) × length (m) ≤ 50.

- Stubs: 0.3 m at 1 Mbit/s; more generally a stub may be a third of the critical length, which scales with the edge time: 50 ns edges give 5 m critical and 1.67 m maximum stub; 160 ns edges (SN65HVD230 with 10 kΩ slope resistor) allow about 5.3 m (SLLA270).
- Nodes: ISO 11898 assumes 30; transceiver input resistance allows more (SN65HVD230: 120; TCAN1042: about 100 in theory, far fewer in practice). Keep loaded impedance at or above 0.71 × Z0 when nodes sit close together; each node adds about 10 pF (5 V transceivers) or 16 pF (3 V), plus 0.5–0.8 pF/cm of trace (SLLA270).
- Ground and shield: ground the network at a single point; pigtail the shield at each connector to a nearby ground pin (SLLA270). Carry a ground conductor with the pair between separately powered nodes, or isolate (an ISO721-class digital isolator in SLLA270's example).
- Common-mode choke: SLLA270 cites a TDK CAN choke (ZJYS81RS-2PL51(T)-G01). A choke can add ringing with some transceivers; fit a footprint with 0 Ω links and decide in EMC testing (common practice).
- Connector: on a 9-pin D-sub (DE-9), CAN_L is pin 2 and CAN_H pin 7, with an optional shield on pin 5 (SLLA270 figure 11, CANopen D-sub). Sources disagree on ground: SLLA270's table has the 0 V return on pin 6 and an optional transceiver supply on pins 3 and 9, while the usual CiA 303-1 pinout puts CAN_GND on pin 3 (unverified: CiA 303-1 was not read). Check the mating device's pinout before wiring ground and supply.

## 4. ESD and TVS

- NUP2105L (onsemi, SOT-23, two lines): 24 V working voltage, 26.2–32 V breakdown, 40 V maximum clamping at 5 A (8/20 µs), 350 W per line, 30 pF maximum per line, ±30 kV IEC 61000-4-2 contact and air. The 24 V working voltage keeps it off during 12 V and 24 V system faults. Take the pin assignment from the datasheet drawing.
- Place TVS diodes and any bus filter capacitors close to the connector (TCAN1042 datasheet), with a short path to ground.
- Low capacitance matters for CAN FD: the TVS, the choke and the connector add load at every node (common practice).
- Transceiver ESD ratings in section 2 apply to the bare part; field wiring with longer cables still wants the external TVS.

## 5. Bit timing

### 5.1 Segments

Bit time = (1 + TSEG1 + TSEG2) × tq, tq = BRP / f_CAN; TSEG1 holds the propagation and phase segment 1; the sample point is at the end of TSEG1. SJW limits how far the controller may move a bit edge to resynchronise. The derivation, the CiA sample-point table and SocketCAN settings are in `embedded-firmware/references/bus-tools.md` section 6.1.

Register ranges per controller (used by `can_bittiming.py`):

| Controller | Prescaler | TSEG1 | TSEG2 | SJW | Source |
|---|---|---|---|---|---|
| STM32 bxCAN | 1–1024 | 1–16 tq | 1–8 tq | 1–4 tq | ST HAL `stm32f4xx_hal_can.h` |
| STM32 FDCAN nominal | 1–512 | 2–256 | 2–128 | 1–128 | ST HAL `stm32g4xx_hal_fdcan.h` |
| STM32 FDCAN data | 1–32 | 1–32 | 1–16 | 1–16 | same |
| ESP32 TWAI | even 2–128 (v2.0+: also multiples of 4 to 256) | 1–16 | 1–8 | 1–4 | ESP-IDF v5.4 TWAI docs |
| ESP32-S3 TWAI | even 2–16384 | 1–16 | 1–8 | 1–4 | ESP-IDF v5.4 docs, `soc_caps.h` |
| MCP2515 | 2 × (BRP + 1), BRP 0–63 | PropSeg 1–8 + PS1 1–8 | PS2 2–8 | 1–4 | Microchip DS20001801K |

MCP2515 extra rules: PropSeg + PS1 ≥ PS2, PS2 ≥ 2 tq (information processing time), and SJW below PS2. A review read the data sheet as PS2 > SJW; the exact wording (> or ≥) was not rechecked (unverified), so `can_bittiming.py` keeps SJW ≤ PS2 − 1, which meets either reading. CiA 601-2 asks controllers to support 5–385 tq per bit in the arbitration phase and 4–49 tq in the data phase.

### 5.2 Worked settings (computed with `can_bittiming.py`)

Sample point targets from the CiA table (87.5 % to 500 kbit/s, 75 % at 1 Mbit/s):

| Controller, clock | Bit rate | BRP | tq/bit | TSEG1 | TSEG2 | SJW | Sample point | Registers |
|---|---|---|---|---|---|---|---|---|
| bxCAN, 42 MHz | 1 Mbit/s | 2 | 21 | 15 | 5 | 4 | 76.2 % | `CAN_BS1_15TQ`, `CAN_BS2_5TQ` |
| bxCAN, 42 MHz | 500 kbit/s | 6 | 14 | 11 | 2 | 2 | 85.7 % | 87.5 % is not reachable |
| bxCAN, 36 MHz | 250 kbit/s | 9 | 16 | 13 | 2 | 2 | 87.5 % | |
| bxCAN, 36 MHz | 500 kbit/s | 9 | 8 | 6 | 1 | 1 | 87.5 % | |
| TWAI, 80 MHz | 1 Mbit/s | 4 | 20 | 14 | 5 | 4 | 75 % | |
| TWAI, 80 MHz | 500 kbit/s | 10 | 16 | 13 | 2 | 2 | 87.5 % | |
| TWAI, 80 MHz | 125 kbit/s | 40 | 16 | 13 | 2 | 2 | 87.5 % | |
| MCP2515, 8 MHz | 250 kbit/s | 2 | 16 | 8 + 5 | 2 | 1 | 87.5 % | CNF1 0x00, CNF2 0xA7, CNF3 0x01 |
| MCP2515, 8 MHz | 500 kbit/s | 2 | 8 | 3 + 2 | 2 | 1 | 75 % | 87.5 % is not reachable (8 tq, PS2 ≥ 2); CNF1 0x00, CNF2 0x8A, CNF3 0x01 |
| MCP2515, 16 MHz | 125 kbit/s | 8 | 16 | 8 + 5 | 2 | 1 | 87.5 % | CNF1 0x03, CNF2 0xA7, CNF3 0x01 |
| MCP2515, 16 MHz | 500 kbit/s | 2 | 16 | 8 + 5 | 2 | 1 | 87.5 % | CNF1 0x00, CNF2 0xA7, CNF3 0x01 |
| MCP2515, 16 MHz | 1 Mbit/s | 2 | 8 | 3 + 2 | 2 | 1 | 75 % | CNF1 0x00, CNF2 0x8A, CNF3 0x01 |

MCP2515 TSEG1 is written as PropSeg + PS1. An 8 MHz MCP2515 cannot run 1 Mbit/s: 4 tq per bit is below its 5 tq minimum (computed). Espressif's own 500 kbit/s preset (`TWAI_TIMING_CONFIG_500KBITS` in ESP-IDF v5.3 `hal/twai_types.h`) uses 10 MHz quanta, TSEG1 15, TSEG2 4, SJW 3: 20 tq and an 80 % sample point on chips with a 40 MHz crystal (16 tq, 75 % on 32 MHz-crystal chips); both are valid, but every node on the bus must agree.

### 5.3 Oscillator tolerance

Each node's clock may deviate by at most the smallest of these (ST AN6363, bit times NBT and DBT in tq):

- C1 = SJW_N / (2 × 10 × NBT)
- C2 = min(PS1_N, PS2_N) / (2 × (13 × NBT − PS2_N))
- CAN FD adds C3 = SJW_D / (2 × 10 × DBT), C4 = min(PS1_N, PS2_N) / (2 × ((6 × DBT − PS2_D) × BRP_D / BRP_N + 7 × NBT)) and C5 = (SJW_D − max(0, BRP_N / BRP_D − 1)) / (2 × ((2 × NBT − PS2_N) × BRP_N / BRP_D + PS2_D + 4 × DBT)).

AN6363's examples: 100 kbit/s from 8 MHz with 10 tq gives 1.58 %; 250 kbit/s / 1 Mbit/s CAN FD from 24 MHz gives 0.65 %, and ST asks for 0.65 % or better on FDCAN, from a crystal (STM32 internal oscillators are about ±1 % at room temperature, ±3 % over temperature). A late sample point shrinks C2: 87.5 % gives about 0.49 %, 75 % about 0.98 % (computed). Use crystals for CAN; when a bit rate cannot be produced exactly, its error eats into this budget (`can_bittiming.py` checks it).

### 5.4 Propagation delay

During arbitration a bit must travel to the farthest node and back before the transmitter samples it. SLLA270's example adds controller (50–75 ns), isolator (17 ns for a TI digital isolator, up to 140 ns for an optocoupler), transceiver loop delay (100–250 ns) and about 5 ns/m of cable, and reaches 618 ns of loop delay for a 10 m bus. `can_bittiming.py --bus-length --node-delay-ns` checks 2 × (length × 5 ns/m + node delay) against the time to the sample point (computed): at 1 Mbit/s with a 75 % sample point and 250 ns per node the round trip already fails at 40 m, so the 40 m figure assumes fast transceivers and no isolation.

## 6. CAN FD

- Frame: arbitration at the nominal rate, then (with BRS set) data at the data rate; payloads up to 64 bytes. DLC 0–8 map to 0–8 bytes, DLC 9–15 to 12, 16, 20, 24, 32, 48 and 64 bytes (Linux `dlc2len`).
- CiA 601-3 recommendations (CiA 2018 article): CAN clock 20, 40 or 80 MHz, the highest available; the same prescaler in both phases, as low as possible; arbitration sample point not later than 80 % in automotive networks; the data sample point from the worst-case asymmetry of transceivers and topology (CiA spreadsheet); SJW as large as possible in both phases; transmitter delay compensation above 1 Mbit/s with a data prescaler of 1 or 2; identical bit timing in all nodes.
- Transmitter delay compensation (TDC): at high data rates the transceiver loop delay exceeds a data bit, so the transmitter checks its own bits at a secondary sample point (SSP) delayed by the measured loop delay plus an offset. STM32 FDCAN: set TDC in FDCAN_DBTP; SSP = measured delay + TDCO[6:0], the sum limited to 127 minimum time quanta (ST AN5348). TDCO near the data sample point, DataPrescaler × DataTimeSeg1 mtq, is the usual choice (common practice).
- Transceiver: rated for the data rate (section 2), with symmetric loop delay; SIC parts for difficult networks.
- Classical controllers (bxCAN, ESP32 TWAI, MCP2515) cannot take part in CAN FD traffic: on a mixed bus they must be silent (`electronics-fundamentals/references/digital-interfaces.md` section 7).

Worked CAN FD sets for STM32 FDCAN (computed with `can_bittiming.py`, nominal 80 %, data 75 %):

| Clock | Nominal / data | Nominal BRP, tq, TSEG1, TSEG2, SJW | Data BRP, tq, TSEG1, TSEG2, SJW | Oscillator limit |
|---|---|---|---|---|
| 40 MHz | 500 kbit/s / 2 Mbit/s | 1, 80, 63, 16, 16 | 1, 20, 14, 5, 5 | 0.78 % |
| 40 MHz | 500 kbit/s / 5 Mbit/s | 1, 80, 63, 16, 16 | 1, 8, 5, 2, 2 | 0.56 % |
| 80 MHz | 500 kbit/s / 4 Mbit/s | 1, 160, 127, 32, 32 | 1, 20, 14, 5, 5 | 0.67 % |
| 80 MHz | 1 Mbit/s / 5 Mbit/s | 1, 80, 63, 16, 16 | 1, 16, 11, 4, 4 | 0.78 % |

## 7. Controllers

### 7.1 STM32 bxCAN

Classical CAN in older families such as the STM32F1 and STM32F4. Bit timing ranges in section 5.1; the peripheral sits on the APB1 bus (ST's HAL and LL headers put its clock enable, CAN1EN, in RCC_APB1ENR on both families), so the bit-timing prescaler divides PCLK1; read that frequency from the clock tree in CubeMX. Typical HAL flow:

```c
CAN_FilterTypeDef f = {0};
f.FilterBank = 0;
f.FilterMode = CAN_FILTERMODE_IDMASK;
f.FilterScale = CAN_FILTERSCALE_32BIT;
f.FilterIdHigh = 0x100 << 5;            /* standard ID 0x100 in the upper bits */
f.FilterMaskIdHigh = 0x7F0 << 5;        /* accept 0x100..0x10F */
f.FilterFIFOAssignment = CAN_RX_FIFO0;
f.FilterActivation = ENABLE;
HAL_CAN_ConfigFilter(&hcan1, &f);
HAL_CAN_Start(&hcan1);
HAL_CAN_ActivateNotification(&hcan1, CAN_IT_RX_FIFO0_MSG_PENDING | CAN_IT_BUSOFF);

CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
uint8_t data[2] = { 0x01, 0x02 };
uint32_t mailbox;
HAL_CAN_AddTxMessage(&hcan1, &h, data, &mailbox);
```

### 7.2 STM32 FDCAN

CAN FD controller in newer families such as the STM32G4 and STM32H7 (AN5348 lists the product classes). Ranges in section 5.1. The kernel clock can be divided by 1, 2, 4, 6 … 30; the divider is shared by all FDCAN instances and applied at the first init (HAL). Message RAM: up to 2560 32-bit words with up to 128 standard and 64 extended filter elements in the configurable version (AN5348); check your part's reference manual for its layout. Frame formats in the HAL: `FDCAN_FRAME_CLASSIC`, `FDCAN_FRAME_FD_NO_BRS`, `FDCAN_FRAME_FD_BRS`. For data rates above 1 Mbit/s call `HAL_FDCAN_ConfigTxDelayCompensation()` and `HAL_FDCAN_EnableTxDelayCompensation()` before starting.

### 7.3 ESP32 TWAI

- Classical CAN only, one controller on ESP32 and ESP32-S3 (`soc_caps.h`). Bit rate = f_src / (BRP × (1 + tseg_1 + tseg_2)); the docs' examples use an 80 MHz source.
- Needs an external transceiver; TX and RX go through the GPIO matrix (any GPIO); dominant is 0 V. The transceiver must loop TX back to RX internally, as all ISO 11898-2 transceivers do; otherwise the controller reports bit errors or lost arbitration (ESP-IDF docs). Optional outputs: CLKOUT and a bus-off indicator (low while bus-off).
- ESP-IDF v5.4 (legacy driver): `twai_timing_config_t` {brp, tseg_1, tseg_2, sjw, triple_sampling} and `TWAI_TIMING_CONFIG_500KBITS()` style macros (20, 16 and 12.5 kbit/s only on ESP32 v2.0+). ESP-IDF v5.5 (node driver): `twai_timing_basic_config_t` takes a bit rate and a sample point in permille, or `twai_timing_advanced_config_t` for explicit segments.
- The original ESP32 TWAI has hardware errata; the driver's workarounds are on by default and cost occasional dropped frames and pauses of 11 bit times or more (ESP-IDF docs). Keep them on.
- One mask filter (single 29/32-bit or dual 16-bit mode); filtered-out frames are still acknowledged.

ESP-IDF (legacy driver) setup at 500 kbit/s, 87.5 % sample point (BRP 10, 16 tq from section 5.2):

```c
#include "driver/twai.h"

void can_init(void)
{
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_5, GPIO_NUM_4,
                                                          TWAI_MODE_NORMAL);
    twai_timing_config_t t = { .brp = 10, .tseg_1 = 13, .tseg_2 = 2, .sjw = 2,
                               .triple_sampling = false };
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
}
```

### 7.4 MCP2515

- Stand-alone CAN 2.0B controller with SPI (modes 0,0 and 1,1, up to 10 MHz), 2.7–5.5 V, three transmit buffers, two receive buffers, six 29-bit filters and two masks (the first two data bytes can be filtered too), INT and RX0BF/RX1BF outputs, CLKOUT with prescaler, one-shot mode (DS20001801K).
- Time quantum: TQ = 2 × (BRP + 1) / FOSC. CNF1 = SJW[7:6] | BRP[5:0]; CNF2 = BTLMODE (bit 7, set it) | SAM (bit 6) | PHSEG1[5:3] | PRSEG[2:0]; CNF3 = SOF (bit 7) | WAKFIL (bit 6) | PHSEG2[2:0]; each field holds the length minus one. CNF registers can be written only in configuration mode.
- Crystal: quartz for the full rate range; ceramic resonators up to about 125 kbit/s; 1.7 % maximum node-to-node variation. 8 and 16 MHz are the common module crystals; the maximum oscillator frequency is in the electrical tables (unverified: that part of the datasheet could not be read; check it before using 20 MHz or more).
- Its SO pin swings to the MCP2515's VDD: a 5 V MCP2515 needs level shifting on MISO for a 3.3 V MCU (`peripherals/references/communication-modules.md` section 11). Run it at 3.3 V with a VIO transceiver instead.

### 7.5 MCP2518FD

External CAN FD controller on SPI from Microchip, for MCUs without CAN FD (Microchip product page). Its data rate, SPI clock, oscillator options and RAM size are in its datasheet (unverified: the datasheet request was rate-limited and could not be read). It pairs with a CAN FD transceiver as in section 2.

## 8. Error handling

| State | Condition | Behaviour |
|---|---|---|
| Error active | TEC and REC below 96 (warning flag at 96) | Normal; sends active error flags |
| Error passive | TEC or REC at 128 or more | Sends passive error flags, waits longer before retransmitting |
| Bus-off | TEC above 255 | Takes no part in bus traffic |

(ESP-IDF TWAI docs; MCP2515 datasheet.) Recovery from bus-off needs 128 occurrences of 11 consecutive recessive bits after the software allows it: `twai_initiate_recovery()` in the v5.4 driver, `twai_node_recover()` in v5.5, `restart-ms` or `ip link set canX type can restart` on Linux. The error types and a fault table are in `embedded-firmware/references/bus-tools.md` section 6.6.

Firmware policy (common practice): count bus-off events, wait 100 ms to 1 s with growing back-off before restarting, report the counters (TEC, REC, state) in diagnostics, and stop transmitting after repeated bus-off rather than hammering a broken bus. A single node on a bench bus never gets an ACK and climbs to error passive: test with a second node.

## 9. Frames, identifiers and filters

- Identifiers: 11-bit (base) or 29-bit (extended). Lower numeric ID = higher priority, because a dominant 0 wins arbitration.
- Classical data frame: 0–8 bytes; remote frames request data (classical only). CAN FD: up to 64 bytes (DLC table in section 6).
- Frame length and bus load: `embedded-firmware/references/bus-tools.md` section 6.7.
- Acceptance filtering: a frame passes when (ID AND mask) = (filter AND mask). MCP2515: two masks, six filters; ESP32 TWAI: one mask filter (single or dual); bxCAN: ID-mask or ID-list filter banks; FDCAN: standard and extended filter elements in message RAM.
- Design IDs so that the most time-critical messages have the lowest IDs, and give every transmitter its own IDs: two nodes sending the same ID both win arbitration and then collide in the data field, which produces bit errors (common practice).

## 10. Higher-layer protocols

- CANopen (CiA 301) fixes the object dictionary, NMT, PDOs and SDOs on top of classical CAN; its bit timing uses an 87.5 % sample point (85–90 %), as CiA notes. Modbus even reserves function 43/13 for a CANopen general reference.
- SAE J1939 (trucks, agriculture, generators) uses 29-bit identifiers with priority, parameter group and source address; follow its physical-layer documents for bit rate and sample point.
- Both are large specifications: buy them, use a maintained stack, and do not reinvent addressing on raw CAN for products that must talk to third-party devices.

## 11. LIN

### 11.1 Physical layer (NXP TJA1021, TI TLIN1021A)

- One wire referenced to the battery: dominant at most 0.4 × VBAT, recessive at least 0.6 × VBAT at the receiver.
- Commander node: external 1 kΩ pull-up to the battery with a series blocking diode (TLIN1021A, per the LIN specification). Responders: internal pull-up with diode, 30 kΩ typical on TJA1021 (20–47 kΩ), 45 kΩ typical on TLIN1021A (20–60 kΩ).
- Rate: up to 20 kBd (TJA1021/20, TLIN1021A); 10.4 kBd variants (TJA1021/10) for SAE J2602. LIN 2.2A states a maximum of 20 kbit/s.
- Supplies: TJA1021 specified for 5.5–27 V, TLIN1021A 4.5–36 V; LIN pin rated ±40 V (TJA1021) and ±45 V (TLIN1021A).
- RXD is open drain: add 1–10 kΩ to the MCU supply if the MCU pin has no pull-up (TLIN1021A).
- TXD dominant timeout: 27–90 ms (TJA1021), 20–80 ms (TLIN1021A).
- INH output switches an external regulator; sleep, standby and normal modes via SLP_N (TJA1021) or EN (TLIN1021A).

Pinout (both, SO8): 1 RXD, 2 SLP_N / EN, 3 WAKE_N / WAKE, 4 TXD, 5 GND, 6 LIN, 7 VBAT / VSUP, 8 INH.

### 11.2 Frame (LIN 2.2A specification)

| Field | Content |
|---|---|
| Break | At least 13 nominal bits dominant from the commander, then a delimiter of at least 1 bit; responders detect it at an 11-bit threshold |
| Sync | 0x55 |
| Protected identifier | 6-bit ID plus P0 = ID0 ⊕ ID1 ⊕ ID2 ⊕ ID4, P1 = NOT(ID1 ⊕ ID3 ⊕ ID4 ⊕ ID5) |
| Data | 1–8 bytes, little-endian for multi-byte values |
| Checksum | Inverted 8-bit sum with carry: classic = data only; enhanced = PID + data |

- IDs 0–59 carry signals, 60 (0x3C) and 61 (0x3D) are diagnostic and always use the classic checksum, 62 and 63 are reserved.
- Nominal header 34 bit times; nominal response 10 × (N + 1) bit times; both may stretch to 1.4 × nominal.

```c
static uint8_t lin_pid(uint8_t id)
{
    id &= 0x3F;
    uint8_t p0 = ((id >> 0) ^ (id >> 1) ^ (id >> 2) ^ (id >> 4)) & 1;
    uint8_t p1 = ~((id >> 1) ^ (id >> 3) ^ (id >> 4) ^ (id >> 5)) & 1;
    return id | (uint8_t)(p0 << 6) | (uint8_t)(p1 << 7);
}

static uint8_t lin_checksum(uint8_t pid, const uint8_t *d, uint8_t n, int enhanced)
{
    uint16_t sum = enhanced ? pid : 0;
    for (uint8_t i = 0; i < n; i++) {
        sum += d[i];
        if (sum > 0xFF) sum -= 0xFF;      /* add the carry back */
    }
    return (uint8_t)~sum;
}
/* lin_pid(0x10) = 0x50, lin_pid(0x3C) = 0x3C; enhanced checksum of PID 0x50 with
   data 01 02 = 0xAC (computed) */
```

LIN runs on an ordinary UART at 8N1: send the break with the UART's break function (section 1.4 of `interfaces-and-protocols/references/uart-rs232-rs485.md`), then 0x55, the PID, data and checksum. Responders resynchronise their baud rate on the sync byte; MCUs with a LIN mode in the USART detect breaks in hardware.

## 12. Wiring tables

ESP32 TWAI + SN65HVD230 (3.3 V, classical CAN; GPIO numbers are examples, any GPIO works):

| ESP32 | SN65HVD230 |
|---|---|
| GPIO5 (TWAI TX) | D (1) |
| GPIO4 (TWAI RX) | R (4) |
| GND | GND (2), RS (8) via 0 Ω (or 10 kΩ for slope control) |
| 3.3 V | VCC (3), 100 nF |
| not connected | Vref (5) |
| connector | CANH (7), CANL (6) |

STM32 bxCAN or FDCAN + TJA1051T/3 (5 V bus, 3.3 V logic):

| STM32 | TJA1051T/3 |
|---|---|
| CANx_TX / FDCANx_TX (alternate function from the datasheet) | TXD (1) |
| CANx_RX / FDCANx_RX | RXD (4) |
| 3.3 V | VIO (5), 100 nF |
| 5 V | VCC (3), 100 nF + bulk |
| GPIO or GND, 10 kΩ pull-down | S (8) (low = normal) |
| GND | GND (2) |

AVR (Arduino Uno, 5 V) + MCP2515 + TJA1051T/3 (VIO 5 V) or TCAN1042V:

| ATmega328P (Uno) | MCP2515 | Transceiver |
|---|---|---|
| D13 SCK | SCK | |
| D11 MOSI | SI | |
| D12 MISO | SO | |
| D10 | /CS | |
| D2 (INT0) | /INT | |
| | TXCAN | TXD (1) |
| | RXCAN | RXD (4) |
| | OSC1/OSC2: 8 or 16 MHz crystal with load capacitors | |
| 5 V | VDD, /RESET pull-up | VCC (3), VIO (5) |

RP2040 + MCP2515 at 3.3 V + TJA1051T/3 (VIO 3.3 V, VCC 5 V) or SN65HVD230: SPI0 SCK, TX (MOSI), RX (MISO) and a GPIO chip select from the RP2040 function-select table (`microcontrollers/references/rp2040-rp2350.md` section 7), any GPIO for /INT; MCP2515 at 3.3 V so its SO output is 3.3 V.

LIN responder + TLIN1021A:

| MCU | TLIN1021A |
|---|---|
| UART TX | TXD (4) |
| UART RX, 4.7 kΩ pull-up to MCU VDD | RXD (1) |
| GPIO, pull-down | EN (2) |
| battery via reverse-polarity diode | VSUP (7), 100 nF |
| | LIN (6) to connector; commander only: 1 kΩ + diode to VSUP |
| GND | GND (5) |

## 13. PCB layout

- Transceiver close to the connector; order from the connector: TVS, optional common-mode choke, split termination, transceiver (common practice; the TCAN1042 datasheet asks for TVS and filter capacitors at the connector).
- Route CANH and CANL as a tightly coupled pair, equal length, about 120 Ω differential where the board run is long (common practice); keep them away from switching nodes.
- Decouple VCC and VIO separately: 4.7 µF bulk plus 100 nF close to the pins (TCAN1042 datasheet). Tie the VSON thermal pad to ground.
- Pull-up on TXD when the MCU pin can float or is open drain during reset (TCAN1042 datasheet); the transceiver's dominant timeout protects the bus but the node is lost until TXD rises.
- Termination on a jumper so only the end nodes enable it; fit the split capacitor on the same jumper side.
- Isolated nodes: digital isolator on TXD/RXD, isolated 5 V for the transceiver, and keep the TVS and termination on the bus-side ground.

## 14. Parts

| Part | Function | Supply / logic | Rate | Key point | LCSC |
|---|---|---|---|---|---|
| SN65HVD230DR (TI) | CAN transceiver | 3.3 V | 1 Mbit/s | 3.3 V only, −4/16 V abs. max | C12084 |
| TJA1051T/3/1J (NXP) | CAN FD transceiver | 5 V, VIO 2.8–5.5 V | 5 Mbit/s | ±58 V, silent mode | C38695 |
| TJA1441AT (NXP) | CAN FD transceiver | 5 V, VIO 2.95–5.5 V | 5 Mbit/s | drop-in for TJA1051 | check stock |
| TCAN1042V (TI) | CAN FD transceiver | 5 V, VIO 3–5.5 V | 2 Mbit/s (G: 5) | ±58 V (H: ±70 V), standby | check stock |
| TCAN1462V (TI) | CAN SIC transceiver | 5 V, VIO 1.7–5.5 V | 8 Mbit/s | ringing suppression | check stock |
| MCP2515-I/SO (Microchip) | SPI CAN controller | 2.7–5.5 V | 1 Mbit/s | 3 TX, 2 RX buffers, 6 filters | C12368 |
| NUP2105L (onsemi) | CAN TVS, 2 lines | — | — | 24 V working, 30 pF max | check stock |
| TJA1021 (NXP) | LIN transceiver | 5.5–27 V | 20 kBd (/20) | 30 kΩ responder pull-up | check stock |
| TLIN1021A (TI) | LIN transceiver | 4.5–36 V | 20 kbit/s | 45 kΩ responder pull-up, ±45 V | check stock |

"check stock" without a number: no LCSC page was checked for that part; search LCSC by the full manufacturer part number and confirm package and suffix.

## 15. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Lone node retransmits, error passive | No other node acknowledges | Add a second node or an adapter in normal mode (`bus-tools.md` section 6.6) |
| Bit rate exactly half or double | MCP2515 crystal differs from the library setting | Set 8 or 16 MHz in the library; read the crystal marking |
| Node never transmits, receives fine | Mode pin high: S (silent) or STB (standby) or RS (standby) | Pull to the normal level; check firmware drives it |
| Errors when a node joins | Different sample point or bit rate on that node | Same timing on every node; `can_bittiming.py` |
| Random stuff and form errors | Missing or extra terminator, long stubs, star wiring | Measure 60 Ω; shorten stubs; daisy-chain |
| Works at 125 kbit/s, fails at 500 kbit/s | Propagation delay or oscillator tolerance; slow (slope-controlled) transceiver | `--bus-length` check; crystal; RS to GND on SN65HVD230 |
| Bus-off after power-up only | TXD low during MCU reset, or a 5 V-only transceiver on 3.3 V logic | TXD pull-up; VIO transceiver |
| CAN FD frames fail, classical frames fine | TDC off, transceiver not rated for the data rate, classical node on the bus | Enable TDC; FD transceiver; silence classical nodes |
| Transceiver dies on a 24 V machine | Bus pins limited to −4/16 V (SN65HVD230) | ±58 V transceiver plus TVS |
| LIN responder never answers | Break too short, wrong checksum model, RXD without pull-up | 13-bit break; enhanced checksum for IDs 0–59; pull-up on RXD |
| LIN bus stuck dominant | Commander pull-up missing, TXD held low | 1 kΩ + diode at the commander; TXD timeout releases after 20–90 ms |

## Corrections to common advice

- "SN65HVD230 boards are fine for any CAN bus." Its bus pins are rated −4 to 16 V and its common-mode range is −2 to 7 V (TI datasheet); on 12/24 V vehicles and machines use a ±58 V part such as TJA1051 or TCAN1042.
- "A 5 V transceiver works with 3.3 V logic as long as TXD is happy." RXD then swings to 5 V into a 3.3 V input. Use a transceiver with VIO (TJA1051T/3, TJA1441A, TCAN1042V) or a 3.3 V transceiver.
- "75 % sample point is the CAN standard." The CiA table used by Linux gives 87.5 % up to 500 kbit/s, CANopen uses 87.5 %, CiA 601-3 caps the automotive CAN FD arbitration phase at 80 %; what matters is the same value on all nodes (CiA).
- "An MCP2515 with an 8 MHz crystal does 1 Mbit/s." It would need 4 tq per bit, below the 5 tq the segment rules allow (DS20001801K, computed); use 16 MHz or more.
- "Ceramic resonators are good enough for CAN." Microchip limits them to about 125 kbit/s on the MCP2515; the AN6363 conditions give under 1 % for typical timings, so use crystals.
- "Restart immediately after bus-off." Recovery needs 128 × 11 recessive bits, and a node that keeps failing will keep disturbing the bus; restart with back-off and report it (ESP-IDF, MCP2515 datasheet).
- "Any CAN transceiver handles CAN FD." Only parts with a rated FD data rate do (TJA1051: 5 Mbit/s; SN65HVD230 has no FD rating); above 1 Mbit/s also enable TDC (CiA 601-3).
- "Every LIN node needs a 1 kΩ pull-up." Only the commander has the external 1 kΩ plus diode; responders have an internal 30–45 kΩ pull-up (TJA1021, TLIN1021A).
- "The LIN checksum is the same for all frames." LIN 2.x uses the enhanced checksum (PID + data) except for diagnostic IDs 60 and 61, which always use the classic checksum (LIN 2.2A).

## Sources

- https://github.com/espressif/esp-idf/blob/v5.3/components/hal/include/hal/twai_types.h

- https://www.iso.org/standard/67244.html
- https://old.can-cia.org/fileadmin/resources/documents/publications/cnlm_issues/march_2018/18-1_p28_recommendation_for_the_canfd_bit-timing_holger_zeltwanger_cia.pdf
- https://raw.githubusercontent.com/torvalds/linux/master/drivers/net/can/dev/calc_bittiming.c
- https://raw.githubusercontent.com/torvalds/linux/master/drivers/net/can/dev/length.c
- https://docs.kernel.org/networking/can.html
- https://www.ti.com/lit/an/slla270/slla270.pdf
- https://www.ti.com/lit/ds/symlink/sn65hvd230.pdf
- https://www.ti.com/lit/ds/symlink/tcan1042-q1.pdf
- https://www.ti.com/lit/ds/symlink/tcan1462-q1.pdf
- https://www.nxp.com/docs/en/data-sheet/TJA1051.pdf
- https://www.nxp.com/docs/en/data-sheet/TJA1441.pdf
- https://www.nxp.com/docs/en/data-sheet/TJA1021.pdf
- https://www.ti.com/lit/ds/symlink/tlin1021a-q1.pdf
- https://www.onsemi.com/pdf/datasheet/nup2105l-d.pdf
- https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/MCP2515-Family-Data-Sheet-DS20001801K.pdf
- https://www.microchip.com/en-us/product/mcp2515
- https://www.microchip.com/en-us/product/mcp2518fd
- https://raw.githubusercontent.com/STMicroelectronics/stm32f4xx-hal-driver/master/Inc/stm32f4xx_hal_can.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32f4xx-hal-driver/master/Inc/stm32f4xx_ll_bus.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32f1xx-hal-driver/master/Inc/stm32f1xx_hal_rcc_ex.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32g4xx-hal-driver/master/Inc/stm32g4xx_hal_fdcan.h
- https://www.st.com/resource/en/application_note/an5348-introduction-to-fdcan-peripherals-for-stm32-product-classes-stmicroelectronics.pdf
- https://www.st.com.cn/resource/en/application_note/an6363-introduction-to-clock-requirements-and-calibration-for-stm32-mcus-stmicroelectronics.pdf
- https://docs.espressif.com/projects/esp-idf/en/v5.4/esp32/api-reference/peripherals/twai.html
- https://docs.espressif.com/projects/esp-idf/en/v5.4/esp32s3/api-reference/peripherals/twai.html
- https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/twai.html
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32/include/soc/soc_caps.h
- https://raw.githubusercontent.com/espressif/esp-idf/v5.5/components/soc/esp32s3/include/soc/soc_caps.h
- https://www.lin-cia.org/fileadmin/microsites/lin-cia.org/resources/documents/LIN_2.2A.pdf
- https://www.modbus.org/file/secure/modbusprotocolspecification.pdf
- https://www.lcsc.com/product-detail/C12084.html
- https://www.lcsc.com/product-detail/C38695.html
- https://www.lcsc.com/product-detail/C12368.html
