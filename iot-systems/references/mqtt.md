# MQTT for devices

Use this file to design the MQTT side of a connected device: protocol version, QoS, sessions, retained and will messages, keep-alive, topics and access control, payloads, brokers and their limits, TLS on a microcontroller, client libraries, offline buffering and backoff, bridging, and OTA delivery. Elsewhere: message identity, store-and-forward and the device twin across protocols in `iot-systems/references/iot-architecture.md`; device identity, certificates and provisioning in `iot-systems/references/security-and-provisioning.md`; fleet OTA rollout and backend ingestion in `iot-systems/references/fleet-ota-and-backend.md`; CoAP and LwM2M in `iot-systems/references/coap-lwm2m.md`; cellular NAT, PSM and LoRaWAN in `iot-systems/references/lpwan-and-cellular.md`; the protocol overview and modem notes in `peripherals/references/communication-modules.md` section 17; browser-based OTA in `embedded-firmware/references/webui-and-ota.md`; signed images and rollback in `embedded-firmware/references/mcuboot-and-secure-ota.md`; persisting counters in `embedded-firmware/references/persistence-and-power-fail.md`.

## Quick rules

- Use MQTT 5.0 when the broker and the client library support it on both ends; it adds reason codes, session expiry, message expiry, will delay, topic aliases and request/response properties. Fall back to 3.1.1 for Azure IoT Hub and old libraries.
- QoS is per hop (client to broker, broker to client), never end to end. Put an application message ID in every command and every telemetry record that must not be counted twice, and make handlers idempotent.
- Default to QoS 1 plus idempotent handling. AWS IoT Core and Azure IoT Hub do not support QoS 2.
- Packet identifiers are reused as soon as the acknowledgement is processed, and the broker assigns its own identifiers toward each subscriber. Never de-duplicate on them across hops.
- Use one client ID per device, fixed for its lifetime, and bind it to the authenticated identity (certificate CN or username) in the broker's ACL. A second connection with the same client ID disconnects the first.
- Publish device status as a retained message, with a matching retained will ("offline"). Publish "online" after CONNACK and "offline" before a deliberate DISCONNECT.
- Never retain commands. Retain state, configuration and status only.
- Set keep-alive below the shortest NAT or firewall idle timeout on the path. AWS IoT Core accepts 30 to 1200 s; Azure IoT Hub caps the client value at 1177 s.
- Topic tree: `<org>/<version>/dev/<device-id>/<channel>`, no leading slash, no spaces, ASCII. Stay within 7 slashes and 256 bytes if AWS IoT Core may ever be the broker.
- Per-device credentials only. A device may publish and subscribe only below its own subtree; backend services use shared subscriptions.
- Send binary payloads (CBOR, protobuf, packed structs) on metered or low-power links; JSON is fine on Wi-Fi and Ethernet. Version every payload schema.
- TLS on an MCU costs about 40 KB of heap per connection with default Mbed TLS buffers (ESP-IDF measurement); dynamic buffers bring it to about 22 KB. Budget it before choosing the MCU.
- Verify the server certificate (CA bundle or pinned CA) after the clock is set; never ship disabled verification. Where firewalls block 8883, use 443 with ALPN (`x-amzn-mqtt-ca` on AWS IoT Core) or MQTT over WebSocket.
- Reconnect with capped exponential backoff and full jitter. Respect broker connect-rate limits (AWS: 1 CONNECT per second per client ID).
- Bound the offline buffer (count and bytes), drop the oldest telemetry first, never drop command acknowledgements, and stamp every record with time and sequence.
- Deliver firmware by URL over HTTPS (or CoAP block-wise), announced over MQTT. Verify the image signature before marking it bootable.

## 1. MQTT 3.1.1 or 5.0

MQTT 3.1.1 became an OASIS Standard on 29 October 2014 (also ISO/IEC 20922). MQTT 5.0 became an OASIS Standard on 7 March 2019. MQTT 3.1 is older and should not be used for new work; Mosquitto's own manual calls MQTT v3 obsolete.

| Feature | 3.1.1 | 5.0 |
|---|---|---|
| Session control | Clean Session flag only (1 = discard, 0 = keep forever) | Clean Start flag plus Session Expiry Interval (0 = end with the connection, 0xFFFFFFFF = never) |
| Error reporting | CONNACK return code; most errors close the socket silently | Reason codes on CONNACK, PUBACK, SUBACK, DISCONNECT (both directions) |
| Will | Sent immediately on unclean close | Will Delay Interval; DISCONNECT with reason 0x04 sends the will on purpose |
| Message lifetime | None | Message Expiry Interval per PUBLISH |
| Topic overhead | Full topic in every PUBLISH | Topic Alias (a 2-byte number replaces the topic after the first use) |
| Flow control | Broker-specific | Receive Maximum (default 65,535 when absent), Maximum Packet Size |
| Request/response | Application convention | Response Topic and Correlation Data properties |
| Metadata | Payload only | User Properties, Content Type, Payload Format Indicator |
| Shared subscriptions | Broker extension | Standard `$share/<group>/<filter>` |
| Retained handling on subscribe | Always sent | Retain Handling 0/1/2, Retain As Published, No Local |
| Server hints | None | Server Keep Alive, Assigned Client Identifier, server redirect |

Choose 5.0 where the broker supports it (Mosquitto, EMQX, HiveMQ and AWS IoT Core do as of October 2026); its reason codes alone save days of field debugging, because a 3.1.1 broker usually just closes the connection on an ACL refusal. Azure IoT Hub is 3.1.1 only (Azure Event Grid's MQTT broker supports 5.0).

Packet size limits from the spec: Remaining Length is a variable byte integer of up to 4 bytes, so the largest packet body is 268,435,455 bytes; a UTF-8 string (topic, client ID, username) is at most 65,535 bytes. Brokers impose far smaller limits (section 11).

## 2. QoS: what it guarantees and what it does not

| QoS | Handshake | Guarantee on one hop | Typical use |
|---|---|---|---|
| 0 | PUBLISH | At most once; lost on any break | High-rate telemetry where the next sample replaces the last |
| 1 | PUBLISH, PUBACK | At least once; duplicates possible after a resend | Telemetry that must arrive, commands, acknowledgements |
| 2 | PUBLISH, PUBREC, PUBREL, PUBCOMP | Exactly once on that hop, within one session | Rarely needed on devices; unsupported by AWS IoT Core and Azure IoT Hub |

How it works, and where it stops:

- **Hops are independent.** A publisher's QoS covers publisher to broker. The broker then delivers to each subscriber at the lower of the publish QoS and the subscription's maximum QoS. A QoS 2 publish to a QoS 0 subscription arrives at most once.
- **Packet identifiers are per session and per direction.** The spec (3.1.1 section 2.3.1, 5.0 section 2.2.1) makes an identifier "available for reuse after the sender has processed the corresponding acknowledgement packet." The broker picks its own identifier for each subscriber session. The number a subscriber sees has no relation to the number the publisher used, and the same number comes back within seconds for a different message.
- **Session state is the guarantee.** QoS 1/2 retries live in the client's and the broker's session state. If either side loses it (clean start, session expiry, a broker restart without persistence, a cluster failover without replication, a device reboot with an outbox in RAM), messages in flight can be lost or delivered twice. A bridge adds another hop with its own state.
- **AWS IoT Core** documents that even QoS 0 messages may be delivered more than once, with a different packet ID and without the DUP flag; message and ACK order are not guaranteed. QoS 2 requests get no PUBACK or SUBACK.
- **Azure IoT Hub** closes the connection when a device publishes at QoS 2, and grants at most QoS 1 on subscriptions.
- **Order.** MQTT keeps the order of messages from one publisher on one topic at one QoS in one session. Shared subscriptions, mixed QoS, retransmission after reconnect and AWS IoT Core all break that assumption. Carry a sequence number when order matters.

End-to-end delivery needs application data:

1. Give every message that changes state an ID: telemetry carries `(boot_count, seq)` from the device; commands carry a backend-assigned `cmd_id` or a per-device increasing `seq`.
2. The receiver keeps the last accepted sequence (per device) or a window of recent IDs, and treats repeats as already done: acknowledge again, act once.
3. Write handlers to be idempotent: "set relay 2 on until 14:05" instead of "toggle relay 2"; "credit = 500 for transaction 8812" instead of "add 500".
4. Store a database row with a unique key on `(device_id, boot_count, seq)` so a duplicate insert fails harmlessly.

Device-side command filter (C, wrap-safe like any 32-bit counter):

```c
// Backend sends {"seq": 4212, "op": "set", ...}; seq increases per device.
static uint32_t s_last_cmd_seq;   // persisted with the settings record (A/B copies)

// Returns true when the command is new. Old or repeated commands are acknowledged
// again but not executed.
bool cmd_is_new(uint32_t seq) {
    if ((int32_t)(seq - s_last_cmd_seq) <= 0) return false;
    s_last_cmd_seq = seq;
    settings_mark_dirty();            // save before acting if the action is irreversible
    return true;
}
```

Persist the counter before executing an irreversible action (opening a valve, vending), otherwise a reboot between action and save repeats it. The persistence patterns are in `embedded-firmware/references/persistence-and-power-fail.md`.

## 3. Sessions

A session holds the client's subscriptions, QoS 1/2 messages in flight in both directions, and (on the broker) QoS 1/2 messages queued while the client is offline.

- **3.1.1:** Clean Session = 1 discards the previous session at connect and when the connection ends. Clean Session = 0 resumes the old session and keeps it after disconnect; brokers expire it by their own setting (Mosquitto `persistent_client_expiration`, never by default).
- **5.0:** Clean Start = 1 discards any existing session at connect. Session Expiry Interval says how long the broker keeps the session after the connection closes: 0 (or absent) ends it with the connection; 0xFFFFFFFF never expires. The broker may lower the value and reports the result in CONNACK.

Patterns:

| Device type | Settings | Why |
|---|---|---|
| Always-connected, mains powered | Clean Start 0, expiry 1 h to 1 day | Commands sent during a short outage are delivered on reconnect |
| Wakes, reports, sleeps | Clean Start 1, expiry 0, desired state in a retained topic | Broker does not pile up messages for a device that is away for days |
| Backend worker | Clean Start 0, shared subscription | Queue survives a worker restart |

Broker queues are bounded: Mosquitto queues 1000 messages per client by default (`max_queued_messages`), EMQX 1000 (`max_mqueue_len`, and it also queues QoS 0 by default), VerneMQ 1000 offline messages. AWS IoT Core keeps persistent sessions for 1 hour by default (MQTT 5 up to 7 days on request). Design so that a device back after a week reads one retained "desired" message instead of 10,000 stale commands.

Session takeover: a new connection with a client ID that is already connected disconnects the old one (AWS IoT Core and Azure IoT Hub document this). Two units flashed with the same ID kick each other off in a loop; derive the client ID from the factory identity, never from a build-time constant.

## 4. Retained messages

A PUBLISH with RETAIN = 1 is stored by the broker as the last value of that topic and sent to every new subscriber. A retained PUBLISH with a zero-length payload deletes the stored message (3.1.1 section 3.3.1.3; AWS IoT Core behaves the same).

- Retain: `status` (online/offline), reported `state`, `desired` configuration, firmware version, capabilities.
- Do not retain: commands (a reconnecting device would replay "open door"), alarms that should fire once, high-rate telemetry.
- MQTT 5 Retain Handling on SUBSCRIBE: 0 = send retained messages at subscribe, 1 = only if the subscription is new, 2 = never. Use 1 on devices that resubscribe after every reconnect.
- AWS IoT Core: retained messages reach a subscriber only when its filter matches the topic exactly; wildcard subscriptions get none. Plan device subscriptions as exact topics there.
- Azure IoT Hub does not store retained messages; it adds an `mqtt-retain` property and forwards the message to the backend.
- Clean up: retired devices leave retained topics behind forever. Delete them (zero-length retained publish) in the decommissioning procedure.

## 5. Will message and status topic

The will (Last Will and Testament) is a message the client registers in CONNECT. The broker publishes it when the network connection closes without a normal DISCONNECT: socket error, keep-alive timeout, or protocol error. In MQTT 5, a DISCONNECT with reason code 0x04 also publishes it.

Status pattern:

1. CONNECT with will topic `acme/v1/dev/<id>/status`, payload `offline` (or `{"online":false}`), QoS 1, will retain = 1.
2. After CONNACK, publish `online` retained to the same topic.
3. Before a planned disconnect (reboot for OTA, power-down), publish `offline` retained, then DISCONNECT. A normal DISCONNECT suppresses the will, so without step 3 the topic says "online" forever.

MQTT 5 Will Delay Interval: the broker waits that many seconds before publishing the will, and cancels it if the client reconnects to the same session first. The will is published at the delay or when the session ends, whichever comes first, so the Session Expiry Interval must be at least the will delay. A 30 to 60 s delay hides Wi-Fi roaming and cellular cell changes from dashboards.

Platform notes: AWS IoT Core publishes the will on unexpected disconnects only and recommends its lifecycle events for connectivity state; Azure IoT Hub sends the will to the telemetry channel with the property `iothub-MessageType = Will`.

## 6. Keep-alive

The client sends some packet (PINGREQ if idle) within each keep-alive period. The server closes the connection if it receives nothing for 1.5 times the keep-alive (both versions, section 3.1.2.10). The field is 16 bits in seconds: maximum 65,535 s (18 h 12 min 15 s); 0 disables it.

Choose the value from the path, not from habit:

- It must be shorter than the shortest idle timeout of any NAT, firewall or carrier gateway on the path, or the connection dies silently and the device only notices on the next publish. Cellular carriers often time out idle TCP flows after minutes (common practice; measure on the target network).
- It sets how fast the backend sees a dead device: about 1.5 times keep-alive plus the will delay.
- Every PINGREQ wakes the radio. On cellular, one exchange can keep the modem in connected mode for seconds after it; a 60 s keep-alive can dominate the energy budget of a device that reports hourly. Use CoAP/UDP or reconnect-per-report for such devices (`iot-systems/references/lpwan-and-cellular.md`).

Broker limits: AWS IoT Core treats a request below 30 s as 30 s and uses 1200 s for 0 or anything above 1200 s. Azure IoT Hub's server-side timeout is at most 1767 s, so the client keep-alive is at most 1177 s. MQTT 5 brokers may impose a value with Server Keep Alive in CONNACK; the client must use it. EMQX's `keepalive_multiplier` defaults to 1.5; Mosquitto's `max_keepalive` defaults to 0 (no limit).

## 7. Topic design

Rules:

- Shape: `<org>/<api-version>/dev/<device-id>/<channel>[/<sub>]`. The device ID level is what ACL patterns substitute, so it must be exactly one level.
- No leading slash (it creates an empty first level), no trailing slash, no spaces, lowercase ASCII, no `+`, `#` or `$` in names.
- Wildcards: `+` matches one level, `#` matches the rest and must be last. Publishers never use wildcards. Topics starting with `$` (such as `$SYS`) are not matched by a leading wildcard; subscribe to `$SYS/#` explicitly.
- Keep it short: the topic is sent in every PUBLISH unless MQTT 5 topic aliases are used (AWS IoT Core allows alias values up to 8).
- Limits to design for: AWS IoT Core allows at most 7 slashes and 256 bytes per topic and 8 filters per SUBSCRIBE; EMQX defaults to 128 levels; Azure IoT Hub uses fixed topic names (`devices/{device-id}/messages/events/` up, `devices/{device-id}/messages/devicebound/#` down) and allows 5 subscriptions per device.

Example tree (5 slashes at the deepest level):

```text
acme/v1/dev/{id}/tele            device -> cloud  QoS 0/1  periodic measurements
acme/v1/dev/{id}/event           device -> cloud  QoS 1    alarms, payments, door opened
acme/v1/dev/{id}/state           device -> cloud  retained reported state, firmware version
acme/v1/dev/{id}/status          device -> cloud  retained online/offline (birth + will)
acme/v1/dev/{id}/cmd/{name}      cloud -> device  QoS 1    commands with seq / cmd_id
acme/v1/dev/{id}/cmd_ack         device -> cloud  QoS 1    {"seq":..,"result":..}
acme/v1/dev/{id}/desired         cloud -> device  retained desired configuration
acme/v1/dev/{id}/ota             cloud -> device  QoS 1    update job: URL, size, version, signature
```

Request/response: with MQTT 5, the backend sets Response Topic (`acme/v1/dev/{id}/cmd_ack`) and Correlation Data (the command ID) on the command; the device copies the correlation data into its answer. With 3.1.1, put the same fields in the payload.

Version the API level (`v1`). When the payload schema changes incompatibly, publish both `v1` and `v2` during the migration instead of breaking deployed devices.

## 8. Access control

- One credential per device: an X.509 client certificate (preferred; the key can live in a secure element or encrypted flash) or a unique username and random password. Never a fleet-wide password.
- Bind the client ID to the authenticated identity. A client chooses its own client ID; an ACL keyed on the client ID alone lets one device's credentials impersonate another device's topics.
- Allow each device to publish only to its own `tele`, `event`, `state`, `status`, `cmd_ack`, and to subscribe only to its own `cmd/#`, `desired`, `ota`. Deny wildcard subscriptions above its subtree.
- Backend services get their own credentials with wider rights, ideally split read and write.

Mosquitto with client certificates: `require_certificate true` and `use_identity_as_username true` make the certificate CN the username; then key the ACL on `%u` (username), not `%c` (client ID):

```text
# mosquitto.conf (listener section)
listener 8883
cafile /etc/mosquitto/ca/device-ca.pem
certfile /etc/mosquitto/certs/broker.pem
keyfile /etc/mosquitto/certs/broker.key
require_certificate true
use_identity_as_username true
acl_file /etc/mosquitto/acl

# /etc/mosquitto/acl  (%u = certificate CN; a pattern applies to every user)
pattern write acme/v1/dev/%u/tele
pattern write acme/v1/dev/%u/event
pattern write acme/v1/dev/%u/state
pattern write acme/v1/dev/%u/status
pattern write acme/v1/dev/%u/cmd_ack
pattern read  acme/v1/dev/%u/cmd/#
pattern read  acme/v1/dev/%u/desired
pattern read  acme/v1/dev/%u/ota

user backend-ingest
topic read acme/v1/dev/+/tele
topic read acme/v1/dev/+/event
```

The substitution pattern must be the whole topic level (Mosquitto manual). EMQX uses `${clientid}` and `${username}` placeholders in its authorization rules and can take the client ID from the certificate. AWS IoT Core binds the identity with policy variables; a sketch (check against AWS's policy examples before use):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {"Effect": "Allow", "Action": "iot:Connect",
     "Resource": "arn:aws:iot:REGION:ACCOUNT:client/${iot:Connection.Thing.ThingName}"},
    {"Effect": "Allow", "Action": "iot:Publish",
     "Resource": "arn:aws:iot:REGION:ACCOUNT:topic/acme/v1/dev/${iot:Connection.Thing.ThingName}/*"},
    {"Effect": "Allow", "Action": "iot:Subscribe",
     "Resource": "arn:aws:iot:REGION:ACCOUNT:topicfilter/acme/v1/dev/${iot:Connection.Thing.ThingName}/cmd/*"},
    {"Effect": "Allow", "Action": "iot:Receive",
     "Resource": "arn:aws:iot:REGION:ACCOUNT:topic/acme/v1/dev/${iot:Connection.Thing.ThingName}/cmd/*"}
  ]
}
```

AWS documents that with these thing variables the MQTT client ID must equal the thing name.

## 9. Shared subscriptions

A shared subscription `$share/<group>/<filter>` delivers each matching message to one member of the group instead of to all subscribers (MQTT 5 section 4.8.2). Mosquitto, EMQX, HiveMQ and AWS IoT Core support it (AWS for both 3.1.1 and 5.0); Azure IoT Hub does not.

- Use it for backend ingest workers: `$share/ingest/acme/v1/dev/+/tele` with N workers scales horizontally and survives one worker restarting.
- Do not use it on devices.
- Order across the group is lost; a worker that needs per-device order must re-sequence by `(device, seq)` or partition by device.
- Offline behaviour differs by broker. AWS IoT Core queues QoS 1 messages for a group whose members have persistent sessions and none are online, and delivers them at up to 20 per second per active subscriber; QoS 0 messages are dropped.

## 10. Payload format and size

Worked example (computed): one record with device-local ID 1234, Unix time 1760000000, temperature 23.5, humidity 45, battery 3.71 V.

| Encoding | Bytes | Notes |
|---|---|---|
| JSON, compact `{"id":1234,"ts":1760000000,"t":23.5,"h":45,"v":3.71}` | 52 | Readable; 61 bytes with default spaces |
| CBOR (RFC 8949), text keys | 35 | 3.71 needs a 9-byte float64 to round-trip; send millivolts as an integer instead |
| CBOR, integer keys 1..5 | 28 | Needs a shared key table (schema) |
| Protocol Buffers (fields 1..5, varints and float) | 21 | Needs `.proto` on both ends; nanopb on MCUs (common practice) |
| Packed little-endian struct (u16, u32, i16 x10, u8, u16 mV) | 11 | Smallest; brittle without a version byte |

Per-message overhead around it (computed from the specs):

- MQTT 3.1.1 QoS 1 PUBLISH: 1-byte fixed header, 1 to 4 bytes Remaining Length, 2 + topic length, 2-byte packet ID. With the 20-byte topic `acme/dev/a1b2c3/tele`, the JSON record above becomes a 78-byte packet and the packed struct a 37-byte packet. MQTT 5 adds at least one property-length byte and saves the topic with an alias.
- PUBACK: 4 bytes (3.1.1) each way per QoS 1 message, plus its TLS and TCP framing.
- TLS record: about 29 bytes with TLS 1.2 AES-GCM (5 header, 8 explicit nonce, 16 tag) and 22 bytes with TLS 1.3 (5 header, 1 inner type, 16 tag).
- TCP/IPv4 headers: 40 bytes per segment without options.

So on a cellular link, a 21-byte protobuf record in its own QoS 1 publish still costs well over 100 bytes on the wire in each direction. Batch records (one publish per minute carrying 6 samples) when latency allows.

Guidance:

- JSON on Wi-Fi/Ethernet; CBOR or protobuf where the bill or the battery counts; packed binary on LoRaWAN (`iot-systems/references/lpwan-and-cellular.md`). Set the MQTT 5 Content Type so tools decode correctly.
- Put a schema version in every payload (`"v":1`, a CBOR key 0, a first byte in a packed struct); backends accept old versions for the life of the fleet.
- Send integers in fixed units (centi-degrees, millivolts, minor currency units), time-stamped in UTC at the source, with the sequence number from section 2. SenML (RFC 8428) is the standard record shape when third parties consume the data.

## 11. Brokers and their limits

Versions and limits as of October 2026, from the vendors' documentation:

| Broker | Version / licence | Relevant defaults and limits |
|---|---|---|
| Eclipse Mosquitto | 2.1.2 (9 Feb 2026); EPL/EDL | MQTT 5.0, 3.1.1, 3.1; single node; `max_inflight_messages` 20, `max_queued_messages` 1000, `max_queued_bytes` 0 (no limit), `max_packet_size` 2,000,000 bytes since 2.1, `message_size_limit` 0, `persistence` false, `allow_anonymous` false unless no listener is configured, TLS 1.3 and 1.2 on listeners; shared subscriptions; bridges |
| EMQX | 6.3 LTS (3 Sep 2026); Business Source License 1.1 from 5.9.0 (free for single-node production; clustering or hosting for third parties needs a commercial licence; each version converts to Apache 2.0 four years after release) | `max_packet_size` 1 MB, `max_topic_levels` 128, `max_clientid_len` 65535, `max_inflight` 32, `max_mqueue_len` 1000, `mqueue_store_qos0` true, `session_expiry_interval` 2 h, `retry_interval` 30 s, `keepalive_multiplier` 1.5, `max_awaiting_rel` 100; rule engine and data integration |
| HiveMQ | Community Edition 2026.5 (Apache 2.0, MQTT 3.1, 3.1.1, 5.0); commercial Enterprise; HiveMQ Cloud | Cloud Serverless and Starter: 5 MB maximum payload; Starter 1 MB/s per client and 10,000 connections; self-managed "Lab" licence 25 connections |
| VerneMQ | 2.2.0 listed as latest GitHub release; Apache 2.0 | Master-less clustering; `max_inflight_messages` 20, `max_online_messages` 1000, `max_offline_messages` 1000 |
| AWS IoT Core | Managed | MQTT 3.1.1 and 5.0; QoS 0/1 only; payload 128 KB; MQTT 5 packet 146 KB; keep-alive 30 to 1200 s; client ID 128 bytes; topic 7 slashes / 256 bytes; 8 filters per SUBSCRIBE; 100 unacknowledged inbound QoS 1 publishes per client; 1 CONNECT per second per client ID; persistent session 1 h default (MQTT 5 up to 7 days); MQTT 5 maximum packet size from the client at least 512 bytes; QoS 1 redelivery for up to 16 min to MQTT 5 subscribers; device SDK flow control defaults of 100 publishes/s and 512 KB/s |
| Azure IoT Hub | Managed | MQTT 3.1.1 (8883, or WebSocket on 443); no QoS 2; no retained storage; fixed topics; 256 KB message; 5 subscriptions per device; one connection per device; keep-alive at most 1177 s. Azure Event Grid's MQTT broker supports 3.1.1 and 5.0 with 512 KB messages |

Choose:

- **One site, under a few thousand devices, own server:** Mosquitto. Turn persistence on, set `max_queued_messages` and `max_packet_size` deliberately, require certificates, monitor `$SYS`.
- **Clustered, rule engine, many integrations:** EMQX (check the licence for your deployment) or HiveMQ Enterprise.
- **Already in AWS or Azure, want device registry, jobs and fleet tooling:** AWS IoT Core or Azure IoT Hub, accepting their MQTT subset (no QoS 2, topic rules, size limits).
- Re-check the limits table before launch; managed-service quotas change and some are adjustable on request.

## 12. TLS and mutual TLS on microcontrollers

RAM. ESP-IDF publishes heap use for its `https_request` example with server verification: 42,196 bytes with default Mbed TLS settings, 38,533 bytes without keeping the peer certificate, and 22,013 bytes with dynamic TX/RX buffers (`CONFIG_MBEDTLS_DYNAMIC_BUFFER` and its free-config and free-CA options). The values change with versions. The large default comes from receive and transmit buffers sized for a full 16 KB TLS record. Options:

- Asymmetric buffers (`CONFIG_MBEDTLS_ASYMMETRIC_CONTENT_LEN`): keep the input buffer large (the server may send 16 KB records) and shrink the output buffer to the largest message you send.
- The Maximum Fragment Length extension (RFC 6066, 512 to 4096 bytes) or TLS 1.3 Record Size Limit (RFC 8449) let the client ask for small records, but only if the server honours it; test with the real broker.
- One TLS connection at a time. An MQTT connection plus a parallel HTTPS OTA download doubles the peak; close MQTT during the download or schedule them.
- Mbed TLS supports TLS 1.3 fully from 3.6.0 (ESP-IDF documentation).

Certificates and keys:

- Verify the server: an ESP-IDF certificate bundle (`crt_bundle_attach`) for public CAs, or the broker's CA (pin the CA, not the leaf, so leaf renewal does not brick devices). Plan for CA rotation: ship at least two trusted roots.
- Certificate validation needs a valid clock. Set time with SNTP (or the modem's network time) before the first TLS connect, and keep a build-time "not before" floor so a device with a dead RTC battery can still validate.
- Client certificates (mutual TLS): one key pair per device, generated on the device or in a secure element, CSR signed by your device CA at production. Store the private key in a secure element (ATECC608, SE050, or the MCU's protected storage), or in encrypted flash at minimum; ESP32-S3/C3/C6 also have a digital signature peripheral that keeps the key out of software reach (check the chip's TRM).
- TLS-PSK costs less RAM and no certificate parsing, but few cloud brokers accept it. Session resumption avoids a full handshake on every reconnect where both sides support it (common practice).

Port 443. Firewalls on customer sites often block 8883. AWS IoT Core accepts MQTT with an X.509 client certificate on port 443 when the client sends the ALPN protocol name `x-amzn-mqtt-ca` in its ClientHello (or `mqtt` with custom authentication). Azure IoT Hub and most brokers offer MQTT over WebSocket on 443 instead. esp-mqtt sets ALPN with `broker.verification.alpn_protos`.

Send SNI (the broker host name) in the ClientHello; AWS requires it for custom domains, configurable endpoints and several other features.

## 13. Client libraries

| Library | Versions / transports | Notes |
|---|---|---|
| ESP-MQTT (Espressif) | MQTT 5.0 and 3.1.1 (`CONFIG_MQTT_PROTOCOL_311`); TCP, TLS, WS, WSS | Part of ESP-IDF up to v5.x; moved out of ESP-IDF in v6.0, add with `idf.py add-dependency espressif/mqtt` (ESP-IDF v6.1 docs, October 2026). Runs its own task; outbox retransmits QoS 1/2 |
| Eclipse Paho C | MQTT 3.1.1 and 5.0 | For Linux gateways (Windows, Linux, macOS) |
| Eclipse Paho Embedded C | MQTTPacket (serialise/deserialise) and MQTTClient-C | Small; you supply network and timer glue |
| coreMQTT (FreeRTOS) | MQTT 5.0 from tag v5.0.2, 3.1.1 from v2.3.1; MIT | No dependencies beyond the C library and your transport |
| Zephyr MQTT | 3.1.0, 3.1.1, 5.0 per client (`protocol_version`); TCP or TLS sockets | Non-blocking `mqtt_input()` / `mqtt_live()` driven by `poll()` in your thread |
| Arduino PubSubClient | 3.1.1 | See `peripherals/references/communication-modules.md` section 17 for its limits |

ESP-MQTT behaviour to know (ESP-IDF v5.5 documentation):

- `session.keepalive` defaults to 120 s; `network.reconnect_timeout_ms` and `network.timeout_ms` default to 10 s; auto-reconnect is on unless `network.disable_auto_reconnect` is set.
- Every publish goes through the outbox. QoS 1/2 messages are retransmitted until acknowledged, even on a clean session (the spec only requires it when resuming a session); `outbox.limit` bounds the outbox in bytes; messages expire after `CONFIG_MQTT_OUTBOX_EXPIRED_TIMEOUT_MS`; `MQTT_EVENT_DELETED` reports a message dropped before acknowledgement (when `MQTT_REPORT_DELETED_MESSAGES` is enabled).
- The outbox is in RAM: it does not survive a reboot. Persist what must survive (section 14).

Minimal ESP-IDF client with TLS, ALPN and a retained will:

```c
#include "mqtt_client.h"
#include "esp_crt_bundle.h"

static const char *ALPN[] = {"x-amzn-mqtt-ca", NULL};   // AWS IoT Core on port 443

static void on_event(void *arg, esp_event_base_t base, int32_t id, void *data) {
    esp_mqtt_event_handle_t ev = data;
    switch ((esp_mqtt_event_id_t)id) {
    case MQTT_EVENT_CONNECTED:
        esp_mqtt_client_publish(ev->client, g_topic_status, "online", 0, 1, 1);
        esp_mqtt_client_subscribe(ev->client, g_topic_cmd, 1);
        break;
    case MQTT_EVENT_DATA:
        cmd_queue_push(ev->topic, ev->topic_len, ev->data, ev->data_len);  // handle in app task
        break;
    default:
        break;
    }
}

void mqtt_start(void) {
    const esp_mqtt_client_config_t cfg = {
        .broker.address.uri = "mqtts://EXAMPLE-ats.iot.REGION.amazonaws.com:443",
        .broker.verification.crt_bundle_attach = esp_crt_bundle_attach,
        .broker.verification.alpn_protos = ALPN,
        .credentials.client_id = g_device_id,               // from factory data, = thing name
        .credentials.authentication.certificate = g_dev_cert_pem,
        .credentials.authentication.key = g_dev_key_pem,    // better: secure element / DS peripheral
        .session.keepalive = 300,
        .session.last_will = {.topic = g_topic_status, .msg = "offline",
                              .qos = 1, .retain = 1},
        .outbox.limit = 32 * 1024,
    };
    esp_mqtt_client_handle_t c = esp_mqtt_client_init(&cfg);
    esp_mqtt_client_register_event(c, ESP_EVENT_ANY_ID, on_event, NULL);
    esp_mqtt_client_start(c);
}
```

Check field names against the ESP-MQTT version you pin; they changed between ESP-IDF 4.x and 5.x. Keep the event handler short and hand data to the application task.

## 14. Offline buffering and reconnect backoff

Offline buffer:

- Keep telemetry in a ring buffer with a fixed capacity in records and bytes. When full, drop the oldest telemetry, but never drop events (payments, alarms) or command acknowledgements: give them a separate, smaller queue that is never overwritten, or persist them.
- Persist across reboots only what matters: a flash ring (FRAM or a log partition with wear levelling) for events, with the same magic/sequence/CRC record framing as settings. Plain telemetry can stay in RAM.
- Stamp each record with UTC time (or monotonic time plus boot count if the clock is not yet set) and the `(boot_count, seq)` ID, so the backend can order and de-duplicate after a long outage.
- Drain at a controlled rate after reconnect (AWS IoT Core caps 100 unacknowledged inbound QoS 1 messages per client; brokers may disconnect a flooding client). Batch several records per publish.
- Use MQTT 5 Message Expiry on commands, so a command queued for an offline device does not execute hours later; with 3.1.1 put an expiry time in the payload and check it on the device.

Reconnect with capped exponential backoff and full jitter (Brooker, AWS Architecture Blog, 2015): wait a random time between 0 and `min(cap, base * 2^attempt)`. Jitter spreads the reconnects of a fleet after a broker restart or a regional outage instead of producing synchronised waves.

```c
#include <stdint.h>
#include "esp_random.h"   // or any hardware RNG

// attempt = 0 for the first retry; reset to 0 after a connection stays up for 60 s.
uint32_t backoff_ms(uint32_t attempt) {
    const uint32_t base = 1000, cap = 300000;        // 1 s base, 5 min cap
    uint32_t exp = attempt > 16 ? cap : base << attempt;
    uint32_t ceiling = exp < cap ? exp : cap;
    return esp_random() % (ceiling + 1);             // full jitter: 0 .. ceiling
}
```

Worked example (computed): 10,000 devices lose the broker at once. Without jitter and with a fixed 5 s retry they arrive as 10,000 CONNECTs every 5 s. With full jitter and a 1 s base, retry 6 spreads over 0 to 64 s, an average of about 156 CONNECTs per second, which stays under AWS IoT Core's default 3000 CONNECTs per second per account.

Also:

- Distinguish network, TLS (expired certificate, wrong clock) and CONNACK refusals (credentials, authorisation). Back off much longer on authorisation failures and log them; retrying will not fix a revoked certificate.
- Reset the attempt counter only after the connection has stayed up for a while.
- On cellular, recreate the data session (PDP context) after N failures, and power-cycle the modem after M (see `peripherals/references/communication-modules.md` section 8.3).

## 15. Bridging

A bridge is a broker acting as a client of another broker, forwarding chosen topics. Use it for a site gateway that keeps local control working when the internet is down and forwards to the cloud when it is up.

Mosquitto bridge on an edge gateway (local devices to a cloud broker):

```text
connection cloud
address broker.example.com:8883
bridge_protocol_version mqttv50
bridge_cafile /etc/mosquitto/ca/cloud-ca.pem
bridge_certfile /etc/mosquitto/certs/gw-site17.pem
bridge_keyfile /etc/mosquitto/certs/gw-site17.key
remote_clientid gw-site17
cleansession false
try_private true
# topic <pattern> <direction> <qos> <local prefix> <remote prefix>
topic dev/+/tele out 1 site/ acme/v1/site17/
topic dev/+/event out 1 site/ acme/v1/site17/
topic dev/+/cmd/# in 1 site/ acme/v1/site17/
```

Notes from the Mosquitto manual: the default direction is `out`; `bridge_protocol_version` defaults to `mqttv311`; `cleansession false` (the default) keeps subscriptions over reconnects; `try_private` (default true) tells a Mosquitto remote it is a bridge so it can avoid loops; `restart_timeout` defaults to a jittered backoff between 5 and 30 s; bridges default to TLS 1.2 (`bridge_tls_version tlsv1.3` available).

- Prevent loops: never bridge the same topic both `in` and `out` unless prefixes keep them apart, and never chain bridges in a ring.
- The bridge is one MQTT client toward the cloud: one certificate for the gateway, which then needs rights for every device below it. Decide whether that is acceptable or whether devices should connect to the cloud directly.
- Size the gateway's queue for the longest internet outage you expect (`max_queued_messages`, `max_queued_bytes`, persistence on).
- EMQX and HiveMQ provide the same function as "MQTT bridge" / data integration connectors.

## 16. Firmware updates over MQTT

- Send a small job message on `acme/v1/dev/{id}/ota`: version, image size, SHA-256, URL (HTTPS or CoAP), and the signature or a reference to a signed manifest. Download over HTTP range requests so a broken download resumes. Chunking a large image through MQTT works with an MQTT-only broker but multiplies per-message overhead and broker load.
- Check preconditions before starting: machine idle, battery above a threshold, not during a payment (`embedded-firmware/references/webui-and-ota.md` section 7 has the safe-state guard).
- Write to the inactive slot. Then verify the image signature with a public key held on the device (ECDSA P-256, Ed25519 or RSA in MCUboot; RSA-3072 PSS, or ECDSA P-256 on the chips that support it, in ESP-IDF Secure Boot V2) before marking the slot bootable. TLS proves only who served the bytes; a SHA-256 in the same message proves only that the bytes match the message. Neither proves the image came from your release process.
- Boot the new image in test mode, run a self-test (network reachable, peripherals answer), then confirm it; otherwise roll back. Mechanics: `embedded-firmware/references/mcuboot-and-secure-ota.md`.
- Report progress and result on `cmd_ack` or `state` (downloading, verifying, rebooting, confirmed, rolled back) with the job ID.
- AWS IoT Jobs, Azure Device Update and LwM2M object 5 (`iot-systems/references/coap-lwm2m.md`) provide this job flow ready-made.

## 17. Corrections to common advice

- **"QoS 2 lets the subscriber de-duplicate by packet identifier."** Wrong on every count. Packet identifiers are scoped to one session in one direction, reused as soon as the acknowledgement is processed, and the broker assigns different identifiers toward each subscriber, so the subscriber never sees the publisher's identifier. QoS 2 only removes duplicates caused by retransmission on one hop within one surviving session. Session loss, bridges and failover break even that, and AWS IoT Core and Azure IoT Hub do not implement QoS 2. End-to-end de-duplication needs an application message ID (device ID plus boot count plus sequence, or a UUID) and idempotent handling (section 2).
- **"TLS (or a SHA-256 hash in the update message) makes OTA safe."** Neither authenticates the image. Verify a cryptographic signature on the image with a key the device already holds before marking it bootable (section 16 and `embedded-firmware/references/mcuboot-and-secure-ota.md`).
- **"Use the client ID in ACL patterns."** The client chooses its client ID. Key ACLs on the authenticated identity (certificate CN as username, or a policy variable bound to the certificate) and make the broker reject a client ID that does not match it.

## Sources

- OASIS, MQTT Version 5.0, OASIS Standard, 7 March 2019, https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html — packet identifiers (2.2.1), keep-alive (3.1.2.10), session expiry (3.1.2.11.2), will and will delay (3.1.2.5, 3.1.3.2.2), property defaults, size limits, shared subscriptions (4.8.2).
- OASIS, MQTT Version 3.1.1, OASIS Standard, 29 October 2014, https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html — Clean Session, keep-alive maximum, retained-message deletion, packet identifier reuse.
- Eclipse Mosquitto: mosquitto.conf(5), https://mosquitto.org/man/mosquitto-conf-5.html (defaults, ACL patterns, certificate options, bridges); mosquitto(8), https://mosquitto.org/man/mosquitto-8.html (versions, shared subscriptions, $SYS); blog, https://mosquitto.org/blog/ (2.1.2 release).
- EMQX: MQTT configuration, https://docs.emqx.com/en/emqx/latest/configuration/mqtt.html (defaults); version lifecycle, https://docs.emqx.com/en/emqx/latest/changes/eol-ee.html (6.3 LTS); licensing FAQ, https://www.emqx.com/en/content/license-faq (BSL 1.1).
- HiveMQ: Community Edition, https://github.com/hivemq/hivemq-community-edition (licence, versions, 2026.5); editions, https://www.hivemq.com/hivemq/editions/ (plan limits); Cloud FAQ, https://hivemq.atlassian.net/wiki/spaces/HCSP/pages/2749857832/What+is+the+maximum+payload+size+and+throughput (5 MB, 1 MB/s).
- VerneMQ: https://github.com/vernemq/vernemq and its releases page (licence, 2.2.0); https://docs.vernemq.com/configuring-vernemq/options.md (queue defaults); https://vernemq.com/intro/index.html (clustering).
- AWS: IoT Core quotas, https://docs.aws.amazon.com/general/latest/gr/iot-core.html (broker limits); MQTT in AWS IoT Core, https://docs.aws.amazon.com/iot/latest/developerguide/mqtt.html (QoS, sessions, retained, shared subscriptions, will); protocols and ports, https://docs.aws.amazon.com/iot/latest/developerguide/protocols.html (ALPN on 443, TLS, SNI); thing policy variables, https://docs.aws.amazon.com/iot/latest/developerguide/thing-policy-variables.html; Device SDK flow-control defaults, https://aws.github.io/aws-iot-device-sdk-js-v2/node/enums/mqtt5.ClientExtendedValidationAndFlowControl.html.
- Microsoft, Communicate with an IoT hub using MQTT, https://learn.microsoft.com/en-us/azure/iot/iot-mqtt-connect-to-iot-hub (updated 2026-04-15) — IoT Hub MQTT subset, keep-alive limit, Event Grid comparison.
- Espressif: ESP-MQTT in ESP-IDF v6.1, https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/protocols/mqtt.html (moved to the component registry) and v5.5, https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/protocols/mqtt.html (defaults, outbox, ALPN, events); Mbed TLS, https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/protocols/mbedtls.html (heap table, TLS 1.3).
- Zephyr MQTT, https://docs.zephyrproject.org/latest/services/connectivity/networking/api/mqtt.html; Eclipse Paho C, https://github.com/eclipse-paho/paho.mqtt.c; Paho Embedded C, https://github.com/eclipse-paho/paho.mqtt.embedded-c; coreMQTT, https://github.com/FreeRTOS/coreMQTT — client capabilities.
- M. Brooker, Exponential Backoff and Jitter, AWS Architecture Blog, 4 March 2015, https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/.
- RFC 8949 (CBOR), RFC 8428 (SenML), RFC 6066, RFC 8449, RFC 8446, https://www.rfc-editor.org/ — payload and TLS record references; overhead figures computed from them.
