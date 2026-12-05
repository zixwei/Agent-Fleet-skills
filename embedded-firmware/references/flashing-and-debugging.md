# Flashing and debugging

Use this file to choose a programming or debug interface and the header or pads for it, pick a probe and host tool, enter a ROM bootloader, set up production programming and read-out protection, or decode a crash (Cortex-M faults, ESP32 panics and core dumps). Elsewhere: ESP32-S3 strapping pins, auto-reset circuit and USB-Serial-JTAG wiring in `pcb-design/references/esp32-hardware.md`; fixture test-point geometry in `pcb-design/references/jlcpcb-dfm-assembly.md` section 12; per-family chip details in `microcontrollers/references/*.md`; bench instruments in `electronics-fundamentals/references/measurement-and-debug.md`; OTA in `embedded-firmware/references/webui-and-ota.md`.

## Quick rules

- Put a debug connection on every board, even production boards: a 10-pin 1.27 mm Cortex debug header on development boards, a Tag-Connect footprint or a row of test pads on production boards.
- SWD needs only SWDIO, SWCLK, GND and VTref; always add nRESET, and SWO if the core has it (Cortex-M3/M4/M7/M33; not M0/M0+).
- Wire VTref to the target's I/O supply with no series resistor; the probe uses it to sense power and set logic levels.
- Never power a target from two places at once (probe 3.3 V plus USB plus battery) without diodes.
- Keep SWD traces short and stub-free (common practice). Do not reuse SWD, JTAG or boot pins as outputs that fight the probe; if firmware reassigns them, use connect-under-reset.
- ESP32 with native USB (S2, S3, C3, C6): route USB D+/D- to a connector or pads for flashing, console and JTAG; still expose UART0 TX/RX, EN and the boot pin. Classic ESP32: expose 3V3, GND, TX, RX, EN, GPIO0 and add auto-reset or BOOT/EN buttons.
- RP2040/RP2350: keep a BOOTSEL button and USB, plus 3-pin SWD pads. Classic AVR: 2x3 ISP header. AVR 0/1/2-series and DA/DB/DD: UPDI, GND, VCC.
- Production: program through pogo pins, write serial number and calibration in the same step, verify, test, then lock (read-out protection, secure boot, flash encryption). STM32 RDP level 2 and ESP32 eFuses are one-way; keep a few unlocked boards for failure analysis.
- Use RTT (or defmt over RTT) instead of semihosting for logging through a probe; semihosting halts the core on every call and hangs without a debugger.
- Install a fault handler that saves CFSR, HFSR, MMFAR, BFAR and the stacked PC/LR to no-init RAM, then resets; print them on the next boot.
- On ESP32 enable core dumps to flash in products and archive the ELF of every release; backtraces are useless without the exact ELF.

## 1. Debug connectors

### 1.1 Cortex debug 10-pin, 1.27 mm (0.05 in) pitch

Pinout as SEGGER documents it for its 9-pin adapter (the same layout with pin 7 missing):

| Pin | Signal | Pin | Signal |
| --- | --- | --- | --- |
| 1 | VTref | 2 | SWDIO / TMS |
| 3 | GND | 4 | SWCLK / TCK |
| 5 | GND | 6 | SWO / TDO |
| 7 | Key (no pin) | 8 | NC / TDI |
| 9 | GNDDetect or NC | 10 | nRESET |

Sources disagree on pin 9: ST's STLINK-V3MINIE manual (UM2910) lists it as GNDDETECT in the MIPI10 layout and Tag-Connect's TC2030-CTX cable ties it to GND, while SEGGER's adapter leaves it unconnected by default (a solder bridge can route TRST to it). Default: tie pin 9 to GND on the target; it is harmless with both.

KiCad: `Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical` or `Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD`. Use a shrouded, keyed part (Samtec FTSH-105 style).

ST's STLINK-V3MINIE uses a 14-pin 1.27 mm STDC14 connector, which carries the 10-pin layout in its middle positions plus a UART for the virtual COM port. Per UM2910: STDC14 pins 3–12 are MIPI10 pins 1–10 (3 T_VCC, 4 SWDIO, 5 and 7 GND, 6 SWCLK, 8 SWO, 10 TDI, 11 GNDDETECT, 12 NRST; 9 reserved), pins 1 and 2 are reserved (do not connect), pin 13 is T_VCP_RX (probe output, to the target's RX) and pin 14 is T_VCP_TX (probe input, from the target's TX). A 10-pin cable on the STDC14 header loses the virtual COM port.

### 1.2 20-pin 2.54 mm (JTAG/J-Link)

| Pin | JTAG | SWD | Pin | Signal |
| --- | --- | --- | --- | --- |
| 1 | VTref | VTref | 2 | NC (Vsupply) |
| 3 | nTRST | - | 4, 6, 8, 10, 12 | GND |
| 5 | TDI | - | 14, 16, 18, 20 | Reserved (do not assume GND) |
| 7 | TMS | SWDIO | | |
| 9 | TCK | SWCLK | | |
| 11 | RTCK | - | | |
| 13 | TDO | SWO | | |
| 15 | nRESET | nRESET | | |
| 17 | DBGRQ | - | | |
| 19 | 5 V supply (J-Link, max 300 mA, switchable) | same | | |

Only use the 20-pin header on large boards or when an existing fixture needs it. KiCad: `Connector_IDC:IDC-Header_2x10_P2.54mm_Vertical` style parts exist in several latch variants (for example `Connector_IDC:IDC-Header_2x10_P2.54mm_Latch_Vertical`).

### 1.3 Tag-Connect

Tag-Connect cables press spring pins onto plated pads; nothing is soldered on the board.

| Cable | Pads | Typical use | KiCad footprint |
| --- | --- | --- | --- |
| TC2030 (6 pads) | SWD: VTref, SWDIO, nRESET, SWCLK, GND, SWO on pads 1 to 6; the TC2030-CTX cable wires pad 5 to 10-pin pins 3, 5 and 9 (GNDDetect) and pad 3 to pin 10 | SWD, AVR ISP, UART | `Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical` (no legs) or `Connector:Tag-Connect_TC2030-IDC-FP_2x03_P1.27mm_Vertical` (legged) |
| TC2050 (10 pads) | Full 10-pin Cortex layout | JTAG plus SWO | `Connector:Tag-Connect_TC2050-IDC-NL_2x05_P1.27mm_Vertical` |

- "NL" (no legs) needs a clip or a hand; the legged version latches into three extra holes for long sessions.
- TC2030-CTX ends in the 10-pin 1.27 mm connector for J-Link and CMSIS-DAP probes. Atmel-ICE numbers its ribbon in reverse; a standard cable can short power on it.

### 1.4 Minimal pad rows

For cheap boards, use a row of test pads:
- SWD: VTref, SWDIO, SWCLK, nRESET, GND (plus SWO). `Connector_PinHeader_1.27mm:PinHeader_1x05_P1.27mm_Vertical` or `TestPoint:TestPoint_Pad_D1.5mm` pads on a 2.54 mm grid.
- ESP32 UART: 3V3, GND, TX, RX, EN, IO0 (IO9 on C3/C6). `Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical`.
- RP2040/RP2350: SWCLK, GND, SWDIO (Raspberry Pi 3-pin debug layout).
- AVR ISP 2x3, 2.54 mm: 1 MISO, 2 VCC, 3 SCK, 4 MOSI, 5 RESET, 6 GND (common practice). `Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical`.
- UPDI: UPDI, GND, VCC (common practice).

## 2. Probes

| Probe | Interfaces | Targets | Notes |
| --- | --- | --- | --- |
| ST-Link V2 (ST) and clones | SWD, SWIM; JTAG on originals | STM32, STM8; others via OpenOCD/probe-rs | Clones (USB stick form) supply 3.3 V and usually ignore VTref and lack SWO and reliable nRESET (common practice). probe-rs needs firmware 2.26 or later |
| STLINK-V3MINIE | SWD up to 24 MHz and JTAG up to 21 MHz at 3.3 V (8 MHz each at 1.8 V); SWV 12 MHz in UM2910's frequency table (its feature list says up to 24 MHz); VCP UART up to 16 Mbit/s | 1.65 to 3.6 V targets | STDC14 connector, USB-C. probe-rs needs firmware 3.2 or later |
| SEGGER J-Link family | SWD, JTAG, SWO; RTT | Arm, RISC-V and more | Fastest flashing and best RTT support. EDU Mini: 1.8 or 3.3 V targets, 9-pin 1.27 mm connector, JTAG and SWO up to 4 MHz, non-profit education use only |
| Raspberry Pi Debug Probe | CMSIS-DAP SWD plus USB-UART | Any SWD target at 3.3 V | RP2040 with open-source debugprobe firmware; 3-pin JST cables included. A spare Pico flashed with debugprobe does the same |
| Generic CMSIS-DAP (DAPLink) | SWD, sometimes JTAG | Arm | Supported by OpenOCD, pyOCD, probe-rs without drivers |
| WCH-LinkE | WCH single-wire SDI and two-wire RISC-V debug; Arm SWD in DAP mode | CH32V, CH32X, CH5xx (on CH5xx, open the two-wire debug interface with WCH's ISP tool first); in ARM mode it acts as a CMSIS-DAP probe for SWD targets such as CH32F, and from hardware R0-1v3 also JTAG (WCH-Link user manual V1.9) | Recommended probe for WCH chips; `wlink` supports WCH-Link (CH549), WCH-LinkE (CH32V305) and WCH-LinkW |
| Black Magic Probe (V2.3 current) | SWD, JTAG, SWO | Arm Cortex-M and Cortex-A | GDB server inside the probe; no OpenOCD. `target extended-remote <port>`, `monitor swdp_scan`, `attach 1`, `load` |
| ESP-Prog | FT2232HL: JTAG (2x5) plus UART with auto-download (2x3) | ESP32 family | 3.3 or 5 V selectable per header; also usable as an FTDI JTAG probe with OpenOCD and probe-rs |
| ESP32 built-in USB-Serial-JTAG | USB | ESP32-S3, C3, C6, H2 and others | No probe needed; OpenOCD (`board/esp32s3-builtin.cfg`) and probe-rs support it |
| Nordic DK on-board interface | J-Link OB | nRF targets, external boards via the DK's debug-out header (common practice) | Cheapest J-Link-class probe for nRF work |

Match probe I/O voltage to the target (1.8 V parts need a probe that follows VTref). Linux needs udev rules (probe-rs ships `69-probe-rs.rules`); on Windows probe-rs needs WinUSB (Zadig) for most probes, but ST's driver for ST-Link. Buy original probes for a production line (common practice).

## 3. Host tools

| Tool | Chips | Typical command |
| --- | --- | --- |
| OpenOCD | Most Arm, RISC-V, ESP32 (Espressif fork `openocd-esp32`) | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg -c "program app.elf verify reset exit"` |
| pyOCD | Arm via CMSIS-DAP, ST-Link, J-Link; CMSIS-Pack targets | `pyocd flash -t stm32f411ce app.hex` (common practice) |
| probe-rs | Arm, RISC-V, ESP32 USB-JTAG | `probe-rs run --chip RP2040 app.elf`; `probe-rs download`; VS Code debugger |
| STM32CubeProgrammer | STM32 over SWD, UART, USB DFU, I2C/SPI/CAN bootloaders; option bytes | `STM32_Programmer_CLI -c port=SWD -w app.bin 0x08000000 -v -rst` |
| nRF Util | Nordic; replaces nrfjprog, which Nordic has deprecated and archived | `nrfutil install device`, then `nrfutil device program`, `recover`, `erase` (see `nrfutil device --help`) |
| esptool | All ESP chips over UART or USB | Current releases use `esptool` with dashed commands: `esptool --port /dev/ttyACM0 write-flash 0x0 merged.bin`, `erase-flash`, `read-flash 0 ALL dump.bin`, `flash-id`, `merge-bin`. Older guides write `esptool.py write_flash` |
| `idf.py` | ESP-IDF projects | `idf.py -p /dev/ttyUSB0 flash monitor` (monitor decodes backtrace addresses with the project ELF) |
| espflash | ESP chips, Rust or any ELF/bin | `espflash flash --monitor app.elf` |
| avrdude (8.3 current) | AVR, via ISP, UPDI, bootloaders | `avrdude -c usbasp -p m328p -U flash:w:fw.hex:i`; `avrdude -c arduino -p m328p -P /dev/ttyACM0 -U flash:w:fw.hex:i`; `avrdude -c serialupdi -p t1616 -P /dev/ttyUSB0 -U flash:w:fw.hex:i` (serialupdi since avrdude 7.0). List programmers with `-c ?` |
| picotool | RP2040, RP2350 in BOOTSEL mode | `picotool load -x app.uf2`, `picotool info -a`, `picotool uf2 convert app.elf app.uf2` |
| dfu-util | USB DFU bootloaders (STM32 ROM DFU, others) | `dfu-util -a 0 -s 0x08000000:leave -D app.bin` |
| WCH-LinkUtility, `wlink` | WCH CH32V and CH5xx | `wlink flash app.elf` (wlink is open source and still marked in development) |
| bossac | SAMD with SAM-BA or compatible UF2 bootloaders | `bossac -e -w -v -R app.bin` (common practice) |

Serial monitor: the build-flash-monitor loop per toolchain, port detection, baud rules and the `[READY]` / `[ERROR]` marker convention are in `embedded-firmware/references/dev-loop.md`. For scripted checks, `embedded-firmware/scripts/serial_expect.py` watches the port until the expected marker appears and fails on an error marker, a panic or a timeout.

## 4. ROM bootloaders and bootloader entry

| Chip | How to enter | Interfaces | Notes |
| --- | --- | --- | --- |
| ESP32, S2, S3 | GPIO0 low during reset (S3 also needs GPIO46 low) | UART0; USB on S2/S3 | Auto-reset via DTR/RTS or native USB; see `pcb-design/references/esp32-hardware.md` |
| ESP32-C3, C6, H2 | GPIO9 low during reset (GPIO8 high on C3) | UART0, USB-Serial-JTAG | Same tools |
| STM32 | BOOT0 high at reset, or option bytes (`nBOOT0`, `nSWBOOT0`) on newer families; some families jump to the bootloader when flash is empty | USART, USB DFU, I2C, SPI, CAN, FDCAN, I3C depending on part (AN2606) | STM32F103x8/xB: the datasheet (DS5319) names USART1 as the bootloader interface, PA9 TX / PA10 RX; no USB DFU is listed (check AN2606 for other densities). USART protocol (AN3155): the host sends 0x7F framed with a start bit, even parity and a stop bit (no parity on STM32WB0 and STM32WL3x), the device measures the baud rate and answers ACK 0x79 (NACK 0x1F); keep host and MCU within 2.5 %, tested 1200–115200 baud |
| RP2040, RP2350 | BOOTSEL (flash chip select held low) at reset, or `picotool reboot -u`, or 1200-baud touch with SDK USB stdio | USB mass storage (UF2 drag and drop) and PICOBOOT for picotool | ROM cannot be bricked; always recoverable |
| AVR with Optiboot | Reset (auto-reset via DTR and 100 nF on Arduino boards) | UART, STK500v1 protocol (`-c arduino`) | Bootloader is installed by ISP first; it occupies a small boot section (512 bytes on ATmega328P, common practice) |
| SAMD21/51 with UF2 bootloader | Double-tap reset | USB mass storage (UF2), also bossac-compatible | Bootloader installed by SWD |
| nRF52840 (Adafruit UF2 bootloader) | Double-tap reset or button | USB UF2, serial DFU | Third-party bootloader |
| nRF with MCUboot (nRF Connect SDK, Zephyr) | Button at reset or an application command | Serial/USB/BLE via MCUmgr | See `embedded-firmware/references/rtos-and-zephyr.md` section 5.7; image signing, slots and rollback in `embedded-firmware/references/mcuboot-and-secure-ota.md` |

## 5. Production programming

### 5.1 Fixture and pads

- Pogo pins on round pads of 1.0 mm minimum, 1.5 mm preferred, 2.54 mm grid, one side, two non-plated tooling holes (common practice). Bring out power, GND, the programming interface, nRESET, a UART for test output and any calibration inputs.
- Power from a current-limited supply and check idle current before programming, so shorts show up first (common practice).
- Merge bootloader, partition table and application into one image (`esptool merge-bin`, or one hex for STM32/nRF) so the station writes one file.

### 5.2 Serial numbers and calibration

- Record the chip's unique ID (ESP32 eFuse MAC, STM32 96-bit UID, nRF FICR device ID, RP2040 flash unique ID) with the product serial number in the station database.
- Write per-unit data (serial, calibration, keys) outside the application image so updates do not erase it: a per-unit NVS partition on ESP32, a reserved flash page or OTP on STM32, UICR customer registers on nRF. Generate secrets on the station, never in source code.

### 5.3 Lock the device

| Family | Mechanism | Levels and effect | Reversible |
| --- | --- | --- | --- |
| ESP32 family | Secure Boot V2 (signed bootloader and app, checked at boot and on OTA) and flash encryption (development or release mode) | On ESP32-S3, any security feature disables JTAG and UART download mode becomes Secure Download Mode (esptool needs `--no-stub`); it can be disabled permanently | No: eFuses are one-time. Development-mode flash encryption allows limited reflashing; release mode does not |
| STM32 | Read-out protection (RDP) option byte | Most families (F4, G0, L4, H7 HAL headers): level 0 = 0xAA, open; level 1 (HAL writes 0x55 on F4/H7, 0xBB on G0/L4) blocks flash read, erase and program over SWD/JTAG, also when booting from SRAM or the system bootloader; level 2 = 0xCC also freezes the option bytes and disables JTAG/SWD, SWV and ETM (AN5156). STM32F1 has no level 2: RDP = 0xA5 (RDPRT key) is open, any other value is protected (PM0075). STM32H5 replaces RDP with product states (AN5156) | Level 1 to 0 forces a flash mass erase (F1: writing 0xA5 erases main flash). Level 2 is permanent, except through preconfigured OEM keys on STM32C5, U0 and U5 (AN5156) |
| nRF52/nRF53 | APPROTECT (access port protection) | Blocks debugger access to memory. On nRF53, and on newer revisions of nRF52805/810/811/820/832/833/840, protection is on after every reset unless UICR APPROTECT is set to disabled and the startup code copies that value into the APPROTECT DISABLE register (Nordic MDK `system_nrf52_approtect.h`, `system_nrf53_approtect.h`; which nRF52 revisions is decided at run time by `nrf52_configuration_249()`). The nRF5340 application core also has SECUREAPPROTECT | `nrfutil device recover` erases everything and reopens the port |
| AVR | Lock bits | Mode 3 disables further programming and verification over ISP or UPDI | Chip erase clears them together with flash (common practice) |
| RP2350 | Secure boot and OTP-based debug lock | OTP CRIT1 `SECURE_BOOT_ENABLE` enforces boot signatures and permanently disables the RISC-V cores; the bootrom checks signatures against boot keys whose SHA-256 hashes sit in OTP rows `BOOTKEY0`–`3`, marked valid in `BOOT_FLAGS1`; CRIT1 `DEBUG_DISABLE` and `SECURE_DEBUG_DISABLE` lock debug. Sign with `picotool seal --sign` (secp256k1 key in PEM) | No: an OTP bit changed from 0 to 1 cannot be cleared. Secure boot on with no boot key and PICOBOOT disabled leaves an unusable chip (picotool README) |

ESP-IDF production guidance: Secure Boot on every device, release-mode flash encryption with a unique key per device, NVS encryption for Wi-Fi credentials, unneeded boot modes disabled, every security eFuse verified. Rehearse the locked flow on a few boards first.

## 6. Debugging techniques

### 6.1 Breakpoints and watchpoints

- Cortex-M cores have few hardware breakpoints (typically 4 on M0+, 6 or 8 on M3/M4/M7) and 2 to 4 watchpoints (common practice). Code in flash can only use hardware breakpoints.
- Put a data watchpoint on a variable that gets corrupted; the core halts on the offending write.
- Low-power modes drop the debug link. On STM32 set the DBGMCU stop/standby debug bits during development and clear them to measure real current (common practice). If firmware sleeps or disables SWD at once, use connect-under-reset.

### 6.2 Trace and logging

| Method | Pins | Speed and cost | Use |
| --- | --- | --- | --- |
| UART printf | 1 (TX) | Slow; blocking or buffered | Always available; production logs |
| SWO / ITM | SWO pin | Up to tens of Mbit/s; needs core clock and SWO prescaler configured; Cortex-M3 and above only | printf without a UART, PC sampling, exception trace |
| SEGGER RTT | None beyond SWD | About 1 us per line of text (a memcpy into a RAM ring buffer); control block 24 bytes plus 24 per channel; about 500 bytes of code | Fast logging and input; non-blocking modes keep running without a debugger |
| defmt over RTT | None beyond SWD | Bytes per message; host formats | Rust firmware |
| Semihosting | None beyond SWD | Each call halts the core while the debugger services it, milliseconds per call (common practice) | File I/O in test harnesses only; without a debugger attached a semihosting call faults or hangs |

RTT also works through OpenOCD, pyOCD and probe-rs (common practice). Use non-blocking "skip" or "trim" mode in firmware that may run without a probe.

### 6.3 Cortex-M fault handlers

Registers (System Control Block):

| Register | Address | Contents |
| --- | --- | --- |
| SHCSR | 0xE000ED24 | Enables MemManage (bit 16), BusFault (17), UsageFault (18) handlers |
| CFSR | 0xE000ED28 | MMFSR (byte at 0xE000ED28), BFSR (byte at 0xE000ED29), UFSR (halfword at 0xE000ED2A) |
| HFSR | 0xE000ED2C | Bit 30 FORCED (escalated from another fault), bit 1 VECTTBL (vector table read fault) |
| MMFAR | 0xE000ED34 | Faulting address if MMARVALID |
| BFAR | 0xE000ED38 | Faulting address if BFARVALID |

CFSR bits (bit number within CFSR):

| Bit | Name | Meaning | Usual cause |
| --- | --- | --- | --- |
| 0 | IACCVIOL | Instruction access violation | Jump to bad address, MPU execute-never |
| 1 | DACCVIOL | Data access violation | MPU region, null pointer with MPU guard |
| 3 | MUNSTKERR | MemManage on exception return unstacking | Corrupted stack |
| 4 | MSTKERR | MemManage on exception entry stacking | Stack overflow into guard region |
| 7 | MMARVALID | MMFAR valid (bit 5 MLSPERR: fault in FP lazy stacking) | |
| 8 | IBUSERR | Bus fault on instruction fetch | Executing from invalid memory |
| 9 | PRECISERR | Precise data bus error; stacked PC is the culprit | Bad pointer, unclocked peripheral |
| 10 | IMPRECISERR | Imprecise data bus error; stacked PC is after the culprit | Buffered write to a bad address; disable write buffering while debugging |
| 11 | UNSTKERR | Bus fault on unstacking | Corrupted stack |
| 12 | STKERR | Bus fault on stacking | Stack overflow past RAM |
| 15 | BFARVALID | BFAR valid (bit 13 LSPERR: bus fault in FP lazy stacking) | |
| 16 | UNDEFINSTR | Undefined instruction | Corrupted code, jump into data |
| 17 | INVSTATE | Invalid state (Thumb bit clear) | Function pointer without bit 0 set, corrupted LR |
| 18 | INVPC | Invalid EXC_RETURN | Stack corruption in an ISR |
| 19 | NOCP | Coprocessor access | FPU used before it is enabled |
| 24 | UNALIGNED | Unaligned access (LDM/STM/LDRD or trapping enabled) | Packed structs, casting byte buffers |
| 25 | DIVBYZERO | Divide by zero (if trapping enabled) | |

Handler for Cortex-M3/M4/M7/M33 (Cortex-M0/M0+ have no CFSR and no IT instruction; there, log the stacked PC only):

```c
__attribute__((naked)) void HardFault_Handler(void) {
    __asm volatile(
        "tst lr, #4      \n"   /* EXC_RETURN bit 2: 0 = MSP, 1 = PSP */
        "ite eq          \n"
        "mrseq r0, msp   \n"
        "mrsne r0, psp   \n"
        "b fault_capture \n");
}

typedef struct { uint32_t magic, cfsr, hfsr, mmfar, bfar, pc, lr, psr; } fault_rec_t;
__attribute__((section(".noinit"))) volatile fault_rec_t g_fault;

void fault_capture(uint32_t *sp) {
    g_fault.cfsr  = SCB->CFSR;   g_fault.hfsr = SCB->HFSR;
    g_fault.mmfar = SCB->MMFAR;  g_fault.bfar = SCB->BFAR;
    g_fault.lr = sp[5]; g_fault.pc = sp[6]; g_fault.psr = sp[7];   /* R0-R3, R12, LR, PC, xPSR */
    g_fault.magic = 0xFA017EC7u;
    if (CoreDebug->DHCSR & CoreDebug_DHCSR_C_DEBUGEN_Msk) __BKPT(0);  /* halt only if a debugger is attached */
    NVIC_SystemReset();
}
```

- Enable the separate fault handlers early (`SCB->SHCSR |= (1u << 16) | (1u << 17) | (1u << 18);`) and point them at the same capture code.
- On the next boot, print the record if `magic` matches, then clear it. Map `pc` and `lr` to source with `arm-none-eabi-addr2line -e app.elf -f -C 0x08001234`.
- Or run `embedded-firmware/scripts/decode_backtrace.py --chip cortex-m -e app.elf --pc 0x08001234 --lr 0x08000f01 --cfsr 0x8200`: it decodes the CFSR and HFSR bits and maps PC and LR to source. It also decodes ESP32 panic logs (section 6.4) from a saved log file.
- Worked reading: CFSR = 0x00008200 means bits 15 (BFARVALID) and 9 (PRECISERR): a precise bus fault at the address in BFAR, caused by the instruction at the stacked PC. CFSR = 0x00020000 (bit 17, INVSTATE) usually means a call through a corrupted function pointer.
- Under an RTOS many faults are stack overflows; check high-water marks (`embedded-firmware/references/rtos-and-zephyr.md`).

### 6.4 ESP32 panics, backtraces and core dumps

- A panic prints the reason (`LoadProhibited`, `StoreProhibited`, `IllegalInstruction`, `Interrupt wdt timeout on CPU0`), registers and a PC:SP backtrace, which `idf.py monitor` and `espflash` decode from the ELF. `EXCVADDR` near 0 in a `LoadProhibited` panic means a null pointer.
- Decode manually with `xtensa-esp32s3-elf-addr2line -pfiaC -e build/app.elf 0x42001234 0x42005678` (`riscv32-esp-elf-addr2line` on C3/C6/H2), or the ESP Exception Decoder in Arduino IDE (common practice).
- Core dumps: enable `CONFIG_ESP_COREDUMP_TO_FLASH_OR_UART` (flash for products), add a partition `coredump, data, coredump,, 64K` (with `encrypted` when flash encryption is on), and analyse with `idf.py coredump-info` (registers, call stack, task list) or `idf.py coredump-debug` (opens GDB). For UART dumps, save the Base64 text between the `CORE DUMP START` and `CORE DUMP END` markers and run `idf.py coredump-info -c <file>`. Size the partition for about 20 + tasks x (12 + TCB + stack) bytes.
- With flash encryption on, `idf.py coredump-info` cannot read the encrypted partition directly; read the dump out through the application (for example upload it on next boot) and analyse the file.
- Task Watchdog messages name the task that stopped feeding; see `embedded-firmware/references/rtos-and-zephyr.md` section 2.11.

## 7. Per-family summary

| Family | Programming / debug interface | Cheapest workable probe | Main tools | Header to put on the board |
| --- | --- | --- | --- | --- |
| ESP32 (classic) | UART0 ROM bootloader; JTAG on GPIO12 to 15 (GPIO12 is also a flash-voltage strap) | USB-UART adapter (CP2102, CH340) with DTR/RTS | esptool, idf.py, espflash; OpenOCD with ESP-Prog | 6-pin: 3V3, GND, TX, RX, EN, IO0, plus auto-reset circuit or buttons |
| ESP32-S2/S3/C3/C6/H2 | Native USB (USB-Serial-JTAG on S3/C3/C6/H2; USB-OTG on S2) plus UART0 | USB cable | esptool, idf.py, espflash, OpenOCD, probe-rs | USB connector; pads for TX, RX, EN, boot pin, GND, 3V3 |
| STM32 | SWD (+SWO on M3 and above); ROM bootloader on USART/USB DFU | ST-Link V2 clone for hobby; STLINK-V3MINIE for work | STM32CubeProgrammer, OpenOCD, probe-rs, pyOCD | 10-pin 1.27 mm Cortex header or TC2030; BOOT0 pad with pull-down |
| RP2040 / RP2350 | USB BOOTSEL (UF2); SWD | Raspberry Pi Debug Probe or a second Pico with debugprobe | picotool, OpenOCD, probe-rs | USB, BOOTSEL button, 3-pin SWD pads |
| nRF52 / nRF53 / nRF54 | SWD; serial/USB DFU via bootloader | Nordic DK as J-Link OB, or CMSIS-DAP | nRF Util, J-Link tools, probe-rs, OpenOCD | 10-pin 1.27 mm header or TC2030 |
| SAMD21 / SAMD51 | SWD; UF2 or SAM-BA bootloader over USB | CMSIS-DAP probe | OpenOCD, bossac, J-Link | 10-pin 1.27 mm header or 5 SWD pads, plus USB |
| AVR classic (ATmega328P, ATmega2560) | ISP (SPI); Optiboot over UART | USBasp or an Arduino running ArduinoISP | avrdude | 2x3 2.54 mm ISP header; FTDI-style 6-pin UART header with DTR for Optiboot |
| AVR 0/1/2-series, AVR DA/DB/DD | UPDI (one wire) | USB-UART adapter plus a series resistor (SerialUPDI wiring, common practice) | avrdude (`-c serialupdi`), pymcuprog | 3-pin UPDI, GND, VCC |
| WCH CH32V003 | Single-wire SDI on SWIO, which is PD1 (WCH-Link user manual V1.9); look up its pin number in the package pinout | WCH-LinkE | WCH-LinkUtility, wlink, MounRiver Studio | 3 pads: SWIO, GND, 3V3 |
| WCH CH32V2xx/V3xx | Two-wire debug (SWDIO/SWCLK) | WCH-LinkE | WCH-LinkUtility, wlink, WCH's own OpenOCD build (`openwch/openocd_wch`, the one MounRiver Studio uses) | 4 pads: SWDIO, SWCLK, GND, 3V3 |

## Sources

- https://kb.segger.com/9-pin_JTAG/SWD_connector
- https://kb.segger.com/20-pin_J-Link_Connector
- https://kb.segger.com/Cortex-M_Fault
- https://kb.segger.com/RTT
- https://www.segger.com/products/debug-probes/j-link/models/j-link-edu-mini/
- https://www.tag-connect.com/product/tc2030-ctx-nl-6-pin-no-legs-cable-with-10-pin-micro-connector-for-cortex-processors
- https://www.tag-connect.com/wp-content/uploads/bsk-pdf-manager/TC2030-CTX_1.pdf
- https://www.st.com/en/development-tools/stlink-v3minie.html
- https://www.st.com/resource/en/user_manual/um2910-stlinkv3minie-debuggerprogrammer-tiny-probe-for-stm32-microcontrollers-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an2606-stm32-microcontroller-system-memory-boot-mode-stmicroelectronics.pdf
- https://www.st.com/resource/en/application_note/an3155-usart-protocol-used-in-the-stm32-bootloader-stmicroelectronics.pdf
- https://www.st.com/resource/en/datasheet/stm32f103c8.pdf
- https://www.st.com/resource/en/application_note/an5156-introduction-to-security-for-stm32-mcus-stmicroelectronics.pdf
- https://www.st.com/resource/en/programming_manual/pm0075-stm32f10xxx-flash-memory-microcontrollers-stmicroelectronics.pdf
- https://raw.githubusercontent.com/STMicroelectronics/stm32f4xx-hal-driver/master/Inc/stm32f4xx_hal_flash_ex.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32g0xx-hal-driver/master/Inc/stm32g0xx_hal_flash.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32l4xx-hal-driver/master/Inc/stm32l4xx_hal_flash.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32h7xx-hal-driver/master/Inc/stm32h7xx_hal_flash_ex.h
- https://raw.githubusercontent.com/STMicroelectronics/stm32f1xx-hal-driver/master/Inc/stm32f1xx_hal_flash_ex.h
- https://www.raspberrypi.com/products/debug-probe/
- https://black-magic.org/index.html
- https://docs.espressif.com/projects/esp-iot-solution/en/latest/hw-reference/ESP-Prog_guide.html
- https://github.com/ch32-rs/wlink
- https://github.com/openwch/arduino_core_ch32
- https://github.com/openwch/openocd_wch
- https://raw.githubusercontent.com/openwch/ch32v003/main/WCH-LinkUserManual.PDF
- https://probe.rs/docs/getting-started/probe-setup/
- https://www.nordicsemi.com/Products/Development-tools/nRF-Command-Line-Tools
- https://www.nordicsemi.com/Products/Development-tools/nRF-Util
- https://raw.githubusercontent.com/NordicSemiconductor/nrfx/v3.4.0/mdk/system_nrf52_approtect.h
- https://raw.githubusercontent.com/NordicSemiconductor/nrfx/v3.4.0/mdk/system_nrf53_approtect.h
- https://raw.githubusercontent.com/NordicSemiconductor/nrfx/v3.4.0/mdk/nrf52_erratas.h
- https://docs.espressif.com/projects/esptool/en/latest/esp32s3/esptool/basic-commands.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/security.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/core_dump.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html
- https://avrdudes.github.io/avrdude/
- https://avrdudes.github.io/avrdude/8.3/avrdude_4.html
- https://raw.githubusercontent.com/avrdudes/avrdude/main/NEWS
- https://github.com/rp-rs/rp-hal
- https://raw.githubusercontent.com/raspberrypi/picotool/master/README.md
- https://raw.githubusercontent.com/raspberrypi/pico-sdk/master/src/rp2350/hardware_regs/include/hardware/regs/otp_data.h
