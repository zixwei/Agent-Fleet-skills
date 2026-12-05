# STM32 hardware and toolchain reference

Use this file to choose an STM32 family, draw the minimum circuit around it (power, reset, boot, clocks, USB, debug), plan pins in STM32CubeMX, and set up programming and a toolchain. Vendor comparison: `microcontrollers/references/mcu-selection.md`. GD32, CH32 and other STM32-like parts: `microcontrollers/references/samd-ch32-and-others.md`. Decoupling and crystal layout: `pcb-design/references/stackups-and-routing.md`. Probes, OpenOCD and GDB: `embedded-firmware/references/flashing-and-debugging.md`. Zephyr: `embedded-firmware/references/rtos-and-zephyr.md`.

Values come from ST's hardware application notes (AN2586 F1, AN4488 F4, AN5096 G0, AN5093 G4, AN4938 H74x/75x) and AN4879 (USB). The note for your exact family wins over this summary.

## Quick rules

- Choose the family by need, then the smallest part leaving 20–30 % spare flash and pins (common practice). New mainstream designs: C0 (lowest cost), G0 (simple), G4 (motor, analog, 170 MHz). F1 only for old designs.
- One 100 nF ceramic per VDD pin plus one 4.7 µF (10 µF typical) bulk. VDDA and a separate VREF+: 100 nF + 1 µF each.
- F4/F7/H7 VCAP pins: F4 2 × 2.2 µF (ESR < 2 Ω), or 1 × 4.7 µF (ESR < 1 Ω) with only VCAP1; H74x/75x 2.2 µF per pin (ESR < 100 mΩ). Never leave VCAP open.
- Tie VBAT to VDD with 100 nF when there is no backup battery.
- NRST: 100 nF to GND, wired to the debug header. Pull it low only with open-drain outputs; the chip drives it too.
- F1/F4: 10 kΩ pull-downs on BOOT0 and BOOT1 (PB2), plus a jumper or button from BOOT0 to 3.3 V for the bootloader.
- G0/C0/G4: option bits (nBOOT_SEL or nSWBOOT0, nBOOT0, nBOOT1) can override the BOOT0 pin. Read them in STM32CubeProgrammer first.
- G0: power-cycle after the first SWD programming of a blank part, or the empty-flash check keeps starting the bootloader. ST's knowledge-base article on the empty check lists F04x, F070x6, F09x, L01x/L02x, part of L4, U0, WL and WB among the parts that have it; the F072 does not, so a blank F072 needs BOOT0 high to reach the bootloader.
- USB on F1, F3 and F4 needs a crystal. Crystal-less USB (HSI48 + CRS) works on F04x/F07x, C071, G0B1/G0C1, G4, L0, most L4 and later families.
- F102/F103 need an external 1.5 kΩ from D+ to 3.3 V (Blue Pills often have a wrong 10 kΩ or 4.7 kΩ).
- No series resistors on D+/D− (the PHY has them, AN4879); USBLC6-2SC6 ESD array at the connector.
- HSE: C1 = C2 = 2 × (CL − Cstray), Cstray 3–5 pF, C0G parts. LSE: CL ≤ 7 pF, never 12.5 pF (AN2586, AN4488).
- Debug minimum: SWDIO (PA13), SWCLK (PA14), NRST, GND, VTref. Use the 10-pin 1.27 mm Cortex pinout or a Tag-Connect TC2030.
- Keep PA13/PA14 as SWD in firmware; if reused, wire NRST so the probe can connect under reset.
- FT pins take 5 V only while VDD is up, with pulls off and not in analog mode. Other pins: VDD + 0.3 V.
- F1/F4 absolute maximum: 25 mA per pin, 150 mA total. Plan 8 mA or less. PC13–PC15: sink 3 mA, 2 MHz maximum.
- Match ADC source impedance to the sample time; buffer high-impedance sources or add a capacitor at the pin for slow signals.
- CubeMX order: SYS > Debug = Serial Wire, then RCC, then fixed-function pins (USB, high-speed buses, timers, ADC), then flexible ones. Set HSE_VALUE to the real crystal.
- Protect production firmware with RDP Level 1. Level 2 is permanent and disables the system bootloader.
- Treat every Blue Pill or Black Pill chip as possibly clone or counterfeit; confirm results on a Nucleo and buy production parts from authorised distributors.

## 1. Families

Data: ST's STM32 portfolio page (core and maximum clock).

| Series | Core, max clock | Positioning | Representative parts |
|---|---|---|---|
| C0 | M0+, 48 MHz | Lowest-cost replacement for 8-bit MCUs, SO8 to 64 pins. C071 adds crystal-less USB, C092 adds FDCAN | STM32C011F6, STM32C031C6, STM32C071RB |
| F0 | M0, 48 MHz | Older entry series. F042/F072 have crystal-less USB | STM32F030F4, STM32F042K6, STM32F072CB |
| G0 | M0+, 64 MHz | Current entry mainstream. Up to 512 KB flash, G0B1 has USB and FDCAN, some lines have USB-PD (UCPD) | STM32G030F6, STM32G031K8, STM32G071RB, STM32G0B1RE |
| F1 | M3, 72 MHz | The original mainstream series; huge legacy and clone ecosystem. Keep it for existing designs only | STM32F103C8, STM32F103RB, STM32F105RC |
| F3 | M4F, 72 MHz | Mixed-signal: fast comparators, op-amps, F334 has HRTIM | STM32F303CC, STM32F334R8 |
| G4 | M4F, 170 MHz | Motor control, digital power, analog-rich; CORDIC and FMAC accelerators, HRTIM on G474, FDCAN, crystal-less USB | STM32G431CB, STM32G474RE, STM32G491RE |
| F4 | M4F, 180 MHz | General high-performance; the Black Pill and Nucleo-64 workhorses | STM32F401CC, STM32F411CE, STM32F407VG, STM32F446RE |
| F7 | M7, 216 MHz | Older M7 line; prefer H7 for new work (common practice) | STM32F746, STM32F767 |
| H5 | M33, 250 MHz | New high-performance mainstream with TrustZone security | STM32H503, STM32H563, STM32H573 |
| H7 | M7 up to 600 MHz (dual-core parts add an M4 at 240 MHz) | Top performance: graphics, Ethernet, large RAM | STM32H743, STM32H750 (value line, small flash), STM32H723 |
| L0 | M0+, 32 MHz | Ultra-low-power entry; EEPROM emulation built in | STM32L031, STM32L053, STM32L072 |
| L4 | M4F, 80 MHz (L4+ 120 MHz) | Ultra-low-power mainstream | STM32L432KC, STM32L476RG |
| U5 | M33, 160 MHz | Ultra-low-power with TrustZone, optional SMPS | STM32U575, STM32U585 |
| WB | M4 64 MHz + M0+ 32 MHz radio core | Bluetooth LE and 802.15.4 (Thread, Zigbee); the M0+ runs ST's radio stack | STM32WB55, STM32WB15 |
| WL | M4 48 MHz (+ M0+ on WL5x) | Sub-GHz LoRa, (G)FSK; the LoRa radio is on the die | STM32WLE5, STM32WL55 |

ST's portfolio also lists C5 (M33, 144 MHz), L5 (M33, 110 MHz), U0 (M0+, 56 MHz), U3 (M33, 96 MHz), WBA (M33, 100 MHz, Bluetooth LE) and N6 (M55, 800 MHz). Check their stock and library support before you choose them.

Selection procedure:

1. List hard needs: USB (crystal-less?), CAN/FDCAN, Ethernet, ADC channels and speed, motor-control timers, sleep current, security.
2. Choose the series: cheap and simple C0/G0; analog or motor G4; display or DSP H7; battery L0/L4/U5; radio WB/WL or a separate radio IC.
3. Choose the package for the assembly method: LQFP-48/64 is hand-reworkable, UFQFPN needs reflow.
4. Check LCSC stock (`pcb-design/references/part-selection.md`) and read the part's errata sheet.

## 2. Power pins and decoupling

| Pin | What to fit | Notes |
|---|---|---|
| VDD (every pin) | 100 nF ceramic per pin, plus one 4.7 µF min (10 µF typ) per package | All families (AN2586, AN4488, AN4938) |
| VDDA/VSSA | 100 nF + 1 µF | G0: VDDA is the same pin as VDD on small packages. H7 note: an optional ferrite bead from VDD |
| VREF+ | 100 nF + 1 µF if it is a separate pin | F1: 2.4 V to VDDA. F4: VDDA − 1.2 V to VDDA, min 1.7 V. G0/G4: must equal VDDA when VDDA < 2 V; 2 V to VDDA otherwise; may be grounded when ADC and DAC are off. On small packages VREF+ is bonded to VDDA |
| VBAT | Tie to VDD with 100 nF if unused | Range 1.8–3.6 V (F1), 1.65–3.6 V (F4) |
| VCAP1/VCAP2 (F4) | 2 × 2.2 µF, ESR < 2 Ω; or 1 × 4.7 µF, ESR < 1 Ω if only VCAP1 exists | Regulator bypass mode (BYPASS_REG tied high): 100 nF instead |
| VCAP1/2/3 (H74x/75x) | 2.2 µF per VCAP pin, ESR < 100 mΩ; tie the VCAP pins together | VDDLDO pins: tie together with 4.7 µF |
| VDD50USB / VDD33USB (H7) | 4.7 µF on VDD50USB (4.0–5.5 V), 1 µF (ESR ≤ 600 mΩ) on VDD33USB | If 3.3 V feeds VDD33USB directly, tie VDD50USB to it with 100 nF + 1 µF |
| VDDUSB (families that have it) | 100 nF + 1 µF | AN4879 |

Rules:

- Place each 100 nF next to its pin, ground via beside the pad (`pcb-design/references/stackups-and-routing.md`, section 5).
- F4 PDR_ON: tie to VDD. Tying it to VSS disables the internal reset and BOR; that is only for 1.7–1.9 V supplies with an external supervisor (AN4488).
- H7 parts with an SMPS: the supply configuration in firmware (`HAL_PWREx_ConfigSupply()`) must match the board wiring (LDO, SMPS, or SMPS feeding LDO). A mismatch can stop the core until you boot with BOOT high and erase the flash (common practice).
- F1, F3, G0, G4, C0, L0 and L4 have no VCAP pins. U5, H5 and L5 have SMPS or VDD11 options: read their hardware note.

## 3. NRST

- NRST has an internal pull-up. Add 100 nF to GND for EMS robustness; 10 nF is acceptable to save current (AN2586, AN4488). An optional button goes straight from NRST to GND (common practice).
- NRST is bidirectional: the chip pulls it low on power-on, brown-out and watchdog resets (G0: at least 20 µs). Drive it only open-drain; everything sharing the line is reset too.
- G0, G4 and C0 option bits can turn NRST into a GPIO (PF2 on G0, PG10 on G4). Keep the default reset mode, or connect-under-reset becomes impossible.

## 4. Boot configuration

| Family | Pins and bits | Boot from flash | Boot system bootloader |
|---|---|---|---|
| F1, F2, F4 | BOOT0 pin, BOOT1 = PB2 | BOOT0 = 0 (BOOT1 don't care) | BOOT0 = 1, BOOT1 = 0 |
| H7 | BOOT pin, BOOT_ADD0/BOOT_ADD1 option bytes | BOOT = 0, BOOT_ADD0 default 0x0800 0000 | BOOT = 1, BOOT_ADD1 default 0x1FF0 0000 |
| G0, C0 | BOOT0 pin (PA14-BOOT0, shared with SWCLK, on small packages), nBOOT_SEL, nBOOT0, nBOOT1 | nBOOT_SEL = 0: BOOT0 = 0. nBOOT_SEL = 1: nBOOT0 = 1 | nBOOT_SEL = 0: BOOT0 = 1 with nBOOT1 = 1. nBOOT_SEL = 1: nBOOT0 = 0 with nBOOT1 = 1 |
| G4 | PB8-BOOT0 pin, nSWBOOT0, nBOOT0, nBOOT1 | nSWBOOT0 = 1: BOOT0 pin low. nSWBOOT0 = 0: nBOOT0 = 1 | As G0 |

The boot pins are latched on the fourth SYSCLK rising edge after reset. Never leave BOOT0 or BOOT1 floating (AN4488).

Circuit (AN2586 typical example): 10 kΩ from BOOT0 to GND, 10 kΩ from BOOT1 to GND, and a jumper or button from BOOT0 to 3.3 V, labelled "BOOT".

G0/C0 points:

- BOOT_LOCK = 1 forces boot from main flash regardless of the other bits.
- Empty check: if BOOT0 selects main flash and the word at 0x0800 0000 reads 0xFFFF FFFF, the system bootloader runs. The EMPTY flag updates only on option-byte reload, so power-cycle (or OBL_LAUNCH) after the first SWD programming.
- Where BOOT0 shares the SWCLK pad, a debugger holding SWCLK at reset can change the boot source; use the option bits to take the pin out of the decision.

G4: PB4 (NJTRST) doubles as UCPD1_CC2 and has an internal 5.1 kΩ dead-battery pull-down, controlled by the voltage on PA10. Disable it with UCPD1_DBDIS in PWR_CR3 before using PB4 as a normal input (AN5093).

## 5. Clocks

### 5.1 HSE crystal

| Family | HSE range | Notes |
|---|---|---|
| F103 | 4–16 MHz | USB clock must come from an HSE-driven PLL |
| F100 | 4–24 MHz | |
| F105/F107 | 3–25 MHz | |
| F4 | 4–26 MHz (F411 datasheet DS10314) | |
| G0, G4, H7 | 4–48 MHz (datasheets DS12232 G071, DS12589 G431, DS12110 H743) | H7: 25 MHz suits Ethernet, USB HS, I2S and SAI |

Selection:

1. Pick a frequency that gives exact USB (48 MHz) and UART rates through the PLL: 8 MHz (F1, G0, G4), 25 MHz (F411 Black Pill, H7, Ethernet), 12 or 16 MHz.
2. Pick the crystal's CL; 8–12 pF suits STM32 oscillators (common practice).
3. Load capacitors: CL = (C1 × C2)/(C1 + C2) + Cstray. Sources disagree: AN2586 gives Cstray 2–7 pF, Raspberry Pi's RP2040 design assumes 3 pF; default to 4 pF.
4. Gain margin: gm_crit = 4 × ESR × (2πf)² × (C0 + CL)². Where the datasheet gives the oscillator gm, gm / gm_crit must be at least 5; where it gives Gm_crit_max (which already contains the factor 5), the crystal's gm_crit must be below it (AN2867 Rev 24, sections 3.4 and 4.2). For the LSE, AN2867 also checks the safety factor (negative resistance over maximum ESR) for at least 3.
5. Series resistor REXT only if the crystal's drive level needs it; AN4488 starts at 5–6 × ESR. The AN2586 reference design used 390 Ω with 20 pF capacitors.

Worked example (computed): 8 MHz, CL = 10 pF, Cstray = 4 pF gives C1 = C2 = 2 × (10 − 4) = 12 pF C0G. With ESR = 80 Ω and C0 = 3 pF, gm_crit = 4 × 80 × (2π × 8 MHz)² × (13 pF)² ≈ 0.14 mA/V.

Footprint: Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm, within a few mm of OSC_IN/OSC_OUT, no traces under it.

HSE bypass: drive OSC_IN with a 40–60 % duty-cycle clock (square preferred, up to 48 MHz on G0) and leave OSC_OUT free. Nucleo-64 boards feed 8 MHz from the ST-LINK MCO this way (common practice).

### 5.2 LSE (32.768 kHz)

- Use CL ≤ 7 pF crystals; 12.5 pF parts would need C1/C2 above the 15 pF limit (AN2586, AN4488).
- Reference designs use 10 pF load capacitors (AN5096; AN2586 adds a 0 Ω REXT).
- With LSEDRV, use the lowest drive that starts reliably over temperature.
- Footprint: Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm, with traces even shorter than the HSE's; it is the most fragile oscillator on the board. LSE bypass accepts up to 1 MHz.

### 5.3 Clock-tree pitfalls

- HSE_VALUE in `stm32xxxx_hal_conf.h` must equal the crystal, or baud rates are off and USB never enumerates.
- USB needs exactly 48 MHz. F103: 72 MHz PLL, USB prescaler 1.5. F411 with 25 MHz HSE (computed): M = 25, N = 192, P = 2, Q = 4 gives 96 MHz SYSCLK and 48 MHz USB; 100 MHz SYSCLK cannot also give 48 MHz.
- Raise flash wait states and voltage scale before raising SYSCLK (`HAL_RCC_ClockConfig()` does this; register code must keep the order).
- A dead LSE makes generated code call `Error_Handler()` from `SystemClock_Config()`, which looks like a hang at boot. Check the LSE first.
- Output clocks on MCO (PA8 on most parts) to measure them during bring-up. Enable CSS where an HSE failure must be survived.

## 6. USB full speed

| Family or line | 48 MHz source | D+ pull-up |
|---|---|---|
| F102, F103 | HSE crystal and PLL only | External 1.5 kΩ to 3.3 V |
| F105/F107 (OTG FS) | HSE crystal and PLL | Internal |
| F302/F303 | HSE crystal and PLL | External on xB/xC parts; xD/xE parts appear to embed it (unverified: AN4879 Table 3 extracts misaligned and the DS9118 and RM0316 USB pages could not be read) |
| F401/F411/F407/F446, F7 | HSE crystal and PLL (no HSI48) | Internal (OTG FS) |
| F042, F072 | HSI48 + CRS (crystal-less) | Internal |
| C071 | Crystal-less | Internal |
| G0B1/G0C1 | HSI48 + CRS | Internal |
| G4 | HSI48 + CRS | Internal |
| L0x2/L0x3, L4 (except L47x/L48x), L4+, U5 | HSI48 + CRS | Internal |
| WB55/WB35 | HSI48 + CRS | Internal |
| H7 | HSI48 + CRS or HSE | Internal |

Rules:

- Crystal-less USB trims HSI48 from the host's start-of-frame packets, so it is accurate only while connected. Fit a crystal if UART or timer accuracy matters with USB unplugged (common practice).
- F103 D+ pull-up: 1.5 kΩ to 3.3 V, fixed or switched by a GPIO so firmware can force re-enumeration (common practice).
- PA11 = D−, PA12 = D+ on most parts; route a 90 Ω pair, no series resistors (AN4879).
- ESD: USBLC6-2SC6 or USBLC6-2P6 on D+/D−, ESDA7P60-1U1M on VBUS (AN4879).
- USB-C device: 5.1 kΩ from each CC pin to GND (`pcb-design/references/esp32-hardware.md`, section 6.2). G0/G4 parts with UCPD have these internally.
- Self-powered devices sense VBUS through a divider and connect the pull-up only when VBUS is present (common practice).

## 7. SWD and debug header

Pins: SWDIO = PA13 (internal pull-up), SWCLK = PA14 (internal pull-down), SWO = PB3 (optional trace). No external pull-ups are required (AN4488). JTAG adds PA15 (JTDI) and PB4 (NJTRST), which you may reuse as GPIO if you only use SWD.

10-pin Cortex debug connector, 1.27 mm (Tag-Connect TC2030-CTX document; pin 7 is the key position):

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | VTref (target 3.3 V) | 2 | SWDIO |
| 3 | GND | 4 | SWCLK |
| 5 | GND | 6 | SWO |
| 7 | key, no pin | 8 | NC (TDI) |
| 9 | GNDDetect (GND) | 10 | nRESET |

Tag-Connect TC2030 (6 pads): 1 VCC, 2 SWDIO, 3 nRESET, 4 SWCLK, 5 GND, 6 SWO.

Footprints:

- Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD (10-pin Cortex header)
- Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical (no-legs cable, needs a hand-held or clip)
- Connector:Tag-Connect_TC2050-IDC-NL_2x05_P1.27mm_Vertical (10-pin version)

Rules:

- Connect VTref to 3.3 V with no series resistor (SEGGER).
- A 5-pad 2.54 mm row (3V3, SWDIO, SWCLK, NRST, GND) suits ST-LINK clones and small boards (common practice). Keep SWO for printf over SWV.
- Bring out USART1 TX/RX (PA9/PA10) beside the SWD pads; on F1/F4 it is also the system-bootloader port, and on F0/F07x USART1 PA9/PA10 and USART2 PA14/PA15 are (datasheet DS9826 §3.3).

## 8. GPIO limits and 5 V tolerance

F103 values (DS5319); other families differ, so read "Current characteristics" for your part.

| Limit | Value |
|---|---|
| Input on FT pin, 2 V < VDD ≤ 3.6 V | up to 5.5 V |
| Input on FT pin, absolute maximum | VDD + 4.0 V |
| Input on standard (TT/TC) pin | VDD + 0.3 V operating, 4.0 V absolute |
| Injected current, FT pin | −5 mA / +0 mA (no positive injection possible) |
| Injected current, other pins | ±5 mA; ±25 mA total |
| Output current per pin | 25 mA sink or source (absolute maximum) |
| Total into VDD / out of VSS | 150 mA |
| PC13, PC14, PC15 | Sink 3 mA max, 2 MHz max, 30 pF max; never source current (no LED high-side drive) |

Consequences:

- With VDD = 0 V an FT pin is limited to 4.0 V (computed from VDD + 4.0 V); AN4899 sets 3.6 V as the limit while VDD is absent. A 5 V signal live while the STM32 is off can damage it: buffer it or clamp it externally.
- Internal pulls must be off on a pin held above VDD + 0.3 V.
- FT pins with an analog switch (FT_a, FT_fa, TT_a; the "_a" option in pin tables such as the G030 datasheet's) are not 5 V tolerant while an analog function is enabled on them, because the pin is then supplied from VDDA; the input must stay below min(VDDA, VREF+) + 0.3 V (AN4899 Rev 4, sections 4.2 and 5.2.2).
- FT pins have no positive injection, so a series resistor into a clamp diode does not protect them; use an external clamp or a level shifter.
- Plan 8 mA or less per pin (common practice); drive larger LEDs and all relays through a transistor (`embedded-firmware/references/io-patterns.md`, section 5). Use the slowest GPIO speed setting that works.

## 9. ADC inputs

- STM32 ADCs are SAR types with a switched sampling capacitor. The source must charge it during the sample time. F1 datasheet formula (unverified: DS5319 section 5.3.18 is past the part the fetch tool returns): R_AIN < T_S / (f_ADC × C_ADC × ln(2^(N+2))) − R_ADC, with C_ADC = 8 pF and R_ADC ≤ 1 kΩ. AN2834 Rev 10 (section 4.4.3) uses the half-LSB form T_S ≥ f_ADC × R_AIN × C_SH × ln(2^(N+1)), without R_ADC.
- Worked example (computed): 12-bit, f_ADC = 12 MHz, T_S = 239.5 cycles. T_S/f_ADC = 19.96 µs; ln(2^14) = 9.70; R_AIN < 19.96 µs / (8 pF × 9.70) − 1 kΩ ≈ 256 kΩ. At 1.5 cycles the limit falls below 1 kΩ.
- Slow signals behind a high-value divider: put 10–100 nF from the pin to VSSA to supply the sampling charge. Fast or multiplexed signals: buffer with an op-amp (`electronics-fundamentals/references/analog-and-opamps.md`) (common practice).
- The reference is VREF+ (VDDA on small packages), so rail noise appears in every reading. Filter VDDA, use VREFBUF (G4/L4/H7), or measure VREFINT and correct in firmware.
- Run `HAL_ADCEx_Calibration_Start()` after power-up where the family supports it, and check in CubeMX which pins belong to ADC1, ADC2 and so on before layout.

## 10. Option bytes and read protection

| Level | RDP byte | Effect |
|---|---|---|
| 0 | 0xAA | No protection |
| 1 | any value except 0xAA and 0xCC | Flash readable only by code booted from user flash. Debug, SRAM boot and system-bootloader access to flash are blocked. Can go back to Level 0, which mass-erases the flash |
| 2 | 0xCC | Level 1 made permanent: debug disabled, system bootloader unreachable, option bytes frozen. Irreversible |

Rules:

- Level 1 to 0 erases user flash (and backup SRAM on F4), up to 20 s on F4; do not reset during it.
- Use Level 2 only with your own in-application bootloader for updates.
- U5, H5, U0 and C0 add TrustZone, OEM keys or passwords to RDP regression; read the family's security page before locking a board.
- Also check BOR level, IWDG_SW (hardware watchdog start), nRST_STOP/nRST_STDBY and the boot bits.

STM32CubeProgrammer CLI:

```
STM32_Programmer_CLI -c port=SWD -ob displ        # show option bytes
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB     # set Level 1
STM32_Programmer_CLI -c port=SWD -ob RDP=0xAA     # back to Level 0, erases flash
```

## 11. Programming

| Method | Hardware | Command |
|---|---|---|
| SWD with ST-LINK | Nucleo on-board ST-LINK, STLINK-V3 or V2 probe | `STM32_Programmer_CLI -c port=SWD -w fw.elf -v -rst` |
| SWD with OpenOCD | any CMSIS-DAP or ST-LINK | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c "program fw.elf verify reset exit"` |
| USB DFU (system bootloader) | USB cable, BOOT0 high at reset | `dfu-util -a 0 -s 0x08000000:leave -D fw.bin` or CubeProgrammer `-c port=USB1` |
| UART (system bootloader) | USB-UART adapter on USART1 PA9/PA10 | `stm32flash -w fw.bin -v -g 0x0 /dev/ttyUSB0` |

Notes:

- The UART bootloader waits for 0x7F (8 data bits, even parity, 1 stop) to set the baud rate and answers 0x79 (ACK) or 0x1F (NACK); ST tests 1200–115200 baud (AN3155).
- Bootloader interfaces depend on the part (AN2606): F103 medium density has USART only; F04x/F07x (DS9826 §3.3), F4, G0B1, G4, L4 and H7 add USB DFU.
- If F4 DFU does not enumerate on a Black Pill, WeAct suggests warming the chip slightly and retrying.
- Connect under reset (`-c port=SWD mode=UR`) when firmware disables the SWD pins or sleeps at once; it needs NRST wired.
- Cheap ST-LINK V2 sticks lack SWO and often leave NRST unconnected (common practice). OpenOCD rejects clone chips with "UNEXPECTED idcode: 0x2ba01477" until you set the CPU TAP ID.

## 12. Toolchains

| Option | Use it when | Notes |
|---|---|---|
| STM32CubeIDE (Eclipse, GCC, CubeMX built in) | Default for C projects | CubeMX can also emit Makefile or CMake projects |
| STM32CubeMX alone | Pin and clock planning for any toolchain | Exports a pinout CSV |
| HAL | Portable, quick bring-up | Larger and slower; callbacks and handles |
| LL (low-layer) | Tight timing, small flash, ISRs | Inline register wrappers; choose HAL or LL per peripheral in Project Manager > Advanced Settings |
| PlatformIO (platform ststm32) | VS Code builds with library management | Frameworks stm32cube, arduino, libopencm3, zephyr, cmsis (`embedded-firmware/references/arduino-and-platformio.md`) |
| STM32duino (ST's Arduino_Core_STM32) | Arduino libraries on Nucleo, Blue/Black Pill | Replaces the old Maple-based core |
| libopencm3 | Open-source register library, Makefile builds | LGPL; uneven coverage of newer families |
| Zephyr | Multi-vendor RTOS, devicetree, MCUboot | Uses ST's HAL underneath; see `embedded-firmware/references/rtos-and-zephyr.md` |
| Rust (embassy-stm32, stm32-rs PACs) | Async Rust firmware | `embedded-firmware/references/rust-tinygo-and-others.md` |

Do not start new work on Mbed OS; Arm retired Mbed in July 2026, its online tools no longer build projects and Mbed OS is no longer maintained (ArmMbed GitHub page).

## 13. Boards

| Board | MCU | Notes |
|---|---|---|
| Nucleo-32 (NUCLEO-L432KC, NUCLEO-G431KB, NUCLEO-F303K8) | various | Arduino Nano footprint, on-board ST-LINK with virtual COM port |
| Nucleo-64 (NUCLEO-F401RE, NUCLEO-F411RE, NUCLEO-G071RB, NUCLEO-G474RE, NUCLEO-L476RG, NUCLEO-C031C6) | various | Arduino Uno and morpho headers; with its jumpers removed the ST-LINK can program an external board (common practice) |
| Nucleo-144 (NUCLEO-H743ZI2, NUCLEO-F767ZI, NUCLEO-H563ZI) | various | Zio and morpho headers, Ethernet on many |
| Discovery kits (STM32F4DISCOVERY, B-L475E-IOT01A, B-L072Z-LRWAN1) | various | Application-specific peripherals on board |
| Blue Pill | STM32F103C8T6 (or a clone) | 8 MHz HSE, 32.768 kHz LSE, LED on PC13 |
| Black Pill (WeAct MiniSTM32F4x1) | STM32F411CEU6 (F401CCU6/CEU6 versions discontinued) | 25 MHz HSE, 32.768 kHz LSE, BOOT0, reset and user keys, LED on PC13, USB DFU via BOOT0 |
| Other WeAct core boards | various | Schematics on the WeActStudio GitHub |

Blue Pill problems (deskthority wiki, Greaseweazle "STM32 Fakes", Hackaday):

- R10 (USB pull-up) is often 10 kΩ or 4.7 kΩ. Replace it with 1.5 kΩ, or add 1.8 kΩ from PA12 to 3.3 V (1.53 kΩ in parallel with 10 kΩ, computed).
- No USB bootloader: first programming is over SWD or USART1.
- Weak 3.3 V regulator (about 100 mA spare); no diode between USB 5 V and the 5 V pin.
- The chip may be a counterfeit "STM32F103C8T6" (small lettering, extra dimples, I2C and DMA faults), a relabelled part such as "STM32FEBKC6", or a clone (CS32F103, GD32F103, CH32F103, APM32F103) with different timing, USB behaviour and debug ID. Only running known firmware tells.
- Repeat any Blue Pill result on a Nucleo with a real ST part before trusting it.

## 14. Pin planning with CubeMX

1. Start from the exact orderable part (package and flash size), not a board.
2. SYS > Debug: Serial Wire. CubeMX then locks PA13/PA14. On G0/C0 small packages also decide whether PA14-BOOT0 stays SWCLK.
3. RCC: HSE "Crystal/Ceramic Resonator" and LSE if used. This reserves the oscillator pins.
4. Place fixed-function peripherals: USB (PA11/PA12), CAN/FDCAN, SDMMC, Ethernet RMII, QSPI/OCTOSPI, timer channels (complementary PWM, encoder, capture), DAC and ADC.
5. Then place UART, SPI and I2C. Ctrl-click a pin to see where else the signal can go, and choose pins that suit the board layout.
6. Then plain GPIO. Give every pin a user label; CubeMX writes them into `main.h` as `LABEL_Pin` / `LABEL_GPIO_Port`.
7. Check for each pin: FT if it sees 5 V; not PC13–PC15 for anything that sources current or toggles fast; not BOOT0/BOOT1/PB2 unless the external circuit keeps the boot level correct; ADC pins on the right ADC instance.
8. Check DMA: F1/F4 have fixed request-to-stream mappings, so two peripherals can collide; G0, G4, L4+, U5 and H7 have DMAMUX and are flexible.
9. Open the Clock Configuration tab and resolve every red field. Confirm USB = 48 MHz and the APB clocks of your UART and timers.
10. Export the pin list (Pinout > Export pinout with Alt. Functions) for the schematic, and update CubeMX whenever the schematic changes a pin.

## 15. Minimum BOM example

STM32G431CBU6 with USB-C (common practice; count VDD pins from the datasheet): one 100 nF per VDD pin, 1 × 4.7 µF bulk, 100 nF + 1 µF on VDDA, 100 nF on NRST, 10 kΩ BOOT0 pull-down, USBLC6-2SC6, 2 × 5.1 kΩ on CC1/CC2, a 3.3 V LDO with its capacitors, and a 10-pin 1.27 mm SWD header. USB on G4 needs no crystal. Run the board checklist in `pcb-design/references/design-review-checklist.md` before release.

## Sources

- https://www.st.com/resource/en/application_note/an2586-getting-started-with-stm32f10xxx-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an4488-getting-started-with-stm32f4xxxx-mcu-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an5096-getting-started-with-stm32g0-series-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an5093-getting-started-with-stm32g4-series-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an4938-getting-started-with-stm32h74xig-and-stm32h75xig-mcu-hardware-development-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an3155-usart-protocol-used-in-the-stm32-bootloader-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf
- https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- https://www.st.com/resource/en/application_note/an2867-oscillator-design-guide-for-stm8afals-stm32-mcus-and-mpus-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an4899-stm32-microcontroller-gpio-hardware-settings-and-lowpower-consumption-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an2834-how-to-get-the-best-adc-accuracy-in-stm32-microcontrollers-stmicroelectronics.pdf
- https://www.st.com/resource/en/datasheet/stm32f411ce.pdf
- https://www.st.com/resource/en/datasheet/stm32g071rb.pdf
- https://www.st.com/resource/en/datasheet/stm32g030c6.pdf
- https://www.st.com/resource/en/datasheet/stm32g431cb.pdf
- https://www.st.com/resource/en/datasheet/stm32h743zi.pdf
- https://github.com/ArmMbed
- https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html
- https://www.st.com/en/microcontrollers-microprocessors/stm32c0-series.html
- https://community.st.com/s/article/how-to-change-the-read-out-protection-on-stm32f4
- https://community.st.com/stm32-mcus-security-36/rdp-regression-from-level-1-to-level-0-156929
- https://stm32world.com/wiki/STM32_Readout_Protection_(RDP)
- https://www.tag-connect.com/wp-content/uploads/bsk-pdf-manager/TC2030-CTX_1.pdf
- https://www.keil.com/support/man/docs/jlink/jlink_connectors.asp
- https://www.segger.com/products/debug-probes/j-link/technology/interface-description/
- https://github.com/WeActStudio/WeActStudio.MiniSTM32F4x1
- https://deskthority.net/wiki/Blue_Pill
- https://github.com/keirf/greaseweazle/wiki/STM32-Fakes
- https://hackaday.com/2020/10/22/stm32-clones-the-good-the-bad-and-the-ugly/
- https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf
