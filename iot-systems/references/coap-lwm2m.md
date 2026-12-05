# CoAP and LwM2M

Use this file to decide between CoAP/LwM2M and MQTT, to design CoAP exchanges (confirmable messages, observe, block-wise transfer), to secure them (DTLS 1.2 with Connection ID, DTLS 1.3, OSCORE), and to build an LwM2M client: object model, bootstrap, registration, observation and firmware update through object /5. Elsewhere: MQTT design in `iot-systems/references/mqtt.md`; protocol choice and energy per report in `iot-systems/references/iot-architecture.md`; device identity, key storage and provisioning in `iot-systems/references/security-and-provisioning.md`; fleet rollout and device-management services in `iot-systems/references/fleet-ota-and-backend.md`; NB-IoT and LTE-M power modes (PSM, eDRX) and LoRaWAN in `iot-systems/references/lpwan-and-cellular.md`; modem hardware in `peripherals/references/communication-modules.md` (section 8); signed images, MCUboot and rollback in `embedded-firmware/references/mcuboot-and-secure-ota.md`; Zephyr setup in `embedded-firmware/references/rtos-and-zephyr.md`; persisting counters and keys in `embedded-firmware/references/persistence-and-power-fail.md`.

## Quick rules

- Pick CoAP/LwM2M for battery devices on NB-IoT or LTE-M that sleep in PSM, for operator-managed fleets, and where a standard device-management model (reboot, firmware, connectivity stats) is wanted. Pick MQTT for always-connected devices and when the cloud platform speaks only MQTT.
- CoAP runs over UDP: every confirmable (CON) message is retransmitted with a randomised, doubling timeout (2 to 3 s first, 4 retries). Design for a request taking up to 93 s to fail.
- Message ID detects duplicates of one message; the token matches a response to its request. Do not confuse them, and make handlers idempotent anyway.
- Keep each CoAP message under 1152 bytes (payload under 1024) unless the path MTU is known. Move anything larger with block-wise transfer (Block2 down, Block1 up).
- Use Observe instead of polling. A server must send a confirmable notification at least every 24 hours so that dead observers are removed.
- Secure with DTLS 1.2 plus Connection ID (RFC 9146) on NAT-ed cellular links, or DTLS 1.3, or OSCORE. Without Connection ID, a NAT rebinding forces a full handshake after every sleep.
- Use the RFC 7925 profile: TLS_PSK_WITH_AES_128_CCM_8 for PSK, TLS_ECDHE_ECDSA_WITH_AES_128_CCM_8 for raw public keys and certificates.
- LwM2M versions (OMA SpecWorks): 1.0 (Feb 2017), 1.1 (July 2018, 1.1.1 June 2019), 1.2 (Nov 2020, 1.2.1 Dec 2022, 1.2.2 June 2024). Build new clients on 1.1 or later; most open-source servers and clients cover 1.1.
- Provision through a bootstrap server, not by hard-coding the management server. Keep the bootstrap credentials separate from the operational ones.
- Set the registration lifetime from the network: shorter than the NAT binding timeout if the server must reach the device, otherwise use queue mode and let the device send Update when it wakes.
- Firmware update (/5): prefer pull (Package URI) over push for anything above a few kilobytes; report every state change; reject packages whose signature fails with Update Result 5 before the state reaches Downloaded.
- Verify the image signature on the device before executing Update and again in the bootloader. A CoAP or DTLS integrity check is not a signature.

## 1. CoAP/LwM2M or MQTT

| Criterion | CoAP / LwM2M | MQTT |
|---|---|---|
| Transport | UDP (also TCP/TLS per RFC 8323) | TCP |
| Connection state | None at the transport; DTLS session optional | TCP + TLS session, kept alive |
| Fits PSM / long sleep | Yes: send, wait for ACK, sleep | Poor: reconnect + TLS handshake per wake, or keep-alive traffic |
| Server-to-device | Server sends requests while the NAT binding lives; queue mode otherwise | Broker pushes on the open connection |
| Data model | REST resources; LwM2M standard objects | Free-form topics and payloads |
| Device management | Built into LwM2M (reboot, FOTA, connectivity, location) | Build it yourself or use a cloud's jobs/shadow |
| Fan-out | Through a server / application | Native publish/subscribe |
| Cloud support | Operator platforms, AVSystem Coiote, Leshan, some cloud services | Every IoT cloud |

A device on NB-IoT that reports once an hour and must last years on a battery is the typical LwM2M case. A Wi-Fi controller on mains power that needs commands within a second is the typical MQTT case.

## 2. CoAP essentials (RFC 7252)

Message layout: 4-byte header (version 2 bits = 1, type 2 bits, token length 4 bits, code 8 bits, message ID 16 bits), a token of 0 to 8 bytes, options (delta-encoded numbers), then 0xFF and the payload. Default ports: 5683 (coap) and 5684 (coaps over DTLS).

| Type | Meaning |
|---|---|
| CON (0) | Confirmable: retransmitted until an ACK or RST arrives |
| NON (1) | Non-confirmable: sent once |
| ACK (2) | Acknowledges a CON; may carry the response (piggybacked) |
| RST (3) | The receiver cannot process the message (for example an unknown token) |

Codes read as class.detail: requests 0.01 GET, 0.02 POST, 0.03 PUT, 0.04 DELETE; success 2.01 Created, 2.02 Deleted, 2.04 Changed, 2.05 Content; client errors 4.00, 4.01, 4.04, 4.05, 4.13; server errors 5.xx.

Message ID versus token:

- The **message ID** pairs a CON with its ACK/RST and lets the receiver drop duplicates of the same message. It is only meaningful within EXCHANGE_LIFETIME (247 s by default).
- The **token** is chosen by the client and pairs a response with its request, including a separate response that arrives later in its own CON. Use random tokens of at least 4 bytes on the open internet.
- A request repeated by the application (after a timeout, after a reboot) gets a new message ID and is a new request to the server. End-to-end idempotency is the application's job: use PUT for "set state", or a request ID in the payload, exactly as with MQTT (`iot-systems/references/mqtt.md` section 2).

Transmission parameters (RFC 7252 section 4.8):

| Parameter | Default |
|---|---|
| ACK_TIMEOUT | 2 s |
| ACK_RANDOM_FACTOR | 1.5 |
| MAX_RETRANSMIT | 4 |
| NSTART | 1 (one outstanding interaction per server) |
| DEFAULT_LEISURE | 5 s (multicast response spreading) |
| PROBING_RATE | 1 byte/s (to a peer that does not answer) |
| MAX_TRANSMIT_SPAN (derived) | 45 s |
| MAX_TRANSMIT_WAIT (derived) | 93 s |
| EXCHANGE_LIFETIME (derived) | 247 s |
| NON_LIFETIME (derived) | 145 s |

Worked example (computed from the table): the first timeout is random in 2 to 3 s and doubles after each retransmission. With the worst-case start of 3 s, the client sends at 0, 3, 9, 21 and 45 s and gives up at 93 s. On a link where the radio costs current while it waits for the ACK, shorten this deliberately (some stacks allow ACK_TIMEOUT changes) only if every peer agrees; otherwise accept that a lost server costs 93 s of awake time and plan the battery for it.

Message size: RFC 7252 section 4.6 gives 1152 bytes per message and 1024 bytes of payload as safe upper bounds when the path MTU is unknown (assume an IP MTU of 1280 bytes). DTLS adds its own record overhead: 13-byte header plus 8-byte explicit nonce plus 8-byte tag with AES-128-CCM-8, 29 bytes in total (computed).

Resource discovery: GET `/.well-known/core` returns the resource list in CoRE Link Format (RFC 6690). Content formats are numbers registered with IANA: 0 text/plain, 40 link-format, 42 octet-stream, 50 JSON, 60 CBOR, 110 SenML+JSON, 112 SenML+CBOR, 11542 LwM2M TLV, 11543 LwM2M JSON, 11544 LwM2M CBOR.

Server side and NAT: a server can only send a request to a device (an Observe notification, an LwM2M Execute) while the NAT binding for the device's UDP flow exists. Cellular UDP bindings are often short, tens of seconds to minutes (common practice; measure on the target network). Section 7 shows how LwM2M handles this.

## 3. Observe (RFC 7641)

The client adds the Observe option (number 6) with value 0 to a GET; the server keeps the client and token in its observer list and sends a notification (a 2.05 response carrying Observe = sequence number) whenever the resource changes. Value 1 deregisters.

- The sequence number is the 24 least significant bits of a strictly increasing counter. A client accepts a notification as newer if it is ahead in 24-bit serial arithmetic, or if more than 128 s have passed since the last one.
- Notifications may be CON or NON. A server sending mostly NON notifications must send a CON at least every 24 hours; if that CON times out, or the client answers any notification with RST, the client is removed from the list.
- Max-Age on a notification says how long the value stays valid. After it expires, the client must not assume the value is current.
- Re-register after the device or server restarts, after a DTLS re-handshake that changed the session, and after a NAT rebinding without Connection ID: the server may still hold the old observation and send to an address that no longer reaches the client.
- In LwM2M, Write-Attributes (`pmin`, `pmax`, `gt`, `lt`, `st`) shape notification timing: `pmin` is the minimum time between notifications, `pmax` the maximum, and `gt`/`lt`/`st` the thresholds and step that trigger one. A temperature resource with `pmin=60&pmax=3600&st=0.5` reports at most once a minute, at least once an hour, and when it moves 0.5 degrees.

## 4. Block-wise transfer (RFC 7959)

Block2 (option 23) carries a large response in pieces; Block1 (option 27) carries a large request body. Size2 (28) and Size1 (60) announce the total size.

- Block size is 2^(SZX + 4) bytes, SZX 0 to 6, so 16 to 1024 bytes. SZX 7 is reserved (BERT over TCP uses it, RFC 8323); a server must answer a request with SZX 7 over UDP with 4.00.
- NUM, the block number, is 4 bits in a 1-byte option, 12 bits in 2 bytes, 20 bits in 3 bytes. The M bit says more blocks follow.
- Late negotiation: the client may ask for a size; the server may answer with a smaller one, and the client must use that size from then on. For Block1, a 4.13 response with a smaller SZX asks the client to retry smaller.
- 4.08 Request Entity Incomplete means blocks were missing or out of order; 4.13 Request Entity Too Large means the server cannot hold the body.

Worked example (computed): a 300 KB firmware image in 512-byte blocks is 600 blocks; NUM up to 599 needs the 2-byte option. With NSTART = 1, blocks go one per round trip. At an assumed 1 s round trip on NB-IoT, the download takes about 600 s; with 1024-byte blocks about 300 s, if the network carries 1100-byte datagrams (1024 payload, about 20 bytes of CoAP header and options, 29 bytes DTLS, 28 bytes UDP/IPv4) without fragmentation. Every lost block costs at least one ACK timeout (2 to 3 s). Measure the real round trip and loss before promising a download time, and keep the device awake (no PSM) for the whole transfer.

Resume: the device can restart a Block2 download from block N after a reboot if it stored N and the image hash; the server must serve the same representation (check ETag).

## 5. Security

| Option | Standard | Notes |
|---|---|---|
| DTLS 1.2 | RFC 6347 (2012) | Widely implemented (Mbed TLS, tinydtls, wolfSSL). Session tied to the IP address and port |
| DTLS 1.2 Connection ID | RFC 9146 (2022) | Records carry a CID, so a session survives NAT rebinding. Mbed TLS lists it as completed on its roadmap |
| DTLS 1.3 | RFC 9147 (2022) | Built-in CID, shorter handshake. Mbed TLS's roadmap (checked October 2026) has no DTLS 1.3 item; wolfSSL announced DTLS 1.3 support (check the version) |
| OSCORE | RFC 8613 (2019) | Protects the CoAP message itself (COSE), works through proxies and over any transport; needs keys, from provisioning or EDHOC (RFC 9528, 2024). LwM2M 1.1 adds the OSCORE object (21) |
| CoAP over TLS | RFC 8323 (2018) | CoAP over TCP/TLS/WebSockets; for firewalls that block UDP |

Credential modes (RFC 7252 section 9; LwM2M Security object /0 resource 2):

| Mode | LwM2M value | Cipher suite (RFC 7252 / RFC 7925) | Cost |
|---|---|---|---|
| Pre-shared key | 0 | TLS_PSK_WITH_AES_128_CCM_8 | Least code and RAM; a key per device to manage |
| Raw public key | 1 | TLS_ECDHE_ECDSA_WITH_AES_128_CCM_8, secp256r1 | ECDSA on the device, no certificate parsing |
| Certificate | 2 | TLS_ECDHE_ECDSA_WITH_AES_128_CCM_8 | X.509 parsing and validity checks (needs a clock) |
| NoSec | 3 | None | Lab only |
| Certificate with EST | 4 | As certificate | Certificates enrolled over EST |

Rules:

- One identity per device. A fleet-wide PSK means one extracted key compromises every device.
- Enable Connection ID on both ends for NAT-ed cellular, or the device pays a full handshake (several round trips and an ECDHE computation in certificate or RPK mode) after every sleep longer than the NAT timeout.
- Resume sessions instead of full handshakes where Connection ID is not available (session resumption or tickets, common practice).
- Store keys in a secure element or the modem's secure storage where available (the nRF91 modem can hold DTLS credentials; check the vendor's documentation for the module in use).
- OSCORE replay protection depends on the sender sequence number; persist it (or a window bound) across reboots like any security counter.

## 6. LwM2M versions

From the OMA SpecWorks release directory (folder dates; checked October 2026):

| Version | Approved | Main additions |
|---|---|---|
| 1.0 | 2017-02-08 (1.0.1 2017-07-04, 1.0.2 2018-02-09) | Core model, CoAP/UDP and SMS bindings, TLV and JSON formats |
| 1.1 | 2018-07-10 (1.1.1 2019-06-17) | Cellular IoT (non-IP data delivery), LoRaWAN binding, CoAP over TCP/TLS, SenML JSON/CBOR, composite operations, Send, OSCORE |
| 1.2 | 2020-11-10 (1.2.1 2022-12-09, 1.2.2 2024-06-13) | MQTT and HTTP transports, LwM2M gateways, optimisations for constrained links, LwM2M CBOR |

No 2.0 release appears in the OMA directory as of October 2026.

## 7. Object model

Everything is addressed as `/{Object ID}/{Object Instance}/{Resource ID}[/{Resource Instance}]`. `/3/0/0` is the Manufacturer resource of instance 0 of the Device object. Objects are defined in XML in the OMA registry; the registry also holds objects from other organisations and vendors.

| Object | ID | Purpose (registry object versions as of October 2026) |
|---|---|---|
| Security | 0 | Server URIs, Bootstrap-Server flag, Security Mode, keys, Short Server ID, Client Hold Off Time. Object 1.2 |
| Server | 1 | Lifetime (0 = infinite), default pmin/pmax, notification storing when offline, Binding, Registration Update Trigger, Bootstrap-Request Trigger, communication retry counters (17 to 20). Object 1.2 |
| Access Control | 2 | Per-server rights on object instances (needed with more than one server) |
| Device | 3 | Manufacturer, model, serial, firmware version, Reboot (mandatory), Error Code (mandatory), Supported Binding and Modes (mandatory), battery, memory, time. Object 1.2 |
| Connectivity Monitoring | 4 | Bearer, signal strength, link quality, IP addresses, cell ID |
| Firmware Update | 5 | Package, Package URI, Update, State, Update Result (section 9). Object 1.2 |
| Location | 6 | Latitude, longitude, altitude, timestamp |
| Connectivity Statistics | 7 | Bytes and packets sent and received over a collection period |
| OSCORE | 21 | OSCORE security context (LwM2M 1.1) |

Device Error Code (/3/0/11) values: 0 no error, 1 low battery, 2 external power off, 3 GPS failure, 4 low signal strength, 5 out of memory, 6 SMS failure, 7 IP connectivity failure, 8 peripheral malfunction, 16 to 32 device-specific. Map your own fault codes into 16 to 32 and document them.

Data formats: plain text and opaque for single resources; TLV and LwM2M JSON (1.0); SenML JSON and SenML CBOR (1.1); LwM2M CBOR (1.2). Use SenML CBOR or LwM2M CBOR on NB-IoT, where every byte costs airtime.

Custom objects: model application data (a pump controller's setpoints, a vending machine's counters) as an object with typed resources rather than one opaque blob, so generic servers can read and observe single values. Register the object ID with OMA, or use an ID from the vendor-specific range listed in the registry.

## 8. Interfaces and operations

| Interface | Operations | Direction |
|---|---|---|
| Bootstrap | Bootstrap-Request, Write, Read (1.1), Discover, Delete, Bootstrap-Finish | Client asks; bootstrap server writes /0 and /1 instances |
| Client Registration | Register, Update, De-register | Client to server |
| Device Management and Service Enablement | Read, Write, Execute, Create, Delete, Discover, Write-Attributes; Read-/Write-Composite (1.1) | Server to client |
| Information Reporting | Observe, Cancel Observation, Notify; Observe-Composite and Send (1.1) | Server subscribes; client notifies or sends |

Registration over CoAP:

```text
Client -> Server   CON POST /rd?ep=acme-7A21F3&lt=86400&lwm2m=1.1&b=U
                   Content-Format: 40 (link-format)
                   </1/0>,</3/0>,</4/0>,</5/0>,</3303/0>
Server -> Client   ACK 2.01 Created   Location-Path: rd/5a3f
...
Client -> Server   CON POST /rd/5a3f            (Update: before the lifetime runs out, or after an IP change)
Client -> Server   CON DELETE /rd/5a3f          (De-register before a planned shutdown)
```

`ep` is the endpoint client name (unique, stable; derive it from the IMEI or the factory ID), `lt` the lifetime in seconds, `b` the binding (U = UDP, S = SMS; 1.1 adds T = TCP and N = non-IP, and signals queue mode with a separate `Q` parameter instead of the 1.0 binding letters such as `UQ`). The server drops a client that does not Update within its lifetime.

Queue mode: the client tells the server it is not always reachable. The server stores its requests and sends them right after the client's next Register or Update, while the NAT binding is fresh. Combine queue mode with PSM: wake, Update (or Send data), process queued server requests, wait briefly for more, sleep.

Send (1.1): the client pushes resource values without a prior Observe, which suits "wake, report, sleep" devices better than observations. The server's Mute Send resource (/1/x/23) can disable it.

## 9. Bootstrap and registration flow

1. **Factory:** the device holds a bootstrap server URI and bootstrap credentials (Security instance with Bootstrap-Server = true), or full operational credentials (factory bootstrap).
2. **Client-initiated bootstrap:** after Client Hold Off Time (/0/x/11), the client sends Bootstrap-Request with its endpoint name. The bootstrap server deletes and writes Security and Server instances for the operational server(s), then sends Bootstrap-Finish. The client purges the bootstrap account after Bootstrap-Server Account Timeout (/0/x/12) if set.
3. **Registration** with each operational server, with the lifetime from /1/x/1.
4. **Recovery:** if registration fails after the retry policy (Communication Retry Count, Retry Timer with exponential growth, Sequence Delay Timer, Sequence Retry Count in /1/x/17..20), fall back to bootstrap again. Execute /1/x/9 (Bootstrap-Request Trigger) lets a server force re-bootstrap, for example to move a fleet to a new server.

Lifetime worked example (computed): with lifetime 86400 s and a device behind a NAT whose UDP bindings expire after 60 s, the server can reach the device only in the first minute after each Update. Either (a) accept that server requests wait for the next Update (queue mode, the usual choice on cellular), or (b) send a small Update every 50 s, which on NB-IoT would keep the radio from ever entering PSM. Do not choose (b) for battery devices.

## 10. Firmware update (object /5)

Resources (registry object 5, version 1.2):

| ID | Name | Op | Notes |
|---|---|---|---|
| 0 | Package | W | Push: the server writes the image (block-wise Block1) |
| 1 | Package URI | RW | Pull: the server writes a URI; the client downloads. Empty string cancels |
| 2 | Update | E | Install the downloaded package; allowed only in state Downloaded |
| 3 | State | R | 0 Idle, 1 Downloading, 2 Downloaded, 3 Updating |
| 5 | Update Result | R | See below; reset to 0 when a download or update starts |
| 6, 7 | PkgName, PkgVersion | R | Of the downloaded package |
| 8 | Firmware Update Protocol Support | R | 0 CoAP, 1 CoAPS, 2 HTTP 1.1, 3 HTTPS 1.1, 4 CoAP over TCP, 5 CoAP over TLS |
| 9 | Firmware Update Delivery Method | R | 0 pull only, 1 push only, 2 both |
| 10 | Cancel | E | Object 1.2 |
| 11 to 14 | Severity, Last State Change Time, Maximum Defer Period, Automatic Upgrade at Download | | Object 1.2 deferral support |

Update Result values: 0 initial, 1 success, 2 not enough flash, 3 out of RAM during download, 4 connection lost during download, 5 integrity check failure, 6 unsupported package type, 7 invalid URI, 8 firmware update failed, 9 unsupported protocol, 10 cancelled, 11 deferred.

State machine (as implemented by a client):

```text
Idle(0) --Write Package / Package URI--> Downloading(1)
Downloading(1) --image complete AND signature valid--> Downloaded(2)
Downloading(1) --error--> Idle(0) with Update Result 2/3/4/5/6/7/9
Downloaded(2) --Execute Update--> Updating(3) --reboot, bootloader verifies, self-test--> Idle(0), Result 1
Updating(3) --install or self-test fails, rollback--> Idle(0) with Result 8 (or Downloaded, per client)
Any --Write empty Package URI / Execute Cancel--> Idle(0), Result 10 (1.2)
```

Push or pull:

- **Pull (Package URI)** is the default choice: the server stays out of the data path, the client downloads with CoAP Block2 or HTTPS range requests and can resume, and a CDN or file server carries the load.
- **Push (Package)** needs no file server and works where the device cannot reach one, but the server must drive every block and the transfer restarts from zero if the server or the client loses state. Keep it for small images or closed networks.

Device-side rules:

1. Check preconditions before accepting a download (battery level, free flash, idle state); report Result 2 or a deferral instead of failing halfway.
2. Write into the secondary slot only. Never overwrite the running image.
3. When the last block arrives, verify the image signature with the public key held on the device (MCUboot ECDSA P-256 or Ed25519, or the vendor's secure-boot scheme). Only a valid signature moves State to Downloaded. A failed signature sets Update Result 5 and erases the slot. The Block2 transfer and the DTLS record layer check transport integrity, not who built the image.
4. On Execute Update, mark the slot for a test boot and reboot. The bootloader verifies the signature again (it is the only trusted check after reset), swaps, and boots.
5. The new image registers, runs a self-test, confirms itself, and reports State 0 with Result 1 and the new PkgVersion and /3/0/3. If it does not confirm, the bootloader reverts and the old image reports Result 8.
6. Report every state change (Notify on /5/0/3 and /5/0/5), so the server can retry or alert.

Mechanics of slots, swap, test boot and confirmation: `embedded-firmware/references/mcuboot-and-secure-ota.md`. Zephyr's LwM2M client has a firmware-update object implementation that works with MCUboot; check its Kconfig options for pull support in the Zephyr version you pin.

## 11. Implementations (as of October 2026)

| Project | Role | Status and licence |
|---|---|---|
| Eclipse Leshan | Java server, bootstrap server, client; demo server with web UI | 1.x stable for LwM2M 1.0; 2.x for 1.1 is "in development" with milestone releases (2.0.0-M18 the latest listed); EPL-2.0 or BSD-3-Clause |
| Eclipse Wakaama | C client, server and bootstrap server | No current release: use the latest `main` commit (release 1.0 has known CVEs); LwM2M 1.1 with optional 1.0-only client mode; transports POSIX UDP or tinydtls; EPL-2.0 or BSD-3-Clause |
| Zephyr LwM2M client | C client in Zephyr (4.4.0 current, 3.7 LTS) | Implements LwM2M 1.0.2 by default, 1.1.1 via Kconfig; TLV, JSON, SenML JSON/CBOR, CBOR, plain text; DTLS with PSK or X.509 (`CONFIG_LWM2M_DTLS_SUPPORT`); queue mode; bootstrap |
| AVSystem Anjay | C client library | 3.14.1 (3 Jul 2026); LwM2M 1.1 and most of 1.2; licence changed in 3.10.0 (commercial use needs a free registration; SMS binding, EST and HSM support are commercial) |
| AVSystem Coiote IoT Device Management | Commercial LwM2M server and test platform | Anjay's README recommends it for client development and interoperability testing |

Choose: Leshan's demo server on a laptop for development and protocol traces; Zephyr's client or Anjay on the device (Wakaama if you need a permissive C library and will track `main`); a commercial server (Coiote, an operator platform) or a Leshan-based server you operate for production.

## 12. Testing and debugging

- Run the Leshan demo server locally; it shows registrations, lets you Read/Write/Execute/Observe from a browser, and exposes the device's object tree.
- Capture with Wireshark: it dissects CoAP and LwM2M TLV; for DTLS, give it the PSK (Preferences, Protocols, DTLS) or the session keys to see inside.
- Test the bad paths on the bench: server unreachable (93 s CON timeout), NAT rebinding (change the device's source port or IP, check the server still reaches it with Connection ID), lifetime expiry, bootstrap fallback, firmware download interrupted at 50 %, signature failure (flip a byte in the image: expect Result 5), self-test failure (expect rollback and Result 8).
- Measure the energy of one report cycle (wake, attach or resume, Update/Send, wait for ACK, sleep) with a power analyser; it decides the battery size more than any datasheet figure.

## 13. Corrections to common advice

- **"An integrity check on the firmware package is enough."** Update Result 5 is called "integrity check failure", but a hash or the transport's integrity protection only shows the bytes arrived intact. Verify a cryptographic signature on the image with a key the device already holds before entering Downloaded and again in the bootloader (`embedded-firmware/references/mcuboot-and-secure-ota.md`).
- **"CoAP de-duplicates, so handlers need not be idempotent."** CoAP de-duplication by message ID covers retransmissions of one message within EXCHANGE_LIFETIME. A client that retries after a timeout or a reboot sends a new message. Use PUT semantics or request IDs.
- **"DTLS works fine over NB-IoT."** Without Connection ID (or DTLS 1.3), the session breaks on every NAT rebinding, and a device that sleeps longer than the binding timeout re-handshakes on every wake. Check that both the client library and the server support RFC 9146.
- **"A long registration lifetime saves energy, and the server can still reach the device."** The lifetime only says how long the registration stays valid. Reachability depends on the NAT binding; use queue mode.

## Sources

- RFC 7252, The Constrained Application Protocol (CoAP), June 2014, https://www.rfc-editor.org/rfc/rfc7252.html — header, message types, transmission parameters and derived times, message size bounds, ports, DTLS cipher suites.
- RFC 7641, Observing Resources in CoAP, September 2015, https://www.rfc-editor.org/rfc/rfc7641.html — Observe option, sequence numbers, 128 s rule, 24-hour CON rule, observer removal, Max-Age.
- RFC 7959, Block-Wise Transfers in CoAP, August 2016, https://www.rfc-editor.org/rfc/rfc7959.html — Block1/Block2/Size1/Size2 option numbers, SZX, NUM, M bit, late negotiation, 4.08 and 4.13.
- RFC 6347 (DTLS 1.2), RFC 9146 (DTLS 1.2 Connection ID), RFC 9147 (DTLS 1.3), RFC 7925 (TLS/DTLS profiles for IoT), RFC 8613 (OSCORE), RFC 9528 (EDHOC), RFC 8323 (CoAP over TCP/TLS), RFC 6690 (CoRE Link Format), RFC 8428 (SenML), https://www.rfc-editor.org/ — security and format references.
- Mbed TLS roadmap, https://mbed-tls.readthedocs.io/en/latest/roadmap/ — Connection ID completed, no DTLS 1.3 item.
- wolfSSL, wolfSSL with DTLS v1.3 support, https://www.wolfssl.com/wolfssl-dtls-v1-3-support/ — DTLS 1.3 announcement (version not stated there).
- OMA SpecWorks, LightweightM2M release directory, https://www.openmobilealliance.org/release/LightweightM2M/ — approved versions and dates.
- OMA SpecWorks, LwM2M 1.2 overview article, https://omaspecworks.org/?p=8615 — 1.2 additions (MQTT, HTTP, gateways) and 1.1 additions.
- OMA LwM2M registry, objects 0, 1, 3 and 5, https://raw.githubusercontent.com/OpenMobileAlliance/lwm2m-registry/prod/0.xml (and 1.xml, 3.xml, 5.xml) — resource lists, Security Mode values, Lifetime semantics, retry resources, Device Error Codes, firmware update states, results, protocols and delivery methods.
- Eclipse Leshan, https://github.com/eclipse-leshan/leshan and its releases page — version support, status, licence.
- Eclipse Wakaama, https://github.com/eclipse-wakaama/wakaama — modes, transports, licence, release warning.
- Zephyr Project, LwM2M, https://docs.zephyrproject.org/latest/services/connectivity/networking/api/lwm2m.html — client versions, formats, DTLS, queue mode, bootstrap; Zephyr releases, https://docs.zephyrproject.org/latest/releases/index.html — 4.4.0 current, 3.7 LTS.
- AVSystem Anjay, https://github.com/AVSystem/Anjay — version, LwM2M coverage, licence, Coiote recommendation.
