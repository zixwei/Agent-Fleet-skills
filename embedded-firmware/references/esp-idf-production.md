# ESP-IDF production setup

Use this file to turn an ESP-IDF (or Arduino-as-component) project into a product build: pick and pin the ESP-IDF release, lay out the partition table, layer `sdkconfig.defaults` per build type, enable app rollback and anti-rollback, plan Secure Boot V2, flash encryption, NVS encryption and the eFuses they burn, keep core dumps, watch the size budget, and program units on a production line with per-unit NVS data. Elsewhere: ESP-IDF install, project layout, the NVS API and the basic OTA call sequence in `embedded-firmware/references/vendor-sdks.md` section 1; lock levels of every family and core dump decoding basics in `embedded-firmware/references/flashing-and-debugging.md` sections 5.3 and 6.4; signed-update principles and MCUboot in `embedded-firmware/references/mcuboot-and-secure-ota.md`; the guarded web upload in `embedded-firmware/references/webui-and-ota.md` section 7; the build-flash-verify loop in `embedded-firmware/references/dev-loop.md`; strapping pins and USB wiring in `pcb-design/references/esp32-hardware.md`; chip differences in `microcontrollers/references/esp-family.md`. Partition templates: `embedded-firmware/examples/partitions/`.

## Quick rules

- ESP-IDF v6.1 (27 August 2026) is the current stable release as of October 2026. Each minor release is supported for 30 months: 12 months of service, then 18 months of maintenance. Pin a release tag in the README and CI; use v5.5.x only while Arduino-as-component needs it.
- Decide the partition table before the first unit ships. An ordinary app OTA rewrites one app slot; the bootloader and the table stay as they are in the field.
- App partitions start on 64 KB (0x10000) boundaries, data partitions on 4 KB boundaries, `otadata` is exactly 0x2000, a read-write NVS partition is at least 0x3000. Validate every CSV with `gen_esp32part.py --flash-size <size>` (the build runs it).
- Leave out `factory` and `test` app partitions when anti-rollback may ever be enabled; it does not support them.
- Commit `sdkconfig.defaults`, the per-target file and one file per build type (development, release, secure release); build releases from a clean folder in CI, never from a developer's `sdkconfig`.
- Enable `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE` in every product and call `esp_ota_mark_app_valid_cancel_rollback()` only after the self-test passes. A reset before confirmation rolls back.
- Anti-rollback needs three things: rollback enabled, `CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK`, and a `secure_version` in the image (`CONFIG_BOOTLOADER_APP_SECURE_VERSION`) checked against an eFuse field. The field has 32 bits on ESP32 and 16 on ESP32-S3: that many security bumps for the life of the chip.
- For a product that must resist tampering, use Secure Boot V2 together with flash encryption in release mode. Release mode is permanent; every `espefuse burn-*` command and the security eFuses the bootloader burns on first boot are irreversible.
- Rehearse the whole security flow with virtual eFuses (`CONFIG_EFUSE_VIRTUAL`, plus `CONFIG_EFUSE_VIRTUAL_KEEP_IN_FLASH` to survive resets) and `espefuse --virt`, then on three to five sacrificial boards, before the first production unit.
- Turn on NVS encryption whenever flash encryption is on (Wi-Fi credentials live in NVS). On chips with the HMAC peripheral, the HMAC-based scheme protects NVS without flash encryption.
- Keep signing keys off the build machine: offline or in an HSM, with a written backup and rotation plan. Up to three Secure Boot V2 keys can be enrolled on most chips (one on ESP32 and ESP32-C2).
- Check the bootloader size after enabling security: it must fit below `CONFIG_PARTITION_TABLE_OFFSET` (0x8000 bytes on S3/C3/C6 with the default table offset, 0x7000 on ESP32), and Secure Boot V2 caps it at 48 KB plus the 4 KB signature.
- Store core dumps to flash, archive the ELF, map file and `sdkconfig` of every release, and fail CI when the app exceeds its slot budget.
- Write per-unit data (serial number, calibration, keys) into a separate NVS partition generated on the production station with `mfg_gen.py`; never compile it into the image.
- Verify every security eFuse on the line with `espefuse summary` and store the output with the unit's MAC and serial number.

## 1. Version and support

| Release line | Latest release | Date | Status (October 2026) |
| --- | --- | --- | --- |
| v6.1 | v6.1 | 27 Aug 2026 | current stable, marked Latest on GitHub |
| v6.0 | v6.0.3 | 2 Sep 2026 | supported |
| v5.5 | v5.5.5 | 17 Jul 2026 | supported; the line Arduino-ESP32 3.3.x targets as a component |
| v5.3 | v5.3.6 | 15 Sep 2026 | supported, older |
| v5.2 | v5.2.8 | 11 Sep 2026 | end of life in August 2026 per its release notes |

Support policy: every major and minor release is supported for 30 months after its first stable release, split into Service (12 months, recommended for new projects) and Maintenance (18 months, not recommended for new projects). Computed for v6.1: service until about August 2027, support until about February 2029. Start new products on v6.1 and move to the next minor release while v6.1 is still in its service period. Install with the ESP-IDF Installation Manager (`vendor-sdks.md` section 1).

## 2. Partition tables

### 2.1 Rules

| Item | Rule (ESP-IDF v6.1) |
| --- | --- |
| Table location | `CONFIG_PARTITION_TABLE_OFFSET`, default 0x8000; 0xC00 bytes of entries plus an MD5, occupying one 0x1000 sector, so the first partition starts at 0x9000 or later |
| Entries | at most 95 |
| App partitions | offset aligned to 0x10000 (64 KB); size a multiple of 0x1000 |
| Data partitions | offset and size aligned to 0x1000 (4 KB) |
| `otadata` (data, ota) | exactly 0x2000 (two sectors) |
| NVS | at least 0x3000 read-write (0x6000 or more with Wi-Fi plus application data); a `readonly` NVS partition may be 0x1000 |
| Blank offset | placed after the previous partition (apps rounded up to 64 KB); moving the table moves every blank-offset partition |
| Sizes | decimal, hex (`0x`), or `K` / `M` suffixes |
| Flags | `encrypted` (encrypted when flash encryption is on; app, bootloader, table, `otadata` and `nvs_keys` are always encrypted), `readonly` (data partitions except `ota` and `coredump`); combine as `encrypted:readonly` |
| Data subtypes | `ota`, `phy`, `nvs`, `coredump`, `nvs_keys`, `efuse`, `undefined`, `fat`, `spiffs`, `littlefs` |
| Bootloader | at 0x1000 on ESP32 (limit 0x7000 bytes before a table at 0x8000); at 0x0 on ESP32-S3, C3 and C6 (limit 0x8000) |

ESP-IDF v6.1's `gen_esp32part.py` also knows `bootloader` and `partition_table` partition types (subtypes `primary`, `ota`, `recovery`) and TEE subtypes; they serve field updates of those regions and ESP-TEE builds. Read the OTA guide of the release in use before relying on them.

### 2.2 Size the app slots

The signed image of a Secure Boot V2 build is the application padded to the 64 KB flash MMU page, plus a 4 KB signature sector. Size each OTA slot as:

slot ≥ align_up(app_size × (1 + growth), 64 KB) + 4 KB, rounded up to 64 KB when the next partition is an app

Worked example: the application binary is 1,373,000 bytes; allow 30 % growth over the product's life. 1,373,000 × 1.3 = 1,784,900 bytes, aligned up to 64 KB = 1,835,008 bytes (0x1C0000), plus 4 KB = 0x1C1000; the next partition is an app, so round to 0x1D0000. Read the other way, the 4 MB template's 0x1C0000 slot (1,835,008 bytes) holds an application of at most 1,835,008 / 1.3 = 1,411,544 bytes with 30 % headroom and no Secure Boot, and 1,769,472 / 1.3 = 1,361,132 bytes with Secure Boot V2 (the signature sector costs one 64 KB step). This example application needs the 8 MB template.

### 2.3 The templates

All three files in `embedded-firmware/examples/partitions/` use the default table offset 0x8000, two equal OTA slots, no factory partition (anti-rollback compatible), a per-unit `fctry` NVS partition, an `nvs_keys` partition for flash-encryption-based NVS encryption and a 64 KB encrypted-when-enabled core dump partition. Each passes ESP-IDF v6.1's `gen_esp32part.py` with `--flash-size` and `--secure v2`, and fills its flash exactly.

| Partition | Purpose | 4 MB | 8 MB | 16 MB |
| --- | --- | --- | --- | --- |
| `nvs` (data, nvs) | settings, Wi-Fi credentials | 0x9000, 0x5000 | 0x9000, 0x5000 | 0x9000, 0x5000 |
| `otadata` (data, ota) | which slot boots | 0xE000, 0x2000 | 0xE000, 0x2000 | 0xE000, 0x2000 |
| `ota_0` (app) | slot A | 0x10000, 0x1C0000 (1.75 MB) | 0x10000, 0x300000 (3 MB) | 0x10000, 0x400000 (4 MB) |
| `ota_1` (app) | slot B | 0x1D0000, 0x1C0000 | 0x310000, 0x300000 | 0x410000, 0x400000 |
| `storage` (data, littlefs) | files, web assets, logs | 0x390000, 0x59000 (356 KB) | 0x610000, 0x1D9000 (1.85 MB) | 0x810000, 0x7D9000 (7.85 MB) |
| `fctry` (data, nvs, readonly) | per-unit data from `mfg_gen.py` | 0x3E9000, 0x6000 | 0x7E9000, 0x6000 | 0xFE9000, 0x6000 |
| `nvs_keys` (data, nvs_keys, encrypted) | NVS encryption keys (flash-encryption scheme) | 0x3EF000, 0x1000 | 0x7EF000, 0x1000 | 0xFEF000, 0x1000 |
| `coredump` (data, coredump, encrypted) | last crash | 0x3F0000, 0x10000 | 0x7F0000, 0x10000 | 0xFF0000, 0x10000 |

The 4 MB file, for reference:

```
# Name,   Type, SubType,  Offset,   Size,     Flags
nvs,      data, nvs,      0x9000,   0x5000,
otadata,  data, ota,      0xE000,   0x2000,
ota_0,    app,  ota_0,    0x10000,  0x1C0000,
ota_1,    app,  ota_1,    0x1D0000, 0x1C0000,
storage,  data, littlefs, 0x390000, 0x59000,
fctry,    data, nvs,      0x3E9000, 0x6000,   readonly
nvs_keys, data, nvs_keys, 0x3EF000, 0x1000,   encrypted
coredump, data, coredump, 0x3F0000, 0x10000,  encrypted
```

Use one:

```
# sdkconfig.defaults
CONFIG_ESPTOOLPY_FLASHSIZE_8MB=y
CONFIG_PARTITION_TABLE_CUSTOM=y
CONFIG_PARTITION_TABLE_CUSTOM_FILENAME="partitions_8mb_ota.csv"
```

Adapt them: drop `storage` if the product has no files; drop `nvs_keys` when NVS encryption uses the HMAC scheme or is off; keep `fctry` read-only from the application (open it with `nvs_flash_init_partition("fctry")` and `NVS_READONLY`). The same CSV works in Arduino-ESP32 (`partitions.csv` in the sketch folder) and PlatformIO (`board_build.partitions`), as long as the core's tools understand the `littlefs` subtype and the `readonly` flag (ESP-IDF 5.x based cores).

### 2.4 Check a table

```sh
idf.py partition-table                         # build and print the table
python $IDF_PATH/components/partition_table/gen_esp32part.py --flash-size 8MB --secure v2 \
    partitions_8mb_ota.csv /tmp/pt.bin        # validate offline; errors name the overlapping entry
python $IDF_PATH/components/partition_table/gen_esp32part.py /tmp/pt.bin   # binary back to CSV
```

`embedded-firmware/scripts/tests/test_partitions.py` checks the templates against the same rules without ESP-IDF installed.

### 2.5 When the bootloader no longer fits

Secure Boot V2, flash encryption and verbose bootloader logs grow the second-stage bootloader. The build fails with "Bootloader binary size [..] is too large for partition table offset". In order:

1. Set the bootloader to optimise for size (`CONFIG_BOOTLOADER_COMPILER_OPTIMIZATION_SIZE`, check the name in menuconfig of the release in use) and lower `CONFIG_BOOTLOADER_LOG_LEVEL` to Warning or Error.
2. If still too large, raise `CONFIG_PARTITION_TABLE_OFFSET` (a multiple of 0x1000). With explicit offsets in the CSV, no partition may start below the new offset + 0x1000. Secure Boot V2 limits the bootloader to 48 KB (0xC000) plus its 4 KB signature in any case.

A table at 0xC000 leaves no room for NVS and `otadata` before the first app at 0x10000, so move them after the apps; the bootloader finds `otadata` by type, not position. This 4 MB variant passes `gen_esp32part.py --offset 0xC000 --secure v2`:

```
# CONFIG_PARTITION_TABLE_OFFSET=0xC000 (bootloader up to 0xC000 bytes on S3/C3/C6)
# Name,   Type, SubType,  Offset,   Size,     Flags
ota_0,    app,  ota_0,    0x10000,  0x1C0000,
ota_1,    app,  ota_1,    0x1D0000, 0x1C0000,
nvs,      data, nvs,      0x390000, 0x6000,
otadata,  data, ota,      0x396000, 0x2000,
storage,  data, littlefs, 0x398000, 0x51000,
fctry,    data, nvs,      0x3E9000, 0x6000,   readonly
nvs_keys, data, nvs_keys, 0x3EF000, 0x1000,   encrypted
coredump, data, coredump, 0x3F0000, 0x10000,  encrypted
```

Choose the offset before the first shipment: units in the field keep their bootloader and table.

## 3. sdkconfig.defaults per build type

Layer the defaults. ESP-IDF reads `SDKCONFIG_DEFAULTS` as a semicolon-separated list; later files override earlier ones. It also loads `sdkconfig.defaults.<target>` automatically when `sdkconfig.defaults` exists.

```
project/
  sdkconfig.defaults            # common to every build
  sdkconfig.defaults.esp32s3    # target-specific (flash, PSRAM, console)
  sdkconfig.dev                 # development additions
  sdkconfig.release             # release additions
  sdkconfig.secure              # release plus security (only after rehearsal)
```

```sh
# one build folder and one generated sdkconfig per build type
idf.py -B build-dev -D SDKCONFIG=build-dev/sdkconfig \
       -D SDKCONFIG_DEFAULTS="sdkconfig.defaults;sdkconfig.dev" build
idf.py -B build-rel -D SDKCONFIG=build-rel/sdkconfig \
       -D SDKCONFIG_DEFAULTS="sdkconfig.defaults;sdkconfig.release" build
idf.py -B build-sec -D SDKCONFIG=build-sec/sdkconfig \
       -D SDKCONFIG_DEFAULTS="sdkconfig.defaults;sdkconfig.release;sdkconfig.secure" build
```

Common (`sdkconfig.defaults`):

```
CONFIG_ESPTOOLPY_FLASHSIZE_8MB=y
CONFIG_PARTITION_TABLE_CUSTOM=y
CONFIG_PARTITION_TABLE_CUSTOM_FILENAME="partitions_8mb_ota.csv"
CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE=y
CONFIG_ESP_TASK_WDT_EN=y
CONFIG_ESP_TASK_WDT_PANIC=y
CONFIG_ESP_INT_WDT=y
CONFIG_ESP_COREDUMP_ENABLE_TO_FLASH=y
CONFIG_ESP_CONSOLE_UART_BAUDRATE=115200
CONFIG_APP_PROJECT_VER_FROM_CONFIG=y
CONFIG_APP_PROJECT_VER="1.4.0"
```

Development (`sdkconfig.dev`):

```
CONFIG_COMPILER_OPTIMIZATION_DEBUG=y
CONFIG_LOG_DEFAULT_LEVEL_DEBUG=y
CONFIG_ESP_SYSTEM_PANIC_PRINT_HALT=y        # keep state for a debugger
CONFIG_HEAP_POISONING_COMPREHENSIVE=y
CONFIG_FREERTOS_CHECK_STACKOVERFLOW_CANARY=y
# CONFIG_EFUSE_VIRTUAL=y                    # only in the security rehearsal build
```

Release (`sdkconfig.release`):

```
CONFIG_COMPILER_OPTIMIZATION_SIZE=y
CONFIG_COMPILER_OPTIMIZATION_ASSERTIONS_SILENT=y
CONFIG_LOG_DEFAULT_LEVEL_WARN=y
CONFIG_LOG_MAXIMUM_LEVEL_INFO=y
CONFIG_BOOTLOADER_LOG_LEVEL_WARN=y
CONFIG_ESP_SYSTEM_PANIC_PRINT_REBOOT=y
CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK=y
CONFIG_BOOTLOADER_APP_SECURE_VERSION=1
```

Secure release (`sdkconfig.secure`), after the rehearsal in section 9:

```
CONFIG_SECURE_BOOT=y
CONFIG_SECURE_BOOT_V2_ENABLED=y
CONFIG_SECURE_BOOT_BUILD_SIGNED_BINARIES=n  # sign on the signing host or HSM (section 6.3)
CONFIG_SECURE_FLASH_ENC_ENABLED=y
CONFIG_SECURE_FLASH_ENCRYPTION_MODE_RELEASE=y
CONFIG_SECURE_ENABLE_SECURE_ROM_DL_MODE=y   # or CONFIG_SECURE_DISABLE_ROM_DL_MODE=y
CONFIG_NVS_ENCRYPTION=y
CONFIG_NVS_SEC_KEY_PROTECT_USING_HMAC=y     # chips with the HMAC peripheral
CONFIG_NVS_SEC_HMAC_EFUSE_KEY_ID=4          # a key block you planned (section 9.3)
```

Every symbol above appears in the ESP-IDF v6.1 Kconfig sources or configuration reference, except `CONFIG_BOOTLOADER_COMPILER_OPTIMIZATION_SIZE`, `CONFIG_HEAP_POISONING_COMPREHENSIVE`, `CONFIG_FREERTOS_CHECK_STACKOVERFLOW_CANARY` and `CONFIG_APP_PROJECT_VER_FROM_CONFIG`, which were not rechecked for v6.1. After changing defaults, run `idf.py -B <dir> fullclean` and build again, then diff the generated `sdkconfig` against the previous release's archived copy.

## 4. App rollback

With `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`, `esp_ota_set_boot_partition()` marks the new image `ESP_OTA_IMG_NEW`. The bootloader boots it once and changes the state to `ESP_OTA_IMG_PENDING_VERIFY`. If the application does not confirm before the next reset (crash, watchdog, power loss), the bootloader marks it `ESP_OTA_IMG_ABORTED` and boots the previous image.

| State | Bootable | Set by |
| --- | --- | --- |
| `ESP_OTA_IMG_NEW` | once | `esp_ota_set_boot_partition()` with rollback enabled |
| `ESP_OTA_IMG_PENDING_VERIFY` | no (reverts) | the bootloader, on that first boot |
| `ESP_OTA_IMG_VALID` | yes | `esp_ota_mark_app_valid_cancel_rollback()` |
| `ESP_OTA_IMG_INVALID` | no | `esp_ota_mark_app_invalid_rollback()` / `..._and_reboot()` |
| `ESP_OTA_IMG_ABORTED` | no | the bootloader, after a reset without confirmation |
| `ESP_OTA_IMG_UNDEFINED` | yes | `esp_ota_set_boot_partition()` with rollback disabled |

```c
#include "esp_ota_ops.h"

static void confirm_image_after_self_test(void) {
    const esp_partition_t *running = esp_ota_get_running_partition();
    esp_ota_img_states_t state;
    if (esp_ota_get_state_partition(running, &state) != ESP_OK || state != ESP_OTA_IMG_PENDING_VERIFY) {
        return;                                    /* not a fresh update */
    }
    if (self_test_passed()) {                      /* peripherals answer, settings load, control loop ran */
        esp_ota_mark_app_valid_cancel_rollback();  /* also burns the new secure_version, see section 5 */
        printf("[PASS] update-confirm\n");
    } else {
        printf("[FAIL] update-confirm self-test\n");
        esp_ota_mark_app_invalid_rollback_and_reboot();
    }
}
```

Design the self-test:

- Check what the new image could have broken: every peripheral answers, the settings and counters load and pass their CRC, the control loop ran a few hundred cycles, the update channel works (the device can fetch the next update).
- Do not make confirmation depend on a server that may be down at the site; a site outage would roll every unit back. Confirm on local checks and report network problems separately.
- Keep the task watchdog running during the self-test, so a hung image resets and rolls back.
- `esp_ota_check_rollback_is_possible()` tells whether another bootable image exists before the application gives up on the running one.
- Arduino-ESP32: the core confirms a pending image inside `initArduino()`, before `setup()`, unless the sketch overrides the weak hook `bool verifyRollbackLater() { return true; }` (or makes `verifyOta()` return false). Override it and confirm yourself after the self-test, otherwise rollback protects nothing. The core's code tests `CONFIG_APP_ROLLBACK_ENABLE`, the older name of the rollback option, so it only applies when the bootloader in use was built with rollback.

## 5. Anti-rollback (secure_version)

Anti-rollback stops a valid but older, vulnerable image from booting. It is separate from the human version string.

| Item | Detail |
| --- | --- |
| Options | `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE` (required), `CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK`, `CONFIG_BOOTLOADER_APP_SECURE_VERSION` (the image's security version), `CONFIG_BOOTLOADER_APP_SEC_VER_SIZE_EFUSE_FIELD` (shorten the eFuse field) |
| Where the version lives | `secure_version` in the image's `esp_app_desc_t` |
| What it is compared with | an eFuse field written as a thermometer code: ESP32 32 bits (in EFUSE_BLK3_RDATA4_REG, coding scheme NONE only), ESP32-S3 16 bits; check the OTA page of other chips |
| When the eFuse is written | when the application calls `esp_ota_mark_app_valid_cancel_rollback()`; also at boot when `otadata` is blank and a higher version was flashed over serial |
| Partition table | no `factory` or `test` app partitions |
| Testing | `CONFIG_BOOTLOADER_EFUSE_SECURE_VERSION_EMULATE` with virtual eFuses |

Rules:

- Before downloading an image, read `secure_version` from its first block and call `esp_efuse_check_secure_version()`; abort early when the image would be refused.
- Bump `secure_version` only for a security fix that must not be undone. With 16 steps on ESP32-S3, one bump a year lasts 16 years; record each bump in the release notes.
- Keep `CONFIG_APP_PROJECT_VER` (what people read) and `secure_version` (what the eFuse enforces) separate.
- Without Secure Boot, anyone with serial download access can flash an older bootloader that does not check the counter. Anti-rollback is a security control only together with Secure Boot and a locked download mode (common practice reasoning).

## 6. Secure Boot V2

### 6.1 What it checks and which scheme

The ROM verifies the second-stage bootloader's signature, the bootloader verifies the application, and the OTA code verifies a new image's signature before switching to it. Public key digests sit in eFuse.

| Chip | Schemes | Keys | Notes |
| --- | --- | --- | --- |
| ESP32 | RSA-3072 (RSA-PSS) | 1 | needs chip revision ECO V3 or later |
| ESP32-S2 | RSA-3072 | 3, revocable | |
| ESP32-S3 | RSA-3072 | 3, revocable | |
| ESP32-C2 | ECDSA P-192 or P-256 (P-256 recommended) | 1 | ECDSA only |
| ESP32-C3 | RSA-3072 | 3, revocable | revision v0.3 and later |
| ESP32-C5 | RSA-3072, ECDSA P-256 or P-384 | 3 | one algorithm per device |
| ESP32-C6, H2, P4 | RSA-3072 or ECDSA P-256 | 3 | one algorithm per device |

Espressif's timing for the ROM's check on ESP32-C6 at 40 MHz: about 10.2 ms for RSA-3072 against 83.9 ms for ECDSA P-256. Espressif recommends RSA where boot time matters and ECDSA where key length matters.

### 6.2 eFuses Secure Boot V2 sets

On first boot with Secure Boot enabled the bootloader (or `espefuse` on the station) programs:

- `SECURE_BOOT_EN`;
- `KEY_PURPOSE_x = SECURE_BOOT_DIGESTx` and `BLOCK_KEYx` = SHA-256 digest of each public key, write-protected but not read-protected;
- `KEY_REVOKEx` for unused digest slots (revoke them before a unit leaves the factory);
- JTAG disabled, and ROM download mode switched to Secure Download Mode or disabled (`CONFIG_SECURE_UART_ROM_DL_MODE` choice);
- optionally `SECURE_BOOT_AGGRESSIVE_REVOKE`, which revokes a key as soon as one verification fails. It can brick a device that meets a corrupted image; leave it off unless the threat model needs it.

### 6.3 Keys and signing

```sh
# key generation on the offline signing host (Espressif recommends OpenSSL or an HSM for production)
openssl genrsa -out sb_rsa3072_k0.pem 3072                          # RSA-3072 chips
openssl ecparam -name prime256v1 -genkey -noout -out sb_p256_k0.pem # ECDSA P-256 chips
idf.py secure-generate-signing-key sb_dev.pem                        # development keys only
```

- Development: `CONFIG_SECURE_BOOT_BUILD_SIGNED_BINARIES=y` with `CONFIG_SECURE_BOOT_SIGNING_KEY` pointing outside the repository.
- Production: build unsigned (`=n`), copy the binaries (bootloader and app) to the signing host, sign there, check, and bring back only signed binaries. Espressif's guide recommends remote signing or an HSM so the key never sits on the build machine, and warns that key generation and signing must not be observable by third parties. With esptool 5.5.0 (run in October 2026):

```sh
espsecure sign-data --version 2 --keyfile sb_rsa3072_k0.pem --output app-signed.bin app.bin
espsecure sign-data --version 2 --append-signatures --keyfile sb_rsa3072_k1.pem \
    --output app-signed2.bin app-signed.bin        # second key's signature in the same sector
espsecure signature-info-v2 app-signed2.bin       # "Signature block 0 is valid (RSA)" and key digests
espsecure sign-data --version 2 --hsm --hsm-config hsm.cfg --output app-signed.bin app.bin   # PKCS#11 HSM (config format: --help)
```

- `idf.py secure-sign-data` and `idf.py secure-verify-signature` wrap the same tool.
- Enrol up to three keys from the start (two kept in separate safes). Rotate with conservative revocation: ship images signed by the new key, then revoke the old one with `esp_ota_revoke_secure_boot_public_key()` once every unit runs a bootloader and app that use the new key.
- With Secure Boot V2 the build does not flash the bootloader as part of `idf.py flash`; `idf.py bootloader` builds it and prints the `esptool write-flash` command to flash it once.
- Signature block: its own 4 KB sector after the image (1216 bytes used, the rest 0xFF so up to three signatures can be appended); applications are padded to the 64 KB MMU page before it.
- `CONFIG_SECURE_SIGNED_APPS_NO_SECURE_BOOT` plus `CONFIG_SECURE_SIGNED_ON_UPDATE_NO_SECURE_BOOT` check signatures on OTA only, without hardware Secure Boot. It stops a wrong image over the air, not a flash rewrite with a programmer.

## 7. Flash encryption

### 7.1 Development and release mode (ESP32-S3 names)

| Item | Development mode | Release mode |
| --- | --- | --- |
| Kconfig | `CONFIG_SECURE_FLASH_ENC_ENABLED` + `CONFIG_SECURE_FLASH_ENCRYPTION_MODE_DEVELOPMENT` | `CONFIG_SECURE_FLASH_ENC_ENABLED` + `CONFIG_SECURE_FLASH_ENCRYPTION_MODE_RELEASE` |
| `SPI_BOOT_CRYPT_CNT` (encryption on when an odd number of bits is set) | not write-protected | write-protected by the bootloader |
| Reflash over serial | yes, pre-encrypted: `idf.py encrypted-flash monitor` or `idf.py encrypted-app-flash monitor` | no: `DIS_DOWNLOAD_MANUAL_ENCRYPT` burned; updates only by OTA, which encrypts as it writes |
| Turn encryption off | `idf.py efuse-burn SPI_BOOT_CRYPT_CNT` after disabling the option, once per chip | impossible |
| Download mode | stays as configured | Secure Download Mode by default, or permanently disabled |
| Use | lab and rehearsal | every shipped product |

ESP32 (classic) differs: the counter is `FLASH_CRYPT_CNT` (7 bits); encryption can be disabled only three times per chip in development mode; release mode burns `DISABLE_DL_ENCRYPT`, `DISABLE_DL_DECRYPT` and `DISABLE_DL_CACHE` and write-protects `FLASH_CRYPT_CNT`; permanently disabling ROM download mode needs chip revision V3 (`CONFIG_ESP32_REV_MIN` 3).

Release mode is permanent. A development-mode device can be switched to release mode later by the application, calling `esp_flash_encryption_set_release_mode()` after `esp_flash_encryption_cfg_verify_release_mode()` passes.

### 7.2 Keys and the first boot

- Key source: generated on the device by the bootloader from the hardware RNG and stored read-protected in eFuse (Espressif's recommendation), or generated on the host with `idf.py secure-generate-flash-encryption-key` and burned with `idf.py efuse-burn-key` before the first encrypted boot (needed only when the station pre-encrypts images with `idf.py secure-encrypt-flash-data`, and then the key copy must be guarded like a signing key).
- ESP32-S3 key sizes: AES-128-XTS uses one 256-bit key block (purpose `XTS_AES_128_KEY`); AES-256-XTS uses two blocks (`XTS_AES_256_KEY_1` and `_2`), selected with `--keylen 512` when the key is generated on the host.
- First boot encrypts the bootloader, partition table, `otadata`, all app partitions and every partition flagged `encrypted`, in place. Espressif quotes up to a minute for large partitions. An interrupted pass corrupts flash and needs a plaintext reflash, so the production station keeps power on and waits for `[READY]`.
- Always encrypted: bootloader, partition table, `nvs_keys`, `otadata`, all apps. The `nvs` partition type cannot take the `encrypted` flag; protect it with NVS encryption (section 8).
- Flash encryption does not stop OTA: the OTA write path encrypts on the fly.
- Combine with Secure Boot V2; Espressif recommends both, so an attacker cannot selectively corrupt flash before boot.

## 8. NVS encryption

| Scheme | Key storage | Needs flash encryption | Kconfig |
| --- | --- | --- | --- |
| Flash-encryption based | XTS keys in an `nvs_keys` partition (4 KB, `encrypted` flag) | yes | `CONFIG_NVS_ENCRYPTION`, `CONFIG_NVS_SEC_KEY_PROTECT_USING_FLASH_ENC` |
| HMAC based | XTS keys derived at run time from an HMAC key in one eFuse block (purpose `HMAC_UP`) | no | `CONFIG_NVS_ENCRYPTION`, `CONFIG_NVS_SEC_KEY_PROTECT_USING_HMAC`, `CONFIG_NVS_SEC_HMAC_EFUSE_KEY_ID` (0 to 5, must be set before building) |

- The HMAC scheme needs the HMAC peripheral: present on ESP32-S3 (confirmed in its documentation) and other newer chips; the original ESP32 has none. Check that the chip's documentation has an HMAC page before choosing it.
- `nvs_flash_init()` creates keys for the default partition on first use (`nvs_flash_generate_keys_v2()` for the HMAC scheme); `nvs_flash_secure_init_partition()` opens other partitions with keys the application supplies and does not generate them.
- Espressif: enable NVS encryption whenever flash encryption is on, because the Wi-Fi driver stores credentials in the default NVS partition.
- Per-unit NVS data generated on the station must be encrypted with the same scheme: `nvs_partition_gen.py encrypt` or `mfg_gen.py generate --keygen` (flash-encryption scheme) or with `--key_protect_hmac --kp_hmac_inputkey <key>` (HMAC scheme, the same HMAC key that is burned into the unit).

## 9. eFuse planning and irreversible operations

eFuse bits change only from 0 to 1. There is no undo, and a wrong burn can brick a chip (esptool documentation).

### 9.1 espefuse commands (esptool v5 names)

| Command | Effect | Reversible |
| --- | --- | --- |
| `espefuse summary` / `idf.py efuse-summary` | print every field | read only |
| `espefuse dump` / `idf.py efuse-dump` | raw register dump | read only |
| `espefuse get-custom-mac`, `adc-info`, `check-error` | read values, check for encoding errors | read only |
| `espefuse burn-efuse NAME VALUE` | program any field (security bits, counters, strapping overrides) | no |
| `espefuse burn-key BLOCK KEYFILE PURPOSE` | program a key block, set its purpose, read- and write-protect it | no |
| `espefuse burn-key-digest BLOCK KEYFILE PURPOSE` | program a Secure Boot public key digest | no |
| `espefuse burn-block-data BLOCK FILE` | program raw data into a user block | no |
| `espefuse burn-bit BLOCK BIT` | program single bits | no |
| `espefuse read-protect-efuse`, `write-protect-efuse` | lock reading or writing of a field | no |
| `espefuse set-flash-voltage` | fix the flash supply voltage strap (ESP32 VDD_SDIO) | no |
| `espefuse burn-custom-mac` | program a custom MAC | no |

Every burn asks for the word `BURN`; `--do-not-confirm` skips that and belongs only in a rehearsed station script. espefuse 5.5.0 lists exactly these commands under "Burn commands" (plus `read-protect-efuse` and `write-protect-efuse`) and the read-only ones under "Read commands". Underscore names (`burn_efuse`) still work in esptool v5 with a deprecation warning. The bootloader itself burns the Secure Boot, flash encryption, JTAG and download-mode eFuses on the first boot of a secure build; that boot is the irreversible step even when no one types `espefuse`.

### 9.2 Rehearse with virtual eFuses

1. Build the security configuration with `CONFIG_EFUSE_VIRTUAL=y` and `CONFIG_EFUSE_VIRTUAL_KEEP_IN_FLASH=y`, and add an `efuse` partition (`efuse_em, data, efuse, , 0x2000,`). eFuse writes then go to RAM and that partition; nothing is burned. Espressif notes that without real flash encryption this only simulates it: logs say flash is encrypted while it is not.
2. Rehearse `espefuse` station commands in virtual mode; `--path-efuse-file` keeps the state between commands. These ran with esptool 5.5.0 and show the planned allocation of section 9.3:

```sh
espefuse --virt -c esp32s3 --path-efuse-file rehearsal.bin --do-not-confirm \
    burn-key-digest BLOCK_KEY0 sb_rsa3072_k0.pem SECURE_BOOT_DIGEST0
espefuse --virt -c esp32s3 --path-efuse-file rehearsal.bin --do-not-confirm \
    burn-key BLOCK_KEY3 xts_key.bin XTS_AES_128_KEY BLOCK_KEY4 hmac_key.bin HMAC_UP
espefuse --virt -c esp32s3 --path-efuse-file rehearsal.bin summary --format json --file rehearsal.json
#   KEY_PURPOSE_0 = SECURE_BOOT_DIGEST0, KEY_PURPOSE_3 = XTS_AES_128_KEY, KEY_PURPOSE_4 = HMAC_UP,
#   SECURE_VERSION (16 bits on ESP32-S3) = 0x0000
```
3. Run the full station flow on three to five sacrificial boards with real eFuses, including an OTA update, a rollback, a refused downgrade and a refused unsigned image.
4. Only then build the production configuration without virtual eFuses.

### 9.3 Plan the key blocks

ESP32-S3 has six key blocks (`BLOCK_KEY0` to `BLOCK_KEY5`; `CONFIG_NVS_SEC_HMAC_EFUSE_KEY_ID` accepts 0 to 5). Allocate them on paper first:

| Use | Blocks | Example allocation |
| --- | --- | --- |
| Secure Boot V2 digests | up to 3 | KEY0, KEY1, KEY2 (`SECURE_BOOT_DIGEST0..2`) |
| Flash encryption, AES-128-XTS | 1 | KEY3 (`XTS_AES_128_KEY`) |
| NVS encryption, HMAC scheme | 1 | KEY4 (`HMAC_UP`) |
| Spare (digital signature peripheral, JTAG re-enable key) | rest | KEY5 |

Worked check: 3 + 1 + 1 = 5 of 6 blocks used, one spare. With AES-256-XTS (2 blocks) the same plan uses all six and leaves nothing for later features; decide before the first unit.

## 10. Core dumps

- Enable `CONFIG_ESP_COREDUMP_ENABLE_TO_FLASH` (choice `ESP_COREDUMP_TO_FLASH_OR_UART`); ESP-IDF selects the ELF format with a SHA-256 checksum. Size the partition for at least 20 + tasks × (12 + TCB size + largest stack) bytes; 64 KB is the usual starting point (`flashing-and-debugging.md` section 6.4).
- With flash encryption, flag the partition `encrypted`. `idf.py coredump-info` cannot read an encrypted dump from flash; read it through the application, which decrypts transparently.
- Upload dumps from the field on the next boot: `esp_core_dump_image_check()`, `esp_core_dump_image_get(&addr, &size)`, read the partition, send it, then `esp_core_dump_image_erase()`. `esp_core_dump_get_summary()` gives the faulting task and PC for a short report.
- Decode with `idf.py coredump-info -c <file>` or `idf.py coredump-debug`, using the archived ELF of that release. For a plain panic log, `embedded-firmware/scripts/decode_backtrace.py` decodes backtraces and compares the `ELF file SHA256` line with the ELF.

## 11. Size budget

```sh
idf.py size                                  # totals per memory type
idf.py size-components                       # per component (archive)
idf.py size-files                            # per object file
idf.py size --format json2 --output-file size.json   # formats: text, csv, json2, tree, raw
```

In CI, compare the application binary with its slot and fail above a threshold, for example 85 % (common practice): for a 0x1C0000 slot, 0.85 × 1,835,008 = 1,559,756 bytes. Store `size.json` with each release and look at the per-component growth when a release jumps.

## 12. Factory programming flow

| Step | Action | Pass criterion |
| --- | --- | --- |
| 1 | Power from a current-limited supply, measure idle current | inside the expected window |
| 2 | Write the merged image: `idf.py merge-bin -o factory.bin` (bootloader, table, `otadata`, app at their offsets; `--flash-offset` and `--pad-to-size` for raw output), then `esptool write-flash 0x0 factory.bin` (a merged image starts at address 0x0, padded up to the bootloader offset: 0x0 on S3/C3/C6, 0x1000 on ESP32, unless it was built with a target offset) | write and verify done |
| 3 | Generate and write the per-unit NVS image (step 3a below) at the `fctry` offset | verify done |
| 4 | Host-side key provisioning, only if the flow pre-burns keys (`espefuse burn-key`, `burn-key-digest`) | `espefuse summary` shows the keys protected |
| 5 | First boot: the bootloader burns security eFuses and encrypts flash in place; keep power, wait | `[READY] <fw> <version>` (`dev-loop.md`) |
| 6 | Self-test over the console | `[PASS] selftest` |
| 7 | Read back `espefuse -p PORT summary --format json --file <serial>.json` and the MAC | every security field as planned |
| 8 | Store MAC, serial number, firmware version, `secure_version`, eFuse summary and test log in the station database | record written |
| 9 | Label and pack | |

Step 3a, per-unit NVS with the manufacturing utility:

```
# fctry_config.csv: one namespace, then key,type,encoding (REPEAT = same value for every unit)
fctry,namespace,
serial,data,string
hw_rev,data,u8,REPEAT
cal_mv,data,u32
```

```
# fctry_values.csv: header = keys in the same order, one line per unit
serial,hw_rev,cal_mv
PC-2026-000101,3,3302
PC-2026-000102,,3297
```

```sh
python mfg_gen.py generate fctry_config.csv fctry_values.csv fctry 0x6000 --outdir out --fileid serial
#   -> out/bin/fctry-PC-2026-000101.bin ...; add --keygen (or --key_protect_hmac ...) for encrypted NVS
esptool --chip esp32s3 -p PORT write-flash 0x7E9000 out/bin/fctry-PC-2026-000101.bin   # 8 MB template offset
```

The size argument (0x6000) must equal the `fctry` partition size and be a multiple of 4096 (minimum 0x3000 for an image built by the tool). For a single image, `nvs_partition_gen.py generate <csv> <out.bin> <size>` uses a `key,type,encoding,value` CSV whose first entry is a namespace. Both tools live in ESP-IDF (`components/nvs_flash/nvs_partition_generator/` and the mass manufacturing utility); install the requirements from the ESP-IDF root.

Generate secrets (per-unit passwords, device keys) on the station from a good random source, never in the firmware source, and keep the values only in the station database and the unit.

## 13. Arduino as an ESP-IDF component

- Arduino-ESP32 3.3.12 is compatible with ESP-IDF v5.5 as a component: `idf.py add-dependency "espressif/arduino-esp32^3.3.12"`, `CONFIG_FREERTOS_HZ=1000`, rename `main.c` to `main.cpp`, and either enable "Autostart Arduino setup and loop on boot" or call `initArduino()` from `extern "C" void app_main()` and loop there.
- What it buys: the full `sdkconfig`, so rollback, anti-rollback, Secure Boot V2, flash encryption, NVS encryption and core dumps become available to a project that keeps its Arduino libraries.
- `Preferences` stores data in NVS, so NVS encryption covers it once enabled (it uses the default NVS partition).
- Override `verifyRollbackLater()` and confirm the image after your own self-test (section 4).
- Espressif marks the component path for advanced users; ESP-IDF changes can break the build. Pin both versions and keep a CI build.
- To keep using the Arduino IDE with changed settings, rebuild the core's static libraries with the Arduino lib builder; plain Arduino IDE builds use the precompiled core with its fixed `sdkconfig`.

## 14. Corrections to common advice

| Common advice | Correction |
| --- | --- |
| "Raise the version number and older firmware can no longer be installed." | Anti-rollback needs rollback enabled, `CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK`, a `secure_version` in the image's app description and the matching eFuse field; the eFuse is updated only when the new image is confirmed. `PROJECT_VER` alone protects nothing. |
| "The anti-rollback counter has 32 steps." | 32 bits on ESP32; 16 on ESP32-S3. Plan bumps accordingly. |
| "Flash encryption development mode is fine for shipping; we can switch later." | Development mode keeps serial reflashing open. Ship release mode, and know that release mode is permanent. |
| "espefuse burn commands can be undone with a chip erase." | eFuse bits go from 0 to 1 only; every `burn-*` and `*-protect-*` command is irreversible. Rehearse with virtual eFuses. |
| "`espefuse.py burn_efuse ...`" | esptool v5 spells it `espefuse burn-efuse`; underscore names and `.py` scripts still run with a deprecation warning. |
| "Flash encryption also encrypts NVS." | The `nvs` partition cannot be flagged `encrypted`; enable NVS encryption. |
| "Flash encryption rules out OTA." | OTA writes are encrypted on the fly; serial reflashing is what release mode blocks. |
| "Secure Boot V2 means ECDSA." | ESP32, S2, S3 and C3 support only RSA-3072; ESP32-C2 only ECDSA; C5, C6, H2 and P4 offer both (one per device). |
| "`idf.py flash` updates the bootloader too." | With Secure Boot V2 enabled, flash the bootloader separately with the command `idf.py bootloader` prints. |
| "Arduino OTA with rollback is safe by default." | The core confirms the image before `setup()` unless `verifyRollbackLater()` is overridden. |
| "A factory partition is a good recovery image." | It blocks anti-rollback, and an old factory image can carry the vulnerabilities an update fixed. |

## Sources

- ESP-IDF versions and support policy, https://docs.espressif.com/projects/esp-idf/en/stable/esp32/versions.html (30-month support, service and maintenance periods)
- ESP-IDF releases, https://github.com/espressif/esp-idf/releases (v6.1 27 Aug 2026, v6.0.3, v5.5.5, v5.3.6, v5.2 end of life)
- ESP-IDF partition tables, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/partition-tables.html (offsets, alignment, otadata, NVS minimum, flags, subtypes, 95 entries)
- ESP-IDF v6.1 gen_esp32part.py, https://raw.githubusercontent.com/espressif/esp-idf/v6.1/components/partition_table/gen_esp32part.py (rules used to validate the templates; bootloader and partition_table types)
- ESP-IDF partition_table and esptool_py Kconfig, https://raw.githubusercontent.com/espressif/esp-idf/master/components/partition_table/Kconfig.projbuild and .../esptool_py/Kconfig.projbuild (option names)
- ESP-IDF bootloader guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/bootloader.html and the esp32c6 version (bootloader offsets, size limit, 48 KB Secure Boot V2 limit)
- ESP-IDF OTA guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html and the esp32 version (rollback states, anti-rollback, eFuse field sizes, signed apps without Secure Boot, otatool)
- ESP-IDF Secure Boot V2, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/secure-boot-v2.html and the esp32c6 version (eFuses, key revocation, signature block, RSA/ECDSA timing, production advice)
- Espressif secure boot feature list, https://docs.espressif.com/projects/esp-iot-solution/en/latest/security_solution/secure_boot.html (schemes and key counts per chip)
- ESP-IDF flash encryption, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/security/flash-encryption.html and the esp32 version (modes, eFuses, keys, first boot, release mode)
- ESP-IDF NVS encryption, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_encryption.html (schemes, Kconfig, nvs_keys)
- ESP-IDF HMAC peripheral, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/hmac.html (key purposes)
- ESP-IDF eFuse manager, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/efuse.html (virtual eFuses, keep in flash, efuse partition)
- espefuse documentation, https://docs.espressif.com/projects/esptool/en/latest/esp32s3/espefuse/index.html (command list, BURN confirmation, --virt)
- esptool 5.5.0 from PyPI (espefuse, espsecure), run in virtual eFuse mode in October 2026, https://pypi.org/project/esptool/ (Burn and Read command groups, ESP32-S3 key blocks BLOCK_KEY0 to 5, 16-bit SECURE_VERSION, key purposes, `summary --format json`, `sign-data --append-signatures`, `--hsm`)
- esptool migration guide v5, https://docs.espressif.com/projects/esptool/en/latest/esp32s3/migration-guide.html (renamed commands)
- ESP-IDF Kconfig reference v6.1, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/kconfig-reference.html, and Kconfig sources for esp_system, esp_stdio, log, espcoredump on GitHub (option names)
- ESP-IDF core dump guide, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/core_dump.html and esp_core_dump.h on GitHub (options, partition size, encrypted dumps, application API)
- ESP-IDF build system, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/build-system.html (SDKCONFIG_DEFAULTS list and precedence, per-target defaults)
- ESP-IDF idf.py, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/idf-py.html (size formats, merge-bin)
- NVS partition generator, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/nvs_partition_gen.html (commands, CSV format, size rules, HMAC options)
- Manufacturing utility, https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/mass_mfg.html (config and values CSV, output folders, example command)
- Arduino as an ESP-IDF component, https://docs.espressif.com/projects/arduino-esp32/en/latest/esp-idf_component.html (versions, tick rate, autostart, initArduino)
- Arduino-ESP32 esp32-hal-misc.c, https://raw.githubusercontent.com/espressif/arduino-esp32/master/cores/esp32/esp32-hal-misc.c (verifyOta / verifyRollbackLater confirmation in initArduino)
