# FPGA families and toolchains

Use this file to pick an FPGA family and its toolchain: Lattice (iCE40, ECP5, MachXO, Nexus), Gowin (LittleBee, Arora), AMD (Spartan, Artix), Altera (MAX 10, Cyclone), Microchip (PolarFire, IGLOO2, SmartFusion2) and Efinix parts with their status in October 2026, the vendor tools and their licences, the open-source flow (Yosys, nextpnr, IceStorm, Apicula, OSS CAD Suite) and Gowin with Apicula. FPGA versus CPLD versus MCU, configuration, power, I/O banks, clocking, PCB notes, MCU and FPGA together, soft cores, the HDL workflow, CPLDs and a beginner path are in `microcontrollers/references/fpga-and-cpld.md`. Sections keep their numbers from that file.

## Quick rules

- For a first design or a small job, use a Lattice iCE40 UltraPlus (UP5K) or a Gowin LittleBee (GW1N) part: QFN packages, few rails, open-source toolchains.
- Pick the family by package and toolchain as much as by logic size. A QFN-48 iCE40UP5K fits a 2- or 4-layer board; a 381-ball BGA ECP5 needs about 6 layers (common practice).
- Treat Vivado as a subscription since 2026.1: the free BASIC tier is a $0 annual licence with limits and always-on telemetry.
- Check the vendor's status page for the exact part before ordering; vendors often keep NRND or EOL marks off the family landing pages.

## 2. Families and status (October 2026)

Status words below come from vendor pages read in October 2026. Where a page gives no explicit status, the entry says "listed" (orderable, no NRND or EOL mark found). Always check the exact part number on the vendor's lifecycle or PCN pages before committing.

### 2.1 Lattice

| Family | Logic | Non-volatile | Notable | Tool | Open flow | Status |
|---|---|---|---|---|---|---|
| iCE40 LP / HX | 384 to 7,680 LUTs (LP384 to HX8K) | NVCM | 0 to 2 PLLs depending on package | iCEcube2 | yes (IceStorm, nextpnr-ice40) | listed; iCE40 LM discontinued |
| iCE40 UltraPlus | UP3K 2,800, UP5K 5,280 LUTs | NVCM | 1,024 kbit SPRAM, 4 / 8 DSP (16 × 16 MAC), 2 I2C + 2 SPI hard cores, 48 MHz and 10 kHz oscillators, 1 PLL, three 24 mA LED drivers | Radiant (free licence), iCEcube2 | yes (IceStorm supports DSP, oscillators, RGB, SPRAM) | listed |
| ECP5 / ECP5-5G | 12K to 84K LUTs | no (SRAM, SPI flash) | SERDES up to 3.2 Gbps (ECP5UM) or 5 Gbps (ECP5UM5G); 28 to 156 18 × 18 multipliers | Diamond | yes (Project Trellis, nextpnr-ecp5) | listed |
| CrossLink-NX, Certus-NX, CertusPro-NX, Certus-N2 | Nexus platform, mid-range | no | see the Radiant device list | Radiant | Project Oxide, experimental in nextpnr | listed |
| MachXO2 | 256 to 6,864 LUT4s | flash, boot under 1 ms | up to 256 kbit user flash; ZE / HE 1.2 V core, HC 2.5 / 3.3 V single supply | Diamond (free licence) | MachXO2 experimental in nextpnr | listed |
| MachXO3 (L / LF / D) | 640 to 9,400 LUTs | L: NVCM; LF: flash with user flash; D: security | 1 ms boot, dual boot, 1.2 V (E) or 2.5 / 3.3 V (C) core options | Diamond | no | listed |
| MachXO4, MachXO5-NX, Avant | control / security PLDs and mid-range | see data sheets | newer families | Radiant | no | listed |

Notes:
- Diamond 3.14 (16 October 2024, with an ECP5U patch dated 3 April 2025) is the current Diamond release. Its free licence covers non-SERDES devices (ECP5U, MachXO2, MachXO3, CrossLink and older); ECP5UM and ECP5UM5G need a subscription.
- Radiant 2026.1.1 (8 October 2026) supports iCE40 UltraPlus, CrossLink-NX, Certus-NX, CertusPro-NX, Certus-N2, MachXO4, MachXO5-NX and Avant. The free licence marks some parts (CertusPro-NX, Certus-N2, CrossLinkU-NX, larger MachXO5-NX, Avant-E) as evaluation mode with time-limited bitstreams or place-and-route only; check the device list on the Radiant page before you choose.
- iCE40 UltraPlus packages: 30-ball WLCSP (both densities) and 48-pin QFN, 7 × 7 mm, 0.5 mm pitch (UP5K only, 39 I/O including dedicated inputs).

### 2.2 Gowin

| Family | Logic (LUT4) | Notable | Supply | Status |
|---|---|---|---|---|
| LittleBee GW1N / GW1NR / GW1NS / GW1NSR / GW1NZ | 1,152 (GW1NZ-1) to 8,640 (GW1N-9) | flash-based, non-volatile; user flash 64 to 608 kbit; GW1NR adds 32 to 128 Mbit PSRAM (or SDR SDRAM in QN88); GW1NS(R)-4C has a Cortex-M3; GW1NRF adds a BLE 5.0 radio | LV 1.2 V core; UV options 2.5 to 3.3 V (GW1N-4 / -9, GW1NR-4 / -9) or 1.8 to 3.3 V (GW1N-1P5 / -2); GW1NZ ZV 0.9 / 1.0 V | listed; only one package (GW1N-2 LQ144F) marked EOL |
| Arora GW2A / GW2AR | mid-range | Tang Nano 20K (GW2AR-18) and Tang Primer 20K (GW2A-18) boards | per datasheet | listed |
| Arora V GW5A / GW5AT / GW5AR / GW5AS / GW5AST / GW5ART | 15,120 to 138,240 | transceivers 270 Mbps to 12.5 Gbps on GW5AT / AST / ART; MIPI D-PHY (and C-PHY on some) hard cores; RISC-V AE350 on GW5AS-138 / GW5AST-138, Cortex-M4 on GW5AS-25; AEC-Q100 grade 1 parts | per datasheet | listed |

Tools: Gowin EDA comes in Standard and Education editions; the download needs a Gowin account and the Standard edition a licence request (the version number was not visible without login). The open flow (section 3.3) uses Project Apicula with nextpnr-himbaechel and supports the boards listed there.

### 2.3 AMD (Xilinx)

| Family | Range | Process | Notable | Status |
|---|---|---|---|---|
| Spartan-7 | XC7S6 to XC7S100: 6,000 to 102,400 logic cells, 100 to 400 I/O | 28 nm | no transceivers; low cost | AMD extends 7 series support through 2040 |
| Artix-7 | XC7A12T to XC7A200T: 12,800 to 215,360 logic cells, 150 to 500 I/O, 40 to 740 DSP slices | 28 nm | cost-optimized; GTP transceivers at 6.6 Gb/s (2 to 16 per device); common on teaching boards (common practice) | as Spartan-7 |
| Spartan UltraScale+ | SU10P to SU200P: 11K to 219K system logic cells, 262 to 572 I/O, 24 to 384 DSP | 16 nm FinFET | 0 to 8 transceivers (up to 16.3 Gb/s), PCIe Gen4 on SU45P and larger, LPDDR4X / LPDDR5 controllers on SU65P and larger, post-quantum cryptography, PUF, AES-GCM | "over 15 years" lifecycle; UltraScale+ supported through 2045 |

Vivado 2026.1 (June 2026) moved to five licence tiers (BASIC, CORE, PRO, ENTERPRISE, GOLD) with one installer. BASIC is free as an annual node-locked subscription and covers all Spartan-7, Artix-7, Kintex-7, Zynq-7000, Spartan UltraScale+ and Artix UltraScale+ devices. BASIC limits simulation to 50K design instances, allows one ILA core with up to 5 probes, and keeps tool telemetry on. BASIC and CORE licences do not unlock pre-2026.1 releases; keep your old licence file if you maintain older projects. Older families (Spartan-6 and earlier) need the legacy ISE tools (common practice); do not start new designs on them. The open flow for 7 series (Project X-Ray in nextpnr) is experimental.

### 2.4 Altera

| Family | Notable | Tool |
|---|---|---|
| MAX 10 | on-die flash, configuration in under 10 ms, "first usable device on a system board" for bring-up control, integrated ADC, Nios V soft processor | Quartus Prime Lite 25.1 (free) or Standard 25.1 |
| Cyclone 10 LP, Cyclone V | low-cost SRAM FPGAs with external configuration | Quartus Prime Lite (the Altera page names MAX 10, Cyclone 10 and Cyclone V as Lite devices) |
| Agilex 3 / 5 / 7 / 9, Stratix 10 | current mid-range and high-end | Quartus Prime Pro 26.1.1 |

MAX 10 is offered in single-supply devices, which take one external 3.0 V or 3.3 V supply and regulate it internally, and dual-supply devices, which take 1.2 V and 2.5 V for core, periphery, PLL and ADC. Single-supply parts have lower core and I/O performance; dual-supply parts save power when fed from switching regulators. A VCCIO different from the core supply needs its own regulator (MAX 10 Power Management User Guide). The open flow (Mistral, Cyclone V) is experimental in nextpnr.

### 2.5 Microchip

PolarFire, PolarFire SoC (PolarFire fabric with a deterministic, coherent RISC-V CPU cluster), IGLOO2 and SmartFusion2 are Microchip's FPGA families; they are designed with the Libero SoC suite (the PolarFire page links the "Libero SoC PolarFire Design Suite"). Microchip's IGLOO2 and SmartFusion2 product pages call them flash FPGAs, so they configure from on-chip memory without external flash. Confirm the same for the PolarFire part you pick, and read device ranges, licence tiers and lifecycle status on the product pages and the Libero licensing page before choosing (unverified: Microchip's pages show only a summary and its PDFs are blocked by robots.txt).

### 2.6 Efinix

| Family | Range | Process | Notable | Status |
|---|---|---|---|---|
| Trion | T4 (3,888 LEs) to T120 (about 112K LEs) | 40 nm | LVDS on T8 and larger, MIPI D-PHY with CSI-2 on T13 and larger, DDR3 / LPDDR3 / LPDDR2 controller on T20 and larger | "all devices shipping in production volumes"; support intended until at least 2045 |
| Titanium | Ti35 (36,176 LEs) to Ti375 (370,137 LEs); transceiver models up to Ti2000 | 16 nm | MIPI D-PHY on all; LPDDR4 / 4x on Ti90 and larger; hardened quad-core RV32 on Ti165, Ti240, Ti375; PCIe Gen4 on transceiver models | Ti35 to Ti180 in production volumes; support intended until at least 2045 |

Design tool: Efinity (licence terms not verified).

## 3. Toolchains

### 3.1 Vendor tools (October 2026)

| Tool | Version seen | Licence | Families |
|---|---|---|---|
| Lattice Radiant | 2026.1.1 (8 October 2026) | free annual licence for many devices; subscription for others | iCE40 UltraPlus, Nexus families, MachXO4 / 5, Avant |
| Lattice Diamond | 3.14 (16 October 2024) | free annual licence for non-SERDES devices | ECP5, MachXO2 / 3, CrossLink, older |
| Lattice iCEcube2 | not checked | not checked | iCE40 LP / HX (and UltraPlus) |
| Gowin EDA | not visible without login | Education edition and licensed Standard edition | all Gowin families |
| AMD Vivado | 2026.1 | BASIC tier free (annual) | 7 series, UltraScale+ (see 2.3) |
| Altera Quartus Prime | Pro 26.1.1; Lite and Standard 25.1 | Lite free; Standard and Pro paid | Lite: MAX 10, Cyclone 10, Cyclone V |
| Microchip Libero SoC | not verified | not verified | PolarFire, IGLOO2, SmartFusion2 |
| Efinix Efinity | not verified | not verified | Trion, Titanium |

Vendor tools add timing-driven IP (DDR controllers, transceivers, MIPI), power estimators and logic analyser cores; use them when a design needs that IP or a signed-off timing report.

### 3.2 The open-source flow

The open flow is Yosys (synthesis) → nextpnr (place and route) → a bitstream packer → a programmer. YosysHQ's OSS CAD Suite bundles all of it as nightly builds (a release dated 27 July 2026 was current when checked) for linux-x64, linux-arm64 (Raspberry Pi 4 / 5 with a 64-bit OS), macOS 13+ on Apple silicon and Intel (Intel builds to stop soon) and Windows 10 / 11 (the project recommends WSL with the Linux build).

| Target | Synthesis | Place and route | Pack | Program | Status in nextpnr |
|---|---|---|---|---|---|
| iCE40 LP / HX / UltraPlus | `synth_ice40` | `nextpnr-ice40` | `icepack` (IceStorm) | `iceprog` (FTDI), openFPGALoader | supported (IceStorm does not cover LM, Ultra, UltraLite) |
| ECP5 | `synth_ecp5` | `nextpnr-ecp5` | `ecppack` (Trellis) | openFPGALoader, `ecpprog`, `fujprog` | supported |
| Gowin LittleBee, Arora V | `synth_gowin` | `nextpnr-himbaechel` | `gowin_pack` (Apicula) | openFPGALoader | supported (via himbaechel) |
| Lattice Nexus | `synth_nexus` | `nextpnr-nexus` | Project Oxide | openFPGALoader | experimental build option |
| MachXO2 | `synth_machxo2` (common practice) | `nextpnr-machxo2` | Trellis | openFPGALoader | experimental |
| Xilinx 7 series | `synth_xilinx` | nextpnr with Project X-Ray | X-Ray tools | openFPGALoader | experimental |
| Cyclone V | `synth_intel_alm` (common practice) | Mistral | Mistral | openFPGALoader | experimental |

iCE40 UltraPlus build (QFN-48 package):

```sh
yosys -p "synth_ice40 -top top -json top.json" top.v
nextpnr-ice40 --up5k --package sg48 --pcf top.pcf --json top.json --asc top.asc
icepack top.asc top.bin
iceprog top.bin            # writes the board's SPI flash through the FTDI bridge
```

ECP5 build (25K device in the 381-ball package):

```sh
yosys -p "synth_ecp5 -top top -json top.json" top.v
nextpnr-ecp5 --25k --package CABGA381 --lpf top.lpf --json top.json --textcfg top.config
ecppack top.config top.bit
openFPGALoader -b <board> top.bit
```

### 3.3 Gowin with Apicula

Apicula documents the Gowin bitstream format and generates bitstreams in Python (`pip install apycula`). The README lists these supported boards and parts: Sipeed Tang Nano (GW1N-LV1QN48C6/I5), Tang Nano 1K (GW1NZ-LV1QN48C6/I5), Tang Nano 4K (GW1NSR-LV4CQN48PC7/I6), Tang Nano 9K (GW1NR-LV9QN88PC6/I5), Tang Nano 20K (GW2AR-LV18QN88C8/I7), Tang Primer 20K (GW2A-LV18PG256C8/I7), Trenz TEC0117, Seeed RUNBER and an szfpga board. Devices with a "C" suffix need the family passed to nextpnr and to the packer:

```sh
yosys -p "read_verilog blinky.v; synth_gowin -json blinky.json"
nextpnr-himbaechel --json blinky.json --write pnr.json \
    --device GW1NR-LV9QN88PC6/I5 --vopt family=GW1N-9C --vopt cst=tangnano9k.cst
gowin_pack -d GW1N-9C -o pack.fs pnr.json
openFPGALoader -b tangnano9k pack.fs
```

`nextpnr-himbaechel` replaces the older `nextpnr-gowin`. For boards not on the list (Tang Primer 25K, Tang Mega), use Gowin EDA.

## Sources

- Lattice, iCE40 UltraPlus product page, https://www.latticesemi.com/Products/FPGAandCPLD/iCE40UltraPlus (densities, SPRAM, DSP, hard IP, oscillators, packages, tools).
- Lattice, iCE40 LP/HX product page, https://www.latticesemi.com/Products/FPGAandCPLD/iCE40 (densities, PLLs per package, NVCM, iCEcube2, LM discontinued).
- Lattice, ECP5 / ECP5-5G product page, https://www.latticesemi.com/Products/FPGAandCPLD/ECP5 (LUT counts, SERDES rates, multipliers, document links).
- Lattice, MachXO2 product page, https://www.latticesemi.com/Products/FPGAandCPLD/MachXO2 (densities, user flash, supply variants, boot time).
- Lattice, MachXO3 product page, https://www.latticesemi.com/Products/FPGAandCPLD/MachXO3 (variants, densities, supply options, boot).
- Lattice, Radiant software page, https://www.latticesemi.com/LatticeRadiant (version 2026.1.1, device lists per licence, OS support, synthesis tools).
- Lattice, Diamond software page, https://www.latticesemi.com/latticediamond (version 3.14, ECP5U patch, licence coverage).
- Gowin, LittleBee family page, https://www.gowinsemi.com/en/product/littlebee_fpga/ (LUT range, flash, PSRAM, hard cores, LV / UV / ZV supplies, EOL package mark).
- Gowin, Arora V family page, https://www.gowinsemi.com/en/product/ (GW5A series members, transceivers, MIPI, hard processors).
- Gowin, EDA download page, https://www.gowinsemi.com/en/support/download_eda/ (Standard and Education editions, login requirement).
- YosysHQ, Project Apicula README, https://github.com/YosysHQ/apicula (supported boards and parts, Gowin flow commands, nextpnr-himbaechel).
- YosysHQ, nextpnr README, https://github.com/YosysHQ/nextpnr (supported and experimental architectures).
- YosysHQ, OSS CAD Suite README, https://github.com/YosysHQ/oss-cad-suite-build (bundled tools, platforms, release date).
- YosysHQ, Project IceStorm overview, https://prjicestorm.readthedocs.io/en/latest/overview.html (tools, supported iCE40 devices).
- AMD, Spartan-7 product page, https://www.amd.com/en/products/adaptive-socs-and-fpgas/fpga/spartan-7.html (device range, 28 nm, 7 series support through 2040).
- AMD, Artix-7 product page, https://www.amd.com/en/products/adaptive-socs-and-fpgas/fpga/artix-7.html (device range, logic cells, I/O, DSP, GTP transceivers, support through 2040).
- AMD, Spartan UltraScale+ product page, https://www.amd.com/en/products/adaptive-socs-and-fpgas/fpga/spartan-ultrascale-plus.html (range, I/O, transceivers, PCIe, memory controllers, security, lifecycle).
- AMD, Vivado product page, https://www.amd.com/en/products/software/adaptive-socs-and-fpgas/vivado.html (2026.1 release).
- AMD, Vivado licensing tiers, https://www.amd.com/en/products/software/adaptive-socs-and-fpgas/vivado/vivado-buy.html (BASIC tier device coverage and limits, 2026.1 licensing changes).
- Altera, Quartus Prime page, https://www.altera.com/products/development-tools/quartus-prime (Pro 26.1.1, Lite device examples, Pro families).
- Altera, MAX 10 product page, https://www.altera.com/products/fpga/max/10 (on-die flash, configuration time, ADC, Nios V, Quartus 25.1 editions).
- Microchip, PolarFire FPGA page, https://www.microchip.com/en-us/products/fpgas-and-plds/fpgas/polarfire-fpgas (Libero SoC PolarFire Design Suite link).
- Microchip, IGLOO2 M2GL010 product page, https://www.microchip.com/en-us/product/M2GL010 (flash FPGA).
- Microchip, SmartFusion2 M2S010 product page, https://www.microchip.com/en-us/product/M2S010 (flash FPGA).
- Microchip, PolarFire SoC MPFS095T product page, https://www.microchip.com/en-us/product/MPFS095T (RISC-V CPU cluster on PolarFire fabric).
- Efinix, Trion family page, https://www.efinixinc.com/products-trion.html (members, LE counts, interfaces, production status, support horizon).
- Efinix, Titanium family page, https://www.efinixinc.com/products-titanium.html (members, LE counts, hard RISC-V, LPDDR4, production status).
- iCEBreaker README (Codeberg), https://codeberg.org/icebreaker-fpga/icebreaker (board parts and toolchain), and the archived GitHub repository notice, https://github.com/icebreaker-fpga/icebreaker (move to Codeberg).
- Sipeed, Tang Nano 9K wiki, https://wiki.sipeed.com/hardware/en/tang/Tang-Nano-9K/Nano-9K.html (FPGA part, LUT4 count, memory, clock, BL702 debugger).
