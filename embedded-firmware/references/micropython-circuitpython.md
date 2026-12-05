# MicroPython and CircuitPython

Use this file when a user wants Python on a microcontroller: choosing between MicroPython and CircuitPython, flashing the interpreter, moving files, using hardware modules, squeezing out speed and RAM, building custom firmware, and shipping a product that runs Python. Neighbouring topics: choosing the MCU in `microcontrollers/references/mcu-selection.md` and the per-family files (`microcontrollers/references/esp-family.md`, `microcontrollers/references/rp2040-rp2350.md`); C/C++ toolchains in `embedded-firmware/references/arduino-and-platformio.md` and `embedded-firmware/references/vendor-sdks.md`; probes and ROM bootloaders in `embedded-firmware/references/flashing-and-debugging.md`; host testing and release discipline in `embedded-firmware/references/testing-and-release.md`.

## Quick rules

- Use Python on an MCU for prototypes, teaching, lab fixtures, data loggers and UI-heavy gadgets where a 10 to 100 times slowdown versus C does not matter. Use C, C++ or Rust for hard real time, microamp sleep budgets, or parts with under about 64 KB RAM.
- Pick MicroPython for products and advanced work (interrupts, threads on some ports, asyncio, `machine` API, custom C modules, OTA on ESP32). Pick CircuitPython for beginners, Adafruit hardware, USB drive editing and the large driver bundle.
- Prefer boards with spare RAM: ESP32-S3 with PSRAM, RP2350 (520 KB SRAM) or RP2040 (264 KB). Avoid ESP8266 and SAMD21 for new Python work.
- Flash the matching board build. On ESP32 erase the whole flash first; the write offset differs by chip (0x1000 on the original ESP32, 0 on ESP32-S3).
- Use `mpremote` for MicroPython file transfer, REPL and package installs; use the CIRCUITPY drive and `circup` for CircuitPython.
- Keep timing-critical work in hardware peripherals (PWM, RMT, PIO, DMA, UART FIFOs), not Python loops.
- Allocate buffers once and reuse them; call `gc.collect()` at a quiet point in the main loop. Never allocate in a hard interrupt handler.
- Use `asyncio` for concurrency in MicroPython instead of threads; signal from interrupts with `asyncio.ThreadSafeFlag` or `micropython.schedule()`.
- Precompile with `mpy-cross` or freeze modules into firmware to cut RAM and import time for anything over a few hundred lines.
- Try `@micropython.native` (about 2 times faster) then `@micropython.viper` (integer and pointer code, often 10 times or more) on the hot function only.
- Ship products with frozen code, a disabled or protected REPL, a watchdog (`machine.WDT`) and a pinned firmware version.
- Test pure logic on the desktop (MicroPython unix port or CPython) and keep hardware access behind thin wrapper classes.

## 1. MicroPython

### 1.1 Status and ports

MicroPython 1.29.0 (24 August 2026) is the latest release on micropython.org as of October 2026; 1.30 previews exist. Release 1.27 (December 2025) added ESP32-C5, ESP32-P4 and STM32U5 and introduced port tier levels; 1.28 (April 2026) added `machine.PWM` on stm32 and a new `machine.CAN` API.

| Port | Chips | Notes |
| --- | --- | --- |
| esp32 | ESP32, S2, S3, C3, C5, C6, P4 | Wi-Fi, BLE, PSRAM, OTA through `esp32.Partition`; most popular port |
| esp8266 | ESP8266 | 80 KB-class RAM; legacy |
| rp2 | RP2040, RP2350 | PIO from Python (`rp2.PIO`, `@rp2.asm_pio`); Pico W/2 W Wi-Fi via CYW43 |
| stm32 | Pyboard, many Nucleo and Discovery boards, F4/F7/H7/L4/WB/U5 | Original reference port; USB mass storage on pyboard |
| nrf | nRF51, nRF52 | BLE; smaller community |
| samd | SAMD21, SAMD51 | SAMD21 is tight on RAM |
| mimxrt, renesas-ra, alif, psoc-edge, cc3200 | NXP i.MX RT, Renesas RA, Alif, Infineon PSoC Edge, TI CC3200 | Niche; check board page |
| unix, windows, webassembly | Host | Unit tests and simulators |

### 1.2 Flashing the firmware

- ESP32 family: download the `.bin` for the exact board (for example `ESP32_GENERIC_S3`, with SPIRAM variants), then:

```sh
esptool.py erase_flash
esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_S3-<date>-v1.29.0.bin      # S3, C3, C6
esptool.py --baud 460800 write_flash -z 0x1000 ESP32_GENERIC-<date>-v1.29.0.bin  # original ESP32
```

  Drop `--baud 460800` if writing fails. Newer esptool versions accept the same commands under the `esptool` name with dashed subcommands; see `embedded-firmware/references/flashing-and-debugging.md`.
- RP2040/RP2350: hold BOOTSEL while plugging in USB, then copy the `.uf2` file to the drive that appears.
- SAMD and nRF52 boards with a UF2 bootloader: double-tap reset, copy the `.uf2`.
- STM32 pyboard: enter DFU (BOOT0 high or the board's DFU method) and flash the `.dfu` with `dfu-util` or STM32CubeProgrammer.

### 1.3 REPL and mpremote

REPL keys: Ctrl-C interrupts, Ctrl-D soft reset (reruns `boot.py` then `main.py`), Ctrl-E paste mode, Ctrl-A raw REPL (used by tools).

`mpremote` (install with `pip install mpremote`) auto-detects the board:

```sh
mpremote                                   # connect and open the REPL
mpremote fs ls                             # list device files
mpremote fs cp main.py :main.py            # ':' marks the device side
mpremote fs cp -r lib :                    # copy a folder
mpremote run test.py                       # run a local file from RAM, no copy
mpremote mount . exec "import app"         # device sees the host folder as /remote
mpremote mip install aioble                # install from micropython-lib
mpremote cp drv.py :drv.py + soft-reset repl   # chain commands with +
mpremote a1 ls                             # /dev/ttyACM1 shortcut (u0 = ttyUSB0, c3 = COM3)
mpremote df                                # filesystem usage
mpremote rtc --set                         # set device clock from host
```

`mount` is the fastest edit-run loop during development: nothing is written to flash until the code is ready.

### 1.4 Filesystem and boot sequence

- Internal flash holds a filesystem: LittleFS on esp32 and rp2 (power-fail tolerant), FAT on stm32 pyboard (exposed over USB, easier to corrupt if power drops during a write).
- On reset `boot.py` runs, then `main.py`. Keep `boot.py` minimal (network or USB setup); put the application in `main.py` and modules in `/lib`.
- Wrap the main loop in `try/except` that logs the exception to a file and calls `machine.reset()` after a delay; an uncaught exception otherwise drops to the REPL and the product stops.
- Writes wear flash. Batch log lines and write every few minutes, or use an SD card (`machine.SDCard` on esp32, `sdcard.py` driver elsewhere). See `embedded-firmware/references/persistence-and-power-fail.md`.

### 1.5 The machine module and port extras

| Class or function | Use |
| --- | --- |
| `Pin`, `Signal` | GPIO, pulls, IRQs (`Pin.irq(handler, trigger, hard=...)`); `Signal` handles active-low |
| `ADC`, `ADCBlock` | Analog input; `read_u16()` is portable, `read_uv()` calibrated where supported |
| `PWM` | Duty with `duty_u16()`, `freq()` |
| `UART`, `SPI`, `I2C`, `I2S` | Hardware buses; `SoftI2C`, `SoftSPI` for bit-banging any pins |
| `Timer` | Periodic callbacks (soft by default on many ports) |
| `RTC`, `WDT` | Clock; watchdog (cannot be stopped once started) |
| `deepsleep()`, `lightsleep()` | Low power; deep sleep restarts from `boot.py` |
| `freq()`, `unique_id()`, `reset_cause()` | CPU clock, serial number, why it reset |
| `mem8/16/32` | Direct register access |

Port extras: `esp32.RMT` (precise pulse trains, WS2812), `esp32.NVS`, `esp32.Partition` (OTA), `network.WLAN`, `bluetooth` (low level) with `aioble` on top, `espnow`; `rp2.PIO` and `rp2.StateMachine` (cycle-exact I/O written in Python syntax); `pyb` on stm32.

Interrupt handler rules:
- A hard IRQ (`hard=True`, or ports where IRQs are always hard) runs immediately but must not allocate memory: no list appends, no float math that creates objects, no string formatting.
- Call `micropython.alloc_emergency_exception_buf(100)` at start-up so errors inside handlers can be reported.
- Defer work with `micropython.schedule(func, arg)` or set an `asyncio.ThreadSafeFlag`; the scheduled function runs soon after, outside interrupt context.
- Do not count fast pulses in Python. Above a few kHz use a hardware counter (the ESP32 PCNT peripheral through `esp32.PCNT`, or the portable `machine.Counter` and `machine.Encoder` built on it, all documented in MicroPython 1.26.0 (the 1.25.0 `esp32` docs have no PCNT section); an RP2 PIO program; or an external counter).

### 1.6 asyncio

```python
import asyncio
from machine import Pin

flag = asyncio.ThreadSafeFlag()
btn = Pin(0, Pin.IN, Pin.PULL_UP)
btn.irq(lambda p: flag.set(), Pin.IRQ_FALLING)

async def button_task():
    while True:
        await flag.wait()               # only one task may wait on a ThreadSafeFlag
        await asyncio.sleep_ms(20)      # debounce
        if btn.value() == 0:
            print("pressed")

async def blink(led, period_ms):
    while True:
        led.toggle()
        await asyncio.sleep_ms(period_ms)

async def main():
    asyncio.create_task(button_task())
    asyncio.create_task(blink(Pin(2, Pin.OUT), 500))
    while True:
        await asyncio.sleep(10)

asyncio.run(main())
```

- `asyncio` is a subset of CPython's: `run`, `create_task`, `sleep`, `sleep_ms`, `gather`, `wait_for` (raises `asyncio.TimeoutError`), `Event`, `Lock`, `ThreadSafeFlag`, streams.
- `Event.set()` must be called from a task; from an IRQ or another thread use `ThreadSafeFlag`.
- A coroutine that never awaits blocks everything. Put `await asyncio.sleep_ms(0)` inside long loops.
- `aiorepl` (from micropython-lib) gives a REPL while the application keeps running.

### 1.7 Speed: native, viper, assembler

- `@micropython.native` emits machine code instead of bytecode: roughly 2 times faster, larger code. `raise` needs an argument and `micropython.schedule` callbacks do not run during native code.
- `@micropython.viper` uses machine-word integers (wraps modulo 2^32) and typed pointers `ptr8`, `ptr16`, `ptr32`. No bounds checks, no default arguments, floats not optimised. Do casts at function entry, not in the loop.
- `@micropython.asm_thumb` (Cortex-M ports) and `@micropython.asm_xtensa` (ESP8266/ESP32) allow inline assembly for the last few cycles (common practice; check port support).
- `const()` substitutes integer constants at compile time.
- Bytes operations are several times faster than string operations; integers are much faster than floats on chips without an FPU.

Performance to expect (approximate; measure on your board):

| Operation | Approximate figure | Source |
| --- | --- | --- |
| 1,000,000-iteration summing loop, ESP32 at 240 MHz | about 4.5 s bytecode, 2.6 s native, 0.15 s viper | Third-party typical results (Luis Llamas) |
| Pin toggle with `Pin.value()` in native code, ESP8266 at 80 MHz | about 46 kHz (21.8 us per cycle) | MicroPython forum measurement |
| Pin toggle with viper and direct register writes, ESP8266 at 80 MHz | about 2.7 MHz; 6.7 MHz unrolled | MicroPython forum measurement |
| `gc.collect()` when called frequently | about 1 ms | MicroPython docs |
| Automatic GC on a fragmented heap | several ms, at unpredictable times | MicroPython docs |

Rule of thumb from these figures (computed): plain Python on a 240 MHz ESP32 does a few hundred thousand simple loop iterations per second, so a 1 kHz control loop leaves only a few hundred Python operations per tick, minus GC pauses. Anything faster belongs in a peripheral, PIO program, viper function or C module.

### 1.8 Memory

- Check RAM with `gc.mem_free()`, `gc.mem_alloc()` and `micropython.mem_info()`. Free heap varies by port and build. On ESP32 the Python heap starts small (56 KB on the original ESP32, 36 KB on the C2 and on the S2 without PSRAM, 64 KB on the other chips, per `ports/esp32/mpconfigport.h` in 1.27.0 to 1.29.0) and grows on demand with further regions taken from the ESP-IDF heap (`MICROPY_GC_SPLIT_HEAP_AUTO`), so `gc.mem_free()` just after boot shows only part of what a program can allocate; measure with the real workload.
- Allocation failures usually come from fragmentation, not total size: a 20 KB bytearray fails with 60 KB "free" in small pieces. Allocate big buffers first, at start-up.
- Use `bytearray`, `array` and `memoryview` slices; use `readinto()` instead of `read()`. Slicing a `bytearray` copies; a `memoryview` does not.
- Importing a 500-line `.py` file compiles it on the device and can need tens of KB at once. Ship `.mpy` files (compiled with `mpy-cross`, matching the firmware's `.mpy` version) or freeze them.
- `gc.threshold(n)` triggers collection earlier and keeps pauses shorter.

### 1.9 Frozen modules and custom firmware

Freezing compiles Python into the firmware image; bytecode and constant strings then run from flash instead of RAM.

```python
# manifest.py
include("$(PORT_DIR)/boards/manifest.py")   # keep the port's default modules
package("app", base_path="src")              # freeze src/app/ as a package
module("config_defaults.py", base_path="src")
require("aiorepl")                           # from micropython-lib
```

Build (esp32 needs ESP-IDF installed at the version the port documents; rp2 needs the Pico SDK submodules):

```sh
git clone https://github.com/micropython/micropython && cd micropython
make -C mpy-cross
cd ports/esp32
make submodules
make BOARD=ESP32_GENERIC_S3 FROZEN_MANIFEST=/abs/path/manifest.py
```

User C modules for drivers that must be fast or wrap a C library:

```sh
# CMake ports (esp32, rp2): point at a micropython.cmake that includes each module
make BOARD=ESP32_GENERIC_S3 USER_C_MODULES=/abs/path/modules/micropython.cmake
# Make ports (stm32, unix): point at the folder containing module subfolders
make BOARD=PYBV11 USER_C_MODULES=/abs/path/modules
```

Each module folder holds the C sources, `micropython.mk` and `micropython.cmake`, and registers itself with `MP_REGISTER_MODULE(MP_QSTR_name, module_obj)`. If it compiles but will not import, the enabling macro around `MP_REGISTER_MODULE` was not set; run `make clean` after adding modules.

Native `.mpy` modules (compiled C loaded at run time without rebuilding firmware) exist for when a custom firmware build is not possible; they are limited to the architecture they were built for.

## 2. CircuitPython

### 2.1 Status and boards

Adafruit's fork of MicroPython. CircuitPython 10.3.1 (14 September 2026) is the latest stable; 10.4.0 alphas exist. The downloads page lists 677 boards across Espressif (ESP32, S2, S3, C3, C5, C6), Raspberry Pi RP2040/RP2350, Microchip SAMD21/SAMD51, Nordic nRF52840, STM32F405 and NXP i.MX RT families.

Install: most native-USB boards take a `.uf2` dropped onto a bootloader drive (BOOTSEL on RP2040/RP2350, double-tap reset on SAMD, nRF52840 and TinyUF2-equipped ESP32-S2/S3). The original ESP32 and ESP32-C3/C6 have no native USB, so they are flashed with esptool or the web installer and edited over the web or BLE workflow.

### 2.2 Workflows and files

- USB workflow: the board appears as the CIRCUITPY drive plus a serial REPL. Saving `code.py` reloads it automatically.
- CIRCUITPY is writable by the host and read-only to your code. To log data from code, call `storage.remount("/", readonly=False)` in `boot.py` (usually behind a switch), after which the host must not write. A CPSAVES partition, where configured, is writable by code.
- `boot.py` runs once before USB starts (output goes to `boot_out.txt`); `code.py` (or `main.py`) runs after every reload; `safemode.py` runs after a crash-induced safe-mode reset.
- `settings.toml` holds environment values read with `os.getenv()`, including `CIRCUITPY_WIFI_SSID`, `CIRCUITPY_WIFI_PASSWORD` and `CIRCUITPY_WEB_API_PASSWORD`.
- Web workflow (Wi-Fi boards): with the API password set, an HTTP server on port 80 exposes the file system at `/fs/` and an editor at `/code/` loaded from code.circuitpython.org. Basic authentication with a blank user name: the docs state it is not secure, so keep it off untrusted networks and disable it in products.
- BLE workflow: file transfer and REPL over a bonded BLE connection.
- Status LED: one green flash means the code finished, two red flashes an exception, three yellow flashes safe mode.
- Opening the serial port at 1200 baud and disconnecting reboots into the bootloader.

### 2.3 Libraries

- The Adafruit CircuitPython Library Bundle holds several hundred drivers (sensors, displays, motor drivers, protocols) as `.mpy` files compiled for a specific CircuitPython major version. Mismatched major versions fail to import.
- `circup` (install with `pip install circup`) manages them on a connected board: `circup install adafruit_bme280`, `circup update`, `circup freeze` to list versions.
- Copy only the libraries you use into `/lib`; the full bundle does not fit on small boards.
- Many drivers are written against `busio.I2C` and run on Raspberry Pi Linux through Adafruit Blinka, which helps when prototyping on a Pi.

### 2.4 Hardware modules

| Module | Use |
| --- | --- |
| `board` | Named pins and default buses (`board.I2C()`, `board.LED`) |
| `digitalio`, `analogio`, `pwmio` | GPIO, ADC/DAC, PWM |
| `busio` | I2C, SPI, UART |
| `keypad` | Debounced buttons and key matrices, scanned in the background |
| `countio`, `rotaryio` | Pulse counting and encoders in C |
| `rp2pio` | PIO programs on RP2040/RP2350 |
| `usb_hid`, `usb_midi`, `usb_cdc` | Act as keyboard, mouse, MIDI or extra serial port |
| `wifi`, `socketpool`, `ssl` | Networking on Espressif and Pico W boards |
| `alarm` | Deep and light sleep with pin, time or touch wake-up |
| `microcontroller`, `supervisor`, `storage` | Reset, NVM, reload control, file system mounts |

### 2.5 displayio

- `displayio` composes a scene from `Group` objects holding `TileGrid` elements backed by `Bitmap` and `Palette` objects; text comes from the `adafruit_display_text` library with BDF/PCF fonts via `adafruit_bitmap_font`.
- Boards with built-in screens expose `board.DISPLAY`. For external SPI or I2C panels, CircuitPython 9 moved the bus and display classes out of `displayio` into `fourwire`, `i2cdisplaybus`, `busdisplay` and `epaperdisplay`; follow the driver library's current example.
- Refresh is automatic by default; for flicker-free updates set `auto_refresh = False` and call `refresh()` after changing a group.
- Large bitmaps cost RAM at full colour depth; use palettes with few colours. Font and non-Latin text handling are covered in `embedded-firmware/references/displays-and-fonts.md` and `peripherals/references/displays.md`.

### 2.6 Differences from MicroPython

| Aspect | MicroPython | CircuitPython |
| --- | --- | --- |
| Hardware API | `machine` module, port-specific modules | Unified `board`, `busio`, `digitalio`; no `machine` |
| Interrupts and threads | Pin IRQs, timers, `_thread` on some ports | No user interrupts or threads; `asyncio` on many boards; background C modules (`keypad`, `countio`, audio) |
| Editing | `mpremote`, IDEs (Thonny) | USB drive, web or BLE workflow, auto-reload |
| Start-up files | `boot.py`, `main.py` | `boot.py`, `code.py`, `safemode.py`, `settings.toml` |
| Crash handling | Drops to REPL unless code resets | Safe mode keeps files reachable |
| Standard modules | Names such as `time`, `os` with MicroPython extensions | `time`, `os`, `random` are strict CPython subsets; `time.monotonic()` for ticks |
| Error messages | English | Translated into more than 10 languages |
| Floats | Port-dependent | Always enabled |
| Custom C | User C modules, native `.mpy` | Fork and build the firmware |

## 3. When Python on an MCU is the right choice

| Good fit | Poor fit |
| --- | --- |
| Prototypes and proof-of-concept rigs | Control loops above about 1 kHz with tight jitter |
| Education, workshops | Battery products needing microamp average current (after deep sleep MicroPython resumes from the main script as after a hard reset, so the interpreter starts up again on every wake; measure that awake time) |
| Lab fixtures, test jigs, data loggers | Parts with under about 64 KB RAM or 512 KB flash |
| Network gadgets glued from libraries (MQTT, HTTP, displays) | Safety functions, certified products |
| UI and display experiments on ESP32-S3 or RP2350 | Products where source must not be readable from the device |
| Field-configurable devices edited by non-programmers | High-volume products where a cheaper MCU in C saves BOM cost |

Hybrid approach (common practice): keep the time-critical part in a peripheral, a PIO program or a C module, and the application logic in Python.

## 4. Deployment and updates in products

- Pin the firmware version and the library versions; build a custom image with application code frozen and `main.py` reduced to `import app; app.main()`.
- Disable or protect the REPL in production: build without the USB/UART REPL attached, or require a hardware jumper before enabling it (common practice). A reachable REPL lets anyone read and replace the code.
- Enable `machine.WDT(timeout=8000)` early in `main.py` and feed it from the main loop or a supervising task.
- Store settings in a JSON file written atomically (write `cfg.tmp`, then `os.rename()` over `cfg.json`) or in `esp32.NVS`.
- Firmware OTA on ESP32: use an OTA partition table and `esp32.Partition`: `Partition(Partition.RUNNING).get_next_update()`, write the new image with `writeblocks()`, `set_boot()`, reset, then call `Partition.mark_app_valid_cancel_rollback()` after a self-test so a bad image rolls back. Application-only updates can replace `.mpy` files on the file system, with a fallback copy of the previous version.
- ESP32 secure boot and flash encryption are ESP-IDF build settings. The MicroPython ESP32 port is an ESP-IDF application configured by the `sdkconfig` files a board definition lists, and its README does not cover either feature, so they need a custom board definition with your own `sdkconfig` fragment and your own testing on each MicroPython release. See `embedded-firmware/references/flashing-and-debugging.md` and `embedded-firmware/references/webui-and-ota.md`.
- For production programming, flash one golden image containing firmware plus a pre-populated file system (read back the full flash from a configured unit with esptool), instead of copying files board by board (common practice).

## 5. Testing

- Split code into pure logic (parsers, state machines, calculations) and thin hardware wrappers. Run the logic under the MicroPython unix port (`ports/unix`, with `unittest` installed through `mip`) or under CPython with `pytest`.
- Provide a fake `machine` module on the host path that records pin writes and serves canned ADC readings.
- Install `unittest` on the device with `mpremote mip install unittest` for on-target tests; keep them out of the shipped image.
- Run soak tests with `micropython.mem_info()` and `gc.mem_free()` logged every minute to detect leaks and fragmentation before shipping.
- Test power loss during file writes (LittleFS tolerates it, FAT may not) and brown-out recovery with the watchdog enabled. See `embedded-firmware/references/testing-and-release.md`.

## Sources

- https://micropython.org/download/
- https://micropython.org/download/ESP32_GENERIC_S3/
- https://github.com/micropython/micropython/releases
- https://docs.micropython.org/en/latest/reference/mpremote.html
- https://docs.micropython.org/en/latest/reference/speed_python.html
- https://docs.micropython.org/en/latest/reference/manifest.html
- https://docs.micropython.org/en/latest/develop/cmodules.html
- https://docs.micropython.org/en/latest/library/asyncio.html
- https://docs.micropython.org/en/latest/esp32/general.html
- https://docs.micropython.org/en/latest/library/esp32.html
- https://docs.micropython.org/en/latest/library/machine.Counter.html
- https://docs.micropython.org/en/v1.26.0/library/esp32.html
- https://docs.micropython.org/en/v1.26.0/library/machine.Counter.html
- https://docs.micropython.org/en/v1.26.0/library/machine.Encoder.html
- https://docs.micropython.org/en/v1.25.0/library/esp32.html
- https://docs.micropython.org/en/latest/library/machine.html
- https://raw.githubusercontent.com/micropython/micropython/v1.29.0/ports/esp32/mpconfigport.h (also v1.27.0 and v1.28.0)
- https://raw.githubusercontent.com/micropython/micropython/master/ports/esp32/main.c
- https://raw.githubusercontent.com/micropython/micropython/master/ports/esp32/gccollect.c
- https://raw.githubusercontent.com/micropython/micropython/v1.29.0/ports/esp32/README.md
- https://forum.micropython.org/viewtopic.php?p=16445
- https://www.luisllamas.es/en/micropython-optimization-native-viper/
- https://docs.circuitpython.org/en/latest/README.html
- https://docs.circuitpython.org/en/latest/docs/workflows.html
- https://docs.circuitpython.org/en/latest/shared-bindings/support_matrix.html
- https://circuitpython.org/downloads
- https://github.com/adafruit/circuitpython/releases
