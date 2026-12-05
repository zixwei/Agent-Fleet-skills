# IoT system architecture

Use this file to lay out a connected product from the sensor to the dashboard: where the device talks to (cloud, gateway, local server), which radio and protocol it uses, how much energy one report costs, how messages are encoded, timed, buffered and de-duplicated, how the device recovers on its own, and what runs on the device versus the cloud. Elsewhere: protocol details are in `iot-systems/references/mqtt.md`, `coap-lwm2m.md`, `ble.md` and `lpwan-and-cellular.md`; 802.15.4 stacks in `iot-systems/references/thread-matter-zigbee.md`; identity, provisioning and regulation in `iot-systems/references/security-and-provisioning.md`; OTA, device management and the backend in `iot-systems/references/fleet-ota-and-backend.md`. MCU and radio chip choice is in `microcontrollers/references/mcu-selection.md`; radio modules, LoRa frequency plans and antennas in `peripherals/references/communication-modules.md`; firmware structure, state machines and persistence in `embedded-firmware/references/architecture.md` and `embedded-firmware/references/persistence-and-power-fail.md`; the generic power budget and battery chemistries in `electronics-fundamentals/references/power-and-batteries.md`.

## Quick rules

- Write the requirements as numbers first: bytes per report, reports per day, worst-case latency, downlink need, battery life target, range, unit cost, connectivity cost per month, market. The radio follows from them.
- Choose the radio by power source and range, then the protocol by the infrastructure that exists at the site. Do not pick Wi-Fi for a coin cell or LoRaWAN for a device that needs commands within a second.
- The product keeps working without the cloud. Control, safety and money handling run locally; the cloud collects, configures and updates.
- Every message carries a device-assigned `msg_id` that survives reboots, a UTC timestamp and the firmware version. The backend de-duplicates on `(device_id, msg_id)`. MQTT packet identifiers cannot do this (section 6).
- Energy per report, not sleep current, usually decides battery life on a radio node: compute time on air, receive windows and connection setup (section 3).
- The worst-placed device sets the battery: size it for the highest LoRa spreading factor or the weakest cellular signal the fleet will see.
- Buffer offline data in non-volatile storage with a bounded queue, upload oldest first at a limited rate, and delete only after an application-level acknowledgement.
- Never trust the device clock blindly: mark readings taken before the first time sync, and reject timestamps far in the future on the server.
- Reconnect with exponential backoff and random jitter so a broker restart does not bring the whole fleet back in the same second.
- Layer the watchdogs: task watchdog, hardware watchdog, and a connectivity watchdog that power-cycles the modem and finally reboots after hours without a successful report.
- Keep desired and reported state separate (device twin). The device applies desired values, validates them, and reports what it actually uses.
- Process on the device what saves airtime or must work offline (filtering, deadband, alarms, interlocks); do fleet-wide analytics in the cloud.
- Encode compactly where airtime costs money or energy (CBOR or packed binary on LoRaWAN and NB-IoT); JSON is fine on Wi-Fi and Ethernet.
- Version the payload schema and the topic tree from the first release; old devices stay in the field for years.
- Design the topic and identity scheme so the broker can enforce "a device writes only its own topics" from the client certificate.

## 1. Device, gateway and cloud patterns

| Pattern | Path | Use when | Watch out for |
|---|---|---|---|
| Direct to cloud | Device (Wi-Fi, Ethernet, LTE-M, NB-IoT) → broker or HTTPS API | Mains or large battery, IP coverage at the site | TLS RAM and energy per connection, NAT timeouts on cellular, site Wi-Fi changes |
| Local gateway | Sensors (BLE, Zigbee, Thread, LoRa, RS-485 Modbus) → gateway (Linux SBC or ESP32-class) → cloud | Many cheap or battery sensors in one building, field buses | Gateway becomes a single point of failure; it needs its own OTA, identity and monitoring (`embedded-linux` skill) |
| LoRaWAN network | Sensor → LoRaWAN gateways → network server (TTN, ChirpStack, operator) → application server via MQTT or HTTP webhook | Kilometres, years on a battery, a few reports per hour | Uplink-heavy only, airtime limits, downlinks scarce (`lpwan-and-cellular.md`) |
| IP mesh with border router | Thread device → border router → IPv6 to app or Matter controller | Smart-home and building products, Matter ecosystems | Border router is customer equipment you do not control (`thread-matter-zigbee.md`) |
| Phone as gateway | BLE device ↔ phone app ↔ cloud | Wearables, tools, products used next to a person | Data only moves while the app runs; background limits on iOS and Android (`ble.md`) |
| Local first, cloud optional | Devices → on-site broker or server (LAN) → optional cloud sync | Sites with poor internet, privacy, real-time control on site | Two systems to update and secure; sync conflicts |

Rules:

- Decide where the authority for each piece of state lives. A self-service post controller owns its credit and its outputs; the cloud may only request changes, and the device decides whether they are safe now.
- A gateway is a full IoT device: it needs unique credentials, signed updates, a watchdog, remote logs and a support period, like the sensors behind it.
- Keep the field protocol behind the gateway (Modbus registers, BLE characteristics) out of the cloud data model. The gateway translates to one normalized message format, so a sensor change does not ripple into dashboards.
- For local-first sites, run the same broker software on site and in the cloud and bridge selected topics; the device code stays identical (common practice).

### 1.1 Topic and identity scheme

Use one device identifier everywhere: the MQTT client ID, the certificate subject, the topic segment, the database key and the label on the box. Derive it from something unique and stable (a serial number assigned at the factory, or the MAC address with a product prefix), never from user input.

A topic tree that versions well and lets the broker enforce per-device access:

```text
v1/devices/{device_id}/telemetry     device → cloud, periodic measurements (QoS 1)
v1/devices/{device_id}/events        device → cloud, alarms, state changes, audit (QoS 1)
v1/devices/{device_id}/state         device → cloud, reported state, retained
v1/devices/{device_id}/status        "online"/"offline", retained, also the last-will message
v1/devices/{device_id}/cmd           cloud → device, commands with id and expiry (QoS 1)
v1/devices/{device_id}/config        cloud → device, desired state, retained
v1/devices/{device_id}/ota           cloud → device, update offers
```

The broker ACL then reads "client X may publish to `v1/devices/X/#` except `cmd`, `config` and `ota`, and subscribe to `v1/devices/X/cmd|config|ota`". MQTT details (QoS, retained messages, last will, session expiry, keep-alive) are in `iot-systems/references/mqtt.md`; CoAP and LwM2M object paths are in `coap-lwm2m.md`.

## 2. Protocol selection

The table compares the common choices at the level needed to shortlist. Ranges and battery figures depend on antennas, walls and settings; the detail files have the numbers.

| Option | Layer | Typical use | Power | Range | Infrastructure | Strengths | Weak points | Detail |
|---|---|---|---|---|---|---|---|---|
| MQTT 3.1.1 / 5 over TLS | Application, TCP | Telemetry and commands over any IP link | Persistent TCP + TLS session; keep-alive traffic | IP | Broker | Push both ways, QoS 0/1/2, retained state, last will | Keeps a connection open; TLS RAM (tens of KB) | `mqtt.md` |
| CoAP / LwM2M over DTLS | Application, UDP | Constrained and cellular devices, device management | Low: no connection to keep; fits PSM | IP | CoAP server or LwM2M server | Small headers, observe, standard objects for firmware and connectivity | NAT bindings expire; fewer cloud services | `coap-lwm2m.md` |
| HTTPS (REST) | Application, TCP | Occasional uploads, OTA downloads, provisioning | High per request (TCP + TLS handshake) | IP | Any web server | Universal tooling, CDN for images | Polling for downlink; header overhead | this file, `fleet-ota-and-backend.md` |
| WebSocket | Application, TCP | Browser dashboards; MQTT over WebSocket through proxies | Like a TCP session | IP | Web server or broker | Passes HTTP proxies and port 443 | Not a device protocol by itself | `mqtt.md` |
| BLE (GATT) | Link + application | Phone apps, wearables, commissioning, short-range sensors | Very low (advertising at ms per second) | Room to building | Phone or gateway | Phone connectivity without infrastructure | Needs a phone or gateway for the internet | `ble.md` |
| LoRaWAN | LPWAN | Meters, agriculture, sensors kilometres away | Very low per report; long time on air at high SF | km | Gateways + network server | Years on a battery, private or public networks | Duty-cycle and fair-use limits, few downlinks, small payloads | `lpwan-and-cellular.md` |
| NB-IoT / LTE-M | Cellular LPWAN | Fixed or mobile devices without local infrastructure | Low with PSM / eDRX; peaks of hundreds of mA | Operator coverage | Operator SIM, roaming deals | No gateway to install, mobility (LTE-M), operator security | Coverage and roaming vary by country, module cost, data plan | `lpwan-and-cellular.md` |
| Thread / Matter | 802.15.4 IPv6 mesh + Matter application | Smart-home and building devices | Low (sleepy end devices) | Mesh, building | Border router; Matter controller | IP to the device, multi-ecosystem with Matter | Certification cost, customer infrastructure | `thread-matter-zigbee.md` |
| Zigbee 3.0 | 802.15.4 mesh | Lighting, sensors with a hub | Low | Mesh, building | Coordinator (hub) | Mature, cheap devices, many hubs | Not IP; needs a gateway; new consumer products increasingly choose Matter (common practice) | `thread-matter-zigbee.md` |
| Wi-Fi 4/6 | WLAN | Mains devices, cameras, high data rates | High (hundreds of mA peaks, seconds to associate) | Building | Access point | Bandwidth, existing networks | Site credentials change; battery life short | `microcontrollers/references/esp-family.md` |

Decision sequence:

1. **Power source.** Mains or a large rechargeable battery: Wi-Fi, Ethernet or cellular are open. Primary battery for years: BLE, 802.15.4, LoRaWAN or NB-IoT/LTE-M with PSM.
2. **Where is the internet?** Building with Wi-Fi you may use: Wi-Fi or a gateway. Building without access: cellular, LoRaWAN, or your own gateway with a cellular uplink. Next to a person: BLE to a phone.
3. **Range.** One room to one floor indoors (tens of metres, depending on walls; common practice): BLE, Wi-Fi, 802.15.4. Several floors or a campus: mesh (Thread, Zigbee) or LoRa. Kilometres: LoRaWAN or cellular.
4. **Downlink latency.** Commands within seconds: MQTT on Wi-Fi, Ethernet or LTE-M; Thread; BLE while connected. Minutes to hours acceptable: LoRaWAN Class A, NB-IoT with PSM, CoAP polling.
5. **Data volume.** Kilobytes per day: any LPWAN. Megabytes per day (images, audio, waveforms): Wi-Fi, Ethernet or LTE Cat 1 and above.
6. **Ecosystem.** Must work with Apple, Google, Amazon or SmartThings controllers: Matter over Wi-Fi or Thread. Must fit an existing LoRaWAN or operator network: follow that network's rules.
7. **Cost per unit and per month.** Count the radio module, antenna and certification, plus SIM or network-server fees and cloud cost for the whole support period.

Run `scripts/lorawan_airtime.py` for LoRa time on air and duty-cycle checks and `scripts/ble_conn_check.py` to check BLE connection parameters before settling on these radios.

## 3. Power budget for a radio node

The generic method (states, currents, durations, regulator quiescent current, derating) is in `electronics-fundamentals/references/power-and-batteries.md` section 1 and `microcontrollers/references/mcu-selection.md` section 6. For a radio node, write the budget per report:

```text
Q_report = Σ (I_state × t_state)                      charge per report, mA·s
I_avg    = Q_report / T_period + I_sleep              mA
life_h   = C_usable / I_avg                            C_usable in mAh
```

where the states of one report are: wake and measure, radio start-up, transmit (time on air), receive windows or acknowledgement wait, connection setup if any (Wi-Fi association, DHCP, TLS handshake, cellular attach), and back to sleep. `I_sleep` includes the MCU in its retention mode with the RTC, the sensor's standby current, regulator quiescent current and divider leakage.

### 3.1 Worked example: LoRaWAN sensor on an STM32WLE5JC

A temperature and humidity sensor reports 12 application bytes every 15 minutes over LoRaWAN EU868, Class A, no confirmed uplinks. The STM32WLE5JC has the MCU and the sub-GHz radio in one chip. ST's product page gives, for LoRa at 125 kHz: RX 4.82 mA, TX 15 mA at +10 dBm and 87 mA at +20 dBm, Stop 2 mode with RTC 1.07 µA at VDD = 3 V. The TX current at +14 dBm (the EU868 default is 14 dBm ERP, 16 dBm EIRP; `peripherals/references/communication-modules.md` section 5.2) lies between those two figures; read it from the TX current table of the datasheet (DS13105). The example computes both bounds.

Time on air (Semtech formula: 125 kHz, coding rate 4/5, 8-symbol preamble, explicit header, CRC on). LoRaWAN adds 13 bytes of MAC overhead without frame options, so the PHY payload is 12 + 13 = 25 bytes (computed):

| SF (EU868 DR) | Symbol time | Time on air, 25-byte frame |
|---|---|---|
| SF7 (DR5) | 1.024 ms | 61.7 ms |
| SF9 (DR3) | 4.096 ms | 205.8 ms |
| SF10 (DR2) | 8.192 ms | 411.6 ms |
| SF12 (DR0) | 32.768 ms | 1482.8 ms |

Assumptions (state them in the design file and replace them with measurements): MCU and sensor active for 30 ms at 3 mA; the RX1 window stays open 35 ms at SF9 and the RX2 window 200 ms at SF12 (the EU868 default RX2 data rate; a network may configure a faster one), both with no downlink; sleep loads other than the chip (sensor standby, regulator Iq, leakage) add 2 µA; usable capacity after temperature and ageing derating is 2,000 mAh.

Charge per report at SF9, TX at the 87 mA bound:

```text
TX      0.2058 s × 87 mA   = 17.90 mA·s
RX1     0.035 s  × 4.82 mA =  0.17 mA·s
RX2     0.200 s  × 4.82 mA =  0.96 mA·s
active  0.030 s  × 3 mA    =  0.09 mA·s
Q_report                     19.13 mA·s
I_avg = 19.13 / 900 s + (1.07 + 2) µA = 21.3 µA + 3.1 µA = 24.3 µA
life  = 2000 mAh / 0.0243 mA = 82,000 h ≈ 9.4 years
```

| Case | Q per report | I_avg | Life at 2,000 mAh | Airtime per day (96 reports) |
|---|---|---|---|---|
| SF9, TX 87 mA (upper bound) | 19.1 mA·s | 24.3 µA | 9.4 years | 19.8 s |
| SF9, TX 15 mA (lower bound) | 4.3 mA·s | 7.9 µA | 29 years (cell shelf life limits it) | 19.8 s |
| SF12, TX 87 mA, RX1 also 200 ms | 131.0 mA·s | 148.6 µA | 1.5 years | 142.3 s |

All figures computed from the inputs above. What the table shows:

- Transmit charge dominates. Halving TX current or time on air does more than halving sleep current.
- The same firmware at SF12 lasts about six times shorter than at SF9. Size the battery for the worst-placed device, or require gateway coverage good enough for SF9 and better.
- At 96 reports a day, SF12 uses 142 s of airtime: inside the EU868 1 % duty cycle (0.16 % here) but far above The Things Network fair-use limit of 30 s uplink airtime per device per day (`peripherals/references/communication-modules.md` section 5.2). SF9 fits at 19.8 s.
- When a life estimate exceeds the cell's shelf life, the shelf life and self-discharge decide. Check the cell datasheet for capacity at your average current and lowest temperature, and for its pulse capability: an 87 mA transmit pulse from a bobbin-type lithium thionyl chloride cell usually needs a buffer capacitor or a hybrid layer capacitor (common practice).

The same structure applies to other radios:

- **Wi-Fi:** association, DHCP and the TLS handshake take seconds at tens to hundreds of mA, so connection setup dominates. Keep the connection only where the device is mains powered; on a battery, batch readings and connect rarely. Compare with the ESP32-C3 example in `microcontrollers/references/mcu-selection.md` section 6.
- **BLE:** advertising events and connection events last milliseconds; the connection interval and peripheral latency set the average (`ble.md`, `scripts/ble_conn_check.py`).
- **NB-IoT / LTE-M:** attach, RRC connection and the inactivity timer after the last packet dominate; PSM and eDRX set the floor (`lpwan-and-cellular.md`).

Measure the real profile with a power profiler or a source-measure unit across a complete report cycle, including a failed transmission and a reconnect (`electronics-fundamentals/references/measurement-and-debug.md`).

## 4. Payload encoding

Pick the encoding by link cost and by who parses it.

| Encoding | Example size (computed, reading below) | Use when | Notes |
|---|---|---|---|
| JSON | 76 bytes | Wi-Fi, Ethernet, LTE Cat 1+; debugging; webhooks | Human-readable; floats as text; parse cost on small MCUs |
| CBOR (RFC 8949), text keys | 58 bytes | Want JSON's data model in fewer bytes | Self-describing; libraries for C (TinyCBOR, QCBOR, zcbor) and Python |
| CBOR, integer keys | 31 bytes | Constrained links where a schema maps key numbers to names | Keep the key table versioned in the repository |
| CBOR, integer keys and scaled integers | 24 bytes | Same, with fixed precision (21.5 °C sent as 215) | Integers encode in 1 to 5 bytes |
| Packed binary struct | 14 bytes | LoRaWAN, Sigfox-class links, every byte counts | Needs a decoder per version on the server; fix byte order and units in a spec |
| Protocol Buffers (nanopb on MCUs) | Similar to CBOR with integer keys | Teams already using protobuf, typed schemas | Schema-first; optional fields evolve well |
| SenML (RFC 8428) in JSON or CBOR | Larger than custom formats | Interoperable sensor records, LwM2M | Records with name, unit, value, time |

The reading behind the sizes is `msg_id = 123456`, `ts = 1791600000`, temperature 21.5 °C, humidity 40.2 %, battery 3012 mV; JSON without spaces; CBOR in canonical form (shortest float encoding); the packed struct as `uint32 msg_id, uint32 ts, int16 temp×10, uint16 hum×10, uint16 mV`, little-endian. On LoRaWAN, add 13 bytes of MAC overhead. At SF12 with low-data-rate optimisation, each block of 5 extra bytes adds 5 symbols, 164 ms of transmit time (about 33 ms per byte, computed).

Rules:

- Put the units in the field name (`temp_c`, `bat_mv`) or in the schema, and never change a field's unit without a new schema version.
- Include `msg_id`, `ts` and a schema or firmware version in every message, or in the topic for the schema version. LoRaWAN uses the FPort number to select the decoder version (common practice).
- Send integers in fixed point for constrained links (temperature in 0.1 °C). Floats in JSON lose nothing at these magnitudes but cost bytes.
- Validate on the server: range per field, allowed keys, size limit, rejection logged with the device ID (`examples/backend/app.py` shows the pattern).
- Compressing small messages (deflate, zstd) rarely pays below a few hundred bytes; batching several readings into one message does (common practice).

## 5. Time on the device

Readings need a timestamp, TLS needs a clock within the certificate validity window, and schedules need local time.

Sources, in order of preference:

1. **Network time.** SNTP over IP. ESP-IDF starts it with `esp_netif_sntp_init()` and `ESP_NETIF_SNTP_DEFAULT_CONFIG("pool.ntp.org")`; it resynchronizes every `CONFIG_LWIP_SNTP_UPDATE_DELAY` (default one hour), and SNTPv4 (RFC 4330) enforces a minimum interval of 15 s. Smooth mode corrects with `adjtime()`; the ESP-IDF guide recommends an immediate update when the error exceeds 35 minutes. Use your own NTP servers or a vendor pool zone for products (common practice).
2. **Cellular network time** from the modem (NITZ, read with an AT command) when the operator provides it (common practice; not all networks send it).
3. **LoRaWAN** devices can request time with the DeviceTimeReq MAC command (CID 0x0D). The answer carries GPS-epoch seconds plus a fraction in 1/256 s steps, and Semtech's LoRaMac-node applies it only when it arrives in a Class A receive window; The Things Stack's network server answers the request. Otherwise the server timestamps uplinks at reception. Which LoRaWAN versions define the command is not checked here (unverified: the LoRa Alliance specification PDFs refuse automated fetches); check your stack and network server.
4. **Matter** controllers set UTC time during commissioning (`thread-matter-zigbee.md`).
5. **A battery-backed RTC** keeps time across power cuts (`embedded-firmware/references/io-patterns.md` section 11 covers RX8025T, DS3231 and PCF8563 validity flags).

Accuracy while asleep: ESP-IDF documents its default internal RC oscillator for the RTC as drifting by several seconds per day, an external 32 kHz crystal as more stable at about 1 µA more deep-sleep current, and requires 500 ppm sleep clock accuracy for BLE. Add the 32 kHz crystal when timestamps must stay within seconds between syncs or when a BLE or LoRaWAN stack needs precise timing.

Rules:

- Keep UTC everywhere on the device and in transit; convert to local time only for display and local schedules (POSIX `TZ` string).
- Until the first sync, mark readings as "clock not set" (or send uptime and boot count) instead of 1970 timestamps. The example backend rejects stamps before 2024 and more than 5 minutes ahead.
- Do not validate TLS certificates against a clock that was never set. Either sync time first over a channel that does not need it (SNTP), or store a build-time lower bound and refuse certificates that expired before it (common practice).
- Use a monotonic clock for intervals and timeouts; wall-clock jumps after a sync must not fire or skip timers (`embedded-firmware/references/architecture.md` section 7).

## 6. Offline store-and-forward

A device that loses its link keeps measuring and queues the messages. Design the queue explicitly.

### 6.1 Message identity and de-duplication

At-least-once delivery means duplicates. MQTT QoS 1 redelivers after a lost PUBACK; LoRaWAN confirmed uplinks retransmit; a device that crashes after sending but before deleting the record sends it again after reboot. The backend must recognise a repeat.

Correction to common advice: **MQTT packet identifiers cannot be used for end-to-end de-duplication.** The MQTT 5.0 specification (section 2.2.1) makes a packet identifier reusable as soon as the sender has processed the acknowledgement, keeps separate identifier sets for client and server within a session, and lets both sides use the same value concurrently. The broker assigns its own identifiers when it forwards a message to each subscriber, so the subscriber never sees the publisher's value. Put an application message ID in the payload.

Make `msg_id` unique per device for the device's lifetime:

- A 64-bit counter persisted in non-volatile storage. To avoid a flash write per message, reserve blocks: store `next_block = n + 1000` once, hand out IDs from RAM, and after a reboot start at the stored block boundary. Gaps are harmless; repeats are not (common practice).
- Or `boot_count << 32 | sequence_in_boot`, with the boot count incremented and saved before the first message of each boot.
- Not a timestamp alone: two readings in the same second, or a clock step backwards, collide.

The server stores `(device_id, msg_id)` with an `INSERT ... ON CONFLICT DO NOTHING` in the same transaction as the data, and answers a duplicate as success so the device deletes its copy (`fleet-ota-and-backend.md` section 5, `examples/backend/`).

### 6.2 The queue

| Decision | Recommendation |
|---|---|
| Medium | FRAM or a dedicated flash region with a log-structured ring buffer; NVS key-value stores are poor queues (`embedded-firmware/references/persistence-and-power-fail.md` sections 1 and 7) |
| Record | Magic, length, `msg_id`, timestamp, payload, CRC; skip records with a bad CRC after a power cut |
| Capacity | Records per day × days of outage to survive. Example: 96 records/day × 40 bytes × 30 days = 115,200 bytes, so a 128 KB region (computed) |
| When full | Drop the oldest periodic telemetry, keep events and counters; count drops and report them |
| Upload order | Oldest first, so the server sees history in order; send the current state first if dashboards need it, then the backlog |
| Pacing | Limit backlog uploads (for example 10 messages per second on MQTT, or one per LoRaWAN duty-cycle slot) so live traffic and other devices are not starved |
| Delete | Only after the application acknowledgement: PUBACK for QoS 1 when the broker and backend are trusted to persist, or an explicit ack message from the backend for stronger guarantees |
| Aggregation | For long outages, summarise old periodic data (min, max, mean per hour) instead of sending every sample (common practice) |

## 7. Device connectivity state machine

Write the connectivity logic as an explicit state machine in its own task, never inside the control loop. The control logic keeps running in every state.

| State | Entry action | Leaves to | On |
|---|---|---|---|
| BOOT | Load identity, settings, queue head; log reset cause | PROVISION / CONNECT_NET | No credentials / credentials present |
| PROVISION | Start BLE or SoftAP provisioning with a timeout (`security-and-provisioning.md` section 3) | CONNECT_NET / BOOT | Credentials received / timeout (back to normal operation without network) |
| CONNECT_NET | Join Wi-Fi, attach to cellular, or join LoRaWAN (OTAA) | SYNC_TIME / BACKOFF | Link up / failure |
| SYNC_TIME | SNTP or network time, with a timeout | CONNECT_APP | Time valid, or timeout with a stored lower bound |
| CONNECT_APP | TLS + MQTT connect, subscribe, publish `online` and reported state | ONLINE / BACKOFF | CONNACK / failure |
| ONLINE | Publish live data, drain the backlog, handle commands | BACKOFF / UPDATE | Link or broker lost / accepted OTA offer |
| BACKOFF | Queue new data offline; wait `delay` | CONNECT_NET or CONNECT_APP | Timer |
| UPDATE | Download and verify an image in a safe machine state (`fleet-ota-and-backend.md` section 1) | Reboot / ONLINE | Verified / failed |

Backoff with full jitter (common practice):

```c
// attempt = 0, 1, 2, ...; base 2 s, cap 15 min
uint32_t cap_ms = 900000, base_ms = 2000;
uint32_t exp_ms = base_ms << (attempt < 9 ? attempt : 9);     // 2 s ... 1024 s
uint32_t lim_ms = exp_ms < cap_ms ? exp_ms : cap_ms;
uint32_t delay_ms = esp_random() % (lim_ms + 1);              // full jitter: 0 ... lim
```

With 1,000 devices reconnecting after a broker restart, fixed 5 s retries produce 1,000 connection attempts every 5 s, each with a TLS handshake; full jitter spreads them across the window.

Rules:

- Reset `attempt` only after a connection stayed up for a while (for example 60 s), so a broker that accepts and drops at once does not cause a fast loop.
- Distinguish permanent errors (certificate rejected, device unknown) from transient ones: permanent errors go to a slow retry (hours) and raise a local fault indicator.
- On cellular, keep the MQTT keep-alive below the operator's NAT timeout or use CoAP with PSM (`lpwan-and-cellular.md`).
- Publish `online` as retained on connect and set a retained `offline` last-will message, so dashboards show presence without polling (`mqtt.md`).

## 8. Watchdog and recovery

A field device recovers from every fault without a site visit. Layer the mechanisms:

| Layer | Detects | Action |
|---|---|---|
| Task watchdog | A task stuck (deadlock, endless loop) | Reset; each task feeds only after its work really ran (`embedded-firmware` production rule 5) |
| Hardware or RTC watchdog | Whole system stuck, including the watchdog task | Reset independent of the CPU |
| Connectivity watchdog | No successful application-level report for N hours although the link looks up | Reconnect, then power-cycle the radio or modem through a load switch, then reboot |
| Boot-loop guard | Repeated resets within minutes | Count boots in RTC memory or NVS; after K fast resets enter a safe mode: outputs off, no optional features, still reachable for OTA |
| Brown-out reset | Supply dips (cellular TX bursts, motor starts) | Reset at a safe level; size the supply for the modem's peak current (`peripherals/references/communication-modules.md` section 8.3) |
| Image rollback | A new firmware that cannot reach the server | Confirm the new image only after it connected and reported once (`fleet-ota-and-backend.md` section 1) |

Rules:

- Record the reset cause and a reboot counter at every boot and send them in the next heartbeat.
- Give a cellular modem its own power switch controlled by the MCU; a modem stuck in a bad state often ignores AT commands and its reset pin (common practice).
- After a crash, save a core dump or at least the program counter and task name, and upload it on the next connection (`fleet-ota-and-backend.md` section 11.2).
- Never let the connectivity watchdog reboot a device during a customer operation; route the reboot request through the control task, which waits for a safe state (same rule as OTA, `embedded-firmware/references/webui-and-ota.md` section 7).

## 9. Data model and device twin

Separate three kinds of data:

| Kind | Example | Direction | Storage |
|---|---|---|---|
| Telemetry | Temperature every 15 min, energy counters | Device → cloud | Time series (`fleet-ota-and-backend.md` section 6) |
| Events | Door opened, alarm, payment, fault, reboot | Device → cloud | Event table, audit log |
| State | Firmware version, settings in use, operating mode, online/offline | Both | Device twin: desired + reported |

The device twin keeps what the cloud wants and what the device reports as separate documents. AWS IoT Device Shadow is one implementation: a document with `state.desired`, `state.reported`, a computed `state.delta`, per-attribute timestamps in `metadata`, and a `version` that increments on every update and rejects updates carrying an older version. LwM2M expresses the same idea with standard objects and resources (`coap-lwm2m.md`); Matter with clusters and attributes (`thread-matter-zigbee.md`).

Rules:

- The device validates every desired value (range, type, cross-field rules) exactly as it validates a value typed on its own web page, applies it when safe, and reports the value it actually uses. A rejected value is reported with a reason.
- Commands differ from state: a command (reboot, open valve for 10 s) carries a `cmd_id` and an expiry time. The device executes each `cmd_id` once and ignores expired commands, so a command queued during a week offline does not run when the device returns.
- Keep a device registry in the backend: device ID, hardware revision, serial, certificate fingerprint, owner or site, firmware and bootloader versions, provisioning date, last seen, support status.
- Version the twin schema with the firmware; a newer backend must handle devices that do not know a field.

## 10. Edge versus cloud processing

| Function | Device | Gateway | Cloud |
|---|---|---|---|
| Safety interlocks, outputs, money | Always | Never in the loop | Never in the loop |
| Debounce, filtering, calibration | Yes | | |
| Deadband or report-by-exception | Yes | Possible | |
| Threshold alarms needing fast action | Yes | Yes | Backup |
| Aggregation (min, max, mean per interval) | Yes, on constrained links | Yes | Downsampling for storage |
| Protocol translation (Modbus, BLE, Zigbee) | | Yes | |
| Fleet analytics, trends, reports | | | Yes |
| Machine learning | Inference if small (`microcontrollers` skill on ESP32-S3 and EFR32 accelerators) | Inference | Training, retraining |

Report-by-exception example (computed): a temperature sampled every 60 s, sent only when it changed by at least 0.2 °C or after 60 minutes without a report. If indoor temperature drifts slowly so that 20 % of samples cross the deadband, the device sends about 0.2 × 1,440 + a few heartbeats ≈ 290 messages a day instead of 1,440, a factor of 5 in airtime. Always keep the periodic heartbeat: silence must mean "device down", not "value unchanged".

## 11. Worked example: a fleet of self-service post controllers

Requirements: 40 post controllers (ESP32-S3, mains powered) on 8 sites; each site has a router with LTE backhaul; the owner wants counters, faults and price changes from a web dashboard; payments and outputs must keep working without internet; support for at least 5 years in the EU market.

Decisions:

1. **Pattern:** direct to cloud over site Wi-Fi, with local-first control. The controller already owns credit, outputs and counters; the cloud sees copies.
2. **Protocol:** MQTT 5 over TLS on port 8883 to one broker; per-device X.509 certificates created at the factory (`security-and-provisioning.md` section 3.1).
3. **Messages:** `events` for every payment, collection and fault (QoS 1, from the existing event log, each with `msg_id`); `telemetry` every 5 minutes (supply voltage, RSSI, uptime, free heap); retained `state` with firmware version and prices in use; `config` (desired prices and texts) validated on the device and applied only in the idle state.
4. **Offline:** the FRAM event log of 256 entries of 12 bytes (3 KB) is the queue. Assuming about 200 events per post per day, it covers about a day (256 / 200 = 1.3 days, computed), so add a larger flash ring for multi-day outages or accept summarised counters after a day.
5. **Time:** SNTP when online, RTC with backup cell otherwise (already in the controller).
6. **Backend:** broker → ingestion → PostgreSQL/TimescaleDB → Grafana (`fleet-ota-and-backend.md`, `examples/backend/`). The broker's license matters if the system is sold to the client as a product (`fleet-ota-and-backend.md` section 4).
7. **Updates:** signed images, canary on one post per site, rollback when the new image does not report within 10 minutes; the existing idle-state OTA guard stays.
8. **Regulation:** EU radio equipment with internet connection: RED delegated regulation 2022/30 (EN 18031-1) now, the Cyber Resilience Act from 11 December 2027 (`security-and-provisioning.md` section 7).

## Sources

- STMicroelectronics, STM32WLE5JC product page and datasheet DS13105 (features section): https://www.st.com/en/microcontrollers-microprocessors/stm32wle5jc.html and https://www.st.com/resource/en/datasheet/stm32wle5jc.pdf. Used for RX 4.82 mA, TX 15 mA at +10 dBm and 87 mA at +20 dBm, Stop 2 with RTC 1.07 µA, LP PA up to +15 dBm.
- Semtech LoRa time-on-air formula as implemented in `peripherals/references/communication-modules.md` section 5.3 (checked by recomputation): used for the airtime table.
- OASIS, MQTT Version 5.0, section 2.2.1 Packet Identifier: https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html. Used for the correction on packet identifiers.
- Espressif, ESP-IDF System Time: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/system_time.html. Used for SNTP API, sync interval, 35-minute smooth-sync note, RC drift, 32 kHz crystal cost, 500 ppm BLE requirement.
- IETF RFC 8949, CBOR: https://www.rfc-editor.org/info/rfc8949. RFC 8428, SenML: https://www.rfc-editor.org/info/rfc8428. Used for encoding references; sizes computed with the Python cbor2 library.
- AWS IoT Device Shadow document: https://docs.aws.amazon.com/iot/latest/developerguide/device-shadow-document.html. Used for desired/reported/delta/version semantics.
- The Things Network fair-use limits and EU868 duty cycles as summarised (with sources) in `peripherals/references/communication-modules.md` section 5.2.
- Semtech LoRaMac-node (LoRaWAN reference end-device stack): https://raw.githubusercontent.com/Lora-net/LoRaMac-node/master/src/mac/LoRaMacTypes.h and https://raw.githubusercontent.com/Lora-net/LoRaMac-node/master/src/mac/LoRaMac.c. Used for the DeviceTimeReq / DeviceTimeAns CID 0x0D, the GPS-epoch seconds plus 1/256 s answer and the Class A receive-window condition.
- The Things Stack v3.36 source: https://raw.githubusercontent.com/TheThingsNetwork/lorawan-stack/v3.36/pkg/networkserver/mac/device_time.go and https://raw.githubusercontent.com/TheThingsNetwork/lorawan-stack/v3.36/pkg/networkserver/grpc_gsns.go and https://raw.githubusercontent.com/TheThingsNetwork/lorawan-stack/v3.36/pkg/encoding/lorawan/mac.go. Used for the network server answering DeviceTimeReq (5-byte answer).
- Existing plugin files used for cross-references and not repeated here: `electronics-fundamentals/references/power-and-batteries.md`, `microcontrollers/references/mcu-selection.md`, `embedded-firmware/references/io-patterns.md`, `embedded-firmware/references/persistence-and-power-fail.md`.
