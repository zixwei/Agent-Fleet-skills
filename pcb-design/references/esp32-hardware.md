# ESP32-S3 hardware reference

Use this file when you design or review a board that carries an ESP32-S3 module (WROOM-1 or WROOM-1U) or the bare chip. Section 12 is the checklist to run before you call a schematic or a layout done.

Markers used below:

- **(varies)**: depends on an option, or the source contradicts itself; check the current datasheet.
- **(common practice)**: general engineering practice the Espressif documents do not state; treat it as practice, not specification.
- **(analysis)**: reasoning from the primary documents named in the same line.

## 1. Module variants and temperature grades

The variant decides which GPIOs exist, their voltage, and the ambient rating. Choose it before assigning pins.

Naming (common practice): the number after N is the flash size in MB, the number after R is the PSRAM size in MB, H marks the high-temperature part. WROOM-1U uses the same suffix scheme; check its ordering table for the variants that exist.

| Variant (WROOM-1) | PSRAM | GPIOs lost or changed | Ambient rating |
|---|---|---|---|
| N4, N8, N16 | none | GPIO26–32 only (internal flash, never broken out) | up to 85 °C |
| H4 | none | same as N-series | up to 105 °C |
| N4R2, N8R2, N16R2 | quad | same as N-series | not listed here; read the module datasheet |
| N4R8, N8R8, N16R8 | octal | GPIO35, GPIO36, GPIO37 not available | −40 to 65 °C; 85 °C with PSRAM ECC enabled, which costs 1/16 of the PSRAM capacity |
| N16R16VA | octal, VDD_SPI = 1.8 V | GPIO35, 36, 37 not available; GPIO47 and GPIO48 run at 1.8 V | −40 to 65 °C; 85 °C with PSRAM ECC (same 1/16 cost) |

| Module | Size | Antenna |
|---|---|---|
| WROOM-1 | 18 × 25.5 mm | PCB antenna at one end |
| WROOM-1U | 18 × 19.2 mm | first-generation coaxial connector (U.FL / I-PEX MHF I / AMC compatible), no antenna supplied |

The 6.3 mm length difference is the PCB antenna section of the WROOM-1.

Selection rules:

1. Choose a variant without PSRAM unless the firmware needs it (display frame buffers, camera, large network buffers) (common practice).
2. If the air inside the enclosure can exceed 65 °C (sun-exposed cabinet, next to a power supply or a heater), do not use an R8 or R16V variant unless the firmware enables PSRAM ECC. Use an N-series part (85 °C) or H4 (105 °C).
3. If the design needs GPIO47 or GPIO48 as 3.3 V I/O, do not use N16R16VA.
4. If the PCB antenna cannot sit at a board edge, or the board goes into a metal enclosure, use WROOM-1U with an external antenna (section 8).

Project examples: the template board uses WROOM-1-N8 with the antenna at the top edge; a controller inside a metal cabinet uses WROOM-1U-N8R2 with a u.FL-to-SMA lead to an antenna on the cabinet wall.

## 2. Power supply

### 2.1 Requirements

| Parameter | Value |
|---|---|
| VDD range | 3.0–3.6 V |
| Regulator output current | ≥500 mA (WROOM-1 datasheet: I_VDD ≥ 0.5 A) |
| Peak, Wi-Fi TX 802.11b 1 Mbps at 20.5 dBm | 355 mA |
| Peak, Wi-Fi TX 802.11g 54 Mbps | 297 mA |
| Peak, Wi-Fi TX 802.11n HT20 MCS7 | 286 mA |
| Peak, BLE TX at 20 dBm | 344 mA |
| Wi-Fi RX | about 95–97 mA |

Currents are WROOM-1 values at 3.3 V and 25 °C. On a bare chip, all supply rails must come up together.

TX bursts cause sudden current steps that can collapse a weak rail; the usual cause of a "Brownout detector was triggered" reset is a weak supply or too little bulk capacitance during TX.

### 2.2 LDO or buck (common practice)

Espressif does not prescribe either: the ESP32-S3 schematic checklist asks only for a 3.3 V supply that delivers at least 500 mA and names neither topology. General practice:

| Input | Use | Notes |
|---|---|---|
| 5 V (USB or a 5 V rail) | LDO rated ≥500–600 mA with low dropout | An AMS1117-class part (about 1 V dropout) works from a solid 5 V but is marginal from a Li-ion cell or a sagging USB rail |
| 12 V or 24 V | buck, or a buck to 5 V followed by an LDO | |
| Battery | buck, for efficiency | |

In every case, size the bulk capacitance for the 350 mA load steps.

LDO heat check (common practice): P = (V_in − 3.3 V) × I. From 5 V at the 355 mA TX peak that is about 0.6 W; check the average current against the package's thermal rating.

Both project boards make 5 V with a buck regulator and 3.3 V with a SOT-223 LDO.

### 2.3 Brown-out detector (ESP-IDF Kconfig)

| Setting | Threshold |
|---|---|
| Default (level 7) | 2.44 V |
| Other levels | 2.56, 2.67, 2.84, 2.98, 3.19, 3.30 V |

Espressif labels these thresholds as estimates. Fix brown-out resets in hardware (supply rating, bulk capacitance, trace width) before touching the level (common practice).

### 2.4 Decoupling

| Location | Capacitors | Notes |
|---|---|---|
| Main power entrance | ESD diode + ≥10 µF | |
| Module 3V3 pin (WROOM-1 peripheral schematic) | 22 µF + 0.1 µF | at the module |
| Bare chip VDD3P3_CPU | 0.1 µF | |
| Bare chip VDD3P3_RTC | 0.1 µF | |
| Bare chip VDD_SPI | 1 µF + 0.1 µF | avoid very large capacitors here |
| Bare chip VDD3P3 (analog/RF) | 10 µF, with 1 µF beside it | Espressif's S3 checklist: 10 µF "highly recommended", used together with 1 µF or other capacitors; LC filter inductor preferably rated ≥500 mA |

Placement (common practice): put the smallest capacitor nearest the pin with its own short via to ground, and put the bulk capacitor between the regulator output and the module.

### 2.5 Power routing

| Net | Minimum width |
|---|---|
| Main 3V3 trace | 25 mil (0.64 mm) |
| VDD3P3 (bare chip) | 20 mil (0.51 mm) |
| Other power traces | 10 mil (0.25 mm) |

Use at least 2 vias wherever a power trace changes layer.

## 3. EN (CHIP_PU) reset circuit

| Item | Rule |
|---|---|
| Pull-up | 10 kΩ from EN to 3V3 |
| Capacitor | 1 µF from EN to GND |
| Floating | never leave EN floating |
| tSTBL | ≥50 µs: EN may rise only after the rails have been stable this long |
| tRST | ≥50 µs: a reset pulse must hold EN low at least this long |
| V_IL (reset) | ≤0.25 × VDD |
| Auto-reset (esptool) | 1–10 µF on EN is needed for reliable auto-reset |
| Slow or unstable supply (battery, solar) | use a supervisor with a threshold around 3.0 V instead of the RC |

The 10 kΩ / 1 µF RC gives a 10 ms time constant. 1 µF satisfies both the Espressif checklist and the esptool range, so use 1 µF unless there is a reason not to.

Fit a RESET button from EN to GND, or at least test pads (section 6.3 explains why).

## 4. Strapping pins and boot modes

The chip samples the strapping pins when EN rises and holds the values for **3 ms** (tH). Nothing on a strapping pin may override its required level during that window.

| Pin | Default (internal) | Required level at reset | What it selects | Design rule |
|---|---|---|---|---|
| GPIO0 | weak pull-up (~45 kΩ), reads 1 | 1 for normal boot; 0 (with GPIO46 = 0) for download | Boot mode: 1 = SPI boot, 0 = joint USB/UART download | Add a strong external pull-up (~10 kΩ) and a BOOT button to GND. No large capacitor on this pin: it can hold the pin low and force download mode. |
| GPIO46 | weak pull-down, reads 0 | 0 (must be 0 for download) | Boot mode; ROM log printing (together with an eFuse) | Do not pull it high. |
| GPIO45 | weak pull-down, reads 0 | 0 on 3.3 V flash modules | VDD_SPI voltage: 0 = 3.3 V, 1 = 1.8 V. Ignored if EFUSE_VDD_SPI_FORCE is set | Must not be high at power-up on 3.3 V flash modules. On PSRAM modules VDD_SPI is fixed by eFuse. |
| GPIO3 | floating, no internal pull | none by default; deterministic if used | JTAG source (USB-JTAG or pad JTAG), only when eFuses STRAP_JTAG_SEL / DIS_* are set | Leave it free by default. If you use it as a GPIO, make its level at boot deterministic. |

| GPIO0 | GPIO46 | Boot mode |
|---|---|---|
| 1 | 0 (default) | SPI boot, runs the firmware |
| 0 | 0 | Joint USB/UART download (ROM loader) |

Manual entry into download mode: hold BOOT (GPIO0 low), press and release RESET (EN), then release BOOT.

Never put a capacitor, RC filter or slow sensor output on GPIO0, or a pull-up, level shifter, LED to 3V3 or peripheral output that drives GPIO45 or GPIO46 high during reset. If a strapping pin must carry a signal, use it for an input whose idle level matches the boot level, or an output the firmware drives after boot (common practice).

## 5. GPIO restrictions

### 5.1 Pin map summary

| GPIO | Status | Rule |
|---|---|---|
| GPIO22–25 | do not exist on the S3 | |
| GPIO26–32 | SPI flash and PSRAM | never use; not broken out on WROOM |
| GPIO33–37 | octal PSRAM (SPIIO4–7, DQS) on R8 and R16V modules | GPIO35, 36, 37 not available on those modules |
| GPIO47, GPIO48 | 1.8 V on N16R16VA | not for 3.3 V logic on that variant |
| GPIO19, GPIO20 | USB D−, D+ | reserve for native USB |
| GPIO43, GPIO44 | UART0 TX, RX | reserve for the serial fallback; 499 Ω series resistor on U0TXD |
| GPIO39–42 | JTAG: MTCK = 39, MTDO = 40, MTDI = 41, MTMS = 42 | free for I/O if you debug through USB-Serial-JTAG |
| GPIO0, 3, 45, 46 | strapping pins | section 4 |
| GPIO1–10 | ADC1 | use for analog inputs |
| GPIO11–20 | ADC2 | digital, or analog only when Wi-Fi is off |
| GPIO0–21 | RTC GPIOs | the only pins you can control in deep sleep |

The S3 has no input-only pins. Every unused pin that could float needs a pull-up or pull-down, internal or external.

### 5.2 Power-up glitches

| Pins | Behaviour at power-up |
|---|---|
| GPIO1–14, GPIO17 | go low for about 60 µs |
| GPIO18 | high-level or pull-down glitch |
| GPIO19 | two high pulses of about 60 µs within 3.2 ms |
| GPIO20 | two high pulses of about 60 µs within 2 ms |

Do not drive relays, SSRs or MOSFET gates from these pins without filtering or a default-off design. What that means in practice:

- A low glitch turns on any active-low load: an optocoupler LED from 3V3 sunk by the GPIO, a P-MOSFET gate pulled up, an inverting driver.
- A high glitch on GPIO18–20 turns on any active-high load.
- Default-off design: drive an N-MOSFET or NPN from a pin that only glitches low, with a pull-down on the gate or base. The template board drives an AO3400A (RDS(on) specified at VGS = 2.5 V) from IO5 through 1 kΩ with a 100 kΩ gate-to-GND resistor that keeps it off while the ESP32 boots.
- Filtering: an RC on the drive line with a time constant well above 60 µs, when the load can tolerate the slower edge (common practice).

### 5.3 ADC

| Item | Rule |
|---|---|
| ADC1 | GPIO1–10. Use it for anything that matters. |
| ADC2 | GPIO11–20. Shared with Wi-Fi: `adc_oneshot_read()` arbitrates and can return `ESP_ERR_TIMEOUT`. |
| Filter | 0.1 µF from each ADC pin to GND |
| Calibrated error | ±5 mV at 0 dB attenuation; ±50 mV at 12 dB (0–2900 mV range) |

Scale external voltages with a divider so the maximum input stays inside the range of the attenuation you will use (common practice).

### 5.4 WROOM-1 / WROOM-1U pin numbers

Taken from the template netlist (the same for WROOM-1 and WROOM-1U). Check against the datasheet pin table before release.

- 1 GND, 2 3V3, 3 EN, 4–7 IO4–IO7, 8–11 IO15–IO18, 12 IO8, 13 IO19 (USB D−), 14 IO20 (USB D+)
- 15 IO3 (strap), 16 IO46 (strap), 17 IO9, 18–22 IO10–IO14, 23 IO21, 24 IO47, 25 IO48, 26 IO45 (strap), 27 IO0 (strap)
- 28–31 IO35–IO38, 32–35 IO39–IO42 (JTAG), 36 RXD0 (GPIO44), 37 TXD0 (GPIO43), 38 IO2, 39 IO1, 40 GND, 41 GND (thermal pad)

## 6. Native USB and USB-C sink wiring

GPIO19 = D−, GPIO20 = D+. The native USB peripherals run at full speed only (12 Mbit/s); there is no high-speed USB (common practice).

### 6.1 Data lines

| Item | Rule |
|---|---|
| Series resistors | reserve 22–33 Ω on each line, close to the chip |
| Capacitors to GND | optional: place footprints, mark them DNP |
| Impedance | 90 Ω ±10 % differential |
| Routing | length-matched, over a continuous reference plane, surrounded by ground |
| Layer change | add a pair of ground vias next to the signal vias |
| ESD | low-capacitance USB TVS array at the connector, for example USBLC6-2SC6: 2.5 pF typical I/O to GND, IEC 61000-4-2 level 4, placed as close as possible to the connector (ST datasheet). Espressif's checklist and layout guide do not mention USB ESD (common practice) |

On a 2-layer 1.6 mm board a true 90 Ω pair is wide; at full speed, a short pair over unbroken ground is accepted (common practice). On 4 layers, a thin-prepreg JLC stackup makes 90 Ω pairs practical (see `jlcpcb-dfm-assembly.md`).

### 6.2 USB-C receptacle as a device (sink)

| Pin(s) | Connection |
|---|---|
| CC1 (A5) | 5.1 kΩ to GND, its own resistor |
| CC2 (B5) | 5.1 kΩ to GND, its own resistor |
| D+ (A6, B6) | tie both together, then through the series resistor to GPIO20 |
| D− (A7, B7) | tie both together, then through the series resistor to GPIO19 |
| VBUS (A4, A9, B4, B9) | to the board's 5 V through a Schottky or an ideal-diode OR (common practice) |
| SBU1, SBU2 (A8, B8) | not connected |
| GND, shield | GND (the template ties the shield to GND) |

Rules:

- Rd is 5.1 kΩ per CC pin. Use two separate resistors: a sink presents its own Rd on both CC pins (TI TUSB320 datasheet 7.3.1.2, 5.1 kΩ nominal, 4.6–5.6 kΩ), and a source must not turn on VBUS until it has detected an attached sink (TUSB320 8.2.1.2, citing the Type-C standard). A single resistor shared by both CC pins is a common reason a USB-C charger supplies no 5 V (common practice).
- Never back-feed VBUS from your own 5 V rail; OR the sources with diodes (common practice).
- A self-powered device (one with its own supply besides USB) must monitor VBUS. Espressif's ESP-USB guide treats VBUS as valid above 4.75 V and invalid below 4.35 V, and offers a comparator with those thresholds or a resistor divider that gives 0.75 × VDD at 4.4 V VBUS, into a GPIO named in `vbus_monitor_io` with `self_powered = true`. The pin must read low within 3 ms of unplugging. VBUS wired straight to a GPIO cannot tell valid from invalid VBUS, because it reads high on either side of the thresholds (Espressif), and it puts 5 V on a 3.3 V pin. A purely bus-powered board needs none of this.
- Example: the template board chains USB-C (16-pin HRO TYPE-C-31-M-12) → USBLC6-2SC6 on D+, D− and VBUS → 5.1 kΩ on each CC → B5819W from VBUS to +5 V → AP2112K-3.3 (0.4 V maximum dropout at 600 mA, stable with ceramic capacitors) → module.

### 6.3 USB-Serial-JTAG behaviour

- It enters download mode by itself for flashing, so no DTR/RTS circuit is needed.
- The port disappears if the firmware reconfigures GPIO19/20, crashes early, or sleeps. Deep sleep drops enumeration.
- Recovery means holding GPIO0 low and resetting. **Always fit BOOT and EN buttons, or at least pads for them.**

## 7. UART fallback and auto-program

Add a UART path when the board must be recoverable without native USB, or GPIO19/20 do something else.

| Item | Rule |
|---|---|
| UART0 pins | TX = GPIO43, RX = GPIO44 |
| Series resistor | 499 Ω on U0TXD |
| Auto-program | external USB-UART: RTS drives EN and DTR drives GPIO0 through the two-NPN cross-coupled circuit of the DevKitC. It blocks a reset when both lines are asserted together. |
| EN capacitor | 1–10 µF on EN is required for reliable auto-reset |
| Linux | may assert RTS when the port opens; `stty -hupcl` works around it |
| Terminals | disable RTS/CTS flow control |

Minimum without an on-board USB-UART: bring TX, RX, GND, EN and GPIO0 out to a header or test pads, and flash with an external adapter (common practice).

## 8. Antenna and module placement

### 8.1 WROOM-1 (PCB antenna)

| Item | Rule |
|---|---|
| Position | antenna outside the base board, feed point at the board edge |
| Best | antenna overhangs the board edge |
| Acceptable | antenna end flush with the board edge |
| Module inboard | cut the board away under the antenna and on both sides of it |
| Not recommended | module in the middle of the board with a hollowed-out clearance |
| Keep-out | Espressif gives it only as a figure, with no mm values: the ESP32-S3 PCB layout guide shows the keep-out zone for the module antenna, and the WROOM-1 datasheet Figure 3-1 labels a keep-out zone without dimensions. Treat the whole antenna end of the module as copper-free on **every** layer: no traces, no pours, no parts. |
| Enclosure | keep ≥15 mm clearance in all directions from the antenna to metal or housing walls |

Espressif states the 15 mm for board antennas in housings; a secondary source applies it to modules. In KiCad (common practice): draw a rule area (keep-out zone) over the antenna section on all copper layers with tracks, vias, pours and footprints disallowed, and mark the module as allowed to reach the board edge. The template marks U1 as allowed to overhang the top edge and notes the keep-out on every layer.

### 8.2 WROOM-1U (external antenna)

- No antenna keep-out is needed on the base board.
- The connector is first-generation U.FL / I-PEX MHF I / AMC compatible. The module ships without an antenna: put the antenna and the lead on the BOM or the loose-parts list.
- Certification used a monopole of ≤2.33 dBi. A higher-gain antenna may void the certification.

### 8.3 Ground pad

- Connect the module's ground pad (EPAD) to the ground pour.
- A chip-down design needs ≥9 GND vias in the chip's ground pad.
- The KiCad `RF_Module` footprints for WROOM-1 and WROOM-1U have 0.2 mm drills in the ground pad. Both project boards patch them to a 0.3 mm drill with 0.6 mm pads so they match JLCPCB's free via size (0.2–0.25 mm holes with <0.45 mm diameter cost extra; see `jlcpcb-dfm-assembly.md`).

## 9. Moisture sensitivity and reflow

| Item | Value |
|---|---|
| Moisture sensitivity | MSL 3, floor life 168 h after the bag is opened |
| Reflow count | solder the module in a single reflow |
| Peak temperature | 235–250 °C |
| Time above 217 °C | 60–90 s |
| Double-sided boards | place the module on the side that is reflowed last (common practice, following from the datasheet's single-reflow rule; the datasheet does not mention double-sided boards) |

Assembly-house notes:

- JLCPCB Economic PCBA is single-sided only, so the single-reflow rule is met automatically.
- JLCPCB lists Standard PCBA reflow at 240 ±5 °C, which sits inside the module window.
- Sources disagree: JLCPCB lists Economic PCBA reflow at 255 ±5 °C (fixed), above the module's 250 °C maximum peak. The figure is probably an oven set-point rather than the board temperature (varies). Default: accept Economic for prototypes; for production runs of a module board, ask JLCPCB to confirm the peak board temperature or order Standard PCBA (common practice).
- JLCPCB charges X-ray inspection for BGA, QFN and other leadless packages whose joints are hidden after assembly: $1.64 per piece for 1–10 pieces (price page updated 9 September 2026, recheck before quoting). The page does not say whether a module whose only hidden joint is its ground pad counts, so check the quote (analysis).
- Parts out of the bag past the floor life need baking (common practice).

## 10. GPIO assignment procedure

Run these steps in order and record the result in a pin table (signal, GPIO, module pin, direction, boot level, notes). Keep it identical to the firmware's pin definitions.

1. **Fix the variant** (section 1). Strike GPIO26–32. For R8 and R16V strike GPIO35, 36, 37. For N16R16VA mark GPIO47 and 48 as 1.8 V.
2. **Reserve fixed functions:** GPIO19/20 for USB, GPIO43/44 for UART0, GPIO0 for BOOT. Leave GPIO45 and GPIO46 unconnected, or connect only inputs that idle low. Leave GPIO3 free unless you can define its boot level.
3. **Decide on JTAG.** If you will debug through USB-Serial-JTAG, GPIO39–42 become ordinary I/O. If you need pad JTAG, reserve them.
4. **Analog inputs** go on ADC1 (GPIO1–10), each with 0.1 µF to GND. Put nothing analog on ADC2 if Wi-Fi is used.
5. **Deep-sleep signals** (wake sources, outputs that must hold a level in sleep) go on RTC GPIOs, GPIO0–21.
6. **Load outputs** (relays, SSRs, MOSFET gates, buzzers, optocoupler LEDs): check the glitch table (section 5.2) against the load's active level. Active-high N-MOSFET or NPN drives with a gate or base pull-down tolerate the low glitch on GPIO1–14 and GPIO17. Active-low drives must avoid those pins or be filtered. Keep loads off GPIO18–20 unless filtered. Never put a load on a strapping pin.
7. **Buses and other digital I/O** (I2C, SPI, UART1/2, buttons, LEDs) go on the remaining pins, chosen for short routing; the GPIO matrix lets most peripherals use any free GPIO (common practice). The template puts I2C on IO8/IO9 and a status LED on IO2.
8. **Pull every input** that can float: external pull-ups on I2C, pull-ups or pull-downs on buttons and field inputs, internal pulls for unused pins.
9. **Re-check** the final table against sections 4 and 5: no load on a glitch pin without a default-off design, nothing pulling GPIO45 or GPIO46 high, nothing capacitive on GPIO0, and no ADC2 input that needs Wi-Fi at the same time.

## 11. ESP32-C3 and ESP32-C6 differences

| Item | ESP32-S3 | ESP32-C3 | ESP32-C6 |
|---|---|---|---|
| Strapping pins | GPIO0, GPIO3, GPIO45, GPIO46 | GPIO2, GPIO8, GPIO9 | MTMS, MTDI, GPIO8, GPIO9, GPIO15 |
| SPI boot | GPIO0 = 1 | GPIO9 = 1 | GPIO9 = 1 |
| Download mode | GPIO0 = 0 and GPIO46 = 0 | GPIO9 = 0 and GPIO8 = 1 | GPIO9 = 0 and GPIO8 = 1; GPIO9 = 0 with GPIO8 = 0 is invalid |
| BOOT button on | GPIO0 | GPIO9 | GPIO9 |
| Other strap rules | GPIO45 and GPIO46 low at reset | pull GPIO2 up (it glitches); pull GPIO9 up, no large capacitor; GPIO8 must be high for download, so pull it up | GPIO15 selects USB-Serial-JTAG or pad JTAG only when EFUSE_JTAG_SEL_ENABLE is set and neither JTAG is disabled by eFuse; it has no internal pull, so give it a defined level if used. MTMS and MTDI select the SDIO slave input-sampling and output-driving edges. GPIO8 also gates UART0 ROM messages with EFUSE_UART_PRINT_CONTROL (ESP32-C6 datasheet v1.5, sections 3.2–3.4) |
| USB D− / D+ | GPIO19 / GPIO20 | GPIO18 / GPIO19 | GPIO12 / GPIO13, external D+ pull-up recommended |
| Flash pins | GPIO26–32 | GPIO12–17 on parts with in-package flash | read the datasheet |
| ADC | ADC1 for anything that matters; ADC2 shared with Wi-Fi | ADC2 is not calibrated and is inoperable on some revisions: use ADC1 | read the datasheet |

All three need a ≥500 mA supply and the 10 kΩ / 1 µF EN circuit. When you port a design between these chips, redo the whole GPIO assignment (section 10). Strapping pins, USB pins and flash pins all move.

## 12. ESP32 schematic and layout checklist

### Schematic

- [ ] Module variant chosen; flash, PSRAM and temperature rating match the product (section 1).
- [ ] 3.3 V regulator rated ≥500 mA; LDO dropout checked against the lowest input voltage; heat checked.
- [ ] ESD diode + ≥10 µF at the power entrance; 22 µF + 0.1 µF at the module 3V3 pin.
- [ ] Bare chip only: 0.1 µF on VDD3P3_CPU and VDD3P3_RTC, 1 µF + 0.1 µF on VDD_SPI, 10 µF (with 1 µF) on VDD3P3, LC inductor rated 500 mA or more.
- [ ] EN: 10 kΩ pull-up, 1 µF to GND, RESET button or pads; supervisor if the supply ramps slowly.
- [ ] GPIO0: ~10 kΩ pull-up, BOOT button to GND, no capacitor. GPIO45/46: nothing pulls them high at reset. GPIO3: free or its boot level defined.
- [ ] No use of GPIO26–32; GPIO35–37 unused on octal-PSRAM variants; GPIO47/48 not used as 3.3 V I/O on N16R16VA.
- [ ] Analog inputs on ADC1 only, each with 0.1 µF to GND.
- [ ] Every load output checked against the power-up glitch table; default-off pull-downs on gates and bases.
- [ ] Deep-sleep wake inputs and held outputs on GPIO0–21; floating inputs pulled.
- [ ] USB: 22–33 Ω series footprints on D+ and D−, optional capacitor footprints DNP, USB ESD array at the connector.
- [ ] USB-C: separate 5.1 kΩ on CC1 and CC2; both D+ pins and both D− pins tied; VBUS through a diode OR, never back-fed.
- [ ] UART0 TX/RX reachable (header or pads) with 499 Ω on TX; auto-program circuit and 1–10 µF on EN if an on-board USB-UART is used.
- [ ] Test points for 3V3, GND, EN, GPIO0, TX, RX and USB D± (common practice; Espressif's checklist does not cover test points).
- [ ] WROOM-1U: antenna (≤2.33 dBi for the certification) and lead on the BOM or loose-parts list.
- [ ] Pin table matches the firmware pin definitions.

### Layout

- [ ] PCB antenna at the board edge (overhang best, flush acceptable) or the board cut away under and beside it.
- [ ] Antenna keep-out on every copper layer: no tracks, vias, pours or parts; rule area drawn in KiCad.
- [ ] ≥15 mm from the antenna to metal or housing walls in the enclosure design.
- [ ] Module ground pad tied to the ground pour; thermal-pad vias at JLCPCB's free size (0.3 mm drill) or the extra cost accepted.
- [ ] 3V3 trunk ≥25 mil (0.64 mm), other power ≥10 mil (0.25 mm), ≥2 vias per power layer change.
- [ ] Decoupling capacitors next to the 3V3 pin with short ground vias.
- [ ] USB pair: 90 Ω differential where the stackup allows, length-matched, short, continuous ground under it, ground vias at any layer change, series resistors near the module, ESD array at the connector.
- [ ] BOOT and RESET buttons or pads reachable with the board in its enclosure.
- [ ] Double-sided build: module on the last-reflowed side; MSL 3 handling and the 235–250 °C peak noted for the assembler.

## Sources

- Espressif ESP32-S3 schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html
- Espressif ESP32-S3 PCB layout design: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html
- Espressif ESP32 PCB layout design (module placement): https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/pcb-layout-design.html
- ESP32-S3-WROOM-1/1U datasheet: https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
- ESP32-S3 chip datasheet: https://documentation.espressif.com/esp32-s3_datasheet_en.pdf
- ESP32-WROOM-32E datasheet (keep-out wording): https://documentation.espressif.com/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.html
- ESP-IDF ESP32-S3 GPIO reference: https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html
- ESP-IDF ESP32-S3 ADC oneshot: https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/adc/adc_oneshot.html
- ESP-IDF ESP32-S3 USB-Serial-JTAG console: https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/usb-serial-jtag-console.html
- esptool boot mode selection: https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html
- ESP-IDF ESP32-S3 brown-out Kconfig: https://raw.githubusercontent.com/espressif/esp-idf/master/components/esp_hw_support/power_supply/port/esp32s3/Kconfig.power
- Espressif ESP32-C3 schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html
- Espressif ESP32-C6 schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c6/schematic-checklist.html
- ESP32-C6 chip datasheet v1.5 (boot configurations, sections 3.1–3.4): https://documentation.espressif.com/esp32-c6_datasheet_en.pdf
- Espressif ESP-USB, ESP32-S3 USB device (self-powered device, VBUS monitoring): https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_device.html
- ST USBLC6-2 datasheet, Rev 7 (December 2021): https://www.st.com/resource/en/datasheet/usblc6-2.pdf
- TI TUSB320 datasheet, SLLSEN9F (March 2022), Rd on both CC pins and VBUS enable: https://www.ti.com/lit/ds/symlink/tusb320.pdf
- Infineon, termination resistors for the USB Type-C connector: https://community.infineon.com/t5/Knowledge-Base-Articles/Termination-Resistors-Required-for-the-USB-Type-C-Connector/ta-p/253544
- NextPCB ESP32 antenna guide (secondary): https://www.nextpcb.com/blog/esp32-antenna-design-guide
- JLCPCB PCBA capabilities (reflow, single-sided Economic): https://jlcpcb.com/capabilities/pcb-assembly-capabilities
- JLCPCB PCBA price (X-ray fee and the parts it applies to; updated 9 September 2026, read October 2026): https://jlcpcb.com/help/article/pcb-assembly-price
