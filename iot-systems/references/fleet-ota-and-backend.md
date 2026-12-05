# Fleet OTA, device management and the IoT backend

Use this file to update a fleet safely (signed images, staged rollout, rollback, version reporting), choose a device management service or build one, and design a backend that ingests device data exactly once, stores time series, serves dashboards and alerts, and keeps an eye on device health. Tool statuses are as of October 2026. A runnable minimal ingestion service is in `iot-systems/examples/backend/`. Elsewhere: single-device OTA with a safe-state guard on an ESP32 web page is in `embedded-firmware/references/webui-and-ota.md` section 7; bootloaders, image signing and A/B slots in `embedded-firmware/references/mcuboot-and-secure-ota.md` and `embedded-firmware/references/esp-idf-production.md`; signing keys, identity and regulation in `iot-systems/references/security-and-provisioning.md`; MQTT sessions, QoS, retained messages and shared subscriptions in `iot-systems/references/mqtt.md`; LwM2M firmware update objects in `iot-systems/references/coap-lwm2m.md`; LoRaWAN and cellular data limits in `iot-systems/references/lpwan-and-cellular.md`; message identity, offline queues and the device twin in `iot-systems/references/iot-architecture.md`; Linux gateways and their A/B updates in `embedded-linux/references/userspace-and-updates.md`.

## Quick rules

- Every image is signed, and the device verifies the signature before it marks the image bootable and again at boot. Integrity checks or TLS alone are not enough.
- Two image slots (A/B, or MCUboot primary and secondary) and automatic rollback: the new image boots in a test state and confirms itself only after its self-test and one successful report to the server.
- Raise the anti-rollback security version when a release fixes a vulnerability, not on every release (counters are limited, 32 increments on ESP32).
- Devices report firmware, bootloader and hardware versions in every heartbeat; the rollout tool targets by those values, never by guesswork.
- Roll out in stages with health gates (for example 1 %, 10 %, 50 %, 100 %) and automatic abort on failure rate; never push to the whole fleet at once.
- Update only in a safe machine state, with enough battery or supply, and with the download resumable after link loss.
- De-duplicate on `(device_id, msg_id)` in the same database transaction as the insert; MQTT packet identifiers are per hop and cannot de-duplicate end to end.
- The device ID comes from the authenticated identity (client certificate, topic enforced by the broker ACL), never from the payload.
- Narrow time-series tables plus continuous aggregates; keep raw data for weeks, aggregates for years; write the retention policy down.
- Heartbeats carry uptime, reset reason, firmware version, signal strength, free memory and queue depth; alert on missing heartbeats, not only on bad values.
- Collect crash reports and core dumps automatically; a fleet without crash data is debugged by guessing.
- Check the licence of every server component you ship to a customer: EMQX from 5.9.0 is under the Business Source License and needs a commercial licence for clusters or for bundling into products sold to third parties.

## 1. Fleet OTA design

### 1.1 The device side

| Requirement | Implementation | Notes |
|---|---|---|
| Authenticity | Signature verified with a public key in the bootloader or eFuse (ESP-IDF Secure Boot V2, MCUboot) | `security-and-provisioning.md` section 6 |
| Two slots | ESP-IDF `ota_0` / `ota_1`; MCUboot primary / secondary (swap or overwrite); A/B root file systems on Linux (Mender, RAUC, SWUpdate; `embedded-linux/references/userspace-and-updates.md`) | A single slot leaves nothing to fall back to |
| Rollback | ESP-IDF: `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`; the new app starts as pending-verify and calls `esp_ota_mark_app_valid_cancel_rollback()` after its self-test, or `esp_ota_mark_app_invalid_rollback_and_reboot()`; an unconfirmed image is aborted at the next reset. MCUboot: test swap reverts unless the image confirms itself | Confirm only after the self-test and a successful server report |
| Anti-rollback | ESP-IDF `CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK` with `CONFIG_BOOTLOADER_APP_SECURE_VERSION` in eFuse (ESP32: at most 32 increments); MCUboot `CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION` (hardware counter) or `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` (version check, swap or overwrite mode) | Prevents installing an old, vulnerable image |
| Resumable download | ESP-IDF `esp_https_ota` with `partial_http_download` and `max_http_request_size` (4 KB requests save about 12 KB of RAM), `ota_resumption` with `ota_image_bytes_written` saved in NVS; not possible when the server uses chunked transfer encoding | Cellular and weak Wi-Fi links drop mid-download |
| Safe state | Update only when the machine is idle and nothing is owed to a customer; outputs held off during the update | `embedded-firmware/references/webui-and-ota.md` section 7 |
| Power | Refuse to start below a battery threshold; flash writes during a brown-out corrupt the slot | Measure the update's energy once |
| Version report | Firmware version, build ID or git hash, bootloader version, security version, hardware revision, slot in use, last update result | Sent in every heartbeat and on boot |
| Matter devices | Matter OTA Requestor (BDX transfer, user approval); the provider can find the image in the DCL | `thread-matter-zigbee.md` section 3.5 |

OTA state machine on the device (common practice):

| State | Action | Next |
|---|---|---|
| IDLE | Report version; listen for offers on `ota` topic or poll the job API | OFFERED |
| OFFERED | Check target version, hardware revision, battery, machine state; accept or reject with a reason | DOWNLOADING / IDLE |
| DOWNLOADING | Fetch in ranges over HTTPS; write to the inactive slot; report progress every 10 % | VERIFYING / FAILED |
| VERIFYING | Check size, hash and signature (`esp_ota_end()` validates the image, including the signature when secure boot is enabled) | READY / FAILED |
| READY | Wait for the safe state and the allowed time window; set the boot slot; reboot | TESTING |
| TESTING | New image runs its self-test, connects, reports | CONFIRMED / ROLLED_BACK |
| CONFIRMED | Mark valid; report success with the new version | IDLE |
| FAILED / ROLLED_BACK | Report the failure code; back off before retrying the same version | IDLE |

### 1.2 Images and bandwidth

- Upload the application image only, not a merged image with bootloader and partition table, unless the update deliberately replaces the bootloader (rare, risky; plan it separately).
- Estimate the cost before the first rollout. Example (computed): a 1.5 MB image to 1,000 cellular devices is 1.5 GB of data, plus retries. At an assumed 100 kbit/s effective LTE-M throughput one download takes 1.5 × 8 / 0.1 = 120 s of radio time per device. Check your data plan and module throughput (`lpwan-and-cellular.md`).
- Delta updates send only the difference between two versions. Mender documents delta updates for Linux root file systems and Memfault offers delta releases for MCUs; for ESP-IDF and Zephyr, check the current component and SDK support (not verified here). Deltas need the exact base version on the device and a fallback to the full image.
- LoRaWAN is unsuited to full firmware images at typical duty cycles; use it for configuration and plan a different update path (local BLE, a service visit, or a cellular or Wi-Fi fallback) unless the network supports a multicast firmware-update scheme (`lpwan-and-cellular.md`).
- Host images on HTTPS storage or a CDN with short-lived signed URLs; the device authenticates to the job API with its certificate, then downloads from the URL it received (common practice).

## 2. Rollout policy

A written policy for every release:

| Stage | Who | Size | Gate to continue (example) | Wait |
|---|---|---|---|---|
| 0. Lab | Bench units, every hardware revision | 5 to 10 | All self-tests pass; power-cut-during-update test passes | Until done |
| 1. Internal | Staff and test sites | 1 % or at least 10 devices | No rollbacks; crash rate not above the previous release; heartbeats normal | 24 to 72 h |
| 2. Canary | Random sample across regions, hardware revisions, network types | 10 % | Update success above 99 %; no new crash signature; reconnect time normal | 24 h |
| 3. Broad | | 50 % | Same | 24 h |
| 4. All | Remaining devices | 100 % | | |

Abort when a stage exceeds the failure threshold (for example 2 % failed or rolled back after at least 50 attempts), keep the remaining devices on the old version, and fix forward with a new version number. Never reuse a version number.

How the services express this:

- **AWS IoT Jobs**: rollout rate as a constant maximum per minute or an exponential rate (base rate, increment factor, and an increase criterion in notified or succeeded devices; the documentation's example starts at 50 per minute and doubles per 1,000 devices). Abort configuration cancels queued executions when a failure type (failed, rejected, timed out) exceeds a threshold percentage after a minimum number of executed things; in-progress executions continue. In-progress timeout from 1 minute to 7 days; up to 10 retries per device; scheduled start within one year and end within two years of creation; maintenance windows for continuous jobs of at most 23 hours 50 minutes.
- **Golioth**: packages (upgradeable components, including modem firmware or ML models), artifacts (binary per version), deployments (the full set of artifacts a device needs) and cohorts (one active deployment per cohort; a device belongs to one cohort).
- **Memfault**: cohorts with per-cohort automatic updates, staged rollouts to a fraction of devices, release health comparison, delta releases.
- **Eclipse hawkBit**: rollouts over device groups with the server's management API; devices pull through the DDI HTTP API.

## 3. Device management options

| Tool | What it is (October 2026) | Devices | Licence or model | Notes |
|---|---|---|---|---|
| Mender (Northern.tech) | Update client and server; A/B root file system updates, application updates through Update Modules (files, directories, containers), delta updates; remote terminal, port forward, file transfer add-ons | Embedded Linux; Mender MCU client for Zephyr with MCUboot, ESP32-S3 in preview | Open-source server and client, Enterprise plan, hosted Mender; self-host with Docker Compose (evaluation) or Kubernetes | Mender Orchestrator is an Enterprise preview feature |
| Eclipse hawkBit | Domain-independent update server: device API DDI (HTTP/JSON, v1, kept stable), DMF API over AMQP (needs RabbitMQ), Management API with Swagger UI | Any device that implements DDI (Linux update clients such as SWUpdate or RAUC with a hawkBit connector, MCUs with a custom client; common practice) | EPL-2.0, self-hosted | The quick-start Docker image runs with an embedded H2 database and the default login `admin:admin`: change both before any real use |
| Memfault (Nordic Semiconductor since July 2025) | Crash tracking with grouped issues, metrics and device timelines, OTA with cohorts and staged rollouts, delta releases | RTOS-based MCUs, Linux, Android | Commercial SaaS | SDKs for firmware, Linux and Android |
| AWS IoT Jobs (with AWS IoT Core) | Job documents sent to devices over MQTT, rollout, abort, timeout, retry and scheduling configuration | Any device on AWS IoT Core; AWS device SDKs and FreeRTOS libraries implement the job flow (common practice) | Pay per use | Ties the fleet to AWS IoT Core identities |
| Golioth | Device management cloud: OTA (packages, deployments, cohorts), device data, settings; device side over CoAP | Zephyr, nRF Connect SDK, ESP-IDF based devices (common practice; check current SDK list) | SaaS with a free tier; OTA usage costs above it | `goliothctl dfu` CLI and REST API |
| Self-built | Your broker, an `ota` topic, a jobs table, HTTPS image storage | Anything | Your effort | Feasible for one product line and hundreds of devices; budget the rollout logic, dashboards and security reviews |

Choose by: where the devices already connect (AWS IoT, your own broker), the platforms (Linux gateways favour Mender or hawkBit with a Linux client; MCUs favour Memfault, Golioth or MCUboot-based self-built), the need for crash analytics, data residency, and cost per device per month over the support period.

## 4. Reference backend

```text
devices ──MQTT/TLS (mTLS, per-device certs)──► broker (ACL: v1/devices/{cert CN}/...)
                                                │  shared subscription $share/ingest/...
                                                ▼
                                   ingestion service (Python FastAPI, N instances)
                                    │ validate, de-duplicate, write          │ latest state, rate limits
                                    ▼                                        ▼
                     PostgreSQL + TimescaleDB                              Redis
                     (registry, events, telemetry,                          │
                      continuous aggregates)                                │
                                    │                                       │
                                    ├──► API (FastAPI, JWT users) ◄─────────┘──► web / mobile app
                                    ├──► Grafana (dashboards, alerting)
                                    └──► jobs: OTA rollouts, retention, exports, reports
```

### 4.1 Broker

| Broker | Licence | Fit |
|---|---|---|
| Eclipse Mosquitto | EPL/EDL; implements MQTT 5.0, 3.1.1 and 3.1 | Single node, small to medium fleets, gateways, on-site brokers |
| EMQX | Business Source License 1.1 from version 5.9.0; each version converts to Apache 2.0 four years after its release; older Apache-licensed versions stay Apache | Large fleets, clustering, rule engine. Free: single-node production use of any size. Needs a commercial licence: connecting nodes into a cluster, offering EMQX as a hosted service to third parties, or bundling it into products sold to third parties |
| Managed (AWS IoT Core, Azure IoT Hub, HiveMQ Cloud, EMQX Cloud) | Service terms | No broker operations; per-message pricing and vendor-specific features |

Rule: if you deliver a system to a client (for example a site operator) and it includes the broker, the client's use counts as a product sold to a third party: pick Mosquitto, an Apache-licensed older EMQX, or budget an EMQX commercial licence.

Mosquitto with per-device certificates (from mosquitto.conf(5): `require_certificate` makes a valid client certificate mandatory; `use_identity_as_username` uses the certificate CN as the username; ACL `pattern` lines substitute `%u` for the username and `%c` for the client ID):

```conf
# /etc/mosquitto/conf.d/devices.conf
per_listener_settings true
listener 8883
cafile /etc/mosquitto/ca/device-ca-chain.pem
certfile /etc/mosquitto/tls/broker.pem
keyfile /etc/mosquitto/tls/broker.key
require_certificate true
use_identity_as_username true
acl_file /etc/mosquitto/acl
```

```conf
# /etc/mosquitto/acl: each device may only use its own subtree
pattern write v1/devices/%u/telemetry
pattern write v1/devices/%u/events
pattern write v1/devices/%u/state
pattern write v1/devices/%u/status
pattern read  v1/devices/%u/cmd
pattern read  v1/devices/%u/config
pattern read  v1/devices/%u/ota
user ingest-1
topic read v1/devices/+/telemetry
topic read v1/devices/+/events
```

Check how your broker version applies ACLs to shared subscriptions (`$share/...`) before relying on the service account rules above. Broker limits, ACL patterns for other brokers, and shared-subscription semantics are in `mqtt.md` sections 8, 9 and 11. Revocation: keep the certificate CN of revoked devices out of the ACL or reject them in an authentication plugin that checks the registry (`security-and-provisioning.md` section 5).

### 4.2 Redis

Use Redis (or a compatible server) for what must be fast and can be rebuilt from PostgreSQL:

- Latest state per device: `HSET dev:{id} temp_c 21.5 ts 1791600000 fw 1.2.0`, read by the API and dashboards without querying the time series.
- Presence: `SET online:{id} 1 EX 900` refreshed by each heartbeat; expiry means "not seen for 15 minutes".
- Rate limits: a counter per device or user per window (`INCR` plus `EXPIRE`), to stop a misbehaving device from flooding ingestion.
- Fan-out to browsers: publish updates to a channel that a WebSocket service relays.

Licence: Redis Open Source from version 8 is offered under a choice of RSALv2, SSPLv1 or AGPLv3 (redis.io legal page). Check the licence of the server you deploy and ship.

## 5. Ingestion service

The ingestion service is the only writer of device data. `examples/backend/app.py` implements the core in about 120 lines.

Steps for every message:

1. **Authenticate the source.** Over MQTT, the broker already authenticated the device and enforced the topic; the service trusts the device ID from the topic. Over HTTP from a bridge or broker webhook, the bridge authenticates with its own token or certificate.
2. **Validate.** Schema (types, allowed keys, sizes), value ranges, finite numbers, a timestamp with a time zone, not before a sane minimum (a device that never synced its clock sends 1970) and not more than a few minutes in the future. Old timestamps are fine: they are the offline backlog.
3. **De-duplicate and store in one transaction:**

```sql
INSERT INTO ingest_seen (device_id, msg_id, received_at) VALUES ($1, $2, now())
ON CONFLICT DO NOTHING;
-- 0 rows affected: duplicate, acknowledge and stop
INSERT INTO telemetry (ts, device_id, metric, value) VALUES ...;
INSERT INTO device_state (device_id, last_seen, fw) VALUES ($1, now(), $3)
ON CONFLICT (device_id) DO UPDATE SET last_seen = excluded.last_seen;
```

4. **Acknowledge.** Treat a duplicate as success. Over MQTT with paho-mqtt, the PUBACK for a QoS 1 message goes out after the `on_message` callback returns, and an exception in the callback is re-raised by default (checked in paho-mqtt 2.1.0 source), so a database error stops the bridge before the acknowledgement. Whether the broker then resends depends on the session settings (clean start off and a session expiry above zero) and on how the broker handles shared subscriptions; run the bridge under a supervisor.
5. **Update caches** (Redis latest state, presence) after the commit, never before.

Correction to common advice: **MQTT packet identifiers cannot be used for end-to-end de-duplication.** The MQTT 5.0 specification (section 2.2.1) makes an identifier reusable once its acknowledgement is processed and keeps separate identifier sets for client and server within a session; the broker uses its own identifiers toward each subscriber. Only an application-level message ID assigned by the device works (`iot-architecture.md` section 6.1).

Scaling:

- Run several ingestion instances on a shared subscription (`$share/ingest/v1/devices/+/telemetry`) so the broker spreads messages; ordering per device is then not guaranteed, which is why the data carries device timestamps and IDs.
- Batch inserts (for example up to 500 rows or 200 ms) when the message rate exceeds a few hundred per second (common practice).
- Use a connection pool (psycopg_pool) instead of one connection per message.
- Put a queue (the broker itself, or Kafka/NATS for very large fleets) between ingestion and slow consumers such as analytics.

## 6. Database schema

Core tables (the example's `schema.sql` has the first four):

| Table | Key | Content |
|---|---|---|
| `device_state` / `devices` | `device_id` | Registry: serial, hardware revision, certificate fingerprint, owner or site, firmware and bootloader version, provisioning date, last seen, support status |
| `ingest_seen` | `(device_id, msg_id)` | De-duplication keys with receive time; pruned after the longest backlog the devices can hold |
| `telemetry` | time-series | `ts, device_id, metric, value` (narrow) |
| `telemetry_1h` | continuous aggregate | Hourly min, max, mean, count per device and metric |
| `events` | `(device_id, msg_id)` | Alarms, payments, faults, reboots, audit records with user and old/new values |
| `commands` | `cmd_id` | Commands with target, expiry, status, result |
| `ota_jobs`, `ota_executions` | job, device | Rollout definition and per-device state |

Narrow versus wide telemetry: a narrow table (one row per metric value) needs no schema change when firmware adds a metric and suits Grafana; a wide table (one column per metric) is smaller and faster for fixed sensor sets. Start narrow; move hot, fixed metrics to wide tables when the volume demands it (common practice).

TimescaleDB:

- Current TimescaleDB documentation creates a hypertable directly with `CREATE TABLE ... WITH (tsdb.hypertable, tsdb.segmentby = 'device_id', tsdb.orderby = 'ts DESC')`; from v2.23.0 the table is partitioned on its first `timestamptz` column automatically. The older `create_hypertable('telemetry', by_range('ts'))` function (generalized API since v2.13) remains documented as legacy and is what the example uses after creating a portable table.
- A unique index on a hypertable must contain all its partitioning columns. A primary key `(device_id, msg_id)` on the telemetry hypertable is therefore impossible; keep the de-duplication keys in the separate plain table `ingest_seen`, written in the same transaction.
- Continuous aggregates (`CREATE MATERIALIZED VIEW ... WITH (timescaledb.continuous) AS SELECT time_bucket('1 hour', ts), ...`) with a refresh policy (`add_continuous_aggregate_policy(view, start_offset, end_offset, schedule_interval)`).
- Retention policies (`add_retention_policy('telemetry', INTERVAL '90 days')`) on the raw table and, longer, on the aggregates. The documentation warns that a refresh over a time range whose raw data was already deleted also deletes the aggregate rows: keep the refresh window inside the retained raw data.
- Columnstore (compression) policies differ between TimescaleDB versions (`add_columnstore_policy` for self-hosted 2.20 to 2.22, automatic with `CREATE TABLE ... WITH` in newer versions); follow the documentation of the version you run.

Size estimate (computed, with assumptions): 1,000 devices × 5 metrics × one sample per minute = 7.2 million rows per day. At an assumed 70 bytes per row including tuple overhead plus about the same again for indexes, that is roughly 1 GB per day uncompressed, 90 GB for 90 days of raw data before compression. The hourly aggregate is 1,000 × 5 × 24 = 120,000 rows per day. Measure with real data before buying storage.

## 7. Authentication and authorization

| Party | Mechanism |
|---|---|
| Device → broker | Mutual TLS with the per-device certificate; broker ACL by certificate CN (section 4.1) |
| Device → HTTP APIs (OTA downloads, provisioning) | Mutual TLS, or a short-lived token obtained over the MQTT connection; signed URLs for image downloads |
| Bridge / services → ingestion | Service certificates or tokens from a secret store, rotated; compared in constant time (`hmac.compare_digest` in the example) |
| Users → API | OpenID Connect / OAuth 2.0 login; short-lived JWT access tokens; verify signature, issuer, audience and expiry on every request |
| Integrations | API keys scoped to a tenant and to read or write, revocable, stored hashed |

Rules:

- Authorize every query by tenant: a user sees only devices of the sites they belong to. Put the tenant filter in one place (a query helper or row-level security in PostgreSQL), not in each endpoint (common practice).
- Separate roles: viewer, operator (send commands, change settings), administrator (users, OTA). Log every command and setting change with user, time, old and new value.
- Never give apps or browsers device credentials; commands go through the API, which publishes on the device's `cmd` topic.
- Treat the provisioning and OTA endpoints as the highest-risk APIs: strict rate limits and audit logs.

## 8. Retention and downsampling

Write the policy with the customer and keep it in the repository:

| Data | Raw retention | Aggregates | Reason |
|---|---|---|---|
| Telemetry | 30 to 90 days | Hourly for 2 years, daily for the product lifetime | Troubleshooting needs raw data; trends need aggregates |
| Events and audit | Lifetime of the contract or as law requires | | Disputes, money, safety |
| Heartbeats | 7 to 30 days | Daily availability per device | Fleet health |
| Crash reports and core dumps | Until the issue is closed, plus a release cycle | Counts per issue and version | Debugging |
| Personal data | Only as long as needed for the stated purpose | | Data protection law; user deletion on request (EN 303 645 provision category 5.11) |

Implement with retention policies and continuous aggregates (section 6), a scheduled prune of `ingest_seen`, and tested backups (PostgreSQL base backups with WAL archiving for point-in-time recovery, common practice).

## 9. Alerting

Alert types:

| Type | Example | Implementation |
|---|---|---|
| Absence | No heartbeat from a device for 3 intervals | Compare `last_seen` with now; Redis key expiry |
| Threshold with hysteresis | Freezer above -15 °C for 10 minutes, clears below -17 °C | Rule on the aggregate or the latest state |
| Rate of change | Water meter flow at night | Window function over recent data |
| Device-reported | Fault event from the device | Event table trigger or the ingestion service |
| Fleet-level | Rollback rate above 2 % in a rollout stage; 5 % of a site's devices offline | Aggregate query; pause the rollout automatically |

Rules:

- Group by site and cause, so one router failure sends one alert, not 40 (common practice).
- Every alert has an owner, a severity, a runbook link and an automatic resolve condition.
- Count alert noise monthly and delete rules nobody acts on.
- Device-side alarms that need immediate action (a stuck relay, overheating) are handled on the device first (`iot-architecture.md` section 10); the cloud alert is the notification, not the protection.

## 10. Dashboards with Grafana

Grafana's PostgreSQL data source provides macros: `$__timeFilter(column)` expands to the dashboard's time range, `$__timeGroup(column, interval)` and `$__timeGroupAlias(column, interval)` bucket time (the alias form names the column `time`), and `$__interval` is computed from the time range and panel width. Time-series panels need a column named `time`, sorted.

Per-device temperature from the hourly aggregate, with a dashboard variable `$device`:

```sql
SELECT bucket AS time, avg AS temp_c
FROM telemetry_1h
WHERE device_id = '$device' AND metric = 'temp_c' AND $__timeFilter(bucket)
ORDER BY 1;
```

Raw data for short ranges:

```sql
SELECT $__timeGroupAlias(ts, $__interval), avg(value) AS temp_c
FROM telemetry
WHERE device_id = '$device' AND metric = 'temp_c' AND $__timeFilter(ts)
GROUP BY 1 ORDER BY 1;
```

Rules: give Grafana a read-only database role; query aggregates for ranges longer than a few days; build one fleet overview (online count, firmware versions, rollout progress, alert count) and one device page (latest state, heartbeats, events, telemetry).

## 11. Device observability

### 11.1 Heartbeat

Send every 5 to 60 minutes (and on boot) on the `state` or `telemetry` topic:

```json
{"msg_id": 1048577, "ts": "2026-10-10T08:15:00Z", "type": "heartbeat",
 "fw": "1.4.2", "build": "a1b2c3d", "boot_count": 37, "reset_reason": "TASK_WDT",
 "uptime_s": 86400, "rssi_dbm": -67, "heap_free": 81234, "heap_min": 40112,
 "queue_depth": 0, "dropped": 0, "last_error": "I2C_TIMEOUT@expander"}
```

Fleet health from heartbeats: online percentage per site, reboots per device per day by firmware version, watchdog resets by version, signal strength distribution, minimum free heap trend (leaks), offline queue depth (connectivity trouble).

### 11.2 Crash reports and core dumps

- **ESP-IDF** writes a core dump on a crash to a flash partition (type `data`, subtype `coredump`) or to UART (Base64). The dump is an ELF file with a SHA-256 checksum; `idf.py coredump-info` prints registers, call stacks and tasks, and `idf.py coredump-debug` opens it in GDB. Size the partition from the formula in the ESP-IDF core dump guide (20 bytes plus, per task, 12 bytes plus the TCB size plus the largest stack). With flash encryption, mark the partition `encrypted`. Upload the dump on the next connection, then erase it; keep the ELF of every released build to decode dumps.
- **Zephyr / nRF Connect SDK** has its own core dump subsystem and a Memfault integration (common practice; check the SDK documentation for the backend options).
- A service such as Memfault groups traces into issues; a self-built pipeline stores dumps with device ID and build ID and decodes them in CI with the matching ELF.

### 11.3 Logs and metrics

- Logs on the device: a RAM ring buffer, uploaded on request or attached to a crash report; rate-limit log uploads so a fault loop does not burn data or battery.
- Metrics: counters and gauges (reconnects, publish failures, sensor errors, task stack high-water marks) aggregated on the device per heartbeat interval.
- Never log secrets or personal data (`security-and-provisioning.md` section 1).

## 12. Operations checklist

- [ ] Broker: TLS certificates renewed automatically, ACL generated from the registry, licence checked for the deployment model.
- [ ] Ingestion: at least two instances, shared subscription, supervisor restarts, metrics on rate, latency, rejects and duplicates.
- [ ] Database: backups with tested restore, retention and aggregate policies active, `ingest_seen` pruning job.
- [ ] Redis: can be emptied and rebuilt from PostgreSQL without data loss.
- [ ] OTA: signing in CI with keys in an HSM/KMS, staged rollout with automatic abort, rollback tested on every hardware revision.
- [ ] Observability: heartbeat dashboards, crash pipeline with ELF archive, alert runbooks.
- [ ] Security: user auth with short-lived tokens, tenant isolation tested, audit log for commands and settings.
- [ ] Documentation: runbook for "device offline", "rollout failing", "broker down", "certificate expiring".

## Sources

- Espressif, ESP-IDF OTA: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html. Used for rollback states and functions, anti-rollback limits, `esp_ota_end()` validation.
- Espressif, ESP HTTPS OTA: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/esp_https_ota.html. Used for partial download, 4 KB requests and 12 KB saving, resumption, chunked-encoding limit.
- MCUboot design: https://docs.mcuboot.com/design.html.
- Nordic Matter add-on DFU: https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter/latest/_sources/matter/overview/dfu.rst.txt.
- AWS IoT Jobs configurations: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-configurations-details.html.
- Golioth OTA documentation: https://docs.golioth.io/device-management/ota/.
- Memfault platform introduction: https://docs.memfault.com/docs/platform/introduction. Nordic Semiconductor, closing of the Memfault acquisition (1 July 2025), as republished: https://www.inderes.fi/en/releases/nod-closing-of-acquisition-of-memfault.
- Mender introduction: https://docs.mender.io/overview/introduction.
- Eclipse hawkBit repository README: https://github.com/eclipse-hawkbit/hawkbit.
- EMQX licensing FAQ: https://www.emqx.com/en/content/license-faq.
- Eclipse Mosquitto: https://mosquitto.org/ and mosquitto.conf(5): https://mosquitto.org/man/mosquitto-conf-5.html.
- Redis licences: https://redis.io/legal/licenses/.
- OASIS MQTT 5.0, section 2.2.1: https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html.
- paho-mqtt 2.1.0 source (`Client._handle_publish`, `_handle_on_message`), inspected locally: https://github.com/eclipse-paho/paho.mqtt.python.
- TigerData (TimescaleDB) documentation: hypertables https://www.tigerdata.com/docs/reference/timescaledb/hypertables; create_hypertable https://www.tigerdata.com/docs/reference/timescaledb/hypertables/create_hypertable; unique indexes https://tigerdata.com/docs/build/performance-optimization/hypertables-and-unique-indexes; retention with continuous aggregates https://www.tigerdata.com/docs/learn/data-lifecycle/data-retention/data-retention-with-continuous-aggregates.
- Grafana PostgreSQL query editor: https://grafana.com/docs/grafana/latest/datasources/postgres/query-editor/.
- Espressif, ESP-IDF core dump: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/core_dump.html.
- Example code in `iot-systems/examples/backend/`: tested October 2026 on SQLite (pytest), against PostgreSQL 16 with psycopg 3.3.6, and under uvicorn; the TimescaleDB statements were not executed.
