# Dev loop: build, flash, monitor, verify

Use this file to run the build → flash → monitor → verify loop on a real board from the command line, for any toolchain: find the port, flash with the right tool, read the console at the right baud rate, wait for the firmware's serial markers with a timeout, and decode a crash. It also covers what opening a port does to each kind of board, log levels and rate limits, and what to check when flashing fails. Elsewhere: debug connectors, probes, ROM bootloaders, production programming and fault registers in `embedded-firmware/references/flashing-and-debugging.md`; tool installs and `platformio.ini` in `embedded-firmware/references/arduino-and-platformio.md`; ESP-IDF, STM32Cube, Pico SDK and nRF Connect SDK projects in `embedded-firmware/references/vendor-sdks.md`; Zephyr and west in `embedded-firmware/references/rtos-and-zephyr.md`; host tests, the hardware test plan and the release checklist in `embedded-firmware/references/testing-and-release.md`; ESP-IDF production settings in `embedded-firmware/references/esp-idf-production.md`; auto-reset circuits and USB wiring in `pcb-design/references/esp32-hardware.md`. Scripts: `embedded-firmware/scripts/serial_scan.py`, `serial_expect.py`, `decode_backtrace.py`.

## Quick rules

- Run the loop in order and stop at the first step that fails: build, find the port, flash, open the console, wait for `[READY]`, run the checks, decode any crash. Do not reflash to "see if it helps" before reading the error.
- Never guess the baud rate. Read it from the firmware (`Serial.begin()`, `CONFIG_ESP_CONSOLE_UART_BAUDRATE`, the `zephyr,console` node's `current-speed`, `huart.Init.BaudRate`), from the build config (`monitor_speed`), ask the user, or identify a known banner read-only. Record it in `boulder.toml`.
- PlatformIO's monitor defaults to 9600 baud when `monitor_speed` is not set; most firmware prints at 115200. Garbage on the console is almost always a baud mismatch.
- Identify the port by USB VID:PID (`serial_scan.py`), not by "the last ttyUSB". On Linux use `/dev/serial/by-id/...` paths: they survive re-enumeration, `ttyACMn` numbers do not.
- One process owns a serial port at a time. Close the monitor before flashing; on Linux a second opener gets "device busy" or steals bytes.
- Firmware prints `[READY] <fw> <version>` after init, `[ERROR] <code> <text>` on failures and `[PASS] <test>` / `[FAIL] <test> <reason>` in self-tests. The host waits for them with `serial_expect.py` and a timeout; it never sleeps a fixed time.
- Compare the version in `[READY]` with the build you just flashed (`--version-is`). "Upload OK" followed by the old version means the flash went to another board or did not take.
- Know what opening the port does: a classic Arduino resets (DTR edge through 100 nF), an ESP32 two-transistor auto-reset circuit resets only when RTS is asserted alone, a native USB port disappears on every reset and comes back, possibly under another name.
- Native USB CDC ignores the baud value, but 1200 baud has a meaning: on many Arduino cores, opening and closing the port at 1200 bps reboots the board into its bootloader.
- Keep `[READY]` and the other markers as plain `printf` lines, outside the log-level system and outside binary or deferred logging, so a release build with logs at Warning still prints them.
- Budget the console: at 115200 baud 8N1 a UART carries 11,520 bytes/s. Rate-limit repeating messages; a blocked `printf` in a control loop changes its timing.
- Capture every boot to a log file and decode crashes with the ELF of the exact build that crashed. The decoder warns when the ESP-IDF `ELF file SHA256` line does not match.
- When flashing fails, work through the per-family checklist in section 8: port and permission, other process, cable and hub, power, boot mode, protection state, then probe-level recovery.
- Report what ran where: host tests only, built with the real toolchain, or run on hardware (production rule 16 in the skill).

## 1. The loop

| Step | What runs | Passes when | On failure |
| --- | --- | --- | --- |
| 1. Build | toolchain build command (section 2) | exit code 0, image size inside its slot | fix the build; check the size budget (`idf.py size`, the RAM/Flash summary `pio run` prints) |
| 2. Find the port | `serial_scan.py --match <vid:pid or name>` | exactly one matching port | section 3; ask the user which board when several match |
| 3. Flash | flash command (section 2) | tool reports write and verify done | section 8 checklist for the family |
| 4. Console | `serial_expect.py` with the recorded baud | `[READY] <fw> <version>` within the timeout, version as built | read the log; decode a panic (step 6); check baud and reset mode |
| 5. Checks | `serial_expect.py --send-on '\[READY\]' --send selftest --expect '\[PASS\] selftest'` | all expected `[PASS]` lines, no `[FAIL]` or `[ERROR]` | fix firmware; never relax the check to make it pass |
| 6. Decode | `decode_backtrace.py boot.log -e build/app.elf` | function and file:line for each frame | missing tool: activate the SDK or pass `--addr2line` |

A generic loop for an ESP32-S3 with PlatformIO, in Bash:

```sh
set -e
pio run -e s3                                         # 1. build
python3 scripts/serial_scan.py --match 303a:1001      # 2. exactly one board? note its by-id path
PORT=/dev/serial/by-id/usb-Espressif_USB_JTAG_serial_debug_unit_7C:DF:A1:00:11:22-if00
pio run -e s3 -t upload --upload-port "$PORT"         # 3. flash
python3 scripts/serial_expect.py --port "$PORT" --baud 115200 --reset rts --pulse-ms 200 --yes \
    --version-is 1.4.0 --settle 3 --timeout 20 --log boot.log --json   # 4. console
python3 scripts/serial_expect.py --port "$PORT" --baud 115200 --yes \
    --send selftest --expect '\[PASS\] selftest' --fail '\[FAIL\]|\[ERROR\]|Guru Meditation' --timeout 30
```

If step 4 or 5 fails with a crash, run step 6 on `boot.log` with the ELF from `.pio/build/s3/firmware.elf`. Keep the scripts' JSON output in the conversation or CI log; it holds the matched line, elapsed time and the last lines seen.

## 2. Commands per toolchain

Pin the tool and core versions first (`embedded-firmware/references/arduino-and-platformio.md`, `vendor-sdks.md`). The commands below are the minimal forms; each tool's `--help` lists the rest.

| Toolchain | Build | Flash | Console | Where the baud comes from |
| --- | --- | --- | --- | --- |
| arduino-cli | `arduino-cli compile --fqbn <fqbn> --export-binaries <sketch>` | `arduino-cli upload -p <port> --fqbn <fqbn> <sketch>` | `arduino-cli monitor -p <port> -c baudrate=<baud>` | `Serial.begin()` in the sketch |
| PlatformIO | `pio run -e <env>` | `pio run -e <env> -t upload` | `pio device monitor -e <env>` | `monitor_speed` (default 9600) |
| ESP-IDF | `idf.py build` | `idf.py -p <port> flash` | `idf.py -p <port> monitor` | `CONFIG_ESP_CONSOLE_UART_BAUDRATE` |
| Zephyr / nRF Connect SDK | `west build -b <board> <app>` | `west flash` | any terminal | `current-speed` of the `zephyr,console` node |
| Pico SDK | `cmake --build build` | `picotool load -x -f build/app.uf2` | USB CDC terminal, or UART via Debug Probe | USB: none; UART: the SDK's default UART setting |
| STM32Cube | `cmake --build --preset Release` | `STM32_Programmer_CLI -c port=SWD ... -w app.elf -v -rst` | ST-LINK virtual COM port | `huartN.Init.BaudRate` in the generated code |
| AVR bare metal | `make` (avr-gcc) | `avrdude -c arduino -p m328p -P <port> -b 115200 -U flash:w:fw.hex:i` | any terminal | the firmware's USART setup |
| nRF (non-Zephyr tools) | SDK build | `nrfutil device program ...` | J-Link virtual COM port | firmware |

### 2.1 arduino-cli

```sh
FQBN="esp32:esp32:esp32s3:CDCOnBoot=cdc,PartitionScheme=default_8MB"
arduino-cli compile --fqbn "$FQBN" --export-binaries --warnings all Product/
arduino-cli board list --format json            # ports with VID/PID and the matching FQBN if known
arduino-cli upload -p /dev/ttyACM0 --fqbn "$FQBN" Product/
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```

Pass the baud explicitly to `monitor`; `arduino-cli monitor --describe` lists the settings a port accepts. For boards whose core sets `upload.use_1200bps_touch`, arduino-cli opens the port at 1200 bps (8N1) before the upload so the sketch resets into the bootloader, and with `upload.wait_for_upload_port` it waits for the port to reappear, possibly under a new name. Board option IDs in the FQBN change between core versions; confirm them with `arduino-cli board details -b <fqbn>`.

### 2.2 PlatformIO

```sh
pio run -e s3                              # build
pio run -e s3 -t upload -t monitor         # build if needed, upload, then open the monitor
pio run -e s3 -t upload --upload-port /dev/serial/by-id/usb-Espressif_USB_JTAG_serial_debug_unit_XX-if00
pio device list --json-output              # ports as JSON
pio device monitor -e s3 -b 115200         # -b overrides monitor_speed
```

Set `monitor_speed` in `platformio.ini` for every environment; its default is 9600. `-t upload -t monitor` chains the two targets in one command, which suits a human; for Claude's loop, upload with `pio run -t upload` and then run `serial_expect.py`, which ends with a verdict instead of an open terminal. The `esp32_exception_decoder` monitor filter decodes ESP32 backtraces with the build's ELF; do not rebuild between the crash and the decode.

### 2.3 ESP-IDF (idf.py and esptool)

```sh
idf.py set-target esp32s3                  # once per build folder
idf.py build
idf.py -p /dev/ttyACM0 -b 921600 flash     # -b is the flashing baud, not the console baud
idf.py -p /dev/ttyACM0 monitor             # console at CONFIG_ESP_CONSOLE_UART_BAUDRATE
idf.py -p /dev/ttyACM0 monitor --no-reset  # attach without resetting the target
idf.py -p /dev/ttyACM0 app-flash           # application only, faster during development
```

- `ESPPORT` and `ESPBAUD` set defaults for `-p` and `-b`; command-line options win.
- Since ESP-IDF 5.0, `idf.py monitor` uses the project's console baud (`CONFIG_ESP_CONSOLE_UART_BAUDRATE`) instead of a fixed 115200; override it with `idf.py monitor -b <baud>`.
- By default the monitor resets the target when it connects (through DTR/RTS); `--no-reset` or `ESP_IDF_MONITOR_NO_RESET=1` attaches without a reset. It decodes addresses with the toolchain's addr2line (`xtensa-esp32s3-elf-addr2line -pfiaC -e build/PROJECT.elf ADDRESS`) and prints file and line in yellow. Exit with Ctrl+].
- Direct esptool (v5 names, dashes instead of underscores; old names still work with a deprecation warning): `esptool --chip esp32s3 -p /dev/ttyACM0 -b 921600 --before default-reset --after hard-reset write-flash @flash_args`, run from the build folder, where `flash_args` lists offsets and files. `--before` takes `default-reset`, `usb-reset`, `no-reset`, `no-reset-no-sync`; `--after` takes `hard-reset`, `no-reset`, `no-reset-stub`, `watchdog-reset`.
- In CI or with Claude's loop, flash with `idf.py flash` and verify with `serial_expect.py`; reserve `idf.py monitor` for interactive sessions.

### 2.4 Zephyr and nRF Connect SDK (west)

```sh
west build -b nrf52840dk/nrf52840 app -p auto      # -p auto: pristine build when needed
west flash                                          # board's default runner
west flash -r jlink                                 # or nrfutil, openocd, pyocd, stm32cubeprogrammer, uf2 ...
west build -t menuconfig                            # Kconfig UI for the build folder
grep -A3 'zephyr,console' build/zephyr/zephyr.dts   # find the console UART, then its current-speed
```

The console is whatever the `zephyr,console` chosen node points at: a UART (read `current-speed` in the generated `build/zephyr/zephyr.dts`; with sysbuild the application's folder is `build/<app>/zephyr/`), RTT, or USB CDC ACM. With MCUboot, `west flash` writes the signed images (`embedded-firmware/references/mcuboot-and-secure-ota.md`). Nordic DKs expose the console through the on-board J-Link's virtual COM port, which stays present across target resets.

### 2.5 Raspberry Pi Pico SDK and picotool

```sh
cmake -S . -B build -DPICO_BOARD=pico2 && cmake --build build
picotool load -v -x build/app.uf2 -f       # -f reboots a running board into BOOTSEL first (needs USB stdio)
picotool info -a                           # what is on the attached board
picotool reboot                            # run the application
picotool reboot -u                         # into BOOTSEL
```

With `pico_enable_stdio_usb`, the console is a USB CDC port (VID:PID 2E8A:0009, or 2E8A:000A on RP2040 per Raspberry Pi's USB PID list) that disappears on every reboot. With `pico_enable_stdio_uart`, use the Raspberry Pi Debug Probe's UART (2E8A:000C), which stays present. In BOOTSEL mode the board is a mass-storage and PICOBOOT device (2E8A:0003 RP2040, 2E8A:000F RP2350) with no serial port at all.

### 2.6 STM32CubeProgrammer CLI

```sh
STM32_Programmer_CLI -l                                               # list probes and ports (common practice)
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.elf -v -rst     # SWD, connect under reset
STM32_Programmer_CLI -c port=/dev/ttyUSB0 br=115200 -w app.bin 0x08000000 -v -s   # ROM UART bootloader (common practice)
STM32_Programmer_CLI -c port=usb1 -w app.bin 0x08000000 -v            # ROM USB DFU (common practice)
```

The SWD form is the one the plugin's vendor reference uses; the UART and DFU forms follow ST's usual syntax but were not checked against the current manual (ST's documentation site needs JavaScript). The ROM UART bootloader auto-bauds on its 0x7F sync byte (`flashing-and-debugging.md` section 4). Nucleo and Discovery boards expose the target's UART through the ST-LINK virtual COM port (0483:374B, 0483:374E/374F/3753 on STLINK-V3), which survives target resets; DTR and RTS are not wired to the target.

### 2.7 avrdude

```sh
avrdude -c arduino -p m328p -P /dev/ttyACM0 -b 115200 -D -U flash:w:fw.hex:i    # Uno (Optiboot)
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 57600 -D -U flash:w:fw.hex:i     # older Nano bootloader (common practice)
avrdude -c serialupdi -p t1616 -P /dev/ttyUSB0 -U flash:w:fw.hex:i               # tinyAVR / AVR Dx over UPDI
avrdude -c usbasp -p m328p -U flash:w:fw.hex:i                                   # ISP, no bootloader needed
```

`-b` here is the bootloader's baud rate, fixed in the bootloader build, not the sketch's console baud. `-D` skips the chip erase, which a serial bootloader cannot do anyway. The `arduino` programmer resets the board through DTR before talking to the bootloader.

### 2.8 nRF Util (and the retired nrfjprog)

Nordic has deprecated and archived nrfjprog; use nRF Util (`nrfutil install device` once, then `nrfutil device program`, `erase`, `recover`, `reset`). Read `nrfutil device program --help` of the installed version before scripting it. In the nRF Connect SDK documentation the image goes in `--firmware` and the settings in one comma-separated `--options` list (for example `chip_erase_mode=ERASE_RANGES_TOUCHED_BY_FIRMWARE`, `verify=VERIFY_HASH`, `reset=RESET_SOFT`; its nRF53 example also passes `--x-family nrf53` and `qspi_erase_mode=ERASE_ALL`), and `west flash --recover` calls `nrfutil device recover` on nRF54H and nRF54L parts. Inside Zephyr projects, prefer `west flash`, which picks the board's runner; since nRF Connect SDK v3.0.0 the default runner for Nordic boards is nRF Util, and `-r nrfjprog` needs the archived nRF Command Line Tools.

## 3. Find the port

### 3.1 List what is attached

```sh
python3 scripts/serial_scan.py                     # table: device, VID:PID, guess, by-id link, reset hint
python3 scripts/serial_scan.py --json --match 303a # JSON, only Espressif ports
python3 scripts/serial_scan.py --match cp210 --wait 10   # wait for a board being plugged in
python3 scripts/serial_scan.py --lookup 1A86:7523  # offline lookup of one ID
ls -l /dev/serial/by-id/                           # Linux: stable names that include the USB serial number
```

Other listings: `arduino-cli board list --format json`, `pio device list --json-output`, `lsusb` (Linux), Device Manager or `Get-PnpDevice -Class Ports` (Windows, common practice), `ls /dev/cu.*` (macOS). On macOS use the `/dev/cu.*` device for outgoing connections (common practice).

When several ports match, ask the user which board is the target. Never pick one at random: a reset or a flash on the wrong board can stop a machine.

### 3.2 VID:PID table

`serial_scan.py` carries this table with a source for each entry. Sources: the Linux usb.ids database (snapshot 2024.03.18), Espressif's openocd-esp32 udev rules, Raspberry Pi's `usb-pid` registry, esptool's source and WCH's `ch343ser_linux` driver. A board running its own USB stack reports whatever PID its firmware sets, and clone bridges reuse genuine IDs.

| VID:PID | Device | Kind | Source |
| --- | --- | --- | --- |
| 303A:1001 | Espressif USB-Serial/JTAG (ESP32-S3, C3, C6, H2 and others) | usb-serial-jtag | openocd-esp32 rules |
| 303A:1002 | Espressif USB JTAG/serial debug unit (second ID) | usb-serial-jtag | openocd-esp32 rules |
| 303A:0002 | ESP32-S2 ROM download over USB-OTG | bootloader | esptool (PID = image chip ID 2) |
| 303A:0009 | ESP32-S3 ROM download over USB-OTG | bootloader | esptool (PID = image chip ID 9) |
| 303A:other | Espressif native USB with an application PID (TinyUSB) | native-usb | Espressif `usb-pids` repository |
| 1A86:7523, 1A86:7522 | WCH CH340 | bridge | usb.ids |
| 1A86:5523 | WCH CH341 in serial mode | bridge | usb.ids |
| 1A86:55D4 | WCH CH9102 (CH9102F / CH9102X; CDC class, so Linux's `cdc-acm` names it `/dev/ttyACM*`) | bridge | WCH `ch343ser_linux` driver ID table (not in usb.ids 2024.03.18) |
| 10C4:EA60 | Silicon Labs CP210x (CP2102, CP2102N, CP2104) | bridge | usb.ids |
| 10C4:EA70 / EA71 | Silicon Labs CP2105 dual / CP2108 quad | bridge | usb.ids |
| 0403:6001 | FTDI FT232R / FT232B | bridge | usb.ids |
| 0403:6010 | FTDI FT2232C/D/H (ESP-Prog, many JTAG probes) | bridge | usb.ids |
| 0403:6011 / 6014 / 6015 | FTDI FT4232H / FT232H / FT-X (FT230X, FT231X) | bridge | usb.ids |
| 067B:2303 | Prolific PL2303 | bridge | usb.ids |
| 0483:3748 | ST-LINK/V2 (no virtual COM port) | probe | usb.ids |
| 0483:374B, 0483:3752 | ST-LINK/V2.1 with virtual COM port | probe | usb.ids |
| 0483:374E, 374F, 3753 | STLINK-V3 with virtual COM port | probe | usb.ids |
| 0483:3754, 3757 | STLINK-V3 family | probe | openocd-esp32 rules |
| 0483:DF11 | STM32 ROM bootloader in USB DFU mode | bootloader | usb.ids |
| 0483:5740 | STM32 USB CDC device (STM32Cube default) | native-usb | usb.ids |
| 2E8A:0003 / 000F | RP2040 / RP2350 BOOTSEL (no serial port) | bootloader | Raspberry Pi usb-pid |
| 2E8A:0009 / 000A | Pico SDK USB stdio (000A on RP2040) | native-usb | Raspberry Pi usb-pid |
| 2E8A:0005 / 000B | Pico running MicroPython / CircuitPython | native-usb | Raspberry Pi usb-pid |
| 2E8A:000C | Raspberry Pi Debug Probe (CMSIS-DAP + UART) | probe | Raspberry Pi usb-pid |
| 1366:xxxx | SEGGER J-Link virtual COM port (also Nordic DK on-board J-Link) | probe | usb.ids, openocd rules |
| 1915:xxxx | Nordic native USB (nRF52840 / nRF5340 application or DFU) | native-usb | vendor only |
| 2341:0043 / 0042 | Arduino Uno R3 / Mega 2560 R3 (ATmega16U2 bridge) | bridge | usb.ids |
| 2341:8036 / 0036 | Arduino Leonardo / its bootloader | native-usb / bootloader | usb.ids |
| 2A03:xxxx | Arduino boards of the arduino.org era (same PIDs as above) | varies | usb.ids |
| 239A:xxxx | Adafruit native USB boards (SAMD, nRF52840, RP2040; UF2 bootloaders) | native-usb | vendor only |
| 04D8:00DD | Microchip MCP2221(A) USB-UART/I2C | bridge | usb.ids |
| 03EB:2141 / 2111 / 2145 | Atmel-ICE / EDBG / mEDBG | probe | usb.ids |
| 16C0:0483 / 0478 | Teensy serial / HalfKay bootloader | native-usb / bootloader | usb.ids |
| 0D28:0204 | Arm Mbed DAPLink (CMSIS-DAP + virtual COM port) | probe | usb.ids |
| 1D50:6018 | Black Magic Probe | probe | usb.ids |

### 3.3 Permissions and stable names on Linux

- Add the user to the group that owns the tty (`dialout` on Debian and Ubuntu, `uucp` on Arch; common practice), then log out and in. Probes need udev rules (`flashing-and-debugging.md` section 2).
- Pin a name with a udev rule when one bench has several identical boards:

```
# /etc/udev/rules.d/99-boulder.rules  (match the USB serial number shown by serial_scan.py)
SUBSYSTEM=="tty", ATTRS{idVendor}=="303a", ATTRS{idProduct}=="1001", ATTRS{serial}=="7C:DF:A1:00:11:22", SYMLINK+="pump-s3"
```

- `/dev/serial/by-id/` already gives each port a name built from vendor, product and USB serial number; it follows the device across re-enumeration, so use it in `boulder.toml`. Boards whose bridge has no serial number (many CH340 boards) get identical by-id names; tell them apart with `/dev/serial/by-path/` (the USB socket) instead (common practice).

## 4. Baud rate rules

The baud rate is a hardware parameter that misleads when wrong: a wrong value gives garbage or, worse, plausible-looking silence. `serial_expect.py` has no default and stops with `MISSING_PARAMETER` unless the rate comes from `--baud`, the `[serial]` section of `boulder.toml`, or `BOULDER_BAUD`, in that order.

### 4.1 Where to read it

| Framework | Source of truth | Notes |
| --- | --- | --- |
| Arduino (any core) | `Serial.begin(<baud>)` in `setup()` | 115200 is the usual choice on ESP32 boards; read the number from the sketch |
| PlatformIO | `monitor_speed` in `platformio.ini` | default 9600 when unset; it must equal `Serial.begin()` |
| ESP-IDF | `CONFIG_ESP_CONSOLE_UART_BAUDRATE` in `sdkconfig` | used by `idf.py monitor` since 5.0; also feeds the hidden `ESPTOOLPY_MONITOR_BAUD` |
| ESP32 ROM messages | fixed by the ROM | esptool documents the ROM's reset and boot-mode line at 115200 bps on ESP32; the ESP8266 ROM prints at 74880 (common practice) |
| Zephyr | `current-speed` of the UART that `zephyr,console` points at | read the generated `zephyr.dts`, not the board's source file, so overlays are included |
| STM32Cube | `huartN.Init.BaudRate` in `main.c` / the `.ioc` | the ST-LINK virtual COM port forwards whatever the target sends |
| Pico SDK | USB stdio: baud ignored; UART stdio: the SDK's default UART baud unless the board header overrides it | check the board header and CMake options |
| MicroPython | REPL on UART at 115200 (common practice); on USB CDC the baud is ignored | |

### 4.2 USB CDC and the 1200-baud touch

A USB CDC ACM port carries data at USB speed; the device firmware receives the host's line-coding request but most stacks ignore the value. Two points still matter:

- Arduino cores for native-USB boards (Leonardo, SAMD, nRF52840, RP2040 and others) treat "opened at 1200 bps and closed" as a request to reboot into the bootloader; arduino-cli implements this as `upload.use_1200bps_touch`. Never open such a port at 1200 baud by accident.
- Pass the documented baud anyway. Scripts and logs stay correct when the same firmware later runs on a board with a UART bridge.

### 4.3 Identifying an unknown rate from a banner

When the firmware is not available and the user does not know the rate, probe read-only:

1. Reset the board while listening at one candidate rate with no `--send`: `serial_expect.py --port P --baud 115200 --reset rts --yes --expect 'ESP-ROM|rst:0x|\[READY\]' --timeout 3`.
2. Repeat with the next candidate (115200, 9600, 57600, 74880, 230400, 460800, 921600). A correct rate gives readable ASCII; a wrong one gives replacement characters or nothing.
3. Accept a rate only when a known banner matches (the ESP ROM's `rst:` line, the product's boot banner, `[READY]`), then write it to `boulder.toml`. Never send anything while probing.

Record the result:

```toml
# boulder.toml at the project root; serial_expect.py reads the [serial] section
[serial]
port = "/dev/serial/by-id/usb-Espressif_USB_JTAG_serial_debug_unit_7C:DF:A1:00:11:22-if00"
baud = 115200
timeout = 20
```

## 5. Serial markers convention

### 5.1 The format

| Marker | When | Fields | Example |
| --- | --- | --- | --- |
| `[READY] <fw> <version>` | once per boot, after every peripheral answered and settings loaded | firmware name without spaces, version as in `config.h`; optional `key=value` pairs after the version | `[READY] pump-ctrl 1.4.0 reset=POWERON` |
| `[ERROR] <code> <text>` | each failure the firmware detects | stable code (UPPER_SNAKE or E-number), free text | `[ERROR] I2C_NACK expander 0x20 not answering` |
| `[PASS] <test>` | a self-test step passed | test name without spaces | `[PASS] fram` |
| `[FAIL] <test> <reason>` | a self-test step failed | test name, reason | `[FAIL] rtc oscillator stopped` |

Rules:

- One marker per line, ASCII, at the start of the line, ended with `\n`. The host regex finds markers anywhere in a line, but a line start keeps them readable in logs that add prefixes.
- Print markers with plain `printf` / `Serial.printf` / `printk`, not through a log macro whose level can be turned off and which adds colour codes. `serial_expect.py` strips ANSI colour codes before matching, so markers inside coloured log lines still work.
- Codes in `[ERROR]` are part of the interface: keep them stable across versions so test scripts and field logs stay comparable.
- End a self-test with a summary line: `[PASS] selftest` or `[FAIL] selftest <n> failed`, so one `--expect` covers the whole run.
- Never print secrets in markers or logs (admin passwords, keys, station Wi-Fi passwords).

### 5.2 Firmware side

Arduino (any core):

```cpp
#include "config.h"                       // FW_NAME "pump-ctrl", FW_VERSION "1.4.0"

void setup() {
  Serial.begin(115200);
  const uint32_t t0 = millis();
  while (!Serial && millis() - t0 < 2000) { }        // native USB: wait briefly, never forever
  bool ok = ioBegin() & storageBegin() & rtcBegin();  // '&' so every init runs and reports
  if (!ok) Serial.printf("[ERROR] INIT_FAILED see lines above\n");
  Serial.printf("[READY] %s %s\n", FW_NAME, FW_VERSION);
}

static void selfTest() {                 // run on a console command, never automatically in the field
  int failed = 0;
  failed += report("i2c",  i2cScanFinds(ADDR_EXPANDER));
  failed += report("fram", framRoundTrip());
  Serial.printf(failed ? "[FAIL] selftest %d failed\n" : "[PASS] selftest\n", failed);
}

static int report(const char* name, bool pass) {
  Serial.printf(pass ? "[PASS] %s\n" : "[FAIL] %s\n", name);
  return pass ? 0 : 1;
}
```

ESP-IDF C:

```c
void app_main(void) {
    const esp_app_desc_t *app = esp_app_get_description();   // PROJECT_VER from the build
    bool ok = board_init();
    if (!ok) printf("[ERROR] INIT_FAILED %s\n", board_last_error());
    printf("[READY] %s %s\n", app->project_name, app->version);
    /* ... */
}
```

Zephyr: `printk("[READY] %s %s\n", FW_NAME, FW_VERSION);` (printk is not subject to log levels; with `CONFIG_LOG_PRINTK` it may pass through the deferred log buffer, so check that the buffer does not drop it under load). MicroPython: `print("[READY]", FW_NAME, FW_VERSION)`.

Print `[READY]` only after the work that can fail at boot is done, and after the update self-test has confirmed a new image (`esp-idf-production.md` section 4, `mcuboot-and-secure-ota.md` section 2.6). A device that prints `[READY]` and then crashes in its first second needs `--settle`.

### 5.3 Host side: serial_expect.py

```sh
# wait for READY after a reset, check the version, keep watching 3 s for a crash, log everything
python3 scripts/serial_expect.py --port /dev/ttyUSB0 --baud 115200 --reset rts --yes \
    --version-is 1.4.0 --settle 3 --timeout 20 --log boot.log --json

# attach without resetting and wait for a specific line
python3 scripts/serial_expect.py --baud 115200 --expect 'wifi: connected' --timeout 30

# self-test after READY in one run
python3 scripts/serial_expect.py --baud 115200 --reset rts --yes \
    --send-on '\[READY\]' --send selftest \
    --expect '\[PASS\] selftest' --fail '\[FAIL\]|\[ERROR\]|Guru Meditation|panic|HardFault' --timeout 30
```

Behaviour:

- `--expect` may repeat; all patterns must match, in any order. Default `\[READY\]`.
- `--fail` defaults to `\[ERROR\]|Guru Meditation|panic|HardFault`. A line that satisfies a pending `--expect` is not also counted as a failure. Add `\[FAIL\]` for self-tests; pass `--fail ''` to disable.
- `--send` lines go out right after the port opens (or after `--send-on` matches), with `--eol` line endings. Sending and resetting change the device state, so they need `--yes` (or an interactive "y").
- `--reset none` (default) leaves DTR and RTS as the OS set them on open; `--reset rts` pulses RTS with DTR released (ESP32 auto-reset circuit, USB-Serial/JTAG; use `--pulse-ms 200` for USB-Serial/JTAG as esptool does); `--reset dtr` releases both lines, waits, then asserts them (classic Arduino). Input received before the reset is discarded.
- A port that vanishes (native USB re-enumeration) is reopened until the timeout; `--no-reconnect` turns that into a `PORT_LOST` error. `--open-wait` retries the first open, for a port that appears only after flashing.
- Result: one JSON object with `status` ok / fail / error, the matched lines with elapsed times, the parsed `[READY]` fields, every `[ERROR]` and test result, the failing line, reconnect count and the last N lines (`--tail`). Exit code 0 when everything matched, 1 on a failure marker, timeout or version mismatch, 2 on usage or runtime errors (`MISSING_PARAMETER`, `PORT_OPEN_FAILED`, `CONFIRMATION_REQUIRED`, `DEPENDENCY_MISSING`).

### 5.4 Choosing timeouts

Measure first, then set the timeout to two to three times the slowest observed time (common practice). Write the measured times into the project README next to the test commands.

| Phase | What to time | Starting timeout (adjust after measuring) |
| --- | --- | --- |
| Boot to `[READY]` without network | reset to marker | 5 to 10 s |
| Boot with Wi-Fi join or cellular attach | reset to "connected" marker | 30 to 60 s |
| First boot with ESP32 flash encryption | in-place encryption pass | up to a minute or more (Espressif: "up to a minute" for large partitions); do not cut power |
| Self-test | command to `[PASS] selftest` | longest step plus margin |

## 6. Reset behaviour per board

| Board / interface | Opening the port | Reset to run the application | Enter the bootloader | Port after a reset |
| --- | --- | --- | --- | --- |
| Arduino Uno, Nano, Mega (ATmega16U2 or CH340 bridge, Optiboot) | resets the MCU: the OS asserts DTR on open and the 100 nF capacitor turns the edge into a reset pulse | `--reset dtr` | the same reset; Optiboot listens briefly before starting the sketch | stays (bridge) |
| ESP32 DevKit with USB-UART bridge and two-transistor circuit (RTS to EN, DTR to GPIO0) | no reset when DTR and RTS are asserted together; pyserial applies DTR then RTS, so a driver that sets them one at a time can glitch EN | `--reset rts` (EN low with GPIO0 high) | esptool's sequence: GPIO0 low while EN rises | stays (bridge) |
| ESP32-S3 / C3 / C6 USB-Serial/JTAG (303A:1001) | normally no reset | `--reset rts --pulse-ms 200`: RTS is a core reset that does not re-sample strapping pins; `esptool --after watchdog-reset` gives a full system reset | automatic from esptool; otherwise hold BOOT (GPIO0 on S3, GPIO9 on C3/C6) and reset | usually stays across an RTS core reset; disappears in deep sleep and light sleep, and when the application reconfigures the USB pins (recovery: boot pin low plus reset) |
| ESP32-S2 / S3 USB-OTG with TinyUSB CDC | as the firmware decides | firmware command or EN button | ROM download appears as 303A:0002 (S2) or 303A:0009 (S3) | re-enumerates on every reset |
| Leonardo, Micro, SAMD, nRF52840 and RP2040 Arduino cores (native USB) | no reset | firmware command, reset button | 1200-baud touch or double-tap reset (UF2 boards) | disappears and returns, maybe under a new name |
| RP2040 / RP2350 with Pico SDK USB stdio | no reset | `picotool reboot` | `picotool reboot -u`, `picotool load -f`, or BOOTSEL held at reset | USB CDC disappears; BOOTSEL shows mass storage, not serial |
| STM32 Nucleo / Discovery (ST-LINK virtual COM port) | no reset (DTR/RTS not wired) | `STM32_Programmer_CLI -c port=SWD -rst` or the reset button | BOOT0 high at reset or option bytes | stays |
| Nordic DK (on-board J-Link virtual COM port) | no reset | `west flash` / `nrfutil device reset` or the button | not used for application flashing | stays |
| Raspberry Pi Debug Probe UART | no reset | through the probe's SWD reset | not applicable | stays |

Consequences for the loop:

- On a classic Arduino, every `serial_expect.py` run resets the board when the port opens on Linux, whether or not `--reset` is given. To attach without a reset, run `stty -F /dev/ttyACM0 -hupcl` once after a first open, so DTR stays asserted between openings (common practice), or cut the board's reset-enable jumper.
- On native USB, output printed before the host reopens the port is lost. Firmware waits up to about 2 s for the host (section 5.2); the host reopens quickly (`serial_expect.py` retries every 0.2 s).
- A crash on a native USB board removes the console exactly when it is needed; for field debugging prefer a board with a UART bridge or a probe's virtual COM port (`arduino-and-platformio.md` section 7).
- On Linux, some drivers assert RTS when a port opens with nothing attached; `stty -hupcl` and disabling RTS/CTS flow control in terminals avoid holding an ESP32 in reset (esptool documentation).

## 7. Log levels and rate limits

### 7.1 Levels

| Framework | Levels | Compile-time setting | Run-time setting |
| --- | --- | --- | --- |
| ESP-IDF | E, W, I, D, V (`ESP_LOGx`) | `CONFIG_LOG_DEFAULT_LEVEL_*` (start-up level), `CONFIG_LOG_MAXIMUM_LEVEL_*` (what is compiled in), `CONFIG_BOOTLOADER_LOG_LEVEL_*` | `esp_log_level_set("tag", ESP_LOG_WARN)` up to the maximum |
| Arduino-ESP32 | 0 to 5 (None, Error, Warn, Info, Debug, Verbose) | `-DCORE_DEBUG_LEVEL=n` or Tools > Core Debug Level | none |
| Zephyr | 0 to 4 (none, error, warning, info, debug) | `CONFIG_LOG_DEFAULT_LEVEL`, per module in `LOG_MODULE_REGISTER(name, level)` | with `CONFIG_LOG_RUNTIME_FILTERING` (common practice) |
| Pico SDK, STM32Cube, AVR | none built in | write a small macro layer | |

Production defaults (common practice): application at Info for the boot summary and state changes, libraries at Warning, Debug and Verbose compiled out of release builds. Markers (section 5) do not depend on the level.

### 7.2 Console bandwidth

A UART with 8 data bits, no parity and 1 stop bit sends 10 bits per byte:

bytes per second = baud / 10; lines per second = baud / (10 × bytes per line)

Worked example: 115200 / 10 = 11,520 bytes/s. With 80-byte lines that is 115200 / (10 × 80) = 144 lines/s. A control loop at 100 Hz that prints one 80-byte line per cycle uses 100 / 144 = 69 % of the console; two such loops saturate it, and a blocking `printf` then stalls the control task until the transmit buffer drains.

### 7.3 Rate limiting

- Log on change, not on every cycle: print a state transition, a sensor value crossing a threshold, a counter every N seconds.
- Suppress repeats and report the count:

```c
/* Print at most once per period; count what was dropped. */
typedef struct { uint32_t last_ms, dropped; } rl_t;

static bool rl_allow(rl_t *r, uint32_t now_ms, uint32_t period_ms) {
    if (now_ms - r->last_ms >= period_ms) {          /* wrap-safe unsigned arithmetic */
        if (r->dropped) printf("(%lu similar messages suppressed)\n", (unsigned long)r->dropped);
        r->last_ms = now_ms;
        r->dropped = 0;
        return true;
    }
    r->dropped++;
    return false;
}
/* usage: static rl_t s_nack; if (rl_allow(&s_nack, millis(), 1000)) printf("[ERROR] I2C_NACK 0x20\n"); */
```

- Never log from an ISR with a blocking call; set a flag or push to a queue and log from a task.
- Zephyr's deferred logging drops messages when its buffer is full and reports how many were lost (common practice); size `CONFIG_LOG_BUFFER_SIZE` for bursts or log less.
- ESP-IDF Log V2 binary mode saves flash but needs `idf.py monitor` to decode (`vendor-sdks.md` section 1); keep markers as plain `printf` so `serial_expect.py` can read them.
- Raise the console baud (460800 or 921600 on a good USB-UART bridge) only after checking that the bridge and cable handle it, and record the new value in `boulder.toml`.

## 8. When flashing fails: checklist per family

General, before anything family-specific:

1. Is the port the right one and present now (`serial_scan.py`)? Did it change name after a reset?
2. Does another process hold it (a monitor, an IDE, ModemManager on Linux; common practice)? Close it.
3. Permission denied: group membership or udev rule (section 3.3).
4. Is the cable a data cable, and is the board on a powered port or hub? Swap the cable before anything else.
5. Is the board powered correctly (current-limited bench supply showing a sane current)? Brown-outs during flash erase look like random write errors.
6. Is the target in the state the tool expects (bootloader mode, debug port enabled, not read-protected)?

| Family | Symptom | Check and fix |
| --- | --- | --- |
| ESP32 family | "Failed to connect ... No serial data received" | boot mode: hold BOOT (GPIO0; GPIO9 on C3/C6), tap EN, release BOOT, retry; the EN pin needs 1 to 10 µF for reliable auto-reset (`pcb-design/references/esp32-hardware.md`); lower the flashing baud (`-b 115200`); try `--before no-reset` with the board held in download mode |
| ESP32 family | USB-Serial/JTAG port missing | the application reconfigured the USB pins, or the chip sleeps: hold the boot pin low and reset to get the ROM's USB back |
| ESP32 family | "Secure Download Mode" or "download mode disabled" messages | security eFuses are burned: use `esptool --no-stub` in Secure Download Mode; when download mode is permanently disabled, only OTA can update (`esp-idf-production.md` section 9) |
| ESP32 family | the image boots then resets with "invalid header" or flash read errors | wrong flash mode or size for the module; classic ESP32 with GPIO12 pulled high selects 1.8 V flash voltage (`pcb-design/references/esp32-hardware.md`) |
| ESP32 family | flashed, but the old version still runs | flashed the wrong port, or flash encryption is on and a plaintext image was written (development mode needs `idf.py encrypted-flash`) |
| STM32 | "No STM32 target found" / "Unable to get core ID" | wiring, VTref, GND; connect under reset (`mode=UR`) when firmware remaps SWD pins or sleeps at once; lower the SWD frequency (`freq=` option, common practice) |
| STM32 | read-protection errors | RDP level 1: a regression to level 0 mass-erases the chip; RDP level 2 is permanent on most families (`flashing-and-debugging.md` section 5.3) |
| STM32 | ROM bootloader does not answer on UART | BOOT0 high at reset (or option bytes `nBOOT0`/`nSWBOOT0`), the right USART pins for the part (AN2606), 8 data bits with even parity |
| AVR with Optiboot | `stk500_recv(): programmer is not responding` | wrong bootloader baud (115200 on Uno, 57600 on older Nanos, common practice), wrong board or port, the auto-reset capacitor missing on a custom board (press reset just as the upload starts) |
| AVR via ISP / UPDI | `Device signature = 0x000000` or `0xffffff` | wiring and target power; the clock fuses select a missing crystal (supply an external clock); slow the ISP clock with `-B` |
| RP2040 / RP2350 | "No accessible RP-series devices in BOOTSEL mode" | hold BOOTSEL while plugging in or resetting; Linux udev rule for 2E8A; `picotool load -f` only works when the running firmware has USB stdio with its reset interface |
| RP2350 | image rejected after secure boot was enabled | the image is unsigned or signed with a key whose hash is not in OTP (`mcuboot-and-secure-ota.md` section 5) |
| nRF52 / nRF53 / nRF54 | "access port protection" / cannot connect | APPROTECT is enabled: `nrfutil device recover` erases the chip and reopens the port; update the J-Link OB firmware |
| nRF with NSIB or KMU keys | keys not provisioned, image refused | flash with `west flash --recover` (or `--erase`) so the generated `keyfile.json` is provisioned (`mcuboot-and-secure-ota.md` section 6) |
| Zephyr (any) | wrong tool runs or "runner not supported" | `west flash -r <runner>`; check the board's `board.cmake` for supported runners |
| Native USB boards (SAMD, Leonardo, nRF52840 UF2) | upload times out after the 1200-baud touch | double-tap reset (UF2) or press reset when the upload starts; the bootloader port may have a different name |

After two failed attempts with the same symptom, stop and tell the user what was tried; do not escalate to chip erase, eFuse, option-byte or `recover` commands without the user's go-ahead, because some of them erase calibration data or are irreversible.

## 9. Worked example: an Arduino firmware with its own boot banner

An existing firmware (here `MyBoard/`: ESP32-S3, Arduino core 3.x, USB CDC On Boot enabled, console on the S3's own USB) opens the port with `Serial.begin(115200)` and prints a boot banner of the form `MYBOARD 1.2.1  expanders:ok  FRAM:ok ...` instead of a `[READY]` marker. The loop against it:

```sh
FQBN="esp32:esp32:esp32s3:CDCOnBoot=cdc,FlashSize=8M,PartitionScheme=default_8MB,PSRAM=enabled"
arduino-cli compile --fqbn "$FQBN" --export-binaries MyBoard/
python3 scripts/serial_scan.py --match 303a:1001            # the S3's USB-Serial/JTAG
arduino-cli upload -p /dev/ttyACM0 --fqbn "$FQBN" MyBoard/
python3 scripts/serial_expect.py --port /dev/ttyACM0 --baud 115200 --reset rts --pulse-ms 200 --yes \
    --expect 'MYBOARD 1\.2\.1' --fail 'WARNING: no FRAM|Guru Meditation|panic' --settle 3 --timeout 15 --json
```

The banner works as the marker when its text is fixed. In a new project, print `[READY] <fw> <version>` after the banner so the default `--expect` works and `--version-is` can check the build.

## 10. Corrections to common advice

| Common advice | Correction |
| --- | --- |
| "The monitor shows garbage, the board is broken." | Almost always a baud mismatch. PlatformIO's `monitor_speed` defaults to 9600; set it to the firmware's rate. |
| "`idf.py monitor` always runs at 115200." | Since ESP-IDF 5.0 it uses `CONFIG_ESP_CONSOLE_UART_BAUDRATE`; `-b` overrides it. |
| "`esptool.py write_flash ...`" | esptool v5 uses `esptool write-flash` and dashed option values (`default-reset`, `hard-reset`); the old names still work with a deprecation warning and will be removed in the next major release. |
| "`--after soft_reset`" | Not among the current `--after` choices (`hard-reset`, `no-reset`, `no-reset-stub`, `watchdog-reset`). |
| "RTS on the USB-Serial/JTAG fully resets the chip." | It is a core reset that does not re-sample the strapping pins; use `--after watchdog-reset` for a full system reset. |
| "Opening the serial port never resets an ESP32." | It depends on the auto-reset circuit and on the order the driver changes DTR and RTS; classic Arduinos always reset on open under Linux. |
| "Use nrfjprog." | Nordic has deprecated and archived nrfjprog; use nRF Util or `west flash`. |
| "Wait 5 seconds after flashing, then test." | Wait for a marker with a timeout; a fixed sleep is either too long or too short and hides boot loops. |
| "Pick the ttyUSB that appeared last." | Match VID:PID and serial number; use `/dev/serial/by-id`. |

## Sources

- ESP-IDF v6.1 IDF Monitor guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/idf-monitor.html (reset on connect, `--no-reset`, address decoding with addr2line, print filter)
- ESP-IDF idf.py guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/idf-py.html (`-p`, `-b`, `ESPPORT`, `ESPBAUD`, size formats, merge-bin)
- ESP-IDF 5.0 tools migration guide, https://docs.espressif.com/projects/esp-idf/en/v6.0/esp32/migration-guides/release-5.x/5.0/tools.html (monitor uses the console baud, `-b`)
- ESP-IDF esptool_py Kconfig, https://raw.githubusercontent.com/espressif/esp-idf/master/components/esptool_py/Kconfig.projbuild (`ESPTOOLPY_MONITOR_BAUD` follows `ESP_CONSOLE_UART_BAUDRATE`)
- ESP-IDF esp_stdio Kconfig, https://raw.githubusercontent.com/espressif/esp-idf/master/components/esp_stdio/Kconfig (console choices, `ESP_CONSOLE_UART_BAUDRATE`)
- ESP-IDF USB Serial/JTAG console guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/usb-serial-jtag-console.html (sleep disconnects, port loss when USB pins are reconfigured, auto-download)
- esptool advanced options, https://docs.espressif.com/projects/esptool/en/latest/esp32s3/esptool/advanced-options.html (`--before` / `--after` values, USB-Serial/JTAG core reset)
- esptool migration guide v5, https://docs.espressif.com/projects/esptool/en/latest/esp32s3/migration-guide.html (dashed command names, deprecation of old names and `.py` scripts)
- esptool boot mode selection, https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html (DTR to GPIO0, RTS to EN, two-transistor circuit, ROM line at 115200, HUPCL)
- esptool source, https://raw.githubusercontent.com/espressif/esptool/master/esptool/loader.py and targets/esp32s2.py, targets/esp32s3.py (USB-JTAG reset selection, USB-OTG PID equals image chip ID 2 / 9)
- Espressif openocd-esp32 udev rules, https://raw.githubusercontent.com/espressif/openocd-esp32/master/contrib/60-openocd.rules (303A:1001/1002, ST-LINK, J-Link, FTDI IDs)
- Espressif USB PIDs repository, https://github.com/espressif/usb-pids (application PIDs under VID 0x303A)
- Raspberry Pi USB PID registry, https://raw.githubusercontent.com/raspberrypi/usb-pid/main/Readme.md (2E8A PIDs)
- Linux USB ID database, http://www.linux-usb.org/usb.ids, Debian package usb.ids 2024.03.18 (bridge, probe and board IDs)
- WCH ch343ser_linux driver (copyright Nanjing Qinheng Microelectronics), https://raw.githubusercontent.com/WCHSoftGroup/ch343ser_linux/main/driver/ch343.c and README, https://raw.githubusercontent.com/WCHSoftGroup/ch343ser_linux/main/README.md (1A86:55D4 is the CH9102 chip, CH9102F or CH9102X; the chips are CDC-ACM compliant)
- nRF Connect SDK programming guide, https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/doc/nrf/app_dev/programming.rst (nRF Util default `west flash` runner from v3.0.0, archived nRF Command Line Tools, recover commands per series)
- nRF Connect SDK nRF70 firmware patches guide, https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/doc/nrf/app_dev/device_guides/nrf70/fw_patches_ext_flash.rst (`nrfutil device program` example with `--options`)
- PlatformIO `monitor_speed`, https://docs.platformio.org/en/latest/projectconf/sections/env/options/monitor/monitor_speed.html (default 9600)
- PlatformIO `pio device list`, https://docs.platformio.org/en/latest/core/userguide/device/cmd_list.html (`--json-output`)
- arduino-cli monitor, https://arduino.github.io/arduino-cli/1.5/commands/arduino-cli_monitor/ (`-c`, `--describe`)
- Arduino platform specification, https://arduino.github.io/arduino-cli/1.5/platform-specification/ (`use_1200bps_touch`, `wait_for_upload_port`, `serial.disableDTR`)
- pyserial API, https://pyserial.readthedocs.io/en/latest/pyserial_api.html (DTR/RTS applied on open, OS asserting lines on open, `serial_for_url`)
- Zephyr flash and debug host tools, https://docs.zephyrproject.org/latest/develop/flash_debug/host-tools.html (runners and `west flash` options)
- ESP-IDF fatal errors guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/fatal-errors.html and the esp32c3 version (panic output formats used by `decode_backtrace.py`)
- ESP-IDF log Kconfig, https://raw.githubusercontent.com/espressif/esp-idf/master/components/log/Kconfig.level (default and maximum level options)
