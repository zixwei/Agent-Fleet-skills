# Circuit blocks: buses and motion

The circuit blocks for RS-485 (SP3485), CAN (TJA1051T/3), a TMC2209 stepper axis, a PCA9685 servo bank and an nRF24L01+ socket. How a project creates, wires and places a block, the quick rules and the index of all blocks: `kicad-generator/references/circuit-blocks.md`. Sections keep their numbers from that index. Code: `kicad-generator/generator/blocks/`; part numbers: `kicad-generator/generator/blocks/parts_catalog.json`.

## 2. RS485

Half-duplex RS-485 port for a 3.3 V MCU UART.

| Role | Part | Notes |
|---|---|---|
| U | SP3485EN-L/TR (MaxLinear), SOIC-8, LCSC C8963 (JLCPCB basic) | 3.3 V ± 5 %, 10 Mbit/s, one unit load, receiver output high for open or shorted inputs (data sheet truth table), not for an idle terminated bus |
| C | 100 nF 0805 | at VCC |
| RDIR | 10 kΩ pull-down on DE + /RE | driver off while the MCU boots |
| JPT + RT | open solder jumper + 120 Ω | close on the two end nodes only |
| RBA, RBB | 390 Ω pair (LCSC C17655), not fitted | the SP3485 is not failsafe on an idle terminated bus: prefer failsafe transceivers on every node; otherwise fit the pair on one node only (about 223 mV idle at 3.135 V with two terminators, about 31 unit loads, computed; `interfaces-and-protocols/scripts/rs485_bus.py`) |
| D | SM712 (MDD), SOT-23, LCSC C502564 | asymmetric −7 / +12 V TVS for both lines |
| J (option) | KF2EDGR-3.81-3P pluggable terminal, LCSC C441183, plug C440859 (loose part) | 1 A, 2 B, 3 GND |

- Pins (MaxLinear SP3485 data sheet rev 2.0.2): 1 RO, 2 /RE, 3 DE, 4 DI, 5 GND, 6 A, 7 B, 8 VCC. DE and /RE share the `dir` net: high = transmit.
- SM712 (MDD data sheet Rev 2024A3, the copy linked from the LCSC product page): pins 1 and 2 are the protected lines, pin 3 the common; 12 V working voltage from a line to pin 3 and 7 V the other way, matching RS-485's −7 to +12 V common-mode range.
- Layout: the block puts the bus pins (6, 7) towards local +x, then termination, TVS and terminal. Keep the TVS within a few millimetres of the terminal and its ground via next to it.

## 3. CAN

CAN / CAN FD port with a 5 V transceiver and 3.3 V logic.

| Role | Part | Notes |
|---|---|---|
| U | TJA1051T/3/1J (NXP), SOIC-8, LCSC C38695 | VCC 4.5–5.5 V, VIO 2.8–5.5 V, ±58 V bus pins, CAN FD to 5 Mbit/s |
| CV, CIO | 100 nF 0805 each | at VCC and VIO |
| JPT, JPL, RT1, RT2, CT | two open solder jumpers (one in each line), 2 × 62 Ω (UNI-ROYAL 0805W8F620JT5E, LCSC C17784), 4.7 nF | split termination: close both jumpers on the two end nodes only; open, they leave CANH and CANL unloaded (one jumper would leave 62 Ω + 4.7 nF on CANL at every middle node). 2 × 62 Ω = 124 Ω: the usual 60.4 Ω parts were out of stock at LCSC in October 2026 (61.9 Ω is C17779) |
| D | PESD2CANFD24V-TR (Nexperia), SOT-23, LCSC C552486 | 24 V working, pins 1 and 2 to the lines, pin 3 common (Nexperia data sheet) |
| J (option) | KF2EDGR-3.81-3P | 1 CANH, 2 CANL, 3 GND |

- Pins (NXP TJA1051 data sheet rev 9): 1 TXD, 2 GND, 3 VCC, 4 RXD, 5 VIO, 6 CANL, 7 CANH, 8 S. `s=None` ties S to GND (normal mode); pass a net to switch to silent mode from the MCU.
- Nexperia marks the older PESD2CAN "not for design in"; the block uses its replacement.
- Bit timing: `interfaces-and-protocols/scripts/can_bittiming.py`.

## 4. TMC2209

One stepper axis: TMC2209 in UART mode, sense resistors, charge pump, supplies, motor connector, bulk capacitor.

| Role | Part | Notes |
|---|---|---|
| U | TMC2209-LA-T (ADI Trinamic), QFN-28 5 × 5 mm, LCSC C2150710 | 4.75–29 V, 2 A RMS / 2.8 A peak; the tray version C465949 is not available |
| CCP | 22 nF 50 V | CPO–CPI |
| CVCP | 100 nF | VCP–VS |
| C5V | 4.7 µF 25 V | 5VOUT (the data sheet allows 2.2–4.7 µF) |
| CIO | 100 nF | VCC_IO |
| CVS1, CVS2 | 100 nF 50 V | one at each VS pin |
| RSA, RSB | 0.11 Ω 1 % 0.5 W 1210 (UNI-ROYAL 1210W2F110LT5E, LCSC C407220) | BRA / BRB sense resistors, Kelvin to the exposed-pad ground; 0.34 W each at 1.77 A RMS (computed), so a 0.25 W 1206 is not enough at full scale |
| RVT, RVB | 22 kΩ / 4.7 kΩ | VREF = 0.88 V from 5VOUT (computed): the current scale until the firmware sets `I_scale_analog = 0` |
| J | JST B4B-XH-A, LCSC C144395 | pins in driver order: 1 B2 (OB2), 2 B1 (OB1), 3 A1 (OA1), 4 A2 (OA2): coil B on 1–2, coil A on 3–4, no crossing tracks |
| CB (option) | 220 µF 35 V Panasonic EEEFK1V221P, LCSC C178562 | low-ESR bulk at VS, `bulk=False` to share one |

- Pins (ADI TMC2209 data sheet rev 1.09, section 2.2): 1 OB2, 2 ENN, 3 GND, 4 CPO, 5 CPI, 6 VCP, 7 SPREAD, 8 5VOUT, 9 MS1_AD0, 10 MS2_AD1, 11 DIAG, 12 INDEX, 13 CLK, 14 PDN_UART, 15 VCC_IO, 16 STEP, 17 VREF, 18 GND, 19 DIR, 20 STDBY, 21 OA2, 22 VS, 23 BRA, 24 OA1, 25 NC, 26 OB1, 27 BRB, 28 VS, exposed pad GND. Capacitor values from sections 3.1–3.7.
- `addr` (0–3) ties MS1 / MS2 to VCC_IO or GND: up to four drivers on one PDN_UART net. The project adds the 1 kΩ from the MCU TX to that net (data sheet figure 4.1) and a pull-up on the shared ENN net so the drivers stay off while the MCU boots.
- SPREAD, CLK and STDBY are tied to GND (StealthChop default, internal clock, no standby); INDEX is left open unless `index=` names a net.
- Current with 0.11 Ω and vsense = 0: I_RMS = (CS + 1) / 32 × 0.325 V / (0.11 + 0.02 Ω) / √2 = 1.77 A × (CS + 1) / 32 at full scale (computed from the formula in `motion-control/references/steppers-and-drivers.md`; the constants come from the TMC22xx family and are marked unverified there because the TMC2209 data sheet text past section 6.4 could not be read). Use `motion-control/scripts/stepper_calc.py`.
- Footprint: KiCad's `QFN-28-1EP_5x5mm_P0.5mm_EP3.1x3.1mm`, generated from the TMC2202/2208/2224 data sheet drawing; the TMC2209 uses the same 5 × 5 mm QFN28 package. `TMC2209.copper(api, motor_w=0.6, vs_via=(0.8, 0.4))` (called through `blocks.copper(BLOCKS, api)` from the project's `copper()`) draws the copper the autorouter handles badly on a 0.5 mm-pitch QFN with an exposed pad:
  - a 3 × 3 grid of 0.3 mm vias at 1 mm pitch in the exposed pad (KiCad's `_ThermalVias` variant has 0.2 mm drills 0.7 mm apart, below JLCPCB's standard drill and hole spacing), and short stubs tying the GND pins into the pad;
  - VS (pins 22 and 28): a 0.25 mm track, 0.6 mm straight up and then sideways to a via 1 mm beside and 1.15 mm above the pin, which lands on a +VM plane on an inner layer. The project must provide that plane under the axes (`esp32-s3-motion` splits In2 into GND and a `VM_In2` zone);
  - BRA / BRB: 0.25 mm out of the pin row, then 0.5 mm to the near pad of the sense resistor; its far pad goes to a GND via;
  - coil outputs: 0.25 mm out of the pin row (until the sense tracks have turned away), then `motor_w` to the motor connector, inner outputs (OA1, OB1) straight up, outer outputs (OA2, OB2) leaving the row at 45° and passing outside the sense resistors;
  - ENN (pin 2) to a via just left of the pin row (OB2 and the charge-pump parts otherwise box it in), VREF (pin 17) to the divider pad that carries it, and MS1 / MS2 when tied to VCC_IO down to one via below the package.
  The drawing follows the block's rotation. Parts the placer nudged away from their block position can land on these tracks: read the placer's nudge list (the `placement:` line `gen_pcb.py` prints) and keep every axis part at its block position (in the example the 220 µF capacitor is turned 90° beside the connector so the next axis keeps its place). Compare the exposed pad and paste openings with the TMC2209 package drawing before ordering.
- Layout (local frame, rotation 0): motor side up (connector 12.9 mm above the QFN, sense resistors between them), charge-pump parts left, VCC_IO and VREF parts right. Use 4 layers: the exposed pad sinks its heat through the vias into the inner GND planes. `block.net_classes` suggests a `Motor` class for the coil and sense nets (0.6 mm in the example).

## 5. ServoBank

N hobby-servo outputs from a PCA9685 at 5 V on a 3.3 V I2C bus.

| Role | Part | Notes |
|---|---|---|
| U | PCA9685PW,118 (NXP), TSSOP-28, LCSC C2678753 | 16 channels, 12 bit, internal 25 MHz oscillator; address 0x40 (A0–A5 low), outputs always enabled (/OE low), EXTCLK to GND |
| C | 100 nF | VDD; placed right above pin 28 |
| Q1, Q2 + R5A, R5B (+ R3A, R3B) | BSS138 (onsemi, LCSC C52895) and 10 kΩ pull-ups on both sides | bidirectional level shifter: gate at 3.3 V, source on the MCU side, drain on the 5 V side; leave out the 3.3 V pull-ups with `pullups_3v3=False` when the bus has them elsewhere |
| RSn | 220 Ω 0805 | in each output line |
| Jn | 1 × 3 header 2.54 mm, LCSC C49257 | 1 signal, 2 V+ (`vservo`), 3 GND; `columns` columns, rows `pitch` apart (4.0 mm default, enough for servo plugs) |

- PCA9685 pins (NXP data sheet section 6.2, table 3, TSSOP-28): 1–5 A0–A4, 6–13 LED0–LED7, 14 VSS, 15–22 LED8–LED15, 23 /OE, 24 A5, 25 EXTCLK, 26 SCL, 27 SDA, 28 VDD. VDD 2.3–5.5 V; inputs VIH ≥ 0.7 × VDD; outputs sink 25 mA and source 10 mA at 5 V (totem pole). The LED All Call address (7-bit 0x70) is enabled at power-up: keep other I2C devices off 0x70 or disable it. 50 Hz needs prescale 121 with the internal oscillator: `motion-control/scripts/servo_calc.py`.
- At 5 V the PCA9685 needs SDA / SCL above 0.7 × VDD = 3.5 V, more than a 3.3 V MCU drives: hence the level shifter.
- `ServoBank.copper()` draws VDD (pin 28) to its capacitor, the capacitor's GND to a via, and joins the 5 V ends of R5A / R5B (R5A is turned so the two face each other). Without this the SDA / SCL tracks that reach pins 27 / 26 over the top of the chip wall pin 28 in and the autorouter leaves VDD open.
- The servo rail (`vservo`) carries the servos' stall currents: size its supply and bulk capacitance for all servos stalling (`motion-control/references/servos.md`), and keep it away from the logic supply.

## 6. NRF24Socket

Socket for the common 2 × 4 pin nRF24L01+ breakout module.

| Role | Part | Notes |
|---|---|---|
| J | 2 × 4 female socket, 2.54 mm, on KiCad's `RF_Module:nRF24L01_Breakout` footprint (module outline on the fab layer and courtyard) | pads 1 GND, 2 VCC, 3 CE, 4 CSN, 5 SCK, 6 MOSI, 7 MISO, 8 IRQ (the usual breakout pinout; it is a third-party module, not a Nordic document) |
| CB, C | 10 µF + 100 nF | at the socket |

- The module runs from the board's 3.3 V: plain modules draw about 11–14 mA, PA/LNA modules about 115 mA peaks and want their own LDO (`peripherals/references/nrf-radio-modules.md`).
- At rotation 0 the module lies along +x from the pins with its antenna at the far end: put that end at the board edge and keep pours out from under it.
- Channel plan and retransmit delay: `peripherals/scripts/nrf24_link.py`.

## Sources

- https://www.maxlinear.com/ds/sp3485.pdf
- https://www.nxp.com/docs/en/data-sheet/TJA1051.pdf
- https://assets.nexperia.com/documents/data-sheet/PESD2CANFD24V-T.pdf
- https://www.nexperia.com/product/PESD2CAN
- https://www.lcsc.com/product-detail/C502564.html (MDD SM712 data sheet Rev 2024A3: https://datasheet.lcsc.com/datasheet/pdf/3e40627eebcd3a7bac416c49a6e1f18c.pdf)
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf
- https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2202_TMC2208_TMC2224_datasheet_rev1.14.pdf
- https://www.onsemi.com/pdf/datasheet/bss138-d.pdf
- https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf
- https://www.lcsc.com/product-detail/C8963.html
- https://www.lcsc.com/product-detail/C38695.html
- https://www.lcsc.com/product-detail/C2150710.html
- https://www.lcsc.com/product-detail/C178562.html
- https://www.lcsc.com/product-detail/C144395.html
- https://www.lcsc.com/product-detail/C49257.html
- https://www.lcsc.com/product-detail/C52895.html
- https://www.lcsc.com/product-detail/C17655.html
- https://www.lcsc.com/product-detail/C17437.html
- https://www.lcsc.com/product-detail/C1729.html
