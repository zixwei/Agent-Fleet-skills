# Generic KiCad generator

Builds a complete, checked KiCad 10 project and its production files from a project folder
(`config.py`, `netlist.py`, `parts.json`, `placement.py`, optional `extra.py`).

```sh
python3 doctor.py                               # what this machine has and what it is missing
./build.sh <project dir> <out dir>              # schematic, PCB, checks, BOM, CPL, KiCad 10 checks, renders, guide
HW_LAYERS=4 ./build.sh ../template /tmp/out/t4  # templates that read HW_LAYERS
./publish.sh <project dir> <out dir> <target>   # KiCad 10 project + production/ + autorouted/
```

Needs KiCad 10 (`pcbnew` python module, `kicad-cli`, footprint library), shapely 2.1+, numpy, Pillow, pdfunite.
Optional environment: `PYTHON`, `KICAD_CLI`, `KICAD10_FOOTPRINT_DIR`, `KICAD10_3DMODELS` (model check, renders with
every part), `FREEROUTING_JAR` (+ `JAVA`, `FREEROUTING_PASSES`, `ROUTE_REUSE_SES`) or `FREEROUTING_CMD` for the
autorouted copy and its Gerbers. Without KiCad 10 for the system: `../container/Dockerfile`.

| Script | Step |
|---|---|
| `doctor.py` | checks python, KiCad 10, the libraries and the optional tools; prints fixes |
| `hwproj.py` | loads the project files (`HW_PROJECT`) for every other script |
| `sch.py`, `layout.py`, `kicad_items.py` | schematic DSL, layout engine, KiCad schematic writer |
| `gen_kicad.py`, `project_file.py`, `custom_fp.py`, `models3d.py`, `kicadlib.py` | schematic, libraries, project file and rules, custom footprints, 3D models, KiCad 10's footprint library |
| `check_sch.py` | KiCad's netlist = intended netlist, pins = pads |
| `kicad10.py` | KiCad 10's `pcbnew` for the board steps (version check, API helpers) |
| `gen_pcb.py`, `copperlib.py`, `silk.py` | PCB: outline, layers, pours, placement, generator copper, mains fence, silkscreen |
| `check_pcb.py`, `drc.py` | links, pad nets, outline; KiCad's DRC through `kicad-cli` |
| `jlc.py`, `make_cpl.py`, `make_bom.py` | JLCPCB CPL (body centres, bottom-side rotation 180° − KiCad's angle), BOM, parts not assembled |
| `kicad_check.py` | KiCad 10's ERC, netlist, DRC with schematic parity, 3D models, renders (`KICAD_RENDER=high`, `basic` or `off`); Gerbers of the routed copy |
| `make_guide.py`, `htmlpdf.py` | assembly and connector guide (HTML, PDF with playwright) |
| `route.py`, `finish_routes.py` | Freerouting; autorouted pieces back to their net class width; finishing router with 45° tracks; plane fan-out vias; ground stitching vias (grid, pour islands, next to the vias of critical nets); pair length and via report |
| `get_freerouting.py` | downloads Freerouting 2.4.1 from its GitHub release into a cache, checks size and SHA-256, prints the jar path; `FREEROUTING_JAR=auto` makes `route.py` call it |
| `firmware_pins.py` | firmware pin files from the intended netlist (`firmware/`: pins.json, board_pins.h, Kconfig, Zephyr overlay, pins.py; ESP32 pin check) |
| `enclosure_hook.py` | runs `enclosure-design/scripts/enclosure.py` for boards with an `ENCLOSURE` entry (`enclosure/`) and stamps the result |

Tests that need neither KiCad's python nor kicad-cli: `python3 -m pytest tests/` (the template tests need KiCad 10's
footprint library). Documentation: `../SKILL.md` and `../references/` (setup: `../references/tooling-setup.md`).
