# nRF radio modules: nRF24L01+

Use this file when a design uses a Nordic 2.4 GHz radio as a module: an nRF24L01+ (or a clone, or a PA/LNA board) on SPI next to any MCU, with Enhanced ShockBurst interop to nRF52 / nRF53 / nRF54 chips. Sections 1–12 cover the nRF24L01+ from packet format to wiring, layout and firmware. Certified nRF52 / nRF53 / nRF54 modules as the main MCU or a radio coprocessor (families, antenna, supply, certification, SDKs) are in `peripherals/references/nrf5x-modules.md`. Chip internals of nRF52/nRF53/nRF54 (supply modes, DC/DC, clocks, APPROTECT, USB, dev kits, toolchains) are in `microcontrollers/references/nrf52-nrf54.md` and are not repeated here. Other radios and the general certification rules are in `peripherals/references/communication-modules.md` (sections 15–16); EU and FCC detail in `pcb-design/references/compliance-ce-fcc.md` (section 7 for modules). BLE protocol design is in `iot-systems/references/ble.md`, Thread/Zigbee/Matter in `iot-systems/references/thread-matter-zigbee.md`. SPI electrical rules: `electronics-fundamentals/references/digital-interfaces.md`; LDO choice: `electronics-fundamentals/references/power-and-batteries.md`; RF feed lines: `pcb-design/references/stackups-and-routing.md`; MCUboot: `embedded-firmware/references/mcuboot-and-secure-ota.md`. The script `peripherals/scripts/nrf24_link.py` computes Enhanced ShockBurst air time, the auto-ack cycle, the minimum retransmit delay, retry latency and throughput, and checks an RF_CH channel plan.

"PS" below is the nRF24L01+ Product Specification v1.0 (Nordic, September 2008), cited by section.

## Quick rules

- Nordic lists the nRF24 Series as "Not recommended for new designs" and points to nRF52 SoCs. Use nRF24L01+ for repairs, hobby links and low-volume tools; use an nRF52/nRF54 module (same Enhanced ShockBurst on air) for products.
- Channel frequency is 2400 + RF_CH MHz (PS 6.3). RF_CH 0–83 put the channel centre inside the 2400–2483.5 MHz licence-exempt band, but RF_CH 0 and 83 put half the signal outside it; RF_CH 84–125 (2484–2525 MHz) are outside it. "Channel 100–125 to avoid Wi-Fi" is illegal.
- Keep RF_CH 1–82 at 2 Mbps (1–83 at 1 Mbps and 250 kbps) so the occupied bandwidth stays inside the band, and space channels at least 2 MHz apart at 2 Mbps (PS 6.3).
- With Wi-Fi on 1/6/11 and BLE advertising on 2402/2426/2480 MHz, only RF_CH 24, 49, 50, 74–78 and 82 are clear at every data rate (computed): run `nrf24_link.py --data-rate 2M --payload 32 --channel ...` on your plan.
- Supply 1.9–3.6 V. Logic inputs tolerate up to 5.25 V when VDD is 2.7–3.3 V; the supply pin does not (PS 4, 5.6). Never feed VCC from 5 V.
- Put 10–100 µF low-ESR plus 100 nF at the module pins, fed from a regulator with headroom (common practice). Packet loss that changes when you touch the board is a supply or decoupling fault.
- PA/LNA modules draw far more current than the bare chip in TX: give them their own 3.3 V regulator.
- SPI mode 0, MSB first, 10 MHz maximum at 5 pF load and 8 MHz at 10 pF (PS 8.3.2); use 1–4 MHz on jumper wires (common practice). The first byte clocked out of every command is STATUS.
- CE high starts RX (PRX) or sends the TX FIFO (PTX); a TX needs a CE pulse of at least 10 µs. Never stay in TX mode for more than 4 ms (PS 6.1.5, 6.1.6).
- Wait up to 100 ms after power-on (TPOR), 1.5 ms from power-down to standby with a crystal of Ls ≤ 30 mH (up to 4.5 ms at 90 mH), and 130 µs from standby to TX or RX (PS 5.7, 6.1.7).
- Write registers only in power-down or standby (PS 8.3.1).
- Set ARD from the PS: 500 µs when the ACK payload exceeds 5 bytes at 1 Mbps or 15 bytes at 2 Mbps; at 250 kbps 500 µs for an empty ACK and up to 1500 µs for long ACK payloads (PS 7.4.2).
- ACK payloads need DPL (FEATURE EN_DPL and EN_ACK_PAY, DYNPD); NO_ACK packets need EN_DYN_ACK and W_TX_PAYLOAD_NOACK (PS 7.3.3, 7.4.1).
- Pipes 1–5 share the four most significant address bytes and differ in the least significant byte; on a PTX expecting ACKs, RX_ADDR_P0 must equal TX_ADDR (PS 7.6).
- Clear RX_DR, TX_DS and MAX_RT by writing 1 to them; after MAX_RT the payload stays in the TX FIFO (PS 7.8.7, 8.5).
- Treat any module as a possible clone. The Si24R1 has a 3-bit power field: RF24's maximum PA setting gives +7 dBm and 25 mA on it.
- PA modules at 20–27 dBm exceed the EU limits (20 dBm e.i.r.p. and 10 dBm/MHz, EN 300 328). Set the lowest PA level that works.
- A module's FCC/CE grant does not certify your product: you still label, test unintentional emissions, issue the EU declaration and list the Bluetooth product with the SIG.
- New nRF firmware: nRF Connect SDK. Nordic states the nRF5 SDK is in maintenance mode.
- nRF52 / nRF53 / nRF54 modules on a board (families, antenna, supply, certification, SDKs): `peripherals/references/nrf5x-modules.md`.

## 1. nRF24L01+ status and alternatives

| Item | Value | Source |
|---|---|---|
| Nordic status | nRF24 Series marked "Not recommended for new designs" | Nordic nRF24 Series page |
| Nordic's suggested parts | nRF52810, nRF52832, nRF52840 ("Recommended for new designs") | same page |
| On-air compatibility | nRF52/nRF53/nRF54 run Enhanced ShockBurst through the nRF Connect SDK `esb` library, which has an nRF24Lxx-default configuration | `esb.h` in sdk-nrf (section 11) |

Use an nRF24L01+ when the other end is an existing nRF24 device, for a two-board hobby link, or for a wireless debug channel. For anything sold, an nRF52/nRF54 module gives a certified radio, BLE for phones and the same ESB link to legacy nodes.

## 2. How the nRF24L01+ works

- 2.4 GHz GFSK transceiver in a 4 × 4 mm QFN20 with SPI, a packet engine (Enhanced ShockBurst) and three 32-byte FIFO levels each for TX and RX (PS 1.1, 8.4).
- Air data rates 250 kbps, 1 Mbps and 2 Mbps, the same on both ends (PS 6.2). Lower rates give more sensitivity: −94 dBm at 250 kbps, −85 dBm at 1 Mbps, −82 dBm at 2 Mbps (0.1 % BER, PS 5.4).
- Channel: F0 = 2400 + RF_CH MHz over 2400–2525 MHz in 1 MHz steps, 126 channels. The occupied bandwidth is below 1 MHz at 250 kbps and 1 Mbps and below 2 MHz at 2 Mbps; 2 Mbps needs 2 MHz spacing (PS 6.3, 1.1).
- Output power 0, −6, −12 or −18 dBm (RF_PWR, PS 6.5). The "0 dBm" setting may deliver 0 to +4 dBm, with ±4 dB accuracy (PS 5.3).

### 2.1 Pins and their roles (PS 2.2)

| Pin | Type | Role |
|---|---|---|
| CE (1) | digital in | With PRIM_RX = 1, CE high keeps the receiver on; with PRIM_RX = 0, a CE pulse of 10 µs or more sends one FIFO level, CE held high empties the FIFO. Not part of SPI |
| CSN (2) | digital in | SPI chip select, active low; every command starts with a CSN falling edge |
| SCK, MOSI (3, 4) | digital in | SPI clock and data in |
| MISO (5) | digital out | SPI data out, tri-state while CSN is high |
| IRQ (6) | digital out | Active-low interrupt for RX_DR, TX_DS, MAX_RT, each maskable in CONFIG |
| VDD (7, 15, 18), VSS | power | 1.9–3.6 V |
| XC1, XC2 (10, 9) | analog | 16 MHz crystal |
| VDD_PA (11) | power out | 1.8 V output that feeds the PA through the ANT1/ANT2 matching network |
| ANT1, ANT2 (12, 13) | RF | Differential antenna interface |
| IREF (16) | analog | 22 kΩ to ground |
| DVDD (19) | power out | Internal digital supply, decoupling only |

### 2.2 Modes and timing

| Mode (PS 6.1, table 15) | PWR_UP / PRIM_RX / CE | Current (PS 5.1) | Notes |
|---|---|---|---|
| Power down | 0 / – / – | 900 nA | Registers kept, SPI works |
| Standby-I | 1 / – / 0 | 26 µA | Part of the oscillator running |
| Standby-II | 1 / 0 / 1, TX FIFO empty | 320 µA | Next payload loaded starts the PLL and goes out after 130 µs |
| RX | 1 / 1 / 1 | 12.6 mA (250 kbps), 13.1 mA (1 Mbps), 13.5 mA (2 Mbps) | Full RX FIFO: new packets are dropped |
| TX | 1 / 0 / 1 or ≥ 10 µs pulse, data in TX FIFO | 7.0 mA (−18 dBm), 7.5, 9.0, 11.3 mA (0 dBm) | Never more than 4 ms in TX |

Averages during transitions (PS 5.1): 400 µA during the 1.5 ms crystal start-up, 8.0 mA during TX settling, 8.9 mA during RX settling. Use them in battery budgets; a 130 µs settling period costs about as much charge as a short packet.

| Timing | Value |
|---|---|
| Power-on reset TPOR (PS 5.7) | 1–100 ms after VDD reaches 1.9 V |
| Power down → standby Tpd2stby (PS 6.1.7) | 1.5 ms (crystal Ls < 30 mH), 3 ms (60 mH), 4.5 ms (90 mH); 150 µs with an external clock |
| Standby → TX or RX Tstby2a | 130 µs |
| Minimum CE high Thce | 10 µs |
| CE rising edge → CSN low Tpece2csn | 4 µs minimum |

## 3. Enhanced ShockBurst

### 3.1 Packet format (PS 7.3)

| Field | Length | Content |
|---|---|---|
| Preamble | 1 byte | 10101010 if the first address bit is 1, else 01010101 |
| Address | 3, 4 or 5 bytes (SETUP_AW) | Receiver pipe address |
| Packet control field (PCF) | 9 bits | 6-bit payload length (used with DPL; 0 only in an empty ACK), 2-bit PID, 1-bit NO_ACK |
| Payload | 1–32 bytes (0 in an empty ACK) | |
| CRC | 1 or 2 bytes (CRCO) | CRC-8 x⁸ + x² + x + 1, initial 0xFF; CRC-16 x¹⁶ + x¹² + x⁵ + 1, initial 0xFFFF; covers address, PCF and payload. Always on with Enhanced ShockBurst |

The PID increments for each new payload; a PRX that sees the same PID and CRC again discards the copy but still sends the ACK (PS 7.3.3, 7.5.2).

On-air time (PS 7.7, table 19):

T_OA = (8 × (1 + address bytes + payload bytes + CRC bytes) + 9) / air data rate

| Rate | Address | Payload | CRC | T_OA | Empty ACK (computed) |
|---|---|---|---|---|---|
| 1 Mbps | 5 | 15 | 2 | 193 µs | 73 µs |
| 2 Mbps | 5 | 32 | 2 | 164.5 µs | 36.5 µs |
| 250 kbps | 5 | 32 | 2 | 1316 µs | 292 µs |
| 2 Mbps | 3 | 8 | 1 | 56.5 µs | 24.5 µs |

The legacy ShockBurst format (for nRF2401A/nRF24E1-era peers) has no PCF and no ACK: EN_AA = 0x00, ARC = 0, 250 kbps or 1 Mbps, CRC optional (PS 7.9).

### 3.2 Auto-ack and retransmission (PS 7.4, 7.5, 7.8)

- The PTX sends and switches to RX. If no address arrives within 250 µs (500 µs at 250 kbps) it turns RX off, waits in standby-II until ARD has elapsed, goes through TX settling and resends, up to ARC times.
- ARD is the time from the end of a transmitted packet to the start of the retransmission, in 250 µs steps (reset 250 µs). OBSERVE_TX counts retransmissions of the current packet (ARC_CNT) and in total since the last RF_CH write (PLOS_CNT).
- An empty ACK sets TX_DS; an ACK with payload sets TX_DS and RX_DR. When retries run out, MAX_RT is set, the PTX returns to standby-I and the payload stays in the TX FIFO: toggle CE to resend or FLUSH_TX.
- The PRX answers on the address of the pipe that received the packet. Several PTXs to one PRX can use different ARD values so that their retries do not collide twice.

One auto-acknowledged transaction (PS 7.7, table 19):

T_ESB = T_UL + 2 × Tstby2a + T_OA + T_ACK + T_IRQ

T_UL = 8 × payload bytes / SPI clock, Tstby2a = 130 µs, T_ACK uses the T_OA formula with the ACK payload, T_IRQ = 8.2 µs at 1 Mbps and 6.0 µs at 2 Mbps. Example (computed): 1 Mbps, 5-byte address, 15-byte payload, 2-byte CRC, 8 MHz SPI gives 15 + 260 + 193 + 73 + 8.2 = 549.2 µs, about 218 kbit/s of payload.

Minimum ARD (PS 7.4.2 and table 18, 5-byte address):

| Data rate | ARD 250 µs carries | ARD for any ACK payload | 250 kbps steps |
|---|---|---|---|
| 2 Mbps | ACK payload up to 15 bytes | 500 µs | |
| 1 Mbps | ACK payload up to 5 bytes | 500 µs | |
| 250 kbps | not allowed | 1500 µs | 500 µs empty ACK, 750 µs < 8 bytes, 1000 µs < 16, 1250 µs < 24 |

The PS rule behind the table: ARD must never be shorter than the start-up time plus the ACK's air time. Worst case with retries (computed with the script's model): 2 Mbps, 32-byte payload, 2-byte CRC, ARD 500 µs, ARC 15: each failed attempt costs 130 + 164.5 + 500 = 794.5 µs and MAX_RT arrives about 12.7 ms after the start. Size application timeouts from that, not from one T_ESB.

### 3.3 Dynamic payload, ACK payloads, NO_ACK (PS 7.3.3, 7.3.4, 7.4.1, 8.3.1)

| Feature | Settings | Rule |
|---|---|---|
| Static payload | RX_PW_Px = 1–32 on the PRX | Must equal the byte count the PTX writes |
| Dynamic payload length | FEATURE.EN_DPL; DYNPD.DPL_Px on the PRX pipes; DPL_P0 on a PTX sending to a DPL PRX | Read the width with R_RX_PL_WID; above 32 means a corrupt packet: FLUSH_RX |
| ACK payload | FEATURE.EN_ACK_PAY with DPL | PRX preloads W_ACK_PAYLOAD for a pipe; up to three pending; sent with the next ACK on that pipe |
| Packet without ACK | FEATURE.EN_DYN_ACK, W_TX_PAYLOAD_NOACK | NO_ACK set; PTX goes to standby-I after sending, PRX sends no ACK |

A PRX holding ACK payloads for a PTX that has gone away can block its TX FIFO until FLUSH_TX (PS 8.4).

### 3.4 MultiCeiver pipes and addresses (PS 7.6, 7.3.2)

- A PRX listens on six pipes on one channel; CRC, address width, channel and data rate are shared, enable and address are per pipe (EN_RXADDR, RX_ADDR_Px; pipes 0 and 1 are enabled after reset).
- Pipe 0 has its own address; pipes 1–5 share the four most significant bytes and differ in the least significant byte, which must be unique across all six pipes. No two pipes may have the same address.
- Avoid addresses with only one level change (they are detected in noise) and addresses that continue the preamble's alternating pattern (higher packet error rate).
- Reset addresses are RX_ADDR_P0 0xE7E7E7E7E7, RX_ADDR_P1 0xC2C2C2C2C2, P2–P5 0xC3–0xC6 (Si24R1 register map; Nordic's ESB source uses the same values as "nRF24Lxx defaults"). Change them, or every default node hears every other.

### 3.5 Received power detector (PS 6.4)

RPD (register 0x09, bit 0) reads 1 when the channel carries more than −64 dBm. The signal must be present for 40 µs, so the value is valid after 130 + 40 = 170 µs in RX. It latches on a valid packet or when RX ends, and the threshold moves about ±5 dB over temperature. Use it for a channel scan, not as an RSSI. The Si24R1 calls the same bit RSSI and uses −60 dBm.

## 4. SPI commands and registers

SPI (PS 8.2–8.3): commands start with a CSN falling edge; the command byte is MSB first; data bytes go least significant byte first, MSB first within each byte; STATUS shifts out on MISO during the command byte. The PS draws the clock edges only in its timing figures; all common drivers use mode 0 (CPOL 0, CPHA 0; common practice).

| Command (PS table 20) | Byte | Data | Notes |
|---|---|---|---|
| R_REGISTER | 000A AAAA | 1–5 bytes out | A = register address |
| W_REGISTER | 001A AAAA | 1–5 bytes in | Only in power down or standby |
| R_RX_PAYLOAD | 0x61 | 1–32 out | Removes the payload from the FIFO |
| W_TX_PAYLOAD | 0xA0 | 1–32 in | |
| FLUSH_TX | 0xE1 | | |
| FLUSH_RX | 0xE2 | | Not while an ACK is being sent |
| REUSE_TX_PL | 0xE3 | | PTX: resend the last payload until W_TX_PAYLOAD or FLUSH_TX |
| R_RX_PL_WID | 0x60 | 1 out | Width of the top RX payload (needs DPL) |
| W_ACK_PAYLOAD | 1010 1PPP | 1–32 in | PPP = pipe 0–5 (needs EN_ACK_PAY) |
| W_TX_PAYLOAD_NOACK | 0xB0 | 1–32 in | Needs EN_DYN_ACK |
| NOP | 0xFF | | Reads STATUS |

Registers. CONFIG, EN_AA and EN_RXADDR are from the PS register table (9.1). The PS copy read for this file was cut off after EN_RXADDR, so addresses, bit positions and reset values from 0x03 on come from the Si24R1 datasheet's register map (a register-compatible clone) and were checked against the field descriptions in PS sections 6–8; treat bit positions above 0x02 as unverified for the nRF24L01+ itself.

| Addr | Register | Reset | Bits |
|---|---|---|---|
| 0x00 | CONFIG | 0x08 | 6 MASK_RX_DR, 5 MASK_TX_DS, 4 MASK_MAX_RT (1 = kept off the IRQ pin), 3 EN_CRC (forced on if any EN_AA bit is set), 2 CRCO (0 = 1 byte, 1 = 2 bytes), 1 PWR_UP, 0 PRIM_RX (1 = PRX) |
| 0x01 | EN_AA | 0x3F | 5:0 ENAA_P5–P0; 0x00 for ShockBurst compatibility |
| 0x02 | EN_RXADDR | 0x03 | 5:0 ERX_P5–P0 |
| 0x03 | SETUP_AW | 0x03 | 1:0 AW: 01 = 3, 10 = 4, 11 = 5 bytes |
| 0x04 | SETUP_RETR | 0x03 | 7:4 ARD (0000 = 250 µs … 1111 = 4000 µs), 3:0 ARC (0 = off … 15) |
| 0x05 | RF_CH | 0x02 | 6:0 channel; writing it clears PLOS_CNT |
| 0x06 | RF_SETUP | not read (Si24R1: 0x0E) | 7 CONT_WAVE, 5 RF_DR_LOW, 3 RF_DR_HIGH ([LOW, HIGH] 00 = 1 Mbps, 01 = 2 Mbps, 10 = 250 kbps), power field in the low bits: on the nRF24L01+ a 2-bit RF_PWR (11 = 0, 10 = −6, 01 = −12, 00 = −18 dBm, PS table 17) |
| 0x07 | STATUS | 0x0E | 6 RX_DR, 5 TX_DS, 4 MAX_RT (write 1 to clear), 3:1 RX_P_NO (111 = RX FIFO empty), 0 TX_FULL |
| 0x08 | OBSERVE_TX | 0x00 | 7:4 PLOS_CNT, 3:0 ARC_CNT |
| 0x09 | RPD | 0x00 | 0 RPD |
| 0x0A–0x0B | RX_ADDR_P0, P1 | E7…E7, C2…C2 | 3–5 bytes, LSByte first |
| 0x0C–0x0F | RX_ADDR_P2–P5 | C3, C4, C5, C6 | least significant byte only |
| 0x10 | TX_ADDR | E7…E7 | |
| 0x11–0x16 | RX_PW_P0–P5 | 0x00 | 5:0 static width, 0 = pipe not used |
| 0x17 | FIFO_STATUS | 0x11 | 6 TX_REUSE, 5 TX_FULL, 4 TX_EMPTY, 1 RX_FULL, 0 RX_EMPTY |
| 0x1C | DYNPD | 0x00 | 5:0 DPL_P5–P0 |
| 0x1D | FEATURE | 0x00 | 2 EN_DPL, 1 EN_ACK_PAY, 0 EN_DYN_ACK |

Addresses 0x18–0x1B are reserved for test; writing them makes the chip malfunction (PS 9.1). Pipe bits in STATUS change at the IRQ falling edge, so read RX_P_NO after the IRQ, not at the edge (PS 8.5).

## 5. Channels and the legal band

The licence-exempt band is 2400–2483.5 MHz (47 CFR 15.247; ETSI EN 300 328 V2.2.2, clause 1). 2483.5–2500 MHz is a restricted band (47 CFR 15.205(a)), so the top channels need measured band-edge emissions even with the carrier inside.

| RF_CH | Frequency | Verdict (computed from 2400 + RF_CH and the PS 6.3 bandwidths) |
|---|---|---|
| 0 | 2400 MHz | Carrier on the edge, half the signal below it: avoid |
| 1–82 | 2401–2482 MHz | Inside at every data rate |
| 83 | 2483 MHz | Inside at 250 kbps and 1 Mbps; at 2 Mbps the signal reaches 2484 MHz: avoid |
| 84–125 | 2484–2525 MHz | Outside the band: not allowed in the EU or USA |

Neighbours (models and sources in the `nrf24_link.py` docstring):

| Signal | Centre | Width used | nRF24 channels overlapped (computed, all rates) |
|---|---|---|---|
| Wi-Fi channel 1 | 2412 MHz | 22 MHz | 1–23 |
| Wi-Fi channel 6 | 2437 MHz | 22 MHz | 26–48 |
| Wi-Fi channel 11 | 2462 MHz | 22 MHz | 51–73 |
| BLE advertising 37 / 38 / 39 | 2402 / 2426 / 2480 MHz | 2 MHz | 1–3 / 25–27 / 79–81 |

Clear of Wi-Fi 1/6/11 and BLE advertising (computed with `nrf24_link.py`): RF_CH 24, 49, 50, 74–78, 82 and 83 at 250 kbps and 1 Mbps; the same without 83 at 2 Mbps. RF24's default channel 76 is one of them. BLE connections hop over 37 data channels across the whole band, so occasional collisions remain; auto-ack with retries absorbs them. Where Wi-Fi uses other channels, pass `--wifi-channels`.

Power limits. EU (EN 300 328 V2.2.2, non-hopping equipment): 20 dBm e.i.r.p. (clause 4.3.2.2.3) and 10 dBm per MHz power spectral density (clause 4.3.2.3.3). An nRF24 signal is 1–2 MHz wide, so the PSD limit caps it near 10–13 dBm e.i.r.p. (computed). The bare chip is far inside; 20 dBm and 27 dBm PA modules at full power are not. USA: 15.247(b)(3) allows up to 1 W conducted for digital modulation in a certified transmitter, with the PSD and antenna-gain conditions of that section.

## 6. nRF24L01+ modules and clones

| Module type | Example (maker's page) | Chip | RF | Notes |
|---|---|---|---|---|
| 2 × 4 pin, PCB antenna | generic hobby board | nRF24L01+ or clone | 0 dBm | 2.54 mm header |
| 2 × 4 pin with PA | Ebyte E01-ML01DP5 | nRF24L01P | 20 dBm | 2.0–3.6 V; 1 GND, 2 VCC, 3 CE, 4 CSN, 5 SCK, 6 MOSI, 7 MISO, 8 IRQ |
| SMD with PA | Ebyte E01-ML01SP2 | nRF24L01P | 20 dBm | 2.0–3.6 V; 1 VCC, 2 CE, 3 CSN, 4 SCK, 5 MOSI, 6 MISO, 7 IRQ, 8 GND |
| PA + LNA, external antenna | Ebyte E01-2G4M27D | nRF24L01P | 27 dBm | Ebyte quotes 2.4–2.525 GHz: restrict RF_CH yourself |

The 2 × 4 header order above (GND, VCC, CE, CSN, SCK, MOSI, MISO, IRQ) is what Ebyte documents for its DIP module and matches the common hobby boards (common practice); check the silkscreen of each batch. Range claims in listings (1.8 km, 5 km) are line-of-sight figures.

PA/LNA boards:

- A front-end chip (RFX2401C-class) sits between the chip's antenna port and the antenna, switching PA and LNA with the radio state (common practice). Its current was not checked here (unverified: the Skyworks product page did not render its data); budget well over 100 mA in TX and measure.
- Give the module its own LDO and 100 µF plus 100 nF at its pins; keep the antenna clear of the board (common practice).
- Two PA/LNA modules within about a metre overload each other's receivers: test at low PA level first (common practice).
- Unshielded boards pick up MCU noise; many builders add a grounded shield (common practice).

### 6.1 Clones: Si24R1 and remarked parts

Many cheap modules carry an Si24R1 (Nanjing Zhongke Microelectronics) or a part marked "nRF24L01+" that is not Nordic's. The Si24R1 datasheet (Rev 1.2, April 2024) uses the same command set and register names, with these documented differences:

| Item | nRF24L01+ (PS) | Si24R1 (datasheet) | Effect |
|---|---|---|---|
| Power field | 2-bit RF_PWR, −18 to 0 dBm (table 17) | 3-bit RF_PWR (bits 2:0), −12 to +7 dBm | RF24 writes its level to bits 2:1 and `lnaEnable` (default 1) to bit 0 "to support the SI24R1 chip extra bit": RF24_PA_MAX gives 0 dBm on a Nordic part and +7 dBm on an Si24R1; RF24_PA_LOW gives −12 dBm and 0 dBm (computed from the RF24 source and both tables) |
| Max TX current | 11.3 mA at 0 dBm | 25 mA at +7 dBm, 12 mA at 0 dBm | Weak 3.3 V rails brown out with clones at high settings |
| RX current | 12.6–13.5 mA | 14–15 mA | |
| Sensitivity (250k / 1M / 2M) | −94 / −85 / −82 dBm | −96 / −87 / −83 dBm | |
| Power detector | RPD, −64 dBm | "RSSI" bit, −60 dBm | Channel-scan results differ |
| Crystal | 16 MHz ±60 ppm, CL 8–16 pF, ESR ≤ 100 Ω | 16 MHz ±60 ppm, CL 12 pF, ESR ≤ 100 Ω | |
| Frequency range | 2400–2525 MHz | 2400–2525 MHz | Same legal-band limit |

Other differences between Nordic parts and clones (ACK-payload handling, 250 kbps behaviour) are reported by users but not documented by the clone maker (unverified). If two batches behave differently, test each against a Nordic-marked part.

## 7. Power supply and decoupling

| Item | Value | Source |
|---|---|---|
| Supply | 1.9–3.6 V (3.0 V typical) | PS 4 |
| Inputs | VIH 0.7 × VDD to 5.25 V; above 3.6 V on an input, VDD must be 2.7–3.3 V | PS 5.6 |
| Outputs | VOH ≥ VDD − 0.3 V, VOL ≤ 0.3 V at 0.25 mA | PS 5.6 |
| Currents | 11.3 mA TX at 0 dBm, 13.5 mA RX at 2 Mbps, 26 µA standby-I, 900 nA power down | PS 5.1 |
| Module decoupling | 10–100 µF low-ESR (tantalum, polymer or electrolytic) plus 100 nF at the module pins | common practice; RF24 documentation |

Why modules fail on weak rails: the radio pulls its current in steps (settling at 8–9 mA, then TX or RX), and a clone at its top setting draws about twice the Nordic figure. A small LDO with a long thin feed, or a board's 3V3 pin shared with other loads, droops enough to break PLL lock or reset the chip. Symptoms: works on the bench, fails in the box; works when touched; ACKs lost at random. Fix: a dedicated 3.3 V LDO rated well above the peak (300 mA or more for a bare module, more for PA/LNA; common practice), 10–100 µF plus 100 nF at the module, short wide supply and ground wires. Check the current rating of any board's 3V3 pin on its schematic before using it.

## 8. Wiring tables

VCC always comes from 3.3 V. A 5 V AVR may drive CE, CSN, SCK and MOSI directly when the module runs at 2.7–3.3 V (PS 5.6). MISO and IRQ swing only to the module's VDD, so check the 5 V MCU's VIH (ATmega328P: `microcontrollers/references/avr-and-arduino.md`). SPI mode 0, MSB first, at most 10 MHz.

| Module pin | Arduino Uno / Nano (AVR) | ESP32 (VSPI, ESP-IDF SPI3_HOST / Arduino `SPI`) | ESP32-S3 (SPI2 IO_MUX) | STM32F103 (SPI1, HAL) | RP2040 Pico (SPI0) |
|---|---|---|---|---|---|
| VCC | 3.3 V regulator | 3V3 | 3V3 | 3V3 | 3V3(OUT) |
| GND | GND | GND | GND | GND | GND |
| CE | D7 (any GPIO) | GPIO4 (any GPIO) | GPIO4 (any GPIO) | PB0 (any GPIO) | GP20 (any GPIO) |
| CSN | D8 (any GPIO) | GPIO5 (CS0) | GPIO10 (CS0) | PA4 (software NSS) | GP17 (CSn) |
| SCK | D13 (PB5) | GPIO18 | GPIO12 | PA5 | GP18 |
| MOSI | D11 (PB3) | GPIO23 | GPIO11 | PA7 | GP19 (TX) |
| MISO | D12 (PB4) | GPIO19 | GPIO13 | PA6 | GP16 (RX) |
| IRQ (optional) | D2 (INT0) | GPIO27 (any input) | GPIO5 (any input) | PB1 (EXTI) | GP21 (any GPIO) |

Notes per platform:

- AVR: keep D10 (SS) an output or the SPI peripheral can fall into slave mode; RF24 examples use CE 7, CSN 8 (common practice).
- ESP32: GPIO18/19/23/5 are SPI3's IO_MUX pins; other pins go through the GPIO matrix, which limits the clock to 40 MHz, far above the nRF24's 10 MHz (ESP-IDF SPI master guide). GPIO5 is a strapping pin that wants a high level at reset (`microcontrollers/references/esp-family.md` section 3); CSN idles high and the nRF24 never drives it, so the use is safe (common practice).
- ESP32-S3: GPIO10/11/12/13 are SPI2's IO_MUX pins (ESP-IDF); any free pins work through the matrix at 10 MHz. Keep CE off the strapping pins GPIO0, 3, 45, 46.
- STM32F103: PA4–PA7 are SPI1's default pins (remap: PA15, PB3, PB4, PB5; DS5319 table 5). HAL: `SPI_POLARITY_LOW`, `SPI_PHASE_1EDGE`, `SPI_FIRSTBIT_MSB`, software NSS, a prescaler that keeps SCK at or below 8 MHz (for example 72 MHz / 16 = 4.5 MHz, computed for a 72 MHz SPI1 clock).
- RP2040: GP16–19 are the Pico SDK default SPI0 pins (`PICO_DEFAULT_SPI_*` in `pico.h`); `spi_init(spi0, 8000000)` and `spi_set_format(spi0, 8, SPI_CPOL_0, SPI_CPHA_0, SPI_MSB_FIRST)`.

## 9. PCB layout

### 9.1 Placing a module

- PCB-antenna modules: antenna over the board edge or over a copper-free area on all layers, nothing metal within about 15 mm (common practice, as for other 2.4 GHz modules in `peripherals/references/communication-modules.md` section 15).
- Module ground pins onto a solid plane with several vias; route SPI on the side away from the antenna; no switching regulators, crystals or clock lines under the module or beside the antenna (common practice).
- Bulk capacitor within a few mm of the module's VCC pin, not at the regulator.
- Socketed 2 × 4 modules on jumper wires add tens of pF to SCK and MISO (common practice); the PS allows only 8 MHz at 10 pF and 4–5 MHz at 50–100 pF (PS 8.3.2), so run 1–4 MHz on wires.

### 9.2 Chip-down nRF24L01+ (QFN20, 4 × 4 mm)

Copy the PS application example (chapter 11: schematic, parts list and PCB layout) exactly, including the stackup and the placement of the matching parts. The matching values hold only for that geometry; a copied schematic on a different layout is a new RF design that needs a network analyser and full radio certification. Essentials:

- Crystal (PS 5.5): 16 MHz, ±60 ppm total (initial, temperature, ageing, loading), CL 8–16 pF (12 pF typical), C0 1.5–7.0 pF, ESR ≤ 100 Ω, Ls ≤ 30 mH (higher Ls lengthens start-up).
- IREF: 22 kΩ to ground (PS 2.2).
- VDD_PA is a 1.8 V output that must connect to ANT1/ANT2 through the reference network; the network converts the differential port to a single-ended 50 Ω feed (PS 2.2).
- DVDD and each VDD pin get the reference decoupling parts placed next to the pin with a short via to ground (values in PS chapter 11; not reproduced here: unverified, the PS copy read ended at the register map).
- Exposed pad soldered to ground with vias; continuous ground under the RF section.

## 10. nRF24L01+ firmware

### 10.1 RF24 library (Arduino, Linux, Pico SDK)

RF24 by TMRh20 and contributors is the maintained library (v1.6.x in October 2026). Since v1.5 the TX address is set with `stopListening(address)`; `openWritingPipe()` is deprecated, and `maskIRQ()`/`whatHappened()` are replaced by `setStatusFlags()`/`clearStatusFlags()`. Use byte-array addresses, not `uint64_t`. Defaults set by `begin()` (RF24 source): 1 Mbps, 16-bit CRC, channel 76, static 32-byte payload, DPL off, auto-ack on all pipes, `setRetries(5, 15)` (ARD 1500 µs, ARC 15). Match these on any non-RF24 peer.

```cpp
#include <SPI.h>
#include <RF24.h>

RF24 radio(7, 8);                        // CE, CSN
const uint8_t addr[5] = {0x3A, 0x91, 0x5C, 0xE2, 0x47};

void setup() {
  if (!radio.begin()) { while (1) {} }  // false: no SPI answer, check wiring and 3.3 V
  radio.setChannel(76);                  // 2476 MHz: in band, clear of Wi-Fi 1/6/11
  radio.setDataRate(RF24_1MBPS);
  radio.setPALevel(RF24_PA_LOW);         // raise only after the link works
  radio.setRetries(2, 15);               // ARD (2 + 1) x 250 = 750 us, ARC 15
  radio.setPayloadSize(8);
  radio.stopListening(addr);             // TX mode with this TX address (v1.5+)
}

void loop() {
  uint8_t msg[8] = {0};
  bool ok = radio.write(msg, sizeof msg);   // blocks until ACK or MAX_RT
  (void)ok;
  delay(100);
}
```

The receiver calls `openReadingPipe(1, addr)`, `startListening()`, then `available()` and `read()`. Report a missing radio at start-up with `isChipConnected()`; `isPVariant()` tells an nRF24L01+ from the older nRF24L01.

### 10.2 Bare-metal driver sketch (C, any MCU)

Your platform supplies `spi_xfer()`, `csn()`, `ce()`, `delay_us()` and `delay_ms()`. Register addresses above 0x02 follow the map in section 4.

```c
#include <stdint.h>
#include <stdbool.h>

#define R_REG 0x00u
#define W_REG 0x20u
#define R_RX_PAYLOAD 0x61u
#define W_TX_PAYLOAD 0xA0u
#define FLUSH_TX 0xE1u
#define FLUSH_RX 0xE2u
#define NOP 0xFFu
enum { CONFIG = 0x00, EN_AA = 0x01, EN_RXADDR = 0x02, SETUP_AW = 0x03, SETUP_RETR = 0x04,
       RF_CH = 0x05, RF_SETUP = 0x06, STATUS = 0x07, RX_ADDR_P0 = 0x0A, TX_ADDR = 0x10,
       RX_PW_P0 = 0x11 };
#define RX_DR  (1u << 6)
#define TX_DS  (1u << 5)
#define MAX_RT (1u << 4)

extern uint8_t spi_xfer(uint8_t b);     /* mode 0, <= 8 MHz on a module */
extern void csn(int level), ce(int level), delay_us(uint32_t), delay_ms(uint32_t);

static uint8_t cmd(uint8_t c, const uint8_t *tx, uint8_t *rx, uint8_t n) {
  csn(0);
  uint8_t status = spi_xfer(c);         /* STATUS comes back with the command */
  for (uint8_t i = 0; i < n; i++) {
    uint8_t v = spi_xfer(tx ? tx[i] : NOP);
    if (rx) rx[i] = v;
  }
  csn(1);
  return status;
}
static void wr(uint8_t reg, uint8_t v) { cmd(W_REG | reg, &v, 0, 1); }
static uint8_t rd(uint8_t reg) { uint8_t v; cmd(R_REG | reg, 0, &v, 1); return v; }

bool nrf_init(const uint8_t addr[5], uint8_t channel, uint8_t payload_len, bool prx) {
  ce(0);
  delay_ms(100);                          /* TPOR up to 100 ms */
  wr(SETUP_AW, 0x03);                     /* 5-byte address */
  if (rd(SETUP_AW) != 0x03) return false; /* no chip or SPI fault */
  wr(EN_AA, 0x01);                        /* auto-ack on pipe 0 */
  wr(EN_RXADDR, 0x01);
  wr(SETUP_RETR, (1u << 4) | 15u);        /* ARD 500 us, ARC 15 */
  wr(RF_CH, channel);                     /* 1..82 */
  wr(RF_SETUP, 0x06);                     /* 1 Mbps, RF_PWR = 11 (0 dBm on nRF24L01+) */
  cmd(W_REG | TX_ADDR, addr, 0, 5);       /* LSByte first */
  cmd(W_REG | RX_ADDR_P0, addr, 0, 5);    /* PTX: ACK arrives on pipe 0 */
  wr(RX_PW_P0, payload_len);              /* static width, 1..32 */
  cmd(FLUSH_TX, 0, 0, 0);
  cmd(FLUSH_RX, 0, 0, 0);
  wr(STATUS, RX_DR | TX_DS | MAX_RT);     /* write 1 to clear */
  wr(CONFIG, prx ? 0x0Fu : 0x0Eu);        /* EN_CRC, 2-byte CRC, PWR_UP, PRIM_RX */
  delay_ms(5);                            /* Tpd2stby: 1.5 ms, up to 4.5 ms at high Ls */
  if (prx) ce(1);                         /* PRX listens while CE is high */
  return true;
}

/* PTX: send one packet, wait for the active-low IRQ. */
bool nrf_send(const uint8_t *data, uint8_t len, bool (*irq_low)(void), uint32_t timeout_us) {
  cmd(W_TX_PAYLOAD, data, 0, len);
  ce(1);
  delay_us(15);                           /* CE pulse >= 10 us sends one FIFO level */
  ce(0);
  while (!irq_low()) {                    /* timeout > MAX_RT time from nrf24_link.py */
    if (timeout_us-- == 0) return false;
    delay_us(1);
  }
  uint8_t s = cmd(NOP, 0, 0, 0);
  wr(STATUS, TX_DS | MAX_RT);
  if (s & MAX_RT) { cmd(FLUSH_TX, 0, 0, 0); return false; }
  return (s & TX_DS) != 0;
}

/* PRX: on IRQ (or by polling) fetch one payload of the static width. */
uint8_t nrf_receive(uint8_t *buf, uint8_t len) {
  if (!(cmd(NOP, 0, 0, 0) & RX_DR)) return 0;
  cmd(R_RX_PAYLOAD, 0, buf, len);
  wr(STATUS, RX_DR);
  return len;
}
```

In an interrupt-driven design the ISR only records the event and a task does the SPI work, because the bus may be busy when the IRQ fires (common practice).

## 11. Interop with nRF52 / nRF53 / nRF54 (Enhanced ShockBurst)

The nRF Connect SDK `esb` library (`include/esb.h`, `subsys/esb`) runs the same protocol on nRF52, nRF53 and nRF54 radios. Settings for an nRF24L01+ peer:

| Setting | For an nRF24L01+ peer | Notes from `esb.h`, `esb.c`, Kconfig |
|---|---|---|
| Start from | `ESB_LEGACY_CONFIG` ("identical to nRF24Lxx defaults": fixed payload, 8-bit CRC) or `ESB_DEFAULT_CONFIG` (DPL, 16-bit CRC) | Match the nRF24 side: DPL on both or neither, same CRC length. An RF24 peer at its defaults needs `ESB_PROTOCOL_ESB`, `payload_length = 32`, `ESB_CRC_16BIT`, `ESB_BITRATE_1MBPS`, channel 76 |
| `protocol` | `ESB_PROTOCOL_ESB` (fixed, `payload_length` = RX_PW) or `ESB_PROTOCOL_ESB_DPL` | `selective_auto_ack` is always off with fixed length |
| `bitrate` | `ESB_BITRATE_1MBPS` or `ESB_BITRATE_2MBPS` | `ESB_BITRATE_250KBPS` exists only on radios that define that mode; the BLE and 4 Mbps modes are not nRF24 modes |
| `crc` | `ESB_CRC_8BIT` or `ESB_CRC_16BIT` | Same as CRCO |
| `use_fast_ramp_up` | `false` | The 40 µs ramp-up works only between nRF52/nRF53 devices; nRF24L parts have a fixed 130 µs |
| `retransmit_delay`, `retransmit_count` | Like ARD and ARC | ESB defaults 600 µs and 3 |
| `CONFIG_ESB_MAX_PAYLOAD_LENGTH` | 32 or less | Above 32 the library uses an 8-bit length field that an nRF24L01+ cannot parse |
| Channel | `esb_set_rf_channel()` 0–100, 2400 + channel MHz | Keep 1–82 |
| Addresses | `esb_set_address_length()`, `esb_set_base_address_0/1()`, `esb_set_prefixes()` | Pipes 1–7 share base address 1 and differ in a prefix byte, as nRF24 pipes 1–5 differ in the LSByte; the library converts base addresses "from nRF24L format" |
| Per-packet no-ACK | `esb_payload.noack` with `selective_auto_ack = true` | The library inverts the bit on air to match the nRF24 NO_ACK flag |

Check the address byte order with an asymmetric address on both ends before trusting a symmetric default such as E7E7E7E7E7 (common practice). ESB's own defaults (`esb.c`) are the nRF24 reset addresses and channel 2: change both. For star networks with channel hopping, Nordic's Gazell (nrfxlib `gzll`: 8 pipes, 32-byte payloads, default channel table 4, 25, 42, 63, 77) is the layer above, but it talks only to Gazell.

## 12. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `begin()` fails, registers read 0x00 or 0xFF | SPI wiring, no 3.3 V, CSN not toggling, SPI mode | Measure VCC at the module, use mode 0, write SETUP_AW and read it back |
| Works on USB, fails on battery or in the box | Supply droop during settling and TX/RX | Dedicated LDO, 10–100 µF + 100 nF at the module |
| `write()` returns false but the receiver gets data | ACK lost: ARD too short for the ACK payload, RX_ADDR_P0 ≠ TX_ADDR, CRC or DPL mismatch | PS ARD table (`nrf24_link.py`), pipe 0 address, match CRC and DPL |
| Nothing received | Address byte order, RX_PW mismatch, different rate or channel | Dump both register sets (`printPrettyDetails()`) and compare |
| SPI errors at 8–10 MHz on wires | Wire capacitance above the PS load conditions | 1–4 MHz, shorter wires |
| Range of 1–2 m | Clone power mapping, PA module next to another, covered antenna | Lower PA level, separate the boards, clear the antenna |
| Link fails when Wi-Fi is busy | Channel inside a Wi-Fi channel | Move to a clear channel (section 5) |
| TX stops after a failure | MAX_RT not cleared | Write 1 to MAX_RT, then FLUSH_TX or resend |
| PRX stops sending ACK payloads | ACK payloads queued for a PTX that left fill the TX FIFO | FLUSH_TX on the PRX |
| R_RX_PL_WID above 32 | Corrupt DPL packet | FLUSH_RX (PS 7.3.4) |
| Two module batches behave differently | Si24R1 or remarked die | Test each batch against a Nordic part; check power mapping |
| nRF52 ESB and nRF24 do not talk | Fast ramp-up on, payload length > 32 configured, CRC/DPL/rate mismatch | `use_fast_ramp_up = false`, `CONFIG_ESB_MAX_PAYLOAD_LENGTH` ≤ 32, match settings |
| nRF52 module never starts the radio | Firmware expects a 32.768 kHz crystal that is not fitted | Match the LFCLK source (`microcontrollers/references/nrf52-nrf54.md` section 4.2) |
| nRF52840 module I/O at 1.8 V | High-voltage mode with REGOUT0 at its default | Program UICR.REGOUT0 (`microcontrollers/references/nrf52-nrf54.md` section 3.2) |
| Module range poor in the enclosure | Keep-out violated, ground pour or metal near the antenna | Follow the module drawing; move batteries and metal away |

## Corrections to common advice

- "Use channels 100–125 to get away from Wi-Fi." Wrong: F0 = 2400 + RF_CH MHz (PS 6.3), so 100–125 is 2500–2525 MHz, outside the 2400–2483.5 MHz band (47 CFR 15.247; EN 300 328) and above the 2483.5–2500 MHz restricted band (47 CFR 15.205). Use RF_CH 1–82 and the gaps between Wi-Fi channels.
- "The nRF24L01+ is 5 V tolerant, so power it from 5 V." Wrong: the inputs tolerate up to 5.25 V when VDD is 2.7–3.3 V; the supply range is 1.9–3.6 V (PS 4, 5.6).
- "SPI runs at 10 MHz." Only at 5 pF load; the PS gives 8 MHz at 10 pF and 4–5 MHz at 50–100 pF (PS 8.3.2).
- "A 10 µF capacitor always fixes it." Partly: it helps only next to the module and with a regulator that can deliver the peak; clones and PA/LNA modules need a dedicated regulator (common practice).
- "ARD 250 µs is fine for everything." Wrong with ACK payloads above 5 bytes at 1 Mbps or 15 bytes at 2 Mbps, and always wrong at 250 kbps (PS 7.4.2).
- "Power-up takes 1.5 ms." Only with a crystal of Ls < 30 mH; up to 4.5 ms at 90 mH, and power-on reset alone can take 100 ms (PS 5.7, 6.1.7).
- "250 kbps always gives more range." The sensitivity gain is real (−94 against −85 dBm, PS 5.4), but packets are four times longer, ARD must be 500 µs or more, and collisions rise.
- "The 100 mW PA module is legal because it is on sale." Not in the EU at full power: EN 300 328 V2.2.2 sets 20 dBm e.i.r.p. and 10 dBm/MHz (computed against a 1–2 MHz wide signal).
- "nRF24 and nRF52 ESB are not compatible." They are with matching settings: `ESB_LEGACY_CONFIG` or matching DPL/CRC, `use_fast_ramp_up = false`, payloads of 32 bytes or less (`esb.h`, `esb.c`).
- "A certified module means no testing." Wrong: the host still needs labelling, unintentional-emission testing, the EU declaration and SIG listing (`pcb-design/references/compliance-ce-fcc.md` section 7).

## Sources

- https://www.nordicsemi.com/Products/nRF24-series (nRF24 Series status and suggested parts)
- https://cdn.sparkfun.com/assets/3/d/8/5/1/nRF24L01P_Product_Specification_1_0.pdf (nRF24L01+ PS v1.0; distributor copy: Nordic's nRF24 page links no PS and docs.nordicsemi.com refuses automated reading. The text extraction ended at the register map entry EN_RXADDR, so chapter 9 beyond 0x02, chapters 10–11 and the appendices were not read)
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/include/esb.h
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/subsys/esb/esb.c
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/subsys/esb/Kconfig
- https://raw.githubusercontent.com/nrfconnect/sdk-nrfxlib/main/gzll/include/nrf_gzll.h
- https://raw.githubusercontent.com/nrfconnect/sdk-nrfxlib/main/gzll/include/nrf_gzll_constants.h
- https://nrf24.github.io/RF24/classRF24.html
- https://nrf24.github.io/RF24/md_docs_2migration.html
- https://raw.githubusercontent.com/nRF24/RF24/master/RF24.cpp (begin() defaults, setPALevel bit mapping)
- https://www.lcsc.com/product-detail/C14436.html (Si24R1; datasheet linked from this page, used because the maker publishes none of its own that could be found)
- https://datasheet.lcsc.com/datasheet/pdf/be794b55cdcca6c6b9038ef8f521b6e9.pdf?productCode=C14436 (Si24R1 datasheet Rev 1.2)
- https://www.cdebyte.com/products/E01-ML01DP5/2
- https://www.cdebyte.com/products/E01-ML01SP2/2
- https://www.cdebyte.com/products/E01-2G4M27D
- https://www.nordicsemi.com/Products/nRF52840
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/subject-group-ECFR2f2e5828339709e/section-15.247
- https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.205
- https://www.etsi.org/deliver/etsi_en/300300_300399/300328/02.02.02_60/en_300328v020202p.pdf
- https://www.bluetooth.com/wp-content/uploads/2022/05/the-bluetooth-le-primer-v1.2.0.pdf
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/subsys/bluetooth/controller/ll_sw/nordic/lll/lll.c (channels 37/38/39 at 2402/2426/2480 MHz)
- https://raw.githubusercontent.com/torvalds/linux/master/net/wireless/util.c (Wi-Fi channel n at 2407 + 5n MHz)
- https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/spi_master.html
- https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html
- https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/boards/include/boards/pico.h
