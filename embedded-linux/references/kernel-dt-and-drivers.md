# Kernel, device tree and drivers

Use this file to describe a carrier board in device tree, write and test overlays, set pin multiplexing, manage the kernel configuration with fragments, build an out-of-tree module, structure a platform driver, pick the kernel subsystem that already does the job, and reach GPIO, I2C and SPI from userspace without deprecated interfaces. It ends with kernel debugging tools. Elsewhere: SoC and boot chain in `embedded-linux/references/platforms-and-boot.md`; where fragments and device trees live in Yocto and Buildroot in `embedded-linux/references/build-systems.md`; systemd services that use these interfaces in `embedded-linux/references/userspace-and-updates.md`; the buildable example in `embedded-linux/examples/hello-module/`; bus electrical design (pull-ups, level shifting) in `electronics-fundamentals/references/digital-interfaces.md`; the parts themselves in `peripherals/references/*.md`.

## Quick rules

- Describe hardware, not configuration: the device tree says what is connected where; policy (which LED blinks when) belongs in userspace or in a default trigger at most.
- Reuse existing bindings and compatibles. Search `Documentation/devicetree/bindings/` and `drivers/` for the part number before writing anything.
- Your carrier `.dts` includes the SoM vendor's `.dtsi` and only adds, enables, disables or overrides; never copy the SoM file.
- Every pin the carrier uses gets a pinctrl group; every controller you do not use gets `status = "disabled"`.
- Name GPIO lines with `gpio-line-names` so userspace asks for "relay-1", not "gpiochip3 line 12".
- Compile overlays with `dtc -@`; build base trees with symbols (`-@`, Buildroot `BR2_LINUX_KERNEL_DTB_OVERLAY_SUPPORT`) if overlays will target labels. Test merges on the host with `fdtoverlay`.
- Validate trees with `make dtbs_check` (dt-schema) in the kernel tree before every release.
- Keep kernel configuration as a vendor defconfig plus small, commented fragments; check the result in `/proc/config.gz` on the target.
- Loadable modules need `CONFIG_MODULES=y`. With `CONFIG_MODULES` off, Kconfig turns every `=m` into `=y` and Kbuild refuses external modules.
- Write drivers bound by `compatible`, use `devm_*` resources and `dev_err_probe()`, and let `-EPROBE_DEFER` happen.
- Expose hardware through LEDs, input, IIO, hwmon, RTC, nvmem, PWM, watchdog or GPIO chips; a custom ioctl is the last resort.
- Userspace GPIO goes through `/dev/gpiochipN` with libgpiod v2. `/sys/class/gpio` is deprecated.
- A GPIO line requested from userspace returns to its default when the requesting process exits; long-lived outputs belong to a daemon or a kernel driver.
- `compatible = "spidev"` no longer binds; use a real compatible from the spidev driver's table or `driver_override`.
- Debug with `dmesg`, `/sys/kernel/debug/devices_deferred`, the live tree in `/proc/device-tree`, dynamic debug and ftrace before adding printks.

## 1. Device tree basics

A device tree source (`.dts`, includes `.dtsi`) is compiled by `dtc` into a flattened blob (`.dtb`) that the bootloader passes to the kernel.

| Element | Meaning | Example |
|---|---|---|
| node | a device or bus, `name@unit-address` | `rtc@51` |
| `compatible` | most specific first; drivers match on it | `"nxp,pcf85063a"` |
| `reg` | address on the parent bus; format from the parent's `#address-cells` / `#size-cells` | `reg = <0x51>;` |
| `status` | `"okay"` or `"disabled"` | |
| label and phandle | `label: node` defines, `&label` references | `led-gpios = <&gpio5 5 GPIO_ACTIVE_HIGH>;` |
| `#gpio-cells`, `#interrupt-cells`, `#clock-cells` | how many cells a reference to this provider takes | `#gpio-cells = <2>;` (line, flags) |
| `interrupts` / `interrupts-extended` | interrupt line and trigger | `interrupts-extended = <&gpio1 10 IRQ_TYPE_LEVEL_LOW>;` |
| `*-supply` | regulator for a device rail | `vref-supply = <&reg_3v3>;` |
| `pinctrl-names`, `pinctrl-0` | pin states applied when the driver probes | `"default"`, `"sleep"` |

Bindings: the rules for each compatible are YAML schemas under `Documentation/devicetree/bindings/`. Vendor prefixes (`nxp,`, `ti,`, `st,`) are registered in `vendor-prefixes.yaml`; a product's own prefix needs registering before upstreaming. `make dtbs_check` validates your tree against all schemas (needs the `dtschema` Python package).

Include files and macros (`#include <dt-bindings/gpio/gpio.h>`) need the C preprocessor; the kernel build runs it for you. A standalone `dtc` call does not, so standalone overlays use numbers (`0` for `GPIO_ACTIVE_HIGH`, `1` for `GPIO_ACTIVE_LOW`) or are preprocessed first.

## 2. A carrier-board .dts on top of a SoM .dtsi

Example for a hypothetical i.MX 8M Plus SoM: status LED, factory-reset key, EEPROM and RTC on I2C3, an SPI ADC, named GPIO lines, unused UART disabled. Pad macro names come from the kernel's `imx8mp-pinfunc.h` and the I2C pad value is the one NXP's EVK tree uses; check every pad and value against your SoM's pin table and dtsi. The snippet was preprocessed with `cpp` and compiled with dtc 1.7.0 against a stub SoM dtsi, and the overlay in section 3 merged onto it with `fdtoverlay`; that checks syntax and references, not the pad settings.

```dts
// SPDX-License-Identifier: (GPL-2.0+ OR MIT)
/dts-v1/;

#include <dt-bindings/gpio/gpio.h>
#include <dt-bindings/input/input.h>
#include <dt-bindings/leds/common.h>
#include "imx8mp-vendor-som.dtsi"	/* SoM vendor file: CPU, DDR, PMIC, eMMC, Ethernet PHY */

/ {
	model = "ACME Gateway rev B";
	compatible = "acme,imx8mp-gw", "vendor,imx8mp-som", "fsl,imx8mp";

	reg_3v3_adc: regulator-3v3-adc {
		compatible = "regulator-fixed";
		regulator-name = "3V3_ADC";
		regulator-min-microvolt = <3300000>;
		regulator-max-microvolt = <3300000>;
	};

	leds {
		compatible = "gpio-leds";
		pinctrl-names = "default";
		pinctrl-0 = <&pinctrl_leds>;

		led-0 {
			function = LED_FUNCTION_STATUS;
			color = <LED_COLOR_ID_GREEN>;
			gpios = <&gpio5 5 GPIO_ACTIVE_HIGH>;
			default-state = "off";
		};
	};

	gpio-keys {
		compatible = "gpio-keys";
		pinctrl-names = "default";
		pinctrl-0 = <&pinctrl_keys>;

		key-factory-reset {
			label = "factory-reset";
			gpios = <&gpio5 6 GPIO_ACTIVE_LOW>;
			linux,code = <KEY_RESTART>;
			debounce-interval = <20>;
		};
	};
};

&i2c3 {
	clock-frequency = <100000>;
	pinctrl-names = "default";
	pinctrl-0 = <&pinctrl_i2c3>;
	status = "okay";

	eeprom@50 {
		compatible = "atmel,24c02";	/* at24 driver, appears as nvmem */
		reg = <0x50>;
		pagesize = <8>;
		read-only;
	};

	rtc@51 {
		compatible = "nxp,pcf85063a";
		reg = <0x51>;
	};
};

&ecspi2 {
	pinctrl-names = "default";
	pinctrl-0 = <&pinctrl_ecspi2>;
	cs-gpios = <&gpio5 13 GPIO_ACTIVE_LOW>;
	status = "okay";

	adc@0 {
		compatible = "microchip,mcp3208";	/* IIO driver mcp320x */
		reg = <0>;
		spi-max-frequency = <1000000>;
		vref-supply = <&reg_3v3_adc>;
	};
};

&gpio5 {
	gpio-line-names = "", "", "", "", "",
			  "led-status", "key-factory-reset";
};

&uart3 {
	status = "disabled";
};

&iomuxc {
	pinctrl_i2c3: i2c3grp {
		fsl,pins = <
			MX8MP_IOMUXC_I2C3_SCL__I2C3_SCL		0x400001c2
			MX8MP_IOMUXC_I2C3_SDA__I2C3_SDA		0x400001c2
		>;
	};

	pinctrl_leds: ledsgrp {
		fsl,pins = <
			MX8MP_IOMUXC_SPDIF_EXT_CLK__GPIO5_IO05	0x19	/* pad value: placeholder */
		>;
	};

	pinctrl_keys: keysgrp {
		fsl,pins = <
			MX8MP_IOMUXC_ECSPI1_SCLK__GPIO5_IO06	0x1c0	/* pad value: placeholder */
		>;
	};

	pinctrl_ecspi2: ecspi2grp {
		fsl,pins = <
			/* SCLK, MOSI, MISO and the chip-select GPIO from the SoM pin table */
		>;
	};
};
```

Checklist for the carrier tree:

1. `model` and a product `compatible` first in the root `compatible` list, then the SoM's, then the SoC's.
2. Every bus device has the right `reg`, interrupt, supply and reset lines.
3. Fixed regulators for carrier rails that drivers reference (`*-supply`); without them, drivers that require a supply defer probing or use a dummy regulator.
4. Pull resistors on the PCB define output levels during reset and boot; pinctrl settings apply only once the driver probes. Do not rely on `gpio-hog` or pinctrl to keep a relay off during U-Boot.
5. Disable what is not connected (`status = "disabled"`), or the driver probes, fails and wastes boot time.
6. `dtbs_check` clean, and the tree decompiled from the target (`dtc -I fs /proc/device-tree`) matches expectations.

## 3. Overlays

An overlay is a fragment applied to a base tree: for add-on boards, product variants and options.

```dts
/dts-v1/;
/plugin/;

&i2c3 {				/* target by label: needs a base tree built with -@ */
	#address-cells = <1>;
	#size-cells = <0>;

	temp@48 {
		compatible = "ti,tmp102";
		reg = <0x48>;
	};
};

&{/} {				/* target by path: works without base symbols */
	hello {
		compatible = "boulder,hello";
	};
};
```

The kernel overlay notes prefer targeting by label because the overlay then fits any base tree with that label; target by path when the base tree was built without `-@`. The older explicit form (`fragment@0 { target = <&i2c3>; __overlay__ { ... }; };`) is what Raspberry Pi's overlays use and what `examples/hello-module/hello-overlay.dts` shows.

Compile and test on the host:

```sh
dtc -@ -I dts -O dtb -o temp.dtbo temp-overlay.dts
fdtoverlay -i base.dtb -o merged.dtb temp.dtbo   # fails if a label or path is missing
dtc -I dtb -O dts merged.dtb | less                # inspect the result
fdtget merged.dtb /hello compatible
```

The example's README shows this with a stub base tree: the overlay's `&gpio` reference became a `__fixups__` entry and resolved to the base tree's GPIO controller phandle.

Applying overlays:

| Where | How |
|---|---|
| U-Boot | `fdt addr ${fdt_addr_r}; fdt resize 8192; load mmc 0:2 ${loadaddr} /boot/overlays/x.dtbo; fdt apply ${loadaddr}`; or FIT image configurations that list base and overlays |
| Raspberry Pi firmware | `dtoverlay=name,param=value` in `config.txt`; overlay files in `/boot/firmware/overlays/`; parameters defined in the overlay's `__overrides__` node (for example `<&led>,"gpios:4"` writes the 32-bit cell at byte offset 4, as in Raspberry Pi's gpio-led overlay) |
| Raspberry Pi at runtime | `sudo dtoverlay name param=value`, `dtoverlay -l` to list, `dtoverlay -r name` to remove (`-r` alone removes the last one). The `dtoverlay` tool mounts configfs at `/sys/kernel/config` and stops with "incompatible kernel" when the overlay folder is missing; the interface is `CONFIG_OF_CONFIGFS` (`drivers/of/configfs.c`) in the Raspberry Pi kernel, an option absent from the 6.17 kernel's `drivers/of/Kconfig` |
| Mainline kernel | no general userspace interface; drivers can apply overlays with `of_overlay_fdt_apply()` and remove them with `of_overlay_remove()` |

Prefer applying overlays in the bootloader: drivers then see one consistent tree at boot.

## 4. Pin control

- Each pin has a multiplexer function and electrical settings (pull, drive strength, slew, input enable). On i.MX these are `fsl,pins` entries: pad macro plus a pad-control value; on STM32MP `pinmux = <STM32_PINMUX('A', 5, AF5)>` with `bias-*` and `drive-*` properties; on Raspberry Pi `brcm,pins`, `brcm,function`, `brcm,pull` (legacy) or generic `pins` / `function` / `bias-*`.
- A device gets `pinctrl-names = "default"` (and optionally `"sleep"`, `"idle"`); the driver core applies `default` before probe.
- Conflicts (two devices claiming the same pin) show up in `dmesg` and in `/sys/kernel/debug/pinctrl/*/pinmux-pins`.
- GPIO lines used by drivers (LEDs, keys, resets, chip selects) still need their pin muxed to GPIO in some group, usually the consumer's own `pinctrl-0`.

## 5. Kernel configuration

### 5.1 Layout

- Start from the SoC vendor's defconfig or the SoM BSP's configuration.
- Keep product changes in fragments: small files of `CONFIG_FOO=y` / `# CONFIG_BAR is not set`, grouped by purpose (hardware, filesystems, security, debug), each line commented with why.
- Merge: Yocto `.cfg` in `SRC_URI`, Buildroot `BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES`, plain kernel `scripts/kconfig/merge_config.sh` (it warns about overridden values and about requested values that did not end up in the result because of missing dependencies; `-m` merges only, `-y` makes built-in win over module, `-s` fails if a fragment redefines a value).
- Verify on the target: `CONFIG_IKCONFIG=y` and `CONFIG_IKCONFIG_PROC=y` expose `/proc/config.gz`; `zcat /proc/config.gz | grep WATCHDOG`.

### 5.2 A product fragment (example)

```text
# product.cfg - ACME gateway additions on top of the BSP defconfig
# Loadable modules, signed: the product ships out-of-tree drivers as .ko files
CONFIG_MODULES=y
CONFIG_MODULE_SIG=y
CONFIG_MODULE_SIG_FORCE=y
CONFIG_MODULE_SIG_ALL=y
CONFIG_MODULE_SIG_SHA512=y
# Watchdog cannot be stopped once opened (systemd owns /dev/watchdog0)
CONFIG_WATCHDOG=y
CONFIG_WATCHDOG_NOWAYOUT=y
# Read-only root with overlay and verity
CONFIG_OVERLAY_FS=y
CONFIG_SQUASHFS=y
CONFIG_DM_VERITY=y
# GPIO only through the character device
CONFIG_GPIO_CDEV=y
# CONFIG_GPIO_SYSFS is not set
# Runtime introspection
CONFIG_IKCONFIG=y
CONFIG_IKCONFIG_PROC=y
CONFIG_DYNAMIC_DEBUG=y
```

### 5.3 CONFIG_MODULES and module signing (correction)

One external skill's kernel config fragment disabled `CONFIG_MODULES` while its own example was a loadable module. That combination cannot work:

- With `CONFIG_MODULES` off, the kernel has no module loader, so `insmod` and `modprobe` fail.
- Kbuild refuses to build external modules against such a kernel; the top-level kernel Makefile (6.17) prints `*** The present kernel disabled CONFIG_MODULES.` and `*** You cannot build or install external modules.`
- Kconfig treats every tristate symbol as boolean when modules are off and promotes each `=m` to `=y` (`scripts/kconfig/symbol.c`), so the kernel silently grows by every driver that was a module.
- When `CONFIG_MODULE_SIG_FORCE=y`, the kernel rejects unsigned modules and modules signed with an unknown key (Kconfig help); without `FORCE`, an unsigned module only taints the kernel. `CONFIG_MODULE_SIG_ALL=y` signs in-tree modules during `make modules_install`; an out-of-tree module must be signed with the same key (`scripts/sign-file`) or with a key in the kernel's trusted keyring. The Kconfig help also notes that lockdown (`CONFIG_SECURITY_LOCKDOWN_LSM`) is only meaningful with module signature checking.
- Disabling `CONFIG_MODULES` is a valid hardening choice (no runtime code loading) when every driver the product needs is built in (`=y`) and no out-of-tree `.ko` is planned. Decide it per product and keep the example and the fragment consistent.

## 6. Out-of-tree modules

### 6.1 Files

`Kbuild` (kbuild reads it in preference to `Makefile`):

```make
obj-m := hello.o
# multi-file module: obj-m := acme.o  and  acme-y := core.o io.o
```

`Makefile` (wrapper that calls the kernel build system):

```make
KDIR ?= /lib/modules/$(shell uname -r)/build
modules:
	$(MAKE) -C $(KDIR) M=$(CURDIR) modules
clean:
	$(MAKE) -C $(KDIR) M=$(CURDIR) clean
```

### 6.2 Building

- Native: `make -C /lib/modules/$(uname -r)/build M=$PWD modules`.
- Against a header package or prepared tree: `make -C /usr/src/linux-headers-<ver> M=$PWD modules`. A source tree needs a matching `.config` and `make modules_prepare`; module versioning (`Module.symvers`) needs a full kernel build.
- Cross: `make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- -C <target kernel build dir> M=$PWD modules`. The build directory must be configured for the target kernel exactly; a module built against another configuration or version fails to load ("invalid module format" or "disagrees about version of symbol").
- Since Linux 6.13, `make -f <kdir>/Makefile M=$PWD` works without changing directory, and `MO=<dir>` puts output in a separate directory (kbuild modules documentation).
- Install: `make -C <kdir> M=$PWD modules_install INSTALL_MOD_PATH=<rootfs>` puts the module under `lib/modules/<release>/updates/` (rename with `INSTALL_MOD_DIR=`), then run `depmod` for that release so udev autoloads it by its `of:` alias.
- In Yocto, write a recipe that inherits `module`; in Buildroot use the `kernel-module` package infrastructure. Both build against the image's kernel and install correctly. Avoid DKMS on embedded targets: the target has no compiler.

### 6.3 Verified build of the bundled example

`examples/hello-module/` built without warnings (also with `W=1`) against Ubuntu `linux-headers-6.17.0-19-generic` and `linux-headers-6.8.0-31-generic` with GCC 13.3, and `modinfo` shows the alias `of:N*T*Cboulder,hello` and both parameters. Exact commands and output are in its README.

## 7. Writing a driver

### 7.1 Shape of a platform driver

```c
static const struct of_device_id acme_of_match[] = {
	{ .compatible = "acme,relay-board" },
	{ }
};
MODULE_DEVICE_TABLE(of, acme_of_match);		/* generates the modalias for autoloading */

static int acme_probe(struct platform_device *pdev)
{
	struct device *dev = &pdev->dev;
	struct acme *priv = devm_kzalloc(dev, sizeof(*priv), GFP_KERNEL);
	if (!priv)
		return -ENOMEM;
	priv->en = devm_gpiod_get(dev, "enable", GPIOD_OUT_LOW);	/* enable-gpios */
	if (IS_ERR(priv->en))
		return dev_err_probe(dev, PTR_ERR(priv->en), "enable GPIO\n");
	/* register with a subsystem here (LED, IIO, hwmon, gpio_chip...) */
	return 0;
}

static struct platform_driver acme_driver = {
	.probe = acme_probe,
	.driver = { .name = "acme-relay", .of_match_table = acme_of_match },
};
module_platform_driver(acme_driver);
MODULE_LICENSE("GPL");
```

Rules:

- **Bind by `compatible`**, not by module parameters with addresses. For I2C and SPI parts, write an `i2c_driver` / `spi_driver` with the same of_match pattern.
- **Read properties with `device_property_read_*()`** (works for DT and ACPI) rather than raw `of_*` calls.
- **Use `devm_*`** for memory, GPIOs, clocks, regulators, IRQs and registrations so error paths and unbind release everything in reverse order. For registrations without a devm variant (`misc_register`), add the cleanup with `devm_add_action_or_reset()`; the example does this, which also avoids the `.remove` prototype change in Linux 6.11 (it now returns `void`).
- **Return `-EPROBE_DEFER`** when a supplier (GPIO controller, regulator, clock) is not ready; `dev_err_probe()` stays quiet for deferral and records the reason in `/sys/kernel/debug/devices_deferred`.
- **Request outputs in a defined state** (`GPIOD_OUT_LOW` means logical inactive; `GPIO_ACTIVE_LOW` in the tree inverts the physical level).
- **Use `_cansleep` GPIO calls** in process context; I2C expanders sleep.
- **Lifetime:** if userspace can hold a file open after unbind, either reference-count the private data or set `.suppress_bind_attrs = true` and rely on `.owner = THIS_MODULE` to block module removal while files are open (the example's choice).
- **Locking:** one mutex per device for state shared between file operations, sysfs and work items; no sleeping in IRQ handlers (use threaded IRQs, `devm_request_threaded_irq`).
- **License:** `MODULE_LICENSE("GPL")`; a non-GPL module cannot use GPL-only symbols and taints the kernel.

### 7.2 When a char or misc device is right

A misc device (`misc_register`, dynamic minor, `/dev/<name>`) suits a single, product-specific stream with no matching subsystem: a firmware download channel to a companion MCU, a custom FPGA mailbox. Use `simple_read_from_buffer()` / `simple_write_to_buffer()` for small buffers, validate every user input (`kstrto*_from_user()`), and document the interface. If the data is a sensor reading, a key, an LED or a GPIO, use the subsystem instead (section 8).

## 8. Use a subsystem instead of a custom interface

| Hardware | Subsystem and driver | Userspace sees | Why it is better than an ioctl |
|---|---|---|---|
| LEDs | LED class (`gpio-leds`, `pwm-leds`, I2C LED drivers) | `/sys/class/leds/<name>/brightness`, `trigger` | triggers (heartbeat, netdev, disk) without code |
| Buttons, switches | input (`gpio-keys`) | `/dev/input/eventN`, `evtest`, libinput | debounce, wake-up source, standard key codes |
| ADC, IMU, light, pressure | IIO | `/sys/bus/iio/devices/iio:deviceN/in_voltage0_raw`, `_scale`; buffered capture with triggers | scaling, timestamps, buffers, libiio |
| Temperature, voltage, fan | hwmon | `/sys/class/hwmon/hwmonN/temp1_input` (millidegrees) | `sensors`, thermal zones, monitoring tools |
| RTC | RTC class | `/dev/rtc0`, `hwclock`, chrony | system time at boot, alarms |
| EEPROM, OTP, eFuse | nvmem (`at24`) | `/sys/bus/nvmem/devices/<dev>/nvmem`; cells referenced from DT (MAC address) | other drivers read cells (Ethernet MAC from EEPROM) |
| PWM | PWM class | `/sys/class/pwm/pwmchipN/` | shared with LED, fan and backlight drivers |
| Watchdog | watchdog core | `/dev/watchdog0`, systemd `RuntimeWatchdogSec=` | one standard owner |
| GPIO expander | gpio_chip (`pca953x`, `mcp23s08`) | new `/dev/gpiochipN`; usable by `gpio-leds`, `gpio-keys` | everything above works on expander pins |
| Serial-attached device | serdev | driver owns the UART; no userspace tty races | Bluetooth, GNSS, MCU links bound in DT |
| CAN | SocketCAN | `can0`, `ip link`, `candump` | standard tools and libraries |
| Display | DRM / KMS (panel and bridge drivers) | `/dev/dri/card0` | GPU stacks, Wayland, Qt |
| Relays, solenoids | GPIO (`gpio-line-names`) driven by a daemon, or `gpio-leds` | named lines | no driver needed |

## 9. GPIO from userspace: libgpiod v2

### 9.1 Why not sysfs

The kernel's Kconfig help for `GPIO_SYSFS` reads: "This ABI is deprecated. If you want to use GPIO from userspace, use the character device /dev/gpiochipN with the appropriate ioctl() operations instead." Version 1 of the character-device ABI (`GPIO_CDEV_V1`) is deprecated too; libgpiod 2.x uses ABI v2. The character device adds what sysfs lacks: atomic multi-line requests, bias (pull-up / pull-down), drive mode (open drain), debounce, edge events with timestamps, and automatic release when the process exits.

### 9.2 Versions in distributions

| Distribution | libgpiod / gpiod tools | Syntax |
|---|---|---|
| Ubuntu 24.04 (noble) | 1.6.3 | v1: `gpioset gpiochip0 17=1` |
| Debian 13 (trixie), Raspberry Pi OS based on it | 2.2.1 | v2 (below) |
| Yocto, Buildroot | the version in the layer / package (2.x in current releases, check) | |

Upstream releases: 2.0 broke compatibility with 1.6, made tools line-name oriented, dropped `gpiofind`, added Rust bindings; 2.1 added `gpiod_line_request_get_chip_name()` and idle timeouts; 2.2 added GObject bindings and a D-Bus daemon with a command-line client; 2.3 moved to Meson and added the `libgpiotools` helper library.

### 9.3 v2 command-line tools

```sh
gpiodetect                                # list chips
gpioinfo                                  # all lines with names, consumers, direction
gpioget relay-1                           # read a line by name (from gpio-line-names)
gpioget -c gpiochip0 17                   # read by chip and offset
gpioset relay-1=1                         # set and hold until killed (v2 default)
gpioset -z relay-1=1                      # set, then daemonize to keep holding the line
gpioset -t 500ms,500ms led-status=1       # toggle with the given periods
gpioset -b pull-up -d open-drain line=0   # bias and drive options
gpiomon -e falling -p 20ms -n 1 key-factory-reset   # one falling edge, 20 ms debounce
```

Options above are from the Debian trixie (2.2.1) manual pages for `gpioset`, `gpioget` and `gpiomon`. `gpioset` / `gpioget`: `-c` chip, `-t` toggle, `-z` daemonize, `-p` hold period, `-l` active low, `-b` bias, `-d` drive. `gpiomon`: `-e` edges (`rising`, `falling`, `both`, default both), `-p` debounce period (not a hold period here), `-n` exit after that many events, `-b` bias, `-l` active low, `-E` event clock, `-F` output format, `-q` quiet; periods are in milliseconds unless a unit is given.

The v1 manual states the key behaviour that still holds: "the state of a GPIO line controlled over the character device reverts to default when the last process referencing the file descriptor representing the device file exits". Running `gpioset` from a script and expecting the line to stay set after it exits is wrong; keep the request open in a daemon, or let a kernel driver (`gpio-leds`, a custom driver) own the line.

### 9.4 Python (libgpiod v2 bindings)

```python
#!/usr/bin/env python3
"""Drive a relay and watch a key with libgpiod v2 (package python3-libgpiod 2.x or pip 'gpiod')."""
from datetime import timedelta

import gpiod
from gpiod.line import Bias, Direction, Edge, Value

CHIP = "/dev/gpiochip4"          # find with gpiodetect / gpioinfo
RELAY, KEY = 12, 13              # offsets; or look up by name

with gpiod.request_lines(
    CHIP,
    consumer="acme-io",
    config={
        RELAY: gpiod.LineSettings(direction=Direction.OUTPUT,
                                  output_value=Value.INACTIVE),
        KEY: gpiod.LineSettings(edge_detection=Edge.FALLING,
                                bias=Bias.PULL_UP,
                                debounce_period=timedelta(milliseconds=20)),
    },
) as req:
    while True:
        for ev in req.read_edge_events():          # blocks until an edge arrives
            on = req.get_value(RELAY) == Value.INACTIVE
            req.set_value(RELAY, Value.ACTIVE if on else Value.INACTIVE)
            print(f"key edge #{ev.line_seqno}: relay {'on' if on else 'off'}")
```

The request (and the relay output) lasts as long as the `with` block; run it as a systemd service with `Restart=on-failure` and decide what level the line should have when the service is down (hardware pull resistor, section 2).

## 10. I2C and SPI from userspace

### 10.1 I2C

- `i2c-tools`: `i2cdetect -l` lists buses; `i2cdetect -y 1` scans bus 1; `i2cget -y 1 0x51 0x02`, `i2cset`, `i2cdump`, and `i2ctransfer -y 1 w1@0x50 0x00 r8` for combined write-read transactions.
- `i2cdetect` probes addresses with writes or reads; some parts misbehave when probed (common practice: avoid scanning production buses with unknown devices; use `-r` or `-q` per the man page).
- Addresses claimed by a kernel driver show as `UU`; use the driver's sysfs or character interface instead of poking registers behind its back.
- Python: `smbus2` or `periphery` (common practice).
- Userspace access needs `CONFIG_I2C_CHARDEV` (`/dev/i2c-N`).

### 10.2 SPI

- `spidev` gives `/dev/spidevB.C` (major 153, dynamic minor, created by udev / mdev).
- Binding in DT with `compatible = "spidev"` is no longer supported: the driver prints an error and fails to probe. Use a real device compatible listed in the spidev driver's `spidev_dt_ids[]` table, or bind at runtime:

```sh
echo spidev > /sys/bus/spi/devices/spi1.0/driver_override
echo spi1.0 > /sys/bus/spi/drivers/spidev/bind
```

- A device that has a kernel driver (ADC, display, flash) should use it; spidev suits devices with no driver and low data rates, and test fixtures.
- Python: `spidev` module; C: `ioctl(SPI_IOC_MESSAGE(n))` with `struct spi_ioc_transfer`.

## 11. Debugging

| Symptom | Look at |
|---|---|
| Device missing | `dmesg | grep -i <driver>`; `ls /sys/bus/platform/devices/`; is the node `okay` in `/proc/device-tree`? |
| Driver never probes | `cat /sys/kernel/debug/devices_deferred` (waiting suppliers); `/sys/bus/platform/drivers/<name>/`; modalias: `cat /sys/bus/platform/devices/<dev>/modalias` against `modinfo -F alias` |
| Wrong pins | `/sys/kernel/debug/pinctrl/*/pinmux-pins` and `pinconf-pins`; `gpioinfo` consumers |
| Tree not what you think | `dtc -I fs -O dts /proc/device-tree > live.dts` (or `/sys/firmware/devicetree/base`) |
| Need driver debug messages | `CONFIG_DYNAMIC_DEBUG`: `echo 'module hello +pfl' > /proc/dynamic_debug/control` (or under `/sys/kernel/debug/dynamic_debug/control`); at boot `hello.dyndbg="+p"`; at load `modprobe hello dyndbg==pmf`. Flags: `p` print, `f` function, `l` line, `m` module, `t` thread, `s` source file, `d` call trace. Raise the console level (`loglevel=` or `ignore_loglevel`) if messages do not show |
| Timing, who calls what | ftrace in `/sys/kernel/tracing`: `echo function_graph > current_tracer`, `set_ftrace_filter`, `trace-cmd record -p function_graph -g <func>` |
| Early boot crash | `earlycon` on the kernel command line, U-Boot `bdinfo`, JTAG with OpenOCD |
| Oops in your module | decode with `scripts/decode_stacktrace.sh vmlinux < oops.txt` using the exact build; `addr2line -e hello.ko <offset>` |

## Sources

- Linux kernel Kconfig help (Ubuntu linux-headers 6.17.0-19 package): `drivers/gpio/Kconfig` (GPIO_SYSFS deprecation, GPIO_CDEV_V1), `kernel/module/Kconfig` (MODULES, MODULE_SIG, MODULE_SIG_FORCE, MODULE_SIG_ALL), `drivers/watchdog/Kconfig` (WATCHDOG_NOWAYOUT), `init/Kconfig` (IKCONFIG_PROC): option semantics.
- Linux kernel top-level `Makefile` and `scripts/kconfig/symbol.c` (same package): external module error with CONFIG_MODULES off; tristate-to-boolean promotion of `m` to `y`.
- Linux kernel `scripts/kconfig/merge_config.sh` (same package): fragment merge options and warnings.
- Kernel docs, building external modules, https://docs.kernel.org/kbuild/modules.html : M=, Kbuild precedence, modules_prepare, install paths, -f and MO=.
- Kernel docs, device tree overlay notes, https://docs.kernel.org/devicetree/overlay-notes.html : of_overlay_fdt_apply, target by label or path.
- Kernel docs, spidev, https://docs.kernel.org/spi/spidev.html : "spidev" compatible unsupported, spidev_dt_ids, driver_override, device nodes.
- Kernel docs, dynamic debug, https://docs.kernel.org/admin-guide/dynamic-debug-howto.html : control file, boot and modprobe parameters, flags.
- libgpiod NEWS, https://raw.githubusercontent.com/brgl/libgpiod/master/NEWS : 2.0 to 2.3 changes.
- libgpiod Python examples, https://raw.githubusercontent.com/brgl/libgpiod/master/bindings/python/examples/toggle_line_value.py and watch_line_value.py : v2 Python API (request_lines, LineSettings, edge events); the example above is written fresh.
- libgpiod documentation, https://libgpiod.readthedocs.io/en/latest/ : API conventions.
- Debian manual pages gpioset(1) and gpioget(1), trixie, https://manpages.debian.org/trixie/gpiod/gpioset.1.en.html and https://manpages.debian.org/trixie/gpiod/gpioget.1.en.html : v2 synopsis and options, Debian 13 version 2.2.1.
- Debian manual page gpiomon(1), trixie, https://manpages.debian.org/trixie/gpiod/gpiomon.1.en.html : edge, debounce, event-count and output options.
- Raspberry Pi utils, dtmerge / dtoverlay README and man page, https://raw.githubusercontent.com/raspberrypi/utils/master/dtmerge/README.md and https://raw.githubusercontent.com/raspberrypi/utils/master/dtmerge/dtoverlay.1 : dtoverlay options (-l, -r, -R, -a, -D).
- Raspberry Pi utils, dtoverlay source, https://raw.githubusercontent.com/raspberrypi/utils/master/dtmerge/dtoverlay_main.c : configfs mount at /sys/kernel/config, incompatible-kernel error.
- Raspberry Pi kernel, `drivers/of/Kconfig` and `drivers/of/configfs.c`, https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/drivers/of/Kconfig and https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/drivers/of/configfs.c : OF_CONFIGFS overlay interface.
- Linux kernel `drivers/of/Kconfig` (Ubuntu linux-headers 6.17.0-19 package, read in this sandbox): no OF_CONFIGFS option.
- Ubuntu 24.04 package `gpiod` 1.6.3, `gpioset --help` (run in this sandbox): v1 syntax and the revert-on-exit note.
- Raspberry Pi kernel, gpio-led overlay, https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/arch/arm/boot/dts/overlays/gpio-led-overlay.dts : fragment syntax, `__overrides__` with byte offsets, dtoverlay usage.
- Raspberry Pi kernel, overlays README, https://raw.githubusercontent.com/raspberrypi/linux/rpi-6.12.y/arch/arm/boot/dts/overlays/README : dtoverlay / dtparam syntax in config.txt.
- dtc 1.7.0 and fdtoverlay (Ubuntu package device-tree-compiler, run in this sandbox): overlay compile and merge test.
- Kernel headers `include/dt-bindings/leds/common.h` and `include/dt-bindings/input/linux-event-codes.h` (same package): LED_FUNCTION_STATUS, LED_COLOR_ID_GREEN, KEY_RESTART.
