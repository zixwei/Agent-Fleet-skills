# Bluetooth LE

Use this file to design the Bluetooth LE side of a product: the GATT table, advertising, connection parameters that phones accept, throughput, pairing and bonding, privacy, OTA over BLE, the choice of host stack, and the tools to debug it. Elsewhere: protocol choice in `iot-systems/references/iot-architecture.md`; Matter commissioning over BLE in `iot-systems/references/thread-matter-zigbee.md`; device identity and provisioning in `iot-systems/references/security-and-provisioning.md`; fleet rollout in `iot-systems/references/fleet-ota-and-backend.md`; BLE module and chip choice in `peripherals/references/communication-modules.md` (section 3) and `microcontrollers/references/nrf52-nrf54.md` / `microcontrollers/references/esp-family.md`; antenna layout in `pcb-design/references/esp32-hardware.md`; Zephyr and nRF Connect SDK setup in `embedded-firmware/references/rtos-and-zephyr.md` and `embedded-firmware/references/vendor-sdks.md`; MCUboot, image signing and rollback in `embedded-firmware/references/mcuboot-and-secure-ota.md`; MQTT and CoAP for the cloud side in `iot-systems/references/mqtt.md` and `iot-systems/references/coap-lwm2m.md`. The checker `iot-systems/scripts/ble_conn_check.py` validates a connection-parameter set and estimates latency and throughput.

## Quick rules

- Connection interval 7.5 ms to 4 s in 1.25 ms steps; peripheral latency 0 to 499 events; supervision timeout 100 ms to 32 s in 10 ms steps; and supervision timeout > (1 + latency) x interval max x 2 (Core Spec Vol 6 Part B 4.5.2). Run `ble_conn_check.py` on every set you put in firmware.
- The central decides the parameters. A peripheral can only request; phones answer with what suits them. Log the parameters actually in use, not the ones requested.
- For iOS, follow Apple's Accessory Design Guidelines: interval min a multiple of 15 ms and at least 15 ms, interval max at least min + 15 ms (or both 15 ms), latency at most 30, timeout 6 to 18 s, interval max x (latency + 1) at most 6 s, timeout > interval max x (latency + 1) x 3 (as quoted by Apple, June 2024; check the current release).
- Custom services get a random 128-bit base UUID; use 16-bit UUIDs only for SIG-assigned services and characteristics (Battery 0x180F, Device Information 0x180A).
- Notifications for streams, indications only for rare events that need application-level confirmation (one indication can be outstanding at a time).
- Throughput needs all four: ATT MTU 247 or more, Data Length Extension (251-octet LL payload), 2M PHY, and several packets per connection event. Expect at most about 1.3 Mbit/s of application data on 2M and about 0.78 Mbit/s on 1M (computed).
- Pair with LE Secure Connections. Use Numeric Comparison or Passkey when the product has a display or keypad; Just Works gives encryption without protection against a man in the middle.
- Mark characteristics that control hardware as "encrypted, authenticated" so the stack enforces pairing before access.
- Advertise with a resolvable private address on products that people carry. Put no serial number or static ID in advertising data.
- Legacy advertising: 31 bytes of data plus 31 bytes of scan response, interval 20 ms to 10.24 s in 0.625 ms steps. Extended advertising (Bluetooth 5) carries more, but older phones and scanners do not see it.
- OTA over BLE: MCUmgr/SMP with MCUboot on Zephyr/nRF Connect SDK, Nordic Secure DFU on the legacy nRF5 SDK, Espressif BLE OTA or a custom service on ESP32. Verify the image signature on the device before marking it bootable; a CRC or SHA-256 alone is not enough.
- After an OTA that changes the GATT table, send Service Changed (or support GATT caching) or bonded phones keep using stale handles.
- Test with at least one current iPhone and two Android phones from different vendors, with a sniffer trace for every failure.

## 1. Specification versions

The Bluetooth Core Specification is at version 6.3 (released 6 May 2026) as of October 2026. Features that matter for product firmware, by version:

| Version | Feature |
|---|---|
| 4.1 | LL connection parameters request procedure (peripheral-initiated) |
| 4.2 | LE Secure Connections (P-256 ECDH), Data Length Extension (up to 251-octet LL payload), LL privacy (address resolution in the controller) |
| 5.0 | 2M PHY, LE Coded PHY (S=2, S=8), extended and periodic advertising |
| 5.1 | GATT caching (Database Hash) |
| 6.1 | Randomised RPA update timing (default 8 to 15 min, per press coverage) |
| 6.2 (Nov 2025) | Shorter Connection Intervals (SCI): down to 375 µs in 125 µs steps, only when both controllers support it, negotiated with LL_CONNECTION_RATE_REQ / LL_CONNECTION_RATE_IND |
| 6.3 (May 2026) | Channel Sounding refinements, HCI bitmask extensions |

A product does not need a recent controller to talk to phones; it needs the features above that its use case relies on, supported by both ends. Check the controller's qualification (QDID) and the phone's supported features before designing around 2M PHY, DLE or SCI.

## 2. GATT design

HID over GATT (mice, keyboards: Report Map, boot reports, bonding, latency) is in `peripherals/references/hid-usb-and-ble.md`.

Hierarchy: a **service** groups **characteristics**; each characteristic has a value, properties (read, write, write without response, notify, indicate) and **descriptors**. Clients find everything by UUID and then use 16-bit handles.

UUIDs:

- SIG-assigned 16-bit UUIDs expand onto the Bluetooth base UUID: `0000xxxx-0000-1000-8000-00805F9B34FB`. Use them only for what the SIG assigned (Generic Access 0x1800, Generic Attribute 0x1801, Device Information 0x180A, Battery Service 0x180F with Battery Level 0x2A19).
- Custom services: generate one random 128-bit base (`uuidgen` / `python3 -c "import uuid; print(uuid.uuid4())"`), then vary bytes 12 to 13 (the "16-bit" position) for each service and characteristic, so the whole product shares one recognisable base.
- The Nordic UART Service (`6E400001-B5A3-F393-E0A9-E50E24DCCA9E`, RX ...0002, TX ...0003) is a de facto serial profile. Fine for development tools; for products, define typed characteristics.

Descriptors to know:

| UUID | Descriptor | Use |
|---|---|---|
| 0x2902 | Client Characteristic Configuration (CCCD) | The client writes 0x0001 to enable notifications, 0x0002 for indications. Stored per bonded client across connections |
| 0x2901 | Characteristic User Description | Human-readable name, shown by nRF Connect |
| 0x2904 | Characteristic Presentation Format | Unit and exponent for generic clients |
| 0x2900 | Characteristic Extended Properties | Reliable write, writable auxiliaries |

Notifications versus indications:

| | Notification | Indication |
|---|---|---|
| ATT acknowledgement | None (the link layer still acknowledges and retransmits each packet) | Handle Value Confirmation from the client application layer |
| Outstanding at once | Many, limited by stack buffers | One |
| Throughput | High | About one per two connection intervals or worse |
| Use | Sensor streams, OTA responses, logs | Rare state changes that must be processed (alarm, Service Changed) |

Design rules:

1. One service per function (device control, configuration, logs, OTA), each versioned with a read-only "version" characteristic.
2. Typed values in fixed little-endian layouts, documented in a table (offset, type, unit). Avoid JSON over GATT: it wastes the small MTU.
3. A value is at most 512 bytes (ATT limit). A notification carries at most ATT_MTU - 3 bytes. Design records to fit in 244 bytes (MTU 247) so they never need fragmentation at the ATT level.
4. Commands: a write (with response) to a control-point characteristic, a result back as a notification or indication on the same or a paired characteristic, carrying a request ID. Make commands idempotent, as in `iot-systems/references/mqtt.md` section 2.
5. Security per characteristic: "encrypted" (read/write needs an encrypted link) or "authenticated" (needs MITM-protected pairing). Device information can stay open; anything that moves hardware or changes credentials must not.
6. Do not rely on handle numbers in the app; discover by UUID. If the GATT table can change with firmware, include the Generic Attribute service with Service Changed (0x2A05, indicate) and the Database Hash characteristic (0x2B2A).

Example table for a small controller:

| Service / characteristic | UUID (base `xxxxxxxx-7f3a-4c1e-9b2d-5e8a6c0d1f20`) | Properties | Security | Value |
|---|---|---|---|---|
| Control service | `0000a000-...` | | | |
| Status | `0000a001-...` | read, notify | encrypted | u8 state, u16 supply mV, u32 counters |
| Command | `0000a002-...` | write | authenticated | u16 request ID, u8 opcode, args |
| Command result | `0000a003-...` | notify | encrypted | u16 request ID, u8 result |
| Config service | `0000b000-...` | | | |
| Config blob | `0000b001-...` | read, write | authenticated | versioned struct, CRC-16 |
| Device Information (0x180A) | SIG | read | open | Manufacturer, model, firmware revision |

## 3. Advertising

| | Legacy (4.x and later) | Extended (5.0 and later) |
|---|---|---|
| Channels | 37, 38, 39 (2402, 2426, 2480 MHz) | Header on 37/38/39, data on the other 37 channels (AUX packets) |
| Data | 31 bytes advertising data + 31 bytes scan response | Up to 1650 bytes per set (chained) |
| PHY | 1M | 1M, 2M (secondary), Coded (long range) |
| Seen by | Every scanner | Bluetooth 5 scanners that enable extended scanning |
| Use | Discovery by phones, beacons | Large broadcasts, long range, periodic advertising |

Interval: advInterval is a multiple of 0.625 ms from 20 ms to 10.24 s; the controller adds a random 0 to 10 ms advDelay to each event so two devices do not stay in lockstep.

Payload structure: a list of AD structures (length, type, data). Typical: Flags (3 bytes), the 128-bit service UUID (18 bytes), and the short name or Manufacturer Specific Data (company ID + your bytes). A 128-bit UUID plus flags already uses 21 of 31 bytes; move the name to the scan response.

Apple's guidance for accessories that should be found quickly (Apple Technical Q&A QA1931, last updated 2017): advertise at 20 ms for at least 30 s, then, if still not discovered, at exactly one of 152.5, 211.25, 318.75, 417.5, 546.25, 760, 852.5, 1022.5 or 1285 ms. The values are chosen to work with iOS's scan windows; Apple says to use them exactly. Check the current Accessory Design Guidelines for changes.

Advertising current (formula; the charge figure is an assumption, measure yours or use the vendor's power calculator):

```text
I_avg = I_sleep + Q_event / T_adv
Example: Q_event = 20 µC per 3-channel legacy event (assumed), I_sleep = 2 µA
  T_adv = 100 ms  ->  I_avg = 2 µA + 200 µA = 202 µA  ->  220 mAh CR2032 lasts about 45 days
  T_adv = 1 s     ->  I_avg = 2 µA + 20 µA  =  22 µA  ->  about 420 days (before derating)
```

Advertise fast only when someone is likely looking (after a button press, for the first minutes after power-up), then slow down or stop.

## 4. Connection parameters

Definitions (Core Spec Vol 6 Part B 4.5):

- **Connection interval** (connInterval): time between connection events, a multiple of 1.25 ms from 7.5 ms to 4.0 s (6 to 3200 units). Core 6.2 adds Shorter Connection Intervals when both sides support them.
- **Peripheral latency** (connPeripheralLatency, formerly slave latency): the number of consecutive connection events the peripheral may skip when it has nothing to send, 0 to 499.
- **Supervision timeout** (connSupervisionTimeout): the link is lost if no valid packet arrives for this long, a multiple of 10 ms from 100 ms to 32 s (10 to 3200 units).
- **The rule** (Vol 6 Part B 4.5.2): connSupervisionTimeout shall be larger than (1 + connPeripheralLatency) x connInterval x 2. Equivalently, latency must be at most connSupervisionTimeout / (connInterval x 2) - 1 and below 500. Use the maximum interval in the check, as the HCI command does.
- Before the connection is established (no packet received yet), the link is considered lost after 6 connection intervals.

The factor 2 means the peripheral must be able to miss its listening opportunity, and the central one more interval, before the timeout fires. Engineers often add more margin; that is a design choice, not the spec.

Worked example (computed with `ble_conn_check.py`): interval 100 ms, latency 4, timeout 1000 ms fails because (1 + 4) x 100 x 2 = 1000 ms and the rule is strict; 1010 ms is the smallest valid timeout. With latency 4 the central may wait up to (1 + 4) x 100 = 500 ms before the peripheral listens, while the peripheral can still send at the next event (100 ms).

```sh
python3 scripts/ble_conn_check.py --interval-min 100 --interval-max 100 --latency 4 --timeout 1000
# error: supervision timeout 1000 ms must be > (1 + 4) x 100 ms x 2 = 1000 ms
# Suggested: --interval-min 100 --interval-max 100 --latency 4 --timeout 1010
python3 scripts/ble_conn_check.py --raw --interval-min 24 --interval-max 40 --latency 0 --timeout 400 --apple
```

Who sets what:

- The central picks the parameters at connection (phones use their own defaults) and can change them with a connection update.
- The peripheral asks for a change with the L2CAP Connection Parameter Update Request (any version) or the LL Connection Parameters Request procedure (4.1 and later). It can also expose Peripheral Preferred Connection Parameters (0x2A04) in the GAP service. The central may accept, pick other values, or refuse.
- Ask for fast parameters while transferring (OTA, log download) and slow ones when idle; most stacks provide a helper (Zephyr `bt_conn_le_param_update()`, NimBLE `ble_gap_update_params()`).
- Wait a few seconds after connecting before requesting a change; phones are busy with service discovery and pairing (common practice).

Phones:

| Platform | What it does | Source |
|---|---|---|
| iOS | Accepts requests that meet the Accessory Design Guidelines; may offer 30 ms when 15/15 ms is requested; may reject non-compliant requests | Apple Developer Forums thread 756572 (Apple engineer, June 2024) quoting the guidelines |
| iOS (old guidance) | QA1931 (2017): interval min >= 15 ms in multiples of 15 ms, max >= min + 15 ms, interval max x (latency + 1) <= 2 s, latency <= 30, 2 s <= timeout <= 6 s, timeout > interval max x (latency + 1) x 3 | Apple QA1931 |
| Android | `BluetoothGatt.requestConnectionPriority()`: AOSP defaults HIGH 11.25 to 15 ms latency 0, BALANCED 30 to 50 ms latency 0, LOW_POWER 100 to 125 ms latency 2; manufacturers can change them | AOSP Bluetooth `config.xml` (2016 change) |
| Android 14 and later | The stack requests ATT MTU 517 when the first app calls `requestMtu()`, and ignores later requests on that connection | Android 14 behaviour changes |

Apple's current rules (as quoted in June 2024) differ from the 2017 Q&A in the supervision timeout range (6 to 18 s instead of 2 to 6 s) and the latency product (6 s instead of 2 s). `ble_conn_check.py --apple` implements the 2024 set.

## 5. Throughput

Packet timing (Core Spec; MIC only on encrypted, non-empty PDUs):

| PHY | Air time of one LL data PDU with L payload octets | Empty PDU | 251 octets + MIC |
|---|---|---|---|
| 1M | (1 + 4 + 2 + L + 4 + 3) x 8 µs | 80 µs | 2120 µs |
| 2M | (2 + 4 + 2 + L + 4 + 3) x 4 µs | 44 µs | 1064 µs |
| Coded S=2 | 376 µs + (2 + L + 4 + 3) x 16 µs + 6 µs | 462 µs | 4542 µs |
| Coded S=8 | 376 µs + (2 + L + 4 + 3) x 64 µs + 24 µs | 720 µs | 17040 µs |

The Coded overhead is preamble 80 µs, access address 256 µs, coding indicator 16 µs and TERM1 24 µs. The 1M and Coded S=8 figures for 27 and 251 octets match the Core Spec's connMaxTxTime range of 328 µs to 17040 µs. Between packets there is T_IFS = 150 µs. One data packet and the empty reply take 2500 µs on 1M and 1408 µs on 2M at full length.

Application payload per packet: the LL payload carries a 4-byte L2CAP header and a 3-byte ATT header (opcode + handle), so a 251-octet LL payload carries 244 bytes of notification data, which is why ATT MTU 247 matches DLE 251 exactly. MTU 517 with DLE 251 splits each notification into three LL packets; it does not make the LL packets bigger.

Upper bounds (computed with `ble_conn_check.py`, encrypted link, one direction, peer accepts every packet):

| Configuration | Per packet | Continuous bound | At 15 ms interval |
|---|---|---|---|
| 1M, DLE 27, MTU 23 (4.0 defaults) | 20 bytes / 708 µs | 226 kbit/s | 224 kbit/s (21 packets/event) |
| 1M, DLE 27, MTU 185 | 7 LL packets per 182-byte notification | 294 kbit/s | 291 kbit/s |
| 1M, DLE 251, MTU 247 | 244 bytes / 2500 µs | 781 kbit/s | 781 kbit/s (6 packets/event) |
| 2M, DLE 251, MTU 247 | 244 bytes / 1408 µs | 1386 kbit/s | 1301 kbit/s (10 packets/event) |
| 2M, DLE 251, MTU 517 | 3 LL packets per 512 bytes | 1246 kbit/s | 1183 kbit/s |
| Coded S=2, DLE 251 | 244 bytes / 5304 µs | 368 kbit/s | 260 kbit/s |
| Coded S=8, DLE 251 | 244 bytes / 18060 µs | 108 kbit/s | does not fit in 15 ms; needs a shorter LL payload or a longer interval |

Real links reach less: phones limit packets per connection event (and the limit changes with OS version and what else the radio is doing), Wi-Fi coexistence on combo chips steals air time, packet loss forces retransmissions, and the receiver's application must keep up. With an assumed cap of 4 packets per event at 30 ms, the 2M case drops to 260 kbit/s. Measure with the target phones.

Practical rules:

- Negotiate MTU, DLE and 2M PHY right after connection (many stacks do it automatically; check the trace).
- Use notifications (peripheral to phone) and write without response (phone to peripheral) for bulk data; use flow control at the application level (a window of N records, then an acknowledgement).
- Keep 4 to 8 notifications queued in the stack so every connection event is filled.
- Use a short connection interval only during the transfer; it costs the peripheral current for every event.
- L2CAP connection-oriented channels avoid ATT overhead and have built-in credit flow control; iOS and Android expose them, but support in phone apps and cross-platform frameworks varies (common practice).

## 6. Pairing, bonding and LE Secure Connections

- **Pairing** creates keys for one link; **bonding** stores them (LTK for encryption, IRK for resolving private addresses, CSRK for signed writes) so later connections encrypt without pairing again.
- **LE legacy pairing** (4.0/4.1) derives keys from a short temporary key; a captured Just Works or Passkey pairing can be cracked offline. Do not use it for new products.
- **LE Secure Connections** (4.2 and later) uses P-256 elliptic-curve Diffie-Hellman. A passive eavesdropper cannot derive the key. Protection against an active man in the middle depends on the association model.

| Association model | Needs | MITM protection |
|---|---|---|
| Just Works | Nothing | No |
| Numeric Comparison | Display + yes/no on both sides | Yes |
| Passkey Entry | Display on one side, keyboard on the other (or a fixed passkey printed on the device, weaker) | Yes |
| Out of Band (NFC, QR code) | An OOB channel | Yes, if the OOB channel is protected |

The stack picks the model from the IO capabilities both sides declare (DisplayOnly, DisplayYesNo, KeyboardOnly, NoInputNoOutput, KeyboardDisplay). A headless device with NoInputNoOutput gets Just Works; add a button-press window ("press the button within 30 s to allow pairing") to limit who can pair.

Security levels (LE Security Mode 1): level 1 no security; level 2 encryption with unauthenticated pairing; level 3 encryption with authenticated (MITM-protected) pairing; level 4 authenticated LE Secure Connections with a 128-bit key. "Secure Connections Only" mode means level 4 for everything.

Rules:

- Require level 2 or above for every characteristic except device information; level 3 or 4 for commands, configuration and OTA.
- Require 16-byte encryption keys (refuse smaller key sizes).
- Size the bond table (each bond costs flash for keys and CCCD states), decide what happens when it is full (refuse new bonds, or drop the oldest), and offer a "forget all bonds" action on the device.
- Handle a phone that deleted its bond while the device kept it: pairing fails or encryption fails with "key missing"; let the user clear the bond on the device side (button) rather than forcing a factory reset.
- On iOS, pairing starts when the app touches a characteristic that needs encryption; on Android the app can call `createBond()` first. Design the app flow for both.

## 7. Privacy

Address types:

| Type | Behaviour | Use |
|---|---|---|
| Public | IEEE-assigned, fixed for life | Infrastructure where tracking is irrelevant |
| Random static | Fixed for a power cycle or for life | Most simple peripherals |
| Resolvable private (RPA) | Changes periodically; bonded peers resolve it with the IRK | Wearables, phones, anything a person carries |
| Non-resolvable private | Changes, cannot be resolved | Broadcast-only beacons that should not be tracked |

- An RPA is 24 bits of random data plus a 24-bit hash computed with the IRK; a bonded central resolves it, others see unrelated addresses. Since 4.2 the controller resolves addresses in hardware (resolving list), which lets filter accept lists work with RPAs.
- The GAP specification recommends rotating the RPA every 15 minutes; Core 6.1 adds randomised rotation (8 to 15 minutes by default, per press coverage of the 6.1 release).
- An RPA protects nothing if the advertising data carries a serial number, a fixed name like "Lamp-7A21F3", or a stable manufacturer-data field. Rotate or encrypt those too.

## 8. OTA over BLE

| Method | Platform | Transport | Image verification |
|---|---|---|---|
| MCUmgr image management over SMP | Zephyr, nRF Connect SDK, any MCUboot target | SMP service `8D53DC1D-1DB7-4CD3-868B-8A527460AA84`, one characteristic `DA2E7828-FBCE-4E01-AE9E-261174997C48`: requests as write without response, responses as notifications | MCUboot verifies the signature (ECDSA P-256, Ed25519 or RSA) at boot |
| Nordic Secure DFU (buttonless) | Legacy nRF5 SDK (maintenance mode) | DFU service 0xFE59 | Signed init packet (ECDSA P-256, generated with nrfutil) checked by the bootloader |
| ESP BLE OTA profile (esp-iot-solution) | ESP32 family, ESP-IDF | Service 0x8018, 4096-byte sectors with CRC-16 per sector and command | CRC-16 only: add signature verification (ESP-IDF secure boot v2, or ESP-IDF's signed-app verification without hardware secure boot) |
| Custom GATT service | Any | Your design | Your design: verify a signature before marking the image bootable |

MCUmgr flow with MCUboot (swap-based):

1. Upload the signed image to the secondary slot (`mcumgr image upload` or the nRF Connect Device Manager app).
2. Mark it for a test boot (`image test <hash>`), reset.
3. MCUboot verifies the signature, swaps, boots the new image.
4. The new image runs its self-test and confirms itself (`boot_write_img_confirmed()` in Zephyr) or the tool sends `image confirm`; an unconfirmed image is reverted on the next reset.

Rules for any BLE OTA:

- Verify a cryptographic signature on the whole image, with a public key the device already holds, before marking it bootable; the bootloader verifies again at every boot. Link encryption and a CRC or SHA-256 only show that the bytes arrived intact from whoever was connected. Mechanics: `embedded-firmware/references/mcuboot-and-secure-ota.md`.
- Require an authenticated, encrypted link (security level 3 or 4) for the OTA characteristic, or an application-level authorisation step.
- Check preconditions: battery above a threshold, machine idle (`embedded-firmware/references/webui-and-ota.md` section 7).
- Resume after a disconnect from the last written offset instead of starting over.
- Expect seconds per megabyte in the best case (1 MiB at the 1.3 Mbit/s bound is 6.4 s, computed) and much longer with phones that limit packets per event, plus flash erase and write time on the device. Request a fast connection interval and 2M PHY for the transfer.
- Send Service Changed after a GATT change; otherwise a bonded iPhone may keep the old handles until Bluetooth is toggled.

## 9. Stacks

| Stack | Where | Notes |
|---|---|---|
| Apache NimBLE | ESP-IDF (option), Apache Mynewt, RIOT, others | BLE only; ESP-IDF documents that it needs less heap and flash than Bluedroid |
| ESP-Bluedroid | ESP-IDF | Classic Bluetooth and BLE; choose it only when the product needs Classic (A2DP, SPP) on the original ESP32 |
| Zephyr Bluetooth host | Zephyr, nRF Connect SDK | Full host; controller is Zephyr's open-source link layer or, in nRF Connect SDK, Nordic's SoftDevice Controller |
| Nordic SoftDevice (S112/S132/S140) | Legacy nRF5 SDK | Binary host + controller; nRF5 SDK is in maintenance mode; new designs use nRF Connect SDK |
| BlueZ | Linux gateways | `bluetoothctl`, `btmgmt`, `btmon`; D-Bus API for applications |
| Vendor stacks | Silicon Labs, TI, ST (STM32WB/WBA), Infineon | Qualified with the vendor's chips; tied to the vendor SDK |

Choose the stack with the chip: NimBLE on ESP32 unless Classic is needed; nRF Connect SDK (Zephyr host + SoftDevice Controller) on nRF52/nRF53/nRF54; the vendor stack elsewhere. The stack decides how the controller is qualified; using a qualified module and stack keeps the Bluetooth SIG listing (Declaration ID) simple.

## 10. Testing tools

- **nRF Connect for Mobile** (Android, iOS): scan, connect, read/write/notify, request MTU and PHY (Android), log parameters. First tool for any GATT question.
- **nRF Connect for Desktop** with an nRF52 DK or dongle: Bluetooth LE app, Power Profiler for current, Programmer.
- **nRF Sniffer for Bluetooth LE** (nRF52840 dongle or DK) as a Wireshark capture interface: follows advertising and connections, shows LL control PDUs (connection updates, length and PHY negotiation). To decrypt LE Secure Connections traffic it needs the LTK (export it from a debug build).
- **btmon** on Linux: records the HCI traffic of the local adapter (`btmon -w trace.btsnoop`); opens in Wireshark.
- **Android HCI snoop log**: Developer options, "Enable Bluetooth HCI snoop log", reproduce, then take a bug report; the log is inside.
- **iOS**: PacketLogger (Additional Tools for Xcode) with Apple's Bluetooth logging profile installed on the iPhone.

What to check in every trace:

1. The connection parameters actually used (LL_CONNECTION_UPDATE_IND), not just what the peripheral requested.
2. ATT Exchange MTU result, LL_LENGTH_REQ/RSP (DLE) and LL_PHY_UPDATE_IND.
3. Encryption start and the security level before any protected characteristic is accessed.
4. Packets per connection event during bulk transfer.
5. Disconnect reason codes (0x08 supervision timeout, 0x13 remote user terminated, 0x3D MIC failure).

Test matrix: one recent iPhone, one older iPhone still supported, two or more Android phones from different vendors (Samsung, Google Pixel, a budget phone), plus the gateway if there is one. Test background behaviour (app suspended, screen off) and reconnection after the phone walks out of range and back.

## 11. Corrections to common advice

- **"The supervision timeout must exceed (1 + latency) x interval x 4."** The Core Specification (Vol 6 Part B 4.5.2, Core 6.2 HTML edition) says x 2: connSupervisionTimeout shall be larger than (1 + connPeripheralLatency) x connInterval x 2. The x 4 figure appears to come from Nordic's SoftDevice header, which writes the same rule in raw units: `conn_sup_timeout * 4 > (1 + slave_latency) * max_conn_interval`, where the timeout is in 10 ms units and the interval in 1.25 ms units (10 / 1.25 / 2 = 4). In milliseconds the factor is 2. A x 4 check wrongly rejects valid sets such as 100 ms / latency 4 / 1500 ms.
- **"iOS requires a 2 to 6 s supervision timeout and interval max x (latency + 1) <= 2 s."** That was the 2017 guidance (QA1931). Apple's guidelines as quoted by Apple in 2024 allow 6 to 18 s and 6 s. Check the current release of the Accessory Design Guidelines.
- **"MTU 517 gives 512-byte packets."** The link layer carries at most 251 octets per packet; a large MTU only saves ATT/L2CAP headers by fragmenting one notification over several LL packets.
- **"Encrypted link plus a CRC or SHA-256 makes BLE OTA safe."** Only a signature check with a key held on the device proves the image came from you. Verify it before marking the image bootable.
- **"Just Works with LE Secure Connections is secure."** It stops passive eavesdropping but not an active man in the middle during pairing. Use an authenticated association model, or limit pairing to a short, user-initiated window.

## Sources

- Bluetooth SIG, Core Specification v6.2 (HTML), https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core-62/out/en/index-en.html and Link Layer specification page https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core-62/out/en/low-energy-controller/link-layer-specification.html — section structure (4.5.1 connection events, 4.5.2 supervision timeout, 4.6.50 shorter connection intervals). The connection-parameter ranges, steps and the x2 rule are cited from Vol 6 Part B 4.5; the tool could not render the body of that section, so the rule was cross-checked against Nordic's SoftDevice documentation below.
- Nordic Semiconductor SoftDevice `ble_gap_conn_params_t`, as published at https://docs.embassy.dev/nrf-softdevice-s140/git/default/struct.ble_gap_conn_params_t.html — units, the raw-unit form `conn_sup_timeout * 4 > (1 + slave_latency) * max_conn_interval`, and its statement of the spec requirement in milliseconds with factor 2.
- Bluetooth SIG, Bluetooth Core 6.2 feature overview, https://www.bluetooth.com/bluetooth-core-6-2-feature-overview — Shorter Connection Intervals (375 µs, 125 µs resolution, negotiation, compatibility).
- Bluetooth SIG blog, Just released: Bluetooth Core 6.3, https://www.bluetooth.com/de/blog/just-released-bluetooth-core-6-3/ — release date 6 May 2026 and features.
- BleepingComputer, Bluetooth 6.1 enhances privacy with randomized RPA timing, May 2025, https://www.bleepingcomputer.com/news/security/bluetooth-61-enhances-privacy-with-randomized-rpa-timing — secondary source for 6.1 RPA timing.
- Apple, Technical Q&A QA1931, https://developer.apple.com/library/archive/qa/qa1931/_index.html (updated 2017-09-26) — 2017 connection and advertising guidance.
- Apple Developer Forums, thread 756572, https://developer.apple.com/forums/thread/756572 (June 2024) — Apple engineer guidance and quoted Accessory Design Guidelines rules (unverified against the guidelines PDF, https://developer.apple.com/accessories/Accessory-Design-Guidelines.pdf: it refused automated fetches again in October 2026).
- Nordic DevZone, Repeated connection interval updates on iOS 26, https://devzone.nordicsemi.com/f/nordic-q-a/124468/repeated-connection-interval-updates-on-ios-26/549156 — corroborating summary of the current Apple rules.
- Silicon Labs, Selecting Suitable Connection Parameters for Apple Devices, https://docs.silabs.com/bluetooth/8.3.0/mobile-apps-suitable-connection-parameters — cites guideline release R21 (2023-10-12), section 49.6.
- AOSP, "GATT: Move connection parameters to config.xml", https://android.googlesource.com/platform/packages/apps/Bluetooth/+/0ec1e3f%5E%21/ (May 2016) — Android connection priority defaults.
- Android Developers, Android 14 behavior changes: all apps, https://developer.android.com/about/versions/14/behavior-changes-all — MTU 517 behaviour.
- Zephyr Project, SMP transport specification, https://docs.zephyrproject.org/latest/services/device_mgmt/smp_transport.html — SMP over BLE UUIDs and framing.
- Espressif, ESP-IoT-Solution BLE OTA, https://docs.espressif.com/projects/esp-iot-solution/en/latest/bluetooth/ble_ota.html — service UUID, sector size, CRC-16, no signature verification.
- Espressif, ESP-IDF Bluetooth LE overview, https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/ble/overview.html — Bluedroid versus NimBLE.
- Throughput and packet-time figures computed with `iot-systems/scripts/ble_conn_check.py` from the packet formats above.
