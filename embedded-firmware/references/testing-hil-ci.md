# Testing, hardware in the loop and CI

Use this file to plan the test levels of a firmware project, write host unit tests with mocked hardware, fuzz parsers, run tests on the target, build a hardware-in-the-loop (HIL) bench driven by pytest, and set up GitHub Actions for host tests, toolchain builds, HIL runs and releases. Elsewhere: mock Arduino headers, the test catalogue and the release checklist in `embedded-firmware/references/testing-and-release.md`; the edit-build-flash-monitor loop and the serial marker convention in `embedded-firmware/references/dev-loop.md` (section 5) with `embedded-firmware/scripts/serial_expect.py`; `pio test` and `platformio.ini` details in `embedded-firmware/references/arduino-and-platformio.md` sections 4 to 6; ztest, Twister and native_sim in `embedded-firmware/references/rtos-and-zephyr.md` section 5; probes and production programming in `embedded-firmware/references/flashing-and-debugging.md`; bus capture and decoding in `embedded-firmware/references/bus-tools.md`; the runnable bench example in `embedded-firmware/examples/hil/`; the workflow in `embedded-firmware/examples/ci/firmware.yml`; CAN traffic from a test with `embedded-firmware/scripts/can_tool.py`.

## Quick rules

- Test at the lowest level that can catch the bug: logic on the host, drivers on the target, wiring and timing on the HIL bench. Most tests belong on the host.
- Keep application logic free of SDK calls behind a thin hardware abstraction (HAL) so it compiles on a PC. Mock the HAL, never the logic under test.
- Run host tests with AddressSanitizer and UndefinedBehaviorSanitizer (`-fsanitize=address,undefined`); they find buffer overruns the MCU tolerates silently.
- Fuzz every parser that reads bytes from outside: serial commands, radio frames, config files, OTA headers. Run each fuzzer for a fixed time in CI and keep the corpus in the repository.
- Give the firmware a machine-readable console: `[READY] <fw> <version>` after boot, `[ERROR] <code> <text>` on any failure, `[PASS] <test>` / `[FAIL] <test> <reason>` from a `selftest` command. Tests and scripts then need no screen scraping.
- A HIL test fails on any `[ERROR]` line, not only on a missing `[PASS]`.
- Never guess the serial baud rate, the CAN bitrate or the target chip in a test fixture; stop with `MISSING_PARAMETER`.
- Address serial ports by `/dev/serial/by-id/...` on Linux; `ttyUSB0` and `ttyACM0` numbers move when a board re-enumerates.
- Power-cycle the device under test (DUT) from the test: a hub with per-port power switching (uhubctl), a relay, or a programmable supply over SCPI. A real power cut catches bugs that a reset pin does not.
- Treat a flaky test as a bug with an owner and a deadline. Allow at most one automatic rerun, and never for safety checks.
- Pin everything CI uses: action versions (tag or, better, full commit SHA), container image tags, PlatformIO platforms, Arduino cores and libraries, the Zephyr manifest revision.
- Build release binaries only in CI from a tag, stamp the version from `git describe`, and upload the ELF and map file with the binary. The ELF decodes crash backtraces later.
- Run HIL jobs only on a self-hosted runner in a private repository, triggered by pushes to protected branches or by maintainers. Never run pull-request code from forks on a machine with hardware attached.
- One HIL job per bench at a time (`concurrency` group); flash, test, and leave the board in a known state.
- Report which level a version passed: host tests, toolchain build, HIL bench, field trial.

## 1. The firmware test pyramid

| Level | Runs on | Time per run | Catches | Tools |
| --- | --- | --- | --- | --- |
| Static checks | Host | Seconds | Type errors, undefined behaviour patterns, style | Compiler warnings (`-Wall -Wextra`), clang-tidy, cppcheck |
| Host unit tests | Host | Milliseconds per test | Logic, state machines, parsers, timer wrap, storage layout, power-fail paths | Unity + CMock (Ceedling), GoogleTest, doctest, `pio test -e native`, ztest on native_sim, ESP-IDF linux target |
| Fuzz and property tests | Host | Minutes (time-boxed) | Crashes and hangs on malformed input | libFuzzer, Hypothesis, sanitizers |
| Simulation | Host | Seconds | Kernel and driver integration without hardware | Zephyr native_sim, QEMU, Renode (common practice) |
| On-target unit tests | Dev board | Seconds to minutes | Compiler and toolchain differences, peripheral drivers, real timing, alignment | Unity on target, `pio test -e <board>`, Twister `--device-testing`, ESP-IDF unit-test app |
| HIL tests | Product board on a bench | Minutes | Wiring, boot behaviour, power cycling, bus devices, end-to-end features | pytest + pyserial, pytest-embedded, Twister with hardware map |
| Field or soak tests | Installed units | Days | Environment, EMC, wear, rare races | Event logs, reset-cause counters (`testing-and-release.md` section 7) |

Put the effort where the bugs are cheap to find. A typical split for a controller (common practice): several hundred host checks, a dozen on-target driver tests, ten to thirty HIL tests, one soak test per release.

## 2. Host unit tests

### 2.1 Unity, CMock and Ceedling (C)

Unity is a small C test framework (one `.c`, two headers); CMock generates mocks from headers; Ceedling is the Ruby build tool that ties them together. Install with `gem install ceedling` (Unity, CMock and CException come bundled), create a project with `ceedling new <name>`, and run `ceedling test:all`. As of October 2026 the latest Ceedling release is v1.1.6 (GitHub releases).

A test includes the header to mock with a `mock_` prefix; Ceedling finds `hal_i2c.h`, generates `mock_hal_i2c.c` and links it in:

```c
// test/test_sensor.c
#include "unity.h"
#include "sensor.h"          // code under test
#include "mock_hal_i2c.h"    // generated from hal_i2c.h

void setUp(void) {}
void tearDown(void) {}

void test_reads_temperature_in_centi_degrees(void) {
    uint8_t raw[2] = {0x19, 0x00};                       // 25.0 degC in the sensor's format
    hal_i2c_read_reg_ExpectAndReturn(0x48, 0x00, NULL, 2, 0);
    hal_i2c_read_reg_IgnoreArg_buf();
    hal_i2c_read_reg_ReturnArrayThruPtr_buf(raw, 2);
    int16_t t;
    TEST_ASSERT_EQUAL(0, sensor_read_cdeg(&t));
    TEST_ASSERT_EQUAL_INT16(2500, t);
}

void test_nack_is_reported_not_hidden(void) {
    hal_i2c_read_reg_ExpectAndReturn(0x48, 0x00, NULL, 2, -5);
    hal_i2c_read_reg_IgnoreArg_buf();
    int16_t t;
    TEST_ASSERT_EQUAL(SENSOR_ERR_BUS, sensor_read_cdeg(&t));
}
```

CMock names per mocked function `f`: `f_ExpectAndReturn()` (or `f_Expect()` for `void`), `f_IgnoreAndReturn()`, `f_AddCallback()` / `f_Stub()` (callback receives the call count), `f_IgnoreArg_<param>()`, and for pointer parameters `f_ExpectWithArray()`, `f_ReturnThruPtr_<param>()`, `f_ReturnArrayThruPtr_<param>(ptr, len)` and `f_ReturnMemThruPtr_<param>(ptr, size)`. The IgnoreArg and ReturnThruPtr functions exist only when the `:ignore_arg` and `:return_thru_ptr` plugins are listed under `:cmock: :plugins:` in Ceedling's `project.yml`. An unexpected call or a missing expected call fails the test.

### 2.2 GoogleTest and doctest (C++)

- GoogleTest gives fixtures, parameterised tests and gMock. Build with CMake, register tests with `gtest_discover_tests()`, run with `ctest`. Mock a C++ interface (`class II2c { virtual int read(...) = 0; }`) with `MOCK_METHOD`.
- doctest is a single header; it compiles fast and suits small host test programs. PlatformIO supports it on the native platform only.

```cmake
# host-tests/CMakeLists.txt
cmake_minimum_required(VERSION 3.21)
project(host_tests CXX C)
include(FetchContent)
FetchContent_Declare(googletest URL https://github.com/google/googletest/archive/refs/tags/<pinned-tag>.tar.gz)
FetchContent_MakeAvailable(googletest)
enable_testing()
add_executable(test_logic test_logic.cpp ../src/logic.c ../src/crc.c)
target_include_directories(test_logic PRIVATE ../src fakes)
target_link_libraries(test_logic GTest::gtest_main)
include(GoogleTest)
gtest_discover_tests(test_logic)
```

Run with `cmake -S host-tests -B build-host && cmake --build build-host && ctest --test-dir build-host --output-on-failure`. `ctest --output-junit report.xml` writes a CI report (CMake 3.21 or newer).

### 2.3 PlatformIO: `pio test -e native`

PlatformIO's test runner supports Unity (any platform, the default), GoogleTest (native and Espressif platforms; supports mocking) and doctest (native only), chosen with `test_framework`. Keep testable code in `lib/` so the native environment can build it without the Arduino core:

```ini
[env:native]
platform = native
test_framework = unity
build_flags = -std=gnu++17 -Wall -Wextra -fsanitize=address,undefined
build_unflags = -std=gnu++11
test_build_src = no

[env:board]
platform = espressif32
board = esp32-s3-devkitc-1
framework = arduino
test_framework = unity
```

`pio test -e native` runs every `test/test_*` folder on the host; `pio test -e board` builds, uploads and reads results over serial; `--junit-output-path` writes a report. Details and the example test: `arduino-and-platformio.md` section 5.

### 2.4 Zephyr: ztest and Twister on native_sim

- A ztest suite: `ZTEST_SUITE(name, predicate, setup, before, after, teardown)` and `ZTEST(suite, test_name)`; `prj.conf` holds `CONFIG_ZTEST=y`. `zassert_*` stops the test on failure, `zexpect_*` continues and fails at the end, `zassume_*` skips.
- Mocking: Zephyr integrates FFF (`#include <zephyr/fff.h>`, `DEFINE_FFF_GLOBALS;`, then `FAKE_VALUE_FUNC(...)` / `FAKE_VOID_FUNC(...)` per faked function, `RESET_FAKE()` between tests).
- Run on the host: `west twister -p native_sim -T tests/`. native_sim builds Zephyr and the test into a Linux executable; it replaced native_posix (details in `rtos-and-zephyr.md` section 5.11).
- The test metadata file: the current Zephyr documentation (main branch, October 2026) detects tests by `tests.yaml` and marks `testcase.yaml` and `sample.yaml` as deprecated; the 3.7 LTS uses `testcase.yaml` / `sample.yaml`. Use the name your release documents.

```c
#include <zephyr/ztest.h>
#include "ringbuf_app.h"

ZTEST_SUITE(ringbuf, NULL, NULL, NULL, NULL, NULL);

ZTEST(ringbuf, test_wraps_without_losing_bytes)
{
    struct rb r; rb_init(&r);
    for (int i = 0; i < 1000; i++) {
        zassert_true(rb_put(&r, (uint8_t)i), "put %d", i);
        zassert_equal(rb_get(&r), (uint8_t)i);
    }
}
```

### 2.5 ESP-IDF

- On the target: Unity is an IDF component. Test files live in a component's `test/` folder, each test is `TEST_CASE("name", "[module]")`, and a test app built with `idf.py build flash` prints a menu on the console: run by name, number, `[tag]` or `*`. `TEST_CASE_MULTIPLE_DEVICES` and `TEST_CASE_MULTIPLE_STAGES` cover tests across several boards or across resets (deep sleep, watchdog).
- On the host: `idf.py --preview set-target linux`, then `idf.py build` and `idf.py monitor`. FreeRTOS, NVS, heap, lwIP and others have a POSIX simulation or a CMock mock (the support table in the "Running Applications on Host" guide); the feature is marked experimental. Mocks need Ruby, and the app's top-level `CMakeLists.txt` must set `COMPONENTS` to `main`.
- In CI: ESP-IDF drives both through pytest-embedded (section 6.3); `pytest --target linux` selects host cases, `-m qemu` emulator cases.

### 2.6 Which framework

| Project | Host tests | Mocks |
| --- | --- | --- |
| Arduino sketch (Arduino IDE) | Mock headers and `g++` (`testing-and-release.md`) | Hand-written fakes in the test file |
| PlatformIO, any framework | `pio test -e native` with Unity or GoogleTest | Fakes in `test/`, gMock |
| Plain C with CMake or Make (STM32Cube, Pico SDK, nRF bare metal) | Ceedling, or Unity / GoogleTest under CMake | CMock, FFF |
| ESP-IDF | linux target and pytest-embedded | CMock via `idf_component_mock` |
| Zephyr / nRF Connect SDK | ztest on native_sim with Twister | FFF, emulated devices |
| C++ application layer | GoogleTest or doctest | gMock or interfaces |

## 3. Mocking the HAL

A HAL is the small set of functions your application calls instead of the SDK: `hal_gpio_write()`, `hal_i2c_read_reg()`, `hal_millis()`. Put each in a header owned by the project. There are four ways to swap the real implementation for a fake:

| Seam | How | Use when |
| --- | --- | --- |
| Link time | Link `hal_i2c_fake.c` instead of `hal_i2c_esp32.c` in the test build | C code; simplest; one fake per test binary |
| Header shadowing | `-Imock` first on the include path so `Wire.h` resolves to the stand-in | Arduino code that calls library classes directly (`testing-and-release.md` section 3) |
| Interface or ops table | `struct i2c_ops { int (*read)(...); }` or a C++ virtual interface passed to the module | Several implementations at run time; C++ with gMock |
| Generated mocks | CMock from the header, FFF macros, gMock | Interaction tests: "was the relay switched off before the save?" |

Rules:

- Fake behaviour, not registers. A fake I2C bus that stores bytes per address and can NACK on demand finds more bugs than a register-level emulation (common practice).
- Start fakes from the device's power-up state (expander pins as inputs, latches high), not from zeros.
- Make time an input: `hal_millis()` returns a test-controlled counter, so tests can jump 24.9 or 49.7 days.
- Give each fake a failure switch: NACK, timeout, short write, brown-out after N bytes.
- Assert on outcomes the hardware sees (the level actually driven, the bytes actually written), not only on calls made.

```c
// fakes/hal_i2c_fake.c: a bus with devices, NACKs and a write budget
#include "hal_i2c.h"
#include <string.h>
static uint8_t mem[128][256];          // per 7-bit address, a register file
static bool nack[128];
static int write_budget = -1;          // bytes until a simulated power cut; -1 = unlimited

void fake_i2c_nack(uint8_t addr, bool on) { nack[addr] = on; }
void fake_i2c_cut_after(int bytes)         { write_budget = bytes; }

int hal_i2c_write_reg(uint8_t addr, uint8_t reg, const uint8_t *buf, size_t n) {
    if (nack[addr]) return HAL_ERR_NACK;
    for (size_t i = 0; i < n; i++) {
        if (write_budget == 0) return HAL_OK;      // power gone: the rest never lands
        if (write_budget > 0) write_budget--;
        mem[addr][(uint8_t)(reg + i)] = buf[i];
    }
    return HAL_OK;
}

int hal_i2c_read_reg(uint8_t addr, uint8_t reg, uint8_t *buf, size_t n) {
    if (nack[addr]) return HAL_ERR_NACK;
    for (size_t i = 0; i < n; i++) buf[i] = mem[addr][(uint8_t)(reg + i)];
    return HAL_OK;
}
```

## 4. Property and fuzz tests on parsers

### 4.1 libFuzzer on the host

libFuzzer is the coverage-guided fuzzer built into Clang. Write one entry point per parser and build it with the sanitizers:

```c
// fuzz/fuzz_cmd.c
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include "cmd_parser.h"

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    struct cmd c;
    char line[128];
    size_t n = size < sizeof line - 1 ? size : sizeof line - 1;
    memcpy(line, data, n); line[n] = '\0';
    (void)cmd_parse(line, &c);          // must never crash, hang or read out of bounds
    return 0;
}
```

```sh
clang -g -O1 -fsanitize=fuzzer,address,undefined -Isrc fuzz/fuzz_cmd.c src/cmd_parser.c -o fuzz_cmd
mkdir -p fuzz/corpus_cmd && printf 'set relay_ms 500\n' > fuzz/corpus_cmd/seed1
./fuzz_cmd fuzz/corpus_cmd -max_len=128 -max_total_time=120 -dict=fuzz/cmd.dict
```

- The target must accept any input, must not call `exit()`, and should be deterministic. Reset global parser state at the start of each call.
- New interesting inputs go into the first corpus directory. Commit the corpus and every crash input (`crash-<sha1>`) as a regression test.
- In CI run each fuzzer for a fixed time (`-max_total_time=60` to `300`) on push to the main branch, and replay the corpus (`-runs=0` over the corpus folder) on every pull request.
- `-fsanitize=fuzzer-no-link` builds objects for a fuzz target linked later; use it when the parser lives in a library.
- Status: the LLVM page says libFuzzer's original authors moved to the Centipede engine and libFuzzer receives bug fixes only. It remains the simplest choice for C parsers; AFL++ is the common alternative (common practice).

What to fuzz first: the serial or shell command parser, any binary frame decoder (CAN payload unpacking, Modbus PDU, radio packets, BLE characteristic writes), JSON or key-value config loaders, OTA image headers and their length fields, the persistent record loader fed with random bytes (it must reject them, never trust them).

### 4.2 Property tests

A property test states a rule and lets the framework search for a counter-example: "encode then decode returns the input", "the CRC of a record with one flipped bit never matches", "the debouncer output changes at most once per window". In C, loop over seeded random inputs inside a Unity test and print the seed on failure. In Python, Hypothesis (`@given(st.binary(max_size=64))`) can drive a C parser compiled as a shared library through `ctypes`, and it shrinks a failing input to a minimal one (common practice).

## 5. On-target tests

Run the subset that depends on the real chip: drivers, DMA, interrupt timing, flash and NVS behaviour, alignment and endianness, stack use.

- Unity on target: `pio test -e board` builds a test image, uploads it and parses Unity output over serial. ESP-IDF test apps and Zephyr Twister (`--device-testing`) do the same for their ecosystems.
- Keep test images separate from production images, or put self-tests behind a console command that only reads and checks. Never ship a test hook that switches a load.
- Use the marker convention so any runner can parse results:

| Line | Meaning |
| --- | --- |
| `[READY] <fw> <version>` | Boot finished, console accepts commands |
| `[ERROR] <code> <text>` | Any failure detected by the firmware |
| `[PASS] <test>` / `[FAIL] <test> <reason>` | One self-test step |
| `[PASS] selftest` / `[FAIL] selftest <reason>` | Final verdict of the `selftest` command |

`scripts/serial_expect.py` waits for these markers from the command line (`dev-loop.md` section 5 defines them, including optional `key=value` pairs after the version in `[READY]`); `examples/hil/conftest.py` does the same inside pytest and reads the same `[serial]` port and baud settings from `boulder.toml`.

## 6. Hardware in the loop with pytest

### 6.1 Bench layout

| Part | Job | Typical choice |
| --- | --- | --- |
| Runner PC | Runs pytest; self-hosted CI runner | Small Linux PC or Raspberry Pi 5 dedicated to the bench |
| DUT | The product board, latest hardware revision, outputs to dummy loads | Two units: one under test, one spare |
| Console link | Serial over USB | Native USB CDC, USB-UART bridge, or the probe's virtual COM port |
| Programmer | Flash and debug | Board's own USB, or a probe (`flashing-and-debugging.md`) |
| Power control | Cut and restore DUT power | Hub with per-port power switching, relay, programmable supply |
| Stimulus | Drive inputs, emulate peers | Second MCU board as a "tester", USB-CAN adapter, USB-RS-485 adapter, signal generator |
| Measurement | Check outputs | Logic analyser, supply current via SCPI, ADC board |

Wire every DUT output to a dummy load or an indicator, never to real actuators. Fuse the DUT supply. Label every cable with the bench port it uses.

### 6.2 Plain pytest and pyserial

`examples/hil/` is a complete, runnable harness: `conftest.py` adds `--port`, `--baud`, `--flash-cmd`, `--power-cycle-cmd` and `--reset-line`, reads defaults from `boulder.toml` `[hil]`, flashes once per session, resets or power-cycles before each test, waits for `[READY]`, and hands the test a `dut` object with `write_line()`, `expect()` and `run_selftest()`. `test_smoke.py` checks the banner and version, runs `selftest`, checks that an unknown command yields `[ERROR]`, and power-cycles. With `--port=loop://` the same tests run against a fake device built on two pyserial `loop://` ports, so CI can test the harness without hardware.

```sh
cd tests/hil
python3 -m pytest -q --port=loop://
python3 -m pytest -q --port=/dev/serial/by-id/usb-Silicon_Labs_CP2102N_XX-if00-port0 --baud=115200 \
    --flash-cmd="pio run -d ../../firmware -e board -t upload --upload-port {port}" \
    --power-cycle-cmd="uhubctl -l 1-1 -p 2 -a cycle -d 2" --expect-version=1.2.1
```

Write the options as `--name=value`. They are defined in a `conftest.py`, and pytest takes a separated value (`--port /dev/ttyUSB0`) for a test path before it has loaded that file.

Design rules for HIL tests:

- One behaviour per test, named after it (`test_comes_back_after_power_cycle`).
- Reset to a known state at the start of each test, not at the end of the previous one.
- Every wait has a timeout sized from the requirement (boot within 3 s means a 5 s timeout, not 60 s).
- Keep the serial transcript of every test (`--hil-log-dir`) and upload it as a CI artifact.
- Close the port before flashing or power cycling and reopen it with retries; USB serial devices disappear during both.

### 6.3 pytest-embedded (Espressif)

pytest-embedded is Espressif's pytest plugin family, version 2.9.3 (31 August 2026, Python 3.10 or newer, per PyPI). Services are separate packages enabled with `--embedded-services`:

| Service | Package | Adds |
| --- | --- | --- |
| serial | `pytest-embedded-serial` | Serial DUT: `--port`, `--baud` (default 115200) |
| esp | `pytest-embedded-serial-esp` | Port and chip detection with esptool, flashing |
| idf | `pytest-embedded-idf` | Reads the ESP-IDF build (`--app-path`), flashes it, parses Unity output |
| arduino | `pytest-embedded-arduino` | Same for Arduino-ESP32 builds |
| jtag | `pytest-embedded-jtag` | OpenOCD and GDB |
| qemu | `pytest-embedded-qemu` | Runs the app in QEMU instead of hardware |
| wokwi | `pytest-embedded-wokwi` | Runs the app in the Wokwi simulator |
| nuttx | `pytest-embedded-nuttx` | NuttX targets |

```python
# pytest --embedded-services esp,idf --app-path build --port /dev/ttyACM0 --target esp32s3
def test_boot_and_selftest(dut):
    m = dut.expect(r"\[READY\] (\S+) (\S+)", timeout=15)
    dut.write("selftest")                  # the serial DUT appends "\n" to str data
    dut.expect_exact("[PASS] selftest", timeout=60, not_matching=r"\[ERROR\]|\[FAIL\]")
```

`dut.expect()` takes a regex, string or bytes and returns an `re.Match` (default timeout 30 s); `not_matching` fails immediately on a forbidden pattern; the serial DUT's `write()` appends a newline to `str` data (checked in the 2.9.3 source); `dut.expect_unity_test_output()` parses a Unity run and fails on any failed case (default 60 s). In ESP-IDF projects, `@idf_parametrize('target', [...], indirect=['target'])` selects chips and `dut.run_all_single_board_cases()` runs a Unity test app. Note that its `--baud` has a default; set it explicitly anyway.

Use pytest-embedded when the project is ESP-IDF or Arduino-ESP32 and you want automatic flashing and Unity parsing. Use plain pytest with pyserial for other MCUs or when the bench has its own power and measurement fixtures. The plugin also defines `--port`, `--baud` and a `dut` fixture, so switch it off (`-p no:pytest_embedded`) in a folder that uses the plain harness.

### 6.4 Zephyr on hardware

Twister flashes and runs ztest images and samples on boards: `west twister --device-testing --device-serial /dev/ttyACM0 --device-serial-baud 115200 -p <board> -T tests/`, or generate a map of several boards with `west twister --generate-hardware-map map.yml` and run `west twister --device-testing --hardware-map map.yml -T tests/`. A test with `harness: pytest` runs pytest scripts against the flashed board. Details: `rtos-and-zephyr.md` section 5.9.

## 7. Bench fixtures

### 7.1 Power control

| Method | Cuts | Strength | Watch out |
| --- | --- | --- | --- |
| uhubctl on a hub with per-port power switching | USB VBUS of one port | Cheap, no wiring, also re-enumerates the USB device | Only hubs that support per-port power switching; some hubs cut data but leave VBUS on; ports can be ganged (all switch together); on USB 3 hubs both the USB 2 and USB 3 halves must be switched (uhubctl does this unless `-e`); without udev rules it needs root |
| Relay or MOSFET switch on the DUT supply | The field supply | Cuts what the product really runs from | Flyback diode on the relay coil; choose normally-closed if the DUT should stay powered when the bench controller is off |
| Programmable supply over SCPI | The supply, with a set voltage and current limit | Also measures current, ramps voltage for brown-out tests | Remote sense wiring for accurate voltage at the DUT; check the OVP and OCP settings |

```sh
uhubctl                                   # list hubs that can switch, with their locations
uhubctl -l 1-1 -p 2 -a off                # port 2 of hub 1-1 off
uhubctl -l 1-1 -p 2 -a cycle -d 2         # off, wait 2 s, on
```

A board fed from USB and from a field supply at the same time does not reset when one source is cut. Cut the source that feeds the regulator, or both.

### 7.2 Programmable supply via SCPI

Most bench supplies with LAN or USB speak SCPI (Standard Commands for Programmable Instruments). Short forms are the upper-case letters of each keyword (`VOLTage` → `VOLT`), commands are case-insensitive, and a query ends in `?`. Raw SCPI over LAN usually uses TCP port 5025, which IANA registers as `scpi-raw`. Command trees differ per vendor and channel model (`INSTrument:NSELect 1` selects a channel on Rohde & Schwarz NGE100 supplies); check the supply's programming manual.

```python
# conftest.py fragment: a PSU fixture (pyvisa with the pyvisa-py backend)
import time, pytest

@pytest.fixture(scope="session")
def psu():
    pyvisa = pytest.importorskip("pyvisa")
    rm = pyvisa.ResourceManager("@py")
    inst = rm.open_resource("TCPIP::192.168.10.20::5025::SOCKET", read_termination="\n", write_termination="\n")
    inst.timeout = 3000
    print(inst.query("*IDN?"))
    inst.write("VOLT 12.0")            # [SOURce:]VOLTage[:LEVel][:IMMediate][:AMPLitude]
    inst.write("CURR 0.50")            # current limit
    inst.write("OUTP ON")
    yield inst
    inst.write("OUTP OFF")
    inst.close()

def test_idle_current_below_limit(psu, dut):
    time.sleep(2.0)                    # let the DUT settle after [READY]
    amps = float(psu.query("MEAS:CURR?"))
    assert amps < 0.060, "idle current %.1f mA" % (amps * 1000)
    assert psu.query("SYST:ERR?").startswith(("0", "+0")), "PSU reported an error"
```

Brown-out test pattern: ramp the supply down in steps (`VOLT 11.0`, `VOLT 10.0`, ...) with `MEAS:VOLT?` at each step while the DUT logs, then check that outputs went off at the trip threshold and that the saved counters survive the restart (`persistence-and-power-fail.md`).

### 7.3 Logic analyser capture with sigrok-cli

Capture a bus during a test and assert on the decoded result. With an fx2lafw-compatible analyser:

```sh
sigrok-cli -d fx2lafw --config samplerate=4m --time 2s \
    --triggers D1=f --wait-trigger \
    -P i2c:scl=D0:sda=D1 -A i2c=address-write:address-read:data-write
sigrok-cli -d fx2lafw --config samplerate=4m --time 2s -o capture.sr      # save for later
sigrok-cli -i capture.sr -P uart:rx=D2:baudrate=115200                   # decode a saved file
```

In pytest, start the capture in a `subprocess.Popen` before the stimulus, wait for it, and parse the annotation lines; save the `.sr` file as an artifact when the test fails. Choose the sample rate from `bus-tools.md` section 2.2. Saleae analysers have their own automation API for Logic 2 (`logic2-automation` Python package, version 1.0.11 per PyPI).

### 7.4 Stimulus

- CAN: a USB-CAN adapter on the bench, driven from the test with python-can or `scripts/can_tool.py` (`send --yes`, `monitor --jsonl`, `stats --max-load`). Its tests use python-can's in-process `virtual` interface; HIL fixtures can do the same for a dry run.
- RS-485 / Modbus: a USB-RS-485 adapter and pymodbus or minimalmodbus (`bus-tools.md` section 7).
- Digital and analog inputs: a second MCU board running a small "tester" firmware with its own serial command set (common practice), or a USB GPIO/relay board.

## 8. Flaky tests

| Cause | Symptom | Fix |
| --- | --- | --- |
| Port name changes after re-enumeration | "No such file /dev/ttyACM0" after a flash | `/dev/serial/by-id/...`; reopen with retries |
| Reading before the board boots, or missing the banner | Timeout waiting for `[READY]` | Reset from the test, then wait; on boards without a reset method keep the session's banner |
| Old bytes in the receive buffer | A `[PASS]` from the previous test satisfies this one | `reset_input_buffer()` before each command; wait for the specific verdict line |
| USB hub or cable problems | Random disconnects | Powered hub, short cables, ferrites; log `dmesg` on failure |
| Timeouts too tight on a loaded runner | Fails only in CI | Size from the requirement plus margin; do not run builds on the bench PC during HIL |
| Shared bench used by two jobs | Interleaved output | `concurrency` group per bench; a lock file for manual use |
| Real races in the firmware | Fails 1 run in 50 | Treat as a bug: run the test 200 times in a loop to reproduce |

Policy (common practice): allow one rerun for tests marked flaky (`pytest-rerunfailures`: `--reruns 1 --reruns-delay 2`, or `@pytest.mark.flaky(reruns=1)`; version 16.7 per PyPI), record every rerun in the report, open a ticket for each flaky test, and quarantine it after two occurrences in a week. Never rerun power-fail, interlock or output-off tests automatically: a pass on the second attempt hides a field failure. Use `pytest-timeout` (`--timeout=300`) only to stop hung sessions; its documentation calls timeouts a last resort, not an expected failure mode.

## 9. CI with GitHub Actions

### 9.1 Job layout

`examples/ci/firmware.yml` contains these jobs; delete the ones the project does not need:

| Job | Runner | Does |
| --- | --- | --- |
| `host-tests` | GitHub-hosted Ubuntu | `pio test -e native`, CMake/CTest host tests with sanitizers, the HIL harness against the fake device; uploads JUnit reports |
| `build-platformio` | GitHub-hosted | `pio run -e board`, version header, binaries with SHA-256 sums |
| `build-esp-idf` | GitHub-hosted, container `espressif/idf:v6.1` | `idf.py build`; collects app, bootloader, partition table, ELF, map, `flasher_args.json` |
| `build-zephyr` | GitHub-hosted, container `ghcr.io/zephyrproject-rtos/ci:v0.29.4` | West workspace, Twister on native_sim, board build (runs when the repository variable `BUILD_ZEPHYR` is `true`) |
| `build-arduino` | GitHub-hosted | `arduino/setup-arduino-cli`, `arduino-cli compile --profile release` |
| `hil` | Self-hosted `[self-hosted, linux, hil]` | Flash and run the bench tests; only on pushes to `main` or manual dispatch, behind a protected environment |
| `release` | GitHub-hosted | On `v*` tags: collects the build artifacts, writes `SHA256SUMS`, creates the GitHub release |

The file passes `actionlint` 1.7.12 with shellcheck (run on 10 October 2026; the custom `hil` runner label declared in `actionlint.yaml`).

### 9.2 Pinning

| Item | As of October 2026 | Pin |
| --- | --- | --- |
| `actions/checkout` | v7.0.1 | `@v7.0.1`, or the full commit SHA with the tag in a comment |
| `actions/setup-python` | v7.0.0 | as above |
| `actions/cache` | v6.1.0 (v5 and later need runner 2.327.1 or newer on self-hosted runners) | as above |
| `actions/upload-artifact` / `download-artifact` | v7.0.2 / v8.0.1 | as above |
| `arduino/setup-arduino-cli` | v2.0.0; arduino-cli 1.5.1 | `with: version: "1.5.1"` |
| ESP-IDF image | `espressif/idf` tags `vX.Y` (release), `release-vX.Y` (branch, moves), `latest` (master, moves); current release v6.1 | `espressif/idf:v6.1`, plus `@sha256:<digest>` for byte-identical rebuilds |
| Zephyr CI image | `ghcr.io/zephyrproject-rtos/ci:v0.29.4` | the tag matching your Zephyr version |
| PlatformIO Core | 6.2.0 | `pip install platformio==6.2.0`; platform versions in `platformio.ini` |

GitHub's security guide states that pinning an action to a full-length commit SHA is the only way to use an action as an immutable release. Give `GITHUB_TOKEN` the minimum permissions (`permissions: contents: read` at the top, `contents: write` only in the release job) and check out with `persist-credentials: false`.

### 9.3 PlatformIO

Cache `~/.cache/pip`, `~/.platformio/.cache`, `~/.platformio/packages` and `~/.platformio/platforms` with a key that includes the PlatformIO version and `hashFiles('firmware/platformio.ini')`. PlatformIO's own CI page shows the minimal form (`pio run` after `pip install --upgrade platformio`); pin the version instead of upgrading.

### 9.4 ESP-IDF in the `espressif/idf` container

- The image's entrypoint sets `PATH` and the Python environment for `docker run`, but GitHub Actions runs steps with `docker exec`, so source the environment in each step: `. "$IDF_PATH/export.sh"`.
- The checkout belongs to the runner user while the container runs as root. `git describe` (which sets the app version when `PROJECT_VER` and `version.txt` are absent) then fails with "dubious ownership"; add `git config --global --add safe.directory "$GITHUB_WORKSPACE"` (with `docker run`, the image's `IDF_GIT_SAFE_DIR` variable does the same).
- Set the target with the `IDF_TARGET` environment variable or a committed `sdkconfig`; a mismatch between them stops the build, which is what you want.

### 9.5 Zephyr

- Container `ghcr.io/zephyrproject-rtos/ci:<tag>` includes the Zephyr SDK and CI tools. Check out the application (with its `west.yml`) into a subfolder, `west init -l <app>`, `west update --narrow -o=--depth=1`, then `west twister ...` and `west build ...`. Add `git config --global --add safe.directory '*'` because the checkout and the west clones have different owners in the container (Zephyr's own workflows add the workspace as a safe directory for the same reason).
- Alternative without a container: Zephyr's example-application workflow uses `zephyrproject-rtos/action-zephyr-setup` (inputs `app-path`, `toolchains`, `sdk-version`, `manifest-file-name`) on Ubuntu, macOS and Windows runners and runs `west twister -T app -v --inline-logs --integration`.
- Cache `zephyr/`, `modules/` and `bootloader/` keyed on `west.yml`; ccache cuts rebuilds further (common practice).

### 9.6 arduino-cli

Put the core, its index URL and every library with exact versions in a `sketch.yaml` profile; `arduino-cli compile --profile release --export-binaries sketch/` installs what the profile names and writes the binaries to `sketch/build/`. Cache `~/.arduino15` and `~/Arduino/libraries` keyed on `sketch.yaml`.

### 9.7 Caching

| Ecosystem | Cache | Key on |
| --- | --- | --- |
| PlatformIO | `~/.platformio/{.cache,packages,platforms}`, `~/.cache/pip` | PlatformIO version, `platformio.ini` |
| ESP-IDF | Nothing large (the image holds the tools); optionally ccache | IDF image tag |
| Zephyr | west projects, ccache | `west.yml` |
| Arduino | `~/.arduino15`, `~/Arduino/libraries` | `sketch.yaml` |
| Python tools | `~/.cache/pip` | requirements file |

Never cache build output between a pull request and a release build.

### 9.8 Artifacts

Upload, per build: the flashable images, the ELF, the map file, the flasher arguments (ESP-IDF `flasher_args.json`), test reports (JUnit XML, `twister.json`), and HIL transcripts. Name files with the version (`board-v1.2.1-3-gabc1234.bin`), write `SHA256SUMS`, set `retention-days`, and use `if-no-files-found: error` for the files a release needs.

### 9.9 Release builds with version stamping

| Toolchain | Where the version comes from | How CI sets it |
| --- | --- | --- |
| PlatformIO | Your `FW_VERSION` macro | Generate `include/fw_version.h` from `git describe --tags --always --dirty`, or a `build_flags = !python scripts/fw_version.py` script that prints `'-DFW_VERSION="..."'` (PlatformIO dynamic build flags) |
| ESP-IDF | `PROJECT_VER`: `CONFIG_APP_PROJECT_VER_FROM_CONFIG`, else `PROJECT_VER` in CMake, else `version.txt`, else `git describe`, else "1"; read at run time with `esp_app_get_description()->version` | Check out with `fetch-depth: 0` so tags exist |
| Zephyr | `VERSION` file in the app (`VERSION_MAJOR`, `VERSION_MINOR`, `PATCHLEVEL`, `VERSION_TWEAK`, optional `EXTRAVERSION`); `APP_BUILD_VERSION` defaults to `git describe`; MCUboot images carry the version automatically | Bump `VERSION` in the release commit |
| Arduino | Your macro | Generate `fw_version.h` in the sketch folder |

Trigger releases on tags only (`on: push: tags: ["v*"]`), build from a clean checkout, and check in the release job that the tag matches the version the firmware reports (the HIL test's `--expect-version`). A `-dirty` suffix in a release build means the tree was modified during the build: fail the job.

### 9.10 Self-hosted runner for HIL

GitHub's security guide says self-hosted runners "should almost never be used for public repositories", because anyone can open a pull request against them and compromise the environment, and that self-hosted runners "can be persistently compromised by untrusted code in a workflow". A bench runner also has physical reach: it can reflash boards, switch relays and read whatever the USB devices expose. Rules:

1. Private repository only. If the project is public, mirror it into a private repository that holds the HIL workflow.
2. Trigger HIL jobs on `push` to protected branches, on tags and on `workflow_dispatch`; never on `pull_request` from forks and never with `pull_request_target` checking out PR code.
3. Put the job behind an environment (`environment: hil-bench`) with required reviewers.
4. Run the runner service as an unprivileged user in the `dialout` (or `plugdev`) group with udev rules for the probe, the serial adapters and uhubctl; no sudo.
5. Use an ephemeral runner (registered with `--ephemeral`, one job per registration) or reset the work folder at the start of each job; store no secrets on the machine.
6. One job at a time per bench (`concurrency: group: hil-bench, cancel-in-progress: false`), a job timeout, and a cleanup step that powers the DUT into a safe state even after a failure.
7. Keep the runner on its own network segment; it needs outbound HTTPS to GitHub only (common practice).

## 10. Corrections to common advice

- "Retry flaky HIL tests until they pass." A test that passes on the second attempt is evidence of a timing or state bug. Allow one recorded rerun at most, and none for safety behaviour.
- "Open `/dev/ttyUSB0` in the test." The number depends on enumeration order; use `/dev/serial/by-id/...`, and reopen after any flash or power cycle.
- "Default the baud rate to 115200 in the fixture." A wrong baud rate gives garbage that looks like a firmware crash. Require it (pytest-embedded defaults `--baud` to 115200; pass it explicitly).
- "Self-hosted runners are fine for public repositories if you review PRs." GitHub's guidance is that they should almost never be used for public repositories; review does not stop a workflow from running on a fork's PR when approvals are misconfigured.
- "`actions/checkout@v4` and `actions/cache@v4`." Current majors are checkout v7, setup-python v7, cache v6, upload-artifact v7 and download-artifact v8 (October 2026). Newer majors move to newer Node.js runtimes (cache v5 moved to Node.js 24 and needs runner 2.327.1 or later); update them together with the rest of the pins.
- "Tag `espressif/idf:latest` in CI." `latest` follows ESP-IDF master and `release-vX.Y` moves with the branch; pin a release tag such as `v6.1`.
- "Zephyr tests live in `testcase.yaml`." True for 3.7 LTS; the current documentation detects `tests.yaml` and marks `testcase.yaml` and `sample.yaml` deprecated.
- "native_posix for Zephyr host tests." native_posix was deprecated in favour of native_sim (the 4.1 documentation announced its removal in 4.2) and is not in the current board list.
- "Run the fuzzer once and you are done." Keep the corpus, replay it on every change and fuzz for a fixed time on the main branch; parsers change.

## Sources

- ThrowTheSwitch Ceedling, CeedlingPacket: https://github.com/ThrowTheSwitch/Ceedling/blob/master/docs/CeedlingPacket.md and releases https://github.com/ThrowTheSwitch/Ceedling/releases (install, `ceedling new`, `test:all`, `mock_` includes, latest release v1.1.6)
- CMock summary: https://github.com/ThrowTheSwitch/CMock/blob/master/docs/CMock_Summary.md (generated mock function names)
- PlatformIO unit testing frameworks: https://docs.platformio.org/en/latest/advanced/unit-testing/frameworks/index.html (Unity, GoogleTest, doctest support matrix)
- PlatformIO GitHub Actions integration: https://docs.platformio.org/en/latest/integration/ci/github-actions.html (workflow and cache paths)
- PlatformIO build_flags: https://docs.platformio.org/en/latest/projectconf/sections/env/options/build/build_flags.html (dynamic build flags, stringified defines)
- PlatformIO on PyPI: https://pypi.org/project/platformio/ (6.2.0, 5 September 2026)
- Zephyr ztest: https://docs.zephyrproject.org/latest/develop/test/ztest.html (ZTEST_SUITE, assertion families, FFF, `tests.yaml` example)
- Zephyr Twister: https://docs.zephyrproject.org/latest/develop/twister/index.html and 3.7: https://docs.zephyrproject.org/3.7.0/develop/test/twister.html (test file names, device testing, hardware map, harnesses)
- Zephyr native_sim: https://docs.zephyrproject.org/latest/boards/native/native_sim/doc/index.html; native_posix 4.1 page: https://docs.zephyrproject.org/4.1.0/boards/native/native_posix/doc/index.html (deprecation and planned removal)
- ESP-IDF unit testing: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/unit-tests.html (TEST_CASE, menu, multi-device and multi-stage tests, CMock)
- ESP-IDF running applications on host: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/host-apps.html (linux target, simulation vs mocks, experimental status)
- ESP-IDF tests with pytest: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/contribute/esp-idf-tests-with-pytest.html (targets, markers, multi-DUT, linux and QEMU cases)
- ESP-IDF IDF Docker image: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-docker-image.html and tags https://hub.docker.com/r/espressif/idf/tags (tag meaning, IDF_GIT_SAFE_DIR, v6.1)
- ESP-IDF releases: https://github.com/espressif/esp-idf/releases (v6.1 latest, 27 August 2026)
- ESP-IDF app version: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/misc_system_api.html (PROJECT_VER order, esp_app_get_description)
- Zephyr application version: https://docs.zephyrproject.org/latest/build/version/index.html (VERSION file, APP_BUILD_VERSION)
- LLVM libFuzzer: https://llvm.org/docs/LibFuzzer.html (entry point, flags, options, maintenance status)
- pytest-embedded on PyPI: https://pypi.org/project/pytest-embedded/ and plugin pages (version 2.9.3, Python requirement, nuttx, jtag, serial-esp packages); documentation https://docs.espressif.com/projects/pytest-embedded/en/latest/ and https://docs.espressif.com/projects/pytest-embedded/en/latest/usages/expecting.html (services, expect API and timeouts); CLI options checked with `pytest --help` after installing 2.9.3
- pyserial URL handlers: https://pyserial.readthedocs.io/en/latest/url_handlers.html (`loop://`, `rfc2217://`, `socket://`, `spy://`)
- uhubctl: https://github.com/mvp/uhubctl (per-port power switching, ganged ports, USB 3 hubs, udev)
- IVI Foundation SCPI-99: https://www.ivifoundation.org/downloads/SCPI/scpi-99.pdf (short forms, case rules, required commands)
- Rohde & Schwarz NGE100B user manual: https://scdn.rohde-schwarz.com/ur/pws/dl_downloads/pdm/cl_manuals/user_manual/5601_1343_01/NGE100B_User_Manual_en_10.pdf (VOLTage, CURRent, OUTPut, INSTrument:NSELect command headers)
- IANA service names, port 5025: https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=5025 (scpi-raw)
- sigrok-cli: https://sigrok.org/wiki/Sigrok-cli (capture, triggers, decoders, file input)
- logic2-automation on PyPI: https://pypi.org/project/logic2-automation/ (Saleae automation API, version)
- pytest-rerunfailures: https://pypi.org/project/pytest-rerunfailures/ (options, version 16.7, incompatibilities)
- pytest-timeout: https://pypi.org/project/pytest-timeout/ (usage, last-resort guidance)
- GitHub Actions secure use reference: https://docs.github.com/en/actions/reference/security/secure-use (self-hosted runners and public repositories, persistence, pull_request_target, SHA pinning, token permissions)
- Action release pages: https://github.com/actions/checkout/releases, https://github.com/actions/setup-python/releases, https://github.com/marketplace/actions/cache, https://github.com/actions/upload-artifact/releases, https://github.com/marketplace/actions/download-a-build-artifact, https://github.com/arduino/setup-arduino-cli/releases, https://github.com/arduino/arduino-cli/releases (versions as of October 2026)
- actionlint releases: https://github.com/rhysd/actionlint/releases (1.7.12, used to lint the workflow)
- Zephyr docker images: https://github.com/zephyrproject-rtos/docker-image, https://github.com/zephyrproject-rtos/docker-image/pkgs/container/ci, Dockerfile.ci (image contents, v0.29.4 tag)
- Zephyr twister workflow: https://github.com/zephyrproject-rtos/zephyr/blob/main/.github/workflows/twister.yaml (container use, safe.directory)
- Zephyr example-application workflow: https://github.com/zephyrproject-rtos/example-application/blob/main/.github/workflows/build.yml and https://github.com/zephyrproject-rtos/action-zephyr-setup (action-based setup)
