# IoT security, device identity, provisioning and regulation

Use this file to give each device a unique identity, get credentials onto it in the factory or in the field, protect keys, rotate and revoke credentials, set up the secure boot chain at the right level, and meet ETSI EN 303 645, the EU radio cybersecurity rules (RED delegated regulation with EN 18031) and the Cyber Resilience Act. Dates and statuses are as of October 2026. Elsewhere: the secure boot and signed OTA implementation is in `embedded-firmware/references/mcuboot-and-secure-ota.md` and the ESP-IDF production settings (secure boot, flash encryption, eFuses) in `embedded-firmware/references/esp-idf-production.md`; the per-unit hotspot and admin passwords of a local web page in `embedded-firmware/references/webui-and-ota.md` sections 3 and 8; Matter device attestation in `iot-systems/references/thread-matter-zigbee.md` section 3.4; MQTT, CoAP/DTLS and BLE pairing security in `iot-systems/references/mqtt.md`, `coap-lwm2m.md` and `ble.md`; fleet OTA rollout and backend authentication in `iot-systems/references/fleet-ota-and-backend.md`; read-out protection and one-way fuses per MCU in the `microcontrollers` skill.

## Quick rules

- One identity per device: a private key that never leaves the device and an X.509 certificate (or at least a per-device secret). Never a key, password or token shared across the fleet.
- No universal default passwords. Passwords are unique per device or set by the user (ETSI EN 303 645 provision 5.1-1), and since 1 August 2025 EN 18031 gives no presumption of conformity if the user may choose not to set a password at all.
- Generate the key on the device and export only a certificate signing request (CSR); if keys are generated off-device, the station that holds them becomes the most valuable target.
- Protect the key at rest: flash encryption plus a chip key store (ESP32 Digital Signature or ECDSA peripheral) or a secure element (ATECC608B, SE050, OPTIGA Trust M).
- Verify firmware signatures before booting and before accepting an OTA image. A hash, a CRC or a TLS download alone proves integrity of the transfer, not who built the image.
- Use TLS 1.2 or 1.3 with server certificate validation on every connection; never ship with verification disabled. Prefer mutual TLS with the device certificate.
- Plan rotation and revocation on day one: certificate lifetime, a re-enrolment path over the existing connection, and a deny list at the broker.
- Lock debug and programming interfaces on production units (JTAG/SWD, UART download modes) and record exactly which one-way fuses were set.
- Publish a vulnerability disclosure policy and state the support period at the point of sale; under the Cyber Resilience Act the support period is normally at least five years.
- From 11 September 2026, report actively exploited vulnerabilities and severe incidents in products sold in the EU to the ENISA single reporting platform: early warning within 24 hours, notification within 72 hours.
- Keep an SBOM per firmware release and scan it for known vulnerabilities in CI.
- Write a one-page threat model (section 1) before choosing mechanisms; it decides whether a secure element is worth its cost.

## 1. Threat model template (STRIDE-lite)

Spend an hour on this with the team and keep it in the repository next to the requirements. Use Microsoft's STRIDE categories as prompts; skip what does not apply.

**1. Assets.** Device identity key, Wi-Fi or SIM credentials, user data, firmware and its signing key, actuator control (relays, locks, valves), money or credit, the backend and its database, the user accounts.

**2. Entry points.** Radio (Wi-Fi, BLE, 802.15.4, LoRa, cellular), the local web page or app, the cloud connection, OTA, physical ports (USB, UART, JTAG/SWD, test pads), removable storage, the factory station, the support staff's tools.

**3. Threats and mitigations.**

| STRIDE | IoT example | Mitigation | Where |
|---|---|---|---|
| Spoofing | Attacker's device pretends to be one of yours and sends false data; a fake server sends commands | Per-device certificate and mutual TLS; server certificate validation; broker ACL ties topics to the certificate | sections 2, 4 |
| Tampering | Modified firmware; changed settings over the local page; edited messages | Secure boot and signed OTA; authenticated local access; TLS; validation of every received value | section 6, `embedded-firmware/references/webui-and-ota.md` |
| Repudiation | "I never changed the price" | Audit events with user, time and old and new value, stored server-side | `fleet-ota-and-backend.md` section 7 |
| Information disclosure | Wi-Fi password or key read from flash; personal data in logs | Flash and NVS encryption, key in a secure element or chip key store, no secrets in logs or serial output | sections 2, 6 |
| Denial of service | Radio jamming, connection floods, a broken update bricking the fleet | Local operation without the cloud, rate limits, staged rollout with rollback | `iot-architecture.md` sections 7 and 8, `fleet-ota-and-backend.md` |
| Elevation of privilege | Debug port gives full control; a user account reaches another customer's devices | Debug lock, least privilege for every account and service, tenant checks on every query | section 6, `fleet-ota-and-backend.md` section 7 |

**4. Out of scope.** Write down what you do not defend against (for example, an attacker with a lab and unlimited time on one stolen device) so the choice is deliberate. Physical extraction from one device must not compromise other devices: that is the line most products must hold.

**5. Decisions.** List the mechanisms chosen, the residual risks, and who reviews the model at each release.

## 2. Device identity and key storage

### 2.1 Identity options

| Option | How | Use when | Risks |
|---|---|---|---|
| Shared fleet secret | One password or key in every image | Never for production | One extraction compromises every device |
| Per-device symmetric key (PSK) | Random key per device, stored in the backend too | LoRaWAN (AppKey per device), constrained CoAP/DTLS-PSK | The backend's key store is a high-value target |
| Per-device X.509, key generated outside | Factory station creates key and certificate, writes both | Legacy stations, when the chip cannot generate keys | The station holds private keys; leaks are silent |
| Per-device X.509, key generated on device (recommended) | Device generates the key pair, sends a CSR, receives the certificate | Wi-Fi, cellular, Ethernet devices with TLS | Needs a factory or field enrolment step and a CA |
| Pre-provisioned secure element or module | Vendor ships parts with keys and certificates already inside | Small teams, no PKI of their own | Supply-chain dependency on the vendor's CA and manifest delivery |

Certificate contents (common practice):

- Subject CN = the device ID used everywhere (`iot-architecture.md` section 1.1); serial number and hardware revision in other fields if useful.
- ECDSA P-256 keys where the chip supports them (smaller and faster than RSA-2048 on MCUs); RSA where the chip key store is RSA-only (ESP32 DS peripheral).
- A device CA (intermediate) per product line, signed by a root kept offline. The broker trusts the intermediate or the root; you can then rotate intermediates.
- Lifetime: device certificates often live for the product's life because devices may be offline for long periods; then rotation (section 5) must still be possible. Shorter lifetimes need a reliable renewal path.

### 2.2 Where the private key lives

| Store | Protects against | Notes |
|---|---|---|
| Plain flash | Nothing | A flash dump reveals the key. Not acceptable for production |
| Flash encryption (+ NVS encryption) | Reading the flash chip off the board | Key stays usable by any code running on the chip; a firmware bug can still leak it. ESP-IDF details in `embedded-firmware/references/esp-idf-production.md` |
| ESP32 RSA Digital Signature peripheral (DS) | Software and flash readout | The RSA private key is stored AES-encrypted in flash; the AES key is derived in hardware from an HMAC key in a read-protected eFuse block, so neither key is visible to software. ESP-TLS uses it for TLS client authentication; credentials come from the `esp_secure_cert` partition via `esp_secure_cert_mgr`. Documented for ESP32-S3 and ESP32-C3 among others; check your chip's ESP-IDF page (the original ESP32 has no DS page) |
| ESP32 ECDSA peripheral | Software readout | ECDSA key in an eFuse key block; ESP-TLS option `use_ecdsa_peripheral` with `ecdsa_key_efuse_blk` (and a second block for P-384). ESP-IDF documents an ECDSA_DS peripheral for ESP32-H2 and ESP32-C5, among others |
| `esp_secure_cert_mgr` HMAC-derived ECDSA key | Flash readout | Only a salt is stored; the P-256 key is derived at use with PBKDF2-HMAC-SHA256 from the eFuse HMAC key, so the raw key never sits in flash. Listed for ESP32-C3, S2, S3, C6 and H2 |
| Secure element (section 2.3) | Software readout, flash readout, much physical attack effort | Key generated inside, never exported; adds a part, an I2C bus and a provisioning step |
| MCU TrustZone / key storage (nRF54L, STM32U5, EFR32 Secure Vault) | Depends on the implementation | Use the vendor's PSA Crypto key storage (see `microcontrollers` skill per family) |

### 2.3 Secure elements

| Part | Algorithms | Storage | Interface and supply | Notes |
|---|---|---|---|---|
| Microchip ATECC608B | ECDSA and ECDH on NIST P-256, SHA-256 and HMAC, AES-128 with GCM support, NIST SP 800-90A/B/C random number generator, PRF/HKDF for TLS 1.2 and 1.3 | 16 slots for keys, certificates or data; unique 72-bit serial number | I2C at 1 MHz or single-wire; 2.0 to 5.5 V supply, 1.8 to 5.5 V I/O; under 150 nA sleep; UDFN-8, SOIC-8, 3-lead contact; -40 to +85 °C (extended -40 to +100 °C) | Sold blank (TrustCUSTOM) and pre-provisioned (Trust&GO, TrustFLEX). ESP-TLS supports it through esp-cryptoauthlib and the PSA opaque driver interface; the chip must be configured before use |
| NXP EdgeLock SE050 | RSA up to 4096 bit; ECC NIST P-192 to P-521, Brainpool, Koblitz, Ed25519, Curve25519; AES, 3DES, HMAC, CMAC, SHA-1/2; HKDF, PBKDF2, TLS-PSK PRF | Up to 50 kB user flash | I2C target up to 3.4 MHz with clock stretching (1 MHz without), I2C controller 400 kHz; 1.62 to 3.6 V; -25 to +85 °C or -40 to +105 °C | Common Criteria EAL 6+ (hardware and JCOP OS); FIPS 140-2 Level 3 on a specific type; variants A1 to F2 differ in provisioning and features (datasheet Rev. 3.8) |
| Infineon OPTIGA Trust M (SLS32AIA) | ECC NIST up to P-521, Brainpool up to P-512, RSA up to 2048, AES up to 256, HMAC and TLS 1.2 PRF/HKDF up to SHA-512, TRNG/DRNG, 4 monotonic counters | 10 KB for user data | I2C with optional shielded connection; -40 to +105 °C | Hardware based on a CC EAL 6+ certified chip; offered pre-provisioned; a Matter variant (Trust M MTR) is mentioned by Infineon |

Use a secure element when the threat model includes physical access to deployed units, when a customer or certification requires it, or when the MCU has no hardware key store. Check the host SDK's support (ESP-TLS, mbedTLS/PSA, Zephyr) before choosing the part.

## 3. Provisioning flows

Provisioning has three separate jobs. Keep them apart in the design:

1. **Identity**: the device key and certificate (factory, or just-in-time).
2. **Network access**: Wi-Fi credentials, Thread or Matter commissioning, SIM activation, LoRaWAN join keys.
3. **Ownership**: which customer, site or user account the device belongs to (claim codes).

### 3.1 Factory provisioning station

A minimal, auditable flow for devices with on-device key generation:

1. Flash the production bootloader, partition table and application (signed images; secure boot and flash encryption enabled per `embedded-firmware/references/esp-idf-production.md` or `mcuboot-and-secure-ota.md`).
2. The device generates its key pair inside the chip key store or secure element and returns a CSR with its device ID.
3. The station sends the CSR to the factory signing service, an intermediate CA whose key sits in an HSM or a cloud KMS, never on the station's disk (common practice). The service checks that the device ID belongs to the production batch and has not been issued before.
4. The station writes the certificate (and the CA chain) to the device.
5. The device connects once to a test endpoint with mutual TLS and runs its self-test; the station records pass or fail.
6. The station writes the record: device ID, serial, hardware revision, certificate fingerprint, firmware version, station and operator, time. This becomes the device registry entry.
7. Lock debug ports and burn the remaining eFuses; record the fuse state.
8. Print the label: device ID, QR code with the claim code or Matter onboarding payload.

Pre-provisioned modules and secure elements replace steps 2 to 4 with importing the vendor's manifest of device IDs and certificates into the registry. Espressif's pre-provisioning service fills the `esp_secure_cert` partition with the device certificate, the CA certificate and the DS-encrypted private key.

### 3.2 Cloud registration patterns

AWS IoT documents the main patterns and when to use each; the same logic applies to other clouds and to your own broker:

| Pattern | How | Use when | Risk |
|---|---|---|---|
| Just-in-time provisioning or registration (JITP / JITR) | Your device CA is registered with the cloud; the device is created on its first connection from its certificate and a provisioning template | Unique certificates can be installed before delivery (section 3.1) | Low; the CA key is the crown jewel |
| Provisioning by trusted user | The device has a temporary certificate valid for only 5 minutes; an installer's authenticated app obtains a long-lived unique certificate during that window and installs it | Certificates cannot be installed in the factory but an installer or user with an account is present | Medium; depends on the app's account security |
| Provisioning by claim | A claim certificate shared by the fleet; on first connection the cloud registers the device and issues a unique certificate (device APIs `CreateKeysAndCertificate` or `CreateCertificateFromCsr`, then `RegisterThing`) | Last resort | A leaked claim certificate lets an attacker register devices; deactivating it does not block devices already provisioned |

Prefer `CreateCertificateFromCsr`-style flows, where the private key is generated on the device, over flows where the cloud generates the key and sends it down.

### 3.3 Ownership and claim codes

A claim code binds a device to an account. Print a random, single-use code (at least 64 bits of entropy, common practice) on the device label or in the box, as a QR code with the device ID. The user enters or scans it in the app; the backend checks it against the registry, binds the device to the account, and invalidates the code. Rules:

- The claim code is not a device credential: knowing it never lets anyone connect as the device.
- Support "unclaim" (transfer, resale, RMA) that also deletes the previous owner's data or hands it over explicitly (EN 303 645 provision category 5.11, section 7.1).
- Rate-limit claim attempts per account and per device.

### 3.4 Wi-Fi provisioning

| Method | Transport and security | Notes |
|---|---|---|
| ESP-IDF provisioning manager (`network_provisioning`) | BLE (GATT) or SoftAP + HTTP; Security 1: Curve25519 key exchange, AES-256-CTR, optional proof-of-possession string; Security 2: SRP6a key exchange with a salt and verifier, AES-256-GCM | Espressif apps for Android and iOS, and the `esp_prov` host tool. BLE transport uses about 110 KB of RAM at runtime, reclaimable afterwards; SoftAP is the most interoperable but on iOS the user must join the device's network in Settings |
| Improv Wi-Fi | BLE or serial; optional physical authorization (button), authorization revoked after a timeout (1 minute suggested) | Open standard from ESPHome and Home Assistant. The SSID and password travel as plain bytes protected only by a checksum; security must come from the BLE link and the short authorization window |
| SoftAP with an embedded web page | WPA2 hotspot with a per-unit random password shown on the device, HTTP Basic auth | `embedded-firmware/references/webui-and-ota.md` sections 1 to 3; no app needed |
| Matter commissioning | BLE, PASE with the setup code | Carries Wi-Fi or Thread credentials as part of commissioning (`thread-matter-zigbee.md` section 3.3) |
| Wired or factory | Credentials set by the installer tool over USB | Industrial sites with fixed networks |

Correction to common advice: ESP-IDF v6.0 removed the `wifi_provisioning` component from the core. It now ships as the `espressif/network_provisioning` component on the ESP Component Registry (add `espressif/network_provisioning: "^1.1.0"` to `idf_component.yml`), with Thread provisioning added and the APIs renamed from `wifi_prov_*` to `network_prov_*` (for example `wifi_prov_mgr_is_provisioned` became `network_prov_mgr_is_wifi_provisioned`). Projects on ESP-IDF 5.x can adopt it by excluding the legacy component. Protocomm Security 0 and Security 1 are now disabled by default; use Security 2, or enable Security 1 deliberately with a per-device proof-of-possession printed on the label.

Rules for any method:

- Provisioning mode opens only on a local action (button, first boot, factory reset) and closes after a timeout.
- Each device has its own proof-of-possession, SRP verifier or hotspot password; never one value for the product line.
- Report failure reasons back to the app (wrong password, network not found, no internet), then stay in provisioning mode.
- Provide a factory reset that erases network credentials and ownership but keeps the factory identity.

## 4. Transport security

- **TLS 1.2 or 1.3** with certificate validation. On ESP-IDF, attach the certificate bundle (`crt_bundle_attach` in ESP-TLS) or pin your own CA; the ESP-TLS options that skip server verification are for testing only and the documentation warns they allow a server with a fake identity.
- **Mutual TLS**: the device presents its certificate; the broker maps the certificate subject to the device ID and applies the ACL (`fleet-ota-and-backend.md` sections 4.1 and 7).
- **Clock**: certificate validity checks need time (`iot-architecture.md` section 5).
- **Server identity**: use a hostname you control (not a cloud-generated endpoint you cannot move) and put the CA chain you need for the device's lifetime into firmware; root CA changes have bricked fleets that trusted one certificate (common practice).
- **Memory**: plan RAM for TLS buffers; mbedTLS needs tens of kilobytes per connection (`peripherals/references/communication-modules.md` section 17). ESP-IDF's partial HTTP download lets OTA run with a 4 KB TLS receive buffer.
- **UDP links**: DTLS for CoAP (PSK or certificates), OSCORE for end-to-end protection across proxies (`coap-lwm2m.md`).
- **LoRaWAN**: AES-128 session keys derived at join from a per-device root key; use OTAA (`lpwan-and-cellular.md`).
- **BLE**: LE Secure Connections pairing; never send credentials over an unencrypted characteristic (`ble.md`).

## 5. Credential rotation and revocation

| Event | Action |
|---|---|
| Certificate approaching expiry | Device generates a new key pair, sends a CSR over its existing authenticated connection, receives and tests the new certificate, then deletes the old key |
| Suspected key compromise (one device) | Add the certificate fingerprint or device ID to the broker's deny list at once; reprovision the device in a service flow |
| Compromised intermediate CA | Stop issuing from it; roll devices to a new intermediate through the rotation path above before revoking it at the broker |
| Device sold, returned (RMA) or scrapped | Unclaim, delete user data, disable the identity in the registry; refurbished units get a new claim code |
| Wi-Fi password changed at the site | Local re-provisioning (section 3.4); keep the old credentials until the new ones connect |

Rules:

- Most MCUs cannot fetch CRLs or run OCSP usefully; enforce revocation at the broker and API gateway with a registry lookup on connect (common practice). Matter 1.6 introduced partitioned certificate revocation lists for its own ecosystem (`thread-matter-zigbee.md` section 3.1).
- Keep two trust anchors in firmware (current and next root or intermediate) so the server side can rotate without a firmware update first (common practice).
- Test rotation in CI with a device whose certificate expires in minutes.

## 6. Secure boot chain overview

The chain: ROM bootloader (immutable) verifies the second-stage bootloader, which verifies the application, which verifies every OTA image before marking it bootable. The details per platform are in `embedded-firmware/references/mcuboot-and-secure-ota.md` and `embedded-firmware/references/esp-idf-production.md`; this section states what the IoT design must require.

Correction to common advice: **an OTA image must be verified against a signature before it is booted.** A SHA-256 hash or CRC proves the image arrived intact; a TLS download proves it came from your server. Neither proves that the image was built and approved by you: whoever controls the server, the update URL or the admin password can install anything. ETSI EN 303 645 provision 5.3-10 requires devices to verify the authenticity and integrity of each update delivered over a network interface via a trust relationship.

What the platforms offer:

- **ESP-IDF Secure Boot V2** (ESP32-S3 documentation): RSA-PSS with RSA-3072 keys; a digest of the public key in eFuse; the app is verified on every boot and on each OTA update, and the bootloader falls back to another correctly signed image if the selected one fails. Up to three public keys can be stored and individually revoked; revoking all of them bricks the device.
- **ESP-IDF signed apps without hardware secure boot**: checks signatures only during OTA using the running app's key, does not protect against an attacker who can write flash, requires the first flashed app to be signed, and uses only the first key. Espressif recommends full secure boot unless this mode clearly meets the need.
- **ESP-IDF rollback and anti-rollback**: with app rollback enabled, a new image boots in a pending-verify state and must call `esp_ota_mark_app_valid_cancel_rollback()` after its self-test, or the bootloader reverts at the next reset. Anti-rollback refuses images whose security version is below the value in eFuse (on ESP32, at most 32 increments).
- **MCUboot** (nRF, STM32, Zephyr and others): RSA-2048 and RSA-3072 PSS, ECDSA and Ed25519 signatures; swap-based or overwrite upgrades; a test upgrade reverts unless the new image confirms itself; downgrade prevention by version (`CONFIG_MCUBOOT_DOWNGRADE_PREVENTION`, overwrite-only or swap modes since MCUboot 1.10) or by a hardware security counter (`CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION`); see `embedded-firmware/references/mcuboot-and-secure-ota.md`.

IoT-level requirements:

- Signing keys live in an HSM or KMS, with a separate key per product line and an offline backup; CI requests signatures, developers never hold production keys (common practice).
- Debug interfaces locked on production units (JTAG/SWD disabled or protected, ROM download mode restricted); keep a few unlocked engineering units.
- Development and production use different keys; a development image must not boot on a production unit.
- Rollback protection follows security fixes: raise the security version when a release fixes a vulnerability.

## 7. Regulation and standards

### 7.1 ETSI EN 303 645 (consumer IoT baseline)

Current version: ETSI EN 303 645 V3.1.3 (2024-09). Conformance assessment method: ETSI TS 103 701 V1.1.1 (2021-08), with ICS and IXIT pro formas.

| Clause | Provision category | What to implement |
|---|---|---|
| 5.1 | No universal default passwords | Unique per-device or user-defined passwords (5.1-1), generated so automated attacks are hard (5.1-2) |
| 5.2 | Manage reports of vulnerabilities | A public vulnerability disclosure policy (5.2-1), a contact, a process with deadlines |
| 5.3 | Keep software updated | Secure update mechanism; verify authenticity and integrity of updates (5.3-9, 5.3-10); publish the support period |
| 5.4 | Securely store sensitive security parameters | Keys and credentials stored securely (5.4-1); no hard-coded fleet-wide credentials |
| 5.5 | Communicate securely | Best-practice cryptography (5.5-1), TLS, authenticated management interfaces |
| 5.6 | Minimise exposed attack surfaces | Close unused ports and services, disable debug interfaces in production |
| 5.7 | Ensure software integrity | Secure boot |
| 5.8 | Ensure personal data is secure | Encrypt personal data in transit and at rest where needed |
| 5.9 | Make systems resilient to outages | Local operation without network or cloud; orderly recovery |
| 5.10 | Examine system telemetry data | Use telemetry to spot anomalies (heartbeats, failed logins) |
| 5.11 | Make it easy for users to delete user data | Factory reset and account deletion that remove personal data |
| 5.12 | Make installation and maintenance easy | Secure-by-default setup, clear instructions |
| 5.13 | Validate input data | Validate every input from the network, apps and user interfaces |
| 6 | Data protection provisions | Inform users what personal data is processed and why; consent where needed |

EN 303 645 is the common reference for consumer IoT security schemes in several countries. It is not among the standards cited for the RED cybersecurity requirements: Implementing Decision (EU) 2025/138 cites EN 18031 (section 7.2).

### 7.2 EU radio equipment: delegated regulation (EU) 2022/30 and EN 18031

- **Scope** (Article 1): radio equipment that can communicate over the internet (essential requirement Article 3(3)(d) of the RED: network protection); radio equipment processing personal data, including internet-connected equipment, equipment for childcare, toys under Directive 2009/48/EC and wearables (Article 3(3)(e): personal data and privacy); and internet-connected equipment that lets the user transfer money (Article 3(3)(f): fraud).
- **Exclusions** (Article 2): equipment also covered by the medical device regulations (EU) 2017/745 and 2017/746; some requirements do not apply to equipment under the civil aviation (EU) 2018/1139, vehicle type-approval (EU) 2019/2144 and electronic road toll (EU) 2019/520 rules.
- **Application**: from 1 August 2025 (date set by amending delegated regulation (EU) 2023/2444).
- **Harmonised standards**: EN 18031-1:2024 (internet-connected radio equipment, 3(3)(d)), EN 18031-2:2024 (equipment processing data, 3(3)(e)), EN 18031-3:2024 (equipment processing virtual money or monetary value, 3(3)(f)). Commission Implementing Decision (EU) 2025/138 of 28 January 2025 (in force 30 January 2025) cites them in the Official Journal with restrictions:
  - The "rationale" and "guidance" sections of each part give no presumption of conformity.
  - All three parts: no presumption if, when applying clauses 6.2.5.1 and 6.2.5.2, the user is allowed not to set and use any password.
  - EN 18031-2: for equipment under clauses 6.1.3 to 6.1.6, no presumption if parental or guardian access control is not ensured (clauses 6.1.3.4.2, 6.1.4.4.2, 6.1.5.4.2, 6.1.6.4.2).
  - EN 18031-3: the assessment criteria of clause 6.3.2.4 give no presumption of conformity.
  Where a restriction applies, the manufacturer cannot rely on self-assessment against the standard for that point and needs a notified body (EU-type examination) or another way to show conformity (common practice; check with your test lab).
- **End date**: Commission Delegated Regulation (EU) 2026/339 (Official Journal of 29 April 2026) repeals delegated regulation 2022/30 with effect from 11 December 2027, the day the Cyber Resilience Act applies in full, because the CRA's essential requirements cover all elements of RED articles 3(3)(d), (e) and (f). Equipment placed on the market until 10 December 2027 stays subject to market surveillance under 2022/30.

In practice: a Wi-Fi, cellular or Matter device sold in the EU between 1 August 2025 and 10 December 2027 needs an EN 18031 assessment in its RED technical file; plan the CRA conformity for units placed on the market from 11 December 2027.

### 7.3 EU Cyber Resilience Act, Regulation (EU) 2024/2847

Dates from the European Commission's CRA pages:

| Date | What applies |
|---|---|
| 10 December 2024 | Entry into force |
| 11 June 2026 | Provisions on notification of conformity assessment bodies (Chapter IV) |
| 11 September 2026 | Manufacturers' reporting obligations (Article 14) |
| 11 December 2027 | Full application: essential requirements, conformity assessment, CE marking for the CRA; reporting obligations of open-source software stewards |
| 11 June 2028 | EU type-examination certificates and approval decisions on cybersecurity remain valid until this date unless they expire earlier (Commission summary) |

Reporting (from 11 September 2026): manufacturers report actively exploited vulnerabilities and severe incidents affecting the security of their products through the CRA Single Reporting Platform operated by ENISA. The notification goes to the CSIRT of the manufacturer's main establishment and to ENISA. Deadlines: early warning within 24 hours of becoming aware; notification within 72 hours; final report within 14 days after a corrective measure is available (vulnerability) or within one month of the 72-hour notification (severe incident). Practical guidance was published by the Commission on 27 July 2026.

Obligations to design for now (summary; read the regulation and the Commission guidance for the product):

- Essential requirements on product properties (Annex I Part I) and on vulnerability handling (Annex I Part II), based on a documented cybersecurity risk assessment.
- A support period stated clearly at the time of purchase. Recital 60 says it should be no less than five years unless the product's expected use time is shorter (Article 13(8) sets the rule; its text was not reread for this file).
- Identify and document components, including a software bill of materials; manufacturers are not obliged to make the SBOM public (recital 77). The Commission may specify the SBOM format by implementing act.
- Security updates during the support period, including automatic updates where applicable.
- Conformity assessment: default products by self-assessment; important products class I by self-assessment only when harmonised standards, common specifications or a certification scheme are applied, otherwise a notified body; important class II and critical products by third-party assessment or a certification scheme. The technical descriptions of important and critical products are in Commission Implementing Regulation (EU) 2025/2392.

### 7.4 United States: Cyber Trust Mark

The U.S. Cyber Trust Mark is a voluntary FCC cybersecurity labelling programme for consumer IoT products: accredited labs test products against the programme's requirements and certified products may carry the label. UL Solutions, the first lead administrator, withdrew in December 2025; the FCC selected the ioXt Alliance as lead administrator on 13 April 2026 (ioXt press release and trade press; unverified against the FCC: fcc.gov refused automated fetches again in October 2026). As of October 2026 check https://www.fcc.gov/CyberTrustMark for whether labelling is open, which standards apply and which labs are recognised.

Other markets have their own schemes; check the target countries early.

## 8. SBOM and vulnerability handling

- **Formats**: SPDX or CycloneDX, machine-readable, per firmware release and per hardware variant.
- **ESP-IDF**: `esp-idf-sbom` (installed from PyPI with `pip install esp-idf-sbom`) creates an SPDX SBOM from `build/project_description.json` and checks it against the NVD using CPE data:

```sh
idf.py build
esp-idf-sbom create -o firmware.spdx build/project_description.json
esp-idf-sbom check firmware.spdx
```

- **Zephyr / nRF Connect SDK**: enable `CONFIG_BUILD_OUTPUT_META`, build, then run `west spdx -d BUILD_DIR`; it writes SPDX documents for the app, Zephyr, the build output and module dependencies (SPDX 2.3 by default; `--spdx-version` selects 2.2, 3.0 or experimental 3.1). Correction: the older `west spdx --init` step before the build is deprecated and will be removed in Zephyr 5.0.
- **Any firmware project**: `embedded-firmware/scripts/fw_sbom.py PROJECT --version 1.2.0 --manufacturer "..." --binary build/app.bin --merge firmware.spdx --hw-bom BOM.csv` writes one CycloneDX 1.6 SBOM (and `--spdx` an SPDX 2.3 one) from the pinned dependencies (ESP-IDF `dependencies.lock`, `west.yml`, `platformio.ini`, Arduino `sketch.yaml`, `Cargo.lock`, git submodules), merges the build-time SBOMs above, adds the board's parts as device components and the image hashes, and lists the gaps (no version, supplier, licence or identifier) in `sbom_report.md`. Keep one per release with the release files.
- **Embedded Linux gateways**: generate the SBOM from the build system (`embedded-linux` skill).
- **Backend**: SBOMs for the containers and services too; the CRA covers products with digital elements, and remote data processing that the product needs can fall under it (check the Commission guidance).
- **Process**: scan in CI on every release and nightly against new CVEs; triage within days; record decisions ("not affected: feature disabled"); ship fixes through the staged rollout (`fleet-ota-and-backend.md`); for an actively exploited vulnerability in an EU product, start the 24-hour reporting clock.
- **Disclosure**: publish a vulnerability disclosure policy with a contact address and expected response times (EN 303 645 5.2-1); answer reporters; credit them if they agree.

## 9. Checklist before shipping

- [ ] Threat model written and reviewed (section 1).
- [ ] Unique identity per device; private key generated on the device or in a secure element; no fleet-wide secrets in the image.
- [ ] No default passwords; local admin access forces a per-device or user-set password; EN 18031 password restriction respected.
- [ ] TLS with server validation everywhere; mutual TLS to the broker; no test options left on.
- [ ] Secure boot, signed OTA with rollback and anti-rollback; signing keys in an HSM or KMS.
- [ ] Flash encryption, debug ports locked, fuse state recorded.
- [ ] Provisioning modes local-only and time-limited; per-device proof-of-possession.
- [ ] Rotation and revocation tested; broker deny list in place.
- [ ] Factory reset removes user data and network credentials; unclaim flow works.
- [ ] SBOM generated and scanned; vulnerability disclosure policy published; support period stated.
- [ ] Regulatory file: EN 18031 assessment (EU, until 10 December 2027), CRA plan (from 11 December 2027), CRA reporting process live (from 11 September 2026), other markets checked.

## Sources

- ETSI EN 303 645 V3.1.3 (2024-09): https://www.etsi.org/deliver/etsi_en/303600_303699/303645/03.01.03_60/en_303645v030103p.pdf. Used for clause headings and quoted provisions 5.1-1, 5.1-2, 5.2-1, 5.3-9, 5.3-10, 5.4-1, 5.5-1.
- ETSI TS 103 701 V1.1.1 (2021-08): https://www.etsi.org/deliver/etsi_ts/103700_103799/103701/01.01.01_60/ts_103701v010101p.pdf.
- Commission Delegated Regulation (EU) 2022/30, consolidated text 27 October 2023: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02022R0030-20231027. Used for scope, exclusions, application date 1 August 2025.
- Commission Implementing Decision (EU) 2025/138: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025D0138 and https://eur-lex.europa.eu/eli/dec_impl/2025/138/oj/eng. Used for the EN 18031 citations and restrictions.
- Commission Delegated Regulation (EU) 2026/339: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R0339. Used for the repeal with effect from 11 December 2027 and its reasons.
- European Commission, CRA summary: https://digital-strategy.ec.europa.eu/en/policies/cra-summary; CRA reporting obligations: https://digital-strategy.ec.europa.eu/en/policies/cra-reporting; CRA overview: https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act; CRA manufacturers: https://digital-strategy.ec.europa.eu/en/policies/cra-manufacturers. Used for dates, reporting deadlines, conformity routes, Implementing Regulation (EU) 2025/2392, guidance date.
- Regulation (EU) 2024/2847, EUR-Lex: https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng. Recitals 60 (support period) and 77 (SBOM) read from the HTML text; the operative articles could not be extracted with the fetch tool.
- ioXt Alliance press release (FCC selects ioXt, April 2026): https://www.businesswire.com/news/home/20260413891952/en/FCC-Names-ioXt-Alliance-Lead-Administrator-for-U.S.-Cyber-Trust-Mark-Program; Cybersecurity Dive, 14 April 2026: https://www.cybersecuritydive.com/news/fcc-cyber-trust-mark-new-lead-administrator/817437/. FCC programme page (not fetchable from here): https://www.fcc.gov/CyberTrustMark.
- Espressif ESP-IDF: RSA Digital Signature peripheral (ESP32-S3): https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/ds.html; (ESP32-C3): https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/peripherals/ds.html; ESP-TLS: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/protocols/esp_tls.html; ECDSA_DS for ESP32-H2: https://docs.espressif.com/projects/esp-idf/en/stable/esp32h2/api-reference/peripherals/ecdsa.html; esp_secure_cert_mgr: https://github.com/espressif/esp_secure_cert_mgr.
- Espressif ESP-IDF provisioning (v5.5): https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/provisioning/provisioning.html and protocomm: https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/provisioning/protocomm.html; ESP-IDF v6.0 provisioning migration guide: https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32/migration-guides/release-6.x/6.0/provisioning.html.
- Improv Wi-Fi: https://www.improv-wifi.com/ and https://www.improv-wifi.com/ble/.
- Microchip ATECC608B features as published on Mouser's product introduction: https://www.mouser.com/new/microchip/microchip-atecc608b-crypto-devices/ (Microchip's own pages did not render or refused automated access).
- NXP SE050 datasheet Rev. 3.8: https://www.nxp.com/docs/en/data-sheet/SE050-DATASHEET.pdf.
- Infineon OPTIGA Trust M product page: https://www.infineon.com/cms/en/product/security-smart-card-solutions/optiga-embedded-security-solutions/optiga-trust/optiga-trust-m-sls32aia/.
- AWS IoT, device provisioning: https://docs.aws.amazon.com/iot/latest/developerguide/iot-provision.html.
- Espressif, Secure Boot V2 (ESP32-S3): https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html; OTA: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html; ESP HTTPS OTA: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/esp_https_ota.html.
- MCUboot design: https://docs.mcuboot.com/design.html.
- esp-idf-sbom: https://github.com/espressif/esp-idf-sbom. Zephyr west commands (`west spdx`): https://docs.zephyrproject.org/latest/develop/west/zephyr-cmds.html.
