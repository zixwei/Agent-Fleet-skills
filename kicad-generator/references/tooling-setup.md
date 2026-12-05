# Tooling setup

Where the generator runs and what it needs. It is KiCad 10 only. Verified setup (October 2026): KiCad 10.0.6 from Ubuntu 26.10's archive (python module `pcbnew` on python 3.14, `kicad-cli`, footprint library 10.0.5), shapely 2.1.2, numpy 2.4, Pillow 12.3 and poppler-utils, Freerouting 2.4.1 on Java 25, and playwright 1.56 with Chromium for the guide PDF.

## Check the machine first

```sh
cd "${CLAUDE_PLUGIN_ROOT}/skills/kicad-generator/generator"
python3 doctor.py            # --json: one JSON object; exit 1 when something required is missing
```

`doctor.py` checks python, KiCad 10's `pcbnew` and `kicad-cli`, the KiCad 10 footprint library, shapely 2.1+, numpy, Pillow and `pdfunite`. It also checks the optional parts: the 3D models, playwright with Chromium, and Java 25 with Freerouting. For anything missing it prints the fix. Run it with the python that will run the build (`PYTHON` for `build.sh`).

## Core (required): KiCad 10

The board scripts import `pcbnew` through `kicad10.py`, which stops on any other KiCad version. `kicad-cli` exports the netlist and runs ERC, DRC, renders and the production exports. `kicadlib.py` reads KiCad 10's footprint library.

| System | Install (from kicad.org/download/linux-distros) |
|---|---|
| Ubuntu 22.04, 24.04, 25.10, 26.04, 26.10 | `sudo add-apt-repository ppa:kicad/kicad-10.0-releases && sudo apt update && sudo apt install kicad` (26.10's own archive also has 10.0.6; 26.04's has 9.0) |
| Debian trixie | enable trixie-backports, then `sudo apt install kicad/trixie-backports` |
| Fedora 42-44 | `sudo dnf install kicad kicad-packages3d` |
| macOS, Windows, anything else | the container below |

```sh
sudo apt install kicad-footprints python3-shapely python3-numpy python3-pil poppler-utils
python3 -c "import pcbnew; print(pcbnew.Version())"      # 10.0.x
```

- Linux packages put `pcbnew` into the system `dist-packages`, so any system Python 3 imports it (KiCad developer docs). On a release with an older shapely, use a venv made with `--system-site-packages` and `pip install "shapely>=2.1"`. That venv keeps `pcbnew`. Then run `PYTHON=/path/venv/bin/python ./build.sh ...`.
- Environment variables: `KICAD_CLI` (KiCad 10's kicad-cli, default `kicad-cli`), `KICAD10_FOOTPRINT_DIR` (when the library is not in `/usr/share/kicad/footprints` or `/usr/local/share/kicad/footprints`), `PYTHON`.
- An older footprint library is refused, not used. Footprint names and pad numbers changed between versions: `SOIC-8_5.23x5.23mm` became `SOIC-8_5.3x5.3mm`, and the HRO USB-C and Hirose microSD shield pads are now `SH`.
- KiCad's SWIG python bindings have been deprecated since KiCad 9, and their removal is planned for KiCad 11 (KiCad developer docs). Before KiCad 11, the board steps have to move to KiCad's IPC API (kicad-python).

### KiCad 10 python quirks the scripts handle

- `pcbnew.WriteDRCReport` crashes a plain python script in KiCad 10 (it needs the GUI program object). `drc.py` runs `kicad-cli pcb drc --format json` instead, and the scripts find each violating track or via by its UUID.
- `SHAPE_POLY_SET.BBox()` comes back 0.05 mm larger on every side. Courtyard boxes are taken from the polygon vertices (`kicad10.poly_bbox`). The inflated boxes pushed parts off the drop-in Nano board.
- Bindings generated with SWIG 4.5 (Ubuntu 26.10's package) iterate `GetTracks()` and `GraphicalItems()` with an `it.next()` that the iterator lacks. `kicad10.py` adds it.
- Since KiCad 9 the copper layers are numbered F.Cu 0, B.Cu 2, In1.Cu 4, and so on. Look layers up by name (`pcbnew.In1_Cu`, `board.GetLayerID('In2.Cu')`), never `In1_Cu + k`.
- A via's size is per layer: use `via.GetWidth(pcbnew.F_Cu)`. A plain `GetWidth()` prints an assertion.
- Footprint properties are fields: `fp.SetField(name, value)` (`kicad10.set_field` hides them on the fab layer). The sheet link uses `SetSheetname` and `SetSheetfile`, flipping uses `Flip(pos, pcbnew.FLIP_DIRECTION_TOP_BOTTOM)`, a rule area takes `SetDoNotAllowZoneFills`, and DNP is `SetDNP(True)`.
- KiCad 10 writes footprints one token per line. `kicadlib.read()` returns library footprints with each element on one line, so `config.FOOTPRINT_PATCHES` regexes match a whole `(pad ...)`.

## 3D models (optional)

KiCad 10's library models are STEP files. `sudo apt install kicad-packages3d` installs them (about 3 GB). Then set `export KICAD10_3DMODELS=/usr/share/kicad/3dmodels`. `kicad_check.py` then checks every model the board uses and stops on a missing one. Without the package, the renders show library parts without their bodies. To save space, extract only the folders a board uses from the package: `dpkg-deb --fsys-tarfile kicad-packages3d_*.deb | tar -x --wildcards './usr/share/kicad/3dmodels/RF_Module.3dshapes/*'`. The project's own drawn models (`models3d.py`, VRML) are always written into `<NAME>.3dshapes`.

## Assembly guide PDF (optional)

`make_guide.py` always writes `guide/guide.html`. To print it to PDF it needs playwright with Chromium:

```sh
python3 -m venv --system-site-packages ~/.venvs/kicadgen
~/.venvs/kicadgen/bin/pip install playwright
~/.venvs/kicadgen/bin/python -m playwright install --with-deps chromium
PYTHON=~/.venvs/kicadgen/bin/python ./build.sh ...
```

Without playwright, run `python3 htmlpdf.py <out>/guide/guide.html <out>/<PREFIX>_Assembly_and_Connectors.pdf "<title>"` on any machine that has it. The command is printed in the build log. The script needs nothing else from the build.

## Autorouting (optional)

Freerouting 2.4.1 (GPL-3.0, github.com/freerouting/freerouting) is not shipped inside the plugin (64 MB, and it needs Java 25 anyway). `generator/get_freerouting.py` fetches it from the project's GitHub release and checks it:

```sh
python3 get_freerouting.py            # download once into ~/.cache/boulder-hardware/freerouting/, check, print the path
python3 get_freerouting.py --check    # is a checked jar cached, is Java 25 there (no download)
python3 get_freerouting.py --jar ~/Downloads/freerouting-2.4.1.jar --copy   # a jar you already have: check, cache it
FREEROUTING_JAR=auto ./build.sh <project> <out>     # route.py calls the helper: download on first use
```

- The cache folder is `$BOULDER_CACHE_DIR`, else `$XDG_CACHE_HOME/boulder-hardware`, else `~/.cache/boulder-hardware` (or `--dir`). Only releases with a pinned size and SHA-256 are fetched; a download that differs is deleted. The download uses `HTTPS_PROXY` when set.
- Java 25: Ubuntu / Debian `sudo apt install openjdk-25-jre-headless`; macOS and Windows a Java 25 JDK such as Eclipse Temurin 25. Set `JAVA=/path/to/java` when `java` on the PATH is older.

The same by hand:

```sh
sudo apt install openjdk-25-jre-headless           # Freerouting 2.4.1 is built for Java 25
curl -fsSLO https://github.com/freerouting/freerouting/releases/download/v2.4.1/freerouting-2.4.1.jar
echo "251101c3eeac22d7e7dfcf6796603279e5d1000283eb82d8f093780f7afc6aa9  freerouting-2.4.1.jar" | sha256sum -c -
export FREEROUTING_JAR=$PWD/freerouting-2.4.1.jar
export FREEROUTING_PASSES=40 FREEROUTING_THREADS=1  # 1 thread = repeatable results
```

- `FREEROUTING_CMD` replaces `JAVA` and `FREEROUTING_JAR` when Freerouting runs somewhere else (another container, a host shell). It is a command line with `{dsn}`, `{ses}`, `{passes}` and `{threads}`, and the paths must be the same there.
- A small board routes in about a minute and a 250-part board in 5–20 minutes. Run long builds in the background (`nohup ... &`) and poll the log, because a foreground shell call may time out.

## Container

`../container/Dockerfile` is Ubuntu 26.04 with KiCad 10 and the footprint library from KiCad's PPA, the python libraries, poppler-utils, playwright with Chromium, Java 25 and Freerouting 2.4.1 (checked by SHA-256). It is the way to run the generator on macOS, Windows or an older distribution:

```sh
docker build -t boulder-kicad10 "${CLAUDE_PLUGIN_ROOT}/skills/kicad-generator/container"     # --build-arg WITH_3D=1: + 3D models
docker run --rm -u "$(id -u):$(id -g)" \
  -v "${CLAUDE_PLUGIN_ROOT}/skills/kicad-generator:/gen:ro" -v "$PWD:/work" boulder-kicad10 \
  sh -c 'cd /gen/generator && python3 doctor.py && ./build.sh /work/my-board /work/out/my-board'
```

The recipe installs the same packages as the verified setup (KiCad 10, python3-shapely 2.1, Java 25), but on the LTS release and from KiCad's PPA rather than 26.10's archive. It was written without a Docker daemon to build it, so check the first build with `doctor.py`.

## Claude's sandbox

The environment Claude builds in may give no KiCad 10 package and no way to mount `/proc` into another root. Verified workaround (October 2026):

- Set up a root filesystem of Ubuntu 26.10 in `/opt/k10`, with an HTTPS archive source when the proxy refuses plain HTTP. Install `kicad kicad-footprints python3-shapely python3-numpy python3-pil poppler-utils` in it, and copy the plugin into it.
- Run `build.sh` inside with `chroot /opt/k10 /usr/bin/env -i PATH=... HOME=/root sh -c '...'`. KiCad 10's python, `kicad-cli` and the renders work without `/proc`.
- Java runs without `/proc` once the loader finds its libraries (it locates them through `/proc/self/exe` otherwise): write the two folders `/usr/lib/jvm/java-25-openjdk-amd64/lib` and `.../lib/server` into `/etc/ld.so.conf.d/java25.conf` inside the root and run `ldconfig` there. The `openjdk-25-jre-headless` package's own setup script stops with "the java command requires a mounted proc fs": replace its `mountpoint -q /proc` test with `true` in `/var/lib/dpkg/info/openjdk-25-jre-headless:amd64.postinst` and run `dpkg --configure -a` (verified November 2026: Freerouting 2.4.1 routes inside the root). Without that, set `FREEROUTING_CMD` to a small script inside the root that writes the job to a shared folder and waits, and run Freerouting on the host for each job (the host sees the files under `/opt/k10`).
- `debootstrap` mounts `/proc` and `/sys` into the new root; where that is not allowed, put a `mount` and `umount` that do nothing first in `PATH` for the `debootstrap` call. The base system, KiCad 10 and the python packages install without them.
- The 3D renders take most of a build's time on a small machine (30–60 s each, six per routed build): `KICAD_RENDER=off` (or `basic`) while iterating, a full build before delivery.
- The guide PDF: run `htmlpdf.py` on the host afterwards.

## Running a build

```sh
cd "${CLAUDE_PLUGIN_ROOT}/skills/kicad-generator/generator"     # or a copy of it next to the projects
./build.sh /path/to/my-board /tmp/out/my-board
HW_LAYERS=4 ./build.sh /path/to/my-board /tmp/out/my-board-4l     # templates that read HW_LAYERS
./publish.sh /path/to/my-board /tmp/out/my-board /path/to/delivery/hardware
```

- Outputs: `<out>/<NAME>/` (the KiCad 10 project), `kicad_report.json` (ERC, netlist, DRC with schematic parity, models, renders), `render_{top,bottom,iso}.png`, `production/`, and with Freerouting `routed/<NAME>/`, `route_report.json`, `kicad_report_routed.json` and `<PREFIX>_autorouted_Gerbers.zip`.
- Copy the generator next to the user's projects when the project should be self-contained (`hardware/generator/`), and say which plugin version it came from.
- The out dir is wiped on every build; never point it at the project folder.
- Shell hygiene in long sessions: never `pkill -f <pattern>` with a pattern that also appears in your own command line (it kills the shell running it); stop a build by its PID.
