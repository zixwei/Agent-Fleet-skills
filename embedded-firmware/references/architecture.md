# Firmware architecture

How to structure production ESP32 firmware: modules, `config.h`, shared state, boot order, tasks, state machines, timing, error handling and versioning. Snippets and numbers come from a field controller built this way, called the reference design below: an ESP32-S3 on Arduino core 3.x with pulse inputs for payments, relay outputs through I2C expanders, a HUB75 LED panel, FRAM storage and a supply watch. Names are generic; its source is not part of the plugin.

## 1. Module structure

Split the firmware by concern, one `.h`/`.cpp` pair per module. Keep the sketch folder flat: Arduino IDE compiles every `.cpp` in the sketch root (and in `src/`), and ignores other subfolders such as `tests/` and `tools/`.

Give each module the same shape:

- `bool xBegin()`: initialise the hardware, return false if the part does not answer. Never block forever.
- `xStep(uint32_t now)` or `xTick()`: one unit of periodic work, called by a task. Pass `now` in so tests can control time.
- `void xTask(void*)`: an endless loop around the step, with watchdog feeding and a delay. Only modules that own a task have one.
- Small query functions (`xOk()`, `powerGood()`) for other modules.

Write the header as the module's contract, with a comment on each line saying what it does and any threading rule:

```cpp
// Supply watch: samples the input every 1 ms. On a drop it cuts the output enable
// at once and wakes the control task to save state.
#pragma once
#include "shared.h"

void powerSetNotify(TaskHandle_t t);          // task to wake on a change
bool powerGood();
float powerVolts();                           // smoothed, for display only
bool powerStep(uint32_t now, uint32_t mv);    // one sample; true when the state changed
void powerTask(void* arg);                    // runs forever, 1 ms period
```

Keep all module state in `static` file-scope variables. Mark variables written by one task or an ISR and read by another `volatile`, and keep them to 32 bits or less so a read is atomic; anything larger goes through a lock or a snapshot.

Guard hardware-only includes with `__has_include` so the same files compile on a PC for tests:

```cpp
#if __has_include(<esp_task_wdt.h>)
#include <esp_task_wdt.h>
#define HAVE_WDT 1
#endif
```

## 2. The config.h pattern

`config.h` is the only place a pin number, bus address, threshold or layout address appears. Write it from the schematic netlist and keep it identical to the hardware. Each line names the net and the parts involved, and says what the default level means.

```cpp
#pragma once
#include <Arduino.h>

#define FW_VERSION "1.2.1"

// ---------- GPIO (U3 = ESP32-S3-WROOM-1U-N8R2; GPIO19/20 = USB, IO0 = BOOT key) ----------
#define PIN_SUPPLY_SENSE 1    // ADC1_CH0, 100k/22k divider from +12V
#define PIN_OUT_EN       3    // Q9 P-FET gate: LOW = output drivers powered. R71 pull-up keeps them off at boot
#define PIN_PULSE1       4    // payment pulse input, optocoupler, active low
#define PIN_SDA          8
#define PIN_SCL          9

// ---------- I2C ----------
#define I2C_FREQ       400000
#define ADDR_EXP_OUT   0x20   // U32 TCA9555: outputs
#define ADDR_EXP_IN    0x21   // U33 TCA9555: inputs
#define ADDR_FRAM      0x50   // U35 FM24V02A

// ---------- product constants ----------
#define SUPPLY_DIVIDER   (122.0f / 22.0f)   // (R3 + R4) / R4
#define SUPPLY_FAIL_V    10.0f              // below this: outputs off, save state
#define SUPPLY_OK_V      11.0f              // above this for SUPPLY_OK_MS: power good again
#define SUPPLY_OK_MS     200
#define I2C_FAIL_LIMIT   3                  // failed transfers in a row -> fault state
#define RELAY_DEAD_MS    60                 // all outputs off between two interlocked outputs
```

Rules:

- Put the board revision and the module variant in the header comment, and list pins that must stay free (for example GPIO35 to 37 on modules with octal PSRAM).
- Derive constants from component values in a visible formula (`(R3 + R4) / R4`), so a BOM change is a one-line edit.
- Put the storage layout (addresses and slot sizes) in `config.h` too, with a comment on where each region ends.
- Use an `enum` for bit positions of inputs and outputs, in board order, and say whether a bit is already inverted ("1 = pressed").
- When the user sends a new board revision, diff its netlist against `config.h` line by line before touching any other file.

## 3. Shared types and state ownership

Put types used by more than one module in `shared.h`: the state enum, the settings and counter records, the status snapshot, lock functions and formatting helpers.

Assign one writer to every piece of data:

| Data | Writer | Readers | Protection |
| --- | --- | --- | --- |
| Status snapshot | control task | display, web | spinlock copy |
| Network status | web task | display, control | spinlock copy |
| Settings | web task, on-device menu | all | recursive mutex |
| Counters | control task only | web (read) | single writer |
| I2C bus | everyone | everyone | recursive mutex |

Publish state as a snapshot struct that the owner fills once per step and readers copy whole:

```cpp
static portMUX_TYPE sStatusMux = portMUX_INITIALIZER_UNLOCKED;
static Status sStatus;

void statusPut(const Status& in) {
  portENTER_CRITICAL(&sStatusMux);
  sStatus = in;
  portEXIT_CRITICAL(&sStatusMux);
}

void statusGet(Status& out) {
  portENTER_CRITICAL(&sStatusMux);
  out = sStatus;
  portEXIT_CRITICAL(&sStatusMux);
}
```

Keep spinlock sections to a struct copy: no I/O, no logging, no allocation inside. Use a recursive mutex (`xSemaphoreCreateRecursiveMutex`) for the I2C bus and for settings, because a save function that takes the bus lock may be called from code that already holds it.

Send commands to the owner as request flags instead of writing its data from another task:

```cpp
static volatile bool sReqCounterReset = false;
void ctrlRequestCounterReset() { sReqCounterReset = true; }      // called by the web task

// inside ctrlStep(), owned by the control task
if (sReqCounterReset) {
  sReqCounterReset = false;
  countersResetCollection(gCnt, (uint32_t)time(nullptr));
  countersSave();
  logEvent(EV_COUNTERS_RESET, 0);
}
```

When a request must be accepted or refused synchronously (an OTA start), let the owner expose a check function that reads the snapshot and sets the flag only if allowed (`webui-and-ota.md`, section 7, has the guard).

The display task copies the settings it needs (texts, colours) into local buffers under the settings lock every few hundred milliseconds, then renders without holding the lock.

## 4. Boot order

Write `setup()` as a numbered sequence where each step only depends on earlier ones. The reference design's order, generalised:

```cpp
void setup() {
  outEnableBegin();               // 1. master output enable OFF before anything else
  Serial.begin(115200);
  setenv("TZ", TZ_LOCAL, 1); tzset();
  sharedBegin();                  // 2. locks exist before any task or bus use

  i2cBusRecover();                // 3. free a slave left holding SDA, then Wire.begin()
  bool ioOk = ioBegin();          // 4. output latch all-off, then pins become outputs
  bool memOk = storageBegin();    // 5. settings, counters, live state (newest valid copy)
  LiveState live;
  storageLoadAll(live);
  bool rtcOk = rtcBegin();        // 6. RTC -> system time if the RTC says it is valid
  if (rtcOk && rtcTimeValid()) { time_t t; if (rtcRead(t)) { timeval tv = {t, 0}; settimeofday(&tv, nullptr); } }

  analogReadResolution(12);
  analogSetPinAttenuation(PIN_SUPPLY_SENSE, ADC_11db);
  buzzerBegin();
  pulsesBegin();
  ctrlBegin(live);                // 7. restore: something owed -> HOLD state, never RUNNING
  bool dispOk = displayBegin();
  webBegin();                     // 8. hotspot stays off
  logEvent(EV_BOOT, 0);
  if (ioOk) outEnable(true);      // 9. outputs are latched off, so powering the drivers is safe now

  Serial.printf("FW %s io:%s mem:%s rtc:%s disp:%s\n", FW_VERSION,
                ioOk ? "ok" : "FAIL", memOk ? "ok" : "FAIL", rtcOk ? "ok" : "FAIL", dispOk ? "ok" : "FAIL");
  watchdogBegin();
  buzzerPlay(memOk && ioOk ? BEEP_START : BEEP_ERROR);
  xTaskCreatePinnedToCore(powerTask, "power", 3072, nullptr, 6, nullptr, 0);
  xTaskCreatePinnedToCore(ctrlTask, "ctrl", 6144, nullptr, 5, nullptr, 0);
  xTaskCreatePinnedToCore(displayTask, "display", 6144, nullptr, 4, nullptr, 1);
  xTaskCreatePinnedToCore(webTask, "web", 8192, nullptr, 1, nullptr, 0);
}
```

Print one boot banner with the firmware version and the result of every `begin()`, plus anything the installer needs (the hotspot name and password). Play a distinct error sound when a required part failed, so a technician without a laptop notices.

## 5. Tasks versus loop

Use FreeRTOS tasks once the product has more than one timing domain. The reference design runs four:

| Task | Why separate |
| --- | --- |
| power, 1 ms, highest priority | Must react within milliseconds whatever else is busy; touches only an ADC and one GPIO |
| control, 10 ms | Deterministic input sampling and state machine; owns outputs, counters and saves |
| display, 40 ms, other core | Rendering cost must not delay inputs |
| web, lowest priority | `handleClient()` and an OTA upload can block for seconds |

Pin time-critical tasks with `xTaskCreatePinnedToCore`. In the Arduino core the WiFi stack runs on core 0 and `setup()`/`loop()` on core 1 by default; keep heavy rendering away from the core that runs the control task. The Arduino core builds FreeRTOS with a 1 kHz tick, so `vTaskDelay(1)` is 1 ms; write `pdMS_TO_TICKS(ms)` elsewhere so the code survives a different tick rate.

Let a fast task wake a slower one through a task notification instead of a shared flag polled late:

```cpp
void ctrlTask(void*) {
  powerSetNotify(xTaskGetCurrentTaskHandle());
#ifdef HAVE_WDT
  esp_task_wdt_add(NULL);
#endif
  for (;;) {
    ctrlStep(millis());
    buzzerTick();
#ifdef HAVE_WDT
    esp_task_wdt_reset();
#endif
    ulTaskNotifyTake(pdTRUE, pdMS_TO_TICKS(10));   // 10 ms, or at once when the supply drops
  }
}
```

The power task calls `xTaskNotifyGive(handle)` when the supply state changes, so the save starts within one scheduling slot instead of up to 10 ms later.

Configure the task watchdog once, after the slow parts of `setup()`. The Arduino core 3.x already starts the watchdog, so reconfigure it and fall back to init:

```cpp
static void watchdogBegin() {
  esp_task_wdt_config_t cfg = {};
  cfg.timeout_ms = 8000;
  cfg.idle_core_mask = 0;          // do not watch the idle tasks
  cfg.trigger_panic = true;        // reset on timeout
  if (esp_task_wdt_reconfigure(&cfg) != ESP_OK) esp_task_wdt_init(&cfg);
}
```

Keep `loop()` for a bench helper: print a status line every two seconds and `vTaskDelay(pdMS_TO_TICKS(50))`. Size stacks generously at first (3 to 8 KB) and check high-water marks with `uxTaskGetStackHighWaterMark()` during bring-up.

## 6. State machines

Model the product as one explicit state machine owned by the control task. Use an `enum class` and a single `enter()` function that records the entry time and does entry actions:

```cpp
enum class State : uint8_t { IDLE = 0, READY, RUNNING, PAUSED, SERVICE, DONE, MENU, POWERFAIL, FAULT, UPDATING };

static State sState = State::IDLE;
static uint32_t sStateSince = 0;

static void enter(State s, uint32_t now) {
  if (s == State::RUNNING && sState != State::RUNNING) sSecTick = now;   // first charge 1 s after start
  sState = s;
  sStateSince = now;
}

// Paused without a timer: after a power cut, a reset, a fault or a service key.
// Nothing switches on until a person presses a button.
static void enterHold(uint32_t now) {
  enter(State::PAUSED, now);
  sPauseKind = PK_HOLD;
}
```

Write the step as fixed phases in a fixed order, numbered in comments. The reference design's order:

1. Read and debounce inputs; compute `pressed` and `released` edges.
2. Collect payment pulses (in every state, so nothing paid is ever lost).
3. Handle the supply state (enter or leave POWERFAIL).
4. Handle requests from other tasks (counter reset, OTA start or end).
5. In FAULT, retry recovery.
6. If running is allowed, handle the service key and run the `switch (sState)`.
7. Once per second: billing, countdowns, counters.
8. Compute and write outputs (with dead time), payment inhibit, I/O health.
9. Periodic saves of time-only changes.
10. Publish the snapshot.

Separate "which state may drive outputs" from the switch: compute the wanted output mask from the state at the end of the step (`want = (state == RUNNING || state == SERVICE) && powerGood() ? 1 << mode : 0`). Then a forgotten `break` cannot leave a relay on in the wrong state.

Persist the state machine at every transition that changes what a customer is owed, and map volatile states to safe restore states when saving:

```cpp
static void saveLive() {
  State st = sState;
  switch (st) {
    case State::IDLE: case State::READY: break;
    case State::DONE: case State::MENU:  st = sCredit ? State::READY : State::IDLE; break;
    default:                             st = sCredit ? State::PAUSED : State::IDLE; break;  // RUNNING, FAULT, ...
  }
  liveSave(sCredit, sMode, st, sPauseLeft);
}
```

On restore, enter the hold state if anything is owed, otherwise idle. Never restore into a state that drives an output.

Write the state table (states, events, transitions, outputs per state) in the README or a comment block before coding, and confirm it with the user.

## 7. Timing

Use `uint32_t` milliseconds from `millis()` and compare elapsed time, never absolute values:

```cpp
if (sDeadActive && now - sDeadStart >= RELAY_DEAD_MS) sDeadActive = false;   // wrap-safe
```

- `millis()` wraps every 49.7 days. `now - start` in unsigned arithmetic is correct across the wrap as long as the interval is shorter than 49.7 days.
- A signed deadline test `(int32_t)(now - deadline) < 0` breaks for intervals longer than 24.9 days and for deadlines that are never re-armed. Use it only for short deadlines checked every few milliseconds (the reference design's buzzer does).
- `micros()` as `uint32_t` wraps every 71.6 minutes; the same subtraction rule applies.
- Never write `if (millis() > timeout)`.

Run a once-per-second tick that keeps cadence but does not catch up after a stall:

```cpp
if (now - sSecTick >= 1000) {
  sSecTick += 1000;
  if (now - sSecTick >= 3000) sSecTick = now;   // after a long stall, resynchronise instead of billing 3+ s at once
  onSecond();
}
```

Implement interlocks (break-before-make) as a dead time between two outputs:

```cpp
static void updateOutputs(uint32_t now) {
  uint8_t want = computeWanted();
  if (sDeadActive && now - sDeadStart >= RELAY_DEAD_MS) sDeadActive = false;
  if (want != sOutNow) {
    if (sOutNow && want) { sOutNow = 0; sDeadActive = true; sDeadStart = now; }   // all off first
    else if (!sDeadActive) sOutNow = want;
  }
}
```

Time key holds from the press timestamp (`now - sPressAt[key] >= HOLD_MS`) rather than counting steps. Put every duration in `config.h` with its unit in the name (`_MS`, `_SEC`).

Test every timer with the clock set just below the wrap (`0xFFFFFFF0`) and after a jump of `0x80000000` ms; the reference design's host tests do both.

## 8. Error handling

Decide for every peripheral what happens when it fails, and write it down:

| Failure | Example behaviour |
| --- | --- |
| Output expander does not answer at boot | Master enable stays off, error beep, boot continues |
| Expander transfers fail 3 times in a row | FAULT: outputs cut by GPIO, payments refused, recovery every 1 s |
| FRAM missing | Run on defaults, warn on serial that nothing will be kept |
| RTC lost time (battery flag) | Show `--:--`, accept time from NTP or the web page |
| Display `begin()` fails | Display task idles; control continues |
| Supply below threshold | POWERFAIL: outputs off, save, wait for supply with hysteresis |

Rules:

- Degrade, do not halt. A missing display must not stop a machine from refusing payments safely.
- Use timeouts on every hardware wait. `portMAX_DELAY` is acceptable only on a mutex that every holder releases within bounded time.
- Retry a failed write once immediately, then mark the device bad and let the health counter decide.
- Recover into the hold state, take the current input levels as the new baseline (no false presses), and log the recovery.
- Rewrite configuration registers of external chips periodically (every 5 s for the expanders in the reference design), because a supply glitch can reset a chip to its power-on defaults without the MCU noticing.
- Keep an event log in persistent storage (a ring of fixed-size entries with a timestamp, event code and value). Log boot, faults, fault clears, power fails, settings changes, counter resets, OTA. It is the first thing to read in a field fault.
- Count resets and power failures in the counters record and show them on the status page.

## 9. Arithmetic for money and quantities

Keep money and metered quantities in integers of the smallest unit. When a per-second rate does not divide evenly, use a finer internal unit and carry the remainder:

```cpp
// price in minor units per minute -> milli-units per second = price * 1000 / 60 = price * 50 / 3
static bool burnOneSecond() {
  sBurnAcc += (uint32_t)gSet.pricePerMin[sMode] * 50UL;
  uint32_t burn = sBurnAcc / 3UL;
  sBurnAcc %= 3UL;                       // remainder carried: no drift over a long session
  if (sCreditMilli <= burn) { sCreditMilli = 0; return false; }
  sCreditMilli -= burn;
  return true;
}
```

Store lifetime totals that can exceed 32 bits as two `uint32_t` fields (`lo`, `hi`) in the record and combine them in a helper. Format for display with integer division (`units / 100`, `units % 100`), never with floats.

## 10. Version and changelog conventions

- Define `FW_VERSION` in `config.h` as `MAJOR.MINOR.PATCH`. Bump MAJOR for a new board or incompatible storage, MINOR for features, PATCH for fixes. Prefix variants that share code (`L1.2.0` for a Lite build).
- Version each stored record separately (`SETTINGS_VERSION`, `COUNTERS_VERSION`). A firmware release that does not change a record leaves its version alone.
- Print the version in the boot banner, the status JSON and the web page footer, so a field report always says which build it was.
- Keep the changelog in the README, newest first, one section per version with its date. Write each entry as the change an operator or installer notices, and the reason when it is a fix ("Relays can no longer stay off after 24.9 days without a mode change (timer overflow fixed)").
- List board-revision changes that touch firmware (moved pins, new connectors, changed part polarity) under the version that supports them, and note compatibility of stored data ("settings saved by 1.1 load unchanged").
- Name the files exactly as the user will see them (the sketch folder and `.ino` must have the same name for Arduino IDE).
