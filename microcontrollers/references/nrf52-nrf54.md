# Nordic nRF52, nRF53 and nRF54 reference

Use this file when a design needs Bluetooth LE, Thread, Zigbee, Matter or ANT on a Nordic SoC: choosing the chip, choosing between a bare chip and a module, drawing the power, clock, antenna, USB and debug circuits, picking a dev kit, and setting up the SDK, bootloader and programming tools. Vendor comparison (Nordic against ESP32-C6/H2, STM32WB, Silicon Labs) is in `microcontrollers/references/mcu-selection.md`. RF feed lines and crystal layout are in `pcb-design/references/stackups-and-routing.md` ("RF feed and crystals"); other radio modules (LoRa, cellular, Wi-Fi) are in `peripherals/references/communication-modules.md`. Zephyr in depth: `embedded-firmware/references/rtos-and-zephyr.md`. Probes and GDB: `embedded-firmware/references/flashing-and-debugging.md`. Batteries and chargers: `electronics-fundamentals/references/power-and-batteries.md`.

Nordic's product specifications live on docs.nordicsemi.com. Copy the reference circuitry and component values for your exact chip, package and supply configuration from there; this file gives the decisions and the traps.

## Quick rules

- For a new BLE product start with a certified module (Raytac MDBT50Q or Ebyte E73-2G4M08S1C for nRF52840, MDBT42Q for nRF52832; check which certificates cover the exact variant). Design a bare chip only when volume justifies RF layout, antenna tuning and full radio certification.
- Default chip: nRF52840 when you want USB, Thread/Matter, the largest Arduino and CircuitPython ecosystem, or 5 V input. nRF54L15 for new low-power BLE designs on nRF Connect SDK. nRF52832 only for cost-down BLE without USB.
- Use nRF Connect SDK (Zephyr) for new firmware. The nRF5 SDK is in maintenance mode and does not support nRF53 or nRF54.
- Fit the DC/DC inductors and enable the DC/DC converter in firmware; it cuts radio current by up to about 35 %. Never enable DC/DC in firmware on a board without the inductors.
- nRF52840 high-voltage mode (supply on VDDH, for example a Li-ion cell or 5 V): VDD becomes an output of REG0 and defaults to 1.8 V. Program UICR.REGOUT0 (for example to 3.0 V or 3.3 V) before relying on 3.3 V GPIO levels.
- Fit the 32 MHz crystal with the tolerance the protocol needs (±40 ppm for Bluetooth per Raytac's module guide). Always route it as short as the reference layout.
- Fit a 32.768 kHz crystal for lowest sleep current, or use the internal RC oscillator with calibration. Configure firmware to match; a firmware expecting a crystal that is not fitted hangs at radio start-up.
- Keep the antenna area of a module free of copper on every layer and place the module at a board edge, antenna outward, following the module's keep-out drawing.
- On a bare-chip design copy Nordic's reference layout for the matching network and leave footprints for a π network so the antenna can be tuned with a network analyser.
- nRF52840 USB: connect VBUS (it powers the internal USB regulator), D+ and D− directly, and route a 90 Ω pair. Add an ESD array at the connector.
- Bring out SWDIO, SWDCLK, GND, VTref (VDD) and optionally nRESET on a 10-pin 1.27 mm Cortex header or a Tag-Connect footprint. The nRF52840 DK's "Debug out" connector programs external boards.
- New silicon revisions (nRF52840 build code Fx0, nRF52832 Gx0 and similar) start with debug access locked. Recover with `nrfjprog --recover` or `nrfutil device recover`, and keep UICR.APPROTECT at HwDisabled in development builds.
- NFC pins (P0.09, P0.10 on nRF52832/nRF52840) are NFC antenna inputs by default. Configure them as GPIO in UICR before using them as I/O.
- The reset pin (P0.18 on nRF52840, P0.21 on nRF52832) works as reset only when enabled in UICR; otherwise it is a GPIO.
- Use standard drive for GPIO; use high drive only where needed and keep LEDs above a few mA on a transistor.
- Budget sleep current from Nordic figures: about 0.4 µA System OFF and 1.5 µA System ON with RTC on nRF52840; 0.3 µA and 1.9 µA on nRF52832.
- Every product that uses Bluetooth must complete Bluetooth SIG qualification before it is sold, even with a pre-certified module.
- Use nRF Util (`nrfutil`) for programming; nrfjprog and the nRF Command Line Tools are archived.

## 1. Chip comparison

From Nordic's product pages unless marked.

| Chip | CPU | Flash / RAM | Radio | Max TX | Supply | USB | Packages |
|---|---|---|---|---|---|---|---|
| nRF52832 | Cortex-M4F 64 MHz | 512 or 256 KB / 64 or 32 KB | BLE, Bluetooth Mesh, ANT, NFC-A, 2.4 GHz proprietary | +4 dBm | 1.7–3.6 V | no | QFN48 6 × 6 mm, WLCSP50 |
| nRF52833 | Cortex-M4F 64 MHz | 512 KB / 128 KB | BLE (direction finding), Mesh, Thread, Zigbee, NFC-A | +8 dBm | 1.7–5.5 V | FS | aQFN73 7 × 7, QFN40 5 × 5, WLCSP; −40 to 105 °C |
| nRF52840 | Cortex-M4F 64 MHz | 1 MB / 256 KB | BLE, Mesh, Thread, Zigbee, 802.15.4, ANT, NFC-A; CryptoCell | +8 dBm | 1.7–5.5 V | FS | aQFN73 7 × 7, QFN48 6 × 6, WLCSP; 48 GPIO (aQFN73) |
| nRF5340 | App M33 128 MHz + network M33 64 MHz | App 1 MB / 512 KB; net 256 KB / 64 KB | BLE incl. LE Audio and direction finding, Mesh, Thread, Zigbee, Matter, NFC, ANT | not listed on the product page | 1.7–5.5 V | FS | aQFN94 7 × 7, WLCSP; −40 to 105 °C |
| nRF54L15 | M33 128 MHz + RISC-V coprocessor 128 MHz | 1.5 MB NVM / 256 KB | BLE incl. Channel Sounding, Mesh, Thread, Zigbee, Matter, proprietary up to 4 Mbps | +8 dBm (CSP), +7 dBm (QFN) | 1.7–3.6 V | none listed | QFN48, QFN52, QFN40, CSP47; −40 to 105 °C |
| nRF54H20 | Several M33 up to 320 MHz + RISC-V coprocessors | 2 MB NVM / 1 MB | BLE (Core 6.0 features), Thread, Matter, 802.15.4 | +10 dBm | not listed | High speed (480 Mbit/s), also CAN FD | WLCSP |

Siblings: nRF54L10 (1 MB / 192 KB) and nRF54L05 (0.5 MB / 96 KB) are pin-compatible with nRF54L15 in the QFN packages. nRF52810/52811/52820 are cut-down nRF52 parts for single-purpose BLE peripherals.

Bare-chip footprints in KiCad 10 (checked in 10.0.6): Package_DFN_QFN:Nordic_AQFN-73-1EP_7x7mm_P0.5mm (aQFN73), Package_DFN_QFN:Nordic_AQFN-94-1EP_7x7mm_P0.4mm (aQFN94, nRF5340), and Package_DFN_QFN:QFN-48-1EP_6x6mm_P0.4mm_EP4.6x4.6mm (drawn from Nordic's nRF51822 QFN48; check it against the nRF52832 package drawing).

### When to use which

| Need | Choose |
|---|---|
| BLE sensor or beacon, coin cell, no USB, lowest cost | nRF54L05/L10, or nRF52832 for existing nRF5 SDK code |
| BLE plus USB (HID, CDC, mass storage), CircuitPython or Arduino | nRF52840 |
| Thread, Zigbee or Matter over Thread | nRF52840 (most examples), nRF5340, or nRF54L15; Matter needs about 1 MB flash plus external flash for OTA (common practice) |
| LE Audio, or BLE and Thread running concurrently with headroom | nRF5340 |
| Bluetooth Channel Sounding (distance), lowest active current, 105 °C | nRF54L15 |
| Wearables or gaming peripherals with high-speed USB and heavy processing | nRF54H20 |
| Powered straight from a Li-ion cell or 5 V without a regulator | nRF52833, nRF52840, nRF5340 (VDDH input) |
| Wi-Fi as well | Add an nRF70 companion chip, or choose an ESP32 (`microcontrollers/references/esp-family.md`) |

## 2. Chip or module

Module families (Raytac, Ebyte, Minew, Ezurio, u-blox, Seeed), what each has inside, integration and certification duties: `peripherals/references/nrf5x-modules.md` (sections 13–15).

| | Module | Bare chip |
|---|---|---|
| RF design | Done: antenna, matching, crystal(s), usually DC/DC inductors and shield | You design and tune antenna, matching network and layout |
| Certification | Module carries FCC, IC, CE and other grants; host still needs its own EMC and SIG listing | Full intentional-radiator testing for every market |
| PCB | 2-layer is enough; castellated or LGA pads | aQFN73/94 needs via-in-pad or 0.1 mm traces and usually 4 layers; QFN48 is easier (common practice) |
| Cost | Higher per unit | Lower per unit, high one-off cost |

Modules:

| Module | Chip | Notes | KiCad footprint |
|---|---|---|---|
| Raytac MDBT50Q-1MV2 / -P1MV2 / -U1MV2 | nRF52840 | Chip antenna / PCB antenna / u.FL. Raytac lists FCC, IC, CE, Telec, KC, SRRC, NCC, RCM, WPC and Bluetooth qualification (UKCA only on the MDBT50Q-RX page). Used on the Adafruit Feather nRF52840 Express (Adafruit's downloads page). Contains the 32 MHz crystal and the REG1 DC/DC inductor; the 32.768 kHz crystal (XL1 / XL2) and the REG0 inductor (needed only for REG0's DC/DC in high-voltage mode) are external (MDBT50Q spec Ver.K; the current spec is Ver.L). Out of stock at LCSC in October 2026 (C5118826 / C5119772 / C2688382); Ebyte E73-2G4M08S1C (C356849) was in stock | RF_Module:Raytac_MDBT50Q |
| Raytac MDBT42Q-512KV2 / -P512KV2 / -U512KV2 | nRF52832 | 10 × 16 × 2.2 mm; chip / PCB / u.FL antenna | `RF_Module:Raytac_MDBT42Q` in KiCad 10 (compare it with the drawing of the variant you buy) |
| Ebyte E73-2G4M08S1C | nRF52840 (aQFN73) | 13 × 18 mm; ceramic antenna; +8 dBm; supply 1.7–5.5 V; −40 to +85 °C; ships unprogrammed; low cost. Ebyte's parameter page lists a 32 MHz oscillator and a 32.768 kHz clock on the module and names the die as nRF52840-QIAAC0, an older build code than the Fx0 in section 7.2 (check the marking on delivered parts). Ebyte's download page offers FCC, CE and TELEC certificate files: read them for the grant holder and conditions in your market. Take the pad list, crystal and DC/DC inductor details from Ebyte's user manual. LCSC C356849 (in stock in October 2026; check stock) | none in KiCad 10 (it has `RF_Module:E73-2G4M04S`, a different module) |
| Ebyte E73-2G4M04S1B | nRF52832 | | RF_Module:E73-2G4M04S (nRF52832 footprint; check pad match against the datasheet) |
| u-blox NINA-B3 (B301 antenna pin, B306 PCB antenna) | nRF52840 | 10 × 11.6 mm / 10 × 15 mm; B306 on the Arduino Nano 33 BLE (Arduino ABX00030 datasheet). u-blox lists all variants as no longer available: do not design in | none |
| u-blox NINA-B1 | nRF52832 | Legacy | RF_Module:NINA-B111 |
| Laird (Ezurio) BL652 | nRF52832 | Legacy | RF_Module:Laird_BL652 |

Module rules:

- Read the module's integration guide for which pins of the chip are exposed, whether the 32.768 kHz crystal is inside (often it is not: Raytac's design guide gives a specification for an external one), and whether VDDH/VBUS are brought out.
- Respect the antenna keep-out on all layers, the edge placement and the ground-pad via pattern exactly; the certification assumes them.
- Keep batteries, metal enclosures, displays and ground pours away from the antenna end (common practice).

## 3. Power

### 3.1 DC/DC converter

nRF52 chips have an internal LDO and an internal DC/DC buck for the core supply (REG1 on nRF52840). nRF52833/nRF52840 add a first stage, REG0, from VDDH. The DC/DC needs external inductors on the DCC (REG1) and DCCH (REG0) pins.

| Item | Value |
|---|---|
| REG1 inductors (DCC pin), nRF52832/nRF52840 | 10 µH plus a 15 nH series inductor (nRF52840 PS reference circuitry parts lists) |
| REG0 inductor (DCCH pin), nRF52840 | 10 µH (nRF52840 PS reference circuitry, DC/DC configurations) |
| Saving with DC/DC | up to about 35 %, rising with radio duty cycle (Nordic DevZone) |
| Footprint (common practice) | 0603 or 0805 for the µH parts, e.g. Inductor_SMD:L_0603_1608Metric; 0402 for 15 nH |

Rules:

- Choose inductors with the DC resistance, current rating and self-resonant frequency Nordic's reference BOM states; generic 10 µH parts with high DCR lose much of the saving (common practice).
- Place the inductors next to the DCC/DCCH pins with the shortest loop to the decoupling capacitor and ground (`pcb-design/references/power-and-thermal.md`, section 6).
- Firmware: from Zephyr 4.0 enable the converter in devicetree: `&reg1 { regulator-initial-mode = <NRF5X_REG_MODE_DCDC>; };` (the node is `&reg` on nRF52832), plus `&reg0 { status = "okay"; };` to switch the REG0 high-voltage stage to DC/DC. nRF5340 uses `&vregmain`, `&vregradio` (mode property) and `&vregh` (status). Earlier versions used board Kconfig options such as `CONFIG_BOARD_ENABLE_DCDC` and `CONFIG_BOARD_ENABLE_DCDC_HV`, which select `CONFIG_SOC_DCDC_NRF52X` and `CONFIG_SOC_DCDC_NRF52X_HV` (Zephyr 4.0 migration guide, nRF52840 DK board files). Check which Zephyr version your NCS release is built on. Enabling DC/DC without inductors leaves the chip without a core supply.

### 3.2 Supply modes (nRF52833, nRF52840, nRF5340)

| Mode | Supply pins | VDD | Use |
|---|---|---|---|
| Normal voltage | VDD and VDDH tied together, 1.7–3.6 V | input | Board with a 3.3 V or 1.8–3.6 V rail, coin cell |
| High voltage | VDDH 2.5–5.5 V (nRF52840 PS, recommended operating conditions); VDD is REG0's output | output, set by UICR.REGOUT0, default 1.8 V | Li-ion cell or 5 V straight in, no external regulator |

High-voltage traps:

- The default 1.8 V VDD is too low for many LEDs and 3.3 V peripherals. Zephyr's nRF52840 Dongle board code checks for high-voltage mode with REGOUT0 at its default and rewrites it to 3.0 V, then resets. Do the same in your own board init, or program REGOUT0 in the production hex.
- Erasing the chip (including `recover`) erases UICR, so REGOUT0 returns to 1.8 V. A debugger expecting 3.3 V I/O may then fail to connect until firmware sets it again.
- External circuits powered from VDD in this mode draw through REG0; keep that load small. The PS limits the external current (all GPIO current plus everything drawn from VDD) to 25 mA with radio TX at or below +4 dBm, 5 mA above +4 dBm and 1 mA in System OFF (nRF52840 PS, POWER electrical specification).
- REG0 needs VDDH at least 0.3 V above VDD, so REGOUT0 = 3.3 V needs VDDH ≥ 3.6 V (computed from the same table); a discharged Li-ion cell then lets VDD sag. Choose 3.0 V or lower when the cell must run down to 3.3 V (computed).
- For a Li-ion cell, feed VDDH from the battery and size the decoupling per the reference circuit; a charger such as BQ25101 (as on XIAO nRF52840) sits between USB and the cell.

### 3.3 Decoupling

Copy Nordic's reference circuitry for your package and configuration: it gives a specific value for each DEC pin (DEC1–DEC6, DECUSB), VDD and VDDH, and some DEC pins must be left without extra capacitance. Do not apply the generic "100 nF on every pin" rule to DEC pins (common practice).

## 4. Clocks

### 4.1 32 MHz crystal (HFXO)

- Required for the radio. Tolerance: ±40 ppm total for Bluetooth, ±50 ppm for ANT+ (Raytac design guide).
- nRF52: external load capacitors. nRF5340: optional internal capacitors, HFXO 7.0–20.0 pF in 0.5 pF steps (XOSC32MCAPS, value computed from the factory trim in FICR) and LFXO 6, 7 or 9 pF (XOSC32KI.INTCAP); external capacitors remain an option (nRF5340 PS, oscillators). nRF54L: the PS has INTCAP registers for HFXO and LFXO, and Zephyr's `nordic,nrf54l-hfxo` binding selects internal HFXO capacitors of 4.0–17.0 pF in 0.25 pF steps (`load-capacitors = "internal"`, `load-capacitance-femtofarad`). Set the devicetree to match what is fitted on the board.
- Nordic's nRF52840 reference circuitry uses a 2016 (2.0 × 1.6 mm) 32 MHz crystal with CL = 8 pF and ±40 ppm total tolerance. The HFXO accepts CL up to 12 pF and C0 up to 7 pF, with ESR up to 60 Ω (C0 3–7 pF) or 100 Ω (C0 ≤ 3 pF); a lower CL starts faster and draws less current (nRF52840 PS, CLOCK). Footprint: Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm.
- Nordic's PS defines CL from the two load capacitors, each in parallel with the pin capacitance (C_pin, 3 pF on XC1/XC2, 4 pF on XL1/XL2 for nRF52840) and its PCB stray (C_pcb), with the two sides in series. With equal sides that gives C1 = C2 = 2 × CL − C_pin − C_pcb (computed). Example (computed): CL = 8 pF and C_pcb about 1 pF give 16 − 3 − 1 = 12 pF, the value in Nordic's reference circuitry for that crystal. The generic 2 × (CL − 3 pF) rule gives 10 pF here and under-loads the crystal.
- Place the crystal within a few mm of XC1/XC2 with no traces under it.

### 4.2 32.768 kHz clock (LFCLK)

| Source | Accuracy | Current | Notes |
|---|---|---|---|
| Crystal (LFXO) on XL1/XL2 (P0.00/P0.01 on nRF52832/nRF52840) | crystal tolerance | lowest | Saves about 2–10 % in typical BLE use, more at very low duty cycles (DevZone) |
| Internal RC (LFRC) with calibration | ±500 ppm after calibration (±5 % uncalibrated), with calibration at least every 8 s and temperature steady within ±0.5 °C (nRF52840 PS) | slightly higher, periodic calibration uses the HFXO | No parts; the two pins become GPIO |
| Synthesised from HFXO | as HFXO | high | Testing only |

- Bluetooth needs the sleep-clock accuracy configured in the stack to match reality (Zephyr: `CONFIG_CLOCK_CONTROL_NRF_K32SRC_XTAL` or `CONFIG_CLOCK_CONTROL_NRF_K32SRC_RC`, plus the accuracy setting). A board built without the crystal running firmware that expects one never starts the radio.
- Nordic's nRF52840 reference circuitry uses a 3215 (3.2 × 1.5 mm) 32.768 kHz crystal (2012 on the WLCSP configuration) with CL = 9 pF and ±50 ppm, and 12 pF load capacitors; the LFXO accepts CL up to 12.5 pF (nRF52840 PS). With the model above, 2 × 9 − 4 − 12 leaves about 2 pF for PCB stray (computed). Footprints: Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm, Crystal:Crystal_SMD_2012-2Pin_2.0x1.2mm.

## 5. Antenna and RF layout

- Module: follow its keep-out and placement; nothing else to design.
- Bare chip: copy Nordic's reference layout (stackup, ANT pin matching network, ground vias) for the exact package; the matching values only hold for that geometry.
- Feed the antenna with a 50 Ω grounded coplanar waveguide over solid ground, as short as possible (`pcb-design/references/stackups-and-routing.md`, section 7 for JLCPCB impedance dimensions).
- Leave a π network (series element plus two shunt pads) between the chip's matching network and the antenna. Tune it on the finished board, in its enclosure, with a vector network analyser (common practice).
- Use a proven antenna: a chip antenna with its vendor's layout and clearance, or a published PCB antenna design reproduced exactly (common practice).
- Stitch ground vias along the feed and around the board edge near the antenna; keep the antenna region free of copper on all layers.

## 6. USB (nRF52833, nRF52840, nRF5340)

- VBUS (4.35–5.5 V, nRF52840 PS recommended operating conditions) powers the internal USB regulator; with USB as the only source, VBUS must also feed VDDH (PS reference circuitry note); its output pin (DECUSB on nRF52840) needs the reference capacitor. VBUS must be present for the USB peripheral to work even when the chip runs from another supply.
- Route D+ and D− as a 90 Ω differential pair straight to the connector. Nordic's reference circuitry has no parts in series with D+ and D−; it shows an optional 2.2 Ω series resistor in the VBUS supply and recommends it for new designs (nRF52840 PS reference circuitry, aQFN73 configuration 1).
- ESD array (for example USBLC6-2SC6) at the connector; 5.1 kΩ from each USB-C CC pin to GND for a device (common practice).
- In high-voltage mode you can feed VDDH from VBUS directly (as the nRF52840 Dongle does), so USB powers the whole chip.

## 7. Debug, reset, NFC and GPIO

### 7.1 SWD

- Pins: SWDIO and SWDCLK (dedicated), GND, and VDD as VTref. nRESET is optional; the debugger can reset over SWD.
- Use the 10-pin 1.27 mm Cortex pinout (1 VTref, 2 SWDIO, 4 SWCLK, 10 nRESET, 3/5/9 GND; see `microcontrollers/references/stm32.md`, section 7). Footprints: Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD or Connector:Tag-Connect_TC2050-IDC-NL_2x05_P1.27mm_Vertical.
- The nRF52840 DK's on-board J-Link programs external targets through its "Debug out" header.

### 7.2 APPROTECT (debug lock)

Revisions with improved APPROTECT (DevZone): nRF52805 rev 2 (Bx0), nRF52810 rev 3 (Ex0), nRF52811 rev 2 (Bx0), nRF52820 rev 3 (Dx0), nRF52832 rev 3 (Gx0), nRF52833 rev 2 (Bx0), nRF52840 rev 3 (Fx0).

- Factory state: access port locked; a CTRL-AP ERASEALL is needed to connect.
- To keep debug open: UICR.APPROTECT = HwDisabled (0x5A) and an MDK 8.45.0 or newer build without `ENABLE_APPROTECT` (nRF5 SDK) or `CONFIG_NRF_APPROTECT_LOCK` (NCS). The application must write UICR itself (or include it in the hex). Reset by pin, power or brown-out for UICR changes to take effect.
- To lock production units: build with `CONFIG_NRF_APPROTECT_LOCK=y` (or `ENABLE_APPROTECT`) and set UICR.APPROTECT to 0x00.
- Recovery: `nrfjprog --recover` (erases code and UICR, opens the port), or `nrfutil device recover`. Then program with `nrfutil device program --firmware app.hex` (check `nrfutil device --help` for the options of your version).
- OpenOCD and pyOCD can program nRF52 parts, but recovering a locked part is easiest with J-Link and nRF Util.

### 7.3 Reset pin and NFC pins

| Function | nRF52832 | nRF52840 | Configure |
|---|---|---|---|
| Pin reset | P0.21 | P0.18 | UICR PSELRESET; Zephyr 3.5 and later: `&uicr { gpio-as-nreset; };` (earlier: `CONFIG_GPIO_AS_PINRESET=y`). Undoing it needs a UICR erase |
| NFC antenna | P0.09, P0.10 | P0.09, P0.10 | Default NFC. As GPIO: UICR NFCPINS; Zephyr 3.5 and later: `&uicr { nfct-pins-as-gpios; };` (earlier: `CONFIG_NFCT_PINS_AS_GPIOS=y`). Undoing it needs a UICR erase |

Zephyr names: `nordic,nrf-uicr` binding and Zephyr 3.5 migration guide.

NFC antenna: a flat loop antenna (the DK's is a separate PCB) connected between NFC1 and NFC2, with one tuning capacitor on each pin. Size them so the coil resonates at 13.56 MHz with equal total capacitance on both pins; the PS gives the equations, and as an example a 2 µH antenna needs about 130 pF per pin. The reference circuitry marks the tuning capacitors as antenna dependent (nRF52840 PS, NFCT and reference circuitry). Used as GPIO, the NFC pins have higher capacitance and leak if driven to different levels; set both to the same level before sleep.

### 7.4 GPIO

- Standard drive by default; high drive (H0H1 and the related DRIVE settings) gives more current. With 0.4 V across the output: standard drive 1–4 mA (2 mA typical) at VDD ≥ 1.7 V; high drive at least 6 mA (10 mA sink, 9 mA source typical) at VDD ≥ 2.7 V and at least 3 mA at VDD ≥ 1.7 V. Internal pull-up and pull-down resistors are 11–16 kΩ, 13 kΩ typical (nRF52840 PS, GPIO electrical specification). Drive LEDs above a few mA and every relay through a transistor.
- GPIO levels equal VDD, which in high-voltage mode is REGOUT0 (section 3.2). No pin is 5 V tolerant.
- Some pins near the radio are recommended for low-frequency I/O only; check the pin assignment table in the PS before putting SPI clocks or PWM on them.
- The SAADC has 8 analog inputs (AIN0–AIN7) with 8, 10, 12 or 14 bit resolution settings, a 0.6 V internal reference and gains from 1/6 to 4. On nRF52840 it can also measure VDD and VDDH/5 (input VDDHDIV5, which needs an acquisition time of 10 µs or more) without external dividers (nRF52840 PS, SAADC).

## 8. Power consumption

| Figure | nRF52832 | nRF52840 | nRF54L15 |
|---|---|---|---|
| System OFF | about 0.3 µA | about 0.4 µA | down to 0.8 µA with global RTC (3.0 V) |
| System ON, RTC running, between BLE events | about 1.9 µA | about 1.5 µA | 0.7–2.9 µA sleep modes |
| Radio RX, 1 Mbps | 6.5 mA (3 V, DC/DC) | 6.26 mA (3 V, DC/DC) | 3.4 mA (3 V) |
| Radio TX, 0 dBm | 7.1 mA (3 V, DC/DC) | 6.40 mA (3 V, DC/DC) | 4.8 mA (3 V) |

Sources: DevZone power article (nRF52 sleep figures), Raytac MDBT50Q page (0.4 µA, 1.5 µA), Nordic nRF54L15 page. nRF52 radio figures are the typical values in the product specifications' current-consumption tables (HFXO running, 25 °C). Sources disagree: the nRF52840 key-features list quotes 4.8 mA TX at 0 dBm and 4.6 mA RX as peak currents; budget with the table values. Without DC/DC the nRF52840 table gives 10.8 mA TX at 0 dBm and 10.1 mA RX. Use Nordic's Online Power Profiler and a Power Profiler Kit II measurement for the real budget.

Worked example (computed): a BLE sensor on nRF52840 sleeping at 1.5 µA and averaging 10 µA extra for advertising every second draws about 11.5 µA. A 220 mAh CR2032 then lasts 220 / 0.0115 ≈ 19,000 h, about 2.2 years, before derating for temperature and pulse capability (`electronics-fundamentals/references/power-and-batteries.md`).

## 9. Certification

Bluetooth SIG qualification:

- Every product that uses Bluetooth must complete qualification on or before the date it is sold or distributed; unqualified products can be impounded by customs and face SIG enforcement (bluetooth.com).
- Qualification is done in the SIG's Qualification Workspace under your company's membership. A Product Qualification Fee applies to the first submission of a design; later products using the same design are not charged again. Check the current fee schedule before quoting.
- Using a qualified module and Nordic's qualified stack reduces testing, but the listing and fee are still yours. The product name and model number must match those used in sales.

Radio approvals (common practice):

- Each market has its own radio rules: FCC Part 15 (USA), ISED (Canada), the Radio Equipment Directive with CE marking (EU), UKCA (UK), MIC/TELEC (Japan), KC (Korea), NCC (Taiwan), SRRC (China).
- With a pre-certified module, reuse the module's grant: follow its antenna, layout and keep-out conditions, label the product with the module's ID (for example "Contains FCC ID: ..."), and still test the finished product for unintentional emissions, EMC and electrical safety. In the EU the declaration of conformity for the product is always the manufacturer's.
- A chip-down design needs full intentional-radiator testing in every market, plus antenna tuning in the final enclosure.
- Changing the antenna (for example a different external antenna on a u.FL module) can void the module grant; use antennas from the module maker's approved list.

## 10. Development boards

| Board | Chip | Notes |
|---|---|---|
| nRF52840 DK | nRF52840 | SEGGER J-Link on board with "Debug out" for external targets; Arduino Uno Rev3 headers; current-measurement pins and Power Profiler Kit II connection; NFC antenna; QSPI flash; 1.7–5.0 V from USB, external, Li-Po or CR2032. Zephyr target `nrf52840dk/nrf52840`; LEDs P0.13–P0.16, buttons P0.11, P0.12, P0.24, P0.25 |
| nRF52840 Dongle | nRF52840 | USB stick, no debugger; Nordic's bootloader for USB DFU (press RESET to enter); SWD header must be soldered on the back; button P1.06, reset P0.18; runs in high-voltage mode (REGOUT0 note above). Zephyr target `nrf52840dongle/nrf52840` (`/bare` for external probes) |
| Seeed XIAO nRF52840 / Sense | nRF52840 | 2 MB flash (P25Q16H); BQ25101 charger, 50 or 100 mA selected by P0.13; RGB LED P0.26/P0.30/P0.06 (active low); Sense adds LSM6DS3TR-C IMU and PDM microphone. Keep P0.14 low when reading the battery on P0.31 (3.6 V limit). Double-tap reset for the bootloader. Two Arduino cores: "Seeed nRF52 Boards" (BLE, low power) and "Seeed nRF52 mbed-enabled Boards" (ML, IMU, PDM) |
| Adafruit Feather nRF52840 Express | nRF52840 (certified module; Raytac MDBT50Q per Adafruit's downloads page) | 2 MB QSPI flash, UF2 bootloader, NeoPixel, LiPo charging, 2 × 5 1.27 mm SWD connector; CircuitPython 8.2+ needs bootloader 0.6.1+ |
| Arduino Nano 33 BLE (and Sense, Rev2) | nRF52840 in a u-blox NINA module | LSM9DS1 IMU on the original; Mbed OS based Arduino core; ArduinoBLE library. Module discontinued by u-blox: fine for prototypes, not as a product reference |

## 11. Toolchains and stacks

| Option | Use it when | Notes |
|---|---|---|
| nRF Connect SDK (Zephyr based) | All new Nordic work, required for nRF53/nRF54 | `west build -b nrf52840dk/nrf52840 app` then `west flash` (default runner nrfutil). VS Code extension installs the toolchain. MCUboot via sysbuild. nRF54L also has a bare-metal option |
| nRF5 SDK (legacy) | Maintaining existing nRF51/nRF52 products | Maintenance mode; SoftDevices S112/S113/S132/S140 |
| Adafruit nRF52 Arduino core | Arduino on Adafruit and similar nRF52832/nRF52840 boards | Bluefruit library on a SoftDevice; works with the Adafruit UF2 bootloader |
| Seeed nRF52 cores | XIAO nRF52840 | See the board table |
| Arduino Mbed OS Nano core | Nano 33 BLE family | ArduinoBLE; Arm retired Mbed in July 2026 and no longer maintains Mbed OS (ArmMbed GitHub page): do not start products on it |
| PlatformIO (platform nordicnrf52) | Arduino or Zephyr builds in VS Code | Its Zephyr version lags NCS; use NCS directly for Zephyr work (common practice) |
| Rust (embassy-nrf) | Async Rust | `embedded-firmware/references/rust-tinygo-and-others.md` |

Bluetooth stacks: Nordic SoftDevice Controller with the Zephyr host (NCS default), Zephyr's open-source controller, SoftDevices (nRF5 SDK and Adafruit core), Apache NimBLE, and BTstack.

## 12. Bootloaders and DFU

| Bootloader | Where | How to update |
|---|---|---|
| MCUboot | NCS, Zephyr | SMP over BLE, UART or USB with mcumgr or Nordic's Device Manager app; signed images; swap or overwrite slots (external flash for large images) |
| nRF5 SDK Secure Bootloader | nRF5 SDK products | Signed DFU packages built with `nrfutil nrf5sdk-tools`; BLE or serial |
| Adafruit UF2 bootloader | Adafruit boards, MDBT50Q-RX dongle, many clones | Double reset within 500 ms: UF2 drive plus CDC DFU (nRF52840 only); serial and OTA DFU with adafruit-nrfutil; UF2 family ID 0xADA52840 (nRF52840), 0x621E937A (nRF52833). Flash it with `make BOARD=<board> flash` over J-Link |
| Nordic bootloader on the nRF52840 Dongle | Dongle | USB DFU with nRF Connect Programmer or `nrfutil nrf5sdk-tools` packages |

Pick the bootloader before the PCB is final: MCUboot with OTA over BLE wants a second image slot, which on nRF52840 usually means an external QSPI flash (common practice; see `embedded-firmware/references/webui-and-ota.md` for safe-state rules during updates).

## 13. Programming tools

- J-Link: on every Nordic DK; J-Link EDU Mini or BASE for custom boards. Required for nrfjprog/nRF Util `device` commands with J-Link.
- nRF Util (`nrfutil`): `nrfutil install device`, then `nrfutil device program`, `recover`, `erase`. Replaces nrfjprog, which Nordic has deprecated and will remove from NCS.
- nRF Connect for Desktop: Programmer, Power Profiler and Bluetooth LE apps.
- CMSIS-DAP probes with OpenOCD or pyOCD work for programming and debugging (Zephyr lists `openocd` and `pyocd` runners).

## 14. Bare-chip checklist

- [ ] Chip, package and supply mode chosen; REGOUT0 planned if high-voltage mode.
- [ ] DC/DC inductors fitted with the reference values and enabled in firmware.
- [ ] DEC pins decoupled exactly as Nordic's reference circuitry for the package.
- [ ] 32 MHz crystal (±40 ppm for BLE) and load capacitors; LFXO fitted or RC selected in firmware.
- [ ] Antenna, matching network and π tuning pads copied from a reference; 50 Ω feed; keep-out.
- [ ] USB: VBUS connected, 90 Ω pair, ESD, CC resistors.
- [ ] SWD header with VTref; reset and NFC pins configured in UICR as intended; APPROTECT plan for production.
- [ ] Bluetooth SIG listing and radio approvals budgeted.

## Sources

- https://www.nordicsemi.com/Products/nRF52832
- https://www.nordicsemi.com/Products/nRF52833
- https://www.nordicsemi.com/Products/nRF52840
- https://www.nordicsemi.com/Products/nRF5340
- https://www.nordicsemi.com/Products/nRF54L15
- https://www.nordicsemi.com/Products/nRF54H20
- https://www.nordicsemi.com/Products/Development-hardware/nRF52840-DK
- https://www.nordicsemi.com/Products/Development-software/nRF5-SDK
- https://www.nordicsemi.com/Products/Development-tools/nRF-Command-Line-Tools
- https://www.nordicsemi.com/Products/Development-tools/nRF-Util
- https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/optimizing-power-on-nrf52-designs
- https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/working-with-the-nrf52-series-improved-approtect
- https://docs.zephyrproject.org/latest/boards/nordic/nrf52840dk/doc/index.html
- https://docs.zephyrproject.org/latest/boards/nordic/nrf52840dongle/doc/index.html
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/boards/nordic/nrf52840dongle/board.c
- https://www.raytac.com/product/ins.php?index_id=24 (MDBT50Q-1MV2 page: certifications, design guide, spec Ver.L)
- https://www.raytac.com/product/ins.php?index_id=31 (MDBT42Q-512KV2)
- https://www.raytac.com/product/ins.php?index_id=81 (MDBT50Q-DB-40 dongle board)
- https://www.raytac.com/product/ins.php?index_id=89 (MDBT50Q-RX)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/power.html (nRF52840 PS: normal / high-voltage mode, USB supply)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/ref_circuitry.html (nRF52840 PS: reference circuitry and parts lists)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/recommended_op_conditions.html (VDD, VDDH, VBUS ranges)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/clock.html (nRF52840 PS: HFXO and LFXO load capacitor model)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/nfc.html (nRF52840 PS: NFCT antenna tuning, NFC pins as GPIO)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/keyfeatures_html5.html (nRF52840 PS: key features)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/chapters/current_consumption/doc/frontpage.html (nRF52840 PS: current test conditions)
- https://docs.nordicsemi.com/r/de~7rocmcN70bRHnA4~zJA/FAeFRSKr_rOgKE0xPENq0w (nRF52840 PS: radio current table)
- https://infocenter.nordicsemi.com/topic/ps_nrf52840/clock.html (nRF52840 PS: HFXO, LFXO and LFRC electrical specification)
- https://infocenter.nordicsemi.com/topic/ps_nrf52840/power.html (nRF52840 PS: REG0 external current limits)
- https://infocenter.nordicsemi.com/topic/ps_nrf52840/gpio.html (nRF52840 PS: GPIO drive and pull resistors)
- https://infocenter.nordicsemi.com/topic/ps_nrf52840/saadc.html (nRF52840 PS: SAADC inputs)
- https://docs.nordicsemi.com/r/bundle/ps_nrf52832/page/pmu.html (nRF52832 PS: radio current table)
- https://docs.nordicsemi.com/r/bundle/ps_nrf5340/page/chapters/oscillators/doc/oscillators.html (nRF5340 PS: internal load capacitors)
- https://docs.nordicsemi.com/r/bundle/ps_nrf54l15/page/chapters/oscillators.html-concept_rmw_c5y_2q (nRF54L15 PS: oscillator registers)
- https://docs.zephyrproject.org/latest/build/dts/api/bindings/clock/nordic,nrf54l-hfxo.html
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/v4.0.0/doc/releases/migration-guide-4.0.rst (devicetree DC/DC configuration)
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/v3.5.0/doc/releases/migration-guide-3.5.rst (UICR properties)
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/v3.6.0/boards/arm/nrf52840dk_nrf52840/Kconfig (old DC/DC Kconfig options)
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/boards/nordic/nrf52840dk/nrf52840dk_nrf52840.dts
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/dts/arm/nordic/nrf52840_qiaa.dtsi
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/dts/arm/nordic/nrf52832.dtsi
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/dts/bindings/arm/nordic,nrf-uicr.yaml
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/soc/nordic/nrf52/soc.c
- https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/drivers/clock_control/Kconfig.nrf
- https://www.cdebyte.com/products/E73-2G4M08S1C
- https://www.cdebyte.com/products/E73-2G4M08S1C/1#Parameters (E73 parameters)
- https://www.cdebyte.com/products/E73-2G4M08S1C/4#Downloads (E73 manual and certificate files)
- https://www.lcsc.com/product-detail/C356849.html
- https://www.u-blox.com/en/product/nina-b3-series-open-cpu
- https://wiki.seeedstudio.com/XIAO_BLE/
- https://learn.adafruit.com/introducing-the-adafruit-nrf52840-feather/overview
- https://learn.adafruit.com/introducing-the-adafruit-nrf52840-feather/downloads (module: Raytac MDBT50Q)
- https://github.com/adafruit/Adafruit_nRF52_Bootloader
- https://docs.arduino.cc/hardware/nano-33-ble/
- https://docs.arduino.cc/resources/datasheets/ABX00030-datasheet.pdf (Nano 33 BLE: NINA-B306)
- https://github.com/ArmMbed (Arm: Mbed retired in July 2026)
- https://www.bluetooth.com/develop-with-bluetooth/qualification-listing/
