# Platforms, boot chain and production flashing

Use this file to choose an application processor or system-on-module (SoM), understand what runs between power-on and the kernel, set up the U-Boot environment and A/B boot counting, plan secure boot per vendor, choose the boot storage and program boards on the production line. Elsewhere: MCU choice and the MCU-or-Linux question from the MCU side in `microcontrollers/references/mcu-selection.md`; build systems in `embedded-linux/references/build-systems.md`; device tree and drivers in `embedded-linux/references/kernel-dt-and-drivers.md`; update tools that use the boot counter in `embedded-linux/references/userspace-and-updates.md`; carrier-board high-speed layout in `pcb-design/references/stackups-and-routing.md`; power design in `pcb-design/references/power-and-thermal.md`; MCU programming probes and OTP cautions in `embedded-firmware/references/flashing-and-debugging.md`.

## Quick rules

- Start with a SoM. Go chip-down only with a reason (volume, size, cost at scale) and a team that has routed DDR and brought up a PMIC before, or with a SiP that puts the DDR in the package.
- Choose the SoC by its software first: a vendor BSP for a current Yocto LTS, the state of mainline Linux and U-Boot support, and a written longevity statement.
- Read the SoM vendor's carrier-board design guide before drawing the carrier: power-up sequencing, boot-mode pins, reset, which pins are 1.8 V only.
- Learn the boot chain of your SoC by name (ROM, SPL or TF-A BL2, BL31, OP-TEE, U-Boot); each stage has its own image format, storage offset and signing step.
- Keep a USB recovery path on every board: the ROM's serial download mode (NXP SDP, ST USB DFU, Raspberry Pi `rpiboot`) reached by a boot-mode jumper, pad or key.
- Store the U-Boot environment redundantly (`CONFIG_ENV_REDUNDANT`) and lock it down in production (`CONFIG_ENV_WRITEABLE_LIST`), or an attacker edits `bootargs`.
- Enable boot counting before the first field unit. Userspace resets the counter only after the product's own health check passes.
- A hardware watchdog must run from early boot, or a kernel that hangs never reaches the counter.
- Fusing secure boot keys and closing the device are one-way. Boot signed images with zero ROM events (`hab_status`, `ahab_status`) before closing; keep a few unfused boards.
- Secure boot ends where you stop verifying. Verify the root filesystem too (dm-verity, a signed read-only image, or an encrypted container unlocked by a device key).
- eMMC is the default product storage. SD cards need industrial grade and a recovery plan. Raw NAND needs UBI and UBIFS; UBIFS does not run on eMMC or SD.
- Program production boards over USB from the ROM with a script; write serial numbers, MAC addresses and keys in the same station and log them.
- Never update the bootloader in routine releases; when you must, use the SoC's redundant boot copies (eMMC boot0 / boot1, STM32MP `fsbl1` / `fsbl2`).

## 1. Why SoMs exist: DDR, PMIC and bring-up

An application processor needs external DRAM, a multi-rail power supply with a defined sequence, boot storage and a ball-grid package. Each of these is a project on its own:

| Item | What it takes on a chip-down board | What the SoM vendor has done |
|---|---|---|
| DDR3L / DDR4 / LPDDR4(X) / LPDDR5 | length- and impedance-matched byte lanes, fly-by or point-to-point address bus, reference planes, usually 6 or more layers with blind or via-in-pad technology for 0.5 mm pitch BGAs (common practice) | layout, signal-integrity simulation, DDR calibration and stress test for each memory part |
| DDR initialisation | training firmware and per-board timing parameters generated with the vendor tool (NXP DDR tool, STM32CubeMX DRAM tuning per ST's STM32MP1 page) and tested across temperature | parameters baked into the vendor's SPL / TF-A |
| PMIC | a vendor-matched PMIC or discrete regulators with the SoC's power-up and power-down order, supervisor, and the rails the boot ROM expects | qualified power tree, often with the PMIC driver in the BSP |
| Boot storage and recovery | eMMC routing, boot-mode straps, a USB recovery path | done, documented in the carrier guide |
| Software | BSP: U-Boot, kernel, device tree, Yocto machine | BSP layer with a supported Yocto release |
| Certification | radio and EMC testing of the whole design | pre-certified radio modules on some SoMs |

Consequences:

- A SoM moves the hard part (DDR, PMIC, BGA escape) off your board. The carrier then usually fits on 4 layers when it carries only power, connectors and moderate-speed interfaces; USB 3, PCIe, MIPI or Gigabit Ethernet on the carrier still need controlled impedance (`pcb-design/references/stackups-and-routing.md`).
- Chip-down pays back only at volume, because the SoM premium per unit has to exceed the extra engineering, prototypes and DDR qualification (common practice). Decide with a written cost model.
- A middle path: SoCs with the DRAM inside the package. Microchip's SAM9X60D1G integrates 1 Gbit of DDR2 with an ARM926EJ-S core at up to 600 MHz (Microchip product page), which removes DDR routing from the board.
- Raspberry Pi Compute Modules, NXP / ST / TI SoMs from module vendors and SMARC or OSM standard modules all follow the same idea; standard form factors make a second source possible, vendor-specific connectors do not.

## 2. SoC landscape (October 2026)

Status words: "mainline" means the SoC is supported in the upstream kernel and U-Boot trees well enough for a product without vendor patches; "vendor BSP" means the vendor's own kernel fork is the practical choice. Always check the specific peripherals you need.

| Family | CPU | Real-time / extra cores | DRAM (vendor page) | Security | Software (as of October 2026) | Notes |
|---|---|---|---|---|---|---|
| NXP i.MX 6 (6ULL, 6Q/DL, 6SX) | Cortex-A9 or Cortex-A7 (Cortex-A9 + Cortex-M4 variants) | M4 on some variants | (check datasheet) | HABv4 | long mainline history (common practice); NXP Yocto BSP | mature, low cost, 32-bit |
| NXP i.MX 8M Plus | 2 or 4 x Cortex-A53, up to 1.8 GHz | Cortex-M7 up to 800 MHz; NPU up to 2.3 TOPS | 32-bit DDR4 / LPDDR4 up to 4.0 GT/s, inline ECC | HABv4 | NXP Yocto BSP; U-Boot mainline board docs for the EVK (imx8mp_evk) | 15 x 15 mm FCBGA, 0.5 mm pitch; consumer 0–95 °C Tj, industrial −40–105 °C Tj |
| NXP i.MX 93 | 1 or 2 x Cortex-A55, 1.7 GHz | Cortex-M33 at 250 MHz; Arm Ethos-U65 microNPU | x16 LPDDR4 / LPDDR4X up to 3.7 GT/s, inline ECC | EdgeLock secure enclave, AHAB | NXP Yocto BSP; U-Boot mainline board docs for the EVK, QSB and FRDM boards | 9 x 9 and 11 x 11 mm at 0.5 mm, 14 x 14 mm at 0.65 mm pitch |
| NXP i.MX 95 | 6 x Cortex-A55 | Cortex-M7 and Cortex-M33; eIQ Neutron NPU | x32 LPDDR5 / LPDDR4X up to 6.4 GT/s, inline ECC and encryption | EdgeLock Secure Enclave (Advanced Profile), AHAB | NXP Yocto BSP; U-Boot mainline docs for EVK and FRDM | automotive / industrial / commercial grades |
| ST STM32MP13 | 1 x Cortex-A7 up to 1 GHz | — | (check datasheet) | secure boot, crypto option; SESIP3 target | OpenSTLinux (ST's Yocto-based distribution), upstreamed | lowest-cost ST Linux part, dual Ethernet on MP133 / MP135 |
| ST STM32MP15 | 1 or 2 x Cortex-A7 up to 800 MHz | Cortex-M4 at 209 MHz | (check datasheet) | secure boot option | OpenSTLinux, mainline | MP157 adds 3D GPU and DSI |
| ST STM32MP2 (MP21 / MP23 / MP25) | 1 or 2 x Cortex-A35 up to 1.5 GHz | Cortex-M33 up to 400 MHz (boots and secures the system); Cortex-M0+ on MP25; NPU on MP257 / MP255 / MP235 | (check datasheet) | TrustZone on A and M cores, secure boot; SESIP3 target | OpenSTLinux | −40 to 125 °C Tj |
| TI AM62x (AM625) | up to 4 x Cortex-A53, 1.4 GHz | Cortex-M4F at 400 MHz | 16-bit DDR4 / LPDDR4 up to 1600 MT/s, inline ECC | secure boot with hardware root of trust, HSM core | TI Processor SDK Linux and RT-Linux; U-Boot mainline docs for the AM62 platforms (am62x_sk) | −40 to 125 °C; 13 x 13 mm 0.5 mm FCCSP or 17.2 x 17.2 mm 0.8 mm FCBGA |
| Rockchip RK3588 | 4 x Cortex-A76 + 4 x Cortex-A55 | Mali-G610 MC4 GPU, 6 TOPS NPU | (check datasheet) | (check vendor) | Rockchip vendor BSP; mainline support has grown since 2023 but check GPU, NPU, video codec and display one by one | 8 nm; high performance, high power |
| Rockchip RK3566 / RK3568 | 4 x Cortex-A55 (RK3568 up to 2.0 GHz) | Mali-G52 GPU, 1 TOPS NPU | LPDDR4 / LPDDR4X, DDR4, DDR3 / DDR3L, LPDDR3; ECC on RK3568 | (check vendor) | vendor BSP; mainline U-Boot lists about 15 boards for each SoC; check kernel drivers per peripheral | many low-cost boards |
| Allwinner H3 / H5 / A64 / H6 | Cortex-A7 / A53 | | | | mainline drivers for most blocks merged in Linux 4.x–5.x (linux-sunxi matrix) | community-driven support, vendor BSP quality varies |
| Allwinner H616 / H618, A133, D1 / T113, A523 / T527 | Cortex-A53 / A7 / RISC-V (D1) / A55 | | | | partial mainline, many drivers still in progress (linux-sunxi matrix, items merged up to 7.2-rc1) | check every peripheral |
| Raspberry Pi CM4 | BCM2711, 4 x Cortex-A72, 1.5 GHz | | 1 / 2 / 4 / 8 GB LPDDR4-3200 | signed boot (key hash in OTP) | Raspberry Pi OS and kernel fork; meta-raspberrypi for Yocto (common practice) | eMMC 0 / 8 / 16 / 32 GB; −20 to +85 °C, some variants −40 to +85 °C; in production until at least January 2034 |
| Raspberry Pi CM5 | BCM2712, 4 x Cortex-A76, 2.4 GHz | | 2 / 4 / 8 / 16 GB LPDDR4-4267 with ECC | signed boot including the EEPROM bootloader | as CM4 | eMMC 0 / 16 / 32 / 64 GB; PCIe Gen 2 x1, 2 x USB 3.0, Gigabit Ethernet with IEEE 1588; in production until at least January 2036 |
| Microchip SAM9X60 / SAM9X60D1G | ARM926EJ-S up to 600 MHz | | D1G: 1 Gbit DDR2 in package | (check datasheet) | Microchip Linux4SAM site, Buildroot and Yocto; Microchip has mainlined kernel, bootloader and drivers since 2004 | simplest boards; low performance |
| Microchip SAMA5D2 | Cortex-A5 up to 500 MHz | | DDR2 / DDR3L / LPDDR2 / LPDDR3; variants with memory built in (SAMA5D27C-D1G: 1 Gbit DDR2; SAMA5D27C-LD2G: 2 Gbit LPDDR2) | | as SAM9X60 | |

BeagleBoard.org boards are a quick way to evaluate TI parts (BeaglePlay uses the AM625; BeagleBone Black the older AM3358 from the AM335x family, per the BeagleBoard.org board pages).

### 2.1 Longevity statements

- NXP: products in the NXP Product Longevity program "are available for a minimum of 10 or 15 years" from launch; the i.MX 93 page states it is backed by the program. Look up the exact term for your part number.
- ST: the longevity page lists products in 7, 10, 15 and 20 year tiers; STM32MP parts are not on the part of the page that could be read. Ask ST or the distributor for the STM32MP1 / MP2 commitment in writing.
- TI: no longevity statement on the AM625 product page; status "Active".
- Raspberry Pi: CM4 "will remain in production until at least January 2034", CM5 "until at least January 2036".
- SoM vendors publish their own availability and BSP maintenance periods; the shorter of the SoC and SoM commitments is what you have.

### 2.2 Choosing a SoM

Score candidates on:

1. **BSP:** which Yocto release (prefer the current LTS: 5.0 Scarthgap or 6.0 Wrynose), which kernel (prefer an LTS kernel: 6.6, 6.12 or 6.18 as of October 2026; kernel.org projects 6.12 and 6.18 to December 2028), public Git repositories, release cadence, CVE fixes.
2. **Mainline status** of the SoC and the SoM's device tree. Mainline lets you move to newer kernels without the vendor.
3. **Longevity** of SoM and SoC, last-time-buy notice period, revision change notices.
4. **Temperature grade** of every part on the module (SoC, DDR, eMMC, PMIC), not just the SoC.
5. **Connector and form factor:** SMARC, OSM (solderable), Qseven, Raspberry Pi CM pinout, or proprietary. Solderable LGA modules suit vibration; board-to-board connectors suit servicing.
6. **Carrier design guide, reference carrier schematics and footprints** (KiCad libraries help).
7. **Radio certification** if the module has Wi-Fi / Bluetooth.
8. **Secure boot documentation** for that module: signing scripts, fuse maps, closed-device recovery.
9. **Price at your volume** and the minimum order quantity.

## 3. Boot flow

Generic chain on Arm application processors:

```text
Boot ROM (in silicon)
  reads boot-mode pins / fuses, loads the first stage from eMMC, SD, NAND, SPI NOR or USB
  -> first stage in on-chip SRAM: U-Boot SPL or TF-A BL2
       initialises clocks, PMIC and DDR (training firmware), loads the next stages into DDR
  -> secure monitor and trusted OS: TF-A BL31 (AArch64), OP-TEE (BL32), optional
  -> U-Boot proper (BL33): environment, boot script, A/B choice, loads kernel, DTB, initramfs
  -> Linux kernel: mounts the root filesystem, starts systemd
```

Per vendor:

| SoC | Image and stages | Where it goes | Source |
|---|---|---|---|
| i.MX 8M Plus | `flash.bin` built by U-Boot from SPL, LPDDR4 training firmware (`lpddr4_pmu_train_*` from NXP's `firmware-imx` package), TF-A `bl31.bin` (`make PLAT=imx8mp bl31`) and U-Boot | SD card at 32 KiB offset (`dd ... bs=1K seek=32`); eMMC boot partition in production | U-Boot docs, imx8mp_evk |
| i.MX 93 | as above plus the EdgeLock enclave firmware container (`mx93a1-ahab-container.img` from NXP's `firmware-sentinel` package) and TF-A (`PLAT=imx93`) | SD at 32 KiB offset | U-Boot docs, imx93_11x11_evk |
| STM32MP1 / MP2 | ROM loads TF-A BL2 (with an STM32 header) into SYSRAM; BL2 loads a FIP (Firmware Image Package) holding BL31 (AArch64 only), OP-TEE, U-Boot and their device trees | GPT partitions `fsbl1`, `fsbl2` (two BL2 copies) and `fip`; on NOR / NAND at fixed offsets (defaults 0x80000 NOR, 0x200000 NAND) | TF-A docs, stm32mpus.rst |
| Raspberry Pi CM4 / CM5 | boot ROM -> bootloader in SPI EEPROM -> firmware files or a signed `boot.img` from the boot partition -> kernel; `config.txt` replaces most U-Boot functions | EEPROM on the module; FAT boot partition on eMMC / SD / NVMe | Raspberry Pi security architecture page |
| TI AM62x | ROM -> `tiboot3.bin` (R5 SPL with the TIFS firmware and board configuration, wrapped in an X.509 certificate) -> `tispl.bin` (FIT image: TF-A BL31, OP-TEE, R5 device-manager firmware, A53 SPL) -> `u-boot.img`. The tiboot3 build output differs per security type (`tiboot3-am62x-gp-evm.bin`, `-hs-fs-evm.bin`, `-hs-evm.bin`) and is renamed to `tiboot3.bin`; GP builds give `_unsigned` A53 images | SD: FAT boot partition; eMMC: raw boot mode; OSPI at 0x0 / 0x80000 / 0x280000 | U-Boot docs, am62x_sk and k3; TI Processor SDK U-Boot guide |

Rules:

- Build each stage from the same BSP release; mixing TF-A, OP-TEE and U-Boot from different releases is a common source of silent boot failures (common practice).
- Keep a console on the debug UART up to the kernel in development; in production either disable it or protect U-Boot with no autoboot abort (`bootdelay=-2` in U-Boot means autoboot without delay and without checking for an abort key; check your U-Boot version's environment documentation).
- On STM32MP, TF-A offers PSA firmware update A/B for the FIP (`STM32MP_PSA_FWU_AB_SUPPORT`, off by default, GPT block devices only), which covers the bootloader stages that RAUC or SWUpdate normally do not touch.

## 4. U-Boot environment

The environment is a set of `name=value` variables: boot command, kernel arguments, boot slot, counters. Defaults come from a board `.env` text file (or old-style C defines; the C definitions override the text file when both exist). Changes made at the U-Boot prompt live in RAM until `env save`.

Configuration (current U-Boot Kconfig names):

| Option | Use |
|---|---|
| `CONFIG_ENV_IS_IN_MMC`, `_IN_SPI_FLASH`, `_IN_NAND`, `_IN_UBI`, `_IN_FAT` | where the environment is stored; `ENV_IS_IN_MMC` and `ENV_IS_IN_UBI` depend on `!CHAIN_OF_TRUST` |
| `CONFIG_ENV_SIZE`, `CONFIG_ENV_OFFSET` | size and position |
| `CONFIG_ENV_REDUNDANT` (older releases: `CONFIG_SYS_REDUNDAND_ENVIRONMENT`), `CONFIG_ENV_OFFSET_REDUND` | second copy; U-Boot writes the copies alternately with a flag, so a power cut during `saveenv` leaves one valid copy |
| `CONFIG_ENV_WRITEABLE_LIST` (selects `CONFIG_ENV_APPEND`) | only listed variables can be created, written or imported; the rest comes from the built-in default. Use it on secured devices so the boot command cannot be changed from storage |

From Linux, `fw_printenv` and `fw_setenv` (U-Boot "target tools", package `libubootenv` or `u-boot-fw-utils`) read and write the same storage. They need `/etc/fw_env.config` with device, offset and size of each copy. For an environment stored in a partition, RAUC's integration guide gives:

```text
# device          offset  size
/dev/mmcblk0p2    0x0000  0x4000
/dev/mmcblk0p2    0x4000  0x4000
```

For an environment in the eMMC user area before the first partition, use `/dev/mmcblk0` with the byte offsets from `CONFIG_ENV_OFFSET` and `CONFIG_ENV_OFFSET_REDUND`. For one in an eMMC hardware boot partition, use `/dev/mmcblk0boot0` or `boot1` and unlock it first (`echo 0 > /sys/block/mmcblk0boot0/force_ro`). Check by changing a variable in U-Boot and reading it back from Linux.

## 5. Boot counting and A/B

### 5.1 U-Boot's boot count limit

With `CONFIG_BOOTCOUNT_LIMIT`:

- A power-on reset sets `bootcount` to 1. While `upgrade_available` is non-zero, each reset adds 1 and stores it.
- When `bootcount` exceeds `bootlimit`, U-Boot runs `altbootcmd` instead of `bootcmd`. Without `bootlimit` the feature is off; with `bootlimit` but no `altbootcmd`, U-Boot stops at the prompt.
- Userspace sets `bootcount=0` and `upgrade_available=0` after a successful boot. `upgrade_available` exists so that the counter is written only during an update trial, not on every boot.

Backends (where the counter lives): `BOOTCOUNT_ENV` (the environment, written only while `upgrade_available=1`), `BOOTCOUNT_RAM` and `BOOTCOUNT_MEM` (memory or a SoC register that survives a soft reset), `BOOTCOUNT_FS` (a file on FAT / ext), and device-model backends `DM_BOOTCOUNT_RTC`, `DM_BOOTCOUNT_I2C`, `DM_BOOTCOUNT_I2C_EEPROM`, `DM_BOOTCOUNT_SPI_FLASH`, `DM_BOOTCOUNT_SYSCON`, `DM_BOOTCOUNT_PMIC_PFUZE100`. Prefer a register or RTC backend that does not wear flash and survives a watchdog reset.

A minimal A/B layout with this mechanism (sketch; adapt names and partitions):

```text
# U-Boot environment
slot=a
bootlimit=3
upgrade_available=0
bootcmd=run boot_${slot}
altbootcmd=if test ${slot} = a; then setenv slot b; else setenv slot a; fi; \
           setenv upgrade_available 0; setenv bootcount 0; saveenv; run boot_${slot}
boot_a=setenv bootargs root=/dev/mmcblk0p2 ro rootwait ${extra_args}; load mmc 0:2 ${kernel_addr_r} /boot/Image; \
       load mmc 0:2 ${fdt_addr_r} /boot/board.dtb; booti ${kernel_addr_r} - ${fdt_addr_r}
boot_b=setenv bootargs root=/dev/mmcblk0p3 ro rootwait ${extra_args}; load mmc 0:3 ${kernel_addr_r} /boot/Image; \
       load mmc 0:3 ${fdt_addr_r} /boot/board.dtb; booti ${kernel_addr_r} - ${fdt_addr_r}
```

The updater writes the new image to the inactive slot, sets `slot` to it, `upgrade_available=1`, `bootcount=0`, and reboots. After the health check passes, the service runs `fw_setenv upgrade_available 0` and `fw_setenv bootcount 0`.

### 5.2 Update-tool counters

RAUC's U-Boot backend uses its own variables instead: `BOOT_ORDER` (for example `A B`) and `BOOT_A_LEFT` / `BOOT_B_LEFT` (remaining attempts). The boot script (RAUC ships `contrib/uboot.sh` as a template) decrements the counter of the slot it tries and falls through to the next in `BOOT_ORDER`; `rauc status mark-good` restores the counter. SWUpdate and Mender have equivalent integrations. Use one scheme, not two.

### 5.3 What makes a boot "good"

- A hardware watchdog that resets the SoC when the kernel or the main service hangs; otherwise a hung boot never increments the counter (RAUC's docs make the same point: without a watchdog and bootloader support, invalid boots often cannot be detected).
- A health check service ordered after the product's main services: they started, the application answered, the network or field bus came up if required, the data partition schema migrated. Only then mark good.
- A time limit: if the check has not passed within N minutes, reboot and let the counter work.

## 6. Secure boot per vendor

### 6.1 Generic sequence

1. Generate the key tree on an offline machine or HSM; back up the private keys in two places; record key hashes.
2. Build signed boot images in CI with the signing key held outside the build machine (HSM, signing service).
3. Program the public-key hash into fuses / OTP on a test board. Read back.
4. Boot the signed images on the still-open device and check the ROM's event log is empty.
5. Test a deliberately unsigned or corrupted image: an open device logs an event and still boots, which proves the check runs.
6. Close the device (security configuration fuse). From now on only signed images boot.
7. Lock what else the product needs: JTAG, boot-mode fuses (stop USB recovery or require it signed), environment write list, kernel command line.
8. Extend verification to the kernel (FIT image signatures in U-Boot, or the vendor's container) and to the root filesystem (dm-verity hash tree with the root hash in the signed kernel command line or FIT).

### 6.2 NXP i.MX: HABv4 and AHAB

| | HABv4 | AHAB |
|---|---|---|
| SoCs | i.MX 6, i.MX 7, i.MX 8M family (8M, 8M Mini, 8M Nano, 8M Plus), i.MX 7ULP | i.MX 8, 8X, 8ULP and the i.MX 9 family (93, 95) |
| Root of trust | HAB in the boot ROM | EdgeLock Secure Enclave (ELE) or SECO firmware with the container format |
| Signing tool | NXP Code Signing Tool (CST), PKI tree from NXP AN4581 | CST with AHAB scripts; NXP AN12312 |
| Status command in U-Boot | `hab_status`: before closing, "Secure boot disabled", HAB Configuration 0xf0, State 0x66, "No HAB Events Found!"; after closing 0xcc / 0x99 | `ahab_status`: lifecycle (for example "OEM Open") and "No Events Found!" |
| Closing | program SRK hash fuses, then the SEC_CONFIG fuse (i.MX 8M Mini: `fuse prog 1 3 0x2000000`, bit 25 of bank 1 word 3; other SoCs differ, check the security reference manual) | program SRK hash fuses, then `ahab_close` |

Both: SRK fuses and the closing fuse are one-time programmable. Foundries' and Variscite's guides, which follow NXP's notes, give the same warnings: confirm you can rebuild signed images before closing, and a mistake in earlier steps leaves a module that does not boot.

### 6.3 ST STM32MP1 / MP2

- The boot ROM authenticates the FSBL (TF-A BL2) against a public-key hash programmed in OTP, and TF-A's Trusted Board Boot then checks the certificates inside the FIP: TF-A's STM32MP1 build uses `cert_create` with ECDSA / SHA-256, a root-of-trust key and non-volatile counters, and packs the certificate chain into the FIP.
- STM32MP15 ROM details (ST wiki, ecosystem v3 page "STM32MP15 ROM code secure boot"): ECDSA with a 256-bit key, NIST P-256 or Brainpool 256 selected in the 256-byte STM32 header; the ROM compares the SHA-256 hash of the header's public key with the hash in OTP words 24–31. STM32 KeyGen makes the key pair and hash, the STM32 Signing Tool fills the header. Authentication becomes mandatory once OTP word 0 bit 6 is set (`stm32key close` in U-Boot); a closed device that fails authentication falls back to serial boot. Check the current wiki for MP13 and MP2 differences.
- Secure boot is part of the "security option" part numbers (STM32MP1 and MP2 product pages): order the right part number.
- On STM32MP2 the Cortex-M33 can act as the trusted domain that starts and resets the Cortex-A35 ("M33-TD" boot flavour), which changes where secure firmware runs; choose the flavour before writing the boot chain.

### 6.4 Raspberry Pi CM4 / CM5

- Chain: boot ROM (holds Raspberry Pi's public key and reads the hash of your key from OTP) -> EEPROM bootloader -> `boot.img` verified with `boot.sig` against your RSA 2048-bit key. `boot.img` is a ramdisk holding kernel, initramfs, device tree and, on BCM2711, the firmware.
- BCM2711 (Pi 4, CM4): your key verifies the boot image; the EEPROM bootloader is checked against Raspberry Pi's key only. BCM2712 (Pi 5, CM5) also requires your signature on the EEPROM bootloader.
- Secure boot does not encrypt the root filesystem. Raspberry Pi OS does not support an encrypted root by default; `rpi-sb-provisioner` can create a LUKSv2 container unlocked by a device-unique secret in OTP.
- `rpi-sb-provisioner` (in active development per its page) supports CM5, CM4, CM4S and Pi 5 / 500 / 500+ clients. It signs the bootloader, writes the key hash to OTP, updates the EEPROM, installs the OS and keeps a manufacturing database of serials and MAC addresses. The recommended provisioning host is a Raspberry Pi 5 with the official 27 W supply, Raspberry Pi OS Trixie or later and 32 GB free storage. Its "Lock JTAG Access" and "Enable EEPROM Write Protection" settings cannot be reverted, signing is permanent, and losing the private key means devices can no longer be updated with trusted bootloader images.

### 6.5 Others

TI AM62x (and other K3) parts come as GP (general purpose), HS-FS (high security, field securable: the ROM and TIFS check the X.509 certificates but accept any signing key until customer keys are fused) and HS-SE (high security, security enforced: authenticated boot with the fused customer key); each type needs its own tiboot3 image, and U-Boot authenticates the last stage (U-Boot K3 and AM62x docs). Rockchip and Allwinner support secure boot with vendor tools of varying documentation quality; budget time to prove it on the exact SoC before promising it to a customer.

## 7. Storage

| Medium | Use | Watch |
|---|---|---|
| eMMC | default for products | write amplification from small random writes; set up hardware partitions and reliability options before production |
| SD card | development, low volume, field-swappable storage | consumer cards fail under power cuts and writes; use industrial cards, keep the rootfs read-only, provide a recovery path |
| Raw NAND (SLC) | small Linux systems, very long-term supply | bad blocks and ECC handled by MTD and UBI; UBIFS on top |
| SPI NOR | bootloaders, small read-only systems, recovery images | small, slow writes |
| NVMe / SATA SSD | large data, video storage (CM5 PCIe) | power-loss protection varies by drive |

### 7.1 eMMC features to set

`mmc-utils` (maintained by Ulf Hansson, per the kernel documentation) can read and parse EXT_CSD, set write protection, enable a boot partition, enable the enhanced user area, enable write reliability per partition, create general-purpose partitions and access RPMB.

- **Boot partitions** `boot0` / `boot1`: hardware partitions separate from the user area, suited to the bootloader, with a selectable active copy.
- **Enhanced user area** (often implemented as pseudo-SLC): more endurance at the cost of capacity. The mmc(1) manual page marks `mmc enh_area set` and `mmc gp create` as one-time programmable (irreversible) changes; program them in the production station, not in the field.
- **Write reliability:** protects existing data in a sector during a power cut while it is being rewritten. `mmc write_reliability set` is one-time programmable too (mmc(1)).
- **RPMB:** a small authenticated partition for counters and keys, used by OP-TEE.

### 7.2 Raw NAND

- UBIFS works on top of UBI on raw flash only; it cannot run on block devices such as eMMC, SD or loop devices (linux-mtd UBIFS FAQ).
- UBI and UBIFS images depend on the flash's erase-block and page sizes; build them for the exact part.
- For very small flash (around 64 MiB) the FAQ suggests JFFS2 because of UBIFS overhead.
- Typical sequence: `ubiformat /dev/mtdN` (keeps erase counters), `ubiattach -m N`, `ubimkvol /dev/ubi0 -N rootfs_a -s 200MiB`, `mount -t ubifs ubi0:rootfs_a /mnt`.

### 7.3 Partition layout for A/B on eMMC

```text
boot0 / boot1   bootloader (SPL / TF-A / U-Boot), two copies; or STM32MP fsbl1/fsbl2 + fip
user area:
  raw region    U-Boot environment, two copies (or a small partition)
  p1  factory   serial, MAC, calibration, device certificate (read-only in the field)
  p2  rootfs_a  read-only (ext4, squashfs or EROFS), contains /boot with kernel and DTB
  p3  rootfs_b  same size as A plus growth margin
  p4  data      ext4 or F2FS: configuration, logs, application state; wiped by factory reset
```

Size each root slot for the image plus 50–100 % growth over the product life (common practice).

## 8. Raspberry Pi specifics for products

- CM4 and CM5 boot from the EEPROM bootloader; its configuration (boot order and similar) is stored in the EEPROM and updated through `rpiboot` or `rpi-eeprom-update`.
- The nRPIBOOT signal (CM4: GPIO 40; CM5: BCM2712 GPIO 20, per the usbboot README) forces USB boot mode when held at reset. Route it to a jumper, pad or test point on the carrier.
- `config.txt` and device tree overlays configure hardware; keep them under version control and in the update image.
- Raspberry Pi OS is Debian-based; for a Yocto build use meta-raspberrypi (common practice).

## 9. Production flashing

### 9.1 Station design

1. Fixture with pogo pins or a cable to the USB recovery port, boot-mode strap held by the fixture, current-limited supply with measurement.
2. Script per step with logged results: identify board, program, verify (read back hashes), write per-unit data, run functional test, boot the production image once, print label.
3. Per-unit data: serial number, MAC addresses (from an OUI block you own, or a MAC EEPROM), device certificate or key pair generated on the device, calibration. Store in a factory partition, eMMC boot area or OTP; store the same record in the factory database.
4. Fuse secure boot only after the board passed test; record fuse values per serial number.
5. Program in parallel where the tool supports it.

### 9.2 NXP: uuu

`uuu` (Universal Update Utility, mfgtools 3.0) talks to the i.MX ROM's serial download mode and to U-Boot's fastboot:

```sh
uuu -lsusb                          # list connected known devices (uuu's built-in help)
uuu u-boot.imx                      # download and run a bootloader over USB (HID)
uuu -b emmc flash.bin               # write the bootloader to the eMMC boot partition (U-Boot needs fastboot)
uuu -b emmc_all image.wic.zst       # decompress and write a whole image to eMMC
uuu script.uu                       # run a command list; uuu -s opens a shell
```

It supports multiple devices and a daemon mode for production lines (mfgtools README); `-m <usbpath>` limits it to given USB ports and `-ms <serial_no>` to a serial-number prefix (uuu built-in help).

### 9.3 ST: STM32CubeProgrammer

The ROM's USB DFU mode loads TF-A and U-Boot into RAM; U-Boot's `stm32prog` command then writes partitions described in a flashlayout TSV file. Columns: `Opt` (`-` skip, `P` program, `E` / `D` modifiers), `Id` (0x01–0xF0, 0x01–0x03 reserved for boot binaries), `Name`, `Type` (Binary, FIP, ENV, FWU_MDATA, FileSystem, System, RawImage), `Device` (`mmc0`, `mmc1`, `nor0`, `nand0`, `ram0`, `none`), `Offset` (bytes, or `boot1` / `boot2` for eMMC boot areas), `Binary`. Empty fields are not allowed.

```sh
STM32_Programmer_CLI -c port=USB1 -d flashlayout.tsv     # program per the layout
STM32_Programmer_CLI -c port=USB1 -detach                # leave programming mode
```

(ST wiki page "STM32CubeProgrammer flashlayout"; check the flags in your CubeProgrammer version's manual.)

### 9.4 Raspberry Pi: rpiboot and the provisioner

- Fit the nRPIBOOT jumper (or drive the pin from the fixture) and connect the module's USB port to the station.
- `sudo rpiboot -d mass-storage-gadget` boots a small Linux initramfs that exposes eMMC, SD, NVMe and USB storage as USB mass storage (CM4 and CM5); then write the image with `dd` or `bmaptool` and verify.
- rpiboot also updates the bootloader EEPROM (`recovery` directory for CM4). `secure-boot-recovery` handles Pi 4-generation secure boot and OTP provisioning.
- For a secured fleet use `rpi-sb-provisioner` (section 6.4) instead of hand scripts.

## Sources

- Raspberry Pi Compute Module 5 product page, https://www.raspberrypi.com/products/compute-module-5/ : SoC, RAM, eMMC, interfaces, production until at least January 2036.
- Raspberry Pi Compute Module 4 product page, https://www.raspberrypi.com/products/compute-module-4/ : SoC, RAM, eMMC, temperature, production until at least January 2034.
- Raspberry Pi security architecture, https://www.raspberrypi.com/documentation/security/security-architecture.html : secure boot chain, BCM2711 vs BCM2712, RSA 2048, encryption limits.
- Raspberry Pi Secure Boot Provisioner, https://www.raspberrypi.com/documentation/security/secure-boot-provisioner.html : supported devices, host requirements, irreversible settings.
- raspberrypi/usbboot README, https://github.com/raspberrypi/usbboot : rpiboot modes, nRPIBOOT pins for CM4 and CM5, recovery directories.
- NXP i.MX 93 product page, https://www.nxp.com/products/i.MX93 : cores, NPU, DRAM, packages, longevity program.
- NXP i.MX 95 product page, https://www.nxp.com/products/i.MX95 : cores, security, DRAM, temperature grades.
- NXP i.MX 8M Plus product page, https://www.nxp.com/products/i.MX8MPLUS : cores, NPU, DRAM, package, temperature.
- NXP i.MX applications processors overview, https://www.nxp.com/iMX : family cores, longevity program mention.
- NXP Product Longevity program, https://www.nxp.com/products/nxp-product-information/nxp-product-programs/product-longevity:PRDCT_LONGEVITY_HM : 10 or 15 years from launch.
- ST STM32MP1 series, https://www.st.com/en/microcontrollers-microprocessors/stm32mp1-series.html : lines, cores, security option, OpenSTLinux.
- ST STM32MP2 series, https://www.st.com/en/microcontrollers-microprocessors/stm32mp2-series.html : lines, cores, M33 role, NPU, temperature.
- ST product longevity, https://www.st.com/content/st_com/en/about/quality-and-reliability/product-longevity.html : longevity tiers.
- TI AM625 product page, https://www.ti.com/product/AM625 : cores, DDR, security, temperature, packages, SDKs.
- Rockchip RK3588 page, https://www.rock-chips.com/a/en/products/RK35_Series/2022/0926/1660.html : CPU, GPU, NPU, process.
- Rockchip RK3568 page, https://www.rock-chips.com/a/en/products/RK35_Series/2021/0113/1276.html : CPU and clock, GPU, NPU, DRAM types, ECC.
- Rockchip RK3566 page, https://www.rock-chips.com/a/en/products/RK35_Series/2021/0113/1274.html : CPU, GPU, NPU, DRAM types.
- U-Boot Rockchip boards, https://docs.u-boot.org/en/latest/board/rockchip/rockchip.html : mainline board lists for RK3566, RK3568, RK3588; rkbin TPL / BL31 notes.
- U-Boot AM62 platforms, https://docs.u-boot.org/en/latest/board/ti/am62x_sk.html : boot images, GP / HS-FS / HS-SE file names, OSPI offsets, raw eMMC boot.
- U-Boot TI K3 generic guide, https://docs.u-boot.org/en/latest/board/ti/k3.html : GP, HS-FS, HS-SE meaning, image authentication.
- TI Processor SDK Linux AM62x, U-Boot general information, https://software-dl.ti.com/processor-sdk-linux/esd/AM62X/latest/exports/docs/linux/Foundational_Components/U-Boot/UG-General-Info.html : tiboot3.bin and tispl.bin contents, SD boot partition files.
- BeaglePlay, https://www.beagleboard.org/boards/beagleplay : AM625 SoC.
- BeagleBone Black, https://www.beagleboard.org/boards/beaglebone-black : AM3358 SoC.
- linux-sunxi mainlining effort, https://linux-sunxi.org/Linux_mainlining_effort : Allwinner mainline status by SoC.
- Microchip SAM9X60D1G, https://www.microchip.com/en-us/product/SAM9X60D1G : integrated 1 Gbit DDR2, core.
- Microchip SAM9X60, https://www.microchip.com/en-us/product/SAM9X60 : core and clock.
- Microchip ATSAMA5D27, https://www.microchip.com/en-us/product/ATSAMA5D27 : Cortex-A5 at 500 MHz, DDR2 / DDR3L / LPDDR2 / LPDDR3.
- Microchip ATSAMA5D27C-D1G, https://www.microchip.com/en-us/product/ATSAMA5D27C-D1G : 1 Gbit DDR2 variant.
- Microchip ATSAMA5D27C-LD2G, https://www.microchip.com/en-us/product/ATSAMA5D27C-LD2G : 2 Gbit LPDDR2 variant.
- Microchip Linux OS for MPUs, https://www.microchip.com/en-us/products/microprocessors/32-bit-mpus/linux_os_for_mpus : mainlining since 2004, Buildroot and Yocto.
- Microchip Linux4SAM tool page, https://www.microchip.com/en-us/development-tool/linux4sam-org : Linux4SAM as Microchip's Linux software site for its MPUs.
- kernel.org releases, https://www.kernel.org/category/releases.html and https://www.kernel.org/ : longterm kernels and projected EOL, current versions.
- U-Boot i.MX 8M Plus EVK, https://docs.u-boot.org/en/latest/board/nxp/imx8mp_evk.html : flash.bin inputs, SD offset.
- U-Boot i.MX 93 EVK, https://docs.u-boot.org/en/latest/board/nxp/imx93_11x11_evk.html : AHAB container, TF-A, SD offset.
- U-Boot environment, https://docs.u-boot.org/en/latest/usage/environment.html : default environment, text files, env save.
- U-Boot env Kconfig, https://raw.githubusercontent.com/u-boot/u-boot/master/env/Kconfig : ENV_REDUNDANT, ENV_WRITEABLE_LIST, storage options.
- U-Boot boot count limit, https://docs.u-boot.org/en/latest/api/bootcount.html : bootcount, bootlimit, altbootcmd, upgrade_available.
- U-Boot bootcount Kconfig, https://raw.githubusercontent.com/u-boot/u-boot/master/drivers/bootcount/Kconfig : backends.
- TF-A STM32MP common docs, https://raw.githubusercontent.com/ARM-software/arm-trusted-firmware/master/docs/plat/st/stm32mpus.rst : boot sequence, FIP, partitions, PSA FWU A/B.
- TF-A STM32MP1 docs, https://raw.githubusercontent.com/ARM-software/arm-trusted-firmware/master/docs/plat/st/stm32mp1.rst : BL2 / BL32 / BL33, FIP contents, Trusted Board Boot certificates.
- Foundries.io, i.MX secure boot on HABv4 devices, https://docs.foundries.io/86/reference-manual/security/secure-boot-imx-habv4.html : hab_status values, i.MX 8M Mini SEC_CONFIG fuse, AN4581.
- Variscite, i.MX 93 high assurance boot, https://dev.variscite.com/dart-mx93/mx93-yocto-scarthgap-6.6.y_2.2.2-v1.0/high-assurance-boot/ : AHAB flow, ahab_status, ahab_close, AN12312.
- RAUC integration guide, https://rauc.readthedocs.io/en/latest/integration.html : U-Boot variables, fw_env.config example.
- RAUC basics, https://rauc.readthedocs.io/en/latest/basic.html : watchdog and bootloader needed to detect failed boots.
- Linux MTD UBIFS FAQ, http://www.linux-mtd.infradead.org/faq/ubifs.html : UBIFS only on UBI, JFFS2 for small flash, UBI commands.
- Kernel docs, MMC tools, https://docs.kernel.org/driver-api/mmc/mmc-tools.html : mmc-utils features.
- Debian manual page mmc(1), trixie, https://manpages.debian.org/trixie/mmc-utils/mmc.1.en.html : enh_area set, gp create and write_reliability set are one-time programmable.
- NXP mfgtools (uuu), https://github.com/nxp-imx/mfgtools : commands, scripts, multi-device.
- NXP mfgtools uuu source, built-in help, https://raw.githubusercontent.com/nxp-imx/mfgtools/master/uuu/uuu.cpp : `-lsusb`, `-m`, `-ms` options.
- ST wiki (ecosystem v3), STM32MP15 ROM code secure boot, https://wiki.st.com/stm32mpu-ecosystem-v3/wiki/STM32MP15_ROM_code_secure_boot : ECDSA curves, OTP words for the key hash and closing, KeyGen and Signing Tool, header fields.
- ST wiki, STM32CubeProgrammer flashlayout, https://wiki.st.com/stm32mpu/wiki/STM32CubeProgrammer_flashlayout : TSV columns and CLI commands.
