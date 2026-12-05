# LPWAN and cellular IoT

Use this file to choose between LoRaWAN, NB-IoT, LTE-M, LTE Cat-1, Sigfox and Wi-Fi HaLow, to compute LoRa time on air and the airtime budgets that follow from it (EU868 duty cycle, US915 dwell time, The Things Network fair use), to run LoRaWAN devices correctly (classes, ADR, OTAA, frame counters), and to plan NB-IoT / LTE-M devices (PSM, eDRX, modem choice, certification, battery budget). Elsewhere: protocol choice, power budgets and store-and-forward in `iot-systems/references/iot-architecture.md`; identity, provisioning and EU cybersecurity rules in `iot-systems/references/security-and-provisioning.md`; fleet OTA rollout in `iot-systems/references/fleet-ota-and-backend.md`; LoRa chips, modules, frequency-plan table, cellular modules, supply design and SIM circuits in `peripherals/references/communication-modules.md` (sections 5 and 8); antennas and radio certification of the host in the same file (sections 15 and 16); CoAP and LwM2M, the usual protocols on NB-IoT, in `iot-systems/references/coap-lwm2m.md`; MQTT over cellular in `iot-systems/references/mqtt.md`; battery chemistry and power budgets in `electronics-fundamentals/references/power-and-batteries.md`; persisting frame counters without wearing out flash in `embedded-firmware/references/persistence-and-power-fail.md`; signed firmware images in `embedded-firmware/references/mcuboot-and-secure-ota.md`. The script `iot-systems/scripts/lorawan_airtime.py` computes time on air and checks the budgets.

## Quick rules

- Compute time on air before choosing the spreading factor, payload and report interval: `lorawan_airtime.py --region EU868 --dr 0 --app-payload 20 --interval 900 --ttn`.
- LoRaWAN adds 13 bytes to every uplink (MHDR, DevAddr, FCtrl, FCnt, FPort, MIC) before any MAC options. A 10-byte reading is a 23-byte frame.
- EU868: 1 % duty cycle in the LoRaWAN default sub-band, which is 36 s of airtime per hour per sub-band. At SF12 a 23-byte frame takes 1.48 s, so at most 24 per hour.
- US915: each uplink on a 125 kHz channel must be at most 400 ms on air (FCC 15.247 dwell time). DR0 (SF10) allows 11 application bytes; 12 bytes already take 412 ms.
- The Things Network (community network): 30 s of uplink airtime and 10 downlinks per device per day. That is 80 reports of 10 bytes per day at SF10, 20 at SF12.
- Use OTAA, never ABP, for products. Persist the frame counters and the DevNonce in non-volatile memory; LoRaWAN 1.0.4 requires counters that never reset and a DevNonce that only increases.
- Enable ADR for devices that do not move; fix the data rate (or use network-managed defaults) for devices that move.
- Use Class A unless the device is mains powered (Class C) or needs scheduled downlinks with bounded latency (Class B).
- Avoid confirmed uplinks and downlinks except for rare, important messages: every confirmation is a gateway transmission that counts against the gateway's own duty cycle.
- NB-IoT and LTE-M: request PSM and eDRX timers from the network, but read back what it granted (`AT+CPSMS?`, `AT+CEDRXRDP`); networks often refuse or shorten them.
- Size the battery from a measured energy per report (attach or resume, send, wait, release) times reports per day plus the PSM floor, not from the datasheet sleep current alone.
- Prefer a modem module that is already certified (regulatory, GCF and/or PTCRB, and the target operators); certification of the end device still has to be planned with the operator.
- Check network coverage for the exact technology (NB-IoT or LTE-M, band, roaming) at the deployment sites before committing; availability differs by operator and country.
- Sigfox now runs as "Sigfox 0G" under UnaBiz (owner since April 2022); confirm coverage and the operator in each target country before designing it in.
- Firmware updates over LoRaWAN take hours and need multicast and fragmentation; over NB-IoT plan for minutes per hundred kilobytes. Always verify a signature on the image.

## 1. Which technology

| Criterion | LoRaWAN | NB-IoT | LTE-M | LTE Cat-1 / 1bis | Sigfox 0G | Wi-Fi HaLow |
|---|---|---|---|---|---|---|
| Spectrum | Licence-free sub-GHz (EU868, US915, AS923...) | Licensed LTE bands | Licensed LTE bands | Licensed LTE bands | Licence-free sub-GHz | Licence-free sub-GHz |
| Infrastructure | Own gateway, community network (TTN) or operator | Operator | Operator | Operator | UnaBiz / partner operators | Own access point |
| Data per message | 11 to 222 bytes per uplink (by data rate) | Hundreds of bytes to kilobytes | Kilobytes to megabytes | Megabytes | 12 bytes (common practice) | Like Wi-Fi |
| Typical latency | Seconds; downlink only after an uplink (Class A) | Seconds; reachable in eDRX/PSM windows | Sub-second to seconds | Sub-second | Seconds; very limited downlink | Milliseconds |
| Mobility | Works, ADR off | Limited (idle-mode reselection) | Handover in connected mode | Full | Works | Fixed sites |
| Power | Lowest for small, infrequent data | Very low with PSM | Low with PSM/eDRX | Higher; no PSM on most modules | Very low | Low with sleep modes, higher than LoRa |
| Recurring cost | None on own network | SIM subscription | SIM subscription | SIM subscription | Subscription | None |
| Firmware updates | Hard (multicast, fragmentation, hours) | Feasible (minutes) | Easy | Easy | Not feasible | Easy |
| Best for | Meters, sensors, agriculture, private campus networks | Static meters and sensors in deep indoor coverage | Trackers, wearables, alarm panels, anything that moves or needs OTA | Gateways, POS terminals, video-free telemetry with 2G fallback | Ultra-simple trackers where coverage exists | Cameras and sensors on a campus beyond Wi-Fi range |

Rules of thumb:

- Under about 50 bytes a few times an hour, no operator, your own sites: LoRaWAN.
- Battery device on an operator network: LTE-M if it moves, needs OTA or sends more than a few hundred bytes; NB-IoT for static devices in deep indoor locations (basements, meter cabinets) where it is deployed.
- Mains-powered gateway or terminal on cellular: LTE Cat-1 or Cat-1 bis (module list in `peripherals/references/communication-modules.md` section 8.2).
- Video or interactive use: none of these; use Wi-Fi, Ethernet or LTE Cat-4 and above.

## 2. LoRa physical layer

Parameters:

- **Spreading factor (SF7 to SF12 in LoRaWAN):** each step doubles the symbol time and roughly doubles the time on air; it buys about 2.5 dB of sensitivity per step (AN1200.13 lists -124 dBm at SF8, -129 dBm at SF10, -134 dBm at SF12 with 250 kHz).
- **Bandwidth (125, 250, 500 kHz):** doubling it halves the time on air and costs about 3 dB of sensitivity (AN1200.13: SF10 -132, -129, -126 dBm at 125, 250, 500 kHz).
- **Coding rate (4/5 to 4/8):** forward error correction; LoRaWAN uses 4/5.
- **Low-data-rate optimisation (LDRO):** tolerates reference-frequency drift over long packets. AN1200.13 applies it at 125 kHz for SF11 and SF12; Semtech's SX127x datasheets tie it to symbol times above 16 ms, which also covers SF12 at 250 kHz (datasheet wording not re-checked for this revision). Both ends must use the same setting; LoRaWAN sets it for SF11/SF12 at 125 kHz.
- **Preamble:** 8 symbols in LoRaWAN, plus 4.25 symbols of sync.
- **Header and CRC:** LoRaWAN uplinks use explicit header and payload CRC; downlinks have no payload CRC.

LoRa Alliance Regional Parameters RP2-1.0.5 (announced November 2025, per press coverage) adds SF5 and SF6 data rates for SX126x-class radios. `lorawan_airtime.py` covers SF7 to SF12 only: SF5 and SF6 use a different symbol count.

## 3. Time on air

Formula (Semtech AN1200.13 and the SX1272/SX1276 datasheets):

```text
Tsym       = 2^SF / BW
Tpreamble  = (n_preamble + 4.25) x Tsym
n_payload  = 8 + max( ceil( (8 PL - 4 SF + 28 + 16 CRC - 20 IH) / (4 (SF - 2 DE)) ) x (CR + 4), 0 )
ToA        = Tpreamble + n_payload x Tsym

PL  payload bytes (the whole LoRaWAN frame)     CRC 1 = payload CRC on
IH  1 = implicit header, 0 = explicit           DE  1 = LDRO on
CR  1..4 for coding rate 4/5..4/8               BW  in Hz
```

Worked example: EU868 DR2 (SF10, 125 kHz, CR 4/5), 8-symbol preamble, explicit header, CRC on, 10-byte application payload, so PL = 23:

```text
Tsym      = 1024 / 125000 = 8.192 ms
Tpreamble = (8 + 4.25) x 8.192 = 100.352 ms
numerator = 8 x 23 - 4 x 10 + 28 + 16 - 0 = 188;  denominator = 4 x 10 = 40
n_payload = 8 + ceil(188 / 40) x 5 = 8 + 5 x 5 = 33 symbols
ToA       = 100.352 + 33 x 8.192 = 370.69 ms
1 % duty cycle -> at least 37.1 s between uplinks (97 per hour)
TTN 30 s/day   -> at most 80 uplinks per day (one every 18 min)
```

The payload symbol count moves in blocks of (CR + 4) symbols, so ToA is a staircase in PL: at SF12, 23-byte and 25-byte frames take the same 1482.8 ms; at SF10, 25 bytes takes 411.6 ms against 370.7 ms for 23 or 24 bytes.

Published check values (AN1200.13 rev 1, July 2013, CR 4/6, 10-byte payload): SF10 at 125/250/500 kHz is 264.2/132.1/66 ms; at 250 kHz, SF12 528.4 ms and SF8 39.2 ms; SF10/250 kHz at CR 4/5 and 4/8 is 123.9 and 148.5 ms. The note does not state preamble and header settings; the values match an 8-symbol preamble with implicit header plus CRC (or explicit header without CRC). The script's tests reproduce all seven.

Time on air for LoRaWAN uplinks at 125 kHz, CR 4/5 (computed with the script; 1 % column is the minimum interval between uplinks):

| Data rate (EU868) | 10-byte app (23-byte frame) | 20-byte app (33) | 51-byte app (64) | Min interval at 1 %, 20 bytes | TTN uplinks/day, 20 bytes |
|---|---|---|---|---|---|
| DR5 SF7 | 61.7 ms | 71.9 ms | 118.0 ms | 7.2 s | 417 |
| DR4 SF8 | 113.2 ms | 133.6 ms | 215.6 ms | 13.4 s | 224 |
| DR3 SF9 | 205.8 ms | 246.8 ms | 390.1 ms | 24.7 s | 121 |
| DR2 SF10 | 370.7 ms | 452.6 ms | 698.4 ms | 45.3 s | 66 |
| DR1 SF11 | 823.3 ms | 987.1 ms | 1560.6 ms | 98.7 s | 30 |
| DR0 SF12 | 1482.8 ms | 1810.4 ms | 2793.5 ms | 181.0 s | 16 |

```sh
python3 scripts/lorawan_airtime.py --region EU868 --dr 2 --app-payload 10 --interval 300 --ttn
python3 scripts/lorawan_airtime.py --region US915 --dr 0 --app-payload 12      # fails the 400 ms dwell
python3 scripts/lorawan_airtime.py --table --app-payload 20 --json
```

## 4. LoRaWAN

Architecture: end devices transmit; any gateway in range forwards to the network server (TTN, ChirpStack, an operator), which de-duplicates, handles MAC commands and ADR, and passes application data to the application server; the join server holds root keys for OTAA.

Specification versions: LoRaWAN L2 1.0.4 (TS001-1.0.4, October 2020) is the version most new devices implement; LoRaWAN 1.1 (2017) adds separate network and application key hierarchies but has less network-server support. Regional parameters live in a separate document (RP002 / RP2, latest RP2-1.0.5).

### 4.1 Device classes

| Class | Receive behaviour | Power | Use |
|---|---|---|---|
| A | Two short receive windows after each uplink (RX1 after RECEIVE_DELAY1, 1 s by default; RX2 one second later) | Lowest | Sensors, meters: the default |
| B | Class A plus scheduled ping slots, synchronised by gateway beacons every 128 s | Medium; needs beacon-capable gateways | Actuators that need downlinks within a bounded time without Class C power |
| C | Receives continuously except while transmitting | Tens of mA continuously | Mains-powered actuators, street lights |

A server can reach a Class A device only right after it transmits. If a command must reach a device within 10 minutes, the device must uplink at least every 10 minutes, or use Class B or C.

### 4.2 Activation: OTAA, not ABP

- **OTAA** (over-the-air activation): the device sends a Join-Request with JoinEUI, DevEUI and a DevNonce; the network answers with a Join-Accept, and both derive fresh session keys. New keys after each join, network can be changed, counters start fresh.
- **ABP** (activation by personalisation): session keys and DevAddr are programmed at the factory. No join traffic, but the keys never change, and a device whose frame counter resets after a reboot is ignored by the network (its frames look like replays).
- LoRaWAN 1.0.4 changes (TTN summary): the DevNonce must increase monotonically instead of being random; frame counters are 32 bits and must be kept in persistent memory; ABP frame counters must never be reset during the device's lifetime; AppEUI/AppNonce are renamed JoinEUI/JoinNonce.
- Consequence: store the DevNonce and the uplink frame counter in non-volatile memory. A device that forgets its DevNonce after a battery change will have its Join-Requests rejected as replays.
- Flash wear: writing the counter after every uplink wears internal flash. Write it every N uplinks and, after a reboot, add N to the stored value (skipping counter values is allowed; reusing them is not), or keep it in FRAM (`embedded-firmware/references/persistence-and-power-fail.md`).
- Join retries: randomise the delay and back off; the specification limits how much airtime join retries may use, and a fleet re-joining in lockstep after a power cut overloads gateways.

### 4.3 Adaptive data rate (ADR)

The network server watches the signal-to-noise margin of recent uplinks and sends LinkADRReq to move the device to a faster data rate and lower transmit power when the margin allows. The device, in turn, sets ADRACKReq when it has heard no downlink for ADR_ACK_LIMIT uplinks. If nothing arrives within ADR_ACK_DELAY more uplinks it returns to its default transmit power, and after each further ADR_ACK_DELAY uplinks it steps its data rate down one step (more range); at the lowest data rate it re-enables the default channels. Defaults are 64 and 32 (Semtech's LoRaMac-node reference stack: common regional defaults in `RegionCommon.h`, backoff in `LoRaMacAdr.c`; the LoRa Alliance PDFs refuse automated fetches).

- Enable ADR for static devices; it saves the most airtime and battery across the fleet.
- Disable it, or use a conservative fixed data rate, for devices that move: the margin measured at one place is wrong at the next.
- Size the battery for the worst-placed device's data rate (often SF12), not the average.

### 4.4 Payload sizes

Maximum application payload N without FOpts (TTN regional-parameter pages, reproducing RP002):

| EU868 | DR0 SF12 | DR1 SF11 | DR2 SF10 | DR3 SF9 | DR4 SF8 | DR5 SF7 | DR6 SF7/250 kHz |
|---|---|---|---|---|---|---|---|
| N (bytes) | 51 | 51 | 51 | 115 | 222 | 222 | 222 |

| US915 uplink | DR0 SF10 | DR1 SF9 | DR2 SF8 | DR3 SF7 | DR4 SF8/500 kHz |
|---|---|---|---|---|---|
| N (bytes) | 11 | 53 | 125 | 222 | 222 |

Pack payloads as binary (`int16` centi-degrees, `uint16` millivolts, bit fields for flags). JSON does not fit in 11 bytes. Decode on the network or application server (TTN payload formatters, ChirpStack codecs).

### 4.5 Confirmed messages and downlinks

- A confirmed uplink asks the network for an acknowledgement in RX1 or RX2. Every acknowledgement is a gateway transmission; gateways are bound by the same duty cycle (EU868 RX2 at 869.525 MHz is in the 10 % sub-band P, but RX1 shares the uplink sub-band at 1 %). A fleet of devices sending confirmed uplinks can starve the gateway.
- Use confirmed uplinks for rare, important events (alarm, payment) with an application-level retry limit; send routine telemetry unconfirmed with a sequence number so the backend sees gaps.
- TTN allows 10 downlinks per device per day, acknowledgements included.

## 5. Regional airtime rules

EU868 (ETSI EN 300 220-2 V3.2.1, as summarised by TTN):

| Sub-band | Frequencies | Duty cycle | ERP | LoRaWAN use |
|---|---|---|---|---|
| K | 863-865 MHz | 0.1 % | 25 mW | Rare |
| L | 865-868 MHz | 1 % | 25 mW | Extra channels |
| M | 868.0-868.6 MHz | 1 % | 25 mW | Default join channels 868.1, 868.3, 868.5 MHz |
| N | 868.7-869.2 MHz | 0.1 % | 25 mW | Extra channels |
| P | 869.4-869.65 MHz | 10 % | 500 mW | RX2 downlink 869.525 MHz (DR0) |
| Q | 869.7-870 MHz | 1 % | 25 mW | Extra channels |

- The duty cycle applies per sub-band, not per channel: three channels in sub-band M share one 1 % budget. Daily allowances: 0.1 % = 86.4 s, 1 % = 864 s, 10 % = 8640 s.
- Budget per hour at 1 %: 36 s. Minimum interval = ToA / duty cycle. The script prints both.
- LoRaWAN EU868 maximum EIRP is +16 dBm (TTN page; TXPower 0 to 7 in 2 dB steps).

US915 (FCC 47 CFR 15.247):

- Frequency-hopping systems with a 20 dB bandwidth under 250 kHz must use at least 50 channels and occupy any one frequency for at most 0.4 s in 20 s. LoRaWAN's 64 x 125 kHz uplink channels fall here: each uplink must be at most 400 ms on air.
- The 8 x 500 kHz uplink channels (DR4) operate as digital modulation (6 dB bandwidth at least 500 kHz) and have no 400 ms dwell limit (TTN lists no dwell limit for channels 64 to 71).
- No duty-cycle limit; maximum +30 dBm EIRP.
- Gateways listen on 8 + 1 channels at a time; TTN uses sub-band 2 (channels 8 to 15 and 65, common practice). Configure the device's channel mask to match, or joins take minutes.

The Things Network fair-use policy (community network): 30 s of uplink airtime per device per day and 10 downlinks per device per day. Private networks are bound only by regulation and LoRaWAN rules.

## 6. NB-IoT and LTE-M

Both were introduced in 3GPP Release 13 and run on operators' LTE networks.

| | LTE-M (Cat-M1) | NB-IoT (Cat-NB1/NB2) |
|---|---|---|
| Channel bandwidth | 1.4 MHz | 180 kHz |
| Peak data rate | About 1 Mbit/s (Rel-13 headline figure) | Tens of kbit/s (NB1) to about 150 kbit/s (NB2) (headline figures) |
| Mobility | Connected-mode handover | Cell reselection in idle mode (Rel-13) |
| Voice | VoLTE possible | No |
| Coverage | Good | Best (deep indoor), at the cost of repetitions and latency |
| Latency | Around 100 ms | Seconds |
| Fits | Trackers, wearables, alarms, OTA-heavy devices | Static meters and sensors |

(Data rates and latency are 3GPP headline figures, common practice; actual values depend on network configuration and coverage class.)

### 6.1 Power-saving features

- **PSM (Power Saving Mode):** after sending, the device stays reachable for the active time (T3324), then turns off its receiver while staying registered, until the periodic tracking-area update (T3412 extended) or its own next uplink. In PSM the modem draws a few microamps (the SIMCom SIM7080G datasheet figure is 3.2 µA; Nordic describes nRF91 PSM as "a few microamps"), and the network cannot reach it.
- **eDRX (extended discontinuous reception):** the device listens for paging only once per eDRX cycle (with a paging time window), instead of once per standard paging cycle (at most about 2.5 s). Downlink latency can be as long as the cycle.
- **RAI (release assistance indication):** the device tells the network it expects no more data, so the connection is released immediately instead of after an inactivity timer of several seconds; it saves a large share of the energy per report where the network supports it (common practice).

Timer limits (computed from the 3GPP TS 24.008 timer encodings; not re-checked against the specification text for this revision): T3412 extended up to 31 x 320 h, about 413 days; T3324 up to 31 x 6 min = 186 min; eDRX cycles from 5.12 s to 2621.44 s on LTE-M and from 20.48 s to 10485.76 s on NB-IoT.

Rules:

- Request timers with `AT+CPSMS=1,,,"<T3412>","<T3324>"` and `AT+CEDRXS`, then read what the network granted (`AT+CPSMS?`, unsolicited `+CEREG` with timer values, `AT+CEDRXRDP`). The network decides; some refuse PSM entirely or cap the timers.
- Use UDP-based protocols (CoAP/LwM2M with DTLS Connection ID) or reconnect per report on PSM devices; an MQTT keep-alive defeats PSM (`iot-systems/references/mqtt.md` section 6).
- Keep the active time short (a few seconds) unless the server must reach the device after each report.
- Avoid frequent network re-attach: a full attach costs far more energy than resuming from PSM. Power-cycling the modem between reports is usually the wrong optimisation.

### 6.2 Energy per report

Budget formula (all currents and times below are assumptions for illustration; measure the real module on the real network with a power analyser or use the vendor's online power profiler):

```text
E_day = N_reports x Q_report + I_psm x 24 h
Q_report = I_active x t_active          (wake, RRC connect, send, wait for ACK, release, active timer)

Example (assumed): Q_report = 120 mA average x 3 s = 360 mAs = 0.10 mAh; I_psm = 3 µA
  24 reports/day:  24 x 0.10 + 0.003 x 24 = 2.40 + 0.072 = 2.47 mAh/day
  2600 mAh usable  -> about 1050 days (2.9 years), before self-discharge and derating
```

Halving the active time (RAI, a smaller payload, no DNS lookup on each wake, DTLS session reuse with Connection ID) roughly halves the battery size. Poor coverage multiplies Q_report: NB-IoT coverage enhancement repeats transmissions many times, so measure at the worst site.

LoRaWAN comparison (same assumptions style): a 23-byte uplink every 15 minutes, TX at an assumed 45 mA at +14 dBm, two receive windows open about 8 symbols each at 4.6 mA, MCU awake 0.5 s at 5 mA, 3 µA sleep, computed: SF7 0.22 mAh/day, SF10 0.60 mAh/day, SF12 1.98 mAh/day. The worst-placed device at SF12 needs nine times the battery of one at SF7.

### 6.3 Modems

| Module | Networks | Notes (vendor pages, October 2026) |
|---|---|---|
| Nordic nRF9151 | LTE-M, NB-IoT (3GPP Rel-14), DECT NR+, GNSS | SiP with an application Cortex-M33 at 64 MHz, 1 MB flash, 256 KB RAM; 11 x 12 mm LGA; power class 3 (23 dBm) or 5 (20 dBm); Nordic recommends it over the nRF9160 for new designs |
| Nordic nRF9160 | LTE-M, NB-IoT, GNSS | Still in production; same application core and memory |
| Quectel BG95 / BG77 | LTE-M, NB-IoT (BG95 variants also EGPRS fallback) | Common AT-command modems; check the variant's bands and fallback (unverified: quectel.com refused automated fetches) |
| SIMCom SIM7080G | LTE-M, NB-IoT | PSM 3.2 µA; details in `peripherals/references/communication-modules.md` section 8.2 |

Choose:

- **Modem with application core (nRF91):** one chip runs the application and the modem, nRF Connect SDK provides LwM2M, CoAP, MQTT, FOTA of both the application and the modem firmware, and the modem's certifications. Best for new battery designs where you write the firmware.
- **AT-command modem (Quectel, SIMCom, u-blox):** keep your existing MCU and add the modem over UART. More parts, but no change of MCU platform. Use RTS/CTS flow control and a driver that handles URCs and modem resets (`peripherals/references/communication-modules.md` section 8.5).
- Check: bands for every target country and operator, power class, GNSS if needed, modem firmware update path (FOTA of the modem itself), SIM options (eSIM/iSIM, MFF2), certifications held, and long-term availability.

### 6.4 Certification

- **Regulatory:** FCC/ISED, CE (RED), and other national approvals for the end device. A certified module helps, but the host still needs its own conformity work (`peripherals/references/communication-modules.md` section 16).
- **Industry:** GCF (used widely in Europe and Asia) and PTCRB (North America) certify devices against 3GPP conformance tests; a pre-certified module reduces the end-device test scope (common practice).
- **Operator:** many operators, especially in North America, require their own acceptance testing for devices on their network (common practice). Ask the operator early; it can take months and limits which modem firmware versions you may ship.
- Modem firmware updates can require re-certification; plan the update policy with the operator.

## 7. Protocols over LPWAN

- **LoRaWAN:** application payload only (no IP). Binary payloads, decoded on the server. FPort separates message types. Keep downlink commands tiny and rare.
- **NB-IoT / LTE-M:** UDP with CoAP or LwM2M and DTLS Connection ID (`iot-systems/references/coap-lwm2m.md`) for PSM devices; MQTT over TLS for LTE-M devices that stay connected; Non-IP Data Delivery (NIDD) where the operator offers it.
- **Payloads:** CBOR or packed structs; on NB-IoT a TLS handshake can be larger than a day of telemetry, so reuse sessions.
- **NAT:** operator NATs drop idle UDP mappings quickly (often tens of seconds to minutes, common practice). Design so that the device initiates each exchange.

## 8. Sigfox status

Sigfox SA was taken over by UnaBiz, appointed owner of Sigfox SA and Sigfox France SAS on 21 April 2022 (UnaBiz timeline). The technology is now marketed as "Sigfox 0G" with a "global 0G Network"; the Sigfox site (modified July 2026) claims 70+ countries. UnaBiz states it operates the network itself in Singapore, Taiwan, Spain, France and Portugal; elsewhere partner operators run it. Before designing Sigfox in, confirm the operator, coverage at the actual sites, and the commercial terms in each target country, and have a plan if a country's network closes. For new products, LoRaWAN or LTE-M are usually the safer default.

## 9. Wi-Fi HaLow

Wi-Fi HaLow (IEEE 802.11ah) is Wi-Fi in sub-1 GHz bands with narrow OFDM channels. The Wi-Fi Alliance describes about 1 km of range with good wall penetration, several power-saving modes and current Wi-Fi security, and dates its introduction to 2017. It carries IP traffic at much higher rates than LoRa, so cameras and gateways on a campus fit. Limits: you run your own access points; the sub-GHz rules differ by region (channel plans and power in each country); the chip ecosystem is small (Morse Micro and Newracom are examples, check availability); phones and laptops do not support it. Use it where LoRa is too slow and normal Wi-Fi does not reach.

## 10. Firmware updates on LPWAN

- **LoRaWAN:** an image of 100 KB at 51 bytes per downlink would need about 2000 downlinks (computed), far beyond duty-cycle and fair-use limits for unicast. FUOTA uses the LoRa Alliance application-layer packages (clock synchronisation, remote multicast setup, fragmented data block transport) to send one multicast stream to many Class B/C devices; expect hours. Keep images small (delta updates) and send them rarely.
- **NB-IoT / LTE-M:** pull the image with CoAP block-wise (LwM2M object 5) or HTTPS range requests while staying out of PSM for the transfer; resume after interruptions.
- In every case: write to an inactive slot, verify the image signature with a key held on the device before marking it bootable, test-boot, self-test, confirm or roll back (`embedded-firmware/references/mcuboot-and-secure-ota.md`).

## 11. Corrections to common advice

- **"The US915 400 ms dwell limit applies to every uplink."** It applies to the 125 kHz hopping channels (FCC 15.247(a)(1)(i)). The 500 kHz DR4 channels are not hopping channels; TTN lists no dwell limit for them.
- **"The EU868 duty cycle is 1 % per channel."** It is per sub-band: all channels in a sub-band share the budget.
- **"ABP is simpler and fine for products."** ABP keeps one set of keys forever, and a frame-counter reset after a reboot makes the network drop the device's frames. LoRaWAN 1.0.4 forbids resetting ABP counters during the device's life. Use OTAA and persist counters and DevNonce.
- **"DevNonce is a random number."** In LoRaWAN 1.0.4 it increases monotonically and must be stored; a device that forgets it cannot rejoin.
- **"Low-data-rate optimisation is optional."** It changes the symbol coding, so both ends must agree or the packet does not decode, and Semtech applies it to the long-symbol settings (SF11/SF12 at 125 kHz in AN1200.13). LoRaWAN sets it for those data rates; leave `lorawan_airtime.py --ldro auto` unless you know the radio's setting differs.
- **"A hash on the update image is enough."** Verify a cryptographic signature on the image with a key the device already holds before marking it bootable.

## Sources

- Semtech, AN1200.13 "SX1272/3/6/7/8: LoRa Modem Designer's Guide", revision 1, July 2013, https://www.mouser.com/pdfdocs/semtech-lora-modem-design.pdf — time-on-air formula structure, LDRO for SF11/12 at 125 kHz, and the published example values in Tables 2, 3 and 4 used in the script tests.
- The Things Network, Duty cycle, https://www.thethingsnetwork.org/docs/lorawan/duty-cycle/ — fair-use policy (30 s uplink airtime, 10 downlinks per day), ETSI EN 300 220-2 sub-band duty cycles.
- The Things Network, Regional limitations of RF use, https://www.thethingsnetwork.org/docs/lorawan/regional-limitations-of-rf-use/ — EU868 join channels, RX2, US915 400 ms dwell, EIRP.
- The Things Network, EU863-870 and US902-928 regional parameter pages, https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/ and https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/us915/ — data rates, maximum payload sizes, EIRP, dwell time per channel group.
- The Things Network, What's new in LoRaWAN 1.0.4, https://www.thethingsnetwork.org/article/whats-new-in-lorawan-104-1 — DevNonce, frame counters, ABP rules, October 2020 release.
- LoRa Alliance Resource Hub, https://resources.lora-alliance.org/document/rp2-1-0-3-lorawan-regional-parameters — RP2 versions listed (1.0.5 the most recent); the PDF download is disallowed for automated fetching, so regional details were taken from TTN's reproductions.
- everythingRF, LoRa Alliance releases new LoRaWAN regional specifications, 6 November 2025, https://www.everythingrf.com/news/details/21052-lora-alliance-releases-new-lorawan-regional-specifications-to-enhance-iot-network-performance — RP2-1.0.5 SF5/SF6 data rates (press coverage).
- eCFR, 47 CFR 15.247, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/subject-group-ECFR2f2e5828339709e/section-15.247 — 902-928 MHz hopping rules, 0.4 s in 20 s, 500 kHz digital modulation rule, 1 W.
- Nordic Semiconductor, nRF9151 product page, https://www.nordicsemi.com/Products/nRF9151 — release, CPU, memory, package, power classes, bands; nRF9160 product page, https://www.nordicsemi.com/Products/nRF9160 — status and recommendation.
- Nordic DevAcademy, Cellular IoT Fundamentals, power-saving techniques, https://academy.nordicsemi.com/courses/cellular-iot-fundamentals/lessons/lesson-1-cellular-fundamentals/topic/power-saving-techniques/ — PSM, eDRX and network-granted timers.
- Sigfox, https://www.sigfox.com/ (modified 2026-07-21) — Sigfox 0G branding and coverage claims; UnaBiz, About us, https://www.unabiz.com/about-us/ — ownership date and operated countries.
- Wi-Fi Alliance, Wi-Fi CERTIFIED HaLow, https://www.wi-fi.org/discover-wi-fi/wi-fi-certified-halow — range, sub-GHz operation, introduction date.
- 3GPP TS 24.008 (GPRS Timer 2/3 and extended DRX encodings) — source of the PSM and eDRX limits; values computed and marked as not re-checked.
- Semtech LoRaMac-node (LoRaWAN reference end-device stack), https://raw.githubusercontent.com/Lora-net/LoRaMac-node/master/src/mac/region/RegionCommon.h and https://raw.githubusercontent.com/Lora-net/LoRaMac-node/master/src/mac/LoRaMacAdr.c — ADR_ACK_LIMIT 64 and ADR_ACK_DELAY 32 defaults, ADRACKReq, transmit power reset and data rate backoff order.
- The Things Network, Adaptive Data Rate, https://www.thethingsnetwork.org/docs/lorawan/adaptive-data-rate/ — ADRAckReq by default after 64 uplinks without a downlink, implementation dependent.
- Airtime tables and battery examples computed with `iot-systems/scripts/lorawan_airtime.py`.
