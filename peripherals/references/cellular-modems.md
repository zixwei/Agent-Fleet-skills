# Cellular modem hardware (worldwide LTE Cat 1 and LTE-M / NB-IoT)

Use this file when a board needs a cellular modem soldered on: which module covers which region, how to power it, how to drive its control pins and 1.8 V UART from a 3.3 V MCU, the SIM, USB and antenna circuits, and the layout rules. Module overview, AT firmware and data plans: `peripherals/references/communication-modules.md` section 8 and `iot-systems/references/lpwan-and-cellular.md`. The generator has no modem block yet (`kicad-generator/references/circuit-blocks.md` section 25): everything below is sourced except the module land pattern.

## 1. Which module for which network

| Need | Module (Quectel) | Coverage (Quectel specification) | Package |
|---|---|---|---|
| LTE Cat 1, EMEA, Brazil, Australia, New Zealand | EG915U-EU | LTE FDD B1/3/5/7/8/20/28, GSM 850/900/1800/1900 | LGA-126, 23.6 × 19.9 × 2.4 mm |
| LTE Cat 1, Latin America | EG915U-LA | LTE FDD B2/3/4/5/7/8/28/66, GSM quad band | same |
| LTE Cat 1, China, India | EG915U-CN | LTE FDD B1/3/5/8, TDD B34/38/39/40/41, GSM 900/1800 | same |
| LTE Cat 1 bis, North America, Japan | EG915Q-NA / -AF / -JP | NA B2/4/5/12/13/66 (AF adds B14/71), JP B1/3/8/18/19/26/28 | same outline; pin compatibility with EG915U not stated by Quectel |
| LTE-M / NB-IoT, global, low power | BG95-M3 | Cat M1 B1/2/3/4/5/8/12/13/18/19/20/25/26/27/28/66/85, NB2 adds B71, EGPRS quad band, GNSS | LGA-102, 23.6 × 19.9 × 2.2 mm |

- EG915U: 10 / 5 Mbit/s, GSM fallback, no GNSS, one main antenna. Choose it for data volume, streaming logs and places where LTE-M is not offered.
- BG95-M3: PSM and eDRX for battery devices, GNSS that time-shares with the modem, 21 dBm. Choose it for meters, trackers and anything on a battery. Check that the operator runs LTE-M or NB-IoT where the device goes, and roaming rules for NB-IoT.
- One board for both: comparing Quectel's two pin tables, every pin a modem block needs (VBAT, PWRKEY, RESET_N, STATUS, NET_STATUS, VDD_EXT, main UART, USIM, USB, ANT_MAIN, USB_BOOT, GND) has the same number on EG915U and BG95, and EG915U adds pins 103–126. Quectel calls the modules "compatible" but never "pin-to-pin", and the BG95 pad set has not been checked against the EG915U drawing.
- Nordic nRF9151 (LTE-M / NB-IoT with an application Cortex-M33 and GNSS, 12.1 × 11.1 mm) is the best documented alternative: Nordic publishes its hardware guidelines openly. LCSC had no stock when checked.
- Avoid for new designs: 2G-only modules, u-blox cellular (u-blox announced its exit from cellular in January 2025), Quectel BG96 (NB1 only).

## 2. Power

| Item | EG915U | BG95-M3 |
|---|---|---|
| VBAT range | 3.3–4.3 V, 3.8 V nominal; never below 3.3 V, even during a burst | not read (the BG95 electrical chapter was out of reach): check it before choosing the regulator voltage |
| Supply capacity | ≥ 3.0 A when GSM can be used, ≥ 2.0 A LTE only | > 2.7 A with EGPRS, ≥ 1.0 A for M1 / NB2 only |
| Decoupling at each VBAT pair | about 100 µF (ESR ≤ 0.7 Ω) + 100 nF + 33 pF + 10 pF | VBAT_BB: 100 µF + 220 nF + 47 nF + 150 pF + 100 pF + 68 pF + 33 pF + 10 pF; VBAT_RF as EG915U |
| VBAT_BB filter | none | ferrite ≥ 600 mA, ≥ 800 Ω at 700–960 MHz (TDK MPZ1005A331E class) |
| Trace width | VBAT_BB ≥ 2 mm, VBAT_RF ≥ 2.5 mm | VBAT_BB ≥ 0.6 mm, VBAT_RF ≥ 2.7 mm |
| TVS | 4.7 V standoff near the pins (Quectel names no part) | same advice |

- Feed VBAT_BB (pins 32 / 33) and VBAT_RF (52 / 53) as a star from one regulator; put the smallest capacitor closest to each pin.
- Regulator: Quectel uses an LDO from 5 V (MIC29302, about 3.88 V) on the EG915U reference and a 2.4–5.5 V buck on the BG95 reference; above 7 V input it suggests a DC-DC to 5 V first. From a 12–24 V rail, the plugin's LMR51430 buck set to 3.93 V (100 k / 18 k, computed) works: 3 A continuous, 3.81–4.06 V with 1 % resistors and TI's 0.591–0.609 V feedback range (computed). For GSM-capable boards pick its inductor with saturation current at or above the 4.76 A typical switch limit.
- A Li-ion cell straight on VBAT also works (3.3–4.2 V) if its protection and wiring keep the burst drop above 3.3 V.

## 3. Control pins and the UART

| Pin | Name | Circuit |
|---|---|---|
| 15 | PWRKEY | open-drain N-FET to GND (BSS138 with a 100 k gate pull-down), never a push-pull GPIO; ≤ 10 nF on the pin |
| 17 | RESET_N | the same; EG915U only when PWRKEY shutdown fails |
| 20 / 21 | STATUS / NET_STATUS | 1.8 V outputs: an NPN inverter (Quectel uses ROHM DTC043Z) or a level-shifter channel |
| 29 | VDD_EXT | 1.8 V, 50 mA: VCCA of the level shifter and the USB_BOOT pull-up, 2.2 µF |
| 34 / 35 / 36 / 37 | MAIN_RXD / TXD / CTS / RTS | 1.8 V: TXS0108E (VCCA = VDD_EXT, VCCB = 3.3 V); RTS / CTS keep their names (not crossed) |
| 75 | USB_BOOT | 4.7 k to VDD_EXT through an open solder jumper: emergency download mode |

- Timing: EG915U turns on with PWRKEY low ≥ 2 s and off with ≥ 3 s; RESET_N low ≥ 100 ms. BG95 turns on with 500–1000 ms, off with 650–1500 ms, resets with 2–3.8 s, and its RESET_N is joined to PWRKEY inside. Keep VBAT stable for 30 ms before pressing PWRKEY. Put the pulse lengths in firmware per module and poll STATUS or AT before using the UART.
- Never tie BG95's PWRKEY low permanently (EG915U allows auto power-on with < 1 kΩ to GND; one shared board must use the FET).
- Level shifter: hold its OE low until VDD_EXT is up: OE to VDD_EXT through 10 k makes the shifter follow the module (OE threshold is 0.65 × VCCA, so a 3.3 V GPIO must not drive it directly when VCCA is 1.8 V). With the module off, VDD_EXT is 0 V and the shifter outputs are undefined, so read STATUS through the inverter if the MCU must see "off".
- EG915U pins 30 and 39 sit at about 3 V for 2 s at power-up: leave them open on EG915U; on BG95 they are MAIN_DTR / MAIN_RI.
- Main UART 115,200 bit/s default (up to 921,600), hardware flow control recommended. Debug UART pins 22 / 23: test points only.

## 4. SIM, USB and antenna

- SIM (pins 42–47): 0 Ω series places in DATA, CLK and RST, 33 pF from each to GND at the holder, 15 k pull-up on DATA, 100 nF on USIM_VDD (never more than 1 µF), a TVS array under 15 pF at the holder (TI TPD4E001 has 1.5 pF typical), USIM_GND (pin 47) as the holder ground, trace under 200 mm. EG915U supplies 1.8 V or 3.0 V cards; BG95 supplies 1.8 V only, so use class C SIM cards (all current ones) on BG95 boards. Leave USIM_DET open with a holder that has no switch.
- USB (pins 8–10): device-only USB 2.0 for firmware updates and logs. 90 Ω differential, ESD ≤ 2 pF at the connector (USBLC6's 3 pF is too much), 0 Ω places next to the module so test pads can be cut off, USB_VBUS from the connector (detection only). At minimum bring USB_VBUS, D+, D−, GND, USB_BOOT and VDD_EXT to test pads.
- Antenna (pin 60): 50 Ω grounded coplanar line, as short as possible, π network reserved (0 Ω series, both shunts not fitted), U.FL. Antenna-port ESD only with ≤ 0.05 pF. BG95 GNSS: pin 49 (RESERVED on EG915U, leave it open there) to a second U.FL, passive or active antenna.

## 5. Layout and assembly

- Solid ground under the module and the RF line, ground vias along the line, the module and its VBAT capacitors on one side.
- Keep the buck's switch node and inductor, the SIM lines and USB away from the antenna line.
- Test points: VBAT_RF, PWRKEY, RESET_N, USB_VBUS, D+ / D−, USB_BOOT, DBG_RXD / TXD, VDD_EXT.
- LGA modules need stencil and X-ray inspection: JLCPCB assembles Quectel LGA parts in Standard PCBA only.
- Land pattern: not in the KiCad library (KiCad's Quectel footprints are BC66, BC95, BG96 and M95; BC95 has the same outline but 94 pads, not the EG915U / BG95 pad set). Quectel publishes it as "Footprint & Part" for logged-in users. Draw it in `kicad-generator/generator/custom_fp.py` from that drawing; never from guessed pad positions.

## Sources (read 2026-10-11)

- https://www.quectel.com/product/lte-cat-1-bis-eg915u-series/ and https://developer.quectel.com/en/modules-cat/eg915u-series
- https://developer.quectel.com/en/wp-content/uploads/sites/2/2024/11/Quectel_EG915U_Series_QuecOpen_Hardware_Design_V1.0.pdf
- https://developer.quectel.com/wp-content/uploads/2024/09/Quectel_EG915U_Series_QuecOpen_Reference_Design_V1.0.pdf
- https://developer.quectel.com/en/wp-content/uploads/sites/2/2024/11/Quectel_EG915U_Series_LTE_Standard_Module_Specification_V1.3.pdf
- https://developer.quectel.com/en/wp-content/uploads/sites/2/2024/11/Quectel_EG915U_Series_LTE_Standard_Module_Introduction_V1.1.pdf
- https://quectel.com/content/uploads/2024/03/Quectel_EG915Q_Series_LTE_Standard_Specification_V1.6.pdf
- https://developer.quectel.com/en/modules-cat/bg95-series
- https://developer.quectel.com/en/wp-content/uploads/sites/2/2024/11/Quectel_BG95_Series_QuecOpen_Hardware_Design_V1.3.pdf
- https://developer.quectel.com/en/wp-content/uploads/sites/2/2024/11/Quectel_BG95_Series_Reference_Design_V1.3.pdf
- https://www.ti.com/lit/ds/symlink/txs0108e.pdf (SCES642L) and https://www.ti.com/lit/ds/symlink/lmr51430.pdf (SLUSEF4A)
- https://www.u-blox.com/en/u-blox-announces-strategic-decision (cellular phase-out, 13 January 2025)
- https://www.nordicsemi.com/products/nrf9151 and https://docs.nordicsemi.com/r/bundle/nwp_056/page/wp/nwp_054/schematic_design.html
- https://jlcpcb.com/partdetail/Quectel-EG915UEU/C5248292, https://jlcpcb.com/partdetail/Quectel-BG95M3/C7558099, https://www.lcsc.com/product-detail/C7471302.html (EG915U-EU), C465736 (TPD4E001), C17206 (TXS0108E), C88373 (U.FL)
