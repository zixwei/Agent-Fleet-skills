# MCUboot and secure OTA

Use this file to design a firmware update chain that cannot be tricked into running foreign or outdated code and cannot brick a unit when power fails: the principles (verify before boot, anti-rollback, confirm after self-test, power-fail safety, key management), MCUboot in depth (upgrade modes, image format and trailer, imgtool, signing in Zephyr sysbuild, confirmation, MCUmgr, encrypted images, downgrade prevention), and the vendor routes: ESP-IDF with Secure Boot V2, STM32 (X-CUBE-SBSFU, TF-M, OEMiRoT/STiRoT), RP2350 secure boot and nRF Connect SDK (NSIB, KMU). Elsewhere: ESP-IDF partitions, rollback, anti-rollback, Secure Boot V2, flash encryption and eFuses in detail in `embedded-firmware/references/esp-idf-production.md`; MCUboot and sysbuild basics in `embedded-firmware/references/rtos-and-zephyr.md` section 5.7; nRF Connect SDK setup in `embedded-firmware/references/vendor-sdks.md` section 5; the safe-state guard and web upload in `embedded-firmware/references/webui-and-ota.md` section 7; read-out protection and debug locking in `embedded-firmware/references/flashing-and-debugging.md` section 5.3; power-fail design in `embedded-firmware/references/persistence-and-power-fail.md`; verifying a flashed build in `embedded-firmware/references/dev-loop.md`.

## Quick rules

- The bootloader verifies the image signature before every boot (or at least before every swap), not only the downloader. A check in the application alone is bypassed by anyone who can write flash.
- Anti-rollback that matters is a monotonic counter in hardware (eFuse, OTP, KMU or a protected counter area). A software version comparison prevents accidents, not attacks.
- Boot a new image as a test, run a self-test, then confirm it. A reset before confirmation must bring back the previous image. Keep the watchdog running during the test.
- Make every step power-fail safe: the old image stays bootable until the new one is verified and confirmed, and swap progress is recorded so an interrupted swap resumes.
- Private signing keys live offline or in an HSM, never in the repository or on a shared CI disk. The keys bundled with MCUboot (`root-rsa-2048.pem`, `root-ec-p256.pem`, `root-ed25519.pem`) are public; replace them before any unit leaves the lab.
- Plan key rotation from day one: enrol more than one public key where the platform allows (MCUboot accepts several, ESP32 Secure Boot V2 up to three, nRF54L KMU generations, NSIB three hashes).
- In Zephyr sysbuild, set `SB_CONFIG_BOOT_SIGNATURE_TYPE_*` and `SB_CONFIG_BOOT_SIGNATURE_KEY_FILE` in `sysbuild.conf`; the build signs the application automatically. `west sign -t imgtool` is deprecated in Zephyr 4.4.0 and removed from Zephyr's main branch; call `imgtool` directly for manual signing.
- MCUboot's software downgrade prevention is `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` in the bootloader image's configuration. `CONFIG_BOOT_UPGRADE_ONLY` only selects overwrite mode and prevents nothing by itself.
- Encrypt images only when the firmware must stay confidential; encryption does not replace signing, and the decryption key sits in the bootloader, so the bootloader's flash must be read-protected.
- Lock the debug port and ROM download modes at the end of production (RDP, APPROTECT, ESP32 download mode, RP2350 debug OTP), or the whole chain can be bypassed with a probe.
- Update only from a safe machine state and with outputs held off (`webui-and-ota.md` section 7).
- Test the failure paths before release: power cut during download and during swap, unconfirmed image, image signed with the wrong key, downgrade attempt.

## 1. Secure OTA principles

### 1.1 Threats and controls

| Threat | Control | Where it runs |
| --- | --- | --- |
| Tampered or foreign image | signature over image and header, checked against a public key the attacker cannot replace | bootloader (and downloader, to fail early) |
| Old image with a known hole | anti-rollback: image security counter compared with a hardware monotonic counter | bootloader |
| Interrupted download or swap | two slots; status recorded in flash (MCUboot trailer, ESP-IDF `otadata`); resume after reset | bootloader |
| New image boots but misbehaves | test boot, self-test, explicit confirmation, watchdog; revert when unconfirmed | application plus bootloader |
| Firmware disclosure (IP, keys inside) | image encryption in transit and in the secondary slot; flash encryption or read-out protection at rest | bootloader, hardware |
| Signing key theft | offline key or HSM; several enrolled keys; revocation | process |
| Flash rewritten with a programmer | immutable first stage (ROM or protected bootloader) verifying the next stage, debug port locked, flash encrypted or read-protected | hardware |
| Update server impersonation | TLS with server authentication for the transport; the image signature still decides | application |

### 1.2 Chain of trust

Each stage verifies the next before jumping to it: an immutable root (ROM bootloader, or a first-stage bootloader in write-protected flash) verifies the second stage (MCUboot, ESP-IDF bootloader, OEMuRoT), which verifies the application. The root's public key or its hash sits where software cannot change it: eFuse (ESP32), OTP (RP2350, nRF91/nRF5340 UICR OTP), KMU (nRF54L), option-byte protected flash (STM32). An updatable second stage is allowed when the immutable first stage verifies it.

### 1.3 Update sequence

1. Check the machine state; refuse the update when busy (`webui-and-ota.md` section 7).
2. Download into the secondary slot. Check size, image header, version and security counter early; abort before writing the whole image when they are wrong.
3. Verify the hash and signature of the stored image.
4. Mark it for a test boot (MCUboot `boot_request_upgrade(BOOT_UPGRADE_TEST)`, ESP-IDF `esp_ota_set_boot_partition()` with rollback enabled).
5. Reboot. The bootloader verifies again, then swaps or switches slots, recording progress.
6. The new image runs its self-test with the watchdog on.
7. Confirm (`boot_write_img_confirmed()`, `esp_ota_mark_app_valid_cancel_rollback()`); only now raise the hardware security counter.
8. Report the new version (`[READY] <fw> <version>`, `dev-loop.md` section 5).

### 1.4 Power-fail analysis

| Power lost during | Must hold | Mechanism |
| --- | --- | --- |
| Download (step 2) | old image boots, partial image ignored | secondary slot only written; header or hash fails |
| Marking (step 4) | either old or new pending state, never neither | single flash write of the trailer magic or `otadata` sector pair |
| Swap (step 5) | resumes where it stopped | MCUboot swap status in the trailer; ESP-IDF has no swap (it switches slots) |
| Self-test (step 6) | reverts to the old image | unconfirmed image is reverted at the next reset |
| Counter update (step 7) | not before confirmation | counter written only after the image is confirmed |

Run a power-cut test: a relay cuts power at random points during 100 or more updates; every unit must boot a valid image afterwards (`testing-and-release.md` section 7, step 16).

### 1.5 Key management

- Separate development and production keys. Development keys may sit in the repository under `keys/dev/`; production private keys never do.
- Generate production keys on an offline machine or inside an HSM; record who did it and when. Keep two backups in separate places.
- Sign on a dedicated signing host or service: CI uploads the unsigned image, the signer returns the signed one and a log entry. Sign only tagged releases.
- Give each key an identifier and record which key signed which release.
- Enrol at least two public keys when the platform allows, so a lost or leaked key can be retired without bricking the fleet. Rehearse the rotation on lab units.
- Treat the image-encryption private key (it is built into the bootloader) like a signing key.

### 1.6 What the self-test confirms

Confirm on local evidence: peripherals answer, persistent records load with valid CRCs, the control loop ran for a defined time, and the update path itself works (the unit can download the next image). Do not make confirmation depend on a remote server that may be unreachable at the site. A bad image must fail the self-test or hit the watchdog before confirming.

## 2. MCUboot

MCUboot is an open-source secure bootloader for 32-bit MCUs, used by Zephyr and the nRF Connect SDK, as the base of TF-M's BL2, by Espressif's MCUboot port, by NXP's MCUXpresso SDK, and by ST's TrustZone secure-boot applications (section 4). Its release notes list version 2.5.0 as the newest section in October 2026.

### 2.1 Upgrade modes

| Mode (Zephyr sysbuild option) | How it updates | Revert if unconfirmed | Notes |
| --- | --- | --- | --- |
| Swap using offset (`SB_CONFIG_MCUBOOT_MODE_SWAP_USING_OFFSET`) | swaps primary and secondary; the secondary image starts one sector in | yes | Zephyr's default (except Espressif ESP32 SoCs); added in MCUboot 2.2.0; equal-size sectors |
| Swap using move (`..._SWAP_USING_MOVE`) | moves the primary up one sector, then swaps | yes | superseded by offset; default on Espressif ESP32 in Zephyr; STM32 boards moved to offset in Zephyr 4.4 |
| Swap using scratch (`..._SWAP_SCRATCH`) | swaps through a scratch partition | yes | works with uneven sectors; extra wear on the scratch area; MCUboot says it may be removed in future |
| Overwrite only (`..._OVERWRITE_ONLY`) | copies secondary over primary | no | simplest and fastest; no fallback if the new image fails after copying |
| Direct XIP (`..._DIRECT_XIP`, `..._DIRECT_XIP_WITH_REVERT`) | runs the newest valid image in place from either slot | only the "with revert" variant | needs images linked per slot; no image encryption |
| RAM load (`..._RAM_LOAD`, `..._RAM_LOAD_WITH_REVERT`) | copies the chosen image to RAM and runs it there | with revert variant | for external flash or MCUs that run from RAM |
| Firmware updater (`..._FIRMWARE_UPDATER`) | one application slot plus a separate updater image | no | the updater writes the application |
| Single slot (`..._SINGLE_APP`) | verifies one image; updates through serial recovery only | no | no OTA from the application |

Choose swap using offset for most Zephyr products with internal flash; overwrite only when flash is tight and a field recovery path exists (serial recovery, a technician); direct XIP when swap time or flash wear matters and images can be linked for both slots.

### 2.2 Image format and trailer

An MCUboot image is: a header (magic, load address, header size, image size, flags, version), the binary, then a TLV area with the hash, the signature, the public key or its hash, an optional security counter, dependencies and encryption key material. The header size comes from the build (Zephyr sets it); the version is `major.minor.revision+build`.

Each slot ends with a trailer that records update state:

| Field | Size | Meaning |
| --- | --- | --- |
| Swap status | max image sectors × minimum write size × 3 (× 2 for swap using offset) | progress of an interrupted swap |
| Encryption key 0 / 1 | 16 bytes each | wrapped image keys during an encrypted swap |
| Swap size | 4 bytes | bytes to swap, recorded at the start |
| Unprotected TLV sizes | 2 bytes each | for the two slots |
| Swap info | 1 byte | bits 0 to 3 swap type, bits 4 to 7 image number |
| Copy done | 1 byte | 0x01 when the image in that slot was fully copied |
| Image OK | 1 byte | 0x01 when the image is confirmed |
| Magic | 16 bytes | marks the trailer valid; layout depends on `BOOT_MAX_ALIGN` |

Swap types: `BOOT_SWAP_TYPE_TEST` (2) boots the new image once and reverts unless it confirms; `BOOT_SWAP_TYPE_PERM` (3) makes it permanent at once; `BOOT_SWAP_TYPE_REVERT` (4) restores the previous image.

### 2.3 imgtool

```sh
pip install imgtool                                        # or use mcuboot/scripts/imgtool.py from the SDK
imgtool keygen -k prod-ecdsa-p256.pem -t ecdsa-p256        # also rsa-2048, rsa-3072, ecdsa-p384, ed25519, x25519
imgtool getpub -k prod-ecdsa-p256.pem                      # public key as C source (-e pem|raw|lang-rust)
imgtool getpub -k prod-ecdsa-p256.pem -e pem -o prod-ecdsa-p256.pub.pem   # public-only PEM for builds
imgtool sign --key prod-ecdsa-p256.pem --header-size 0x200 --align 4 --version 1.4.0+12 \
    --slot-size 0x74000 --pad-header --security-counter auto app.bin app.signed.bin
imgtool verify -k prod-ecdsa-p256.pub.pem app.signed.bin   # "Image was correctly validated"
imgtool dumpinfo app.signed.bin                            # header, protected TLVs (SEC_CNT), TLVs, trailer
```

These commands were run with imgtool 2.4.0 from PyPI (October 2026); a signature check with a different key reports "No signature found for the given key". Newer imgtool in the MCUboot tree adds `keyinfo` (report whether a PEM is private or public) and `getpub --name-suffix` for embedding several keys.

| Option | Use |
| --- | --- |
| `--version` (required) | image version; downgrade prevention compares it |
| `--header-size` (required) | must match the bootloader configuration; Zephyr builds set it |
| `--pad-header` | prepend the header space when the binary was not linked with it |
| `--slot-size` | slot size (the secondary slot when slots differ) |
| `--pad` with `--confirm` | pad to the slot size with a trailer marked confirmed, for factory images written straight into the primary slot |
| `--align` | flash write alignment used by swap modes (1, 2, 4, 8, 16 or 32) |
| `--overwrite-only` | trailer layout for overwrite mode |
| `-s`, `--security-counter` | value for hardware downgrade prevention; `auto` derives it from the version |
| `-d`, `--dependencies` | `(image_id,version)` pairs for multi-image updates |
| `-E`, `--encrypt` | encrypt with the given public key (not for direct XIP or RAM load) |
| `--public-key-format` | `hash` (default) or `full` key in the TLV |
| `-k`, `--key` | signing key; `keygen -p` protects it with a password |

### 2.4 Signing in Zephyr with sysbuild

Sysbuild builds MCUboot and the application together and signs the application with the same key the bootloader embeds:

```
# sysbuild.conf (next to the application's prj.conf)
SB_CONFIG_BOOTLOADER_MCUBOOT=y
SB_CONFIG_MCUBOOT_MODE_SWAP_USING_OFFSET=y
SB_CONFIG_BOOT_SIGNATURE_TYPE_ECDSA_P256=y          # or _RSA, _ED25519; _NONE = hash check only
SB_CONFIG_BOOT_SIGNATURE_KEY_FILE="${APP_DIR}/keys/prod-ecdsa-p256.pem"
```

```
# prj.conf (application)
CONFIG_MCUBOOT_IMGTOOL_SIGN_VERSION="1.4.0+12"
CONFIG_MCUBOOT_GENERATE_CONFIRMED_IMAGE=y           # also produce a confirmed image for factory flashing
```

- `SB_CONFIG_BOOT_SIGNATURE_KEY_FILE` feeds `CONFIG_BOOT_SIGNATURE_KEY_FILE` in MCUboot (only the public part is embedded) and `CONFIG_MCUBOOT_SIGNATURE_KEY_FILE` in the application (used to sign). It accepts a comma-separated list: the first key signs, the others must be public-only PEMs of the same type and are accepted by the bootloader (rotation). Zephyr recommends anchoring relative paths at `${APP_DIR}`.
- The default key file points at an insecure development key bundled with MCUboot. A build that does not set the option is signed with a public key.
- `west flash` writes the signed images when signing is enabled. Extra imgtool arguments go in `CONFIG_MCUBOOT_EXTRA_IMGTOOL_ARGS`.
- The default signature type in MCUboot's own Kconfig is RSA (2048-bit, `BOOT_SIGNATURE_TYPE_RSA_LEN` 2048 or 3072), except Ed25519 on nRF54L15.
- `west sign`: in Zephyr 4.4.0 (14 April 2026) `west sign -t imgtool` still works but prints "west sign using imgtool is deprecated and will be removed in a future release"; on Zephyr's main branch (the 4.5 development line) its `--tool` choices are only `picotool`, `rimage` and `silabs_commander`. For a manual signature, run `imgtool sign` with the slot size and header size of the build.
- To keep the production key off the build machine, build with a development key, then re-sign the unsigned `zephyr.bin` on the signing host with `imgtool sign` and the production key; the bootloader must have been built with the production public key (`imgtool getpub` output or a public-only PEM in `SB_CONFIG_BOOT_SIGNATURE_KEY_FILE`).

### 2.5 Bootloader options set from sysbuild

Options for the MCUboot image itself go in `sysbuild/mcuboot.conf` in the application folder (or on the command line as `-Dmcuboot_CONFIG_...`):

```
# sysbuild/mcuboot.conf
CONFIG_MCUBOOT_DOWNGRADE_PREVENTION=y
CONFIG_BOOT_VALIDATE_SLOT0=y          # verify the primary slot on every boot (default y)
CONFIG_MCUBOOT_SERIAL=y               # serial recovery when the button is held at reset
CONFIG_BOOT_SERIAL_CDC_ACM=y          # recovery over USB CDC instead of a UART
```

Serial recovery lets a technician load an image through MCUboot itself (MCUmgr image upload) when the application cannot run.

### 2.6 Confirming the image

```c
#include <zephyr/dfu/mcuboot.h>
#include <zephyr/sys/reboot.h>

void update_confirm_if_pending(void) {
    if (boot_is_img_confirmed()) {
        return;                                   /* normal boot */
    }
    if (self_test_passed()) {                     /* section 1.6 */
        int rc = boot_write_img_confirmed();      /* sets Image OK; safe to call again */
        printk(rc == 0 ? "[PASS] update-confirm\n" : "[FAIL] update-confirm rc=%d\n", rc);
    } else {
        printk("[FAIL] update-confirm self-test\n");
        sys_reboot(SYS_REBOOT_COLD);              /* unconfirmed: MCUboot reverts */
    }
}

/* After a download into the secondary slot: boot it once as a test. */
int request_test_boot(void) {
    return boot_request_upgrade(BOOT_UPGRADE_TEST);   /* BOOT_UPGRADE_PERMANENT skips the revert */
}
```

`boot_write_img_confirmed_multi(image_index)` and `boot_request_upgrade_multi(image_index, permanent)` handle multi-image setups; `mcuboot_swap_type()` reports what MCUboot will do at the next reboot.

### 2.7 MCUmgr and SMP

MCUmgr is the management protocol (SMP) used to upload images, list slots, mark an image for test, confirm it and reset. Zephyr's MCUmgr server supports UART, raw UART, shell, Bluetooth LE and UDP transports; clients listed in the Zephyr documentation include AuTerm, mcumgr-client (Rust), smpmgr and smpclient (Python), mcumgr-web, mcumgr-toolkit (`mcumgrctl`) and Nordic's nRF Connect Device Manager apps.

```sh
# mcumgr-client over a serial port (default 115200 baud)
mcumgr-client -d /dev/ttyACM0 list                    # slots, versions, hashes, flags
mcumgr-client -d /dev/ttyACM0 upload app.signed.bin   # to the secondary slot
mcumgr-client -d /dev/ttyACM0 test <hash>             # boot it once
mcumgr-client -d /dev/ttyACM0 reset
mcumgr-client -d /dev/ttyACM0 test <hash> --confirm true   # confirm from the host if the app does not
```

`smpmgr` (install with pipx) offers the same over serial, BLE and UDP; read `smpmgr --help` for its sub-commands. Prefer confirmation from the application's self-test over host-side confirmation, which proves only that the image booted far enough to answer SMP.

### 2.8 Encrypted images

- Enable with `SB_CONFIG_BOOT_ENCRYPTION=y` and `SB_CONFIG_BOOT_ENCRYPTION_KEY_FILE` (defaults per signature type: `enc-ec256-priv.pem`, `enc-x25519-priv.pem`, `enc-rsa2048-priv.pem`, all development keys). AES-128 is the default (`BOOT_ENCRYPTION_ALG_AES_128`), AES-256 available.
- The image key is wrapped with ECIES-P256, X25519 or RSA-OAEP (TLVs `ENC_EC256`, `ENC_X25519`, `ENC_RSA2048`, or AES key wrap `ENC_KW`). The image stays encrypted in the secondary slot and in transit, and is decrypted into the primary slot during the swap, so the primary slot holds plaintext: protect it with read-out protection.
- Not available with signature type NONE, direct XIP or the firmware updater mode. With RAM load, the image is decrypted into RAM and verified there.

### 2.9 Downgrade prevention

| Option (MCUboot image Kconfig, upstream main) | Compares | Requirement | Notes |
| --- | --- | --- | --- |
| `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` | image versions (major, minor; must be greater) | `depends on !BOOT_DIRECT_XIP`: overwrite-only and the swap modes | software check; "only protects against some attacks" (a probe can still write an older image) |
| `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION_SECURITY_COUNTER` | image security counter instead of version (greater or equal accepted) | `MCUBOOT_DOWNGRADE_PREVENTION` and a swap mode (move, scratch or offset) | counter from `imgtool sign -s` |
| `CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION` | image security counter against a counter in trusted non-volatile storage (greater or equal accepted) | the platform implements `boot/bootutil/include/security_cnt.h` | the hardware anti-rollback; mutually exclusive with the software option (one choice) |
| `CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION_COUNTER_LIMITED` | checks the counter can still be updated before upgrading | `MCUBOOT_HW_DOWNGRADE_PREVENTION` | for OTP counters with a limited number of steps |

History matters when reading older guides: until MCUboot 1.10 the software option depended on `BOOT_UPGRADE_ONLY` (overwrite mode); 1.10 added downgrade prevention for the swap modes and the Zephyr Kconfig dependency became `!BOOT_DIRECT_XIP`. MCUboot's design document still describes the software check as an overwrite-only feature, and the nRF Connect SDK documentation (3.4.99) still pairs `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` with `SB_CONFIG_MCUBOOT_MODE_OVERWRITE_ONLY`. Follow the Kconfig of the MCUboot revision the SDK actually ships: open `bootloader/mcuboot/boot/zephyr/Kconfig` in the workspace and read the `depends on` line.

`CONFIG_BOOT_UPGRADE_ONLY` (sysbuild `SB_CONFIG_MCUBOOT_MODE_OVERWRITE_ONLY`) only selects overwrite mode. It neither compares versions nor counters.

Version comparison ignores the `+build` part unless `CONFIG_BOOT_VERSION_CMP_USE_BUILD_NUMBER` is set (nRF Connect SDK documentation). Bump major or minor for every release that must not be downgraded.

## 3. ESP-IDF OTA with Secure Boot V2 and anti-rollback

ESP-IDF does not use MCUboot by default; its own bootloader and OTA API provide the same guarantees when configured (`esp-idf-production.md` sections 4 to 7):

| Principle | ESP-IDF mechanism |
| --- | --- |
| Verify before boot | Secure Boot V2: ROM verifies the bootloader, the bootloader verifies the app; OTA verifies the new image's signature before switching |
| Anti-rollback | `CONFIG_BOOTLOADER_APP_ANTI_ROLLBACK` with `secure_version` in `esp_app_desc_t`, compared with an eFuse field (32 bits ESP32, 16 bits ESP32-S3) |
| Test boot and confirm | `CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`; `esp_ota_mark_app_valid_cancel_rollback()` after the self-test, which also raises the eFuse counter |
| Power-fail safety | two app slots plus `otadata` (two sectors); no swap, the bootloader switches slots |
| Confidentiality | flash encryption (release mode) and NVS encryption |
| Transport | `esp_https_ota` with server certificate checking |

Flow: download with `esp_https_ota` (or the `esp_ota_*` calls) after checking `esp_efuse_check_secure_version()` on the new image's descriptor; `esp_ota_end()` and `esp_ota_set_boot_partition()` verify the image (and its signature with Secure Boot V2); reboot; the bootloader verifies again; the application self-tests and confirms.

`CONFIG_SECURE_SIGNED_APPS_NO_SECURE_BOOT` with `CONFIG_SECURE_SIGNED_ON_UPDATE_NO_SECURE_BOOT` verifies signatures on OTA only. It refuses a wrong image over the air but not a flash rewrite with a programmer or the ROM loader.

Zephyr on ESP32 SoCs uses MCUboot instead (Espressif's MCUboot port; sysbuild defaults to swap using move there). Do not mix the two bootloaders' update formats in one product.

## 4. STM32 options

| Option | Series | What it is | Status (October 2026) |
| --- | --- | --- | --- |
| X-CUBE-SBSFU | non-TrustZone: STM32L4, F4, F7, G0, G4, H7, L0, L1, WB | ST's secure boot and secure firmware update package: authenticity and integrity check before execution, YMODEM loader over UART, anti-rollback, partial updates, optional STSAFE secure element | listed as Active on ST's product page |
| SBSFU and TFM applications in STM32CubeL5 / STM32CubeU5 | TrustZone: STM32L5, STM32U5 | immutable root of trust "based on MCUboot open source software" plus TF-M secure services; RSA or ECDSA signatures, AES-CTR image encryption | described in AN5447 (Rev 3, August 2021) |
| OEMiRoT, STiRoT + OEMuRoT | STM32H5 (H573, H563, H562, H533, H523, H503 and others) | single-stage OEMiRoT (overwrite or swap), or ST's immutable STiRoT followed by an updatable OEMuRoT on H573, H533, H5F5 and H553 | per ST's wiki (unverified: the wiki pages read do not say whether the H5 OEMiRoT is built on MCUboot) |
| Upstream Zephyr with MCUboot | most STM32 with a Zephyr board | MCUboot as above; Zephyr 4.4 made swap using offset the STM32 default (devicetree changes needed); Zephyr 4.5 changes the default TF-M MCUboot signature on `stm32h573i_dk` and `b_u585i_iot02a` from RSA-3072 to EC-P256 | maintained by Zephyr |

ST's product page for X-CUBE-SBSFU does not name a successor. For TrustZone parts ST ships the secure boot and update applications inside each series' Cube package instead (SBSFU and TFM in STM32CubeL5 / STM32CubeU5 per AN5447, OEMiRoT and STiRoT + OEMuRoT for STM32H5 per ST's wiki, as in the table above). For any STM32 route, finish with read-out protection (RDP level 1, or level 2 where permanent locking is acceptable) and write protection of the bootloader area (`flashing-and-debugging.md` section 5.3).

## 5. RP2350 secure boot

The RP2350 boot ROM verifies signed images; the RP2040 has no secure boot.

- Keys: signatures use ECDSA on the secp256k1 curve; the signing key is a secp256k1 PEM (`openssl ecparam -name secp256k1 -genkey -out private.pem`). The hash of the public key goes into OTP.
- Enable: write the key hash and then the secure-boot enable flag into OTP. OTP bits change from 0 to 1 only; picotool's documentation warns that enabling secure boot without a boot key while disabling the PICOBOOT interface bricks the chip.
- Anti-rollback: images carry a rollback version (`picotool seal --rollback <n> [<rows>]`) checked against OTP rows (RP2350 datasheet section 5.1.11, "Anti-rollback protection", and 5.10.8).
- A/B images: the boot ROM picks between A and B partitions and supports "try before you buy" (TBYB), where a new image must be accepted ("bought") by the application or the ROM falls back (datasheet sections 5.1.7, 5.1.17 and 5.10.4; the Pico SDK exposes `rom_pick_ab_partition()` and friends).
- Encryption: `picotool encrypt` produces encrypted and signed binaries (AES-256 key or a 4-way key share), with a hardened decryption stage in the `hello_encrypted` and `enc_bootloader` examples.

```sh
openssl ecparam -name secp256k1 -genkey -out private.pem
picotool seal --sign app.elf app.signed.elf private.pem otp.json   # adds hash, signature; writes OTP settings
picotool load app.signed.elf
picotool otp load otp.json        # IRREVERSIBLE: burns the key hash and boot flags into OTP
picotool reboot
```

`picotool seal` takes `<infile> <outfile> [<key>] [<otp>]` plus `--major`, `--minor` and `--rollback`. Rehearse on a spare board, keep the private key offline, and record the OTP contents written to each unit.

## 6. nRF Connect SDK specifics

### 6.1 NSIB (b0) plus MCUboot

- The nRF Secure Immutable Bootloader (NSIB, also called B0) verifies and boots the next stage and is the root of trust. It checks the next image's public key against provisioned key hashes; a match invalidates lower-index hashes, so key order is the revocation mechanism. It verifies ECDSA P-256 signatures (on nRF54L its keys are Ed25519 keys held in the KMU, section 6.2) and boots only images that include the firmware information module.
- Enable it in sysbuild with `SB_CONFIG_SECURE_BOOT_APPCORE=y`; add MCUboot (`SB_CONFIG_BOOTLOADER_MCUBOOT=y`) as an upgradable second stage in two slots (S0 and S1; build the S1 variant with `SB_CONFIG_SECURE_BOOT_BUILD_S1_VARIANT_IMAGE`). NSIB does not do SMP updates itself; MCUboot and the application handle DFU.
- Key hashes are provisioned onto the device, not compiled into NSIB: into the UICR one-time-programmable region on nRF91 and nRF5340 (written once), into internal flash on other parts.

### 6.2 nRF54L and the KMU

- MCUboot on nRF54L15 defaults to Ed25519 signatures and can take its public keys from the Key Management Unit: `SB_CONFIG_MCUBOOT_SIGNATURE_USING_KMU=y`, otherwise it falls back to the compiled-in key.
- Provision keys over SWD with `west ncs-provision upload --keyname UROT_PUBKEY -k gen0.pem -k gen1.pem -k gen2.pem` (`UROT_PUBKEY` for MCUboot, `BL_PUBKEY` for NSIB, `APP_PUBKEY` for the application). Up to three Ed25519 keys; `--policy lock-last` (default: the last key locked, the others revocable), `revokable` or `lock`. The device must be unprovisioned first (`nrfutil device erase --all`).
- MCUboot uses one key generation by default; `CONFIG_BOOT_SIGNATURE_KMU_SLOTS` sets more and `CONFIG_BOOT_KEYS_REVOCATION` enables revocation. NSIB on nRF54L uses three keys for revocation.
- Automatic provisioning: when the build folder contains `keyfile.json` (generated with `SB_CONFIG_SECURE_BOOT_GENERATE_DEFAULT_KMU_KEYFILE` / `SB_CONFIG_MCUBOOT_GENERATE_DEFAULT_KEY_FILE`; check the exact names in the sysbuild Kconfig of the SDK version), `west flash --recover` or `--erase` provisions the keys. Projects with NSIB need `--recover`.
- Provision every key generation before the bootloader first runs; otherwise NSIB may mark the image permanently invalid or MCUboot in direct XIP mode may delete it.

### 6.3 Downgrade protection in the nRF Connect SDK

- Software: `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` in the MCUboot image; the SDK's documentation pairs it with overwrite-only mode (section 2.9).
- Hardware: `SB_CONFIG_MCUBOOT_HARDWARE_DOWNGRADE_PREVENTION` with `SB_CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION_COUNTER_SLOTS` and `..._COUNTER_VALUE` for MCUboot, or `SB_CONFIG_SECURE_BOOT_MONOTONIC_COUNTER` with `SB_CONFIG_SECURE_BOOT_NUM_VER_COUNTER_SLOTS` for NSIB. Each counter update takes a new slot in the provision area, so the number of version bumps is limited. The OTP area holds one image's counters: hardware protection for NSIB or for MCUboot, not both; MCUboot can still use the software check when NSIB owns the counter.
- Set the image version at signing with `CONFIG_MCUBOOT_IMGTOOL_SIGN_VERSION` (for example `"0.1.2+3"`).
- Finish production with APPROTECT enabled (`flashing-and-debugging.md` section 5.3).

## 7. Choosing per platform

| Platform | Root of trust | Second stage | Anti-rollback | Confirm call |
| --- | --- | --- | --- | --- |
| ESP32 family, ESP-IDF | ROM + Secure Boot V2 eFuse digests | ESP-IDF bootloader | eFuse `secure_version` | `esp_ota_mark_app_valid_cancel_rollback()` |
| ESP32 family, Zephyr | ROM; optional Secure Boot V2, with the ROM checking MCUboot's signature (MCUboot's Espressif readme documents it for the port's standalone build; Zephyr's Espressif board pages do not cover it, and their default Simple Boot has no security features) | MCUboot (Espressif port) | MCUboot options | `boot_write_img_confirmed()` |
| nRF52 / nRF53 / nRF91 | NSIB with OTP or flash key hashes | MCUboot | NSIB or MCUboot hardware counter | `boot_write_img_confirmed()` |
| nRF54L | NSIB or MCUboot with KMU keys | MCUboot | MCUboot or NSIB counter | `boot_write_img_confirmed()` |
| STM32 non-TrustZone | protected bootloader area + RDP | X-CUBE-SBSFU or MCUboot | SBSFU counter or MCUboot | per package |
| STM32 L5 / U5 / H5 | TF-M BL2 / OEMiRoT / STiRoT | OEMuRoT or MCUboot-based images | per package | per package |
| RP2350 | boot ROM + OTP key hash | application or own bootloader | OTP rollback rows | TBYB "buy" |
| Any MCU with Zephyr | protected MCUboot area | MCUboot | `CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION` where the platform has a counter | `boot_write_img_confirmed()` |

## 8. Release checklist for a signed update

1. Version bumped (`CONFIG_MCUBOOT_IMGTOOL_SIGN_VERSION`, `PROJECT_VER`), security counter bumped only for security fixes, both recorded.
2. Image signed on the signing host with the production key; signature checked (`imgtool verify` where available, `espsecure signature-info-v2` for ESP-IDF).
3. Lab unit running the previous release: update over the real transport, self-test confirms, `[READY]` shows the new version.
4. Power cut during download and during swap: the unit boots a valid image.
5. Image that fails its self-test (a test build): reverts to the previous version.
6. Image signed with a development key: refused.
7. Older image: refused when downgrade prevention is on.
8. Hash, signature, key ID and version archived with the source tag, ELF and map file.

## 9. Corrections to common advice

| Common advice | Correction |
| --- | --- |
| "Enable `CONFIG_BOOT_UPGRADE_ONLY` to prevent downgrades." | It selects overwrite mode only. Downgrade prevention is `CONFIG_MCUBOOT_DOWNGRADE_PREVENTION` (software, versions) or `CONFIG_MCUBOOT_HW_DOWNGRADE_PREVENTION` (hardware counter). |
| "Software downgrade prevention requires overwrite-only." | True before MCUboot 1.10; upstream it now depends only on `!BOOT_DIRECT_XIP`, with an optional security-counter variant for swap modes. Some SDK documents still pair it with overwrite-only; check the Kconfig in the workspace. |
| "A hardware security counter blocks every older image." | It accepts an equal counter, so images that share a counter can replace each other; bump the counter when a fix must stick. |
| "Sign with `west sign -t imgtool -- --key ...`." | Deprecated in Zephyr 4.4.0 and removed from Zephyr's main branch. Use automatic sysbuild signing (`SB_CONFIG_BOOT_SIGNATURE_KEY_FILE`, `SB_CONFIG_BOOT_SIGNATURE_TYPE_*`) or `imgtool sign`. |
| "Set `CONFIG_BOOT_SIGNATURE_KEY_FILE` in the bootloader and `CONFIG_MCUBOOT_SIGNATURE_KEY_FILE` in the app separately." | With sysbuild, one `SB_CONFIG_BOOT_SIGNATURE_KEY_FILE` propagates to both images. |
| "The MCUboot sample keys are fine for a pilot run." | They are public; anyone can sign images for those units. |
| "Swap using move is the default." | Zephyr's sysbuild default is swap using offset (move remains the default on Espressif ESP32 SoCs). |
| "Encrypted images make read-out protection unnecessary." | The primary slot holds the decrypted image and the bootloader holds the decryption key; protect both. |
| "ESP-IDF anti-rollback works by raising the version." | It needs `secure_version` in the app description, the eFuse field, rollback enabled and no factory partition; the eFuse is raised on confirmation. |
| "Flash encryption release mode can be reverted for repairs." | Release mode is permanent, and every `espefuse burn-*` command is irreversible. |
| "Verifying the signature in the download code is secure boot." | Without a verifying bootloader and a locked flash, a programmer installs any image (`CONFIG_SECURE_SIGNED_ON_UPDATE_NO_SECURE_BOOT` is OTA-only protection). |

## Sources

- MCUboot design, https://docs.mcuboot.com/design.html (upgrade strategies, trailer layout, swap types, signature TLVs, encrypted images, downgrade prevention description)
- MCUboot Zephyr Kconfig (main), https://raw.githubusercontent.com/mcu-tools/mcuboot/main/boot/zephyr/Kconfig (`MCUBOOT_DOWNGRADE_PREVENTION` depends on `!BOOT_DIRECT_XIP`, security counter and HW options, upgrade mode choice and defaults, signature type defaults, RSA length)
- MCUboot commit "zephyr/Kconfig: Add downgrade prevention to swaps", https://git.trustedfirmware.org/plugins/gitiles/mirror/mcuboot/+/b8801fc0ac2e3d9e8c5bc79fcd2bd92e3aa77baf%5E%21 (dependency changed from `BOOT_UPGRADE_ONLY` to `!BOOT_DIRECT_XIP`)
- MCUboot release notes, https://docs.mcuboot.com/release-notes.html (2.5.0 newest section, downgrade prevention for swap in 1.10.0, swap using offset in 2.2.0)
- MCUboot imgtool, https://docs.mcuboot.com/imgtool.html (keygen, getpub, keyinfo, sign options)
- imgtool 2.4.0 from PyPI, https://pypi.org/project/imgtool/ (keygen types, getpub encodings, sign, verify and dumpinfo run in October 2026)
- MCUboot Zephyr readme, https://docs.mcuboot.com/readme-zephyr.html (key files, multiple keys, serial recovery)
- MCUboot Espressif readme (main), https://raw.githubusercontent.com/mcu-tools/mcuboot/main/docs/readme-espressif.md (SoC support per OS, Secure Boot based on ESP-IDF Secure Boot V2 with the ROM verifying MCUboot, RSA or ECDSA on ESP32-C2/C61, flash encryption, security chain)
- Zephyr Espressif building and flashing page, https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/boards/espressif/common/building-flashing.rst (Simple Boot without security features or OTA, MCUboot as the alternative)
- Zephyr sysbuild bootloader Kconfig, https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/share/sysbuild/images/bootloader/Kconfig (MCUboot modes and default, signature types, key file defaults, encryption options)
- Zephyr signing guide, https://docs.zephyrproject.org/latest/build/signing/index.html (`SB_CONFIG_BOOT_SIGNATURE_KEY_FILE` propagation, `${APP_DIR}`, confirmed image, extra imgtool arguments, insecure default key)
- Zephyr west sign source, https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/v4.4.0/scripts/west_commands/sign.py and .../main/scripts/west_commands/sign.py (imgtool deprecated in 4.4.0, absent on main)
- Zephyr releases, https://docs.zephyrproject.org/latest/releases/index.html (4.4.0 on 14 April 2026, 4.5 planned October 2026)
- Zephyr 4.4 and 4.5 migration guides, https://docs.zephyrproject.org/latest/releases/migration-guide-4.4.html and migration-guide-4.5.html (STM32 swap using offset default; TF-M signature default change)
- Zephyr MCUboot API, https://docs.zephyrproject.org/latest/doxygen/html/group__mcuboot__api.html (`boot_write_img_confirmed`, `boot_request_upgrade`, `BOOT_UPGRADE_TEST`)
- Zephyr MCUmgr, https://docs.zephyrproject.org/latest/services/device_mgmt/mcumgr.html (transports, client tools)
- mcumgr-client, https://github.com/vouch-opensource/mcumgr-client (commands, default baud)
- smpmgr, https://github.com/intercreate/smpmgr (transports, installation)
- nRF Connect SDK downgrade protection, https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/doc/nrf/app_dev/bootloaders_dfu/mcuboot_nsib/bootloader_downgrade_protection.rst (software and hardware options, counter slots, NSIB/MCUboot exclusivity, build number comparison)
- nRF Connect SDK KMU provisioning, https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/doc/nrf/app_dev/device_guides/kmu_guides/kmu_provisioning_overview.rst (west ncs-provision, key names, policies, generations, automatic provisioning)
- nRF Secure Immutable Bootloader, https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/samples/bootloader/README.rst (NSIB role, key hashes, S0/S1, sysbuild option)
- ESP-IDF OTA, Secure Boot V2 and flash encryption guides (see `esp-idf-production.md` sources) for section 3
- ST X-CUBE-SBSFU, https://www.st.com/en/embedded-software/x-cube-sbsfu.html (features, series, Active status)
- ST AN5447, https://www.st.com/resource/en/application_note/an5447-overview-of-secure-boot-and-secure-firmware-update-solution-on-arm-trustzone-stm32-microcontrollers-stmicroelectronics.pdf (L5/U5 SBSFU and TFM applications, MCUboot-based root of trust)
- ST wiki, OEMiRoT/OEMuRoT for STM32H5, https://wiki.st.com/stm32mcu/wiki/Security:OEMiRoT_OEMuRoT_for_STM32H5 (H5 parts and boot configurations)
- picotool README, https://github.com/raspberrypi/picotool (seal, sign, otp load, encrypt, OTP warnings)
- RP2350 datasheet, https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf (section titles for secure boot, anti-rollback, A/B versions, try before you buy, OTP)
- Pico SDK runtime documentation, https://www.raspberrypi.com/documentation/pico-sdk/runtime.html (`rom_pick_ab_partition`, TBYB reference)
- pico-examples, https://github.com/raspberrypi/pico-examples (hello_encrypted, enc_bootloader, hello_otp examples)
