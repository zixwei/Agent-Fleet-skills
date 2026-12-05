# Rust, TinyGo and other firmware languages

Use this file when a user wants to write MCU firmware in Rust, Go (TinyGo) or a less common language (JavaScript, Lua, Nim, Zig, Toit), or asks whether one of these is a sensible choice for a product. It covers the embedded Rust ecosystem (embedded-hal 1.0, per-family HALs, embassy, RTIC, probe-rs, defmt), TinyGo and the status of the smaller projects. Neighbouring topics: C and C++ with Arduino or PlatformIO in `embedded-firmware/references/arduino-and-platformio.md`; vendor C SDKs in `embedded-firmware/references/vendor-sdks.md`; FreeRTOS and Zephyr in `embedded-firmware/references/rtos-and-zephyr.md`; Python in `embedded-firmware/references/micropython-circuitpython.md`; probes, SWD and RTT in `embedded-firmware/references/flashing-and-debugging.md`; choosing the chip in `microcontrollers/references/mcu-selection.md`.

Project status changes quickly in this area. Each status claim below carries the month it was checked; recheck the project's site before committing a product to it.

## Quick rules

- Choose Rust when the team will maintain the firmware for years, the code has complex state or protocol parsing, or memory safety matters (network-facing devices). Stay in C/C++ when the product depends on a vendor stack only available in C (certified BLE or Wi-Fi stacks, Matter) or the team has no Rust experience and a short deadline.
- Write drivers against `embedded-hal` 1.0 traits so they run on any chip; use the async `embedded-hal-async` traits with embassy.
- Default executor choice: embassy for async multitasking on Cortex-M, RP2040/RP2350, nRF and ESP; RTIC for hard real-time, interrupt-priority-driven designs on a single core.
- On ESP32 chips use `esp-hal` (official, no_std, 1.0 since October 2025). Use `esp-idf-hal`/`esp-idf-svc` (std on top of ESP-IDF) only when you need ESP-IDF components; those crates are community-maintained.
- Generate projects from templates (`esp-generate`, knurling `app-template`, `rp2040-project-template`, `rp235x-project-template`) rather than writing `memory.x`, `.cargo/config.toml` and linker flags by hand.
- Use probe-rs (`probe-rs run`, `cargo embed`, VS Code debugger) with any CMSIS-DAP, ST-Link, J-Link or ESP32 built-in USB-JTAG probe, and defmt over RTT for logging.
- Build release profiles with `opt-level = "s"` or `"z"`, `lto = true` and `debug = true` (debug info costs no flash and keeps backtraces usable) (common practice).
- Pin the toolchain with `rust-toolchain.toml` and commit `Cargo.lock` for firmware binaries.
- TinyGo is a good fit for hobby and education projects on RP2040/RP2350, nRF52 and SAMD; check driver and radio support before choosing it for ESP32 products.
- Do not start products on Mongoose OS, NodeMCU Lua or Espruino-on-ESP32 without checking current maintenance; prefer them only to maintain existing devices.

## 1. Embedded Rust basics

- Firmware is `#![no_std]` (only `core`, plus `alloc` if you provide a global allocator) and `#![no_main]` (the runtime crate supplies the entry point). You must link exactly one panic handler (`panic-probe`, `panic-halt`, or the HAL's own such as `esp-backtrace`).
- Layers: PAC (peripheral access crate, generated from SVD files, raw registers) then HAL (safe drivers implementing embedded-hal traits) then BSP (board pin names) then your application. Most applications only touch the HAL.
- The HAL hands out each peripheral once (`let p = embassy_rp::init(...)`); ownership rules then prevent two drivers from using the same pin or UART.

Rust targets by core:

| Core | Target triple | Example chips |
| --- | --- | --- |
| Cortex-M0, M0+ | `thumbv6m-none-eabi` | RP2040, STM32G0, STM32C0 |
| Cortex-M3 | `thumbv7m-none-eabi` | STM32F1 |
| Cortex-M4F, M7F | `thumbv7em-none-eabihf` | STM32F4, STM32G4, nRF52840, STM32H7 |
| Cortex-M33 with FPU | `thumbv8m.main-none-eabihf` | RP2350 (Arm cores), nRF5340, STM32U5 |
| RISC-V RV32IMC | `riscv32imc-unknown-none-elf` | ESP32-C3, CH32V (some) |
| RISC-V RV32IMAC | `riscv32imac-unknown-none-elf` | ESP32-C6, ESP32-H2 |
| Xtensa LX6/LX7 | `xtensa-esp32-none-elf`, `xtensa-esp32s3-none-elf` | ESP32, ESP32-S3 (needs the `espup` toolchain) |

Add a target with `rustup target add thumbv7em-none-eabihf`. Only the Xtensa targets need a non-standard toolchain; the espup README notes that only RISC-V Espressif targets use the stable Rust channel.

## 2. embedded-hal 1.0

Released 9 January 2024 after years of 0.2.x. The split:

| Crate | Contents |
| --- | --- |
| `embedded-hal` | Blocking traits: `digital` (`OutputPin`, `InputPin`, `StatefulOutputPin`), `i2c::I2c`, `spi::SpiBus` and `spi::SpiDevice`, `delay::DelayNs`, `pwm` |
| `embedded-hal-async` | Async versions, plus `digital::Wait` (`wait_for_high()`, `wait_for_low()`, edge waits) for interrupt pins |
| `embedded-hal-nb` | `nb`-style polling traits for serial and SPI |
| `embedded-hal-bus` | Bus sharing: several `SpiDevice`s with their own chip-select pins on one `SpiBus`, shared I2C, using common mutex types |
| `embedded-io`, `embedded-io-async` | Byte-stream `Read`/`Write` traits; serial ports implement these instead of a serial trait |

Changes from 0.2 that break old drivers: timer and countdown traits were removed (no generic design worked), serial traits moved to `embedded-io`, all pin operations return `Result`, and SPI drivers should take a `SpiDevice` (which owns chip-select and bus locking) rather than a bus plus a CS pin. Many crates on crates.io still target 0.2; check the dependency before choosing a sensor driver, and prefer drivers that offer both blocking and async APIs.

Minimal portable driver signature:

```rust
pub struct Tmp117<I2C> { i2c: I2C, addr: u8 }

impl<I2C: embedded_hal::i2c::I2c> Tmp117<I2C> {
    pub fn temperature_mc(&mut self) -> Result<i32, I2C::Error> {
        let mut buf = [0u8; 2];
        self.i2c.write_read(self.addr, &[0x00], &mut buf)?;
        let raw = i16::from_be_bytes(buf) as i32;
        Ok(raw * 625 / 80)             // 7.8125 m°C per LSB = 625/80; no i32 overflow
    }
}
```

Unit test such drivers on the host with `embedded-hal-mock`, which checks the exact sequence of bus transactions (common practice).

## 3. HALs per family

| Family | Official or main HAL | Async/embassy | Notes (checked October 2026) |
| --- | --- | --- | --- |
| ESP32, C2, C3, C5, C6, C61, H2, P4, S2, S3 | `esp-hal` (Espressif-funded, esp-rs) | Built in; works with embassy | 1.0 released 30 October 2025. Stable: init, GPIO, UART, SPI, I2C (blocking and async), `time`, `#[main]`, `esp-config`. Everything else sits behind the `unstable` feature. Low-power cores: `esp-lp-hal` |
| ESP32 radios | `esp-radio` (formerly `esp-wifi`) | Yes | Wi-Fi, BLE, ESP-NOW, 802.15.4; the next stabilisation target, not yet 1.0 |
| ESP32 with ESP-IDF | `esp-idf-hal`, `esp-idf-svc`, `esp-idf-sys` (std) | Partial | Community effort; Espressif puts "little to no paid developer time" in them; may lag the latest ESP-IDF |
| RP2040, RP2350 | `rp2040-hal`, `rp235x-hal` (rp-rs) | `embassy-rp` (RP2040 and RP235x) | `embassy-rp` features `rp2040`, `rp235xa`, `rp235xb`. Pico W Wi-Fi through the `cyw43` driver in the embassy repository (common practice) |
| STM32 (all families) | `embassy-stm32` | Yes | Single HAL generated from metadata for every STM32 family; the older per-family `stm32f4xx-hal` and similar crates from stm32-rs remain for blocking code |
| nRF52, nRF53, nRF91 | `embassy-nrf`, `nrf-hal` | Yes | BLE through `nrf-softdevice` (Rust bindings to Nordic's SoftDevice binaries S112 to S140; its README lists nRF52 parts only) or the pure-Rust TrouBLE host on Nordic's SoftDevice Controller (`nrf-sdc`), which offers central, peripheral, basic GATT server and client and L2CAP channels and names qualification only as a future goal; pick by the roles and GATT features you need |
| WCH CH32V | `ch32-hal` | Yes | Listed by embassy; younger ecosystem |

ESP-specific setup:

```sh
cargo install espup --locked && espup install     # Xtensa toolchain; skip for C3/C6/H2-only work
cargo install esp-generate espflash --locked
esp-generate                                      # interactive project generator
cargo run --release                               # builds, flashes with espflash, opens monitor
```

`espflash` flashes over the serial bootloader or the built-in USB-Serial-JTAG and decodes backtraces in its monitor. Use probe-rs instead when you need breakpoints (ESP32-C3, C6, S3 through the built-in USB-JTAG).

## 4. Embassy

- `embassy-executor` runs async tasks that are statically allocated at compile time: no heap, no per-task stack. Each `.await` is a yield point, so tasks share one stack and RAM use is the size of the largest set of live futures.
- `InterruptExecutor` instances run at chosen interrupt priorities, so a high-priority executor preempts the thread-mode executor. Use one for latency-critical tasks.
- Companion crates: `embassy-time` (`Timer::after_millis()`, `Ticker` for periodic loops), `embassy-sync` (`Mutex`, `Channel`, `Signal`, `Watch`), `embassy-net` (TCP/IP with DHCP and DNS), `embassy-usb` (CDC-ACM, HID), `embassy-boot` (power-fail-safe A/B bootloader with trial boot and rollback), `lora-rs` crates.
- HALs work without the executor, so blocking code can adopt async later.

```rust
#![no_std]
#![no_main]
use embassy_executor::Spawner;
use embassy_rp::gpio::{Level, Output};
use embassy_time::Timer;
use {defmt_rtt as _, panic_probe as _};

#[embassy_executor::main]
async fn main(_spawner: Spawner) {
    let p = embassy_rp::init(Default::default());
    let mut led = Output::new(p.PIN_25, Level::Low);
    loop {
        led.toggle();
        Timer::after_millis(500).await;
    }
}
```

Pitfalls (common practice):
- A long computation without an `.await` blocks every task on that executor. Split it, or move it to a separate executor.
- `Ticker` keeps a fixed period; `Timer::after()` in a loop drifts by the loop body time.
- Share peripherals between tasks with `embassy_sync::mutex::Mutex` or, better, give one task ownership and send it messages through a `Channel`.
- Spawned task functions need `'static` arguments; pass peripherals by value and use `StaticCell` for buffers.

## 5. RTIC

- RTIC v2 is a concurrency framework without a software kernel: scheduling is done by the interrupt controller (NVIC on Cortex-M, CLIC on RISC-V). Hardware tasks are bound to interrupts; software tasks are `async` and run on per-priority executors.
- Resources use the Stack Resource Policy: each shared resource gets a ceiling priority from the highest task that uses it, and locking raises the priority to that ceiling. The result is race-free and deadlock-free by construction, with timing that can be analysed.
- Choose RTIC for motor control, power conversion or protocol timing on a single core, where you want the compiler to prove there is no data race and the interrupt priorities to be the scheduling model. Choose embassy when the application is mostly I/O waiting (networking, USB, BLE).

## 6. Tooling: probe-rs, defmt, templates

probe-rs:
- `probe-rs run --chip <name> target/.../app` flashes, resets and prints RTT and defmt output; set it as the cargo runner in `.cargo/config.toml` so `cargo run` does all of it.
- `cargo flash` only programs; `cargo embed` gives a multi-channel RTT terminal and GDB server; the VS Code extension implements the Debug Adapter Protocol (breakpoints, variables, RTT).
- Probes: any CMSIS-DAP probe (Raspberry Pi Debug Probe, picoprobe firmware), ST-Link V2 (firmware 2.26 or later) and V3 (3.2 or later), SEGGER J-Link (works, slower than SEGGER's tools), FTDI FT232H/FT2232/FT4232 adapters including ESP-Prog, ESP32 built-in USB-JTAG, Glasgow.
- Linux needs the `69-probe-rs.rules` udev file; Windows needs WinUSB (Zadig) for most probes but ST's own driver for ST-Link.
- `probe-rs chip list` shows target names. For chips not built in, targets can be generated from CMSIS-Packs.

defmt:
- "Deferred formatting": format strings are interned into the ELF at compile time and the device sends only indices and raw argument bytes; the host formats them. Logs cost a few bytes and microseconds instead of a `printf` implementation.
- Transport is usually `defmt-rtt` (SEGGER RTT through the debug probe); `defmt-print` decodes frames from other links such as UART. Requires the ELF file on the host, so archive the exact ELF of every release.
- Levels error, warn, info, debug, trace; filter at compile time with the `DEFMT_LOG` environment variable.
- For on-target tests use `embedded-test` with probe-rs; `defmt-test` depends on the deprecated `probe-run`.

Templates:

```sh
cargo install cargo-generate flip-link
cargo generate --git https://github.com/knurling-rs/app-template --branch main --name my-app
```

The knurling template sets up probe-rs, defmt and `flip-link` (a linker wrapper that places the stack below static data so overflow faults instead of silently corrupting RAM). It defaults to `thumbv6m-none-eabi`; change the target and the `--chip` runner argument for your part. For RP chips use `rp2040-project-template` or `rp235x-project-template`; RP images can be flashed without a probe with `picotool` (UF2 over BOOTSEL), or with a probe through probe-rs.

## 7. When Rust pays off

| Pays off | Costs more than it returns |
| --- | --- |
| Network-facing devices (parsers, TLS, OTA) where memory-safety bugs become security bugs | Products built around a vendor's C-only stack (Matter SDK, certified BLE stack, cellular modem SDK) |
| Long-lived products with several developers; refactoring is safer | One-off prototypes where Arduino libraries already exist for every part |
| Async I/O-heavy designs (embassy) on RP2040/RP2350, STM32, nRF | Teams new to Rust under a short deadline (expect weeks of ramp-up) |
| Reusable driver crates shared across product lines | Unusual MCUs without a HAL (8-bit AVR works but is niche; PIC, many Chinese MCUs have little or no support) |
| Host-side unit tests of logic with `cargo test` | When certification requires a qualified C toolchain (Ferrocene is a Rust toolchain qualified for ISO 26262 ASIL D, IEC 61508 SIL 3 and IEC 62304 Class C, with a certified subset of `core`; its qualified targets include Cortex-M `thumbv7em` and `thumbv8m.main`, while `thumbv6m` (Cortex-M0/M0+) is supported but not qualified; match the version and target to your standard) |

Practical notes (common practice):
- Binary size: a Rust blinky with defmt is a few KB; with embassy-net and TLS expect hundreds of KB, similar to C. Check with `cargo size` (cargo-binutils) or `cargo bloat`.
- Compile times are longer than C; keep the workspace small and use `cargo check` in the editor.
- Mixed C and Rust is possible (`bindgen` for C headers, `cc` crate to build C), which lets a product keep a vendor C library while writing new code in Rust.

## 8. TinyGo

Status (checked October 2026): release 0.42.0 (September 2026) supports Go up to 1.27; 0.41.0 raised the minimum Go version to 1.23. TinyGo states support for over 150 boards and devices.

Families covered: RP2040 and RP2350 (Pico, Pico W, Pico 2, Pico 2 W, XIAO), nRF52 (nRF52840 boards, nice!nano), SAMD21 and SAMD51 (Feather M0/M4, XIAO SAMD21), STM32 (Nucleo, Blue Pill, F405 Feather), ESP32, ESP32-C3, ESP32-S3, ESP8266, and AVR (Arduino Uno, Nano, Mega).

```sh
tinygo flash -target=pico ./cmd/app     # build and flash over the UF2 bootloader
tinygo monitor                          # serial monitor
tinygo build -o app.uf2 -target=pico2 ./cmd/app
```

Limits (from the TinyGo language-support page):
- Garbage collection works but is much slower than standard Go and weaker on very small chips (AVR).
- `reflect` is mostly implemented; maps work but can be slow (struct keys compare through reflection).
- Many standard library packages do not compile, and compiling does not guarantee they work.
- `recover` works on most architectures. TinyGo's language-support page says runtime panics (nil dereference, divide by zero) cannot be recovered, but the 0.42.0 changelog says they now can: test on your TinyGo version before relying on it.
- `#cgo` directives are only partly supported.
- Goroutines and channels work; on microcontrollers the default `tasks` scheduler runs them inside one core, so a goroutine that never blocks starves the others. On RP2040 and RP2350 the targets still default to `tasks`; the `-scheduler=cores` option (RP2040 from 0.38.0, RP2350 from 0.39.0) spreads goroutines over both cores.

Radio support: the Pico W and Pico 2 W Wi-Fi chip (CYW43439) is driven through the `github.com/soypat/cyw43439` package that TinyGo's board pages link, and its BLE through `tinygo.org/x/bluetooth`; external Wi-Fi co-processors go through `tinygo.org/x/drivers` (`espat` for ESP-AT over UART, `wifinina` for nina-fw over SPI, `rtl8720dn`, `comboat`); BLE on nRF52 uses the `tinygo.org/x/bluetooth` package with the SoftDevice. On-chip ESP32 Wi-Fi support was still being added in 0.41 and 0.42 (an `espradio` build tag, ROM linker symbols for ESP32-C3), so treat it as experimental.

Choose TinyGo for teaching, makers who know Go, and small RP2040/nRF52 gadgets. Avoid it for products needing certified radio stacks, OTA infrastructure or heavy standard-library use.

## 9. Other languages and frameworks

| Project | Language | Status (checked October 2026) | Verdict |
| --- | --- | --- | --- |
| Espruino | JavaScript interpreter | Active on its own hardware: Puck.js, Pixl.js, Bangle.js 1 and 2, Jolt.js, Espruino Pico and WiFi, MDBT42Q module. ESP32 port supports Wi-Fi (station and AP, 4 stations max), BLE, SPI, I2C, ADC and DAC; no OTA, no Bluetooth Classic; page covers the original ESP32 only | Good on Espruino's own boards (BLE wearables); avoid ESP32 for products |
| NodeMCU | Lua 5.1 or 5.3 on ESP8266 (`release`/`dev`) and ESP32 (`dev-esp32`) | Community-supported; no prebuilt binaries (cloud build service or build from source); last release tag 3.0.0-release_20240225 (February 2024) | Maintenance only |
| Mongoose OS | C and mJS scripting, ESP32, ESP8266, STM32, TI CC3200/CC3220 | Site still lists it; latest GitHub release 2.20.0, shown as 15 December (unverified: the release page shows no year and GitHub's history pages refuse automated fetches) | Do not start new products |
| Toit | Toit language, sandboxed containers on a VM, ESP32 family | Active; v2.0.0-alpha.197 (5 August 2026); recent releases touch ESP32-S2, S3, C3, C6 and add ESP32-P4 | Interesting for fleets needing safe app updates; still alpha-versioned |
| MicroZig | Zig | "In development", API breaks likely; requires a Zig 0.17 development build | Hobby and experiments only |
| Nim | Nim compiled to C | No vendor HAL; the compiler guide recommends `nim c --os:any --mm:arc -d:useMalloc` for embedded, and `--opt:size -d:lto -d:strip` for small memory | Possible by calling vendor C SDKs; niche |
| Mbed OS | C++ | End of life July 2026 (see `embedded-firmware/references/rtos-and-zephyr.md`) | Migrate away |

For Arduino-style C++ alternatives that are alive (Arduino cores, PlatformIO frameworks), see `embedded-firmware/references/arduino-and-platformio.md`.

## Sources

- https://blog.rust-embedded.org/embedded-hal-v1/
- https://developer.espressif.com/blog/2025/10/esp-hal-1/
- https://github.com/esp-rs/esp-hal
- https://github.com/esp-rs/esp-idf-hal
- https://github.com/esp-rs/espup
- https://docs.espressif.com/projects/rust/book/
- https://embassy.dev/book/
- https://docs.embassy.dev/embassy-rp/
- https://rtic.rs/2/book/en/
- https://probe.rs/
- https://probe.rs/docs/getting-started/probe-setup/
- https://probe.rs/targets/
- https://defmt.ferrous-systems.com/introduction
- https://github.com/knurling-rs/app-template
- https://github.com/rp-rs/rp-hal
- https://tinygo.org/docs/reference/microcontrollers/
- https://tinygo.org/docs/reference/lang-support/
- https://tinygo.org/docs/concepts/faq/what-about-esp8266-esp32/
- https://github.com/tinygo-org/tinygo/releases
- https://www.espruino.com/
- https://www.espruino.com/ESP32
- https://github.com/nodemcu/nodemcu-firmware
- https://github.com/nodemcu/nodemcu-firmware/releases
- https://mongoose-os.com/
- https://github.com/cesanta/mongoose-os
- https://github.com/cesanta/mongoose-os/releases
- https://toit.io/
- https://github.com/toitlang/toit/releases
- https://github.com/ZigEmbeddedGroup/microzig
- https://nim-lang.org/docs/nimc.html
- https://raw.githubusercontent.com/embassy-rs/trouble/main/README.md
- https://raw.githubusercontent.com/embassy-rs/nrf-softdevice/master/README.md
- https://ferrocene.dev/en/
- https://public-docs.ferrocene.dev/main/user-manual/targets/index.html
- https://tinygo.org/docs/reference/usage/important-options/
- https://raw.githubusercontent.com/tinygo-org/tinygo/release/CHANGELOG.md
- https://raw.githubusercontent.com/tinygo-org/tinygo/release/targets/rp2040.json
- https://raw.githubusercontent.com/tinygo-org/tinygo/release/targets/rp2350.json
- https://tinygo.org/docs/reference/microcontrollers/featured/pico-w/
- https://tinygo.org/docs/reference/microcontrollers/boards/pico2-w/
- https://tinygo.org/docs/reference/devices/
- https://github.com/cesanta/mongoose-os/releases/tag/2.20.0
