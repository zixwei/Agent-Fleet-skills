# RTOS and Zephyr

Use this file to decide whether a firmware needs an RTOS, to write or review FreeRTOS code on ESP32 or STM32, to start a Zephyr project (board names, sysbuild and MCUboot, native_sim, zbus, the State Machine Framework, Twister), and to avoid common concurrency bugs. Elsewhere: module layout, task table and watchdog setup of a production ESP32 firmware in `embedded-firmware/references/architecture.md`; vendor SDK setup in `embedded-firmware/references/vendor-sdks.md`; Rust executors (embassy, RTIC) in `embedded-firmware/references/rust-tinygo-and-others.md`; probes, RTT and fault decoding in `embedded-firmware/references/flashing-and-debugging.md`; ztest suites, HIL benches and CI in `embedded-firmware/references/testing-hil-ci.md`.

## Quick rules

- Stay with a superloop plus interrupts when there is one timing domain and nothing blocks for more than a few milliseconds. Move to an RTOS when a slow job (network, display, flash erase) must not delay a fast one.
- On ESP32 you already run FreeRTOS (ESP-IDF and the Arduino core). Use its tasks.
- One job per task, one owner per piece of shared state. Pass data with queues or task notifications, not global flags.
- Shorter period means higher priority (rate-monotonic, common practice).
- Vanilla FreeRTOS stack sizes are in words; ESP-IDF stack sizes are in bytes.
- Start stacks generous, measure with `uxTaskGetStackHighWaterMark()` under worst-case load, trim to measured use plus 25 to 50 % (common practice).
- Enable `configCHECK_FOR_STACK_OVERFLOW = 2` and `configASSERT()` during development.
- In an ISR call only `...FromISR()` functions and end with `portYIELD_FROM_ISR()`.
- On Cortex-M, an ISR that calls FreeRTOS must have a priority numerically at or above `configMAX_SYSCALL_INTERRUPT_PRIORITY`. Breaking this causes most "random" FreeRTOS crashes on STM32.
- Mutex for shared resources, task notification or semaphore for signalling, event group when several tasks wait on one event. Never take a mutex in an ISR.
- Use `vTaskDelayUntil()` for periodic work; `vTaskDelay()` drifts.
- Allocate tasks, queues and buffers at boot; use heap_4 (heap_5 for several RAM regions) or static allocation.
- Every blocking call gets a timeout, handled as an error path.
- Feed the hardware watchdog only when every critical task has checked in.
- On ESP32 dual core, critical sections need a spinlock (`portMUX_TYPE`); disabling interrupts on one core does not exclude the other.
- With FreeRTOS on STM32, move the HAL timebase from SysTick to a spare basic timer (TIM6 or TIM7).
- Pick Zephyr when the product needs BLE, Thread/Matter, a networking stack, MCUboot DFU, or must run on several vendors' chips. For nRF52/nRF53/nRF54 new designs it is the vendor path (nRF Connect SDK).
- Zephyr 3.7 and later name boards as Hardware Model v2 targets (`nrf5340dk/nrf5340/cpuapp`); host tests run on `native_sim`, which replaced `native_posix`; multi-image builds (MCUboot plus application) use sysbuild.
- Do not start new projects on Mbed OS: Arm ended it in July 2026.

## 1. Superloop or RTOS

| Criterion | Superloop + ISRs | RTOS |
| --- | --- | --- |
| Timing domains | One (everything runs every N ms) | Several, with different deadlines |
| Longest blocking call | Under a few ms, or rewritten as a state machine | Seconds (TLS handshake, OTA write, flash erase) |
| Stacks | One | One per task; RAM cost 1 to 8 KB each |
| Typical MCUs | AVR, small Cortex-M0 with 4 to 32 KB RAM | 64 KB RAM and up; any ESP32 |
| Debugging | Simple, deterministic | Needs RTOS-aware debugger, trace, discipline |
| Third-party stacks (Wi-Fi, BLE, USB, lwIP) | Hard; most expect an OS | Usually built on one |

A superloop is fine for a coin acceptor, thermostat or sensor logger: sample inputs, step state machines, update outputs, sleep. Move to an RTOS when you start splitting a library call into pieces to keep the loop responsive, or when a network stack is involved.

## 2. FreeRTOS concepts

### 2.1 Tasks and priorities

- A task is a function with its own stack that never returns (`for (;;)`); end one with `vTaskDelete(NULL)`.
- The scheduler runs the highest-priority Ready task; equal priorities time-slice each tick (`configUSE_TIME_SLICING`).
- Priority 0 is idle. Keep application priorities in a small band (1 to 5) and document them in one table.
- A task that never blocks starves all lower priorities, including idle (which frees deleted tasks' memory and, on ESP-IDF, is watched by the Task Watchdog).

Worked priority assignment (common practice, rate-monotonic):

| Task | Period or trigger | Priority |
| --- | --- | --- |
| Supply monitor | 1 ms | 5 |
| Control state machine | 10 ms | 4 |
| Comms parser | UART RX event | 3 |
| Display render | 40 ms | 2 |
| Web server, logging | as available | 1 |

### 2.2 Stacks and stack sizing

`uxTaskGetStackHighWaterMark()` returns the minimum free stack seen since the task started, in words on vanilla FreeRTOS (on a 32-bit MCU a value of 1 means 4 bytes). ESP-IDF counts stack in bytes for both creation and the high-water mark.

Big stack consumers: `printf` with floats (a generic `printf()` can need many times the normal stack and may call `malloc()`), local arrays, TLS and JSON libraries, recursion.

Worked example (computed): a display task created with 4096 bytes on ESP32 reports a high-water mark of 2900 bytes after an hour of worst-case screens. Used = 4096 - 2900 = 1196 bytes. With 50 % margin, 1196 x 1.5 = 1794 bytes; round up to 2048. Recheck after each feature change.

Overflow detection (`configCHECK_FOR_STACK_OVERFLOW`):

| Value | Check | Cost |
| --- | --- | --- |
| 1 | Stack pointer in range after each context save | Fast; misses overflows between switches |
| 2 | Method 1 plus a check that the last 20 bytes of the stack still hold the fill pattern | Slightly slower; catches most overflows |

The hook `vApplicationStackOverflowHook()` runs in interrupt context and cannot recover; log the task name and reset.

### 2.3 Queues

- A queue copies items by value. Queue small structs; for large data queue a pointer to a buffer from a fixed pool.
- Size for the worst burst. Check the return of `xQueueSend()`; a full queue means the consumer is too slow or too low in priority.
- `xQueueOverwrite()` on a length-1 queue gives a "latest value" mailbox.
- One queue of tagged events is usually simpler than a queue set.

### 2.4 Semaphores and task notifications

- Binary semaphore: signal "something happened" (ISR to task). Counting semaphore: count events or free resources.
- Task notifications act as a lightweight binary or counting semaphore, event bits or a 32-bit mailbox, stored in the task itself. High Integrity Systems quotes unblocking up to 45 % faster than a binary semaphore, and they need no separate object.
- Limits of notifications: one receiving task only; cannot send from a task to an ISR; hold one value at a time; a sender cannot block waiting for the receiver to clear a pending notification. Newer kernels give each task an array of notifications sized by `configTASK_NOTIFICATION_ARRAY_ENTRIES`.

```c
// ISR side
void IRAM_ATTR uart_rx_isr(void *arg) {           // IRAM_ATTR only on ESP32
    BaseType_t woken = pdFALSE;
    vTaskNotifyGiveFromISR(rx_task_handle, &woken);
    portYIELD_FROM_ISR(woken);
}
// Task side
for (;;) {
    if (ulTaskNotifyTake(pdTRUE, pdMS_TO_TICKS(100)) == 0) {
        rx_timeout_handler();                       // no byte in 100 ms
        continue;
    }
    drain_rx_fifo();
}
```

### 2.5 Mutexes and priority inheritance

- While a low-priority task holds a mutex and a high-priority task waits, the holder inherits the waiter's priority. This lessens priority inversion but does not fix it.
- Binary semaphores have no inheritance; do not protect resources with them. Mutexes must not be used from ISRs.
- Taking a standard mutex twice from the same task deadlocks; use a recursive mutex (`xSemaphoreCreateRecursiveMutex`) only when the call structure needs it.
- Keep the locked region short: no `vTaskDelay`, no network calls, no flash writes while holding a mutex.
- A gatekeeper task (sole owner of a resource such as a UART or display, fed by a queue) avoids mutexes, inversion and deadlock, and ISRs can use it too.

### 2.6 Event groups

- An event group holds 24 usable bits with a 32-bit tick type (8 bits with a 16-bit tick type, 56 with 64-bit).
- Use them for "wait until Wi-Fi up AND time synced AND config loaded" or for broadcasting one event to several tasks.
- `xEventGroupSetBitsFromISR()` does not set bits inside the ISR; it posts a request to the timer service (daemon) task, so `configUSE_TIMERS` must be enabled and the daemon task priority matters.

### 2.7 Software timers

- Callbacks run in the timer service task (`configTIMER_TASK_PRIORITY`, `configTIMER_TASK_STACK_DEPTH`) and must not block; a slow callback delays every other timer.
- Use them for timeouts and housekeeping; use a task with `vTaskDelayUntil()` for control loops.
- On ESP-IDF, `esp_timer` gives microsecond-resolution callbacks; its task runs at priority 22 on core 0.

### 2.8 Interrupts and ISR-safe APIs

- Only `FromISR` functions are safe in an ISR. Pass `pxHigherPriorityTaskWoken` and call `portYIELD_FROM_ISR()` at the end so the woken task runs as soon as the ISR exits.
- Defer work: the ISR clears the source, captures data, notifies a task, and returns.
- Cortex-M priority numbering is inverted (lower number = higher priority). ISRs above `configMAX_SYSCALL_INTERRUPT_PRIORITY` (numerically lower) are never masked by the kernel and must not call FreeRTOS at all.
- On STM32 with CubeMX, NVIC priority group 4 (all bits preemption) is the usual FreeRTOS setting; the generated default `configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY` is 5, so set every FreeRTOS-calling interrupt to 5 or higher (common practice).
- `taskENTER_CRITICAL()` masks interrupts up to the syscall priority; keep it to a few lines and never call it from an ISR (use `taskENTER_CRITICAL_FROM_ISR()`).
- `vTaskSuspendAll()` stops task switching but leaves interrupts on; do not call FreeRTOS API functions while the scheduler is suspended.

### 2.9 Tickless idle and low power

- `configUSE_TICKLESS_IDLE = 1` uses the port's built-in tickless mode (Cortex-M SysTick ports); `2` means you supply `portSUPPRESS_TICKS_AND_SLEEP()` with a low-power timer (LPTIM or RTC on STM32) for deeper sleep modes.
- Tickless only helps if all tasks block with long timeouts. A task that polls every 10 ms prevents sleep.
- On ESP-IDF enable tickless idle in menuconfig and power management (`esp_pm_configure()` with light sleep enabled); Wi-Fi and BLE keep their own wake schedule.

### 2.10 Heap schemes

| Scheme | Free | Coalesces | Regions | Use it for |
| --- | --- | --- | --- | --- |
| heap_1 | No | n/a | One | Create-only systems; deterministic |
| heap_2 | Yes | No (fragments) | One | Legacy; use heap_4 instead |
| heap_3 | Wraps the C library `malloc`/`free` with the scheduler suspended | Depends on libc | libc heap | When the toolchain heap must be shared |
| heap_4 | Yes | Yes | One | Default choice |
| heap_5 | Yes | Yes | Several, non-contiguous (`vPortDefineHeapRegions()` before any allocation, regions in ascending address order) | Internal SRAM plus external SRAM/SDRAM |

- `configSUPPORT_STATIC_ALLOCATION = 1` lets you create tasks and queues from static buffers (`xTaskCreateStatic`, `xQueueCreateStatic`), so allocation failures become link errors instead of runtime faults.
- Enable `configUSE_MALLOC_FAILED_HOOK` and log `xPortGetMinimumEverFreeHeapSize()` in the status output.
- ESP-IDF uses its own heap allocator (capability-based `heap_caps_malloc()` with internal, DMA and PSRAM regions), not heap_1 to heap_5.

### 2.11 Watchdog per task

Pattern (common practice): each critical task sets its bit in an event group every cycle; a high-priority supervisor wakes every T/2 and feeds the hardware watchdog only when all bits are set, then clears them. A stuck or blocked task then causes a reset even while other tasks run.

On ESP-IDF the Task Watchdog Timer does this: `esp_task_wdt_add(NULL)` subscribes the calling task, `esp_task_wdt_reset()` checks in, `esp_task_wdt_add_user()` watches a code path. By default it watches each CPU's idle task and only prints a backtrace on timeout; set `CONFIG_ESP_TASK_WDT_PANIC` to reset. The interrupt watchdog catches ISRs and critical sections that run too long. Arduino-ESP32 setup code is in `embedded-firmware/references/architecture.md` section 5.

## 3. FreeRTOS on ESP32 (ESP-IDF)

- IDF FreeRTOS is FreeRTOS 10.5.1 with SMP changes; each core schedules independently (core 0 PRO_CPU, core 1 APP_CPU).
- `xTaskCreatePinnedToCore(fn, name, stack_bytes, arg, prio, &handle, core)` takes core 0, 1 or `tskNO_AFFINITY`; stack depth is in bytes.
- Critical sections take a spinlock: `static portMUX_TYPE mux = portMUX_INITIALIZER_UNLOCKED; taskENTER_CRITICAL(&mux); ... taskEXIT_CRITICAL(&mux);` (`_ISR` variants in interrupts). Disabling interrupts or `vTaskSuspendAll()` is not mutual exclusion on SMP.
- Core 0 alone keeps the tick count. A task that uses the FPU is pinned to its current core; FPU in ISRs needs `CONFIG_FREERTOS_FPU_IN_ISR`. Do not delete a task running on the other core.
- A fresh ESP-IDF project ticks at 100 Hz; the Arduino core requires 1000 Hz. Write delays as `pdMS_TO_TICKS(ms)`.
- `app_main()` runs in the main task at priority 1 on core 0 by default.
- System tasks (ESP-IDF speed guide): Wi-Fi 23 on core 0, BT controller 23, esp_timer 22, NimBLE host 21, event loop 20, lwIP `tiT` 18 unpinned. Keep time-critical application tasks on core 1 below 18 unless you know the interaction.
- ISRs that must run while flash is written (OTA, NVS) need `IRAM_ATTR` code and DRAM data.
- Single-core chips (ESP32-C3, C6, S2, H2) have only core 0.

## 4. FreeRTOS on STM32 (CMSIS-RTOS v2)

- STM32CubeMX adds FreeRTOS through the CMSIS-RTOS v2 wrapper (CMSIS-FreeRTOS). Keil RTX5 implements CMSIS-RTOS2 natively; FreeRTOS, Zephyr, embOS and ThreadX have wrappers.
- Core calls: `osKernelInitialize()`, `osThreadNew()`, `osMessageQueueNew()`, `osMutexNew()`, `osSemaphoreNew()`, `osEventFlagsNew()`, `osTimerNew()`, `osDelay()`, `osDelayUntil()`, `osKernelStart()`.
- From an ISR only ISR-capable functions with timeout 0 work; others return an error code. Native FreeRTOS calls also work alongside the wrapper; pick one style per project.
- CubeMX warns: "When RTOS is used, it is strongly recommended to use a HAL timebase source other than the SysTick." Choose TIM6 or TIM7 under SYS, Timebase Source. FreeRTOS keeps SysTick for its tick.
- CubeMX "thread stack size" in the FreeRTOS configuration tab is in words for native tasks; `osThreadAttr_t.stack_size` is in bytes. Check which field you edit.
- Newer ST packages ship Eclipse ThreadX (formerly Azure RTOS) as their RTOS middleware: the STM32CubeU5 and STM32CubeH5 package READMEs list ThreadX with FileX and USBX and no FreeRTOS. ST's X-CUBE-FREERTOS expansion package (Active) adds FreeRTOS with CMSIS-RTOS v2 for STM32C0, H5, U5 and WBA. For other families check the STM32Cube package of the part.
- Newlib is not thread safe by default; enable `configUSE_NEWLIB_REENTRANT` (CubeMX option) if tasks call `printf`, `malloc` or `strtok` (common practice).

## 5. Zephyr

### 5.1 Status and when it is worth it

Zephyr is a Linux Foundation RTOS with a vendor-neutral driver model, devicetree, Kconfig and integrated stacks. Major releases come on a six-month cadence, aiming for April and October; an LTS release comes every 2.5 to 3 years. As of 10 October 2026 (Zephyr releases page):

| Release | Released | End of life | Status |
| --- | --- | --- | --- |
| 4.4.0 | 14 April 2026 | 12 April 2027 | Latest stable |
| 4.3.0 | 14 November 2025 | 15 October 2026 | Stable, ending |
| 3.7.0 (LTS3) | 26 July 2024 | 27 July 2029 | Long-term support |
| 4.5 | Targeted for October 2026 | | Release notes still a working draft |

Base products on the LTS or a vendor SDK pin (nRF Connect SDK), not `main`. Projects on 3.7 that move to 4.x meet three breaking areas covered below: board names (section 5.10), native_posix removal (5.11) and the SMF run-function change (5.13). The current getting-started guide asks for CMake 3.28.0, Python 3.12 and dtc 1.4.6 or newer.

Use Zephyr when the product needs BLE, Thread, Matter, IPv6, LwM2M, USB classes or a file system integrated and tested together; when you need MCUboot with signed images and DFU; or when firmware must run on several vendors' chips. Nordic recommends nRF Connect SDK (Zephyr-based) for new projects and keeps the nRF5 SDK in maintenance mode.

Avoid it for a small single-vendor controller whose team knows ESP-IDF or STM32Cube; devicetree, Kconfig, CMake and west cost weeks to learn. On ESP32 Wi-Fi products, ESP-IDF remains the more complete choice (common practice). List supported boards with `west boards`.

### 5.2 West workspace

```sh
python3 -m venv ~/zephyrproject/.venv
source ~/zephyrproject/.venv/bin/activate
pip install west
west init -m https://github.com/zephyrproject-rtos/zephyr ~/zephyrproject
cd ~/zephyrproject
west update
west packages pip --install
west zephyr-export
cd zephyr && west sdk install
west build -p always -b <board> samples/basic/blinky
west flash
```

`<board>` is a Hardware Model v2 board target such as `nrf52840dk/nrf52840` or `nrf5340dk/nrf5340/cpuapp` (section 5.10).

For a product, keep the application in its own repository with a `west.yml` that pins Zephyr and modules to exact revisions (common practice; Zephyr's example-application repository uses this layout). Layout:

```
app/
  west.yml                         # manifest: zephyr and modules at fixed revisions
  CMakeLists.txt
  VERSION                          # VERSION_MAJOR/MINOR, PATCHLEVEL, VERSION_TWEAK
  prj.conf                         # Kconfig fragments: CONFIG_GPIO=y, CONFIG_LOG=y
  boards/nrf52840dk_nrf52840.overlay   # devicetree changes; "/" in the board target becomes "_"
  sysbuild.conf                    # SB_CONFIG_BOOTLOADER_MCUBOOT=y
  sysbuild/mcuboot.conf            # Kconfig for the MCUboot image only
  src/main.c
  tests/                           # ztest suites, each with tests.yaml (testcase.yaml on 3.7)
```

### 5.3 Devicetree and overlays

- The board's `.dts` describes the hardware; your overlay changes it. Without `DTC_OVERLAY_FILE`, the build uses `socs/<SOC>_<BOARD_QUALIFIERS>.overlay` and `boards/<BOARD>.overlay` (plus `boards/<BOARD>_<revision>.overlay` on boards with revisions) when they exist; only if none of these exists does it fall back to `<BOARD>.overlay` in the application folder, then to `app.overlay`. `<BOARD>` is the board target with `/` replaced by `_` (`boards/nrf5340dk_nrf5340_cpuapp.overlay`; the rule the board porting guide gives for board files, used the same way in application `boards/` folders). `DTC_OVERLAY_FILE` replaces the automatic choice; `EXTRA_DTC_OVERLAY_FILE` adds on top with higher precedence. Kconfig fragments follow the same pattern (`boards/<BOARD>.conf`, `socs/<SOC>_<BOARD_QUALIFIERS>.conf`).
- Typical overlay:

```dts
&i2c0 {
    status = "okay";
    clock-frequency = <I2C_BITRATE_FAST>;
    bme280@76 {
        compatible = "bosch,bme280";
        reg = <0x76>;
    };
};
/ {
    aliases { status-led = &led0; };
};
```

- In C, get devices at build time and check them at run time:

```c
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(status_led), gpios);
const struct device *bme = DEVICE_DT_GET_ONE(bosch_bme280);
if (!gpio_is_ready_dt(&led) || !device_is_ready(bme)) { return -ENODEV; }
```

- Read `build/zephyr/zephyr.dts` (the merged tree) when a node does not behave as expected. Most "device not ready" errors are a node left `status = "disabled"` or a missing Kconfig driver option.

### 5.4 Kconfig

- `prj.conf` holds `CONFIG_xxx=y` lines; board defaults come from the board's `_defconfig`. Inspect and try options with `west build -t menuconfig` (or `guiconfig`), then copy the result into `prj.conf`; menuconfig changes are lost on a pristine build.
- Kconfig decides what is compiled; devicetree decides which instances exist and how they are wired. A driver needs both. Final values are in `build/zephyr/.config`.

### 5.5 Driver model and sensors

- Every driver exposes a `struct device` with a subsystem API (GPIO, I2C, SPI, UART, ADC, PWM, sensor, display). Application code calls the subsystem functions (`i2c_write_read_dt()`, `adc_read_dt()`), never the driver internals, so swapping a board needs only an overlay change.
- Sensor API: the fetch-and-get API (`sensor_sample_fetch()`, `sensor_channel_get()` into `struct sensor_value`) is stable. The read-and-decode API (asynchronous, RTIO-based, stateless decoders producing fixed-point SI values) is the direction; the docs state fetch-and-get will be deprecated in its favour. Use fetch-and-get on the LTS; use read-and-decode for new drivers on current releases.
- Triggers (data ready, FIFO watermark) need the interrupt GPIO in devicetree and the driver's trigger Kconfig option.

### 5.6 Logging and shell

- `LOG_MODULE_REGISTER(app, CONFIG_APP_LOG_LEVEL);` once per module, then `LOG_INF()`, `LOG_WRN()`, `LOG_ERR()`, `LOG_HEXDUMP_DBG()`.
- `CONFIG_LOG_MODE_DEFERRED` (default style) stores messages and formats them in a low-priority thread; use it in production. `CONFIG_LOG_MODE_IMMEDIATE` formats in the caller, useful just before a crash but heavy on stacks.
- Backends: UART (`CONFIG_LOG_BACKEND_UART`), RTT (`CONFIG_LOG_BACKEND_RTT`), and others.
- `CONFIG_SHELL=y` gives a console with kernel, device, GPIO and I2C commands (each behind its own option). Register product commands with `SHELL_CMD_REGISTER()`; disable the shell in release builds. Thread stack usage in the shell needs `CONFIG_THREAD_MONITOR`, `CONFIG_THREAD_STACK_INFO` and `CONFIG_INIT_STACKS`.

### 5.7 Sysbuild, MCUboot and DFU

Sysbuild is Zephyr's build layer for multi-image projects: it configures and builds several images (the application, MCUboot, images for other cores or boards) in one `west build`, and gives each a namespace.

| Task | How |
| --- | --- |
| Build with sysbuild once | `west build -b <board> --sysbuild app` |
| Make it the default / skip it once | `west config build.sysbuild True` / `west build --no-sysbuild ...` |
| Sysbuild Kconfig | `SB_CONFIG_<name>`: in `sysbuild.conf` next to the app (read by default; another file with `-DSB_CONF_FILE=...`) or `-DSB_CONFIG_<name>=...` after `--` |
| Kconfig for one image | `-D<image>_CONFIG_<name>=...` (`-Dmcuboot_CONFIG_DEBUG_OPTIMIZATIONS=y`); plain `-DCONFIG_<name>` goes to the main application |
| Files for one image | `sysbuild/<image>.conf` and `sysbuild/<image>.overlay` in the app; a `sysbuild/<image>/` folder replaces that image's whole default configuration |
| Variants | `FILE_SUFFIX` picks `mcuboot_<suffix>.conf` and similar, falling back to the unsuffixed file |
| Extra images | `ExternalZephyrProject_Add(APPLICATION name SOURCE_DIR path [BOARD b] [BUILD_ONLY TRUE])` in `sysbuild.cmake`, conditional on a `Kconfig.sysbuild` symbol; order with `sysbuild_add_dependencies()` |
| Flash and debug | `west flash` flashes every image in sequence (runner arguments apply to each); `west flash --domain mcuboot` or `west debug --domain mcuboot` for one image; sysbuild writes `domains.yaml` that maps domains to their runners |
| Image targets | Prefixed with the image name: `west build -t mcuboot_menuconfig`; the main app's targets have no prefix |

MCUboot with sysbuild:

```sh
west build -b nrf52840dk/nrf52840 --sysbuild app -d build-signed -- -DSB_CONFIG_BOOTLOADER_MCUBOOT=y
west flash -d build-signed            # flashes MCUboot and the signed application
```

```ini
# app/sysbuild.conf
SB_CONFIG_BOOTLOADER_MCUBOOT=y
SB_CONFIG_BOOT_SIGNATURE_KEY_FILE="${APP_DIR}/keys/product-signing-key.pem"
```

- `SB_CONFIG_BOOT_SIGNATURE_KEY_FILE` selects the signing key for both MCUboot (verification) and the application (signing). The default points at one of MCUboot's bundled development keys (such as `root-ec-p256.pem`), which are public: replace it before production. Anchor the path with `${APP_DIR}`, because each image resolves a relative path against a different folder. A comma-separated list is accepted; the first key signs the application.
- `west flash` uses the signed binaries when signing is enabled. `CONFIG_MCUBOOT_GENERATE_CONFIRMED_IMAGE` produces an image already marked confirmed (for factory programming).
- Zephyr 4.4 added `SB_CONFIG_MERGED_HEX_FILES` (merged hex output), an experimental `ExternalZephyrVariantProject_Add()` sysbuild function, and automatic generation of slot-1 images in sysbuild projects that use MCUboot (see the 4.4 release notes for the conditions).
- MCUboot verifies the image signature and swaps the primary and secondary slots on update. Keep the private key off the build server's shared storage.
- DFU transport: MCUmgr (SMP protocol) over UART, USB CDC or BLE. Test-boot the new image, then confirm it from the application after self-test; an unconfirmed image reverts on the next reset.
- Flash partitions are defined in devicetree (`fixed-partitions`) or by the partition manager in nRF Connect SDK. Reserve both slots at the same size.

### 5.8 Bluetooth and networking

- Zephyr has its own BLE host; the controller is Zephyr's open-source link layer or a vendor controller (Nordic's SoftDevice Controller in nRF Connect SDK).
- The IP stack offers BSD sockets, IPv4/IPv6, DHCP, DNS, MQTT, CoAP, LwM2M and TLS via mbedTLS; OpenThread and Matter come through vendor SDKs.
- Wi-Fi drivers are either offloaded (socket or network offload) or native L2 drivers, and Zephyr's Wi-Fi documentation states that support for a usage mode (station, AP, both, scan-only) depends on the hardware. For Nordic nRF70 or Espressif SoCs, check the board page and the Wi-Fi samples for the modes and security types you need before committing.

### 5.9 Testing with Twister

Ztest is the unit test framework; Twister finds test applications, builds them for selected platforms and runs them on simulators, emulators or hardware. Writing ztest suites and mocking with FFF: `embedded-firmware/references/testing-hil-ci.md` section 2.4.

Test metadata: the current documentation (main branch, October 2026) detects a test application by a `tests.yaml` file and marks `sample.yaml` and `testcase.yaml` as deprecated, with no removal date. Zephyr 3.7 detects `testcase.yaml` and `sample.yaml`. Use the file name your release documents.

```yaml
# tests/ringbuf/tests.yaml (testcase.yaml on 3.7)
tests:
  app.ringbuf.unit:
    tags: ringbuf
    platform_allow:
      - native_sim
      - nrf52840dk/nrf52840
    integration_platforms:
      - native_sim
    timeout: 60
  app.banner.console:
    tags: smoke
    harness: console
    harness_config:
      type: multi_line
      ordered: true
      regex:
        - "\\[READY\\] app \\S+"
        - "\\[PASS\\] selftest"
```

Key fields: `tags` (required), `platform_allow` / `platform_exclude`, `integration_platforms` (used with `--integration`), `harness` (default `test`; others include `ztest`, `console`, `pytest`, `gtest`, `robot`, `ctest`, `shell`, `power`, `display_capture`, `script`, `bsim`), `filter` (expression on ARCH, PLATFORM, `CONFIG_*`), `timeout` (default 60 s), `extra_args`, `extra_configs`, `build_only`. Do not use `platform_allow` to save CI time; the documentation warns against it.

| Task | Command |
| --- | --- |
| Host run | `west twister -p native_sim -T tests/` |
| Several platforms (repeat `-p`; revisions as `board@rev`) | `west twister -p native_sim -p nrf52840dk/nrf52840 -T tests/` |
| CI scope: only `integration_platforms` | `west twister -G -T tests/` (`--integration`) |
| Every platform | `west twister -l -T tests/` (`--all`) |
| One board on a serial port | `west twister --device-testing --device-serial /dev/ttyACM0 --device-serial-baud 115200 -p nrf52840dk/nrf52840 -T tests/` |
| Several boards | `west twister --generate-hardware-map map.yml`, edit it, then `west twister --device-testing --hardware-map map.yml -T tests/` |
| Custom flasher | `--flash-command` |
| Known failures | `--quarantine-list quarantine.yaml` |
| Output folder | `-O twister-out` (default `twister-out`) |

Without `-p`, `--all` or `--integration`, Twister starts from the default platforms (boards with `testing: default: true` in their board YAML). Reports land in the output folder: `twister.json`, `twister_report.xml` (JUnit), `twister.xml`, `testplan.json`, `twister_suite_report.xml` and `twister.log`. Zephyr's example-application CI adds `-v --inline-logs` so build and run logs appear in the job output; list the full option set, including scenario and tag filters, with `west twister --help`.

Version notes: Zephyr 4.1 removed space-separated lists in Twister YAML files (convert with `scripts/utils/twister_to_list.py`) and made ztest test case names three-part (scenario, suite, test; `--no-detailed-test-id` shortens them). Zephyr 4.2 added a power-measurement harness and removed `--disable-unrecognized-section-test`.

### 5.10 Board names (Hardware Model v2)

Hardware Model v2 (HWMv2) arrived shortly after Zephyr 3.6.0; 3.7.0 and later use it, and it is not compatible with the old model. A board target is:

`board[@revision][/soc[/cpucluster][/variant]]`

| Target | Meaning |
| --- | --- |
| `nrf52840dk/nrf52840` | nRF52840 DK; the SoC qualifier may be left out on a board with one single-core SoC (`nrf52840dk`) |
| `nrf5340dk/nrf5340/cpuapp` | nRF5340 DK, application core |
| `nrf5340dk/nrf5340/cpuapp/ns` | Application core, non-secure variant (TF-M builds) |
| `nrf5340dk/nrf5340/cpunet` | Network core |
| `nrf9160dk@0.14.0/nrf9160/ns` | Board revision 0.14.0, non-secure variant |
| `native_sim/native/64` | 64-bit variant of native_sim |

- Revisions match fuzzily by default: the closest defined revision not above the requested one is built, unless the board sets `exact: true`. With qualifiers but no SoC, keep the empty field (`//`).
- In file names, `/` becomes `_`: a board defines `nrf5340dk_nrf5340_cpuapp.dts` and `nrf5340dk_nrf5340_cpuapp_defconfig`; an application overlay for the same target is `boards/nrf5340dk_nrf5340_cpuapp.overlay`.
- Each board folder has a `board.yml` with the name, vendor, revisions and SoCs (CPU clusters come from the SoC definition).
- Old names (`nrf52840dk_nrf52840`, `nrf5340dk_nrf5340_cpuapp`) were deprecated aliases in 3.7 and were removed in 4.1. Update `-b` arguments, CI matrices, Twister `platform_allow` lists and overlay file names together.
- The same targets are Twister platform names (`-p nrf5340dk/nrf5340/cpuapp`).
- Names still change between releases: the 4.5 draft release notes remove further deprecated aliases and rename the RP2350 variants (`rpi_pico2/rp2350a/m33` becomes `rpi_pico2/rp2350a/m33_0`). Check the board page of your release; `west boards` lists the names.

### 5.11 native_sim

native_sim is a POSIX-architecture board: the application, the kernel and the libraries compile into a normal Linux executable. It models no particular chip but provides peripherals for application code: UART through a pseudo-terminal or stdin/stdout, Ethernet over TAP, CAN over host SocketCAN, USB, a display through SDL, file-backed flash, an RTC and more.

```sh
west build -b native_sim samples/hello_world
./build/zephyr/zephyr.exe --help                  # options of the simulated board
./build/zephyr/zephyr.exe --seed=1234             # same seed, same random sequence
west build -b native_sim/native/64 app            # when the host cannot build or run 32-bit binaries
west twister -p native_sim -T tests/
```

- The default target is 32-bit (ILP32) and needs multilib support on a 64-bit host; `native_sim/native/64` builds an LP64 executable.
- Simulated time runs decoupled from wall time, as fast as the host allows; `--rt` / `--no-rt` and `CONFIG_NATIVE_SIM_SLOWDOWN_TO_REAL_TIME` lock it to real time. Ztest images exit when the suite ends; an application calls `nsi_exit(status)` to end.
- UART: `CONFIG_UART_NATIVE_PTY_0_ON_STDINOUT` for automated tests, `CONFIG_UART_NATIVE_PTY_0_ON_OWN_PTY` for an interactive shell on a new pseudo-terminal. With the PTY, host tools such as `scripts/serial_expect.py` can talk to the simulated firmware.
- CAN code can run against a `vcan0` interface on the host (`ip link add dev vcan0 type vcan`) and be driven with candump, cansend or `scripts/can_tool.py -i socketcan -c vcan0`.
- native_sim replaced native_posix. The 4.1 documentation marked native_posix deprecated "in favour of native_sim" with removal in 4.2, and the current board list has only native_sim. Renames to apply when porting: `CONFIG_NATIVE_POSIX_SLOWDOWN_TO_REAL_TIME` → `CONFIG_NATIVE_SIM_SLOWDOWN_TO_REAL_TIME`, `uart_native_posix` → `uart_native_pty`, `ethernet_native_posix` → `ethernet_native_tap` (`CONFIG_ETH_NATIVE_TAP`), `zephyr,native-posix-cpu` → `zephyr,native-sim-cpu` (4.2 migration guide); `CONFIG_NATIVE_SIM_NATIVE_POSIX_COMPAT` defaults to `n` and is deprecated since 4.1.

### 5.12 zbus

zbus is Zephyr's software bus: threads exchange typed messages through channels, many-to-many, without knowing each other. Enable it with `CONFIG_ZBUS=y`.

| Observer | Defined with | Runs | Receives |
| --- | --- | --- | --- |
| Listener | `ZBUS_LISTENER_DEFINE(name, callback)` | Synchronously in the publisher's thread | The channel; read the message in place with `zbus_chan_const_msg()` |
| Async listener | `ZBUS_ASYNC_LISTENER_DEFINE(name, callback)`, `CONFIG_ZBUS_ASYNC_LISTENER` (4.4) | On a work queue (system work queue by default) | The channel |
| Subscriber | `ZBUS_SUBSCRIBER_DEFINE(name, queue_size)` | Its own thread, `zbus_sub_wait()` | A channel reference; reads the data afterwards |
| Message subscriber | `ZBUS_MSG_SUBSCRIBER_DEFINE(name)`, `CONFIG_ZBUS_MSG_SUBSCRIBER` | Its own thread, `zbus_sub_wait_msg()` | A copy of the message (net_buf pool) |

```c
#include <zephyr/zbus/zbus.h>

struct supply_msg { int32_t mv; bool low; };

static void power_cb(const struct zbus_channel *chan)
{
    const struct supply_msg *m = zbus_chan_const_msg(chan);
    if (m->low) {
        outputs_off();                 /* listener: publisher's context, keep it short */
    }
}
ZBUS_LISTENER_DEFINE(power_lis, power_cb);
ZBUS_SUBSCRIBER_DEFINE(display_sub, 4);

ZBUS_CHAN_DEFINE(supply_chan, struct supply_msg, NULL, NULL,
                 ZBUS_OBSERVERS(power_lis, display_sub), ZBUS_MSG_INIT(.mv = 0, .low = false));

void supply_publish(int32_t mv)        /* producer thread */
{
    struct supply_msg m = { .mv = mv, .low = mv < 9000 };
    zbus_chan_pub(&supply_chan, &m, K_MSEC(10));
}

void display_thread(void)              /* consumer thread */
{
    const struct zbus_channel *chan;
    struct supply_msg m;
    while (zbus_sub_wait(&display_sub, &chan, K_FOREVER) == 0) {
        zbus_chan_read(chan, &m, K_MSEC(10));
        show_supply(m.mv);
    }
}
```

- `ZBUS_CHAN_DEFINE(name, type, validator, user_data, observers, initial_value)`. A validator `bool f(const void *msg, size_t size)` makes publishing invalid data fail at once.
- Publishing locks the channel, copies the message, runs listeners, copies to message subscribers and notifies subscribers, all in the publisher's context (the Virtual Distributed Event Dispatcher). `CONFIG_ZBUS_PRIORITY_BOOST` (on by default) raises the publisher to the highest observer priority meanwhile.
- Subscribers get no delivery guarantee: two publishes before a read leave only the latest value. That suits state (supply voltage, mode); for events that must all arrive (coin pulses, button presses) use a message subscriber or a message queue.
- Treat listeners like ISRs. Publishing from an ISR is risky because the dispatcher cannot be preempted; use `K_NO_WAIT` there.
- zbus does not suit byte streams; use pipes or message queues. Size `CONFIG_ZBUS_MSG_SUBSCRIBER_NET_BUF_POOL_SIZE` and `CONFIG_HEAP_MEM_POOL_ADD_SIZE_ZBUS` for message subscribers.
- 4.4 also added proxy agents (`CONFIG_ZBUS_PROXY_AGENT`, experimental) that carry channels across cores over IPC, and `zbus_chan_from_name()`.

### 5.13 State Machine Framework (SMF)

SMF (`CONFIG_SMF=y`, `#include <zephyr/smf.h>`) runs flat or hierarchical state machines from a table of states, each with optional entry, run and exit actions. It fits the controller pattern of `embedded-firmware/references/architecture.md`: one context struct, one table, one `smf_run_state()` call per event or tick.

```c
#include <zephyr/smf.h>

enum app_state { IDLE, RUN, FAULT };
struct app {
    struct smf_ctx ctx;                /* must be the first member */
    uint32_t events;
};
static struct app app;
static const struct smf_state states[];

static void idle_entry(void *o) { outputs_off(); }
static enum smf_state_result idle_run(void *o)
{
    struct app *a = o;
    if (a->events & EV_START) {
        smf_set_state(SMF_CTX(a), &states[RUN]);
    }
    return SMF_EVENT_HANDLED;
}
static void run_entry(void *o) { outputs_on(); }
static enum smf_state_result run_run(void *o)
{
    struct app *a = o;
    if (a->events & EV_FAULT) {
        smf_set_state(SMF_CTX(a), &states[FAULT]);
    } else if (a->events & EV_DONE) {
        smf_set_state(SMF_CTX(a), &states[IDLE]);
    }
    return SMF_EVENT_HANDLED;
}
static void run_exit(void *o) { outputs_off(); }
static enum smf_state_result fault_run(void *o) { return SMF_EVENT_HANDLED; }

static const struct smf_state states[] = {
    [IDLE]  = SMF_CREATE_STATE(idle_entry, idle_run, NULL, NULL, NULL),
    [RUN]   = SMF_CREATE_STATE(run_entry, run_run, run_exit, NULL, NULL),
    [FAULT] = SMF_CREATE_STATE(idle_entry, fault_run, NULL, NULL, NULL),
};

void control_thread(void)
{
    smf_set_initial(SMF_CTX(&app), &states[IDLE]);
    for (;;) {
        app.events = wait_for_events();          /* k_event_wait(), a queue, or a tick */
        if (smf_run_state(SMF_CTX(&app)) != 0) {
            break;                               /* smf_set_terminate() was called */
        }
    }
}
```

- `SMF_CREATE_STATE(entry, run, exit, parent, initial)`; any argument may be `NULL`. Entry and exit actions are `void f(void *obj)`.
- Hierarchical machines need `CONFIG_SMF_ANCESTOR_SUPPORT`; a parent that should enter a child automatically needs `CONFIG_SMF_INITIAL_TRANSITION` and the `initial` argument. Do not pass a parent state to `smf_set_initial()` or `smf_set_state()` unless it has an initial transition.
- A run action returns `SMF_EVENT_HANDLED` or `SMF_EVENT_PROPAGATE` (pass the event to the parent's run action); calling `smf_set_state()` stops propagation either way. Flat machines ignore the value; return `SMF_EVENT_HANDLED`.
- Call `smf_set_state()` only from entry or run actions. From an exit action SMF logs a warning and does not transition (a deliberate difference from UML).
- `smf_set_terminate(ctx, value)` with a non-zero value makes `smf_run_state()` return it; stop calling it then.
- Version difference: up to Zephyr 4.1 (including the 3.7 LTS) run actions return `void` and call `smf_set_handled()` to stop propagation. Zephyr 4.2 changed run actions to return `enum smf_state_result` and removed `smf_set_handled()`. Code for both needs `#if` on the Zephyr version.
- Keep the state machine free of blocking calls; drive outputs through a module that owns them, so host tests can run the same table on native_sim.

## 6. Other RTOSes, briefly

| RTOS | Status (October 2026) | Use it when |
| --- | --- | --- |
| Eclipse ThreadX (ex Azure RTOS) | Moved from Microsoft to the Eclipse Foundation under MIT licence; includes ThreadX kernel, NetX Duo (IPv4/IPv6), FileX (FAT), GUIX, USBX, LevelX | ST packages it in STM32Cube for newer families; you need safety-certification heritage or the integrated middleware |
| Apache NuttX | Active Apache project; POSIX and ANSI C oriented, no `fork()`; 15+ architectures including ARM, RISC-V, Xtensa; 300+ boards | You want a small Unix-like environment (shell, file systems, POSIX threads) on an MCU |
| RIOT | Active; 8-, 16- and 32-bit MCUs; about 300 boards; 6LoWPAN, CoAP, LoRaWAN, BLE and more; mostly LGPL-2.1 | Low-power IoT networking research and products that need 6LoWPAN or LoRaWAN stacks |
| Mbed OS | End of life July 2026; no longer maintained by Arm; community fork Mbed CE exists | Only to maintain existing products; port new work to Zephyr, FreeRTOS or vendor SDKs |
| Keil RTX5 | Arm's CMSIS-RTOS2 native kernel | Projects built in Keil MDK |

## 7. Common concurrency bugs and how to avoid them

| Bug | Symptom | Prevention |
| --- | --- | --- |
| Unprotected read-modify-write on shared data (counter++, 64-bit value on a 32-bit core, struct copy) | Lost counts, torn values, rare | One owner task; others send requests via queue. Otherwise mutex, critical section or C11 atomics |
| `volatile` used as synchronisation | Fails under load | `volatile` does not make an update atomic; use RTOS primitives |
| ISR calls a non-`FromISR` function or `printf` | Hard fault, corrupted lists, assert in `queue.c` | Only `FromISR` calls in ISRs; set a flag or notify and log from a task |
| Interrupt priority above `configMAX_SYSCALL_INTERRUPT_PRIORITY` calling the API | Intermittent corruption on STM32 | Set NVIC priorities explicitly at init; enable `configASSERT()`, which checks this on Cortex-M ports |
| Priority inversion | High-priority task late by a variable amount | Mutex (not semaphore) for resources; short locked regions; gatekeeper task |
| Deadlock (two tasks take two mutexes in opposite order) | Both tasks stop, watchdog resets | Fixed lock order documented in code; one lock where possible; timeouts on every take |
| Stack overflow | Random crashes after adding a log line | Overflow check 2, high-water-mark logging, avoid big locals and float printf in small tasks |
| Heap fragmentation | Allocation fails after days | Allocate at boot; fixed-size pools; heap_4; log minimum-ever free heap |
| Starvation | Low-priority tasks and idle never run; watchdog fires | Every task blocks each cycle; no polling loops without a delay |
| Periodic drift | 10 ms loop runs at 10.4 ms | `vTaskDelayUntil()` / `osDelayUntil()` |
| Blocking in timer callbacks or event-loop handlers | Other timers late, Wi-Fi events lost | Callbacks post to a queue; work happens in a task |
| Unbounded waits (`portMAX_DELAY`) on external events | Task hangs forever when a peer dies | Finite timeouts with recovery code |
| Single-core critical section on ESP32 dual core | Data race between cores | `portMUX_TYPE` spinlock or a FreeRTOS mutex |
| Pointer to a stack buffer sent through a queue | Garbage data | Queue by value, or pass ownership of a pool buffer |

After any RTOS change, prove the watchdog still catches a stuck task with a debug command that enters an infinite loop (common practice).

## Sources

- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel-Book/main/ch07.md
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel-Book/main/ch08.md
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel-Book/main/ch09.md
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel-Book/main/ch10.md
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel-Book/main/ch13.md
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel/main/include/task.h
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel/main/portable/MemMang/heap_1.c
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel/main/portable/MemMang/heap_2.c
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel/main/portable/MemMang/heap_4.c
- https://raw.githubusercontent.com/FreeRTOS/FreeRTOS-Kernel/main/portable/MemMang/heap_5.c
- https://www.highintegritysystems.com/boosting-rtos-efficiency-an-introduction-to-task-notifications/
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/freertos_idf.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/performance/speed.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html
- https://github.com/espressif/arduino-esp32/discussions/8375
- https://arm-software.github.io/CMSIS_6/latest/RTOS2/index.html
- https://community.st.com/t5/stm32cubemx-mcus/freertos-systick/td-p/691244
- https://docs.zephyrproject.org/latest/releases/index.html
- https://docs.zephyrproject.org/latest/develop/getting_started/index.html
- https://docs.zephyrproject.org/latest/build/dts/howtos.html
- https://docs.zephyrproject.org/latest/build/sysbuild/index.html
- https://docs.zephyrproject.org/latest/hardware/peripherals/sensor/index.html
- https://docs.zephyrproject.org/latest/services/logging/index.html
- https://docs.zephyrproject.org/latest/develop/twister/index.html
- https://docs.zephyrproject.org/latest/boards/index.html
- Zephyr releases page: https://docs.zephyrproject.org/latest/releases/index.html (release and EOL dates, six-month cadence, LTS cadence; checked 10 October 2026)
- Zephyr 4.5 draft release notes: https://docs.zephyrproject.org/latest/releases/release-notes-4.5.html (working-draft status, board alias removals and RP2350 renames)
- Zephyr 4.4 release notes: https://docs.zephyrproject.org/latest/releases/release-notes-4.4.html (sysbuild merged hex and variant images, zbus async listeners and proxy agents)
- Zephyr 4.1 release notes (4.2 docs): https://docs.zephyrproject.org/4.2.0/releases/release-notes-4.1.html (HWMv1 alias removal, Twister list format, three-part test names, NATIVE_SIM_NATIVE_POSIX_COMPAT)
- Zephyr 4.2 release notes and migration guide: https://docs.zephyrproject.org/latest/releases/release-notes-4.2.html, https://docs.zephyrproject.org/latest/releases/migration-guide-4.2.html (native_posix renames, SMF run-action change, Twister changes)
- Zephyr getting started guide: https://docs.zephyrproject.org/latest/develop/getting_started/index.html (workspace commands, minimum CMake, Python and dtc versions)
- Zephyr board porting guide: https://docs.zephyrproject.org/latest/hardware/porting/board_porting.html (HWMv2 board target format, revisions, file naming, board.yml)
- Zephyr nRF5340 DK board page: https://docs.zephyrproject.org/latest/boards/nordic/nrf5340dk/doc/index.html (board targets)
- Zephyr application development: https://docs.zephyrproject.org/latest/develop/application/index.html (FILE_SUFFIX, qualified board target example)
- Zephyr Kconfig setting: https://docs.zephyrproject.org/latest/build/kconfig/setting.html (boards/<BOARD>.conf and socs fragments)
- Zephyr signing binaries: https://docs.zephyrproject.org/latest/build/signing/index.html (SB_CONFIG_BOOT_SIGNATURE_KEY_FILE, default development keys)
- Zephyr native_sim: https://docs.zephyrproject.org/latest/boards/native/native_sim/doc/index.html and the POSIX board list https://docs.zephyrproject.org/latest/boards/native/index.html (variants, options, peripherals; native_posix no longer listed)
- Zephyr native_posix (4.1): https://docs.zephyrproject.org/4.1.0/boards/native/native_posix/doc/index.html (deprecation and removal in 4.2)
- Zephyr zbus: https://docs.zephyrproject.org/latest/services/zbus/index.html and API https://docs.zephyrproject.org/latest/doxygen/html/group__zbus__apis.html (observers, VDED, cautions, macro and function signatures)
- Zephyr State Machine Framework: https://docs.zephyrproject.org/latest/services/smf/index.html, 3.7: https://docs.zephyrproject.org/3.7.0/services/smf/index.html, 4.1: https://docs.zephyrproject.org/4.1.0/services/smf/index.html (API, restrictions, run-action return type by version)
- Zephyr Twister 3.7: https://docs.zephyrproject.org/3.7.0/develop/test/twister.html (testcase.yaml/sample.yaml detection, device testing example)
- Zephyr ztest: https://docs.zephyrproject.org/latest/develop/test/ztest.html (tests.yaml example)
- Zephyr example-application: https://github.com/zephyrproject-rtos/example-application (west.yml-based application layout and CI)
- https://www.nordicsemi.com/Products/Development-software/nrf5-sdk
- https://github.com/eclipse-threadx/rtos-docs
- https://nuttx.apache.org/
- https://www.riot-os.org/
- https://www.hackster.io/news/end-of-the-line-for-arm-s-mbed-os-7027e92805e7
- STM32CubeU5 README: https://raw.githubusercontent.com/STMicroelectronics/STM32CubeU5/main/README.md (middleware list: ThreadX, FileX, USBX and others)
- STM32CubeH5 README: https://raw.githubusercontent.com/STMicroelectronics/STM32CubeH5/main/README.md (middleware list: ThreadX, FileX, USBX and others)
- ST X-CUBE-FREERTOS: https://www.st.com/en/embedded-software/x-cube-freertos.html (FreeRTOS with CMSIS-RTOS v2 for STM32C0, H5, U5, WBA; Active)
- Zephyr Wi-Fi management: https://docs.zephyrproject.org/latest/services/connectivity/networking/api/wifi.html (offloaded and native L2 drivers, usage modes hardware dependent)
