# Arduino and PlatformIO

Use this file to set up, build and flash Arduino-framework firmware on any common microcontroller family: which Arduino core to install, the Boards Manager URL for it, how arduino-cli and PlatformIO drive it, and the traps that break sketches when they move between boards. Neighbouring topics live elsewhere: chip choice in `microcontrollers/references/mcu-selection.md` and the per-family files (`avr-and-arduino.md`, `esp-family.md`, `stm32.md`, `rp2040-rp2350.md`, `nrf52-nrf54.md`, `samd-ch32-and-others.md`); moving off Arduino in `embedded-firmware/references/vendor-sdks.md` and `embedded-firmware/references/rtos-and-zephyr.md`; probes, bootloaders and recovery in `embedded-firmware/references/flashing-and-debugging.md`; ESP32-S3 Tools-menu settings and a pinned arduino-cli release build in `embedded-firmware/references/testing-and-release.md` (sections 8 and 9); host-side unit tests with mock Arduino headers in the same file.

## Quick rules

- Use the maintained core from the table in section 8. Pin the core version and every library version for anything that ships: `sketch.yaml` profiles for arduino-cli, `platform = ...@x.y.z` and `lib_deps = owner/name @ x.y.z` for PlatformIO.
- ESP32 on PlatformIO: the official `espressif32` platform (7.1.0, August 2026) still bundles Arduino-ESP32 2.0.17. Use the pioarduino platform for Arduino-ESP32 3.x.
- RP2040/RP2350 on PlatformIO: use the maxgerhardt `platform-raspberrypi` fork with `board_build.core = earlephilhower`. The official platform only carries the Arduino Mbed core.
- Do not start new work on the Arduino Mbed OS cores; they are deprecated since the Zephyr-based core went stable (0.90.0, July 2026).
- Never write `while (!Serial);` in firmware that runs without a PC; on native-USB boards it blocks forever. Wait with a timeout.
- On ESP32-S2/S3/C3/C6 boards flashed over the chip's own USB, set USB CDC On Boot to match where you want `Serial` to go. Enabled: `Serial` is the USB port. Disabled: `Serial` is UART0.
- Use `D2`, `A0` and `digitalPinToInterrupt(pin)` instead of bare numbers in code that moves between boards.
- Check logic voltage before wiring: classic Uno/Nano/Mega and Uno R4 are 5 V boards; ESP32, RP2040, SAMD, nRF52, STM32 and CH32 boards are 3.3 V and most of their pins are not 5 V tolerant.
- On AVR, wrap constant strings in `F("...")` and keep large tables in `PROGMEM`. A 328P has 2048 bytes of SRAM; keep at least 25 % free after globals for stack and heap (common practice).
- Do not build `String` objects in a loop on AVR. Use fixed `char` buffers and `snprintf`.
- Declare every variable shared with an ISR `volatile`, and copy multi-byte values with interrupts disabled on 8-bit parts.
- Time with `millis()` and unsigned subtraction (`if (millis() - t0 >= PERIOD)`); it survives the 49.7-day rollover. Keep `delay()` out of anything that also reads inputs.
- In arduino-cli, find FQBNs with `arduino-cli board listall <word>` and menu option IDs with `arduino-cli board details -b <fqbn>`; do not guess them.
- On ESP32 do not override `build.extra_flags` from the command line; the board definition puts required defines there. Add defines through `compiler.cpp.extra_flags` and keep `-MMD -c` in it.
- STM32duino uploads through STM32CubeProgrammer (SWD, serial or DFU). Install it separately and put it on `PATH`.
- Keep logic free of Arduino calls so it can be unit tested on the host (`pio test -e native`).

## 1. Arduino IDE 2.x and arduino-cli

Arduino IDE 2.x (2.3.x) is a front end for arduino-cli (1.5.1, June 2026); both share the data directory and sketchbook.

### Where things live

| Item | Linux | Windows | macOS |
| --- | --- | --- | --- |
| Data directory (cores, tools, index files) | `~/.arduino15` | `%USERPROFILE%\AppData\Local\Arduino15` | `~/Library/Arduino15` |
| Sketchbook (sketches, `libraries/`) | `~/Arduino` | `Documents\Arduino` | `~/Documents/Arduino` |
| Installed core | `<data>/packages/<vendor>/hardware/<arch>/<version>/` | same | same |
| User-installed libraries | `<sketchbook>/libraries/` | same | same |

### Add a third-party core

IDE: File > Preferences (Arduino IDE > Settings on macOS) > Additional boards manager URLs, then Tools > Board > Boards Manager. URLs per core: section 3.

CLI:

```sh
arduino-cli config init                                   # once; writes arduino-cli.yaml
arduino-cli config add board_manager.additional_urls \
  https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index
arduino-cli core search esp32
arduino-cli core install esp32:esp32@3.3.12               # pin the version
```

In CI, set `ARDUINO_BOARD_MANAGER_ADDITIONAL_URLS="url1 url2"` (space-separated) instead.

### Libraries

```sh
arduino-cli lib search ArduinoJson
arduino-cli lib install "ArduinoJson@7.4.2"               # name@version (example version)
```

`lib install --git-url` and `--zip-file` need `library.enable_unsafe_install: true` because they bypass the index; prefer vendoring such a library into the sketch's `src/`.

### Build, upload, monitor

```sh
arduino-cli sketch new Blink
arduino-cli board list                                    # connected boards and ports
arduino-cli board listall uno                             # FQBNs matching "uno"
arduino-cli board details -b arduino:avr:nano             # menu options (cpu=atmega328old ...)
arduino-cli compile --fqbn arduino:avr:uno --warnings all --export-binaries Blink/
arduino-cli upload  --fqbn arduino:avr:uno -p /dev/ttyACM0 Blink/
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```

An FQBN is `vendor:arch:board[:option=value,...]`, for example `arduino:avr:uno` or `arduino:renesas_uno:minima`. Menu options (CPU speed, partition scheme, USB mode) are appended as `:key=value` pairs; `board details` prints the valid keys.

Extra defines: `--build-property "compiler.cpp.extra_flags=-DPRODUCT_REV=2"`. On ESP32 cores 3.x the default value of the C and C++ extra-flags properties is `-MMD -c`, and overriding it without those two flags breaks the build, so write `"compiler.cpp.extra_flags=-MMD -c -DPRODUCT_REV=2"`. Never override `build.extra_flags` on ESP32; the board definition passes USB-mode and board defines through it.

### sketch.yaml profiles

A `sketch.yaml` beside the `.ino` pins platform and library versions; a profile build uses only what the profile lists, downloaded into an isolated directory.

```yaml
profiles:
  release:
    fqbn: esp32:esp32:esp32s3:CDCOnBoot=cdc,PartitionScheme=default_8MB
    platforms:
      - platform: esp32:esp32 (3.3.12)
        platform_index_url: https://espressif.github.io/arduino-esp32/package_esp32_index.json
    libraries:
      - ArduinoJson (7.4.2)
default_profile: release
default_port: /dev/ttyACM0
```

Build with `arduino-cli compile --profile release` (or plain `compile` once `default_profile` is set) and commit `sketch.yaml`. Menu option IDs change between core versions; confirm them with `board details`.

## 2. Sketch structure and libraries

### Sketch rules

- The folder name must equal the main `.ino` name (`Pump/Pump.ino`). Names: letters, digits, `_`, `.`, `-`, up to 63 characters, no spaces.
- Extra `.ino` files are concatenated after the main one alphabetically, `#include <Arduino.h>` is added and missing prototypes are generated. When generation fails (templates, default arguments), write the prototype yourself.
- `.cpp`, `.c`, `.h` and `.S` files in the root compile as normal C/C++; prefer them to extra `.ino` files.
- Everything under `src/` compiles recursively (no `.ino` allowed); vendor libraries there so the sketch builds without Library Manager.
- `data/` holds files that are not compiled. Other subfolders are ignored, so host tests can live in `tests/` (`embedded-firmware/references/testing-and-release.md`).

### library.properties

A library for Library Manager or for reuse across projects uses the 1.5 layout:

```
MyDriver/
  library.properties
  src/MyDriver.h
  src/MyDriver.cpp
  src/internal/regs.h        # sub-folder: compiled, not auto-included
  examples/Basic/Basic.ino
  keywords.txt               # optional syntax colouring
```

```
name=MyDriver
version=1.2.0
author=Your Name <you@example.com>
maintainer=Your Name <you@example.com>
sentence=Driver for the XYZ sensor over I2C.
paragraph=Supports continuous and one-shot modes.
category=Sensors
url=https://example.com/mydriver
architectures=*
depends=Adafruit BusIO (>=1.14.0)
includes=MyDriver.h
```

| Field | Rule |
| --- | --- |
| `name` | Letters, digits, spaces, `_ . -`; names starting with "Arduino" are reserved |
| `version` | Semver (`1.2.0`); `r5` or `1.1c` are rejected |
| `architectures` | Comma list (`avr,samd,esp32`) or `*`; also used to break ties between libraries with the same header |
| `depends` | Comma list, optional version constraint in parentheses |
| `includes` | Headers added by Sketch > Include Library; default is every `.h` in `src/` |
| `precompiled` | `true` or `full`; binaries go in `src/<build.mcu>/libName.a` |
| `dot_a_linkage` | `true` archives the objects into a `.a` before linking |
| `ldflags` | Extra linker flags, for example `-lm` |

Only `src/` is on the include path; put private headers in a subfolder so they are not auto-included. Do not mix the flat (pre-1.5, `utility/`) layout with `src/`.

### When two libraries provide the same header

Architecture compatibility and name match decide first; on a tie, location wins in this order: `--libraries` paths, `<sketchbook>/libraries`, libraries bundled with the core, the IDE's built-in libraries. A stray `WiFi` or `SD` copy in the sketchbook therefore overrides the core's version; the build log line "Multiple libraries were found" names the one used.

## 3. Arduino cores per family

| Family | Core (Boards Manager name) | Boards Manager URL |
| --- | --- | --- |
| ATmega328P/2560/32U4 Arduino boards | Arduino AVR Boards | built in |
| ATmega8/48/88/168/328 (A, P, PA, PB), bare chips | MiniCore (MCUdude) | `https://mcudude.github.io/MiniCore/package_MCUdude_MiniCore_index.json` |
| ATmega64/128/1280/1281/2560/2561, AT90CAN | MegaCore (MCUdude) | `https://mcudude.github.io/MegaCore/package_MCUdude_MegaCore_index.json` |
| tinyAVR 0/1/2-series | megaTinyCore (Spence Konde) | `http://drazzy.com/package_drazzy.com_index.json` |
| AVR DA/DB/DD/EA (Dx/Ex) | DxCore (Spence Konde) | same drazzy URL |
| SAMD21/SAMD51 | Arduino SAMD Boards; Adafruit SAMD | built in; `https://adafruit.github.io/arduino-board-index/package_adafruit_index.json` |
| Renesas RA4M1 (Uno R4 Minima/WiFi) | Arduino UNO R4 Boards (`arduino:renesas_uno`) | built in |
| Arduino nRF52840, RP2040, STM32H7 boards | Arduino Zephyr Boards (0.90.0); Mbed OS cores deprecated | built in |
| nRF52832/nRF52840 with Adafruit-style bootloader | Adafruit nRF52 | Adafruit URL above |
| RP2040, RP2350 | Arduino-Pico (earlephilhower) | `https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json` |
| ESP32, S2, S3, C3, C5, C6, H2, P4 | esp32 by Espressif Systems (3.3.12) | `https://espressif.github.io/arduino-esp32/package_esp32_index.json` |
| ESP8266 | esp8266 by ESP8266 Community (3.1.2) | `https://arduino.esp8266.com/stable/package_esp8266com_index.json` |
| STM32 (most series) | STM32 MCU based boards, STM32duino (3.0.0) | `https://github.com/stm32duino/BoardManagerFiles/raw/main/package_stmicroelectronics_index.json` |
| CH32V003/V10x/V20x/V30x, CH32X035 | WCH, openwch arduino_core_ch32 | `https://github.com/openwch/board_manager_files/raw/main/package_ch32v_index.json` |
| Teensy 3.x/4.x | Teensy, Teensyduino (1.62) | `https://www.pjrc.com/teensy/package_teensy_index.json` |

Versions in parentheses are the releases current in October 2026; recheck before pinning.

### AVR

- **Arduino AVR Boards** (Uno, Nano, Mega, Leonardo, Micro). The Uno entry uses Optiboot: 32256 bytes of flash for the sketch, 2048 bytes SRAM, protocol `arduino` at 115200 baud, fuses low 0xFF, high 0xDE, extended 0xFD.
- **MiniCore** for a bare ATmega328P/PB: choose clock source, BOD level and bootloader (Urboot) in the Tools menu, then Tools > Burn Bootloader through an ISP programmer to write the fuses. The 328PB adds a second UART, SPI and I2C.
- **MegaCore** for ATmega128/1281/2561 parts the official core does not cover.
- **megaTinyCore** and **DxCore** program over the one-wire UPDI pin, using a USB-serial adapter with a resistor or Schottky diode between TX and RX as a SerialUPDI programmer (`embedded-firmware/references/flashing-and-debugging.md`). The core writes fuses on every UPDI upload.

### SAMD

Arduino SAMD covers Zero, MKR and Nano 33 IoT; Adafruit's index adds Feather M0/M4, ItsyBitsy and Metro. Uploads go through the BOSSA bootloader, entered by a 1200-baud touch or a double tap of reset (common practice).

### Renesas RA4M1 (Uno R4)

`Serial` is USB CDC from the RA4M1; pins 0 and 1 are `Serial1`. Libraries that write AVR registers (`PORTB`, `TCCR1A`) do not compile; look for an R4 version.

### Mbed OS cores, the Zephyr core, and the alternatives

Arm has closed Mbed, and the Arduino Mbed OS cores (`arduino:mbed_nano`, `arduino:mbed_rp2040`, Portenta, GIGA, Nicla) entered a deprecation phase when "Arduino Zephyr Boards" 0.90.0 went stable in July 2026 (not pushed automatically). The Zephyr core supports UNO Q, Portenta H7/C33, Opta, GIGA R1, Nano Matter, Nano 33 BLE, Nano RP2040 Connect and Nicla Sense ME/Vision, needs Arduino IDE 2.x, and updates the board's loader on upload.

- Arduino-branded board, new project: the Zephyr core, after checking that each library builds on it (libraries calling Mbed APIs do not).
- nRF52840 with an Adafruit-style UF2 bootloader (Adafruit, Seeed XIAO nRF52840, many modules): Adafruit nRF52. Serial uploads need `adafruit-nrfutil` (bundled on Windows and macOS; `pip3 install adafruit-nrfutil --user` on Linux). Replacing the bootloader needs a J-Link and Nordic's command-line tools.
- Any RP2040/RP2350 board: Arduino-Pico.

### RP2040 and RP2350 (Arduino-Pico)

Covers RP2040 and RP2350 boards (Arm or RISC-V Hazard3 cores on the RP2350). `Serial` is USB CDC (baud ignored); `Serial1` is UART0, `Serial2` UART1; select pins with `Serial1.setRX(pin)` / `setTX(pin)` before `begin()`. A 1200-baud connection reboots into the BOOTSEL bootloader, which is how uploads work. Pin numbers are GPIO numbers. Set a flash filesystem size in the Tools menu or LittleFS will not mount.

### ESP32 (Arduino-ESP32)

3.3.12 runs on ESP-IDF 5.5.5. 4.0.0-RC1 on IDF 6.1 is a pre-release (September 2026); stay on 3.3.x for products until 4.0 is final and your libraries build on it. The 2.x-to-3.0 migration renamed APIs that old tutorials still use:

| 2.x | 3.x |
| --- | --- |
| `ledcSetup()` + `ledcAttachPin()` | `ledcAttach(pin, freq, resolution)`; other `ledc*` calls take the pin |
| `timerBegin(num, divider, up)` | `timerBegin(frequency)`; `timerAlarm()` replaces `timerAlarmWrite/Enable` |
| `hallRead()` | removed |
| `WiFiServer::available()` | `accept()` |
| `WiFiClient::flush()` to clear RX | `clear()` |

ESP32-S3 Tools-menu settings: `embedded-firmware/references/testing-and-release.md` section 8. Module hardware: `pcb-design/references/esp32-hardware.md`.

### ESP8266

Treat it as maintenance-only for new designs and prefer an ESP32-C3 or C6 (`microcontrollers/references/esp-family.md`).

### STM32 (STM32duino)

Pick a generic series entry (Generic STM32F1 series), then the exact part under Board part number. Pins are named `PA0`, `PC13`. Enable USB support (CDC) in the Tools menu for `Serial` over USB.

| Upload method | Needs |
| --- | --- |
| Mass Storage | Nucleo/Discovery with on-board ST-LINK |
| STM32CubeProgrammer (SWD) | ST-LINK V2/V3 on SWDIO, SWCLK, GND; STM32CubeProgrammer installed and on `PATH` |
| STM32CubeProgrammer (Serial) | BOOT0 high, USB-serial adapter on the system bootloader UART |
| STM32CubeProgrammer (DFU) | BOOT0 high, USB, a part with a USB system bootloader; udev rules on Linux |
| HID / Maple bootloaders | A third-party bootloader already flashed |

Release 3.0.0 (July 2026) moved onto ArduinoCore-API and renamed the `HardwareSerial` class to `Uart`; libraries that name `HardwareSerial` need an update or must stay on 2.12.0.

### WCH CH32 (openwch arduino_core_ch32)

Supports CH32V003, V10x, V20x, V30x and CH32X035 boards; needs Arduino IDE 2.0 or later and a WCH-LinkE. Keep the LinkE firmware at the version MounRiver Studio ships, or uploads fail. Linux: run the script in the core's `beforeinstall` folder once. macOS: install `libusb` with Homebrew. On the CH32V003 (16 KB flash, 2 KB RAM) the ch32fun bare-metal environment often fits where Arduino does not (`embedded-firmware/references/vendor-sdks.md`).

### Teensy (Teensyduino)

Teensyduino 1.62 supports Arduino IDE 2.0.4 and later. Uploads go through the Teensy Loader. PJRC's release history lists headless compile on arduino-cli from version 1.57, "but not yet upload", and nothing the page says about 1.58 to 1.62 mentions CLI upload; in CI, compile only.

## 4. PlatformIO

PlatformIO (Core CLI and VS Code extension) builds the same Arduino cores with per-project pinned toolchains.

```
project/
  platformio.ini
  src/main.cpp           # firmware sources
  include/               # project headers
  lib/MyDriver/src/      # private libraries, one folder each
  test/test_logic/       # unit tests; folder names start with test_
  data/                  # filesystem image for uploadfs
  partitions.csv         # ESP32 custom partition table, if any
```

A `.ino` in `src/` gets the IDE's prototype generation; prefer `main.cpp` with explicit prototypes and `#include <Arduino.h>`.

### platformio.ini

```ini
[platformio]
default_envs = s3

[env]                                   ; shared by every environment
monitor_speed = 115200
build_flags = -Wall -Wextra
lib_deps =
  bblanchon/ArduinoJson @ 7.4.2         ; owner/name @ exact version (example)

[env:s3]
platform = https://github.com/pioarduino/platform-espressif32/releases/download/stable/platform-espressif32.zip
board = esp32-s3-devkitc-1
framework = arduino
board_build.partitions = partitions.csv
board_build.filesystem = littlefs
build_flags =
  ${env.build_flags}
  -DARDUINO_USB_CDC_ON_BOOT=1
  -DCORE_DEBUG_LEVEL=3
monitor_filters = esp32_exception_decoder, time

[env:uno]
platform = atmelavr
board = uno
framework = arduino

[env:native]                            ; host build for unit tests, no framework
platform = native
test_framework = unity
```

Other common keys: `board_build.*`/`board_upload.*` override board-manifest values (`f_cpu`, `mcu`, `flash_mode`); `build_unflags` and `build_src_filter` remove flags or sources; `extends` inherits another environment for board variants.

```sh
pio run                       # build default_envs
pio run -e uno -t upload      # build and upload one environment
pio run -t uploadfs           # filesystem image from data/
pio device monitor -e s3
pio test -e native
pio check                     # static analysis
```

### Platform notes per family

The platform and framework per family are in section 8. Points that bite:

- **ESP32:** the official `espressif32` platform (7.1.0, August 2026) bundles Arduino-ESP32 2.0.17 with ESP-IDF 6.1. Use it for `framework = espidf` projects or legacy 2.x code only. For Arduino 3.x use pioarduino; replace `stable` in its URL with a specific release from its releases page, because `stable` moves.
- **RP2040/RP2350:** `platform = https://github.com/maxgerhardt/platform-raspberrypi.git` plus `board_build.core = earlephilhower` (needed only on boards that also exist for the Mbed core, such as `pico`), and `board_build.filesystem_size = 0.5m` or the filesystem build fails. RP2350 RISC-V: `board = rpipico2`, `board_build.mcu = rp2350-riscv`. Pin the fork to a commit (`.git#<sha>`).
- **STM32:** `ststm32` defaults to STM32duino for `framework = arduino`; `board_build.core = maple` or `stm32l0` selects other cores. The same platform builds `stm32cube`, `cmsis`, `libopencm3` and `zephyr` projects.
- **tinyAVR/AVR Dx:** `atmelmegaavr` carries megaTinyCore, DxCore and MegaCoreX. The core's own uploader writes fuses during upload; PlatformIO does not, so run `pio run -t fuses` once.
- **CH32V/CH32X:** `platform = https://github.com/Community-PIO-CH32V/platform-ch32v.git`. Frameworks: WCH None OS SDK, Arduino (openwch core), ch32fun, FreeRTOS, RT-Thread, Harmony LiteOS, TencentOS. Its OpenOCD needs WCH-LinkE firmware 2.10 or 2.11; install the WCH udev rules on Linux; macOS may need a Linux VM.

### Build flags and ESP32 options

- Defines: `-DNAME=value`; strings need escaping: `-DFW_VERSION=\"1.2.0\"`.
- Remove a default flag with `build_unflags` (`-flto`, or `-std=gnu++11` before adding `-std=gnu++17`).
- ESP32 Arduino log level: `-DCORE_DEBUG_LEVEL=0..5` (None, Error, Warn, Info, Debug, Verbose).
- ESP32-S3 USB: `-DARDUINO_USB_CDC_ON_BOOT=1` sends `Serial` to the native USB port; `-DARDUINO_USB_MODE=0` selects USB-OTG (TinyUSB) instead of the hardware CDC/JTAG peripheral, after which flashing usually needs the BOOT button.
- PSRAM: `-DBOARD_HAS_PSRAM`. For octal-PSRAM S3 modules set the memory type (`board_build.arduino.memory_type = qio_opi`; without it the build picks `<board_build.flash_mode>_qspi`, per the build script that Espressif's arduino-esp32 lib-builder generates) or use a board ID that declares it.
- Partitions: `board_build.partitions = partitions.csv` or a built-in table (`no_ota.csv`); Arduino default `default.csv`. CSV format: `embedded-firmware/references/vendor-sdks.md`.
- Filesystem: `board_build.filesystem = littlefs` (default `spiffs`); `pio run -t uploadfs` writes `data/`.

### Upload protocols

| Platform | `upload_protocol` values | Notes |
| --- | --- | --- |
| espressif32 | `esptool` (default), `espota`, `esp-builtin`, `esp-prog`, `cmsis-dap`, `jlink`, FT2232H probes | `esp-builtin` is the S3/C3/C6 USB-JTAG; `espota` with `upload_port = <ip or name.local>` |
| ststm32 (Blue Pill) | `stlink` (default), `dfu`, `jlink`, `cmsis-dap`, `blackmagic`, `mbed` | |
| atmelavr | board default serial bootloader (`arduino`, `urclock`), `usbtiny`, `usbasp`, `custom` | `custom` + `upload_flags` + `upload_command` for other ISP programmers |
| atmelmegaavr | `custom` | `upload_command = pymcuprog write --erase -d $BOARD_MCU -t uart -u $UPLOAD_PORT -b $UPLOAD_SPEED -f $SOURCE` |
| raspberrypi fork | `picotool` (default in the Pico, Pico W and Pico 2 board files), `cmsis-dap`, `jlink`, `picoprobe`, `raspberrypi-swd`, `blackmagic` | Same values for `debug_tool`; the Raspberry Pi Debug Probe is CMSIS-DAP |
| ch32v | WCH-LinkE (OpenOCD); USB ISP via `wchisp` | ST-Link and J-Link not supported |

Worked example: bare ATmega328P, external 16 MHz crystal, USBasp, from MiniCore's PlatformIO template:

```ini
[env:fuses]
platform = atmelavr
framework = arduino
board = ATmega328P
board_build.f_cpu = 16000000L
board_hardware.oscillator = external
board_hardware.bod = 2.7v
board_hardware.eesave = yes
board_bootloader.type = urboot
board_bootloader.speed = 115200
upload_protocol = usbasp
upload_flags = -B8
```

`pio run -e fuses -t bootloader` writes fuses and bootloader once; then upload over serial with `upload_protocol = urclock`. `-B8` slows the ISP clock for a chip still on its factory 1 MHz clock (8 MHz RC divided by 8, factory low fuse 0x62).

### Monitor filters

`monitor_filters` takes a comma list: `default` (strip control codes), `direct` (keep ANSI colours), `nocontrol`, `printable`, `hexlify`, `time` (millisecond timestamp per line), `log2file`, `send_on_enter`, `debug`, `esp32_exception_decoder`, `esp8266_exception_decoder`. The exception decoder needs the ELF of the running build; do not rebuild between crash and decode.

### Library dependencies

- `lib_deps` takes registry names (`owner/name @ 7.4.2`; `@ ^7.4.0` allows compatible updates, `@ ~7.4.0` patch updates), framework libraries by name (`SPI`, `Wire`), git URLs pinned to a tag or commit (`https://github.com/org/lib.git#v2.0`) and named archives (`Name=https://.../archive.zip`).
- Shared dependencies go in `[env]`; extend per environment with `lib_deps = ${env.lib_deps} other/lib`.
- Private libraries in `lib/<Name>/src/` are linked when a source includes their header. Libraries outside the project: `symlink://../shared/MyLib` in `lib_deps` (common practice) or `lib_extra_dirs`.
- Downloads land in `.pio/libdeps/<env>/`; never edit there. Commit `platformio.ini`, not `.pio/`.

## 5. Unit testing with pio test

Each folder under `test/` whose name starts with `test_` is an independent test program with its own `main()` (native) or `setup()`/`loop()` (Arduino). Files in the root of `test/` compile into every suite. Unity is the default; GoogleTest and doctest are selectable with `test_framework`. `src/` is not built into tests unless `test_build_src = yes`; keep testable logic in `lib/` so tests and firmware share it.

```cpp
// test/test_debounce/test_main.cpp
#include <unity.h>
#include "debounce.h"      // from lib/Debounce/src/

void test_bounce_is_filtered() {
  Debounce d(20);                          // 20 ms window
  d.update(true, 0); d.update(false, 5); d.update(true, 10);
  TEST_ASSERT_FALSE(d.stable(15));
  TEST_ASSERT_TRUE(d.stable(31));
}

int main() {
  UNITY_BEGIN();
  RUN_TEST(test_bounce_is_filtered);
  return UNITY_END();
}
```

| Command | Effect |
| --- | --- |
| `pio test -e native` | Build and run on the host (needs a host GCC/Clang) |
| `pio test -e uno` | Build, upload, read results over serial from the board |
| `pio test -e native -f "test_debounce"` | Run matching suites only (`-i` ignores) |
| `pio test -e native --junit-output-path reports/junit.xml` | JUnit report for CI (folder must exist) |

Native tests run in milliseconds; keep embedded tests for drivers and timing. QEMU, Renode and simavr simulators are also supported. Mock headers for Arduino IDE projects: `embedded-firmware/references/testing-and-release.md`.

## 6. Continuous integration

PlatformIO on GitHub Actions (layout from the PlatformIO documentation; actions pinned to the same release tags as `embedded-firmware/examples/ci/firmware.yml`, checked October 2026):

```yaml
name: firmware
on: [push, pull_request]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7.0.1
      - uses: actions/cache@v6.1.0
        with:
          path: |
            ~/.cache/pip
            ~/.platformio/.cache
          key: ${{ runner.os }}-pio
      - uses: actions/setup-python@v7.0.0
        with:
          python-version: '3.14'
      - run: pip install --upgrade platformio
      - run: pio test -e native --junit-output-path junit.xml
      - run: pio run
```

`pio ci --board=<id>` with `PLATFORMIO_CI_SRC` builds library examples for several boards. Check the action versions when creating a repository. The full workflow (host tests, PlatformIO, ESP-IDF, Zephyr and Arduino builds, optional HIL, release) is `embedded-firmware/examples/ci/firmware.yml`.

arduino-cli in CI: export `ARDUINO_BOARD_MANAGER_ADDITIONAL_URLS`, run `arduino-cli core update-index`, then `arduino-cli compile --profile release --export-binaries .`; the profile installs its pinned core and libraries. Archive the `.bin`/`.hex`/`.elf` of each tagged build; the ELF decodes crash backtraces later.

## 7. Common pitfalls

### Serial on native-USB boards

| Board / core | `Serial` is | UART on pins |
| --- | --- | --- |
| Uno R3, Nano, Mega (ATmega328P/2560) | UART0 through the USB-serial chip | same `Serial` |
| Leonardo, Micro (ATmega32U4) | native USB CDC | `Serial1` |
| Uno R4 Minima/WiFi | USB CDC | `Serial1` on D0/D1 |
| Arduino Zero | EDBG programming port (a SERCOM UART to the debugger) | `Serial1` on D0/D1; `SerialUSB` is native USB |
| MKR, Adafruit SAMD, Adafruit nRF52 | native USB CDC | `Serial1` |
| Arduino-Pico (RP2040/RP2350) | USB CDC | `Serial1` (UART0), `Serial2` (UART1) |
| ESP32-S2/S3/C3/C6, USB CDC On Boot enabled | native USB | `Serial0` (UART0), `Serial1` |
| ESP32-S3, USB CDC On Boot disabled | UART0 | USB CDC not used for `Serial` |
| Teensy | native USB | `Serial1` and up |

The Zero and MKR rows follow ArduinoCore-samd's variant files (Zero: `Serial` is the EDBG UART, `SerialUSB` the native port; MKR: `Serial` is an alias of `SerialUSB`, `Serial1` on pins 13/14) and Arduino's `Serial` reference; the Teensy row follows PJRC's serial page (`Serial` is USB; the hardware UARTs are `Serial1` and up, listed to `Serial8`). Other boards: check the board page when it matters.

Consequences:

- Output printed in `setup()` before the host opens the port is lost on native USB. Wait with a bound:

```cpp
void setup() {
  Serial.begin(115200);
  const uint32_t t0 = millis();
  while (!Serial && millis() - t0 < 2000) { }   // never block forever
  Serial.println(F("boot"));
}
```

- A crash removes the port; enter the bootloader by hand (double-tap reset on SAMD/nRF52 UF2 boards, BOOTSEL on RP2040, BOOT + RESET on ESP32-S3).
- Printing to a USB port with no host can stall on a full buffer on some cores. On ESP32 hardware CDC set `Serial.setTxTimeoutMs(0)` (common practice) or log to UART0.
- A USB-serial bridge (CH340, CP2102) keeps a stable port across resets; prefer it for field-debug logs.

### Pin numbering

- Arduino AVR: digital pin numbers are board pins (D2 is PD2 on the Uno), `A0` = 14 on the Uno.
- ESP32 cores: numbers are GPIO numbers. Exception: the Arduino Nano ESP32 defaults to Arduino pin numbering (D2 is GPIO5); Tools > Pin Numbering > By GPIO number (legacy) switches. `D2`-style names work in both modes.
- Arduino-Pico: numbers are GPIO numbers (GP15 = 15).
- STM32duino: use the port names `PA5`, `PC13`; board variants also define `D13`-style aliases.
- Interrupts: always `attachInterrupt(digitalPinToInterrupt(pin), isr, FALLING)`. Uno R3/R4 and Nano support only pins 2 and 3; Leonardo/Micro 0, 1, 2, 3, 7; Mega 2, 3, 18 to 21; SAMD, nRF52, ESP32, RP2040 boards support (almost) all pins.

### 5 V and 3.3 V boards

Uno R3, Nano, Mega, Leonardo and Uno R4 drive 5 V logic. ESP32, RP2040, SAMD, nRF52, STM32, CH32 and Teensy 4.x boards run at 3.3 V; feeding them 5 V signals damages pins unless the datasheet marks the pin 5 V tolerant (some STM32 "FT" pins, not when used as analogue inputs). A 3.3 V output driving a 5 V AVR input has little margin above its input-high threshold (0.6 x VCC = 3.0 V; unverified: Microchip's ATmega328P datasheet PDF refuses automated fetches). Level shifting and protection: `electronics-fundamentals/references/digital-interfaces.md`.

`analogRead()` returns 10 bits by default on AVR and Uno R4 and 12 bits on ESP32; SAMD and RP2040 need `analogReadResolution(12)`.

### AVR memory

A 328P has 32 KB flash (32256 bytes usable under Optiboot), 2048 bytes SRAM and 1 KB EEPROM. The build prints "Global variables use N bytes"; everything left is shared by stack and heap.

```cpp
Serial.println("Pump fault: pressure low");      // 25 bytes copied into SRAM at startup
Serial.println(F("Pump fault: pressure low"));   // stays in flash

const uint8_t gamma8[256] PROGMEM = { /* ... */ };
uint8_t v = pgm_read_byte(&gamma8[i]);           // read from flash
```

Worked example (computed): 40 messages of 30 characters without `F()` cost 40 x 31 = 1240 bytes, 61 % of the 328P's SRAM, before any variable is declared.

### String and heap fragmentation

Each `String` concatenation can allocate and free heap; on a 2 KB AVR the heap fragments and allocations fail silently. Use `char buf[32]; snprintf(buf, sizeof buf, "T=%d.%d", t / 10, t % 10);` (AVR `snprintf` has no `%f` by default). ESP32 products that run for months fragment too: use fixed buffers in long-lived tasks and watch `ESP.getMinFreeHeap()` in soak tests. If `String` is unavoidable, call `reserve()` once.

### Interrupts and volatile

```cpp
volatile uint32_t pulses = 0;
void IRAM_ATTR onPulse() { pulses++; }           // IRAM_ATTR only on ESP32

uint32_t readPulses() {
  noInterrupts();                                // 32-bit read is 4 byte reads on AVR
  uint32_t n = pulses;
  interrupts();
  return n;
}
```

- Inside an ISR `delay()` does not work, `millis()` does not advance and `micros()` drifts after 1 to 2 ms. Keep ISRs to counting and timestamping.
- On dual-core ESP32 parts, `noInterrupts()` stops only the calling core; use a `portMUX_TYPE` spinlock with `portENTER_CRITICAL()` (see `embedded-firmware/references/architecture.md`).
- Pulse inputs, debouncing and counting patterns: `embedded-firmware/references/io-patterns.md`.

### delay() versus millis()

```cpp
const uint32_t PERIOD_MS = 500;
uint32_t lastBlink = 0;

void loop() {
  readButtons();                                 // runs every pass
  if (millis() - lastBlink >= PERIOD_MS) {       // correct across rollover
    lastBlink += PERIOD_MS;
    toggleLed();
  }
}
```

`millis()` wraps after 2^32 ms = 49.7 days (computed). `millis() - last >= PERIOD` with `uint32_t` stays correct across the wrap; `millis() >= last + PERIOD` does not. A `delay(1000)` in `loop()` makes every button press take up to a second to register and starves watchdogs and network stacks.

### Other recurring faults

- Wrong board selected: the build succeeds with wrong pins or flash size. Add `#error` guards on the target macro (`ARDUINO_AVR_UNO`, `CONFIG_IDF_TARGET_ESP32S3`).
- Upload fails on a custom board: check the auto-reset circuit (DTR through 100 nF to RESET on AVR; EN/IO0 transistors on ESP32), then the boot pins. See `embedded-firmware/references/flashing-and-debugging.md`.
- Libraries that write AVR registers compile only on AVR; check `architectures` in `library.properties`.

## 8. Family summary

| Family | Recommended Arduino core | PlatformIO platform / framework | Upload tool | Notes |
| --- | --- | --- | --- | --- |
| ATmega328P/2560 Arduino boards | Arduino AVR Boards | `atmelavr` / `arduino` | avrdude, `arduino` protocol via Optiboot | 2 KB SRAM on the 328P; use `F()` |
| Bare ATmega8/48/88/168/328(PB) | MiniCore | `atmelavr`, `board = ATmega328P` | avrdude: Urboot over serial, USBasp/ISP for fuses | Burn Bootloader sets fuses |
| ATmega64/128/1281/2561 | MegaCore | `atmelavr` | avrdude | |
| tinyAVR 0/1/2 | megaTinyCore | `atmelmegaavr` | SerialUPDI (pymcuprog or avrdude) | One UPDI pin; core writes fuses |
| AVR Dx/Ex | DxCore | `atmelmegaavr` | SerialUPDI | Same URL as megaTinyCore |
| SAMD21/51 | Arduino SAMD or Adafruit SAMD | `atmelsam` / `arduino` | bossac (1200-baud touch or double-tap reset) | 3.3 V |
| Renesas RA4M1 (Uno R4) | Arduino UNO R4 Boards | `renesas-ra` / `arduino` (`uno_r4_minima`, `uno_r4_wifi`) | handled by the core | `Serial` = USB, `Serial1` = D0/D1 |
| nRF52840, Adafruit-style bootloader | Adafruit nRF52 | `nordicnrf52` / `arduino` | adafruit-nrfutil (serial DFU) or UF2 drag-and-drop | J-Link to replace bootloader |
| Arduino nRF52/RP2040/H7 boards | Arduino Zephyr Boards | `nordicnrf52`/`ststm32` with Mbed (deprecated) | core loader | Mbed cores deprecated |
| RP2040 / RP2350 | Arduino-Pico (earlephilhower) | maxgerhardt `platform-raspberrypi` / `arduino`, `board_build.core = earlephilhower` | UF2/picotool via 1200-baud reset; CMSIS-DAP probe | Set filesystem size |
| ESP32 family | esp32 3.3.x (Espressif) | pioarduino `platform-espressif32` / `arduino` | esptool; `esp-builtin` JTAG on S3/C3/C6 | Official PIO platform stuck at Arduino 2.0.17 |
| ESP8266 | esp8266 3.1.2 | `espressif8266` / `arduino` | esptool | Maintenance-only for new designs |
| STM32 | STM32duino 3.0.0 | `ststm32` / `arduino` | STM32CubeProgrammer (SWD, DFU, serial); `stlink` in PIO | 3.0.0 renamed `HardwareSerial` |
| CH32V/CH32X | openwch arduino_core_ch32 | Community-PIO-CH32V `platform-ch32v` | WCH-LinkE | LinkE firmware must match tools |
| Teensy 3.x/4.x | Teensyduino 1.62 | `teensy` / `arduino` | Teensy Loader | CLI upload limited |

## Sources

- https://github.com/espressif/arduino-esp32/releases
- https://github.com/espressif/arduino-esp32/releases/tag/4.0.0-RC1
- https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html
- https://docs.espressif.com/projects/arduino-esp32/en/latest/migration_guides/2.x_to_3.0.html
- https://docs.espressif.com/projects/arduino-esp32/en/latest/api/usb_cdc.html
- https://github.com/pioarduino/platform-espressif32
- https://github.com/platformio/platform-espressif32/releases
- https://thingpulse.com/usb-settings-for-logging-with-the-esp32-s3-in-platformio/
- https://github.com/SpenceKonde/megaTinyCore/blob/master/Installation.md
- https://github.com/SpenceKonde/DxCore/blob/master/Installation.md
- https://github.com/MCUdude/MiniCore
- https://github.com/MCUdude/MiniCore/blob/master/PlatformIO.md
- https://github.com/MCUdude/MegaCore
- https://github.com/earlephilhower/arduino-pico
- https://arduino-pico.readthedocs.io/en/latest/platformio.html
- https://arduino-pico.readthedocs.io/en/latest/serial.html
- https://github.com/maxgerhardt/platform-raspberrypi
- https://github.com/stm32duino/Arduino_Core_STM32
- https://github.com/stm32duino/Arduino_Core_STM32/releases
- https://github.com/stm32duino/Arduino_Core_STM32/wiki/Upload-methods
- https://github.com/openwch/arduino_core_ch32
- https://github.com/adafruit/Adafruit_nRF52_Arduino
- https://github.com/esp8266/Arduino
- https://www.pjrc.com/teensy/td_download.html
- https://github.com/arduino/ArduinoCore-zephyr
- https://www.hackster.io/news/arduino-s-zephyr-rtos-based-cores-exit-beta-with-legacy-mbed-cores-to-be-deprecated-56ec71ef1f7f
- https://github.com/arduino/ArduinoCore-avr/blob/master/boards.txt
- https://github.com/arduino/reference-en/blob/master/Language/Functions/External%20Interrupts/attachInterrupt.adoc
- https://forum.arduino.cc/t/uno-r4-and-serial-rx-tx/1146022/2
- https://support.arduino.cc/hc/en-us/articles/10483225565980-Select-pin-numbering-for-Nano-ESP32-in-Arduino-IDE
- https://arduino.github.io/arduino-cli/1.5/library-specification/
- https://arduino.github.io/arduino-cli/1.5/sketch-specification/
- https://arduino.github.io/arduino-cli/1.5/sketch-project-file/
- https://arduino.github.io/arduino-cli/1.5/sketch-build-process/
- https://arduino.github.io/arduino-cli/1.5/configuration/
- https://github.com/arduino/arduino-cli/releases
- https://docs.platformio.org/en/latest/core/userguide/device/cmd_monitor.html
- https://docs.platformio.org/en/latest/advanced/unit-testing/index.html
- https://docs.platformio.org/en/latest/advanced/unit-testing/structure/hierarchy.html
- https://docs.platformio.org/en/latest/core/userguide/cmd_test.html
- https://docs.platformio.org/en/latest/projectconf/sections/env/options/test/test_build_src.html
- https://docs.platformio.org/en/latest/projectconf/sections/env/options/library/lib_deps.html
- https://docs.platformio.org/en/latest/integration/ci/github-actions.html
- https://docs.platformio.org/en/latest/platforms/espressif32.html
- https://docs.platformio.org/en/latest/boards/espressif32/esp32-s3-devkitc-1.html
- https://docs.platformio.org/en/latest/platforms/ststm32.html
- https://docs.platformio.org/en/latest/boards/ststm32/bluepill_f103c8.html
- https://docs.platformio.org/en/latest/platforms/atmelavr.html
- https://docs.platformio.org/en/latest/platforms/atmelmegaavr.html
- https://docs.platformio.org/en/latest/platforms/raspberrypi.html
- https://docs.platformio.org/en/latest/platforms/nordicnrf52.html
- https://github.com/Community-PIO-CH32V/platform-ch32v
- https://community.platformio.org/t/attiny3226-and-platformio/53657
- https://avrdudes.github.io/avrdude/8.3/avrdude_7.html
- https://www.pjrc.com/teensy/td_serial.html
- https://raw.githubusercontent.com/espressif/esp32-arduino-lib-builder/master/tools/copy-libs.sh
- https://raw.githubusercontent.com/espressif/arduino-esp32/master/tools/pioarduino-build.py
- https://raw.githubusercontent.com/maxgerhardt/platform-raspberrypi/develop/boards/rpipico.json
- https://raw.githubusercontent.com/maxgerhardt/platform-raspberrypi/develop/boards/rpipicow.json
- https://raw.githubusercontent.com/maxgerhardt/platform-raspberrypi/develop/boards/rpipico2.json
- https://raw.githubusercontent.com/arduino/ArduinoCore-samd/master/variants/arduino_zero/variant.h
- https://raw.githubusercontent.com/arduino/ArduinoCore-samd/master/variants/arduino_zero/variant.cpp
- https://raw.githubusercontent.com/arduino/ArduinoCore-samd/master/variants/mkrwifi1010/variant.h
- https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial.adoc
- https://docs.platformio.org/en/latest/platforms/renesas-ra.html
