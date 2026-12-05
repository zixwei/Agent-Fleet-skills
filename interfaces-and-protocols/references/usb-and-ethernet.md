# USB and Ethernet

Use this file when you put USB or wired Ethernet on a board: USB 2.0 full-speed device hardware (pair routing, series resistors, ESD, VBUS sensing, self- or bus-powered), USB Type-C as a sink or a source, USB PD trigger chips, host ports and hubs, device classes and VID/PID rules, and Ethernet with a MAC plus RMII PHY, an SPI controller such as the W5500, magnetics and PoE. Basics already in the plugin: USB pull-ups and speeds in `electronics-fundamentals/references/digital-interfaces.md` sections 9 and 12; ESP32-S3 native USB and the USB-C sink pinout in `pcb-design/references/esp32-hardware.md` section 6; STM32 USB clocks and pull-ups in `microcontrollers/references/stm32.md` section 6; RP2040 USB in `microcontrollers/references/rp2040-rp2350.md` section 5; Ethernet chips and USB host options in `peripherals/references/communication-modules.md` sections 9 and 12; differential-pair geometry in `pcb-design/references/stackups-and-routing.md`; USB debugging with `lsusb`, usbmon and Wireshark in `embedded-firmware/references/bus-tools.md` section 9; connector ESD and surge in `interfaces-and-protocols/references/wiring-connectors-and-protection.md` and `pcb-design/references/protection-and-mains-safety.md`; emission limits in `pcb-design/references/emc-design-and-precompliance.md`.

## Quick rules

- Route USB 2.0 D+/D− as a 90 Ω differential pair (TI SPRAAR7: 81–99 Ω), skew within 50 mil (1.27 mm), no stubs or test points on the pair, at most four vias, over unbroken ground.
- Fit series resistors only where the MCU vendor asks: RP2040 27 Ω at the chip; STM32 full-speed none (ST AN4879); ESP32-S3 22–33 Ω footprints (`esp32-hardware.md`).
- Most USB MCUs have the 1.5 kΩ D+ pull-up inside. A second one breaks enumeration.
- Put a low-capacitance ESD array at the connector: USBLC6-2SC6 (3.5 pF max) or TPD2E2U06 (1.9 pF max).
- A self-powered device must sense VBUS and connect its D+ pull-up only while VBUS is present (AN4879). Divide VBUS down; never wire 5 V straight to a 3.3 V pin.
- Never back-feed VBUS from the board's own supply; OR the sources with diodes or an ideal-diode switch (common practice).
- USB-C sink: a separate 5.1 kΩ Rd from CC1 and from CC2 to ground (ST AN5225). Without USB PD, the board gets 5 V only.
- USB-C source: Rp to 5 V of 56 kΩ (default USB power), 22 kΩ (1.5 A) or 10 kΩ (3.0 A) on each CC, and switch VBUS on only after a sink is detected (AN5225).
- For 9–20 V from a PD charger use a PD sink controller (STUSB4500); everything on VBUS must then survive 20 V or more.
- A USB host port needs switched, current-limited VBUS with a fault flag (TPS2553 class) and bulk capacitance.
- Do not ship a product on someone else's VID/PID. Buy a VID (US$6,000, USB-IF), use pid.codes VID 0x1209 for open-source hardware, or request a PID under Espressif's 0x303A for Espressif-based designs.
- RMII needs one 50 MHz reference clock shared by MAC and PHY. On the original ESP32 it can enter only on GPIO0, a strapping pin: keep it off until the driver starts (ESP-IDF).
- PHY strap pins latch at reset. Change a strap with a 2.2 kΩ resistor (DP83848) and keep LEDs and other loads from pulling it the wrong way.
- MDIO needs a pull-up (1.5 kΩ for the DP83848).
- Use magnetics or a MagJack, 100 Ω pairs, and the centre-tap and termination network from the PHY datasheet.
- MCU without a MAC: W5500 (SPI up to 80 MHz, hardwired TCP/IP, 8 sockets).
- PoE: a PD controller with its detection and class resistors, an input bridge and TVS, then an isolated converter (TPS2378 reference design).

## 1. USB 2.0 device hardware

### 1.1 What the MCUs in this plugin offer

| MCU | USB | Data pins | Series resistors | D+ pull-up | Clock |
|---|---|---|---|---|---|
| ESP32-S2 / ESP32-S3 | Full speed OTG (and USB-Serial-JTAG on S3) | GPIO19 D−, GPIO20 D+ | 22–33 Ω footprints (`esp32-hardware.md` section 6.1) | internal | module crystal |
| Original ESP32 | none | — | — | — | use a USB-UART bridge |
| STM32 with USB FS | Full speed device or OTG | PA11 D−, PA12 D+ (most parts) | none needed (AN4879) | internal on most, external 1.5 kΩ on F103 (`stm32.md` section 6) | HSE crystal, or crystal-less HSI48 synchronised to SOF on parts that support it |
| RP2040 | Full speed device or host | dedicated USB_DP, USB_DM | 27 Ω each, close to the chip (Hardware design with RP2040) | internal (no external pull-ups) | 12 MHz crystal required |
| ATmega328P | none | — | — | — | USB-UART bridge (common practice) |

High speed (480 Mbit/s) needs a high-speed PHY, internal or ULPI; ST recommends ECMF02-2AMX6 class protection for HS and points to the USB-IF high-speed platform design guidelines for routing (AN4879).

### 1.2 Routing the pair

TI SPRAAR7J (High-Speed Interface Layout Guidelines) values for USB 2.0:

| Item | Value |
|---|---|
| Differential impedance | 81–99 Ω (90 Ω typical) |
| Single-ended (common-mode) impedance | 40.5–49.5 Ω (45 Ω typical) |
| Skew within the pair | 50 mil (1.27 mm) |
| Vias | at most 4 per trace |
| Stubs and test points on the pair | none |
| Spacing | 5 × trace width between pairs; 30 mil (0.76 mm) from other signals; 50 mil (1.27 mm) from clocks and periodic signals |
| Reference | solid ground plane, no splits or voids; at least 90 mil (2.29 mm) from the plane edge |
| ESD and EMI parts | as close as possible to the connector |

- Full speed on a two-layer 1.6 mm board: a true 90 Ω pair is very wide; a short pair over unbroken ground is accepted (common practice; `esp32-hardware.md` section 6.1). On four layers a thin prepreg makes 90 Ω practical (`pcb-design/references/stackups-and-routing.md` section 7).
- Route VBUS away from D+/D− (AN4879).
- Tie the two D+ pins of a USB-C receptacle together and the two D− pins together right at the connector, with the shortest possible stub.

### 1.3 ESD protection

| Part | Lines | Capacitance (I/O to GND) | IEC 61000-4-2 | Clamp | Package | LCSC |
|---|---|---|---|---|---|---|
| ST USBLC6-2SC6 | D+, D−, VBUS pin | 2.5 pF typ, 3.5 pF max (1.65 V) | 8 kV contact, 15 kV air | 17 V at 5 A (8/20 µs) | SOT-23-6 | C7519 |
| TI TPD2E2U06 | 2 lines | 1.5 pF typ, 1.9 pF max | ±25 kV contact, ±30 kV air | 12.4 V at 5 A (TLP) | SOT-5X3, SC70-3 | — |

- USBLC6-2 pinout: 1 I/O1, 2 GND, 3 I/O2, 4 I/O2, 5 VBUS, 6 I/O1. Every millimetre of track between connector, array and ground adds clamping voltage: ST's example shows about 6 nH adding more than 100 V.
- The USBLC6-2 VBUS pin has a 6 V minimum breakdown. On a PD sink that can negotiate 9–20 V, do not connect it to connector VBUS; connect it to a local 5 V or 3.3 V rail and protect VBUS with a TVS rated above the highest contract voltage (common practice from the datasheet value).
- ST lists ESDA7P60-1U1M for VBUS next to the USBLC6 (AN4879).
- STM32 USB pins are rated 2 kV HBM; anything with a receptacle faces IEC 61000-4-2 (AN4879).

### 1.4 VBUS sensing, bus- and self-powered

| Device type | VBUS sensing | D+ pull-up |
|---|---|---|
| Bus-powered (runs only from USB) | not required: the device is powered only when connected (AN4879) | always on |
| Self-powered (own supply, USB optional) | required (AN4879) | connect only while VBUS is present |

STM32 divider for PA9 (5 V tolerant, but keep it below 4 V; AN4879): 33 kΩ from VBUS and 82 kΩ to ground at VDD 3.0–3.6 V; 82 kΩ and 68 kΩ at VDD 1.65–2.0 V. The input must stay below 4 V and above 0.7 × VDD; about 200 µA of divider current is tolerated. At 5.0 V VBUS the 33 k / 82 k divider gives 3.57 V (computed). Where GPIO ratings are tighter, ST shows a 2N7002 with a 10 kΩ gate resistor and 1 MΩ divider (inverted logic).

ESP32-S2/S3: Espressif treats VBUS as valid above 4.75 V and invalid below 4.35 V and wants the monitor pin low within 3 ms of unplugging (`esp32-hardware.md` section 6.2).

Current: a USB 2.0 port gives 500 mA at 5 V by default, USB 3.x 900 mA (AN5225 Table 3). The lower limit before configuration and in suspend comes from the USB 2.0 specification (unverified: the usb.org download could not be read for this file); check it before designing a battery charger that starts at plug-in.

### 1.5 Clock accuracy

- RP2040 needs an external 12 MHz crystal for USB; the internal oscillator is not accurate enough (Hardware design with RP2040).
- Crystal-less STM32 parts lock their 48 MHz oscillator to the host's start-of-frame packets; this works only as a device, not as a host (AN4879).

## 2. USB Type-C

### 2.1 As a device (sink)

Receptacle connections (pin numbers from `esp32-hardware.md` section 6.2): CC1 (A5) and CC2 (B5) each through their own 5.1 kΩ to ground; D+ (A6, B6) tied; D− (A7, B7) tied; VBUS (A4, A9, B4, B9) to the input protection; SBU (A8, B8) open; GND and shield to ground.

- Only an Rd of ±10 % tolerance lets the sink read the advertised current; ±20 % or a voltage clamp cannot (AN5225 Table 6).
- A source sees Rd on one CC as "sink attached"; Rd on both CC pins of the source means a debug accessory and Ra on both an audio adapter accessory (AN5225 Table 4). Use two resistors; one resistor shared by both CC pins is a common cause of chargers that never switch on VBUS (common practice).
- To use more than 500 mA without PD, read the CC voltage with an ADC or comparator (2.3).
- A sink with a flat battery keeps Rd present while unpowered ("dead battery"); PD controllers provide this, a plain resistor does it by nature (AN5225 section 11.3.1).

### 2.2 As a source

Rp values on each CC pin (AN5225 Table 5):

| Advertised | Rp to 4.75–5.5 V | Rp to 3.3 V ±5 % | Current source |
|---|---|---|---|
| Default USB power | 56 kΩ ±20 % | 36 kΩ ±20 % | 80 µA ±20 % |
| 1.5 A at 5 V | 22 kΩ ±5 % | 12 kΩ ±5 % | 180 µA ±8 % |
| 3.0 A at 5 V | 10 kΩ ±5 % | 4.7 kΩ ±5 % | 330 µA ±8 % |

- Fit Rp on both CC pins; the attached sink's Rd pulls one of them down. Monitor the CC voltages (ADC or comparator) and switch VBUS on only after a sink is attached (AN5225).
- Cable assemblies and captive cables that present Rp use 56 kΩ ±5 % to tolerate IR drop (AN5225 footnote to Table 5); a source with a Type-A receptacle needs no CC parts.
- A 3 A advertisement needs a supply, switch and connector rated for 3 A.

### 2.3 Sink: reading the advertisement

| Advertisement | CC voltage at the sink (vRd) | Threshold above it |
|---|---|---|
| Default USB | 0.25–0.61 V | 0.66 V |
| 1.5 A | 0.70–1.16 V | 1.23 V |
| 3.0 A | 1.31–2.04 V | — |

(AN5225 Table 7.) The CC pin connected through the cable reads in one of these windows; the other is open or shows Ra, which stays below 0.15 V (vRa window −0.25 to 0.15 V, AN5225). A 0.2 V decision level separates the two (computed).

### 2.4 USB PD sink trigger chips

| Part | What it does | Key data | LCSC |
|---|---|---|---|
| ST STUSB4500 | Standalone PD sink, negotiates without an MCU ("auto-run"); 3 sink PDOs in NVM, changeable over I2C | up to 20 V, 5 A, 100 W; PDO1 5 V, PDO2/PDO3 5–20 V in 50 mV steps; NVM defaults 5 V/1.5 A, 15 V/1.5 A, 20 V/1 A; VDD 4.1–22 V, VSYS 3.0–5.5 V; Rd 5.1 kΩ integrated; dead-battery support; I2C 0x28–0x2B; VBUS_EN_SNK drives a P-MOSFET; integrated VBUS discharge; QFN-24 4 × 4 mm | C2678061 |
| WCH CH224K | Fixed-voltage PD trigger | (unverified: the WCH datasheet could not be read; check its CFG table before use) | C970725 |

Design checklist (common practice):

- Gate the load with a P-MOSFET from the controller's power-good or enable output so the load sees only the negotiated voltage.
- Rate every part on VBUS (input capacitors, TVS, regulators, the ESD array's VBUS pin) for the highest PDO plus transients.
- Fall back gracefully: a non-PD charger offers only 5 V.

## 3. Host ports and hubs

- Supply VBUS through a current-limited switch. TI TPS2553: 2.5–6.5 V input, current limit set by RILIM from about 75 mA to 1.7 A (IOS(nom) ≈ 23950 / RILIM^0.977, mA and kΩ), 85 mΩ typical (SOT-23-6), active-high enable (TPS2552 active-low), open-drain FAULT with 7.5 ms overcurrent deglitch, reverse-voltage blocking. The datasheet's USB reference design uses at least 120 µF per hub on the downstream ports.
- Set the limit above 500 mA (USB 2.0 default, AN5225) with margin for inrush, and below what the connector and the board supply can carry.
- Read FAULT into a GPIO; turn VBUS off before deep sleep (common practice; `communication-modules.md` section 12).
- ESP32-S2/S3 USB host (ESP-IDF): full and low speed; RP2040 host through TinyUSB; MAX3421E over SPI for other MCUs (`communication-modules.md` section 12).
- An embedded hub chip needs its own crystal, its own 3.3 V supply, per-port power switching for host designs, and the same pair rules on every port (common practice).

## 4. Device classes

TinyUSB, which ESP-IDF, the Pico SDK and many STM32 projects use, has class drivers for Audio, Bluetooth HCI, CDC serial, DFU (and DFU runtime in its examples), HID, MIDI, Mass Storage, MTP, network, printer, USBTMC, vendor and video (TinyUSB documentation).

| Class | Use | Host driver | Notes |
|---|---|---|---|
| CDC-ACM | Virtual serial port: logs, AT commands, bootloader | built into current Windows, macOS and Linux (common practice) | The baud rate the host sets is only a number; DTR handling decides whether firmware waits for a terminal (`bus-tools.md` section 9.3) |
| HID | Keyboards, mice, game controllers, custom reports | built in | No driver install; report descriptor defines the data; 64-byte reports at full speed (common practice) |
| MSC | USB stick, firmware drop folder | built in | Host owns the file system while mounted; do not write it from firmware at the same time |
| DFU | Firmware update | dfu-util, vendor tools | DFU runtime in the app, DFU mode in the bootloader |
| MIDI | Music controllers | built in | Class-compliant; no driver |
| UAC (Audio) | Microphones, sound cards | UAC1 everywhere, UAC2 on current OSes (common practice) | Needs isochronous endpoints and clock feedback |

Composite devices (for example CDC plus MSC) use interface association descriptors so that the host binds one driver per function (common practice).

## 5. VID and PID

| Route | Cost and conditions (October 2026) |
|---|---|
| USB-IF Vendor ID | US$6,000 with or without the logo licence; USB-IF membership (US$5,000 per year) includes a VID; the logo licence alone costs US$3,500 for two years and is needed to use the USB logo, for products that pass compliance testing (usb.org) |
| pid.codes | Free PIDs under VID 0x1209 for open-source projects: public repository, recognised OSS/OSHW licence; request by pull request; 0x0xxx and 0x1xxx are reserved; 0x0001–0x0010 are listed as "pid.codes Test PID" |
| Espressif | PIDs under VID 0x303A for devices using an Espressif chip, mainly when a custom class needs its own host driver; request by pull request to espressif/usb-pids; not an endorsement |

- Test PIDs are for the bench. A shipped product needs its own VID/PID pair, or one allocated to it.
- Give every unit a unique serial-number string so hosts can tell boards apart (`bus-tools.md` section 9.1).

## 6. Ethernet architecture

| Option | Pieces | Stack | Choose it when |
|---|---|---|---|
| MCU MAC + RMII PHY | ESP32 (original) EMAC or STM32 ETH + LAN8720A, LAN8742A, DP83848, IP101 | lwIP on the MCU | MCU has a MAC; full 100 Mbit/s throughput |
| SPI controller with hardwired TCP/IP | WIZnet W5500 | offloaded; 8 sockets | MCU without MAC, or minimal RAM |
| SPI MAC+PHY | DM9051 (ESP-IDF driver), ENC28J60 (10BASE-T) | lwIP on the MCU | ESP32-S3 and others without a MAC wanting a normal stack |
| Module | PHY or W5500 board with MagJack | as above | prototypes |

Parts checked on lcsc.com (check stock before ordering):

| Part | Role | Package | LCSC |
|---|---|---|---|
| Microchip LAN8720A-CP-TR | RMII PHY | QFN-24 4 × 4 mm | C45223 |
| WIZnet W5500 | SPI Ethernet controller with PHY | LQFP-48 7 × 7 mm | C32843 |
| HanRun HR911105A | RJ45 MagJack, shielded, through-hole | — | C12074 |
| HRO TYPE-C-31-M-12 | USB-C 16-pin receptacle (USB 2.0) | SMD, right angle | C165948 |

The brief part comparison is in `communication-modules.md` section 9.

## 7. MAC to PHY: RMII

### 7.1 Signals and clock

RMII uses TXD0, TXD1, TX_EN, RXD0, RXD1, CRS_DV and one 50 MHz REF_CLK shared by MAC and PHY, plus the MDC/MDIO management pair. MII needs about twice as many pins with 25 MHz clocks; ESP-IDF supports only RMII on the ESP32.

Clock sources:

| Source | How | Notes |
|---|---|---|
| PHY generates 50 MHz from a 25 MHz crystal and outputs it | ESP32-Ethernet-Kit default (IP101GRI 50M_CLKO to GPIO0) | Keep the PHY's clock off at reset (RESET_N low disables it on the IP101GRI) |
| External 50 MHz oscillator to both | DP83848 in RMII mode needs a 50 MHz CMOS oscillator on X1, ±50 ppm; a 50 MHz crystal is not supported | Use an oscillator with an enable pin driven by the MCU when the clock enters a strapping pin |
| ESP32 APLL output | GPIO0 directly, or GPIO16/GPIO17 from the EMAC when PSRAM does not use them | Espressif: may be unstable while Wi-Fi or Bluetooth runs, conflicts with I2S use of the APLL, and does not suit some PHYs |

### 7.2 The ESP32 GPIO0 problem

GPIO0 is a strapping pin: a clock or low level on it at reset can put the chip into download mode. The ESP32 EMAC accepts an external REF_CLK only on GPIO0. Keep the clock off at boot by disabling the oscillator or holding the PHY in reset, then enable it in the driver; some PHYs still drive the clock while in reset, so check (ESP-IDF Ethernet page; ESP32-Ethernet-Kit guide).

### 7.3 PHY straps, reset and management

DP83848 (TI SNLS266E) as the worked example:

| Item | Value |
|---|---|
| Mode | MII_MODE strap (pin 39, RX_DV) low = MII (default), high = RMII or SNI; SNI_MODE (pin 6, TXD_3) then picks RMII (0) or 10 Mbit/s SNI (1) |
| PHY address | PHYAD[4:0] on pins 42–46, latched at reset; default 00001 (weak pull-up on PHYAD0, pull-downs on the rest); address 0 strapped forces isolate mode |
| Strap resistors | 2.2 kΩ to change a default; do not tie straps directly to a rail |
| MDIO | 1.5 kΩ pull-up |
| Reset | RESET_N low for at least 1 µs re-latches straps; wait 3 µs before MDIO access |
| Clock at power-up | X1 stable for 167 ms (84 ms in RMII mode) |
| Bias | TD± and RD± need 3.3 V bias; RBIAS 4.87 kΩ 1 % to ground |
| LEDs | LED_LINK, LED_SPEED, LED_ACT/COL; LED_CFG strap on pin 40 selects the LED mode |

General rules (common practice): strap pins often double as data or LED pins, so anything connected to them must not override the strap during reset; give the PHY a reset line from the MCU; read the PHY ID registers over MDIO at bring-up before debugging anything else.

LAN8720A details (REF_CLK in or out, nINTSEL strap, PHYAD0 strap) could not be checked: Microchip's datasheet server refused the fetch (robots.txt). Use the current Microchip datasheet; `communication-modules.md` section 9 summarises the part.

### 7.4 Magnetics, connector and pairs

- Ethernet needs magnetics. A MagJack (RJ45 with integrated transformer), such as HanRun HR911105A (`digital-interfaces.md` section 12; LCSC C12074), saves space.
- Wire the transformer centre taps and the line termination exactly as the PHY datasheet's typical application shows; PHYs that need bias on the line (DP83848: 3.3 V on TD±/RD±) and PHYs that must not have it differ (`digital-interfaces.md` section 12).
- Route the MDI pairs as 100 Ω differential, short, matched in length, no layer changes if possible (common practice).
- Keep ground and power planes out from under the magnetics' cable side; the cable side belongs to the chassis or shield (common practice).
- Shield to chassis through 1 MΩ in parallel with a 1–10 nF high-voltage capacitor (common practice; `digital-interfaces.md` section 12).
- Channel length: 100 m (common practice).

### 7.5 W5500 (SPI offload)

WIZnet W5500: SPI up to 80 MHz, modes 0 and 3; embedded 10/100 PHY with auto-negotiation; 8 independent sockets and 32 KB of buffer; TCP, UDP, ICMP, IPv4, ARP, IGMP, PPPoE (no IP fragmentation); 3.3 V with 5 V tolerant I/O; power-down and wake-on-LAN over UDP; LQFP-48 7 × 7 mm (LCSC C32843). Reference schematics are on docs.wiznet.io; follow their transformer and termination network.

ENC28J60 (Microchip): 10BASE-T only, SPI to 20 MHz, 8 KB buffer, needs a host TCP/IP stack (`communication-modules.md` section 9); keep it for existing designs (common practice).

## 8. PoE powered device (PD)

TI TPS2378 (IEEE 802.3at Type 2 PD controller) as the example:

| Item | Value |
|---|---|
| Detection resistor | 24.9 kΩ ±1 % (standard window 23.7–26.3 kΩ) |
| Class 0 / 1 / 2 / 3 / 4 resistor | 1270 / 243 / 137 / 90.9 / 63.4 Ω |
| Power at the PD | class 0: 0.44–12.95 W; class 1: to 3.84 W; class 2: to 6.49 W; class 3: to 12.95 W; class 4: 12.95–25.5 W |
| UVLO | 38.1 V rising, 32 V falling (typical); operation 30–57 V after start |
| Current | inrush limit 140 mA typical; operating limit 1.0 A typical; continuous to 0.85 A |
| Protection | SMAJ58A TVS for indoor use; 1–2 A, 100 V input bridge; 0.1 µF 100 V input capacitor |
| Signals | T2P (Type 2 PSE or adapter present), APD (adapter priority), CDB (holds the DC/DC soft-start during inrush) |
| Package | HSOP-8 PowerPAD (PowerPAD to VSS) |

Behind the PD controller sits an isolated DC/DC (flyback or forward) that keeps the cable side isolated from the rest of the device (common practice; follow the controller's reference design). Espressif's ESP32-Ethernet-Kit PoE board takes 802.3at power and outputs 5 V at 1.4 A.

## 9. Wiring tables

### 9.1 USB-C device to MCU

| Receptacle | ESP32-S3 | STM32 (USB FS) | RP2040 | Parts between |
|---|---|---|---|---|
| D+ (A6, B6) | GPIO20 | PA12 | USB_DP | ESD array; 22–33 Ω footprint (ESP32-S3), none (STM32), 27 Ω (RP2040) |
| D− (A7, B7) | GPIO19 | PA11 | USB_DM | same |
| VBUS | 5 V input through diode OR; divider to a GPIO if self-powered | divider (33 k / 82 k) to PA9 if self-powered | VBUS to the supply; divider to a GPIO if self-powered | fuse or PTC, TVS |
| CC1 (A5), CC2 (B5) | 5.1 kΩ each to GND | 5.1 kΩ each (or internal on UCPD parts, `stm32.md` section 6) | 5.1 kΩ each | — |
| GND, shield | GND | GND | GND | shield per enclosure plan (`wiring-connectors-and-protection.md`) |

### 9.2 RMII PHY

| Signal | ESP32 (ESP32-Ethernet-Kit) | STM32 (NUCLEO-144, UM1974) | PHY |
|---|---|---|---|
| REF_CLK | GPIO0 (clock input from the PHY) | PA1 (clock input from the PHY) | 50 MHz clock output |
| MDIO | GPIO18 | PA2 | MDIO, pull-up per PHY datasheet (DP83848: 1.5 kΩ) |
| MDC | GPIO23 | PC1 | MDC |
| CRS_DV | GPIO27 | PA7 | CRS_DV |
| RXD0 / RXD1 | GPIO25 / GPIO26 | PC4 / PC5 | RXD0 / RXD1 |
| TX_EN | GPIO21 | PG11 | TX_EN |
| TXD0 / TXD1 | GPIO19 / GPIO22 | PG13 / PB13 | TXD0 / TXD1 |
| PHY reset | GPIO5 | NRST via solder bridge | RESET_N |

ESP32 RMII data pins are fixed by IO_MUX and cannot be moved; MDC/MDIO can use any free GPIO (ESP-IDF). The STM32 pins are the Nucleo-144 assignment; other packages offer alternatives in the datasheet's alternate-function table.

### 9.3 W5500 over SPI

| W5500 pin | ESP32 / ESP32-S3 | STM32 | ATmega328P (Uno) | RP2040 |
|---|---|---|---|---|
| SCLK | SPI host SCK | SPIx_SCK | PB5 / D13 | SPI0 SCK |
| MOSI | host MOSI | SPIx_MOSI | PB3 / D11 | SPI0 TX |
| MISO | host MISO | SPIx_MISO | PB4 / D12 | SPI0 RX |
| SCSn | any GPIO, pull-up | GPIO, pull-up | PB2 / D10 (Ethernet library default CS, common practice) | any GPIO |
| INTn | GPIO with interrupt | EXTI pin | PD2 / D2 (INT0) if used | any GPIO |
| RSTn | GPIO, pull-up | GPIO | any pin | any GPIO |
| 3.3 V, GND | 3.3 V supply sized for the PHY (common practice: check the datasheet current) | same | 3.3 V regulator; W5500 I/O tolerates 5 V signals | same |

## 10. Firmware examples

### 10.1 TinyUSB device descriptor (CDC), development IDs

```c
#include "tusb.h"

tusb_desc_device_t const desc_device = {
    .bLength            = sizeof(tusb_desc_device_t),
    .bDescriptorType    = TUSB_DESC_DEVICE,
    .bcdUSB             = 0x0200,
    .bDeviceClass       = TUSB_CLASS_MISC,         /* IAD: lets CDC's two interfaces bind together */
    .bDeviceSubClass    = MISC_SUBCLASS_COMMON,
    .bDeviceProtocol    = MISC_PROTOCOL_IAD,
    .bMaxPacketSize0    = CFG_TUD_ENDPOINT0_SIZE,
    .idVendor           = 0x1209,                  /* pid.codes */
    .idProduct          = 0x0001,                  /* pid.codes test PID: bench only, never ship */
    .bcdDevice          = 0x0100,
    .iManufacturer      = 1,
    .iProduct           = 2,
    .iSerialNumber      = 3,                       /* unique per unit */
    .bNumConfigurations = 1,
};

uint8_t const *tud_descriptor_device_cb(void)
{
    return (uint8_t const *)&desc_device;
}
```

### 10.2 STM32: connect the D+ pull-up only with VBUS (self-powered)

```c
/* PA9 senses VBUS through 33 k / 82 k. On parts with an internal pull-up, the HAL
 * connects it in HAL_PCD_Start() and removes it in HAL_PCD_Stop() (check your HAL
 * version; with the USB device middleware use USBD_Start / USBD_Stop). */
void usb_vbus_poll(PCD_HandleTypeDef *hpcd)
{
    static bool attached;
    bool vbus = HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_9) == GPIO_PIN_SET;
    if (vbus && !attached) {
        HAL_PCD_Start(hpcd);
    } else if (!vbus && attached) {
        HAL_PCD_Stop(hpcd);
    }
    attached = vbus;
}
```

### 10.3 ESP-IDF Ethernet with an external 50 MHz clock on GPIO0

```c
#include "esp_eth.h"

eth_mac_config_t mac_cfg = ETH_MAC_DEFAULT_CONFIG();
eth_esp32_emac_config_t emac_cfg = ETH_ESP32_EMAC_DEFAULT_CONFIG();
emac_cfg.smi_gpio.mdc_num = 23;
emac_cfg.smi_gpio.mdio_num = 18;
emac_cfg.clock_config.rmii.clock_mode = EMAC_CLK_EXT_IN;   /* PHY or oscillator drives GPIO0 */
esp_eth_mac_t *mac = esp_eth_mac_new_esp32(&emac_cfg, &mac_cfg);

eth_phy_config_t phy_cfg = ETH_PHY_DEFAULT_CONFIG();
phy_cfg.phy_addr = 1;               /* from the PHY's address straps */
phy_cfg.reset_gpio_num = 5;         /* held low at boot so GPIO0 sees no clock */
esp_eth_phy_t *phy = esp_eth_phy_new_generic(&phy_cfg);  /* or a driver from esp-eth-drivers */

esp_eth_config_t cfg = ETH_DEFAULT_CONFIG(mac, phy);
esp_eth_handle_t eth = NULL;
ESP_ERROR_CHECK(esp_eth_driver_install(&cfg, &eth));
ESP_ERROR_CHECK(esp_eth_start(eth));
```

Field names follow the ESP-IDF v6.1 Ethernet page; older releases name some fields differently. Check the version you build with.

### 10.4 Arduino W5500

```c
#include <SPI.h>
#include <Ethernet.h>

byte mac[] = {0x02, 0x00, 0x00, 0x12, 0x34, 0x56};   /* locally administered: set bit 1 of byte 0 */

void setup() {
    Ethernet.init(10);                 /* SCSn pin */
    if (Ethernet.begin(mac) == 0) {    /* DHCP */
        /* no lease: check link LEDs, cable, Ethernet.hardwareStatus() */
    }
}
```

Use a MAC address from a block you own, or a locally administered address for internal networks (common practice).

## 11. PCB layout rules

- USB: connector, ESD array, then series resistors (if any), then the MCU, in a straight line; pair over unbroken ground; ground vias beside the signal vias at any layer change (section 1.2; `esp32-hardware.md` section 12).
- USB-C: tie the duplicate D+ and D− pins at the connector; keep the CC resistors close to the receptacle; make VBUS and GND pins short and wide.
- USB VBUS: fuse or PTC, TVS and bulk capacitor at the connector; route VBUS away from D+/D−.
- RMII: keep the 50 MHz REF_CLK short, point to point, with a 22–33 Ω series resistor at the source and ground on both sides; match RMII data traces roughly in length (common practice).
- PHY: decoupling at every supply pin; RBIAS resistor next to its pin; crystal or oscillator next to the PHY.
- MDI pairs: 100 Ω differential, matched, from PHY to magnetics with no stubs; clear the area under the magnetics' cable side (common practice).
- PoE: keep the 57 V input area apart from logic, observe the isolation spacing of the converter's transformer and optocoupler (`pcb-design/references/protection-and-mains-safety.md` for spacing methods).

## 12. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Nothing in `dmesg` on plug-in | No VBUS (charge-only cable, missing Rd on USB-C), D+/D− open | Check CC resistors (5.1 kΩ each), cable, VBUS at the board |
| "device descriptor read error" | D+/D− swapped, second D+ pull-up, long stub at the USB-C pins, wrong crystal | Scope D+/D− at plug-in; remove the extra pull-up |
| Works on USB-A, not on a USB-C charger | Shared CC resistor or none | One 5.1 kΩ per CC pin |
| Enumerates, then disconnects | Brown-out at plug-in, firmware restarts the stack | Check supply droop; add bulk capacitance |
| Self-powered device appears with no cable | Pull-up connected without VBUS | VBUS sensing (section 1.4) |
| PD board stays at 5 V | Charger lacks the PDO, cable not rated, trigger misconfigured | Read the controller's status over I2C (STUSB4500) |
| ESP32 boots into download mode with Ethernet fitted | REF_CLK on GPIO0 at reset | Hold the PHY in reset or gate the oscillator until the driver starts |
| Ethernet link LED on, no traffic | RMII clock missing or on the wrong pin, wrong PHY address, MII strap left at MII | Read PHY ID over MDIO; check REF_CLK with a scope; check straps |
| Link drops when Wi-Fi starts (ESP32) | ESP32-generated REF_CLK | Use the PHY's or an external oscillator's clock |
| No link at 100 Mbit/s, fine at 10 | Pair routing, wrong magnetics, termination network | Compare with the PHY reference design |
| W5500 reads 0x00 or 0xFF | SPI mode, CS, reset not released, 3.3 V supply weak | Read the chip-version register and compare with the datasheet value; scope SCSn and SCLK |
| PoE switch does not power the board | Detection or class resistor wrong, bridge missing (polarity) | 24.9 kΩ detection; input bridge |

## Corrections to common advice

- "USB always needs 22 Ω or 27 Ω series resistors." It depends on the MCU: ST says STM32 full-speed devices need none (AN4879), RP2040 needs 27 Ω (Hardware design with RP2040).
- "One 5.1 kΩ resistor on both CC pins is enough." AN5225 requires Rd on CC1 and CC2; use one resistor each.
- "USB-C gives 3 A." Only when the source advertises it with Rp (10 kΩ to 5 V) and the sink reads it from the CC voltage; the default is 500 mA for USB 2.0 (AN5225).
- "Put the USBLC6 on VBUS of any USB-C port." Its VBUS pin has a 6 V minimum breakdown (ST datasheet), so it cannot sit on a PD bus that negotiates 9–20 V.
- "Any VID/PID will do." A VID costs US$6,000 from USB-IF; open-source projects can use pid.codes, and Espressif allocates PIDs under 0x303A for its chips.
- "Let the ESP32 generate the 50 MHz RMII clock; it saves a part." Espressif warns that this clock can be unstable while Wi-Fi or Bluetooth runs and that it competes with I2S for the APLL; its own kit uses the PHY's clock.
- "Holding the PHY in reset keeps GPIO0 quiet." Some PHYs keep driving the clock in reset (ESP-IDF); gate the oscillator if unsure.
- "A 50 MHz crystal on the PHY works for RMII." The DP83848 needs a 50 MHz CMOS oscillator in RMII mode; a crystal is not supported (TI datasheet).
- "802.3at PoE gives the device 30 W." A Type 2 class 4 PD gets 12.95–25.5 W at its input (TPS2378 datasheet).

## Sources

- https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an5225-introduction-to-usb-typec-power-delivery-for-stm32-mcus-and-mpus-stmicroelectronics.pdf
- https://www.ti.com/lit/an/spraar7/spraar7.pdf
- https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf
- https://www.st.com/resource/en/datasheet/usblc6-2.pdf
- https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf
- https://www.st.com/resource/en/datasheet/stusb4500.pdf
- https://www.ti.com/lit/ds/symlink/tps2553.pdf
- https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24
- https://www.usb.org/getting-vendor-id
- https://pid.codes/howto/
- https://pid.codes/1209/
- https://github.com/espressif/usb-pids
- https://docs.tinyusb.org/en/latest/reference/index.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_eth.html
- https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-ethernet-kit/user_guide.html
- https://documentation.espressif.com/esp32_datasheet_en.pdf
- https://www.st.com/resource/en/user_manual/um1974-stm32-nucleo144-boards-mb1137-stmicroelectronics.pdf
- https://www.ti.com/lit/ds/symlink/dp83848c.pdf
- https://docs.wiznet.io/Product/Chip/Ethernet/W5500
- https://www.ti.com/lit/ds/symlink/tps2378.pdf
- https://www.lcsc.com/product-detail/C7519.html
- https://www.lcsc.com/product-detail/C2678061.html
- https://www.lcsc.com/product-detail/C970725.html
- https://www.lcsc.com/product-detail/C32843.html
- https://www.lcsc.com/product-detail/C45223.html
- https://www.lcsc.com/product-detail/C12074.html
- https://www.lcsc.com/product-detail/C165948.html
