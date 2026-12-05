# Build systems, licenses and CVE tracking

Use this file to choose between Yocto, Buildroot and a Debian-based image, set up a product layer or external tree with a machine, distro and image, work on recipes with devtool, hand an SDK to application developers, make builds reproducible, and produce the license bundle, SBOM and CVE report every release needs. Elsewhere: SoC and BSP choice in `embedded-linux/references/platforms-and-boot.md`; kernel configuration fragments and device trees in `embedded-linux/references/kernel-dt-and-drivers.md`; update bundles built from these images in `embedded-linux/references/userspace-and-updates.md`; MCU firmware build and release rules in `embedded-firmware/references/testing-and-release.md`.

## Quick rules

- Default to Yocto for products, because SoC vendors deliver their BSPs as Yocto layers and Yocto produces SBOM, license manifest and source archives as part of the build.
- Use Buildroot for small, single-purpose images when the team values a simple, fast build and the SoC has Buildroot support (mainline kernel or a vendor defconfig).
- Use Debian-based images for prototypes and low volume, or when the application needs many Debian packages; accept larger images and harder license and reproducibility work.
- Build on an LTS: Yocto 6.0 "Wrynose" (to April 2030) or 5.0 "Scarthgap" (to April 2028); Buildroot 2025.02.x (to March 2028). As of October 2026.
- Pin every layer, external tree and download by commit or hash. A build that fetches "latest" is not a product build.
- Keep your changes in your own layer (`meta-<product>`) or `BR2_EXTERNAL` tree. Never edit Poky, a vendor layer or the Buildroot tree in place; use `.bbappend` files, patches and fragments.
- One machine per carrier-board revision family, one distro per product line, one image recipe per deliverable (production, factory test, development).
- Save configurations in minimal form: `make savedefconfig` (Buildroot), `bitbake -c diffconfig` fragments (Yocto kernel).
- Archive per release: image, update bundle, SDK, SBOM, license manifest, source archive for copyleft packages, CVE report, and the exact layer revisions.
- Run the CVE scan in CI on every release and at least monthly for shipped releases; record triage decisions in the build (`CVE_STATUS`), not in a spreadsheet.
- Build in a container or a pinned VM image so the host distribution does not leak into the result.
- Turn off development features in production images: no `debug-tweaks` / empty root password, no package manager unless updates use it, no compilers.

## 1. Choose

| Criterion | Yocto / OpenEmbedded | Buildroot | Debian / Ubuntu based |
|---|---|---|---|
| Vendor BSP availability | best: NXP, ST, TI, Raspberry Pi (meta-raspberrypi), most SoM vendors | mainline-supported SoCs and some vendor defconfigs | Raspberry Pi OS, Armbian-style community images, vendor Debian images |
| First build time | hours; reused afterwards through shared state cache | tens of minutes to hours | minutes (binary packages) |
| Disk for a build | hundreds of GB with sstate and downloads (common practice) | tens of GB | small |
| Image size | small to large, fully controlled | smallest | large unless trimmed |
| Package feeds and partial updates | yes (rpm / ipk / deb) | no; whole image only | yes (apt) |
| SBOM / license tooling | built in (SPDX, license manifest, archiver) | `make legal-info`, `show-info` with CycloneDX helper | Debian copyright files; tooling extra |
| CVE tracking | built in (`cve-check` to 5.x, `sbom-cve-check` in 6.0) | `make pkg-stats` | Debian security tracker and updates |
| Reproducibility | strong, tested upstream | `BR2_REPRODUCIBLE` (experimental) | needs snapshot mirrors and pinned package lists |
| Learning curve | steep | gentle | gentle |
| Support lifetime | LTS 4 years; vendor BSPs follow LTS | LTS 3 years | distro release lifetime |

Decision procedure:

1. If the SoM vendor's only supported BSP is Yocto, use Yocto with that release. Fighting the vendor BSP costs more than learning Yocto.
2. If the SoC is well supported in mainline Linux and U-Boot, the image is small and fixed, and nobody on the team knows Yocto, Buildroot is a sound choice.
3. If the device is closer to a small server (many services, Python with many packages) and volume is low, a Debian-based image built with a declarative tool (debos, Isar, rpi-image-gen) is acceptable; plan updates with an A/B system or OSTree anyway.

## 2. Yocto Project

### 2.1 Releases (as of October 2026)

| Codename | Version | Released | Support | Notes |
|---|---|---|---|---|
| Blacksail | 6.1 | October 2026 | about 6 months (to April 2027) | stable, non-LTS |
| Wrynose | 6.0 | April 2026 | LTS to April 2030 | newest LTS; latest point release 6.0.3 (August 2026); Linux 6.18, GCC 15.2, glibc 2.43 |
| Scarthgap | 5.0 | April 2024 | LTS to April 2028 | latest point release 5.0.20 (August 2026) |
| Kirkstone | 4.0 | April 2022 | end of life | last point release 4.0.35 (April 2026) |

New series appear in April and October; every second April release is an LTS supported for four years (Wrynose and Scarthgap both cover four years). Start a new product on the newest LTS that your SoM vendor supports; move to the next LTS once in the product's life rather than following every release.

Notable 6.0 changes for product builds:

- Only SPDX 3 SBOMs; SPDX 2.2 support was removed.
- `cve-check` is obsolete; replace `INHERIT += "cve-check"` with `OE_FRAGMENTS += "core/yocto/sbom-cve-check"`. A recipe-level variant (`sbom-cve-check-recipe`) analyses recipe SBOMs without building.
- Wic moved to its own repository (git.yoctoproject.org/wic).
- The default `nodistro` init manager changed from `none` to `systemd`; systemd's SysVinit compatibility was dropped. `OLDEST_KERNEL` is 5.15.
- The quick start now uses `bitbake-setup`, and hash equivalence (`BB_SIGNATURE_HANDLER = "OEEquivHash"`, `BB_HASHSERVE = "auto"`) and uninative are defaults.

### 2.2 Concepts

| Term | Meaning |
|---|---|
| Layer | a directory of metadata (`meta-*`) with `conf/layer.conf`; BSP layers (machines), distro layers (policies), software layers (recipes) |
| Recipe (`.bb`) | how to fetch, patch, configure, compile, install and package one piece of software |
| Append (`.bbappend`) | changes to another layer's recipe without editing it |
| Machine (`conf/machine/*.conf`) | the hardware: CPU tuning, kernel and U-Boot providers, device trees, serial console, image types |
| Distro (`conf/distro/*.conf`) | policies: init system, C library, distro features, security flags, versions |
| Image recipe | the package set and image types of one deliverable |
| Shared state (sstate) | cached task outputs; with hash equivalence, rebuilds after small changes are fast |

### 2.3 Setting up the build

Yocto 6.0 documentation:

```sh
python3 -m venv --clear ./bitbake-setup-venv
. ./bitbake-setup-venv/bin/activate
pip install bitbake-setup
bitbake-setup init                       # interactive; or:
bitbake-setup init --non-interactive poky-master poky distro/poky machine/qemux86-64
source poky-master/build/init-build-env
bitbake core-image-sato
```

For a product, replace the reference configuration with one that names your layers and their commits. Scarthgap-era vendor BSPs usually come with a `repo` manifest (NXP) or a kas configuration file (common practice); either is fine as long as it pins commits and lives in your repository.

### 2.4 A product layer

```text
meta-acme/
  conf/layer.conf
  conf/machine/acme-gw.conf
  conf/distro/acme.conf
  recipes-bsp/u-boot/u-boot-<provider>_%.bbappend
  recipes-kernel/linux/linux-<provider>_%.bbappend
  recipes-kernel/linux/files/acme.cfg
  recipes-core/images/acme-image.bb
  recipes-acme/acme-app/acme-app_1.0.bb
  recipes-acme/acme-app/files/acme-app.service
```

`conf/layer.conf`:

```bitbake
BBPATH .= ":${LAYERDIR}"
BBFILES += "${LAYERDIR}/recipes-*/*/*.bb ${LAYERDIR}/recipes-*/*/*.bbappend"
BBFILE_COLLECTIONS += "acme"
BBFILE_PATTERN_acme = "^${LAYERDIR}/"
BBFILE_PRIORITY_acme = "10"
LAYERDEPENDS_acme = "core"
LAYERSERIES_COMPAT_acme = "scarthgap wrynose"
```

`conf/machine/acme-gw.conf` (on top of the SoM vendor's machine; names are placeholders):

```bitbake
#@TYPE: Machine
#@NAME: ACME gateway carrier with <vendor> i.MX 8M Plus SoM
require conf/machine/<vendor-som-machine>.conf
KERNEL_DEVICETREE = "freescale/imx8mp-acme-gw.dtb"
SERIAL_CONSOLES = "115200;ttymxc1"
MACHINE_FEATURES:append = " rtc"
```

`conf/distro/acme.conf`:

```bitbake
require conf/distro/poky.conf
DISTRO = "acme"
DISTRO_NAME = "ACME Linux"
DISTRO_VERSION = "1.4.0"
INIT_MANAGER = "systemd"
```

`recipes-core/images/acme-image.bb`:

```bitbake
SUMMARY = "ACME gateway production image"
LICENSE = "MIT"
inherit core-image
IMAGE_FEATURES += "read-only-rootfs"
IMAGE_INSTALL:append = " acme-app chrony rauc"
IMAGE_FSTYPES = "ext4 wic.zst"
```

`chrony` and `rauc` come from meta-networking (meta-openembedded) and meta-rauc; add those layers. Development images add `ssh-server-openssh`, `tools-debug` and `allow-empty-password`-style features in a separate recipe, never in the production one.

An application recipe with a systemd service:

```bitbake
SUMMARY = "ACME gateway application"
LICENSE = "CLOSED"
SRC_URI = "git://git.example.com/acme-app.git;protocol=https;branch=main \
           file://acme-app.service"
SRCREV = "0123456789abcdef0123456789abcdef01234567"
S = "${WORKDIR}/git"
inherit cmake systemd
SYSTEMD_SERVICE:${PN} = "acme-app.service"
do_install:append() {
    install -D -m 0644 ${UNPACKDIR}/acme-app.service ${D}${systemd_system_unitdir}/acme-app.service
}
```

Since Yocto 5.1, `file://` sources unpack into `${UNPACKDIR}` (`WORKDIR/sources-unpack/`), so service and config files are referenced through `UNPACKDIR`; `S = "${WORKDIR}/git"` keeps working for Git sources, and `S = "${WORKDIR}"` is now an error. On 5.0 Scarthgap, older recipes reference `${WORKDIR}/acme-app.service`; check that `UNPACKDIR` exists in your release before using it.

### 2.5 Kernel: device tree and configuration

- Kernel recipes that inherit `kernel-yocto` (linux-yocto and many vendor kernels) merge `.cfg` fragments listed in `SRC_URI`; some vendor recipes use a full `defconfig` instead. Check your BSP's kernel recipe.

```bitbake
# recipes-kernel/linux/linux-<provider>_%.bbappend
FILESEXTRAPATHS:prepend := "${THISDIR}/files:"
SRC_URI += "file://acme.cfg \
            file://0001-arm64-dts-add-acme-gw-carrier.patch"
```

- Make a fragment: `bitbake -c menuconfig virtual/kernel`, change options, then `bitbake -c diffconfig virtual/kernel` writes only the differences as a fragment in the work directory. Copy it into your layer.
- `bitbake -c kernel_configcheck -f virtual/kernel` reports fragment options that did not end up in the final configuration (linux-yocto tooling; common practice for other kernels).
- Device trees: add your carrier `.dts` as a kernel patch (it then builds with the kernel's include paths), or build it out of tree with the `devicetree` class.

### 2.6 devtool

| Command | Use |
|---|---|
| `devtool add <name> <url or path>` | create a recipe for new software in the workspace layer |
| `devtool modify <recipe>` | extract an existing recipe's source into the workspace to change it |
| `devtool edit-recipe <recipe>` | open the workspace recipe in `$EDITOR` |
| `devtool build <recipe>` | build (`bitbake -c populate_sysroot`) |
| `devtool deploy-target <recipe> root@<ip>` | copy the build output to a running target over SSH |
| `devtool undeploy-target <recipe> root@<ip>` | remove it again |
| `devtool update-recipe <recipe>` | turn your commits into patches in the recipe |
| `devtool finish <recipe> <layer path>` | move the finished recipe and patches to your layer, clean the workspace |
| `devtool upgrade <recipe>` | move a recipe to a newer upstream version |
| `devtool ide-sdk <recipe>` | generate an SDK and IDE configuration for a recipe |

Typical loop for a driver or app: `devtool modify`, edit and commit in the extracted Git tree, `devtool build`, `devtool deploy-target`, test, `devtool finish`.

### 2.7 SDK for application developers

- `bitbake -c populate_sdk acme-image` builds a standard SDK installer (cross toolchain plus sysroot matching the image) under `tmp/deploy/sdk/`. Developers install it once and `source environment-setup-<arch>-...` before building with CMake or Meson.
- `bitbake -c populate_sdk_ext acme-image` builds the extensible SDK with devtool inside.
- Rebuild and version the SDK with every image release whose libraries change; an application built against an older sysroot can link against symbols the image no longer has.

## 3. Buildroot

### 3.1 Releases (as of October 2026)

- Releases every three months: February, May, August, November.
- Latest stable: 2026.08 (4 September 2026), end of life December 2026.
- LTS: the first release of every odd-numbered year, supported for three years (since 2025.02, replacing the earlier one-year cycle). Current LTS: 2025.02.x, latest point release 2025.02.18 (10 September 2026), end of life March 2028. The next LTS is 2027.02. 2026.02 is a normal three-month release.
- An LTS sponsorship programme funds backporting and security monitoring.

### 3.2 External tree

Keep the product outside the Buildroot tree with `BR2_EXTERNAL`:

```text
br2-acme/
  external.desc               name: ACME
                              desc: ACME gateway products
  Config.in                   source "$BR2_EXTERNAL_ACME_PATH/package/acme-app/Config.in"
  external.mk                 include $(sort $(wildcard $(BR2_EXTERNAL_ACME_PATH)/package/*/*.mk))
  configs/acme_gw_defconfig
  board/acme/gw/linux.config
  board/acme/gw/linux.fragment
  board/acme/gw/dts/imx8mp-acme-gw.dts
  board/acme/gw/rootfs-overlay/etc/...
  board/acme/gw/post-build.sh
  board/acme/gw/post-image.sh
  board/acme/gw/genimage.cfg
  package/acme-app/Config.in
  package/acme-app/acme-app.mk
  package/acme-app/acme-app.hash
```

`external.desc` needs `name` (letters, digits, underscore); Buildroot then sets `BR2_EXTERNAL_<NAME>_PATH` to the tree's absolute path. `Config.in`, `external.mk` and `external.desc` are required. Buildroot remembers `BR2_EXTERNAL` in the output directory.

Key defconfig lines (illustrative):

```make
BR2_aarch64=y
BR2_LINUX_KERNEL=y
BR2_LINUX_KERNEL_CUSTOM_VERSION=y
BR2_LINUX_KERNEL_CUSTOM_VERSION_VALUE="6.12.112"
BR2_LINUX_KERNEL_USE_CUSTOM_CONFIG=y
BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/linux.config"
BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/linux.fragment"
BR2_LINUX_KERNEL_DTS_SUPPORT=y
BR2_LINUX_KERNEL_CUSTOM_DTS_DIR="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/dts"
BR2_LINUX_KERNEL_DTB_OVERLAY_SUPPORT=y
BR2_INIT_SYSTEMD=y
BR2_ROOTFS_OVERLAY="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/rootfs-overlay"
BR2_ROOTFS_POST_BUILD_SCRIPT="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/post-build.sh"
BR2_ROOTFS_POST_IMAGE_SCRIPT="$(BR2_EXTERNAL_ACME_PATH)/board/acme/gw/post-image.sh"
BR2_TARGET_ROOTFS_EXT2=y
BR2_TARGET_ROOTFS_EXT2_4=y
BR2_DOWNLOAD_FORCE_CHECK_HASHES=y
BR2_SSP_STRONG=y
BR2_RELRO_FULL=y
BR2_FORTIFY_SOURCE_2=y
BR2_PACKAGE_RAUC=y
```

Notes from the Buildroot Kconfig help:

- `BR2_LINUX_KERNEL_CONFIG_FRAGMENT_FILES` merges fragments into the main kernel configuration; `BR2_LINUX_KERNEL_CUSTOM_CONFIG_FILE` can be a defconfig or full `.config`, saved back with `make linux-update-defconfig` (or `linux-update-config`).
- `BR2_LINUX_KERNEL_CUSTOM_DTS_PATH` is deprecated in favour of `BR2_LINUX_KERNEL_CUSTOM_DTS_DIR`; `.dts`, `.dtsi` and `.dtso` files are copied into the kernel source and built there.
- `BR2_LINUX_KERNEL_DTB_OVERLAY_SUPPORT` passes `-@` to dtc so overlays can be applied on the target.
- `BR2_DOWNLOAD_FORCE_CHECK_HASHES` requires a valid hash for every download, including custom versions (hashes for those go into `BR2_GLOBAL_PATCH_DIR`).
- Hardening choices: `BR2_SSP_*` (stack protector), `BR2_RELRO_*`, `BR2_FORTIFY_SOURCE_*` (level 3 needs GCC 12 or later and glibc), `BR2_PIC_PIE` (default on).

### 3.3 Daily commands

```sh
make -C buildroot BR2_EXTERNAL=$PWD/br2-acme O=$PWD/out acme_gw_defconfig
make -C buildroot O=$PWD/out                     # full build
make -C buildroot O=$PWD/out menuconfig          # change, then:
make -C buildroot O=$PWD/out savedefconfig       # writes to BR2_DEFCONFIG
make -C buildroot O=$PWD/out linux-menuconfig
make -C buildroot O=$PWD/out linux-update-defconfig
make -C buildroot O=$PWD/out acme-app-rebuild    # rebuild one package
make -C buildroot O=$PWD/out legal-info          # license bundle
make -C buildroot O=$PWD/out pkg-stats           # versions and CVEs (HTML / JSON)
make -C buildroot O=$PWD/out show-info           # JSON package description
```

Overlay and post-build changes need only a plain `make`; option changes that affect packages already built usually need a clean rebuild (`make clean all`). Buildroot has no package manager on the target, so every change ships as a full image through the A/B update system.

## 4. Debian- and Ubuntu-based images

| For | Against |
|---|---|
| tens of thousands of binary packages, quick start | image size and boot time unless trimmed |
| security updates from the distribution | updates follow the distro, not your release plan; `apt upgrade` on a device is not an atomic update |
| familiar to application developers | reproducibility needs pinned package versions and a snapshot mirror (common practice) |
| Raspberry Pi OS is the vendor-supported OS on CM4 / CM5 | license bundle and SBOM need extra tooling; copyleft source offers are your obligation |

Declarative image builders (all Debian-based):

- **rpi-image-gen** (Raspberry Pi): builds images for Raspberry Pi devices from YAML configuration with layers and hooks, using mmdebstrap, bdebstrap and genimage; supports Debian Bookworm and Trixie on arm64; can generate an SBOM and CVE reports.
- **debos** (Collabora's go-debos): YAML recipes of ordered actions (debootstrap, packages, files, image), run inside a fakemachine VM for host-independent results.
- **Isar** (ilbers GmbH and Siemens AG): BitBake-based "repeatable generation of Debian-based root filesystems with customizations"; uses Debian binary packages instead of building everything from source.

Whatever the tool: produce a versioned image, not a hand-modified golden card; keep it read-only in the field; update it as a whole (A/B or OSTree, `embedded-linux/references/userspace-and-updates.md`).

## 5. Reproducibility

Goal: anyone in the team can rebuild release 1.4.0 years later and get the same image (bit-identical where the tools allow).

1. **Pin sources.** Layer commits in the setup file (`bitbake-setup` configuration, repo manifest with revisions, or kas lock file); `SRCREV` hashes in recipes, never `${AUTOREV}` in production; Buildroot commit or release tarball plus the external tree commit.
2. **Keep downloads.** Archive `DL_DIR` (Yocto, with `BB_GENERATE_MIRROR_TARBALLS = "1"` for Git sources) or `BR2_DL_DIR` (Buildroot) per release, and point builds at your own mirror (`PREMIRRORS` / `SOURCE_MIRROR_URL`, `BR2_PRIMARY_SITE`). Upstream sites disappear.
3. **Fix the build host.** A container image with a pinned digest, or the distribution versions listed in the Yocto release's supported host table.
4. **Fix timestamps.** Yocto sets `SOURCE_DATE_EPOCH` per recipe; Buildroot's `BR2_REPRODUCIBLE` is marked experimental (not all packages behave) and builds are only reproducible with the same output directory path.
5. **Check it.** Rebuild a release in CI from a clean cache and compare hashes of the root filesystem image; investigate differences rather than accepting them.
6. **Share caches safely.** A Yocto sstate mirror and hash-equivalence server speed CI; they must never replace the pinned sources.

## 6. License compliance

What a product must deliver (consult your legal adviser; this is engineering practice, not legal advice):

- License texts and notices for every component in the image.
- For GPL and LGPL components: the complete corresponding source (including your patches and the build scripts), or a written offer for it, for the required period.
- For GPLv3 components in a consumer device: installation information that lets the user run modified versions (GPL-3.0 section 6 "User Products"; not re-read here). Products with locked secure boot usually exclude GPLv3 packages from the image for this reason (common practice).
- For your own code: a license decision per component, and no GPL code linked into proprietary programs.

### 6.1 Yocto

- Every recipe declares `LICENSE` and `LIC_FILES_CHKSUM` (MD5 of the license text, mandatory unless `LICENSE = "CLOSED"`); a changed license text fails the build at configure time.
- Exclude licenses with `INCOMPATIBLE_LICENSE = "GPL-3.0* LGPL-3.0* AGPL-3.0*"` in the distro (common practice; the build then fails if an image needs such a package).
- Commercially restricted recipes need `LICENSE_FLAGS_ACCEPTED` entries; review each one.
- Source archive: `INHERIT += "archiver"` and `ARCHIVER_MODE[src] = "original"` place unmodified sources in `${DEPLOY_DIR}/sources`, sorted by license. Release only the copyleft subset; never publish all of `DL_DIR`.
- License manifest: generated per image under `${DEPLOY_DIR}/licenses/`. `COPY_LIC_MANIFEST`, `COPY_LIC_DIRS` and `LICENSE_CREATE_PACKAGE` set to "1" put license texts into the image.
- Build scripts and modifications: publish your layers (for example with `git archive`) together with a `bblayers.conf.sample`.
- Statically linked dependencies may be missing from the manifest and source archive; check them by hand.
- SBOM: the `create-spdx` class is inherited by default through `INHERIT_DISTRO` and writes `IMAGE-MACHINE.spdx.json` next to the image; `bitbake <recipe> -c create_recipe_sbom` makes a recipe SBOM. `SPDX_INCLUDE_SOURCES` adds source-file descriptions. Yocto 6.0 writes SPDX 3 only and adds `SPDX_INCLUDE_KERNEL_CONFIG`, `SPDX_INCLUDE_PACKAGECONFIG` and `SPDX_PACKAGE_URL`.

### 6.2 Buildroot

`make legal-info` writes `legal-info/` in the output directory: a README (with warnings about missing material), `buildroot.config`, `sources/` and `host-sources/` (sources plus applied patches and a `series` file), manifests for target and host packages, and `licenses/` / `host-licenses/` with license texts. Caveats from the manual: no sources for packages with `<PKG>_REDISTRIBUTE = NO`; Buildroot's own libtool patches and Buildroot's source are not included; declarations may be incomplete, so review the output. For an SBOM, pipe `make show-info` into `utils/generate-cyclonedx`.

## 7. CVE tracking

### 7.1 Process

1. Generate the SBOM and CVE report in CI for every release build.
2. Triage new CVEs weekly or monthly: affected (package and configuration actually used), not affected (with reason), fixed.
3. Record decisions in the build metadata so the next report carries them.
4. Ship fixes through the A/B update system on a schedule, faster for exploited or network-facing issues.
5. Keep a security contact and a disclosure policy. Under the EU Cyber Resilience Act (Regulation (EU) 2024/2847, in force 10 December 2024), reporting obligations apply from 11 September 2026 and the main obligations from 11 December 2027.

### 7.2 Yocto 5.0 (Scarthgap): cve-check

- `INHERIT += "cve-check"`; optionally `include conf/distro/include/cve-extra-exclusions.inc`.
- Each recipe's name and version are matched against the NVD database (stored in `DL_DIR`); CVEs are reported Patched, Unpatched or Ignored. Set `NVDCVE_API_KEY` to avoid slow, rate-limited downloads.
- Fix mappings with `CVE_PRODUCT` (vendor:product as NVD names it) and `CVE_VERSION`.
- Resolve: upgrade, add a patch named after the CVE with a `CVE:` tag, or set `CVE_STATUS[CVE-YYYY-NNNN] = "<reason>: <explanation>"`; `CVE_STATUS_GROUPS` shares a reason; `CVE_CHECK_SKIP_RECIPE` skips a recipe.
- Output: per-recipe JSON under `tmp/deploy/cve`, image summaries next to the image; `bitbake -c cve_check <recipe>` checks one recipe.

### 7.3 Yocto 6.0 (Wrynose): sbom-cve-check

- `OE_FRAGMENTS += "core/yocto/sbom-cve-check"` replaces `cve-check`; it analyses the image SBOM after the build. `sbom-cve-check-recipe` works from recipe SBOMs.
- VEX statements now live in recipe SPDX documents (and image documents); `SPDX_INCLUDE_VEX` controls inclusion; the VEX JSON output uses the `.vex.json` suffix.
- `CVE_PRODUCT` no longer needs escaping (`webkitgtk`, not `webkitgtk\+`).

### 7.4 Buildroot and Debian

- `make pkg-stats` produces HTML and JSON reports with known CVEs and newer upstream versions for the enabled packages; feed the CycloneDX SBOM into a scanner for a second opinion.
- Debian-based images: follow the Debian security tracker and Debian security advisories (DSA) for the release you pin, and rebuild the image when packages you ship are fixed (common practice).

## 8. CI and release

- Build in a container from a clean checkout of the pinned setup; mount persistent download and sstate caches.
- Produce and archive: the image (`.wic.zst` or equivalent), the update bundle, the SDK, the SBOM, the license manifest and source archive, the CVE report, the build configuration and setup file with revisions.
- Sign the update bundle in CI with a key kept outside the build workers (HSM or signing service), and verify the signature in a test job.
- Run boot tests on real hardware (or QEMU for userspace) for every merge: boot to the health check, run the update and rollback test.
- Tag releases in every repository you control (product layer, app, external tree) with the same version.

## Sources

- Yocto Project releases, https://www.yoctoproject.org/development/releases/ : release table, LTS end dates, point releases.
- Yocto Project wiki, Releases, https://wiki.yoctoproject.org/wiki/Releases : Blacksail 6.1 status and support window.
- Yocto 6.0 release notes, https://docs.yoctoproject.org/migration-guides/release-notes-6.0.html : versions, SPDX 3, sbom-cve-check, Wic move, bitbake-setup, defaults.
- Yocto 6.0 migration guide, https://docs.yoctoproject.org/migration-guides/migration-6.0.html : cve-check replacement, SPDX 2.2 removal, INIT_MANAGER default, OLDEST_KERNEL, CVE_PRODUCT escaping.
- Yocto quick build, https://docs.yoctoproject.org/brief-yoctoprojectqs/index.html : bitbake-setup commands.
- Yocto 5.1 migration guide, https://docs.yoctoproject.org/migration-guides/migration-5.1.html : UNPACKDIR, S for Git and file:// recipes.
- Yocto vulnerabilities, https://docs.yoctoproject.org/dev-manual/vulnerabilities.html : cve-check usage, CVE_STATUS, outputs, NVD key.
- Yocto licenses, https://docs.yoctoproject.org/dev-manual/licenses.html : LIC_FILES_CHKSUM, LICENSE_FLAGS, archiver, license manifest, static linking caveat.
- Yocto SBOM, https://docs.yoctoproject.org/dev-manual/sbom.html : create-spdx default, outputs, SPDX_INCLUDE_SOURCES.
- Yocto devtool reference, https://docs.yoctoproject.org/ref-manual/devtool-reference.html : subcommands and examples.
- Yocto extensible SDK, https://docs.yoctoproject.org/sdk-manual/extensible.html : eSDK and devtool entry points.
- Buildroot download page, https://buildroot.org/download.html : current stable and LTS versions, end-of-life dates.
- Buildroot LTS, https://buildroot.org/lts.html : odd-year LTS, three-year support, sponsorship.
- Buildroot manual, https://buildroot.org/downloads/manual/manual.html : release cadence, BR2_EXTERNAL, overlays and post-build scripts, pkg-stats, show-info, CycloneDX.
- Buildroot legal notice chapter source, https://raw.githubusercontent.com/buildroot/buildroot/master/docs/manual/legal-notice.adoc : legal-info contents and caveats.
- Buildroot linux/Config.in, https://raw.githubusercontent.com/buildroot/buildroot/master/linux/Config.in : kernel config file, fragments, DTS options, overlay support.
- Buildroot Config.in, https://raw.githubusercontent.com/buildroot/buildroot/master/Config.in : BR2_REPRODUCIBLE, BR2_DEFCONFIG, hash checking, hardening options.
- rpi-image-gen, https://github.com/raspberrypi/rpi-image-gen : description, tools used, SBOM and CVE support.
- debos, https://github.com/go-debos/debos : description, fakemachine.
- Isar, https://github.com/ilbers/isar : description, maintainers.
- kernel.org, https://www.kernel.org/ : 6.12.112 longterm version used in the example defconfig.
- European Commission, Cyber Resilience Act, https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act : entry into force and application dates.
