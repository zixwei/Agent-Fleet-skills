# FPGAs and CPLDs: when to use one, families, toolchains and board design

Use this file to decide whether a job needs programmable logic instead of (or next to) a microcontroller, to pick an FPGA or CPLD family and toolchain that is current in October 2026, and to draw the board around it: configuration memory, supply rails and sequencing, I/O banks, clocks, decoupling, BGA fanout and the link to a host MCU. It also covers soft RISC-V cores, the HDL and verification workflow and a beginner path on the open-source iCE40 flow. Elsewhere: choosing an MCU first is `microcontrollers/references/mcu-selection.md` (RP2040 / RP2350 PIO, which often removes the need for an FPGA, is in `microcontrollers/references/rp2040-rp2350.md`); SPI, level translation and ESD are in `electronics-fundamentals/references/digital-interfaces.md`; regulators and power trees are in `electronics-fundamentals/references/power-and-batteries.md`; layer count, stackups, decoupling and via rules are in `pcb-design/references/stackups-and-routing.md` and `pcb-design/references/jlcpcb-dfm-assembly.md`; JTAG adapters and debug probes are in `embedded-firmware/references/flashing-and-debugging.md`; a guided learning sequence is in `embedded-mentor/references/curriculum.md` section 9. Families, their status and the toolchains are in `microcontrollers/references/fpga-families-and-toolchains.md`.

## Quick rules

- Try an MCU first. Choose an FPGA only for parallel I/O, nanosecond-level timing, video or camera pixel streams, many identical channels (PWM, encoders, UARTs), custom or very fast interfaces, or glue logic that no MCU peripheral covers.
- Check the middle ground before an FPGA: RP2040 / RP2350 PIO, STM32 HRTIM and timer chains, ESP32 RMT and LCD_CAM. They cover many "I need exact timing" cases at MCU cost.
- For a first design or a small job, use a Lattice iCE40 UltraPlus (UP5K) or a Gowin LittleBee (GW1N) part: QFN packages, few rails, open-source toolchains.
- Every SRAM-based FPGA loses its configuration at power-off. Plan the configuration source (SPI flash, host MCU, on-chip flash or NVCM) before the schematic.
- Bring JTAG (or the vendor's programming port) to a header on every board, even when SPI flash is the normal boot path.
- Follow the vendor's power sequence and ramp rules. The iCE40 UltraPlus needs VCC and VCCPLL first, then SPI_VCCIO1, then VPP_2V5, with ramps between 0.6 and 10 V/ms; the ECP5 wants VCCIO up before or together with VCC and VCCAUX.
- Connect every supply pin, including the ones that look optional. The iCE40 UltraPlus needs VPP_2V5 in normal operation.
- Each I/O bank has its own VCCIO, and every pin in a bank shares that voltage. Assign banks in the vendor pin planner before routing.
- FPGA pins are not 5 V tolerant (common practice); level-shift 5 V signals.
- Feed clocks into dedicated clock-capable pins so they reach the global clock network; use the on-chip PLL for other frequencies.
- Decouple per the vendor's hardware checklist, not by habit. The ECP5 checklist asks for 3 × 10 µF plus 100 nF per pin on VCC.
- Simulate every module before it reaches hardware (Icarus Verilog or Verilator, with cocotb for Python testbenches), and add formal checks (SymbiYosys) for state machines and FIFOs.
- Write synchronous logic: one clock edge, clock enables instead of gated clocks, two-flip-flop synchronizers on every asynchronous input (common practice).
- Check the vendor's status page for the exact part before ordering; vendors often keep NRND or EOL marks off the family landing pages.
- Families, part status, vendor tools, licences and the open-source flow: `microcontrollers/references/fpga-families-and-toolchains.md`.

## 1. FPGA, CPLD or MCU

An MCU runs one instruction stream; its peripherals do the parallel work. An FPGA builds the peripherals you need out of logic, so many things happen in the same clock cycle, with timing fixed by the hardware. A CPLD (or a small flash FPGA used as one) replaces glue logic: decoders, level adaptation, reset and power sequencing, simple state machines.

| Requirement | MCU is enough when | Choose programmable logic when |
|---|---|---|
| Parallel I/O | a few buses at moderate speed | many buses at once, or one wide bus at tens of MHz (camera, ADC, LED matrix) |
| Timing | microsecond jitter is acceptable, or a timer peripheral fits | nanosecond-level, cycle-exact timing across many pins |
| Video and displays | SPI / parallel RGB panels the MCU drives (ESP32-S3 LCD_CAM, ESP32-P4) | HDMI/DVI generation, scalers, multi-camera capture, MIPI bridging |
| PWM channels | up to the MCU's timer count (often 8 to 24) | dozens of channels with independent periods and dead time |
| Quadrature encoders | 1 to 4 timer-based decoders | many encoders, or edge rates above what timer capture handles |
| Custom protocols | the protocol fits PIO, RMT or bit-banging | non-standard serial links, very fast SPI slaves, line codes |
| Glue logic | a spare MCU pin does it in firmware | the logic must work before firmware runs or without it |
| Signal processing | sample rates of a few hundred kHz | MHz-rate filters, FFTs or correlators in parallel |

Costs beyond the chip: a configuration memory or a host that loads it, two to four sequenced rails, a toolchain to learn, builds that take minutes and harder debugging. A mid-range part adds DDR, high-speed layout and BGA assembly.

Worked example (PWM resolution, computed): an FPGA counter clocked at f_clk gives PWM frequency f_pwm = f_clk / 2^N for N bits of resolution. At f_clk = 48 MHz (the iCE40 UltraPlus internal high-frequency oscillator) and N = 10 bits: f_pwm = 48 000 000 / 1024 = 46.9 kHz, above audible range, and every channel costs only a 10-bit counter compare. Twenty-four such channels with independent duty cycles fit in a UP5K with logic to spare (common practice); an MCU with eight timer channels cannot do it without external parts.

Mixed designs are normal: section 9 splits the work.

## 4. Configuration

### 4.1 Where the bitstream lives

| Source | Families | Notes |
|---|---|---|
| External SPI flash, FPGA as SPI master | iCE40, ECP5, Gowin Arora, AMD 7 series, Cyclone, Efinix | the default; size the flash for the bitstream plus a fallback (golden) image if you use multiboot |
| Host MCU, FPGA as SPI slave | iCE40 (slave SPI), most others | removes the flash and lets the MCU update the FPGA with its own firmware |
| On-chip flash | MachXO2 / MachXO3LF, MAX 10, Gowin LittleBee | instant-on; good for CPLD-style jobs and power sequencing |
| One-time memory | iCE40 NVCM (one-time programmable on LP, HX, Ultra, UltraLite and UltraPlus; the LM has none) | permanent: program only after the design is final |
| JTAG | all | for development; keep the header |

The family lists are examples (common practice); read the configuration guide of the exact part.

Configuration time (computed): t = bitstream bits / (SPI clock × data lines). A 1 Mbit bitstream read over single-bit SPI at 12 MHz takes 1 000 000 / 12 000 000 = 83 ms; over quad SPI at 50 MHz it takes 1 000 000 / (50 000 000 × 4) = 5 ms. If the FPGA controls things at power-up (relays, motor drivers), hold those outputs safe with pull resistors until configuration ends.

### 4.2 iCE40 UltraPlus

- Modes: master SPI from external flash, slave SPI from a host, or NVCM. NVCM programming goes through the bank 1 SPI port powered by SPI_VCCIO1.
- Start: after all supplies reach their minimum, hold CRESET_B low (or pulse it low for at least 200 ns) and release it high. CDONE goes high when configuration ends.
- I/O stay tri-stated during configuration; user I/O become active 49 configuration clock cycles after CDONE rises.
- Board: put CRESET_B and CDONE on the host MCU or a header so the MCU can reload the FPGA or check that it is configured.

### 4.3 ECP5 (from the hardware checklist FPGA-TN-02038)

| Pin | Recommendation |
|---|---|
| PROGRAMN | 4.7 kΩ pull-up to VCCIO8 |
| INITN | 4.7 kΩ pull-up to VCCIO8 |
| DONE | 4.7 kΩ pull-up shown in the checklist figures |
| MCLK / CCLK | 510 Ω to 1 kΩ pull-up, plus a 22 to 80 Ω series resistor near the driving end |
| CFG[2:0] | 1 to 10 kΩ pull-up for 1, or tie to GND for 0; do not rely on the weak internal pull-ups |
| CSSPIN | 4.7 to 10 kΩ pull-up, close to the SPI flash |
| JTAG | 4.7 kΩ pull-ups on TDI, TMS, TDO to VCCIO8; 4.7 kΩ pull-down on TCK; route all four to a header with VCCIO8 and GND |

VCCIO8 powers the configuration and JTAG pins, so the SPI flash runs at the VCCIO8 voltage.

### 4.4 AMD 7 series and others

7 series configuration control pins (UG470 v1.17, Table 2-4), all in bank 0:

| Pin | Function | Connection |
|---|---|---|
| PROGRAM_B | active-low reset of the configuration logic; a low pulse clears the configuration and restarts it | pull-up of 4.7 kΩ or less to VCCO_0, optional push-button to GND; holding it low from power-on does not hold configuration off (use INIT_B for that) |
| INIT_B | open-drain status; driven low during reset, memory clearing or a configuration error; hold low at power-up to delay configuration | pull-up of 4.7 kΩ or less to VCCO_0 |
| DONE | open-drain; goes high when configuration completes | internal pull-up of about 10 kΩ; an external 330 Ω pull-up is optional |
| M[2:0] | configuration mode (for example 000 master serial, 111 slave serial) | tie to VCCO_0 or GND directly or through 1 kΩ or less; do not toggle them during or after configuration |
| CFGBVS | sets the I/O voltage of bank 0, and of banks 14 and 15 during configuration | tie to VCCO_0 when bank 0 runs at 2.5 or 3.3 V; tie to GND only when VCCO_0 is 1.8 V or lower; a wrong connection can damage the device |

Copy the configuration circuit of the vendor's evaluation board for the exact part and package.

### 4.5 Bitstream security

An SRAM FPGA's bitstream crosses the board on every power-up and can be copied from the flash. If the design must be protected:
- choose a family with bitstream encryption and authentication (Spartan UltraScale+ lists AES-GCM decryption, a PUF and post-quantum cryptography; MachXO3D adds security features that Diamond enables with an Encryption Pack), or
- use a non-volatile family whose bitstream never leaves the chip, and set its readback or security lock (check the family's security guide), and
- keep the JTAG header unpopulated or disable JTAG in production where the family allows it (common practice).

## 5. Power

### 5.1 Rails and sequencing

| Family | Core | Auxiliary / PLL | I/O | Sequence and ramp |
|---|---|---|---|---|
| iCE40 UltraPlus | VCC 1.14 to 1.26 V | VCCPLL 1.14 to 1.26 V (tie to VCC through an RC filter); VPP_2V5 2.30 to 3.46 V for master SPI or NVCM boot, 1.714 to 3.46 V for slave SPI, 2.30 to 3.00 V while programming NVCM | VCCIO_0, SPI_VCCIO1, VCCIO_2: 1.20 to 3.46 V | VCC and VCCPLL first; SPI_VCCIO1 after they pass 0.5 V; VPP_2V5 after all three pass 0.5 V; VCCIO_0 / VCCIO_2 any time after VCC passes 0.5 V. Ramp 0.6 to 10 V/ms. No power-down sequence |
| ECP5 / ECP5-5G | VCC 1.1 V (1.2 V on LFE5UM5G), ±5 % | VCCAUX 2.5 V ±5 %; SERDES VCCA, VCCHRX, VCCHTX 1.1 / 1.2 V, VCCAUXA 2.5 V | VCCIO 1.2 to 3.3 V per bank | VCCIO before or with VCC and VCCAUX, all monotonic. Power-on reset releases at VCC 0.9 V, VCCAUX 2.0 V, VCCIO8 0.95 V |
| MachXO2 | ZE / HE: 1.2 V core; HC: single 2.5 or 3.3 V | | | see the family data sheet |
| MachXO3 | E: 1.2 V core; C: 2.5 / 3.3 V | | | see the family data sheet |
| Gowin LittleBee | LV: 1.2 V core; UV: 2.5 to 3.3 V (GW1N-4 / -9) or 1.8 to 3.3 V (GW1N-1P5 / -2) through an internal regulator | | | see the family data sheet |
| AMD 7 series (Artix-7 figures from DS181) | VCCINT 1.00 V (0.95 to 1.05 V); 0.95 V on -1LI and 0.90 V on -2LE (0.9 V) parts | VCCAUX 1.80 V (1.71 to 1.89 V); VCCBRAM 1.00 V (0.95 V on -1LI) | VCCO per bank | power on VCCINT, VCCBRAM, VCCAUX, then VCCO, and off in reverse; rails with the same voltage may share one supply; do not configure before VCCINT is up |

iCE40 UltraPlus traps: all supply pins must be connected for normal operation. VPP_2V5 may sit at 1.8 V only in slave SPI mode and only if the design uses none of HFOSC, LFOSC or the RGB LED driver; otherwise it needs at least 2.30 V. A 3.3 V rail satisfies VPP_2V5 (2.30 to 3.46 V) in every boot mode except NVCM programming (2.30 to 3.00 V).

### 5.2 Power tree example (computed)

An iCE40UP5K on a 5 V USB supply. The tempting tree, a 3.3 V buck with a 1.2 V LDO hanging off it, breaks the data-sheet order: the 3.3 V rail (SPI_VCCIO1, VPP_2V5) is up before VCC. Build it the other way round:

1. A 1.2 V LDO from 5 V feeds VCC; VCCPLL hangs off VCC through the recommended RC filter.
2. The LDO's power-good output, or a voltage supervisor on the 1.2 V rail, enables the 3.3 V regulator (or a load switch after it). The 3.3 V rail feeds SPI_VCCIO1, the SPI flash, VCCIO_0 / VCCIO_2 and VPP_2V5.
3. The data sheet lists VPP_2V5 after SPI_VCCIO1 passes 0.5 V. Tying both to one rail makes them rise together; to follow the order to the letter, put VPP_2V5 behind its own load switch enabled from the 3.3 V rail.
4. Pick regulators or load switches whose output ramps between 0.6 and 10 V/ms.

LDO dissipation: P = (V_in − V_out) × I = (5.0 − 1.2) × 0.010 A = 38 mW at 10 mA core current, which is small. Check the core current for your design in the power estimator before relying on an LDO from 5 V.

### 5.3 Current and inrush

- Size each regulator for the peak during configuration and at maximum toggle rate, from the vendor power estimator (Lattice Power Calculator in Radiant / Diamond, AMD XPE or the Vivado power report, Altera's power estimator) with your clock rates and utilisation (common practice).
- SRAM FPGAs draw a burst at power-on and during configuration; a soft-start regulator with an undersized output capacitor can droop and restart the FPGA in a loop (common practice). Watch the rail with a scope on the first boards.
- Keep the rails monotonic: the ECP5 checklist requires it, and the iCE40 UltraPlus specifies its ramp-rate window.

## 6. I/O banks and voltages

- Every bank has its own VCCIO pin(s). All single-ended I/O in a bank use that voltage; a bank powered at 1.8 V cannot drive 3.3 V LVCMOS.
- iCE40 UltraPlus banks: VCCIO_0, SPI_VCCIO1 (the configuration bank) and VCCIO_2, each 1.20 to 3.46 V. LVCMOS33 needs 3.14 to 3.46 V, LVCMOS25 2.37 to 2.62 V and LVCMOS18 1.71 to 1.89 V.
- ECP5: VCCIO0 to VCCIO8 at 1.2 to 3.3 V; VCCIO8 is the configuration and JTAG bank; bank 4 exists only on the 85K device in the 756- and 554-ball packages.
- Spartan UltraScale+ power diagrams show 1.8 V banks; do not assume 3.3 V everywhere on newer families. Read the family's I/O guide for bank types and their voltage limits.
- Differential standards (LVDS, MIPI) work only on specific banks and pin pairs, often with a fixed VCCIO; place them in the pin planner first (common practice).
- Plan pins in the vendor tool before layout (clocks on clock-capable pins, configuration pins kept free, differential pairs on true pairs) and keep the pin file in version control.
- Leave unused pins unconnected or with the tool's default weak pull; do not tie them straight to a rail, because a later design change may drive them (common practice).
- 5 V signals need a translator or a divider for inputs (`electronics-fundamentals/references/digital-interfaces.md` section 14).

## 7. Clocking

- Feed the main clock from an oscillator module into a dedicated clock input; that pin reaches the global clock buffers with low skew. Many FPGAs have no crystal amplifier, so a bare crystal does not work (common practice: check the family's clocking guide).
- Use the PLL to make other frequencies: the iCE40 UltraPlus has one PLL plus internal 48 MHz (HFOSC) and 10 kHz (LFOSC) oscillators; iCE40 LP / HX parts have 0 to 2 PLLs depending on package. IceStorm's `icepll` tool computes iCE40 PLL settings.
- Keep the design in as few clock domains as possible. Cross domains with a two-flip-flop synchronizer for single bits, a handshake for slow multi-bit values and an asynchronous FIFO for data streams (common practice).
- Constrain every clock (an SDC or vendor constraint file, or `--freq` in nextpnr) and read the timing report: the achieved Fmax must exceed the target with margin.
- Synchronize the reset release to each clock domain; assert asynchronously if you must, release synchronously (common practice).

Worked example (computed): a 1 Hz LED blink from a 12 MHz clock needs a counter that wraps at 6 000 000 for each half-period. 2^22 = 4 194 304 is too small and 2^23 = 8 388 608 is enough, so the counter needs 23 bits.

## 8. PCB notes

- Decoupling: use the vendor checklist. ECP5 asks for 3 × 10 µF plus 100 nF per pin on VCC; a 120 Ω ferrite bead, 10 µF and 100 nF per pin on VCCAUX and the SERDES rails; 10 µF plus 100 nF per pin on each VCCIO (1 µF allowed on unused banks); X5R / X7R parts with a voltage rating at least 80 % above the rail. Place the 100 nF parts at the pins.
- iCE40 UltraPlus: fit the RC filter between VCC and VCCPLL that the data sheet recommends.
- Packages and layers (common practice): QFN and TQFP FPGAs (iCE40UP5K SG48, MachXO2 TQFP, Gowin QN48 / QN88) route on 2 to 4 layers; 0.8 mm and 1.0 mm pitch BGAs with 256 to 381 balls usually need 6 layers with dog-bone fanout; 0.5 mm pitch csBGA and WLCSP need via-in-pad or HDI. Check JLCPCB via and pad limits in `pcb-design/references/jlcpcb-dfm-assembly.md` before choosing a fine-pitch package.
- BGA fanout (common practice): break out the outer two rows on the top layer, the next rows through vias to inner signal layers; dedicate solid planes for GND and the core rail; place decoupling on the bottom side under the BGA when the via pattern allows.
- Keep the configuration flash and its clock trace short; add the series resistor on the clock (ECP5: 22 to 80 Ω near the driver).
- Bring JTAG to a header with the bank's VCCIO and GND, and the FPGA's reset or program pin to a test point or the host MCU.
- Ground the exposed pad of QFN packages with a via array, as for any QFN.
- General stackup, return-path and via rules: `pcb-design/references/stackups-and-routing.md`.

## 9. MCU and FPGA together

### 9.1 Partitioning

| Put on the MCU | Put on the FPGA |
|---|---|
| Wi-Fi / BLE / Ethernet stacks, TLS, MQTT | many identical channels (PWM, encoders, step / direction, UARTs) |
| user interface, menus, display text | pixel streams, LED matrices, camera capture |
| file systems, logging, OTA updates | cycle-exact sequencing, triggers, timestamps |
| slow control loops and supervision | fast control loops and protection that must not wait for firmware |
| loading the FPGA bitstream (optional) | protocol bridges and custom serial links |

Give the FPGA a register map (control, status, counters, FIFOs) and treat it as a peripheral of the MCU. Add an interrupt line from the FPGA to the MCU, and let the MCU own the FPGA's reset or program pin (CRESET_B on iCE40, PROGRAMN on ECP5) so firmware can reload it.

### 9.2 Interfaces

| Link | Width | Typical use | Notes |
|---|---|---|---|
| SPI | 1 data line each way | register access, moderate data | simplest; FPGA as SPI slave; sample SCK in the FPGA clock domain (oversample) or run the slave logic on SCK with a CDC to the system clock (common practice) |
| Quad SPI | 4 | faster bulk transfer | MCUs with an octal / quad SPI controller can map the FPGA like a memory (common practice) |
| Parallel bus (STM32 FMC / FSMC) | 8 or 16 | high-rate data, memory-mapped registers | configure the FMC in SRAM mode; synchronize asynchronous strobes in the FPGA, or use the FMC clock in synchronous mode (common practice) |
| UART | 1 | debug, low-rate commands | easiest to bring up |
| I2C | 2 | slow configuration | the FPGA must implement clock stretching or answer in time |

Throughput example (computed): SPI at 20 MHz with an 8-bit address and a 32-bit data word moves 40 bits per transaction, so at most 20 000 000 / 40 = 500 000 transactions/s, or 2 MB/s of payload, before chip-select gaps and firmware overhead. A 16-bit FMC bus at an effective 10 million transfers per second moves 20 MB/s.

### 9.3 Loading the FPGA from the MCU

For iCE40 slave SPI: the MCU drives CRESET_B low, holds SPI_SS low while it releases CRESET_B high (the iCE40 enters slave SPI mode when CRESET_B returns high with SPI_SS low; SPI_SS has an internal pull-up, so Lattice suggests an optional 10 kΩ pull-down where slave mode must be certain at power-up, per iCE40 Programming and Configuration FPGA-TN-02001), clocks the bitstream into the SPI port, and checks CDONE. Store the bitstream in the MCU's flash or file system and update it with the MCU firmware OTA. This removes one flash chip and keeps FPGA and firmware versions in step. Hold FPGA-driven loads safe with pull resistors because the FPGA pins float until configuration ends.

### 9.4 One chip instead of two

When the MCU's only job is to feed the FPGA, use an FPGA with a hard processor (Gowin GW1NS(R)-4C Cortex-M3, GW5AS-25 Cortex-M4, GW5AS / GW5AST-138 RISC-V; Efinix Ti165 / Ti240 / Ti375 quad RV32; PolarFire SoC; Zynq) or a soft core (section 10). A radio still needs an MCU or a module.

## 10. Soft RISC-V cores and SoC builders

| Core | Language | ISA | Size and speed (as stated by the project) | Licence |
|---|---|---|---|---|
| PicoRV32 | Verilog | RV32E / I / IC / IM / IMC | about 750 to 2,000 LUTs and 250 to 450 MHz on Xilinx 7 series; average CPI about 4; 0.516 DMIPS/MHz | ISC |
| VexRiscv | SpinalHDL, generates Verilog | RV32I[M][A][F[D]][C]; Linux-capable configuration with MMU | small RV32I: 504 LUTs, 243 MHz on Artix-7 (1,130 LCs, 92 MHz on iCE40); full RV32IM: 1,840 LUTs, 199 MHz, 1.21 DMIPS/MHz; up to 1.44 DMIPS/MHz | MIT |
| NEORV32 | VHDL (all-Verilog version by auto-conversion) | RV32I / E plus many extensions (M, A, C, B, U, Zb*, debug) | rv32imc on Cyclone IV E: about 2,300 LUTs, 1,000 FFs, up to 130 MHz, 0.95 CoreMark/MHz; tested on AMD, Intel, Lattice, Microchip, Gowin and Cologne Chip parts; release v1.13.2 (16 June 2026) | BSD-3-Clause |
| LiteX (SoC builder) | Python / Migen | supports VexRiscv, Rocket, LM32, Mor1kx, PicoRV32, BlackParrot (the README list) | adds LiteDRAM, LiteEth, LitePCIe, LiteSDCard, LiteSPI, LiteScope and Wishbone / AXI buses | BSD 2-Clause |

Vendor options: Altera offers Nios V (listed as MAX 10 IP). Use a vendor core when you need its IP integration and support.

Fit check (computed from the figures above): a small VexRiscv (1,130 LCs) uses about 21 % of an iCE40UP5K's 5,280 LUTs, leaving room for a UART, an SPI flash interface and custom peripherals; the UP5K's 128 KB of SPRAM (1,024 kbit) holds the program and data. A full RV32IM VexRiscv or NEORV32 with caches belongs on an ECP5, Artix-7 or Gowin GW5A part.

## 11. HDL workflow

### 11.1 Languages

- Verilog (2005) is the common denominator: every tool reads it, including Yosys.
- SystemVerilog adds interfaces, structs and assertions. Vendor tools support it widely; Yosys reads part of it natively (common practice) and more through the slang plugin shipped in OSS CAD Suite.
- VHDL is strongly typed. The open flow reads it through GHDL and its Yosys plugin (OSS CAD Suite ships GHDL on linux-x64 and darwin-arm64).
- Amaranth is a Python-embedded HDL with its own simulator and build system for Altera, Gowin, Lattice, QuickLogic, SiliconBlue and Xilinx platforms; its documentation lists 0.6.0 as unreleased (October 2026). Migen is the Python HDL under LiteX.

### 11.2 Simulation and formal verification

| Tool | Use |
|---|---|
| Icarus Verilog (`iverilog`) | event-driven Verilog simulation; quick to start, slower on big designs |
| Verilator | compiles Verilog / SystemVerilog to C++; fast cycle-based simulation of large designs |
| GHDL | VHDL simulation |
| cocotb | Python testbenches driving Icarus, Verilator or GHDL |
| GTKWave, Surfer | waveform viewers |
| SymbiYosys (`sby`) | formal property checking (bounded model check, prove, cover) with solvers such as Yices 2, Boolector, Z3 and Bitwuzla |

All of these ship in OSS CAD Suite.

Workflow:
1. Write one module and a self-checking testbench that prints pass or fail.
2. Add formal properties for state machines, FIFOs and arbiters (no overflow, no illegal state, handshake rules) and run `sby` in prove mode.
3. Synthesize; read utilisation and the timing report.
4. Constrain pins and clocks, build and program.
5. Debug in hardware with an on-chip logic analyser (Vivado ILA, LiteScope, vendor equivalents) or by routing internal signals to spare pins for a logic analyser.

### 11.3 Example: PWM channel with a cocotb test

```verilog
// pwm.v: one PWM channel, period 2^WIDTH clocks, duty = compare value
module pwm #(parameter WIDTH = 10) (
    input  wire             clk,
    input  wire             rst,
    input  wire [WIDTH-1:0] duty,
    output reg              out
);
    reg [WIDTH-1:0] cnt;
    always @(posedge clk) begin
        if (rst) begin
            cnt <= 0;
            out <= 1'b0;
        end else begin
            cnt <= cnt + 1'b1;
            out <= (cnt < duty);
        end
    end
endmodule
```

```python
# test_pwm.py: run with Icarus through cocotb's Makefile flow or runner; variable names
# for the top level and test module changed in cocotb 2.0, so follow the docs for your version.
import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, ClockCycles

@cocotb.test()
async def duty_quarter(dut):
    cocotb.start_soon(Clock(dut.clk, 20, "ns").start())   # 50 MHz
    dut.rst.value = 1
    dut.duty.value = 256                       # 256 / 1024 = 25 %
    await ClockCycles(dut.clk, 2)
    dut.rst.value = 0
    await ClockCycles(dut.clk, 1024)           # skip one period
    high = 0
    for _ in range(1024):
        await RisingEdge(dut.clk)
        high += int(dut.out.value)
    assert abs(high - 256) <= 1, f"high for {high} of 1024 clocks"
```

### 11.4 Coding rules (common practice)

Beyond the synchronous-design rules in Quick rules: register outputs that leave the chip, assign every combinational output in every branch (no latches), size counters with a formula (section 7) and keep pin and clock constraints under version control next to the HDL.

## 12. CPLDs and instant-on PLDs

A CPLD-class part is non-volatile and live within milliseconds of power-up (about 1 ms for MachXO2 / MachXO3, under 10 ms for MAX 10), which makes it the right place for reset and power sequencing, address decoding, level adaptation between buses, and simple state machines that must work before any processor starts.

| Part | Status and notes |
|---|---|
| Lattice MachXO2 / MachXO3 | listed, Diamond free licence; 256 to 9,400 LUTs; boot in about 1 ms; MachXO2 HC and MachXO3 C variants run from a single 2.5 or 3.3 V rail; user flash for settings. The default choice for new CPLD sockets. |
| Lattice MachXO4 / MachXO5-NX | newer control and security PLDs in Radiant |
| Gowin LittleBee GW1N | flash-based, UV variants run from 2.5 to 3.3 V; QFN packages; open flow via Apicula on supported parts |
| Altera MAX 10 | on-die flash, under 10 ms configuration, ADC; positioned by Altera for board bring-up control |
| Altera MAX II / MAX V | status not verified in October 2026; check Altera's product pages before designing in |
| Microchip ATF1502AS / ATF1504AS / ATF1508AS | classic 5 V CPLDs with 32 / 64 / 128 macrocells; the ATF1504AS and ATF1508AS pages list in-system programming (Microchip product pages). Confirm status and tool support (WinCUPL, ProChip Designer) before use (unverified: the product pages show neither and Microchip's PDFs are blocked by robots.txt) |

Prefer a MachXO2 / MachXO3 or a LittleBee part for new designs: current tools and single-rail options. Use a 5 V CPLD only to maintain an existing design, after confirming the part is still orderable.

## 13. Beginner path

1. Buy an iCE40UP5K board with a built-in programmer. The iCEBreaker has an iCE40UP5K-SG48, an FT2232H programmer (compatible with iCEstick-style programming), a 12 MHz oscillator shared with the FPGA, a 128 Mbit W25Q128JV flash, PMOD connectors, buttons and LEDs; its design files moved from GitHub to Codeberg in 2026. A Gowin alternative is the Sipeed Tang Nano 9K: GW1NR-LV9QN88PC6/I5 (8,640 LUT4), 27 MHz oscillator, 64 Mbit PSRAM, 32 Mbit flash, HDMI connector and a BL702 USB-JTAG / USB-UART bridge, supported by Apicula.
2. Install OSS CAD Suite and build a blinky with the commands in `microcontrollers/references/fpga-families-and-toolchains.md` section 3.2 (use the board's pin constraint file from its documentation).
3. Simulate before you program: write a testbench for the blinky counter and for a PWM channel (section 11.3).
4. Build a UART transmitter, check it in simulation, then decode it with a logic analyser (`embedded-mentor` assignment A34 walks through it).
5. Make the FPGA an SPI slave with a small register file and drive it from an ESP32 or RP2040 (section 9).
6. Add formal checks with SymbiYosys to your FIFO or state machine.
7. Put a soft core on it (LiteX with VexRiscv, or NEORV32). Move to an ECP5 or Gowin GW5A board, and to the vendor tool, when you need DDR, transceivers, vendor IP or signed-off timing.

## 14. Corrections to common advice

| Common advice | Correction |
|---|---|
| "Vivado WebPACK is free." | Since 2026.1 the free tier is BASIC: a $0 annual subscription with a 50K-instance simulation limit, one ILA with 5 probes and always-on telemetry. |
| "The iCE40's 2.5 V pin is only for programming NVCM." | VPP_2V5 must be powered in normal operation; 1.8 V is allowed only in slave SPI mode without HFOSC, LFOSC or the RGB driver. |
| "Small FPGAs do not care about power sequencing." | The iCE40 UltraPlus has a defined order and a 0.6 to 10 V/ms ramp window; the ECP5 wants VCCIO up before or with VCC and VCCAUX. |
| "Diamond covers all Lattice parts." | iCE40 LP / HX use iCEcube2, iCE40 UltraPlus and the Nexus families use Radiant; Diamond covers ECP5 and MachXO2 / 3. |
| "ECP5 is free in Diamond." | The free licence covers ECP5U only; ECP5UM / UM5G (SERDES) need a subscription. The open flow (Trellis) supports ECP5. |
| "IceStorm supports every iCE40." | LP / HX and UltraPlus are supported; LM, Ultra and UltraLite are not. |
| "Use nextpnr-gowin for Tang Nano boards." | The Apicula flow now uses nextpnr-himbaechel. |
| "nextpnr supports Xilinx and Intel." | 7 series (Project X-Ray) and Cyclone V (Mistral) are experimental. |
| "An FPGA is always faster than an MCU." | For sequential control code an MCU is simpler and often fast enough; the FPGA wins on parallelism, latency and determinism. |

## Sources

- Lattice, iCE40 UltraPlus product page, https://www.latticesemi.com/Products/FPGAandCPLD/iCE40UltraPlus (densities, SPRAM, DSP, hard IP, oscillators, packages, tools).
- Lattice, iCE40 UltraPlus Family Data Sheet FPGA-DS-02008-2.4 (February 2025), https://www.latticesemi.com/view_document?document_id=51968 (Table 4.2 supply ranges, section 4.5 power-up sequence and ramp rate, VPP_2V5 note, CRESET_B / CDONE timing, configuration modes, I/O standards).
- Lattice, iCE40 LP/HX product page, https://www.latticesemi.com/Products/FPGAandCPLD/iCE40 (densities, PLLs per package, NVCM, iCEcube2, LM discontinued).
- Lattice, ECP5 / ECP5-5G product page, https://www.latticesemi.com/Products/FPGAandCPLD/ECP5 (LUT counts, SERDES rates, multipliers, document links).
- Lattice, ECP5 and ECP5-5G Hardware Checklist FPGA-TN-02038-2.1 (September 2025), https://www.latticesemi.com/view_document?document_id=50482 (rails, sequencing, POR thresholds, decoupling, configuration and JTAG resistors).
- Lattice, MachXO2 product page, https://www.latticesemi.com/Products/FPGAandCPLD/MachXO2 (densities, user flash, supply variants, boot time).
- Lattice, MachXO3 product page, https://www.latticesemi.com/Products/FPGAandCPLD/MachXO3 (variants, densities, supply options, boot).
- Gowin, LittleBee family page, https://www.gowinsemi.com/en/product/littlebee_fpga/ (LUT range, flash, PSRAM, hard cores, LV / UV / ZV supplies, EOL package mark).
- AMD, Spartan-7 product page, https://www.amd.com/en/products/adaptive-socs-and-fpgas/fpga/spartan-7.html (device range, 28 nm, 7 series support through 2040).
- AMD, Artix-7 product page, https://www.amd.com/en/products/adaptive-socs-and-fpgas/fpga/artix-7.html (device range, logic cells, I/O, DSP, GTP transceivers, support through 2040).
- AMD, 7 Series FPGAs Configuration User Guide UG470 v1.17 (December 2023), https://docs.amd.com/v/u/en-US/ug470_7Series_Config (Table 2-4 configuration control pins, resistor values, CFGBVS rule).
- AMD, Artix-7 FPGAs Data Sheet: DC and AC Switching Characteristics DS181 v1.27.1 (July 2024), https://docs.amd.com/v/u/en-US/ds181_Artix_7_Data_Sheet (Table 2 recommended operating conditions, power-on/off sequencing).
- Lattice, iCE40 Programming and Configuration FPGA-TN-02001-3.5 (August 2026), https://www.latticesemi.com/view_document?document_id=46502 (NVCM one-time programmable, SPI_SS sampling at CRESET_B release, slave SPI entry, SPI_SS pull-up and optional pull-down).
- Altera, MAX 10 product page, https://www.altera.com/products/fpga/max/10 (on-die flash, configuration time, ADC, Nios V, Quartus 25.1 editions).
- Intel (Altera), MAX 10 Power Management User Guide, overview, https://www.intel.com/content/www/us/en/docs/programmable/683400/18-0/power-management-overview.html (single-supply 3.0 / 3.3 V, dual-supply 1.2 V and 2.5 V).
- Intel (Altera), MAX 10 Power Management User Guide, comparison of the power supply device options, https://www.intel.com/content/www/us/en/docs/programmable/683400/18-0/comparison-of-the-power-supply-device.html (performance and power differences, VCCIO regulators).
- Microchip, PolarFire FPGA page, https://www.microchip.com/en-us/products/fpgas-and-plds/fpgas/polarfire-fpgas (Libero SoC PolarFire Design Suite link).
- Microchip, IGLOO2 M2GL010 product page, https://www.microchip.com/en-us/product/M2GL010 (flash FPGA).
- Microchip, SmartFusion2 M2S010 product page, https://www.microchip.com/en-us/product/M2S010 (flash FPGA).
- Microchip, PolarFire SoC MPFS095T product page, https://www.microchip.com/en-us/product/MPFS095T (RISC-V CPU cluster on PolarFire fabric).
- Microchip, ATF1502AS product page, https://www.microchip.com/en-us/product/ATF1502AS (32 macrocells, 5 V).
- Microchip, ATF1504AS product page, https://www.microchip.com/en-us/product/ATF1504AS (64 macrocells, 5 V, ISP).
- Microchip, ATF1508AS product page, https://www.microchip.com/en-us/product/ATF1508AS (128 macrocells, 5 V, ISP).
- PicoRV32 README, https://github.com/YosysHQ/picorv32 (ISA options, size, fmax, CPI, licence).
- VexRiscv README, https://github.com/SpinalHDL/VexRiscv (ISA, configurations, DMIPS and LUT figures, licence).
- NEORV32 README, https://github.com/stnolting/neorv32 (ISA, platform independence, resource figures, release, licence).
- LiteX README, https://github.com/enjoy-digital/litex (SoC builder, supported CPUs, cores, licence).
- Amaranth documentation, https://amaranth-lang.org/docs/amaranth/latest/ (components, platforms, 0.6.0 unreleased).
- iCEBreaker README (Codeberg), https://codeberg.org/icebreaker-fpga/icebreaker (board parts and toolchain), and the archived GitHub repository notice, https://github.com/icebreaker-fpga/icebreaker (move to Codeberg).
- Sipeed, Tang Nano 9K wiki, https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K.html (FPGA part, LUT4 count, memory, clock, BL702 debugger).
