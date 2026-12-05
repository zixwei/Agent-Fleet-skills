# Userspace, updates and field robustness

Use this file to write systemd units that restart and reboot correctly, hand the hardware watchdog to systemd, build a read-only root filesystem with a data partition, bound logging, get correct time, choose a network manager, decide on containers, pick and integrate an A/B update system, decide whether PREEMPT_RT is needed and measure latency, survive power cuts and implement factory reset. Elsewhere: boot counting and the U-Boot side of A/B in `embedded-linux/references/platforms-and-boot.md` sections 4–5; image recipes and signing in CI in `embedded-linux/references/build-systems.md`; GPIO and subsystem interfaces the services use in `embedded-linux/references/kernel-dt-and-drivers.md`; MCU-side production rules, guarded OTA and hold-up capacitor sizing in `embedded-firmware/SKILL.md`, `embedded-firmware/references/webui-and-ota.md` and `embedded-firmware/references/persistence-and-power-fail.md`.

## Quick rules

- Every product service is a systemd unit with `Restart=`, a start limit, and `Type=notify` plus `WatchdogSec=` if it has a main loop.
- Send `WATCHDOG=1` only from the code path that proves the work happened, never from a separate timer thread.
- Give the hardware watchdog to systemd (`RuntimeWatchdogSec=`); no other process opens `/dev/watchdog0`.
- Services the product cannot run without get `StartLimitAction=reboot` (or `FailureAction=reboot`), so a crash loop ends in a reboot and, after an update, in a rollback.
- Root filesystem read-only; all writable state on a data partition or tmpfs with a known list of paths. Never persist an overlay upper directory across image updates: its files shadow the new image.
- journald with explicit size limits; volatile storage unless logs must survive reboots; no debug logging to eMMC in production.
- Time before TLS: chrony with `makestep` and an RTC (`rtcsync`), and services that need valid time ordered after `time-sync.target`.
- One network manager per image: NetworkManager (with ModemManager for cellular) for devices with Wi-Fi and modems, systemd-networkd for fixed Ethernet.
- Containers only when applications change independently of the OS or come from third parties; they do not replace an A/B OS update.
- One A/B update system, integrated with the bootloader's boot counter, signed bundles, commit after a health check. Test rollback by pulling power during install and by installing a failing image.
- PREEMPT_RT only after measuring that the standard kernel misses a deadline; measure with `cyclictest` under worst-case load for hours, and keep hard safety loops on an MCU.
- Atomic file updates: write a temporary file, `fsync`, `rename`, `fsync` the directory.
- Factory reset wipes the data partition and keeps the factory partition (serial, MAC addresses, keys, calibration).

## 1. systemd units for products

### 1.1 A service unit

```ini
# /usr/lib/systemd/system/acme-app.service
[Unit]
Description=ACME gateway application
Wants=network-online.target
After=network-online.target time-sync.target
# 5 failed starts within 10 minutes: reboot (and let the boot counter roll back after an update)
StartLimitIntervalSec=10min
StartLimitBurst=5
StartLimitAction=reboot

[Service]
Type=notify
ExecStart=/usr/bin/acme-app --config /data/acme/config.json
WatchdogSec=30s
Restart=on-failure
RestartSec=2s
User=acme
Group=acme
SupplementaryGroups=gpio dialout
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
ReadWritePaths=/data/acme

[Install]
WantedBy=multi-user.target
```

Semantics from the systemd manuals:

- `Type=notify`: the service counts as started only after it sends `READY=1`; units ordered after it wait. `NotifyAccess=` defaults to `main` for notify services.
- `WatchdogSec=`: after startup the service must send `WATCHDOG=1` within each interval; the timeout is passed in `WATCHDOG_USEC`. A missed ping puts the service in the failed state and kills it with `SIGABRT` (core dump for analysis). It restarts only if `Restart=` covers watchdog expiry: `on-watchdog`, `on-failure`, `on-abnormal` or `always` (not `on-abort`).
- `Restart=on-failure` restarts on unclean exit codes, unclean signals, timeouts and watchdog expiry. `RestartSec=` defaults to 100 ms. Since systemd 254, `RestartSteps=` and `RestartMaxDelaySec=` grow the delay exponentially (example from the manual: 10 s, 20 s, 40 s, 80 s, then 160 s with `RestartSec=10s`, `RestartSteps=4`, `RestartMaxDelaySec=160s`).
- `StartLimitIntervalSec=` / `StartLimitBurst=` live in `[Unit]` and default to the manager's `DefaultStartLimitIntervalSec=` / `DefaultStartLimitBurst=`; they count all starts, including automatic restarts. `StartLimitAction=` takes the same values as `FailureAction=` (`none`, `reboot`, `reboot-force`, `poweroff`, ...); without an action, hitting the limit only blocks further starts.
- `time-sync.target` is reached only if a service delays it until the clock is synchronised (`chrony-wait.service` or `systemd-time-wait-sync.service`); enable one of them, or the ordering means nothing.
- The sandboxing lines are a starting set (common practice); add `CapabilityBoundingSet=`, `DeviceAllow=`, `RestrictAddressFamilies=` as the service allows. Check with `systemd-analyze security acme-app.service`.

Device access without root: a udev rule gives the group access, for example `SUBSYSTEM=="gpio", KERNEL=="gpiochip*", GROUP="gpio", MODE="0660"` (common practice; Raspberry Pi OS ships a similar rule).

### 1.2 Talking to systemd

C with libsystemd:

```c
#include <systemd/sd-daemon.h>

uint64_t usec = 0;
int wd = sd_watchdog_enabled(0, &usec) > 0;     /* usec = WatchdogSec */
init_hardware();
sd_notify(0, "READY=1");
for (;;) {
	run_control_cycle();                        /* the real work */
	if (wd && cycle_completed_ok())
		sd_notify(0, "WATCHDOG=1");             /* ping at least every usec / 2 (common practice) */
	sd_notifyf(0, "STATUS=cycles=%lu", cycles);  /* shown by systemctl status */
}
```

Python without extra packages (the notify protocol is a datagram to the Unix socket named in `NOTIFY_SOCKET`; a leading `@` means the abstract namespace):

```python
import os
import socket


def sd_notify(state: str) -> bool:
    """Send a state string such as 'READY=1' or 'WATCHDOG=1'; False if not run by systemd."""
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr:
        return False
    if addr.startswith("@"):
        addr = "\0" + addr[1:]
    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
        s.connect(addr)
        s.sendall(state.encode())
    return True
```

### 1.3 Hardware watchdog through systemd

```ini
# /etc/systemd/system.conf.d/10-watchdog.conf
[Manager]
RuntimeWatchdogSec=30s
RebootWatchdogSec=2min
```

- `RuntimeWatchdogSec=` (default off): systemd opens the device and pings it at least every half interval; if PID 1 stops pinging, the hardware resets the SoC. `default` keeps the driver's default timeout. If the hardware cannot do the requested timeout, the closest available one is used.
- `RebootWatchdogSec=` (default 10 min) covers the final shutdown phase after services stopped; `KExecWatchdogSec=` covers kexec.
- `WatchdogDevice=` defaults to `/dev/watchdog0`; `systemd.watchdog_device=` overrides it on the kernel command line. `RuntimeWatchdogPreSec=` (systemd 251) asks for a pre-timeout notification where the driver supports it.
- `CONFIG_WATCHDOG_NOWAYOUT=y` stops a killed process from disabling the watchdog by closing the device (kernel Kconfig help).
- Chain of protection: the hardware watchdog covers the kernel and PID 1; `WatchdogSec=` covers each service; `StartLimitAction=reboot` turns a crash loop into a reboot; the boot counter turns repeated failed boots into a rollback.
- If the SoC's watchdog cannot be stopped once started, start it in U-Boot and build the driver into the kernel so it takes over before userspace (common practice).

## 2. Read-only root filesystem

### 2.1 Layout

| Path | Storage | Content |
|---|---|---|
| `/` | read-only slot A or B (ext4 mounted `ro`, squashfs or EROFS) | OS and application, replaced as a whole by updates |
| `/data` | read-write partition (ext4 or F2FS) | configuration, application state, persistent logs, update metadata |
| `/factory` | read-only partition, written at production | serial number, MAC addresses, device certificate, calibration |
| `/tmp`, `/run`, `/var/volatile` | tmpfs | runtime files |
| `/var/log` | tmpfs (volatile journal) or bind to `/data/log` | logs |
| selected `/etc` files | bind mounts or symlinks into `/data/etc` | network connections, hostname, timezone, SSH host keys, `machine-id` |

`/etc/fstab` sketch:

```text
/dev/mmcblk0p4                         /data   ext4   defaults,noatime,errors=remount-ro  0 2
/dev/mmcblk0p1                         /factory ext4  ro,noatime                          0 2
tmpfs                                  /tmp    tmpfs  mode=1777,nosuid,nodev,size=64M     0 0
/data/etc/NetworkManager/system-connections /etc/NetworkManager/system-connections none bind 0 0
```

Build support: Yocto `IMAGE_FEATURES += "read-only-rootfs"`; Buildroot without the "remount root filesystem read-write during boot" option (`BR2_TARGET_GENERIC_REMOUNT_ROOTFS_RW`, check the name in menuconfig); Debian-based images need the fstab and bind mounts written by hand or by the image tool.

### 2.2 Overlay instead of a list of writable paths

- `systemd.volatile=overlay` on the kernel command line makes `/` an overlayfs of the read-only root and a tmpfs; nothing is written to disk and every change is lost at reboot. `systemd.volatile=state` keeps `/` read-only with `/var` on tmpfs; `systemd.volatile=yes` mounts only `/usr` from disk.
- Raspberry Pi OS offers the same idea as "Overlay File System" in `raspi-config` (common practice).
- Use the overlay to make "appliance" behaviour robust, but still put real state on `/data` explicitly. An overlay whose upper directory lives on `/data` makes writes persistent, and after an A/B update those files hide the new image's versions; do not do it.

### 2.3 First boot and per-unit identity

- `machine-id`, SSH host keys and similar identity files must persist: generate them at first boot into `/data` (or at production into `/factory`) and bind them into `/etc`.
- Per-unit credentials (admin password, Wi-Fi AP key) come from the factory partition and are printed on the label, the same rule as `embedded-firmware` production rule 11.

## 3. Logging

`/etc/systemd/journald.conf.d/10-product.conf` for volatile logs:

```ini
[Journal]
Storage=volatile
RuntimeMaxUse=32M
RateLimitIntervalSec=30s
RateLimitBurst=10000
```

For persistent logs on the data partition, use `Storage=persistent` with `/var/log/journal` bound to `/data/log/journal` and set `SystemMaxUse=` (for example 64M). Defaults otherwise: `SystemMaxUse=` and `SystemKeepFree=` 10 % of the filesystem, capped at 4 GB; `RuntimeMaxUse=` and `RuntimeKeepFree=` 15 %, capped at 4 GB; `SyncIntervalSec=` 5 minutes (immediate sync after CRIT, ALERT, EMERG); rate limit 10,000 messages per 30 s per service; `MaxRetentionSec=` off. Forwarding to syslog is off by default.

Rules:

- Decide what must survive a reboot (crash reasons, update results, safety events) and write that to a small application event log with a fixed size, not the whole journal.
- Keep the last kernel oops across reboots with pstore / ramoops (common practice), and collect it at the next boot.
- Ship logs off the device (systemd-journal-upload, syslog over TLS, or the fleet tool) instead of storing weeks locally.

### 3.1 Flash wear from logging (worked example)

Lifetime in years = (capacity_GB x PE_cycles) / (written_GB_per_day x WAF x 365), where PE_cycles is the rated program/erase cycles and WAF the write amplification factor; use the eMMC datasheet's endurance (often given as TBW) instead of assumed cycles where available.

Example with assumed values: 8 GB eMMC, 3,000 cycles, 2 GB of logs per day, WAF 4. Lifetime = (8 x 3000) / (2 x 4 x 365) = 24,000 / 2,920 = 8.2 years. Halve the log volume or use volatile logs and the lifetime doubles; small synchronous writes raise WAF.

## 4. Time

```text
# /etc/chrony/chrony.conf (product sketch)
pool pool.ntp.org iburst
makestep 1 3
rtcsync
driftfile /data/chrony/drift
```

- `makestep 1 3`: step the clock if the offset exceeds 1 s, but only during the first 3 updates; later corrections slew.
- `rtcsync`: the system time is copied periodically to the RTC (on Linux the kernel does it every 11 minutes) and chronyd does not track RTC drift. It cannot be combined with `rtcfile`; `rtcfile` with `rtcautotrim` is the alternative that models RTC drift (it requires exclusive use of `/dev/rtc`).
- At boot the kernel can set the system time from the RTC (`CONFIG_RTC_HCTOSYS`); without an RTC the clock starts at the last saved time (systemd-timesyncd's clock file, Debian's fake-hwclock) or at the build date, and certificate checks fail until NTP answers (common practice).
- Use a battery- or supercap-backed RTC on products that must log with correct timestamps before the network is up (`peripherals/references/storage-audio-and-timekeeping.md`).
- Keep the system clock in UTC; convert for display only.
- For sub-millisecond timing between devices use PTP (`linuxptp`) with hardware timestamping; CM5's Ethernet PHY supports IEEE 1588.

## 5. Networking

| | NetworkManager | systemd-networkd |
|---|---|---|
| Best for | Wi-Fi client and hotspot, cellular, VPNs, devices whose network changes in the field | fixed Ethernet, bridges, VLANs, minimal images |
| Cellular | through ModemManager (QMI, MBIM, AT modems) | no modem management; needs ModemManager plus scripts |
| Configuration | keyfiles in `/etc/NetworkManager/system-connections`, `nmcli`, D-Bus API | `.network`, `.netdev`, `.link` files |
| Size | larger | small, part of systemd |

(Comparison is common practice.) Rules: pick one and remove the other; store user-changed connections on `/data`; give the device a provisioning path (local AP with per-unit key, BLE, USB, or a QR code with credentials); run a default-deny inbound firewall (nftables) with only the product's ports open.

ModemManager handles modem detection, SIM, registration and signal reporting; NetworkManager creates the data connection through it. Check that the modem's USB composition (QMI or MBIM) is supported by the kernel drivers you built (`qmi_wwan`, `cdc_mbim`, `option`).

## 6. Containers on devices

| Use containers when | Avoid them when |
|---|---|
| applications are updated more often than the OS, by a different team | one application, released with the OS |
| third-party or customer applications run on your platform | RAM below about 1 GB or slow storage (common practice) |
| you need resource limits and isolation between applications | hard real-time or direct hardware access dominates |
| your fleet tool already deploys containers | the team would have to learn and secure a container stack only for this |

Containers do not update the kernel, bootloader or base OS; keep the A/B OS update. Store images on `/data`, pin them by digest, and include them in the SBOM and CVE process.

## 7. A/B updates

### 7.1 Comparison

| | RAUC | SWUpdate | Mender | OSTree |
|---|---|---|---|---|
| Model | slots (A/B, plus any number of slot classes) | handlers write images or files; double copy, or single copy with a rescue system | A/B root filesystem plus Update Modules for applications and containers | content-addressed object store, deployments made of hard links; `/etc` 3-way merge, one shared `/var` |
| Package | bundle: SquashFS with manifest; formats `plain`, `verity`, `crypt` (new projects: `verity` or `crypt`) | `.swu` archive with `sw-description` | Mender Artifact | commits in a repository |
| Signing | mandatory; X.509 / CMS against a keyring | `sw-description` signed (RSA PKCS#1.5, RSA-PSS, CMS or GPG) and a `sha256` for every image; with `CONFIG_SIGNED_IMAGES` verification cannot be disabled at runtime | artifacts signed and verified (docs section "Sign and verify") | commit signatures (check the docs for supported methods) |
| Bootloaders | `barebox`, `grub`, `uboot`, `efi`, `custom`, `noop` | U-Boot, GRUB, EFI Boot Guard (U-Boot and EFI Boot Guard keep a power-safe environment) | U-Boot and GRUB (Yocto), MCUboot (Zephyr) | bootloader configuration per deployment |
| Network | no server needed; HTTP(S) streaming install since 1.7 (verity bundles, server with range requests, NBD in the kernel) | built-in web server, suricatta client for hawkBit | Mender server, hosted or self-hosted; client polls or runs standalone | any HTTP server |
| Deltas | adaptive updates (enabled when creating the bundle) | (check docs) | delta artifacts (server-side generation) | inherent: only changed objects transfer |
| Build | meta-rauc, Buildroot package | meta-swupdate, Buildroot package | meta-mender; mender-convert for Debian images | Debian / Fedora style systems; Torizon (common practice) |
| Choose when | Yocto or Buildroot product with your own or no backend | many targets in one update (MCU firmware, FPGA, partitions) or single-copy storage | you want fleet management ready-made | file-level updates on a distro-like system |

As of October 2026 the newest tagged RAUC release on GitHub is v1.15.2.

### 7.2 Rules for any tool

1. Verify the signature before writing anything; reject bundles for another `compatible` (hardware) string.
2. Install to the inactive slot; never touch the running one.
3. Set the boot target and the trial flag atomically in the bootloader environment (redundant environment), then reboot.
4. Boot the new slot with a counter; commit (mark good) only after the health check (`platforms-and-boot.md` section 5.3).
5. Migrate data on `/data` with a schema version; the old slot must still read the data if the new one rolls back, so migrate forward-compatibly or keep a copy.
6. Refuse to update when the machine is busy, the supply is weak or the battery is low; hold outputs safe (the MCU-side rule in `embedded-firmware` rule 10).
7. Prevent downgrade to vulnerable versions with a monotonic version check, ideally with a counter in RPMB or OTP once secure boot is on (common practice).
8. Do not update the bootloader in routine releases. If you must, use redundant boot copies (eMMC `boot0` / `boot1`, STM32MP `fsbl1` / `fsbl2` or TF-A's PSA FWU A/B) and test power cuts during that write separately.
9. Test: power cut at random points during download and install; a bundle with a bad signature; a bundle whose application fails the health check; a kernel that panics; a full disk.

### 7.3 RAUC configuration sketch

`/etc/rauc/system.conf`:

```ini
[system]
compatible=acme-gw
bootloader=uboot

[keyring]
path=/etc/rauc/ca.cert.pem

[slot.rootfs.0]
device=/dev/mmcblk0p2
type=ext4
bootname=A

[slot.rootfs.1]
device=/dev/mmcblk0p3
type=ext4
bootname=B
```

`compatible` and `bootloader` are required in `[system]`; `device` is required per slot, `type` defaults to `raw`, `bootname` registers the slot with the bootloader interface, and `parent` binds extra slots (for example an application partition) to a root slot. Disable the `plain` bundle format on the device (see the `bundle-formats` option in the RAUC reference for your version).

Bundle manifest (`manifest.raucm`):

```ini
[update]
compatible=acme-gw
version=1.4.0

[bundle]
format=verity

[image.rootfs]
filename=rootfs.ext4
```

Commands: `rauc bundle --cert=dev.cert.pem --key=dev.key.pem bundle-dir/ acme-1.4.0.raucb` (in CI, with the key from an HSM via PKCS#11 in production), `rauc install acme-1.4.0.raucb` or an `https://` URL for streaming, `rauc status`, `rauc status mark-good` from the health-check service. The U-Boot side uses `BOOT_ORDER` and `BOOT_A_LEFT` / `BOOT_B_LEFT` and needs `fw_setenv` with `/etc/fw_env.config` (`platforms-and-boot.md` section 4).

### 7.4 SWUpdate configuration sketch

`sw-description` uses libconfig syntax; with double copy, one image section per slot is selected at install time (for example `swupdate -e stable,copy2`). Field names below follow common SWUpdate usage; check them against the documentation of your version.

```text
software = {
    version = "1.4.0";
    hardware-compatibility: [ "revB" ];
    stable = {
        copy1 = {
            images: ( { filename = "rootfs.ext4.zst"; device = "/dev/mmcblk0p2";
                        type = "raw"; compressed = "zstd"; sha256 = "<sha256 of the file>"; } );
            bootenv: ( { name = "slot"; value = "a"; } );
        };
        copy2 = {
            images: ( { filename = "rootfs.ext4.zst"; device = "/dev/mmcblk0p3";
                        type = "raw"; compressed = "zstd"; sha256 = "<sha256 of the file>"; } );
            bootenv: ( { name = "slot"; value = "b"; } );
        };
    };
};
```

Sign it (`sw-description.sig` must directly follow `sw-description` in the archive):

```sh
openssl dgst -sha256 -sign priv.pem -sigopt rsa_padding_mode:pss \
    -sigopt rsa_pss_saltlen:-2 sw-description > sw-description.sig
```

SWUpdate sets a bootloader variable `recovery_status` to "progress" during an update, clears it on success and sets "failed" on error, so the bootloader can react to an interrupted update.

## 8. PREEMPT_RT and latency

### 8.1 Status (October 2026)

| Architecture | Mainline PREEMPT_RT since | Evidence |
|---|---|---|
| x86, arm64, RISC-V | Linux 6.12 (released 17 November 2024) | KernelNewbies 6.12: "the real-time patchset has been merged in mainline"; `select ARCH_SUPPORTS_RT` in the 6.17 arch Kconfig files |
| LoongArch | Linux 6.13 | Phoronix; `select ARCH_SUPPORTS_RT` in 6.17 |
| 32-bit ARM | Linux 7.1 (merged for 7.1-rc1, April 2026) | Phoronix; `select ARCH_SUPPORTS_RT` in `arch/arm/Kconfig` on mainline master, absent in 6.17 |

So an i.MX 6, STM32MP1 (Cortex-A7) or other 32-bit ARM product on an LTS kernel up to 6.18 still needs the out-of-tree RT patch set; 64-bit SoCs on 6.12 or 6.18 LTS do not. Vendor BSPs may ship their own RT variants (TI's Processor SDK RT-Linux, for example).

### 8.2 Do you need it?

1. Write down the deadline: period, maximum allowed lateness, what happens when it is missed.
2. Put anything whose miss causes harm on an MCU or the SoC's Cortex-M core (i.MX 8M Plus M7, i.MX 93 M33, STM32MP15 M4, AM62x M4F). Linux then supervises.
3. Measure the standard kernel (`CONFIG_PREEMPT` or `PREEMPT_DYNAMIC`) first; move to `CONFIG_PREEMPT_RT` only if the measured worst case does not fit.

Worked budget: control period T = 1,000 µs, computation C = 300 µs, measured worst-case wake-up latency L = 85 µs under load. Margin = T − (L + C) = 1,000 − 385 = 615 µs, so the loop fits; with a standard kernel at L = 900 µs, margin = −200 µs and it does not.

### 8.3 Kernel configuration for RT (kernel documentation)

| Option | Setting |
|---|---|
| `CONFIG_PREEMPT_RT` | must be enabled for a fully preemptible kernel |
| `CONFIG_CPU_FREQ` with `CONFIG_CPU_FREQ_DEFAULT_GOV_PERFORMANCE` | fixed frequency; avoid the ondemand governor |
| `CONFIG_CPU_IDLE` | keep, but limit idle depth (on ACPI systems `processor.max_cstate=1`) |
| `CONFIG_NO_HZ` / `CONFIG_NO_HZ_FULL` | off for periodic workloads (transition latency); `NO_HZ_FULL` with isolated CPUs for compute-heavy work |
| `CONFIG_DRM` | off where possible: integrated GPUs compete for cache and memory bandwidth; stress-test if graphics must run |
| `CONFIG_LOCKUP_DETECTOR` | off (its callbacks run in hard-IRQ context); use a hardware watchdog |
| `CONFIG_PROVE_LOCKING` | on in development, off in production |
| `CONFIG_IRQSOFF_TRACER`, `CONFIG_PREEMPT_TRACER` | off (overhead even when idle); keep general tracing built in for diagnosis |

Console drivers need nbcon support (`CON_NBCON`) for RT-friendly printing (kernel real-time porting notes); keep the serial console quiet in production either way.

### 8.4 Application side (common practice)

- `SCHED_FIFO` priority for the real-time thread (`chrt -f 80`, or `sched_setscheduler`), `mlockall(MCL_CURRENT | MCL_FUTURE)`, preallocate and pre-fault memory and stacks, no dynamic allocation or file I/O in the loop.
- Pin the RT thread to a CPU (`taskset`, `sched_setaffinity`), move other IRQs and threads away; set priorities of the IRQ threads the loop depends on.
- Use `clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, ...)` for periodic loops.

### 8.5 Measure with cyclictest and rtla

```sh
cyclictest --mlockall --smp --priority=80 --interval=200 --distance=0
cyclictest --mlockall --smp --priority=80 --interval=200 --distance=0 \
           --duration=24h --histogram=400 > hist.txt      # long run with histogram
rtla timerlat top                                           # per-CPU IRQ and thread latency
rtla timerlat hist                                          # histogram
```

- The first line is the Linux Foundation real-time wiki's suggested test for most SMP systems; running cyclictest without options "will not necessarily measure anything useful".
- `--histogram` prints a latency histogram at the end (the bucket count argument and `--duration` are from cyclictest's help; check `cyclictest -h` for your version).
- Run under worst-case load at the same time: network traffic, storage writes, GPU and display, `stress-ng` or `hackbench` (common practice), for hours to days (common practice). The maximum seen "does not necessarily represent the system's worst case" (wiki); report it with the load, duration and kernel configuration.
- `rtla timerlat` uses the kernel's timerlat tracer to report latency at the timer IRQ and at the thread, which helps find whether interrupts or scheduling cause a spike.

## 9. Power-loss robustness

### 9.1 Filesystem choice

| Filesystem | Where | Power-cut behaviour |
|---|---|---|
| squashfs, EROFS | read-only root slots | never written in the field, so writes cannot corrupt them |
| ext4 (default `data=ordered`) | data partition on eMMC / SD | journal keeps metadata consistent; file contents need `fsync` (common practice) |
| F2FS | data partition on eMMC / SD | designed for flash (common practice; run your own power-cut test) |
| UBIFS | raw NAND | per the linux-mtd FAQ, power cuts can leave holes at the end of files; `fsync` reduces but does not remove the risk; `-o sync` helps at a speed cost; use write-sync-rename for atomic updates |
| vfat | boot partition only (Raspberry Pi firmware, some U-Boot setups) | no journal; keep it read-only in the field and update it only with redundancy |

### 9.2 Atomic file update

```python
import os


def atomic_write(path: str, data: bytes) -> None:
    """Replace path with data so a power cut leaves either the old or the new file."""
    directory = os.path.dirname(path) or "."
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())          # data on storage
    os.replace(tmp, path)             # atomic rename on the same filesystem
    dfd = os.open(directory, os.O_DIRECTORY)
    try:
        os.fsync(dfd)                 # the rename itself on storage
    finally:
        os.close(dfd)
```

The UBIFS FAQ gives the same pattern (write a copy, sync, rename) and notes that a power cut during the rename leaves the original intact.

### 9.3 Hardware and system measures

- eMMC write reliability enabled for the data partition, configured once in production (`platforms-and-boot.md` section 7.1).
- A power-fail signal from the supply to a GPIO (as a `gpio-keys` event or a monitored line) gives software time to stop writing; size the hold-up so the eMMC completes its current operation (`embedded-firmware/references/persistence-and-power-fail.md` section 10 for capacitor sizing).
- Mount the data partition `noatime`; consider `errors=remount-ro` so corruption is noticed rather than spread (common practice).
- Test on real hardware with a relay that cuts power at random times during heavy writes and during updates, for hundreds to thousands of cycles (common practice); after each cycle record boot success, `fsck` findings and data integrity.

## 10. Factory reset

- **Keep:** the factory partition (serial, MAC addresses, keys, calibration, per-unit default credentials) and the currently installed, working OS slot. Factory reset is not a downgrade.
- **Wipe:** the data partition (configuration, networks, logs, application state), recreated on next boot with defaults.
- **Trigger:** a key held during power-up read by U-Boot or the initramfs (works even when userspace is broken), a long press handled by a service (`gpio-keys` event `KEY_RESTART` in the carrier tree example), or a command in the service UI with confirmation.
- **Implement:** set a flag (`fw_setenv factory_reset 1` or a file on `/factory`-independent storage), reboot, and have an early boot service (before `/data` is mounted) run `mkfs` on the data partition, clear the flag and continue. Make the operation idempotent so a power cut during reset simply repeats it.
- **Test:** reset from a corrupted data partition, reset with a full data partition, power cut during reset.

## Sources

- systemd.service(5), https://man7.org/linux/man-pages/man5/systemd.service.5.html : Type=notify, WatchdogSec, Restart values, RestartSec, RestartSteps, NotifyAccess.
- systemd.unit(5), https://man7.org/linux/man-pages/man5/systemd.unit.5.html : StartLimitIntervalSec, StartLimitBurst, StartLimitAction, FailureAction.
- systemd-system.conf(5), https://man7.org/linux/man-pages/man5/systemd-system.conf.5.html : RuntimeWatchdogSec, RebootWatchdogSec, KExecWatchdogSec, WatchdogDevice, RuntimeWatchdogPreSec.
- kernel-command-line(7), https://man7.org/linux/man-pages/man7/kernel-command-line.7.html : systemd.volatile values, systemd.watchdog_device.
- journald.conf(5), https://man7.org/linux/man-pages/man5/journald.conf.5.html : Storage values and defaults, size limits, sync interval, rate limits.
- chrony.conf(5) 4.6, https://chrony-project.org/doc/4.6/chrony.conf.html : makestep, rtcsync, rtcfile, rtcautotrim, Linux 11-minute mode.
- Linux kernel Kconfig help, `drivers/watchdog/Kconfig` (Ubuntu linux-headers 6.17.0-19): WATCHDOG_NOWAYOUT.
- RAUC basics, https://rauc.readthedocs.io/en/latest/basic.html : bundles, mandatory signing, slots, mark-good, streaming requirements.
- RAUC reference, https://rauc.readthedocs.io/en/latest/reference.html : system.conf keys, bootloader values, bundle formats, manifest keys.
- RAUC integration, https://rauc.readthedocs.io/en/latest/integration.html : U-Boot variables, fw_env.config, boot script template.
- RAUC releases, https://github.com/rauc/rauc/releases : latest release v1.15.2.
- SWUpdate overview, https://sbabic.github.io/swupdate/overview.html : single and double copy, bootloaders, recovery_status.
- SWUpdate signed images, https://sbabic.github.io/swupdate/signed_images.html : signed sw-description, algorithms, sha256 per image, CONFIG_SIGNED_IMAGES, openssl commands.
- Mender introduction, https://docs.mender.io/overview/introduction : client/server, A/B with rollback and commit, Update Modules, standalone mode.
- OSTree introduction, https://ostreedev.github.io/ostree/introduction/ : atomic upgrades, hard-linked deployments, /etc merge, shared /var.
- KernelNewbies Linux 6.12, https://kernelnewbies.org/Linux_6.12 : PREEMPT_RT merge and release date.
- Phoronix, Linux 7.1 ARM RT, https://phoronix.com/news/Linux-7.1-ARM-RT : 32-bit ARM RT in 7.1, LoongArch in 6.13 (news source, cross-checked against the Kconfig files below).
- Linux kernel `arch/*/Kconfig` (Ubuntu linux-headers 6.17.0-19, and mainline https://raw.githubusercontent.com/torvalds/linux/master/arch/arm/Kconfig): `select ARCH_SUPPORTS_RT` per architecture.
- Kernel docs, real-time kernel configuration, https://docs.kernel.org/core-api/real-time/kernel-configuration.html : recommended options.
- Kernel docs, porting an architecture to PREEMPT_RT, https://docs.kernel.org/core-api/real-time/architecture-porting.html : requirements, NBCON consoles.
- Linux Foundation real-time wiki, cyclictest, https://wiki.linuxfoundation.org/realtime/documentation/howto/tools/cyclictest/start : suggested invocation, histogram, caution on maxima.
- Kernel docs, rtla timerlat, https://docs.kernel.org/tools/rtla/rtla-timerlat.html : modes and purpose.
- Linux MTD UBIFS FAQ, http://www.linux-mtd.infradead.org/faq/ubifs.html : power-cut behaviour, fsync, write-sync-rename.
