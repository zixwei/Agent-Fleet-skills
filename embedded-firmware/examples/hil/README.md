# HIL smoke tests over a serial console

A minimal hardware-in-the-loop (HIL) harness: plain pytest plus pyserial. It flashes the board (optional), resets or power-cycles it, waits for the boot banner, runs the firmware's built-in self-test and fails on any `[ERROR]` line. With `--port=loop://` the same tests run against a fake device thread, so the harness itself can be checked on any PC or CI runner without hardware.

Background, rig design and CI: `embedded-firmware/references/testing-hil-ci.md`. The marker convention (section 5) and the edit-flash-monitor loop: `embedded-firmware/references/dev-loop.md`; the same markers from the command line: `embedded-firmware/scripts/serial_expect.py`.

## Files

| File | Contents |
| --- | --- |
| `conftest.py` | Options, `boulder.toml` lookup, flash step, reset and power-cycle hooks, the `dut` and `power_cycle` fixtures, the `Dut` helper (`expect`, `write_line`, `run_selftest`) |
| `test_smoke.py` | Boot banner, self-test, error reporting, recovery after a power cycle, a harness self-check |
| `fake_device.py` | Firmware model behind two pyserial `loop://` ports, used when `--port=loop://` |

## The firmware contract

The firmware prints these lines on its console (UART or USB CDC), one per line, at the start of the line:

| Line | When |
| --- | --- |
| `[READY] <fw> <version>` | Once, when boot has finished and the console accepts commands (`[READY] din-io 1.2.1`) |
| `[ERROR] <code> <text>` | Any failure the firmware detects (`[ERROR] E_I2C_NACK expander 0x20`), and any unknown command |
| `[PASS] <test>` / `[FAIL] <test> <reason>` | One line per self-test step |
| `[PASS] selftest` / `[FAIL] selftest <reason>` | The overall verdict; it ends the self-test |

Other output (ROM boot messages, logs) is ignored. A sketch of the firmware side (Arduino style; the same in ESP-IDF or Zephyr with their console APIs):

```cpp
// Boot: print the banner last, after every peripheral answered.
Serial.printf("[READY] %s %s\n", FW_NAME, FW_VERSION);

// Console command "selftest": each step is a function returning an error text or nullptr.
static void runSelftest() {
  struct Step { const char *name; const char *(*fn)(); } steps[] = {
    {"supply_mv", checkSupply}, {"i2c_scan", checkI2c}, {"fram_crc", checkFram}, {"outputs_off", checkOutputsOff},
  };
  int failed = 0;
  for (auto &s : steps) {
    const char *err = s.fn();
    if (err) { failed++; Serial.printf("[FAIL] %s %s\n", s.name, err); }
    else     { Serial.printf("[PASS] %s\n", s.name); }
  }
  if (failed) Serial.printf("[FAIL] selftest %d failed\n", failed); else Serial.println("[PASS] selftest");
}
```

Keep the self-test safe to run on a unit in the field: it reads and checks, it never switches a load. Steps that drive outputs belong in a separate service command run only on the bench.

## Run without hardware

```sh
cd examples/hil
python3 -m pip install pytest pyserial
python3 -m pytest -q --port=loop://                         # 5 passed
python3 -m pytest -q --port=loop:// --fake-fail=fram_crc    # self-test failures are reported
python3 -m pytest -q --port=loop:// --fake-boot-error=E_I2C_NACK
```

Without `--port` every test is skipped, so the folder can sit inside a larger test suite.

## Run on a board

Write every option as `--name=value`. The options are defined in `conftest.py`, and pytest reads a separated value (`--port /dev/ttyUSB0`) as a test path before it has loaded that file.

```sh
# Board already flashed, ESP32 dev board with the usual RTS/DTR auto-reset circuit
python3 -m pytest -q --port=/dev/serial/by-id/usb-Silicon_Labs_CP2102N_XX-if00-port0 \
    --baud=115200 --reset-line=rts

# Flash first, power-cycle through a hub with per-port power, check the version
python3 -m pytest -q --port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_XX-if00 --baud=115200 \
    --flash-cmd="pio run -e board -t upload --upload-port {port}" \
    --power-cycle-cmd="uhubctl -l 1-1 -p 2 -a cycle -d 2" \
    --expect-version=1.2.1 --hil-log-dir=hil-logs
```

| Option | Meaning |
| --- | --- |
| `--port` | Serial device or pyserial URL (`rfc2217://host:4000`, `socket://host:23`); `loop://` selects the fake device. Use `/dev/serial/by-id/...` on Linux: `ttyUSB0` / `ttyACM0` numbers change when boards re-enumerate |
| `--baud` | Required for a real port. Never guessed; a missing value stops the session with `MISSING_PARAMETER` |
| `--flash-cmd` | Run once before the first test, with the port closed; `{port}` is replaced. Any flasher works: `pio run -t upload`, `idf.py -p {port} flash`, `arduino-cli upload -p {port} ...`, `west flash` |
| `--power-cycle-cmd` | Cuts and restores power; `{port}` is replaced. The port is closed during the command and reopened (with retries for 10 s) afterwards |
| `--reset-line=rts` | Pulses RTS with DTR released: the classic ESP32 auto-reset (EN low, GPIO0 high) |
| `--reset-line=dtr` | Asserts DTR after releasing it: the Arduino 100 nF auto-reset |
| `--boot-timeout` | Seconds to wait for `[READY]` (default 15) |
| `--expect-version` | Fail unless the banner reports this version (pass `git describe` output in CI) |
| `--hil-log-dir` | Write one transcript per test (`>>` sent, `<<` received). Transcripts are also printed, so pytest shows them for failed tests |

With no reset method the first test waits for a banner (press reset), later tests reuse it, and the power-cycle test is skipped.

If pytest-embedded is installed in the same Python environment, its plugin also defines `--port`, `--baud` (default 115200) and a `dut` fixture. `conftest.py` then reuses its `--port`, ignores its default baud rate (pass `--baud=` yourself) and its own `dut` fixture wins inside this folder. Add `-p no:pytest_embedded` to switch the plugin off completely.

Settings that do not change between runs can live in `boulder.toml` in the project (or any parent folder). Precedence: command-line option, then the `[hil]` section, then (for the port and baud rate only) the `[serial]` section that `scripts/serial_expect.py` also reads, then `BOULDER_HIL_<NAME>` variables, then `BOULDER_PORT` / `BOULDER_BAUD`:

```toml
[serial]                     # shared with serial_expect.py
port = "/dev/serial/by-id/usb-Silicon_Labs_CP2102N_XX-if00-port0"
baud = 115200

[hil]
reset_line = "rts"
boot_timeout = 20
flash_cmd = "pio run -e board -t upload --upload-port {port}"
```

## Power-cycle methods

| Method | Command | Notes |
| --- | --- | --- |
| USB hub with per-port power switching | `uhubctl -l 1-1 -p 2 -a cycle -d 2` | Only hubs that really switch VBUS per port; on USB 3 hubs uhubctl switches the USB 2 and USB 3 halves together. List hubs with `uhubctl` |
| Relay on the DUT supply | a script that drives a USB relay board or a GPIO of a test controller | Use a normally-closed contact if the DUT should stay powered when the rig controller is off; add a flyback diode on the coil |
| Programmable bench supply | a short script that sends SCPI `OUTP OFF`, waits, then `OUTP ON` (example in `testing-hil-ci.md` section 7.2) | The same connection measures supply current |

A board powered from USB and from the field supply at the same time does not reset when only one source is cut. Cut the source that actually feeds the regulator, or both.

## Extend it

- Add a test per feature that can be checked from the console: `dut.write_line("cfg get relay_ms")`, then `dut.expect(r"^relay_ms=(\d+)$")`.
- Measure with bench instruments from the same test: a PSU fixture for current, a logic analyser capture with `sigrok-cli`, CAN traffic with `scripts/can_tool.py` or python-can (`testing-hil-ci.md` section 7).
- For ESP-IDF projects, pytest-embedded (Espressif) does the flashing, the port detection and the Unity result parsing; the tests look the same (`dut.expect(...)`, `dut.write(...)`).
- Run the folder on a self-hosted CI runner wired to the bench, never on pull requests from forks (`testing-hil-ci.md` section 9.10, workflow in `examples/ci/firmware.yml`).

## Status

Run on 10 October 2026 with Python 3.11, pytest 9.1 and pyserial 3.5: 5 passed against the fake device; the failure modes (failing step, boot error, wrong version, missing `--baud`) were checked by hand; the real-port path was exercised against a pseudo-terminal running a small firmware emulator (4 passed, power-cycle test skipped without a reset method). Not yet run against a physical board.
