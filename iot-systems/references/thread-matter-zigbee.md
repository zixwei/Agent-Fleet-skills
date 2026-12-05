# Thread, Matter and Zigbee (IEEE 802.15.4 stacks)

Use this file to design a device on an IEEE 802.15.4 mesh: choose between Thread, Matter (over Thread or Wi-Fi) and Zigbee, understand border routers, device roles and commissioning, plan Matter device attestation and certification cost, and pick the chip and SDK. Versions and prices are as of October 2026; recheck them before a project starts. Elsewhere: the radio and protocol choice in general is in `iot-systems/references/iot-architecture.md` section 2; BLE (used for Matter commissioning) in `iot-systems/references/ble.md`; device identity, factory provisioning and regulation in `iot-systems/references/security-and-provisioning.md`; OTA rollout in `iot-systems/references/fleet-ota-and-backend.md`. Chip specifications (current, memory, packages) are in `microcontrollers/references/mcu-selection.md`, `microcontrollers/references/esp-family.md` and `microcontrollers/references/nrf52-nrf54.md`; module options in `peripherals/references/communication-modules.md` section 4; antenna layout in `pcb-design/references/esp32-hardware.md`; the nRF Connect SDK and Zephyr toolchain in `embedded-firmware/references/vendor-sdks.md` and `embedded-firmware/references/rtos-and-zephyr.md`.

## Quick rules

- Choose Matter when the product must work with Apple Home, Google Home, Amazon Alexa or SmartThings controllers without your own app or hub. Choose Thread without Matter for your own IP-based system; Zigbee when the customer already runs a Zigbee hub or the product joins an existing Zigbee installation.
- Matter over Thread needs a Thread border router in the home; Matter over Wi-Fi needs the home Wi-Fi. A new device is usually commissioned over BLE (DNS-SD when it is already on the IP network; Matter 1.6 adds commissioning fully over NFC).
- Battery devices: Thread sleepy end device or Zigbee sleepy end device. Mains devices: Thread router-capable (Full Thread Device) or Zigbee router, so they extend the mesh.
- Every Matter device needs a unique Device Attestation Certificate (DAC) and key, a setup passcode and discriminator per unit, and a Certification Declaration in firmware. Plan factory provisioning before the first prototype run.
- Budget Matter certification: CSA membership (USD 7,500 per year as Adopter) plus a per-product certification fee (USD 3,000 for an Adopter) plus the test lab, as of October 2026.
- Matter devices must support OTA updates (Matter OTA or a vendor method). Design the flash layout for two images from the start.
- Pick a chip and SDK pair the vendor certifies: ESP32-H2 / ESP32-C6 with ESP-Matter, nRF54L15 with the nRF Connect SDK Matter add-on, EFR32MG24 with the Simplicity SDK.
- For new Nordic designs, prefer the nRF54L series: nRF Connect SDK 3.4.0 declares the nRF52 Series feature complete (LTS fixes continue for five years, no new features).
- A Thread 1.4 border router must enable ephemeral-key credential sharing, extended mesh diagnostics and DHCPv6 prefix delegation; check this when you build or buy one.
- Mains-powered Thread devices with Wi-Fi on the same chip share the 2.4 GHz band; plan 802.15.4 channels away from the site's Wi-Fi channels and test coexistence.
- Zigbee 4.0 (November 2025) stays backward compatible with Zigbee 3.0 and adds the sub-GHz option branded Suzi; Zigbee PRO 2023 brought dynamic link keys and Trust Center swap-out.
- Test against at least two commercial ecosystems and two border routers before certification; most field problems are interoperability problems.

## 1. IEEE 802.15.4 in brief

Thread, Zigbee and the Thread transport of Matter all run on the IEEE 802.15.4 MAC and PHY. In the 2.4 GHz band the PHY offers 16 channels (11 to 26, 5 MHz apart) at 250 kbit/s (IEEE 802.15.4 2.4 GHz O-QPSK PHY; not rechecked here). Frames are small (127-byte PHY payload, same caveat), so stacks fragment IPv6 packets (6LoWPAN in Thread) and keep application messages short.

Coexistence with Wi-Fi:

- Wi-Fi channels 1, 6 and 11 cover most of the band. 802.15.4 channels 15, 20, 25 and 26 fall between or above them (common practice). Let the border router or coordinator pick the channel from an energy scan, and avoid forcing one.
- On a chip with both Wi-Fi and 802.15.4 (ESP32-C6, ESP32-C5) the radios share one 2.4 GHz front end in time (common practice); throughput and latency of both drop when both are busy. Espressif's Thread border-router solution uses a Wi-Fi SoC as host plus a separate 802.15.4 SoC as radio co-processor, and lists RF coexistence among its features.

## 2. Thread

Thread is an IPv6 mesh: every device has IPv6 addresses, talks UDP, and is reachable from the home network through a border router. Matter over Thread uses Thread as its network layer.

### 2.1 Roles

The OpenThread primer names the roles as follows (older documents use Router and REED for the first two):

| Role | What it does | Power |
|---|---|---|
| Mesh Extender (Router) | Forwards packets, offers commissioning to joiners, radio always on | Mains |
| Leader | One Mesh Extender per partition, self-elected, manages the set of Mesh Extenders | Mains |
| Extender-capable device (REED) | Runs as an end device and promotes itself to Mesh Extender when the network needs one | Mains |
| Full End Device (FED) | Full Thread Device that stays an end device, radio on | Mains |
| Minimal End Device (MED) | Radio always on, talks only to its parent | Mains or large battery |
| Sleepy End Device (SED) | Radio off most of the time, wakes to poll its parent for messages | Battery |
| Border Router | Connects the Thread network to Wi-Fi or Ethernet; any device type can take the role, several per network allowed | Mains |

Numbers from the OpenThread primer: up to 32 Mesh Extenders per network, with the network aiming for 16 to 23 (an extender-capable device promotes itself when there are fewer than 16), and up to 511 end devices per Mesh Extender.

Design rules:

- A battery device is an SED. Its average current is set by the poll period: a parent holds messages for the child until it polls, so a 10 s poll period means up to 10 s of command latency. Pick the poll period from the latency requirement, then compute energy per poll with the method in `iot-architecture.md` section 3.
- Mains devices should be router-capable so the mesh grows with the installation. Do not make a mains light bulb an end device to save code space.
- Synchronized sleepy end devices (coordinated sampled listening, CSL) let a parent send to a sleeping child at scheduled times with less polling; check support in your stack and in the border routers you test with (common practice).

### 2.2 Border routers and service discovery

The OpenThread Border Router (OTBR) documents these functions: bidirectional IP connectivity between Thread and Wi-Fi/Ethernet, DNS-based service discovery using mDNS on the Wi-Fi or Ethernet side and SRP on the Thread side, NAT64 to reach IPv4 networks, external commissioning (a phone as commissioner), and Thread over infrastructure links (TREL) that merges Thread partitions over IP. OTBR uses a radio co-processor (RCP) design: the 802.15.4 chip runs only PHY and sub-MAC, a Linux host runs the rest.

SRP (Service Registration Protocol, RFC 9665, June 2025) lets a Thread device register its DNS-SD service with the border router by unicast, without multicast mDNS across the mesh; the border router then advertises it on the home network. A Matter device over Thread becomes discoverable this way.

In consumer homes the border router is usually built into a hub, smart speaker or TV and is not under your control. Test with several commercial border routers. For your own installations (a building, a farm), run OTBR on a Linux gateway (`embedded-linux` skill) with a USB or SPI 802.15.4 RCP.

### 2.3 Thread versions

| Version | Status (October 2026) | What matters for a device maker |
|---|---|---|
| Thread 1.3 | Opened to the public in July 2022 as the version supporting Matter (Thread Group press release) | Service registration and DNS-SD with border routers, used by Matter (detail of what 1.3 introduced not rechecked here) |
| Thread 1.4 | Features white paper September 2024 | Border router credential sharing with a one-time passcode and short-lived key, internet access for Thread devices over IPv6 (DHCPv6 prefix delegation) and IPv4 (NAT64/DNS64), TREL, enhanced network diagnostics, TCAT commissioning over BLE |

Thread 1.4 border routers must enable the ephemeral key (ePSKc) for credential sharing, extended mesh diagnostics and DHCPv6 prefix delegation; TCAT over Bluetooth is optional and not required for certification (Silicon Labs OpenThread documentation). Espressif's Thread border-router solution holds a Thread 1.4 Certified Component certificate. Thread Group certification has its own membership and fees; check threadgroup.org.

### 2.4 Joining a Thread network

- **Through Matter commissioning** (the common case for consumer products): the Matter commissioner hands over the Thread network credentials during commissioning (section 3.3).
- **MeshCoP joiner** with a per-device joining credential (PSKd) entered on a commissioner app, for non-Matter Thread products (common practice).
- **TCAT** (Thread 1.4) for commercial installations: certificate-based, mutually authenticated TLS commissioning over BLE, aimed at business-to-business products.

## 3. Matter

### 3.1 Versions as of October 2026

| Version | Released | Main additions |
|---|---|---|
| Matter 1.5 | November 2025 (press coverage; CSA newsroom announcement not reread) | Cameras and video doorbells, closures, energy management features |
| Matter 1.5.1 | Press release 31 March 2026 | Camera refinements: multi-stream, HEIC snapshots, HLS and DASH upload, chime selection, fixes |
| Matter 1.6 | Press release 17 June 2026 | NFC-based commissioning without BLE, Joint Fabric (several controllers co-administer one network), thermostat suggestions, device capability and limits communication, partitioned certificate revocation lists |

ESP-Matter tracks these with release branches (release/v1.4, v1.4.2, v1.5, v1.6; main works toward 1.7). Ecosystem controllers adopt features on their own timelines, so a feature in the specification does not mean every controller supports it yet.

### 3.2 Data model

From the Matter data model description in Nordic's Matter add-on documentation:

- A **node** is an addressable device on the network; it has one or more **endpoints**.
- **Endpoint 0** is mandatory and implements the Root Node device type (commissioning, administration, utility clusters).
- Each endpoint holds **clusters**; a server cluster holds the state, a client cluster acts on other servers.
- A cluster groups **attributes** (state, such as `OnOff` or `LockState`), **commands** (actions, such as `LockDoor`) and **events** (state changes kept as history, such as `DoorLockAlarm`).
- A **device type** (On/Off Light, Door Lock, Thermostat) is an official list of mandatory clusters with minimum revisions for one or more endpoints.

Model your product as standard device types first; add manufacturer-specific clusters only for functions no standard cluster covers, and expect ecosystem apps to ignore them.

### 3.3 Commissioning

The onboarding payload holds a 16-bit Vendor ID and Product ID, a 12-bit discriminator, a 27-bit setup passcode and a discovery-capabilities bitmask. It is printed as a manual pairing code (required) and a QR code (recommended). The device stores only the SPAKE2+ verifier of the passcode, not the passcode itself (ESP-Matter production guide).

Commissioning steps (Nordic's Matter add-on documentation, condensed):

1. **Discovery** over BLE advertising (first fabric) or DNS-SD (device already on IP). Matter 1.6 adds commissioning fully over NFC.
2. **PASE**: a passcode-authenticated session from the setup code; only one PASE session at a time.
3. **Fail-safe** armed: the device backs up its configuration and starts a timer.
4. Commissioner reads basic information, sets regulatory information and UTC time.
5. **Device attestation**: the commissioner sends a nonce; the device returns attestation data signed with its DAC key; the commissioner checks the chain DAC → PAI → PAA and the Certification Declaration.
6. **Operational credentials**: the commissioner installs a Node Operational Certificate (NOC); the node now belongs to a fabric (identified by root public key, fabric ID, node ID).
7. **Network commissioning**: Wi-Fi or Thread credentials sent; the device joins.
8. Operational discovery over DNS-SD on the new network.
9. **CASE**: certificate-authenticated session using the NOCs.
10. Fail-safe disarmed; the backup is deleted.

A device can belong to several fabrics (multi-admin), one per ecosystem. Factory reset must remove all fabrics and network credentials.

### 3.4 Device attestation and factory data

- Every device has a unique DAC and private key. The DAC is signed by a Product Attestation Intermediate (PAI), which is signed by a Product Attestation Authority (PAA), a self-signed root that commissioners trust implicitly (ESP-Matter production guide).
- The PAA roots that commissioners accept, plus certification status and other product information, are published on the CSA's Distributed Compliance Ledger (DCL), a blockchain-based ledger with permissionless read access and authorized writers (manufacturers, test houses, certification centres).
- The Certification Declaration (CD) states that the product passed certification; the manufacturer compiles it into the firmware.
- Sources of DACs: a PAA operator or PKI service provider issues PAIs and DACs for your Vendor ID, or the module vendor pre-provisions them. Espressif's pre-provisioned Matter modules come with the DAC key pair, DAC and PAI certificates flashed, plus a CSV manifest and QR codes; ask the Espressif representative to procure DACs.
- Per-device factory data: DAC and key, PAI, CD, discriminator, SPAKE2+ verifier, serial number, vendor and product IDs. Espressif's `esp-matter-mfg-tool` generates one manufacturing partition image per device from a CSV.
- Protect the DAC private key like any device identity key: flash encryption, a secure element, or the chip's key storage (`security-and-provisioning.md` section 2). During development use the SDK's test DACs and test PAA; production commissioners reject them.

### 3.5 OTA in Matter

Matter devices must support OTA updates, through Matter OTA or a vendor-specific method (ESP-Matter production guide). In Matter OTA an OTA Provider sends the image to the device (OTA Requestor) over the Bulk Data Exchange protocol, and the user approves the update. An OTA Provider that supports it can find the image location in the DCL. Nordic's implementation packs the image as `matter.ota`, stores it in external flash and installs it with MCUboot; SMP over BLE is offered as an alternative path outside the Matter network. Signing, staged rollout and rollback still apply (`fleet-ota-and-backend.md` section 1).

### 3.6 Certification and cost

Connectivity Standards Alliance fees as listed on the CSA membership page (October 2026):

| Level | Annual fee | Certification per product (develop, test, certify) | Derivative / transfer |
|---|---|---|---|
| Promoter | USD 112,500 plus initiation fee | USD 2,000 | USD 1,500 |
| Participant | USD 21,500 | USD 2,000 | USD 1,500 |
| Adopter | USD 7,500 | USD 3,000 | USD 2,500 |
| Associate | USD 0 | Cannot certify; white-label a certified product through the Certification Transfer Program: USD 2,500 plus USD 500 per product per year | |

Add to this:

- The authorized test lab's fees (quote per product).
- Thread certification of the stack or product, or Wi-Fi Alliance requirements for Matter over Wi-Fi, depending on the transport (check the current CSA policy for which components must be certified).
- Radio certification (CE/RED, FCC) and the cybersecurity requirements of each market (`security-and-provisioning.md` section 7).
- Ecosystem programmes (Works with Apple Home, Works with Google Home, Works with Alexa) have their own requirements beyond Matter certification (common practice).

For a small product line, the cheapest path is often a white-label of an already certified product or a vendor's certified module and reference firmware with a derivative certification; compare it with membership plus your own certification.

## 4. Zigbee

### 4.1 Versions

| Release | Date | Content |
|---|---|---|
| Zigbee 3.0 | Long established; the base of current devices and hubs | One application standard over Zigbee PRO, the Zigbee Cluster Library (ZCL) |
| Zigbee PRO 2023 (R23) | CSA press release 12 April 2023 | Dynamic Link Key (public/private key based key establishment), Device Interview (screen devices before they join), Trust Center Swap-Out (replace the hub without recommissioning every device), sub-GHz PHYs for Europe (800 MHz) and North America (900 MHz) |
| Zigbee 4.0 and Suzi | CSA press release 18 November 2025 | Zigbee Core R23.2; Dynamic Link Key, advanced frame counter synchronisation against replay, Trust Center swap-out, restricted mode and secured channel, 800/900 MHz PHYs, Zigbee Direct (hub-less onboarding over BLE), batch commissioning, CSL for sleepy-to-sleepy communication; fully backward compatible with Zigbee 3.0 and Smart Energy. Suzi is the brand for the sub-GHz mesh; the CSA site shows "Suzi Product Certification is Now Open" dated 2 September 2026 |

### 4.2 Network

- **Coordinator** (one per network, usually the hub) forms the network and runs the Trust Center that admits devices and distributes keys.
- **Routers** (mains devices) relay traffic and host sleepy children.
- **End devices**, often sleepy, attach to a parent.

The ESP Zigbee SDK supports Coordinator, Router and (Sleepy) End Device roles, Zigbee 3.0 and Zigbee PRO R23, and ZCL version 8 with more than 60 clusters and the Home Automation device types. It builds Zigbee devices on ESP32-H2 and ESP32-C6, and gateways that pair a Wi-Fi SoC (ESP32, ESP32-C3, ESP32-S3) with an 802.15.4 SoC.

Rules:

- Zigbee is not IP. A Zigbee product reaches the internet only through a gateway (the customer's hub, your own gateway, or a USB coordinator with open-source software such as Zigbee2MQTT or Home Assistant ZHA; common practice).
- Use install codes or the R23 dynamic link key for joining rather than the well-known default Trust Center link key, wherever the hubs you target support them (common practice; check each hub).
- Model the device with standard ZCL clusters so third-party hubs can control it without a custom converter.
- For a new consumer product without a legacy Zigbee installation, Matter over Thread is usually the better bet: same radio, IP, multi-ecosystem (common practice).

## 5. Chips

Specifications (currents, memory, packages) are in `microcontrollers/references/mcu-selection.md` sections 2 and 3; this table covers the stack side.

| Chip | Radios | Matter / Thread / Zigbee stack | Notes |
|---|---|---|---|
| ESP32-H2 | BLE 5 + 802.15.4, no Wi-Fi | ESP-Matter, OpenThread, ESP Zigbee SDK | Battery Thread and Zigbee devices; the RCP in Espressif border routers |
| ESP32-C6 | Wi-Fi 6 + BLE 5 + 802.15.4 | Same, plus Matter over Wi-Fi | Mains devices that need Wi-Fi, or either transport from one design |
| ESP32-C5 | Dual-band Wi-Fi 6 + BLE + 802.15.4 | ESP-IDF support (check ESP-Matter and Zigbee SDK status for the chip) | 5 GHz Wi-Fi with 802.15.4 |
| nRF52840 | BLE + 802.15.4 | nRF Connect SDK 3.4.x LTS, Matter add-on, Zigbee R23 add-on | Feature complete as of NCS 3.4.0: fixes for five years, no new features |
| nRF54L15 | BLE + 802.15.4 | nRF Connect SDK, Matter add-on | Nordic's current low-power part for new BLE / Thread / Matter designs |
| EFR32MG24 | BLE + 802.15.4, up to +19.5 dBm | Simplicity SDK: Zigbee, OpenThread, Matter | High 802.15.4 sensitivity and certified stacks; Secure Vault on some parts |

Use a pre-certified module unless volume pays for RF layout and radio certification (`microcontrollers/references/mcu-selection.md` section 7).

## 6. SDKs as of October 2026

| SDK | State | Notes |
|---|---|---|
| ESP-IDF | v6.1 released 27 August 2026 ("Latest"); v6.0.x and v5.5.x maintained | ESP-IDF 6.0 moved Wi-Fi provisioning out of the core (`security-and-provisioning.md` section 3.4) |
| ESP-Matter | Branches release/v1.4, v1.4.2, v1.5, v1.6; main toward Matter 1.7 | Recommends ESP-IDF v6.0.2 for most projects; works with a pinned connectedhomeip commit |
| ESP Zigbee SDK | v2.x | Zigbee 3.0 and Zigbee PRO R23 |
| ESP Thread Border Router | Thread 1.4 Certified Component | Wi-Fi SoC host plus 802.15.4 RCP; NAT64, credential sharing, TREL, Web GUI |
| nRF Connect SDK | v3.4.0, long-term support for five years (Nordic blog of 2 July 2026); based on Zephyr 4.4, Mbed TLS 4.1.0, TF-M 2.3 | Last release line that includes nRF52 Series support; Matter samples migrated to the Matter add-on |
| nRF Connect SDK Matter add-on | v1.0.0, integrated with NCS 3.4.0 | Matter and Zigbee add-on v1.0.0 lists Matter 1.5.0 and the Zigbee R23 add-on 1.4.0 |
| Silicon Labs Simplicity SDK | 2026.6.1 (29 July 2026) | Silicon Labs Matter 2.9.1-1.6 (3 August 2026) targets Matter 1.6 |

Pin the exact SDK version (and for Matter, the connectedhomeip commit the SDK uses) in the repository; record it in the certification file, because a certified build is tied to the stack version.

## 7. Designing a Matter or Thread product

1. **Pick device types and transport.** Battery sensor: Matter over Thread, SED. Mains plug or light: Thread router or Wi-Fi. Camera: Wi-Fi (Matter 1.5+).
2. **Pick chip, module and SDK** from sections 5 and 6, with flash for two images plus factory data (two app slots, `embedded-firmware/references/webui-and-ota.md` section 7).
3. **Get a Vendor ID** (CSA membership) and plan PAI/DAC supply: own PKI through a PAA operator, a provisioning service, or pre-provisioned modules.
4. **Factory flow:** per-device manufacturing partition (DAC, verifier, discriminator, serial), QR code and manual code printed on the device and packaging, records kept so support can look up a serial (`security-and-provisioning.md` section 3.1).
5. **Security:** secure boot and flash encryption on production units, debug ports locked, DAC key protected (`security-and-provisioning.md`).
6. **Power budget** for SEDs: poll period, reporting interval, subscription intervals requested by controllers (`iot-architecture.md` section 3).
7. **OTA plan:** Matter OTA image format, signing keys, rollout policy (`fleet-ota-and-backend.md`).
8. **Certification plan:** test lab booked, Thread or Wi-Fi component status checked, radio and cybersecurity tests scheduled, budget from section 3.6.

## 8. Testing

- **chip-tool** (the connectedhomeip command-line controller) or the SDK's Python controller for scripted commissioning, attribute reads, writes and subscriptions (common practice).
- Commission with at least two ecosystems (for example Apple Home and Google Home) and confirm multi-admin: both control the device, removal from one leaves the other working.
- Thread topology: device several hops from the border router, border router reboot, two border routers from different vendors, parent change while a sleepy device sleeps.
- Factory reset and recommissioning, repeated 50 times without a leftover fabric or credential.
- OTA from the oldest shipped version to the newest, with a power cut during download and during installation; rollback on a failing self-test.
- Battery: measure average current over a day with real controller subscriptions, not only with the device idle.
- Coexistence: Wi-Fi traffic on a neighbouring channel while the 802.15.4 link is in use.

## Sources

- OpenThread, Node roles and types: https://openthread.io/guides/thread-primer/node-roles-and-types. Used for roles, 32 Mesh Extenders, 16 to 23 target, 511 children.
- OpenThread Border Router overview: https://openthread.io/guides/border-router. Used for OTBR functions and RCP design.
- RFC 9665, Service Registration Protocol for DNS-Based Service Discovery (June 2025): https://www.rfc-editor.org/info/rfc9665.
- Thread Group, Thread 1.4 Features White Paper (September 2024): https://www.threadgroup.org/Portals/0/Documents/Thread_1.4_Features_White_Paper_September_2024.pdf. Thread Group press releases list (Thread 1.3 opened July 2022): https://www.threadgroup.org/news-events/press-releases.
- Silicon Labs, Including Thread 1.4 features in SoC applications: https://docs.silabs.com/openthread/3.1.0/configuring-openthread-apps-for-thread-1-4/01-including-thread-1-4-features-in-soc-applications. Used for mandatory border-router features.
- Espressif, ESP Thread Border Router documentation: https://docs.espressif.com/projects/esp-thread-br/en/latest/. Used for architecture, features, Thread 1.4 component certificate.
- CSA, Matter 1.5.1 press release (31 March 2026): https://csa-iot.org/newsroom/matter-1-5-1-enhancing-camera-performance-and-expanding-device-flexibility/. Matter 1.6 press release (17 June 2026): https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/. Matter 1.5 date from press coverage (for example https://homekitnews.com/2025/11/20/matter-1-5-finally-adds-support-for-smart-cameras-and-more/).
- Nordic Semiconductor, Matter add-on documentation: data model https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter/latest/matter/overview/data_model.html, commissioning https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter/latest/matter/overview/commissioning.html, DFU https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter/latest/_sources/matter/overview/dfu.rst.txt, release notes v1.0.0 https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter/latest/release_notes/release_notes_v100.html, Matter and Zigbee add-on release notes https://nrfconnectdocs.nordicsemi.com/addons/ncs-matter-zigbee/latest/release_notes.html.
- Espressif, ESP-Matter production considerations: https://docs.espressif.com/projects/esp-matter/en/latest/esp32/production.html. ESP-Matter repository README: https://github.com/espressif/esp-matter. Used for DAC/PAI/PAA, CD, mfg tool, pre-provisioned modules, OTA requirement, branches, recommended ESP-IDF.
- CSA, Distributed Compliance Ledger: https://csa-iot.org/certification/distributed-compliance-ledger/.
- CSA, Become a member (fees): https://csa-iot.org/become-member/.
- CSA, Zigbee PRO 2023 press release: https://csa-iot.org/newsroom/zigbee-pro-2023-improves-overall-security-while-simplifying-experience/. Zigbee 4.0 and Suzi press release: https://csa-iot.org/newsroom/the-connectivity-standards-alliance-announces-zigbee-4-0-and-suzi-empowering-the-next-generation-of-secure-interoperable-iot-devices/.
- Espressif, ESP Zigbee SDK introduction: https://docs.espressif.com/projects/esp-zigbee-sdk/en/latest/esp32h2/introduction.html.
- Nordic, nRF Connect SDK v3.4.0 release notes: https://raw.githubusercontent.com/nrfconnect/sdk-nrf/v3.4.0/doc/nrf/releases_and_maturity/releases/release-notes-3.4.0.rst; LTS blog (2 July 2026): https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/nrf-connect-sdk-gets-long-term-support-with-version-3-4-0.
- Espressif, ESP-IDF releases: https://github.com/espressif/esp-idf/releases. Used for v6.1 (27 August 2026).
- Silicon Labs, Simplicity SDK 2026.6.1 release notes: https://docs.silabs.com/sisdk-release-notes/latest/sisdk-release-notes-overview/; Silicon Labs Matter 2.9.1-1.6: https://docs.silabs.com/matter/2.9.1/sisdk-matter-release-notes/ (versions and dates from the release-note titles).
