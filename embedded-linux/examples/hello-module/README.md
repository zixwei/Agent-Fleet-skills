# hello-module: platform driver, misc device and device tree overlay

A minimal, buildable example for the `embedded-linux` skill. It shows the pieces a product driver needs and nothing else:

| File | Shows |
|---|---|
| `hello.c` | platform driver bound by `compatible = "boulder,hello"` (`of_match_table` + `MODULE_DEVICE_TABLE` for autoloading); module parameters `greeting` (string) and `repeat` (uint); a DT property `boulder,greeting` that overrides the parameter; an optional LED line from `led-gpios`, requested low; a misc device `/dev/hello` (read: greeting, write `1` / `0`: LED); `devm_*` resources, `dev_err_probe()`, cleanup through `devm_add_action_or_reset()` so no `.remove` callback is needed |
| `Kbuild` | `obj-m := hello.o` (kbuild reads `Kbuild` before `Makefile`) |
| `Makefile` | wrapper: `make` builds the module against `KDIR` and the overlay; `KDIR`, `ARCH`, `CROSS_COMPILE` can be overridden |
| `hello-overlay.dts` | overlay that adds the `hello` node under `/`, references the base tree's `&gpio` label, and defines Raspberry Pi `__overrides__` parameters `greeting`, `led_pin`, `active_low` |

The vendor prefix `boulder` is not registered in the kernel's `vendor-prefixes.yaml`; `make dtbs_check` would flag it. Use your own registered prefix in a product and write a YAML binding for the compatible if it goes upstream.

## Requirements on the target kernel

- `CONFIG_MODULES=y` (with modules disabled the kernel cannot load `hello.ko`, and Kbuild refuses to build external modules: "The present kernel disabled CONFIG_MODULES").
- If `CONFIG_MODULE_SIG_FORCE=y`, sign `hello.ko` with a key the kernel trusts (`scripts/sign-file sha512 <key.pem> <cert.der> hello.ko`, using the kernel build's signing key or one in its trusted keyring).
- `CONFIG_OF` and overlay application in the bootloader (U-Boot `fdt apply`, Raspberry Pi firmware) or a base tree that already contains the node.
- The base device tree built with symbols (`dtc -@`) so the overlay's `&gpio` reference resolves. On Raspberry Pi OS: `ls /proc/device-tree/__symbols__/` must list `gpio`.

## What was run to prove it builds (October 2026)

Environment: Ubuntu 24.04.4 container, GCC 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1), host kernel 6.18.44 (not used for loading).

Packages:

```sh
apt-get install -y device-tree-compiler linux-headers-6.17.0-19-generic linux-headers-6.8.0-31-generic kmod
```

### Overlay

```text
$ dtc --version
Version: DTC 1.7.0
$ dtc -@ -I dts -O dtb -o hello-overlay.dtbo hello-overlay.dts
exit 0                      (no warnings; 760-byte .dtbo)
```

Merged onto a stub Raspberry Pi 4-style base tree (one `gpio: gpio@7e200000` node with `gpio-controller` and `#gpio-cells = <2>`, compiled with `dtc -@`):

```text
$ fdtoverlay -i base-test.dtb -o merged.dtb hello-overlay.dtbo     # exit 0
$ fdtget merged.dtb /hello led-gpios
1 17 0                      (phandle 1 = the base tree's gpio node, line 17, active high)
$ fdtget -t s merged.dtb /hello compatible
boulder,hello
$ fdtget -t s merged.dtb /hello boulder,greeting
Hello from the carrier board
```

Decompiling the `.dtbo` alone (`dtc -I dtb -O dts hello-overlay.dtbo`) prints two `gpios_property` warnings because the `&gpio` phandle is only a fixup until the overlay is applied; they are expected.

### Module against Ubuntu 6.17 headers

```text
$ make -C /usr/src/linux-headers-6.17.0-19-generic M=$PWD modules
warning: the compiler differs from the one used to build the kernel
  The kernel was built by: x86_64-linux-gnu-gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
  You are using:           gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
  CC [M]  hello.o
  MODPOST Module.symvers
  CC [M]  hello.mod.o
  CC [M]  .module-common.o
  LD [M]  hello.ko
  BTF [M] hello.ko
Skipping BTF generation for hello.ko due to unavailability of vmlinux
exit 0
```

The compiler warning only reflects a different binary name for the same GCC version; the BTF note is normal for a header-only package. Rebuilding with `W=1` produced no warnings from `hello.c`. The kernel's `scripts/checkpatch.pl --no-tree -f hello.c` reports 0 errors, 0 warnings.

```text
$ modinfo hello.ko
license:        GPL
description:    Example platform driver with a misc device, bound by compatible boulder,hello
author:         Gela Kochiev, Boulder.ge
alias:          of:N*T*Cboulder,helloC*
alias:          of:N*T*Cboulder,hello
name:           hello
vermagic:       6.17.0-19-generic SMP preempt mod_unload modversions
parm:           greeting:Text read from /dev/hello when the DT node has no boulder,greeting property (charp)
parm:           repeat:How many times the greeting is repeated per read (1 to 8) (uint)
```

### Module against Ubuntu 6.8 headers

```text
$ make -C /usr/src/linux-headers-6.8.0-31-generic M=$PWD modules     # exit 0, no warnings from hello.c
$ modinfo -F vermagic hello.ko
6.8.0-31-generic SMP preempt mod_unload modversions
```

6.8 predates the Linux 6.11 change of `platform_driver.remove` to return `void`; the driver builds on both because it has no `.remove`.

### Not done

- The module was not loaded: the sandbox runs a different kernel (6.18.44) without matching headers, and there is no device tree on the x86 host to bind it. Load and probe were not tested on hardware.
- No arm64 cross build: that needs a kernel build directory configured for the target (a SoM BSP SDK or `make ARCH=arm64 <defconfig> modules_prepare` in the target's kernel source).
- Note for your own builds: `make clean` through the kernel build system also deletes `*.dtbo` in the module directory; rebuild the overlay afterwards (`make dtbo`).

## Use on a Raspberry Pi 4 / CM4 (sketch, not tested here)

```sh
sudo apt install raspberrypi-kernel-headers     # or linux-headers-rpi-* on newer Raspberry Pi OS; check the package name
make                                             # builds hello.ko and hello-overlay.dtbo
sudo cp hello-overlay.dtbo /boot/firmware/overlays/hello.dtbo
echo 'dtoverlay=hello,led_pin=17' | sudo tee -a /boot/firmware/config.txt
sudo make -C /lib/modules/$(uname -r)/build M=$PWD modules_install && sudo depmod
sudo reboot
# after boot the module autoloads from the of: alias
cat /dev/hello
echo 1 | sudo tee /dev/hello                     # LED on GPIO17 on
dmesg | grep boulder-hello
```

Runtime alternative without reboot: `sudo dtoverlay hello led_pin=17`, then `sudo modprobe hello`. On CM5 / Pi 5 the 40-pin header GPIOs sit on the RP1 chip; check which label the base tree uses for that controller before reusing `&gpio`.

## Use with U-Boot on another SoC (sketch)

Change `&gpio 17 0` to the board's controller label and line (i.MX: `&gpio1 ... &gpio5`), drop the `__overrides__` node if you like (U-Boot ignores it), then apply in the boot script:

```text
load mmc 0:2 ${fdt_addr_r} /boot/board.dtb
fdt addr ${fdt_addr_r}
fdt resize 8192
load mmc 0:2 ${loadaddr} /boot/overlays/hello-overlay.dtbo
fdt apply ${loadaddr}
```

Cross-build the module against the target kernel's build directory:

```sh
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- KDIR=/path/to/target/kernel/build
```

In Yocto, wrap it in a recipe that inherits `module`; in Buildroot, a package using the `kernel-module` infrastructure.
