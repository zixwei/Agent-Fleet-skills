# Vendor SDKs

Use this file when a project outgrows the Arduino framework or must use the chip vendor's own toolchain: ESP-IDF, STM32Cube, bare-metal AVR, the Raspberry Pi Pico SDK, the nRF Connect SDK, WCH tools, Microchip MPLAB, and in brief Renesas FSP, NXP MCUXpresso and Silicon Labs Simplicity Studio. For each: install, project layout, build/flash/debug commands, strengths, pitfalls, and how to move an Arduino prototype across. Neighbouring topics: Arduino cores and PlatformIO in `embedded-firmware/references/arduino-and-platformio.md`; Zephyr itself, FreeRTOS patterns and devicetree in `embedded-firmware/references/rtos-and-zephyr.md`; probes, OpenOCD, J-Link and recovery in `embedded-firmware/references/flashing-and-debugging.md`; chip families in `microcontrollers/references/*.md`; task and module structure in `embedded-firmware/references/architecture.md`; OTA policy in `embedded-firmware/references/webui-and-ota.md`.

## Quick rules

- Stay on Arduino while it meets the requirements. Move to the vendor SDK for a named reason: secure boot, flash encryption, low-power modes, DMA-heavy drivers, radio certification, or a customer mandate.
- Pin the SDK version per project (ESP-IDF tag, Pico SDK tag, nRF Connect SDK tag, STM32Cube firmware package) and record it in the README and CI.
- Keep application logic in plain C/C++ modules with no SDK calls. Port only the hardware layer; host tests keep working.
- ESP-IDF: install with the ESP-IDF Installation Manager (EIM); current stable is v6.1 (August 2026). Arduino-ESP32 3.3.x as a component targets ESP-IDF 5.5; its 4.0 pre-release targets 6.1.
- ESP-IDF: commit `sdkconfig.defaults` (and `sdkconfig.defaults.<target>`), not only `sdkconfig`. Never put spaces in IDF or project paths.
- ESP-IDF OTA: two OTA slots plus `otadata`, enable `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`, and call `esp_ota_mark_app_valid_cancel_rollback()` only after the self-test passes.
- ESP-IDF FreeRTOS stack sizes are in bytes, not words.
- STM32: since STM32CubeIDE 2.0.0 (November 2025) CubeMX is a separate tool. Generate CMake projects from CubeMX and build them in VS Code, CubeIDE or CI.
- STM32: write code only between `/* USER CODE BEGIN x */` and `/* USER CODE END x */`; everything else is overwritten on regeneration. Keep application code in its own files.
- STM32 new series from the STM32C5 use STM32CubeMX2 and HAL2; existing series stay on classic CubeMX and HAL/LL.
- Use HAL for most peripherals and LL (or registers) in ISRs and tight loops (common practice).
- AVR bare metal: set fuses once with avrdude and record the values; a wrong clock-source fuse makes the chip unresponsive to ISP until an external clock is supplied.
- Pico SDK: `include(pico_sdk_import.cmake)` comes before `project()`; set `PICO_BOARD` (`pico2`, `pico_w`) at configure time; delete the build folder after an SDK upgrade.
- nRF Connect SDK: start from v3.4.x, the first LTS line; board targets use the hardware-model-v2 form (`nrf52840dk/nrf52840`).
- WCH CH32V003: keep a WCH-LinkE with current firmware; ch32fun plus minichlink is the lightest open toolchain.
- Microchip PIC/dsPIC: MPLAB X or the MPLAB VS Code extensions with the XC compilers; there is no maintained Arduino path.
- Build the release image in CI from a clean checkout with the pinned SDK; flash production units from CI artefacts, never from a developer's workspace.

## Decision table: vendor SDK, Arduino or Zephyr

| Situation | Use | Why |
| --- | --- | --- |
| Prototype, small product, many off-the-shelf libraries, client rebuilds in Arduino IDE | Arduino core | Fastest path; libraries exist |
| ESP32 product needing secure boot, flash encryption, rollback, tuned WiFi/BLE or power management | ESP-IDF, or Arduino as an IDF component | Options live in `sdkconfig`, not the Arduino Tools menu |
| STM32 with low-power modes, DMA chains, motor control, precise clock trees | STM32Cube (CubeMX + HAL/LL) | Generated clock and pin setup; vendor examples |
| nRF52/nRF53/nRF54 BLE, Thread or Matter product heading for qualification | nRF Connect SDK | Nordic's supported stack; built on Zephyr |
| Several vendors, need RTOS, networking, OTA via MCUboot, long-term portability | Upstream Zephyr | One API across vendors (`embedded-firmware/references/rtos-and-zephyr.md`) |
| RP2040/RP2350 with PIO state machines, secure boot or partition tables on RP2350 | Pico SDK (or Arduino-Pico, which exposes most SDK calls) | Direct access to PIO, DMA, `picotool` features |
| Cost-optimised tinyAVR, ATmega or CH32V003 with under 16 KB flash | avr-gcc bare metal, ch32fun | No framework overhead |
| PIC16/PIC18/dsPIC/PIC32 | MPLAB X or MPLAB for VS Code + XC compiler | Only practical toolchain |
| Renesas RA, NXP i.MX RT/LPC/MCX, Silicon Labs EFR32 | FSP, MCUXpresso, Simplicity SDK | Vendor drivers and radio stacks |

## 1. ESP-IDF

### Install

ESP-IDF v6.1 is the stable release (August 2026); v6.0.3 and v5.5.5 are the latest releases of the older lines (use 5.5.x for Arduino as a component). Install with the ESP-IDF Installation Manager (EIM), GUI or CLI:

```sh
brew tap espressif/eim && brew install eim     # macOS/Linux with Homebrew
sudo apt install eim-cli                       # Debian/Ubuntu
winget install Espressif.EIM-CLI               # Windows
eim install -i v6.1                            # non-interactive by default
source ~/.espressif/tools/activate_idf_v6.1.sh # path is printed by EIM; name follows the version
```

Run every `idf.py` command in an activated shell. CI: `espressif/install-esp-idf-action@v1` with a `version` input, or EIM in a Docker image. Remove versions with `eim remove v5.4.2`.

### Project layout

```
my_app/
  CMakeLists.txt             # includes $ENV{IDF_PATH}/tools/cmake/project.cmake, then project(my_app)
  sdkconfig.defaults         # committed defaults
  sdkconfig.defaults.esp32s3 # per-target overrides
  partitions.csv
  main/
    CMakeLists.txt           # idf_component_register(SRCS "main.c" INCLUDE_DIRS "." PRIV_REQUIRES nvs_flash esp_driver_gpio)
    idf_component.yml        # managed dependencies
    Kconfig.projbuild        # project options shown at the top of menuconfig
    main.c                   # void app_main(void)
  components/pump/           # project components, each with its own CMakeLists.txt
```

`idf_component_register()` takes `SRCS`, `INCLUDE_DIRS`, `REQUIRES` (components named in your public headers) and `PRIV_REQUIRES` (used only inside the sources). Managed components come from the Espressif registry: `idf.py add-dependency "espressif/led_strip^3.0.0"` (example version) writes `idf_component.yml`; downloads land in `managed_components/`. From v6.1 the MQTT client is a managed component too, so add it explicitly.

### Commands

| Command | Effect |
| --- | --- |
| `idf.py create-project my_app` | New skeleton |
| `idf.py set-target esp32s3` | Select chip; clears the build folder and regenerates `sdkconfig` |
| `idf.py menuconfig` | Kconfig UI; writes `sdkconfig` |
| `idf.py save-defconfig` | Write every option whose value differs from its default to `sdkconfig.defaults` |
| `idf.py build` | Configure and compile |
| `idf.py -p /dev/ttyUSB0 flash monitor` | Flash bootloader, partition table and app, then open the monitor (exit Ctrl+]) |
| `idf.py app-flash` | Flash the application only |
| `idf.py erase-flash` | Erase the whole chip (NVS too) |
| `idf.py size`, `size-components`, `size-files` | Memory use by section, component, file |
| `idf.py merge-bin` | One image (bootloader + table + app) for production programming |
| `idf.py fullclean` | Delete the build folder, keep configuration |

### Configuration

`sdkconfig` is generated; treat `sdkconfig.defaults` as the source and regenerate with `idf.py fullclean` plus `build` when checking that defaults are complete. Common product settings: flash size, partition table, log levels, `CONFIG_ESP_TASK_WDT_*`, brown-out level, `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`, secure boot and flash encryption (irreversible eFuse burns; test on sacrificial boards first).

### Partition tables

The table sits at 0x8000 by default (`CONFIG_PARTITION_TABLE_OFFSET`). Select "Custom partition table CSV" in menuconfig (`CONFIG_PARTITION_TABLE_TYPE`) and name the CSV. Example with OTA, leaving offsets blank so the tool computes them:

```
# Name,   Type, SubType,  Offset,  Size
nvs,      data, nvs,      0x9000,  0x4000
otadata,  data, ota,      0xd000,  0x2000
phy_init, data, phy,      0xf000,  0x1000
ota_0,    app,  ota_0,    ,        3M
ota_1,    app,  ota_1,    ,        3M
storage,  data, spiffs,   ,        1M
```

Worked check for an 8 MB flash (computed): 0x10000 (64 KB before the first app) + 3 MB + 3 MB + 1 MB = 7.06 MB, which fits. `idf.py partition-table` prints the result; the build runs `gen_esp32part.py` on the CSV. The same CSV works for Arduino-ESP32 and PlatformIO.

### NVS

| Item | Limit |
| --- | --- |
| Key and namespace names | 15 ASCII characters |
| Namespaces per partition | 254 |
| String value | 4000 bytes including the terminator |
| Blob | lower of 508,000 bytes or 97.6 % of the partition minus 4000 bytes |
| Types | `int8..int64`, `uint8..uint64`, `float`, `double`, string, blob |

```c
esp_err_t err = nvs_flash_init();
if (err == ESP_ERR_NVS_NO_FREE_PAGES) {     // e.g. partition shrank
    ESP_ERROR_CHECK(nvs_flash_erase());
    err = nvs_flash_init();
}
ESP_ERROR_CHECK(err);

nvs_handle_t h;
ESP_ERROR_CHECK(nvs_open("cfg", NVS_READWRITE, &h));
ESP_ERROR_CHECK(nvs_set_u32(h, "price", 150));
ESP_ERROR_CHECK(nvs_commit(h));              // not guaranteed on flash before this
nvs_close(h);
```

NVS appends entries and recovers after power loss, but the write in progress at the moment of loss may be lost. Without NVS encryption, anyone with the flash can read and change values. Keep factory calibration in a separate read-only partition. Counters and power-fail handling: `embedded-firmware/references/persistence-and-power-fail.md`.

### FreeRTOS integration

IDF FreeRTOS is an SMP port of FreeRTOS 10.5.1. `app_main()` runs in a task created by the startup code; return from it or loop in it, but do not call `vTaskStartScheduler()`.

```c
static portMUX_TYPE s_lock = portMUX_INITIALIZER_UNLOCKED;
xTaskCreatePinnedToCore(control_task, "control", 4096 /* bytes */, NULL, 5, NULL, 0);
taskENTER_CRITICAL(&s_lock);   /* short sections only, no blocking calls */
taskEXIT_CRITICAL(&s_lock);
```

- Core ID: `0`, `1` or `tskNO_AFFINITY`. Stack depth is in bytes.
- Disabling interrupts does not exclude the other core; use spinlocks.
- The tick rate (`CONFIG_FREERTOS_HZ`) defaults to 100 Hz in IDF v6.1 (allowed range 1–1000 Hz); Arduino-as-component requires 1000 Hz. Convert with `pdMS_TO_TICKS()`, never with raw numbers.
- Task layout patterns: `embedded-firmware/references/architecture.md`.

### Logging

`ESP_LOGE/W/I/D/V(TAG, fmt, ...)` with one `static const char *TAG` per file. `CONFIG_LOG_DEFAULT_LEVEL` sets the start-up level; `CONFIG_LOG_MAXIMUM_LEVEL` sets what is compiled in; `esp_log_level_set("wifi", ESP_LOG_WARN)` changes a tag at run time up to that maximum. Use `ESP_DRAM_LOGx` where the flash cache is off (some ISRs). Log V2 (`CONFIG_LOG_VERSION`) stores only format strings and supports binary logging that saves about 10 to 35 % of log flash but needs `idf.py monitor` to decode; tasks that log need at least 2 KB of stack.

### OTA

Partitions: `otadata` (0x2000) plus `ota_0` and `ota_1`. Sequence: `esp_ota_get_next_update_partition()`, `esp_ota_begin()`, repeated `esp_ota_write()`, `esp_ota_end()`, `esp_ota_set_boot_partition()`, `esp_restart()`. `esp_https_ota` wraps this for HTTPS downloads.

With `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE` the new image boots as `ESP_OTA_IMG_PENDING_VERIFY`. Run the self-test, then call `esp_ota_mark_app_valid_cancel_rollback()`; on failure call `esp_ota_mark_app_invalid_rollback_and_reboot()`. A reset before confirmation rolls back automatically. Anti-rollback (`CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK`) uses an eFuse counter with about 32 increments and forbids `factory` partitions; plan version bumps accordingly. The SECURE_VERSION eFuse field is 32 bits on ESP32 but 16 bits on ESP32-S3, so an S3 allows only 16 bumps (ESP-IDF v6.1 OTA page; detail in `embedded-firmware/references/esp-idf-production.md` section 5). The web upload and safe-state guard: `embedded-firmware/references/webui-and-ota.md`.

### ESP-IDF or Arduino-ESP32

| Need | Arduino-ESP32 3.x | ESP-IDF |
| --- | --- | --- |
| Libraries (displays, sensors, HUB75) | Large ecosystem | Fewer; use components or port |
| Secure boot, flash encryption, rollback | Not exposed in Tools menu | `sdkconfig` |
| FreeRTOS, NVS, OTA, watchdog APIs | Available through includes | Native |
| Client or technician rebuilds | Arduino IDE | Needs IDF install |
| Tick rate, WiFi/BLE buffer tuning, power management | Fixed by core build | Configurable |

Middle path: Arduino as an IDF component. `idf.py add-dependency "espressif/arduino-esp32^3.3.12"` on ESP-IDF 5.5, set `CONFIG_FREERTOS_HZ=1000`, rename `main.c` to `main.cpp`, and either enable "Autostart Arduino setup and loop on boot" or call `initArduino()` from `extern "C" void app_main()`.

### Migrate from an Arduino sketch

1. Check whether Arduino-as-component covers the need first; it keeps the sketch code.
2. Otherwise move pins and constants into `config.h`, logic into components, and replace calls using the mapping table in section 9.
3. Convert `Preferences` keys to NVS one-for-one (Preferences already uses NVS, so namespaces and keys can match and existing devices keep their data; check types match).
4. Copy the partition CSV from the Arduino build so OTA slots and NVS stay at the same offsets across the update.
5. Read the v6.0 and v6.1 migration guides before porting driver code; for example, v6.1 stopped SPI accepting `ESP_INTR_FLAG_SHARED`.

## 2. STM32Cube

### Tools in 2026

| Tool | Role |
| --- | --- |
| STM32CubeMX (standalone) | Pinout, clock tree, peripheral init code generation from a `.ioc` file; toolchains EWARM, MDK-Arm, STM32CubeIDE, Makefile, CMake |
| STM32CubeMX2 | New configurator for new series starting with STM32C5; generates LL or HAL2 code; coexists with CubeMX |
| STM32CubeIDE 2.x | Eclipse IDE; since 2.0.0 (November 2025) no built-in CubeMX, no login; stronger debugger than the VS Code path |
| STM32CubeIDE for Visual Studio Code | CMake projects; GNU Tools for STM32 (GCC 14.3.1) or ST Arm Clang 21.1.1 (March 2026 release); bundle manager pins CMake, GCC, J-Link per project; converts Eclipse projects to CMake (not multi-context or pre/post-build steps) |
| STM32CubeProgrammer | GUI and `STM32_Programmer_CLI` for SWD/JTAG, UART, USB DFU, option bytes |
| STM32Cube MCU packages (`STM32CubeF4` etc.) | HAL, LL, CMSIS, middleware, examples per series |

### HAL or LL

- HAL: portable across series, handles state, timeouts and DMA, larger and slower. Default for UART, I2C, SPI with DMA, USB, file systems.
- LL: thin inline register wrappers, small and deterministic, little portability. Use in ISRs, bit-banged timing, ADC/timer setup in control loops, and on 16 to 32 KB parts.
- Mix per peripheral in CubeMX (Project Manager > Advanced Settings). HAL2 on new series replaces HAL; plan a port rather than a recompile.

### Generated code regions

CubeMX overwrites everything outside the user sections on regeneration:

```c
/* USER CODE BEGIN 2 */
app_init();            /* survives regeneration */
/* USER CODE END 2 */
```

Keep `main.c` edits to calls into your own `app/` files, enable "Generate peripheral initialization as a pair of .c/.h files", and commit the `.ioc` with the generated code so a diff shows what changed.

### CubeMX in CI

```
# cubemx.txt
config load /work/board/board.ioc
project name board
project toolchain CMake
project path /work/board
project generate
exit
```

`STM32CubeMX -q cubemx.txt` runs it without interaction. Run it under `xvfb-run` on headless Linux runners (common practice), then fail the job if `git diff --exit-code` shows the committed generated code is stale. Build with `cmake --preset Release && cmake --build --preset Release`: CubeMX writes a `CMakePresets.json` whose default configurations are Debug and Release, and each preset builds into `build/<preset name>` (STM32CubeIDE for VS Code documentation). Projects with added presets may use other names; read `CMakePresets.json`.

### Flash and debug

```sh
STM32_Programmer_CLI -c port=SWD mode=UR -w build/board.bin 0x08000000 -v -rst   # NRST wired
STM32_Programmer_CLI -c port=SWD mode=HOTPLUG -w build/board.bin 0x08000000 -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg -c "program build/board.elf verify reset exit"
```

`-w` writes (address needed for `.bin`, not for `.elf`/`.hex`), `-v` verifies, `-rst` resets. `mode=UR` connects under reset, which recovers chips whose firmware disables the SWD pins or sleeps at once (common practice). Debugging in CubeIDE or VS Code uses ST-LINK GDB server, OpenOCD or J-Link (`embedded-firmware/references/flashing-and-debugging.md`).

### Pitfalls

- SWD pins (PA13/PA14) reassigned as GPIO in CubeMX lock out the debugger; recover with `mode=UR`.
- `HAL_Delay()` and HAL timeouts count the HAL tick interrupt; calling them from an ISR of equal or higher priority hangs. With FreeRTOS, give HAL its own timebase (TIM6/TIM7) (common practice).
- Regenerating after a CubeMX upgrade can change HAL versions under the project; pin the Cube package version and regenerate deliberately.
- `printf` needs `_write()` retargeted to a UART or SWO, and `-u _printf_float` for floats with newlib-nano.

### Migrate from STM32duino

STM32duino is built on the same HAL, so drivers carry over. Create a CubeMX project for the exact part, reproduce clocks and pins from the variant files, then move logic modules across; replace `digitalWrite`/`millis` with HAL calls (section 9). Keep the STM32duino build alive until the HAL build passes the same tests.

## 3. AVR bare metal (avr-gcc, avr-libc, avrdude)

Install avr-gcc, avr-libc and avrdude from the distribution (`gcc-avr avr-libc avrdude` on Debian) or Microchip's AVR toolchain; newer parts (tinyAVR 2, AVR Dx/Ex) may need a Microchip device pack with older distribution compilers (common practice). avrdude 8.3 is the current release.

```c
#define F_CPU 16000000UL
#include <avr/io.h>
#include <util/delay.h>

int main(void) {
    DDRB |= _BV(PB5);            /* Uno LED pin D13 = PB5, output */
    for (;;) {
        PORTB ^= _BV(PB5);
        _delay_ms(500);
    }
}
```

```make
MCU=atmega328p
CFLAGS=-mmcu=$(MCU) -DF_CPU=16000000UL -Os -Wall -ffunction-sections -fdata-sections
main.hex: main.elf
	avr-objcopy -O ihex -R .eeprom $< $@
main.elf: main.c
	avr-gcc $(CFLAGS) -Wl,--gc-sections -o $@ $^
	avr-size $@
flash: main.hex
	avrdude -c usbasp -p m328p -U flash:w:main.hex:i
```

### Fuses with avrdude

`-U memory:op:file[:format]`; formats `i` (Intel hex), `r` (raw), `e` (ELF), `m` (immediate value). `-B` sets the ISP bit clock period in microseconds (or with `kHz`); slow it for a chip on a slow clock. `-e` erases flash and EEPROM and clears lock bits.

```sh
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h      # read first
avrdude -c usbasp -p m328p -B 8 -U lfuse:w:0xFF:m -U hfuse:w:0xDE:m -U efuse:w:0xFD:m
```

| ATmega328P setting | lfuse | hfuse | efuse |
| --- | --- | --- | --- |
| Factory (internal 8 MHz RC divided by 8 = 1 MHz) | 0x62 | 0xD9 | 0xFF (only bits 2:0, BODLEVEL, are used) |
| Arduino Uno (16 MHz crystal, Optiboot, BOD 2.7 V) | 0xFF | 0xDE | 0xFD |

Compute fuse values with the datasheet's fuse tables and a fuse calculator, and read back before writing. Never clear SPIEN or set RSTDISBL on a part programmed by ISP; only high-voltage programming recovers it. UPDI parts (tinyAVR, AVR Dx) use avrdude's `serialupdi` programmer (since avrdude 7.0) through a USB-serial adapter (`-c serialupdi -p t1614 -P /dev/ttyUSB0`; part IDs follow the pattern `t1614` for ATtiny1614, list them with `-p ?`) and named fuses instead of l/h/e.

### Migrate from Arduino AVR

Reuse the register-level parts of the sketch; replace `millis()` with your own Timer0 or Timer2 compare ISR, `Serial` with a small ring-buffered USART driver, `EEPROM` with avr-libc's `eeprom_update_byte()`/`eeprom_read_block()`, and `attachInterrupt` with `ISR(INT0_vect)`. Keep the Arduino fuses if the board still needs the bootloader.

## 4. Raspberry Pi Pico SDK

Pico SDK 2.3.0 (July 2026) is current; 2.0.0 added RP2350 and RISC-V builds; 2.1.1 allows `SYS_CLK_MHZ=200` on the RP2040. Install on Linux:

```sh
sudo apt install cmake python3 build-essential gcc-arm-none-eabi \
  libnewlib-arm-none-eabi libstdc++-arm-none-eabi-newlib
git clone --branch 2.3.0 https://github.com/raspberrypi/pico-sdk && git -C pico-sdk submodule update --init
export PICO_SDK_PATH=$PWD/pico-sdk
```

The official Raspberry Pi Pico VS Code extension manages the SDK, toolchain, environment variables, CMake, Ninja and OpenOCD itself and generates new projects; prefer it on Windows and macOS.

```cmake
cmake_minimum_required(VERSION 3.13...3.27)
include(pico_sdk_import.cmake)            # copied from the SDK; must precede project()
project(blinky C CXX ASM)
pico_sdk_init()
add_executable(blinky main.c)
pico_generate_pio_header(blinky ${CMAKE_CURRENT_LIST_DIR}/ws2812.pio)
target_link_libraries(blinky pico_stdlib hardware_pio)
pico_enable_stdio_usb(blinky 1)           # printf over USB CDC (needs the TinyUSB submodule)
pico_enable_stdio_uart(blinky 0)
pico_add_extra_outputs(blinky)            # .uf2, .bin, .hex, .map
```

```sh
cmake -S . -B build -DPICO_BOARD=pico2    # pico, pico_w, pico2, pico2_w, or your board header
cmake --build build
picotool load -v -x build/blinky.uf2 -f   # -f resets a running board with USB stdio into BOOTSEL
picotool info -a build/blinky.uf2
picotool reboot -u                        # into BOOTSEL
```

Without picotool, hold BOOTSEL while plugging in and copy the `.uf2` to the drive. RISC-V on RP2350: `-DPICO_PLATFORM=rp2350-riscv` with a RISC-V toolchain in `PICO_TOOLCHAIN_PATH`, in a fresh build folder. Debug with the Raspberry Pi Debug Probe (CMSIS-DAP) and OpenOCD (`flashing-and-debugging.md`).

Custom boards: write `boards/myboard.h` (flash size, crystal, default UART and LED pins) and pass `-DPICO_BOARD=myboard -DPICO_BOARD_HEADER_DIRS=...` (common practice). RP2350 OTP writes through `picotool otp` cannot be undone.

Migrate from Arduino-Pico: it runs on the same SDK, so `hardware/*.h` calls in the sketch compile unchanged; replace `Serial` with `printf`, `millis()` with `to_ms_since_boot(get_absolute_time())`, and LittleFS with `hardware_flash` or a filesystem library.

## 5. nRF Connect SDK (Zephyr based)

nRF Connect SDK v3.4.0 (July 2026) is the first LTS release; use the latest patch (v3.4.1 in October 2026). v3.4 removed hardware model v1 board names and parent-child multi-image builds, and deprecated the Partition Manager in favour of devicetree partitions.

Install: SEGGER J-Link (Nordic's course specifies 9.24a), VS Code, the "nRF Connect for VS Code" extension pack (nRF Connect, nRF DeviceTree, nRF Kconfig, nRF Terminal), then Welcome > Install SDK, which installs SDK, toolchain and nRF Util together. Command-line workspaces use west; the v3.4.1 manifest places sdk-nrf in `ncs/nrf` and Nordic's Zephyr fork in `ncs/zephyr`, so the blinky sample is the Zephyr one. Run the build in a shell that has the matching toolchain:

```sh
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.4.1 ncs
cd ncs && west update
west build -p -b nrf52840dk/nrf52840 zephyr/samples/basic/blinky   # -p alone = pristine always
west flash
west debug
```

```
app/
  CMakeLists.txt     # find_package(Zephyr REQUIRED HINTS $ENV{ZEPHYR_BASE}); project(app)
  prj.conf           # Kconfig: CONFIG_BT=y, CONFIG_LOG=y
  sysbuild.conf      # SB_CONFIG_BOOTLOADER_MCUBOOT=y
  boards/nrf52840dk_nrf52840.overlay   # devicetree changes per board
  src/main.c
```

Sysbuild builds the application plus MCUboot (and network-core images on nRF53/nRF54H) as one build; options for one image use the image name as prefix (`-Dmcuboot_CONFIG_...`), per-image files go in `sysbuild/<image>.conf`. Kconfig, devicetree and Zephyr APIs: `embedded-firmware/references/rtos-and-zephyr.md`.

Strengths: qualified BLE controller (SoftDevice Controller), Thread, Matter, LTE on nRF91, MCUboot DFU. Pitfalls: SDK and toolchain versions must match; board overlays silently fail to apply when the file name does not match the board target; flash and RAM grow quickly with logging and shell enabled.

Migrate from Arduino nRF52 (Adafruit core): the Adafruit core uses Nordic's older SoftDevice API, so BLE code is rewritten for Zephyr's Bluetooth API; sensor and logic modules port with the mapping in section 9. Keep the Adafruit bootloader only if field updates rely on it; otherwise move to MCUboot.

## 6. WCH CH32

| Toolchain | Use |
| --- | --- |
| MounRiver Studio (WCH-endorsed IDE) | WCH EVT example packages, a GCC with WCH's byte and half-word compression extensions and hardware stack push/pop (HPE), and WCH's OpenOCD build (`openwch/openocd_wch`) for WCH-LinkE (WCH's Arduino core README) |
| ch32fun (open) | Bare-metal headers and Makefiles; CH32V002 to V007, V103, V203/208, V303/305/307, CH32X035, CH57x/CH58x/CH59x |
| openwch Arduino core / PlatformIO ch32v | See `arduino-and-platformio.md` |

ch32fun: install a RISC-V GCC (`gcc-riscv64` packages; Windows native, Linux or WSL), then `cd examples/blink && make`; the build outputs `.bin` for minichlink and `.hex` for WCH's tool, and flashes through `minichlink`. minichlink talks to the WCH-LinkE, an ESP32-S2 programmer, NHC-Link042, Ardulink, rv003usb, or the USB ISP bootloader on chips with USB. It includes a GDB server for `gdb-multiarch` and VS Code, and printf over the single-wire debug line at about 400 kBaud.

WCH-LinkE: needed for the CH32V003's single-wire debug interface. PlatformIO's OpenOCD needs LinkE firmware 2.10 or 2.11; install WCH udev rules on Linux. The `wchisp` tool programs chips with a USB ISP bootloader without a probe.

Pitfalls: the CH32V003 has 16 KB flash and 2 KB RAM, so printf and float arithmetic take much of it. Firmware that turns the single-wire debug pin into a GPIO locks out the probe; keep a recovery procedure: power the target from the WCH-LinkE and run `minichlink -u`, which clears all code flash through a power-off cycle and is documented as the unbrick path (minichlink README). Migrate from the Arduino core by moving to ch32fun or WCH's EVT headers when flash runs out.

## 7. Microchip (PIC, dsPIC, AVR, SAM)

- **Compilers:** MPLAB XC compilers are a free download. XC8 covers all 8-bit PIC and AVR MCUs; XC16 covers PIC24 and dsPIC and stays the choice for new PIC24 work; XC-DSC covers dsPIC33C/E/F/A and is Microchip's recommendation for new dsPIC33 projects; XC32 covers all 32-bit PIC and SAM MCUs (Microchip developer help pages). Each offers several optimisation levels; higher levels need a paid licence (unverified: Microchip's licensing guide was not read).
- **IDE:** MPLAB X IDE, or the MPLAB Extension Pack for VS Code (release 2026-08): XC toolchain detection, CMake Runner, a debug adapter on the MPLAB X core debugger, a code configurator, and a Project Importer for MPLAB X projects. The `@mplab/cli` npm package builds, installs device packs and programs in CI without VS Code.
- **Configuration and drivers:** MPLAB Code Configurator for 8/16-bit parts; MPLAB Harmony 3 for 32-bit PIC32MX/MZ/MM/MK, PIC32CK and SAM D5x/E5x. Port older SAM projects built on ASF from Atmel START to Harmony 3 or MCC when they need new work (common practice; the Microchip ASF page read for this file gives no maintenance status, so ask Microchip before starting a new ASF design).
- **Programmers:** PICkit 5, MPLAB Snap, Atmel-ICE (`flashing-and-debugging.md`).

Migrate an AVR Arduino sketch to MPLAB: the register names are the same avr-libc ones under XC8 or avr-gcc; import the hex-building Makefile project or start a new XC8 project and move modules over.

## 8. Other vendor SDKs in brief

| Vendor | SDK and tools | Notes |
| --- | --- | --- |
| Renesas RA | Flexible Software Package (FSP) 6.5.1; e2 studio IDE with configurators; RA Smart Configurator (RASC) for IAR and Keil | FreeRTOS and Azure RTOS included; Azure RTOS updates are no longer provided while it moves to Eclipse ThreadX |
| NXP (LPC, i.MX RT, MCX, Kinetis) | MCUXpresso SDK, now split across repositories and managed with west (`mcuxsdk-manifests`); projects for armgcc, IAR, MDK; MCUXpresso IDE (Eclipse based, GNU toolchain) and the MCUXpresso for Visual Studio Code extension (SDK repositories, Zephyr, J-Link, MCU-Link, LPC-Link2, PEmicro probes) | Config Tools generate pins and clocks |
| Silicon Labs (EFR32, EFM32, SiWx917) | Simplicity Studio 6 with VS Code as the main editor; Studio 5 still available; Simplicity SDK | Bluetooth, Matter, Thread stacks; Zephyr support also offered |

## 9. Moving an Arduino prototype to a vendor SDK

1. Freeze the Arduino version that works and tag it; it is the behavioural reference.
2. Separate logic from hardware: state machines, protocol parsing and money or quantity arithmetic go into modules with no SDK calls, covered by host tests (`embedded-firmware/references/testing-and-release.md`).
3. Write a thin hardware layer (`hal_gpio.c`, `hal_time.c`, `hal_uart.c`) with the same function names on both builds so the logic compiles unchanged.
4. Port one peripheral at a time and compare against the Arduino build on the bench (scope the same signals).
5. Move persistent data with a migration step so devices in the field keep their settings (`embedded-firmware/references/persistence-and-power-fail.md`).
6. Reproduce the flash layout (bootloader, OTA slots, data partitions) before the first field update.

| Arduino | ESP-IDF | STM32 HAL | Pico SDK | Zephyr / nRF Connect SDK | AVR (avr-libc) |
| --- | --- | --- | --- | --- | --- |
| `millis()` | `esp_timer_get_time() / 1000` (µs, int64) | `HAL_GetTick()` | `to_ms_since_boot(get_absolute_time())` | `k_uptime_get()` | own timer ISR |
| `delay(ms)` | `vTaskDelay(pdMS_TO_TICKS(ms))` | `HAL_Delay(ms)` | `sleep_ms(ms)` | `k_msleep(ms)` | `_delay_ms(ms)` (constant argument) |
| `digitalWrite(p, 1)` | `gpio_set_level(GPIO_NUM_4, 1)` | `HAL_GPIO_WritePin(GPIOA, GPIO_PIN_5, GPIO_PIN_SET)` | `gpio_put(5, 1)` | `gpio_pin_set_dt(&led, 1)` | `PORTB \|= _BV(PB5)` |
| `attachInterrupt()` | `gpio_install_isr_service()` + `gpio_isr_handler_add()` | EXTI in CubeMX + `HAL_GPIO_EXTI_Callback()` | `gpio_set_irq_enabled_with_callback()` | `gpio_pin_interrupt_configure_dt()` + `gpio_add_callback()` | `ISR(INT0_vect)` |
| `Serial.print()` | `ESP_LOGI()` / `printf` | `HAL_UART_Transmit()` or retargeted `printf` | `printf` after `stdio_init_all()` | `LOG_INF()` / `printk()` | own USART driver |
| `EEPROM` / `Preferences` | NVS | flash emulation (X-CUBE-EEPROM, AN4894) or external EEPROM | `hardware_flash` | settings subsystem over NVS/ZMS | `eeprom_update_byte()` |

## Sources

- https://github.com/espressif/esp-idf/releases
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/index.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/linux-macos-start-project.html
- https://docs.espressif.com/projects/idf-im-ui/en/latest/
- https://docs.espressif.com/projects/idf-im-ui/en/latest/headless_usage.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-py.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/nvs_flash.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/kconfig/configuration_structure.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/freertos_idf.html
- https://raw.githubusercontent.com/espressif/esp-idf/v6.1/components/freertos/Kconfig
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/log.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/ota.html
- https://docs.espressif.com/projects/arduino-esp32/en/latest/esp-idf_component.html
- https://community.st.com/stm32-software-tools-165/what-s-new-in-stm32cubeide-2-0-0-159478
- https://community.st.com/developer-news-136/stm32cubeide-for-visual-studio-code-163778
- https://community.st.com/stm32-software-tools-165/introducing-stm32cubemx2-a-new-flavor-of-stm32cubemx-tool-163780
- https://dev.st.com/stm32cube-docs/stm32cubemx/6.18.0/en/docs/markup/CubeMX_CLI.html
- https://dev.st.com/stm32cube-docs/stm32cubeide-vscode/latest/en/docs/markup/basic_concepts/cmake.html
- https://dev.st.com/stm32cube-docs/stm32cubeide-vscode/latest/en/_pdf/STM32CubeIDE%20for%20Visual%20Studio%20Code%20Documentation_en.pdf
- https://www.st.com/resource/en/application_note/an5952-how-to-use-cmake-in-stm32cubeide-stmicroelectronics.pdf
- https://www.st.com/en/embedded-software/x-cube-eeprom.html
- https://community.st.com/stm32cubemx-mcus-29/edit-the-auto-generated-code-in-cubemx-153976
- https://meshtastic.org/docs/getting-started/flashing-firmware/stm32/flashing-over-swd/
- https://github.com/stm32duino/Arduino_Core_STM32/releases
- https://avrdudes.github.io/avrdude/
- https://avrdudes.github.io/avrdude/8.3/avrdude_4.html
- https://avrdudes.github.io/avrdude/8.3/avrdude_7.html
- https://raw.githubusercontent.com/avrdudes/avrdude/main/src/avrdude.conf.in
- https://raw.githubusercontent.com/avrdudes/avrdude/main/src/avrintel.c
- https://raw.githubusercontent.com/avrdudes/avrdude/main/NEWS
- https://github.com/arduino/ArduinoCore-avr/blob/master/boards.txt
- https://github.com/raspberrypi/pico-sdk
- https://github.com/raspberrypi/pico-sdk/releases
- https://github.com/raspberrypi/picotool
- https://github.com/raspberrypi/pico-examples/blob/master/pio/pio_blink/CMakeLists.txt
- https://github.com/raspberrypi/pico-examples/blob/master/hello_world/usb/CMakeLists.txt
- https://github.com/raspberrypi/pico-vscode
- https://github.com/nrfconnect/sdk-nrf/releases
- https://academy.nordicsemi.com/courses/nrf-connect-sdk-fundamentals/lessons/lesson-1-nrf-connect-sdk-introduction/
- https://academy.nordicsemi.com/courses/nrf-connect-sdk-fundamentals/lessons/lesson-1-nrf-connect-sdk-introduction/topic/exercise-1-1/
- https://docs.zephyrproject.org/latest/build/sysbuild/index.html
- https://docs.zephyrproject.org/latest/develop/west/built-in.html
- https://docs.zephyrproject.org/latest/develop/west/build-flash-debug.html
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/v3.4.1/west.yml
- https://github.com/cnlohr/ch32fun
- https://raw.githubusercontent.com/cnlohr/ch32fun/master/minichlink/README.md
- https://github.com/Community-PIO-CH32V/platform-ch32v
- https://github.com/openwch/arduino_core_ch32
- https://github.com/openwch/openocd_wch
- https://github.com/openwch/ch32v003
- https://www.microchip.com/en-us/tools-resources/develop/mplab-x-ide
- https://www.microchip.com/en-us/tools-resources/develop/mplab-xc-compilers
- https://developerhelp.microchip.com/xwiki/bin/view/software-tools/compilers/xc8/
- https://developerhelp.microchip.com/xwiki/bin/view/software-tools/compilers/xc16/
- https://developerhelp.microchip.com/xwiki/bin/view/software-tools/compilers/xc-dsc/
- https://developerhelp.microchip.com/xwiki/bin/view/software-tools/compilers/xc32/
- https://marketplace.visualstudio.com/items?itemName=Microchip.mplab-extension-pack
- https://github.com/Microchip-MPLAB-Harmony
- https://www.microchip.com/en-us/tools-resources/develop/libraries/advanced-software-framework
- https://github.com/renesas/fsp
- https://github.com/nxp-mcuxpresso/mcuxsdk-manifests
- https://mcuxpresso.nxp.com/mcuxsdk/latest/html/gsd/repo.html
- https://www.nxp.com/design/design-center/software/development-software/mcuxpresso-software-and-tools-/mcuxpresso-integrated-development-environment-ide:MCUXpresso-IDE
- https://www.nxp.com/design/design-center/software/development-software/mcuxpresso-software-and-tools-/mcuxpresso-for-visual-studio-code:MCUXPRESSO-VSC
- https://www.silabs.com/developer-tools/simplicity-studio
