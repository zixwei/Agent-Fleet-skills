# Panels for production

`scripts/panelize.py` plans a panel, writes a KiKit preset, runs KiKit and checks the result. KiKit (MIT licence) is the panelizer; version 1.8.0 added KiCad 10 support and dropped KiCad versions older than 9 (KiKit release notes, GitHub, checked 2026-10-13).

## 1. When to panelize

- Small boards: JLCPCB and most assemblers need a minimum board or panel size for SMT, and a panel lowers the per-board handling cost (`parts-sourcing/scripts/quote.py` counts per board).
- Boards without room for fiducials and tooling holes: the panel rails carry them.
- Alternative: order single boards and let the fab panelize ("panel by JLCPCB"); then the fab chooses tabs and rails and the CPL stays the single-board one. Panelize yourself when you need control of tab positions (connectors, antennas on the edge) or the panel drawing for a test jig.

## 2. JLCPCB rules used (checked 2026-10-13)

| Rule | Value | Source |
|---|---|---|
| SMT process edges (rails) | 5 mm | JLCPCB help, "Specifications for adding process edges and positioning holes" (updated 2026-09-09) |
| Tooling (positioning) holes | 2 mm | same |
| Fiducials | 1 mm, 3.85 mm from the panel edge | same |
| Mouse-bite holes | 0.60 mm, 0.35-0.4 mm between holes (0.3 mm minimum), 5-8 holes per tab | JLCPCB blog, "Mouse Bite Panelization Guide" |
| Tabs per edge | at least 2 on boards up to 30 mm, one more every 50-60 mm | same |
| Gap between boards (mouse bites) | 1.6-2 mm typical, 1.2 mm minimum | same |
| Longest panel side (mouse bites) | under 250 mm suggested | same |
| V-cut | straight, edge to edge; boards 0.6 mm or thicker; 25° both sides, about one third of the thickness left | JLCPCB blog, "V-Cut Panelization Standards" |
| Copper to V-cut line | 0.4 mm minimum, 1.0 mm recommended, 2.0 mm for tall or stress-sensitive parts | same |
| V-cut panel size | 70 × 70 mm to 475 × 475 mm, zero gap between boards, connecting edge 3 mm (5 mm for boards 0.8 mm or thinner) | same |

Where the tooling holes and fiducials sit along the rails is a common choice of this script (holes 5 mm from the ends, fiducials 10 mm), not a JLCPCB number. Check the current pages before relying on a value.

## 3. Install KiKit

KiKit imports KiCad's `pcbnew` module, so it runs with the Python that KiCad uses:

- Linux: `pip install kikit` for the system Python that has KiCad's `pcbnew` (`python3 -c "import pcbnew"` works).
- macOS: KiCad's bundled Python, `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 -m pip install kikit`.
- Windows: the "KiCad Command Prompt", then `pip install kikit`.

Give that Python to `panelize.py` with `--kikit-python` (or `BOULDER_KIKIT_PYTHON`): the script then runs KiKit through a small launcher it writes into the output folder. The launcher also fixes KiCad builds whose bindings were made with SWIG 4.5 (for example Ubuntu 26.10's KiCad 10 package), where KiKit otherwise stops with "'SwigPyIterator' object has no attribute 'next'". With KiKit on the PATH, `--kikit kikit` works too.

## 4. Use

```sh
python3 scripts/panelize.py hardware/Board/Board.kicad_pcb --kikit-python python3 --dry-run   # plan only
python3 scripts/panelize.py hardware/Board/Board.kicad_pcb --kikit-python python3 --fab --rot "SOT-23*=180"
```

- Grid: `--auto` (default) takes the fewest boards that make both panel sides at least 70 mm (`--min-side`) and none longer than 250 mm (`--max-side`); `--grid 2x3` sets it.
- `--style mousebites` (default; any outline) or `vcuts` (rectangular outlines only, no parts over the edge).
- `--rails tb` (default), `lr`, `frame` or `none`; `--text` writes the title and revision on the top rail.
- Parts that hang over the board edge (USB receptacles, module antennas) widen the gaps so neighbours and rails clear them, and are listed: the tabs on those edges sit under the overhang, so look at the panel in KiCad and move tabs or parts where needed (KiKit's own `annotation` tabs place tabs where footprints say).
- `--fab` runs `kikit fab jlcpcb`: Gerbers and drill files of the panel, and with the board's schematic next to it the BOM and the CPL of the whole panel. The CPL repeats each designator once per board, the form KiKit uses for JLCPCB panels. `--rot` writes KiKit correction patterns for the CPL rotations (same patterns as `kicad_project.py export --rot`).
- Output: `panel/<name>_panel.kicad_pcb` (open it in KiCad), `panel_preset.json` (rerun KiKit with it directly), `panel_drc.json` (kicad-cli DRC with zones refilled), `panel.json`, `jlcpcb/`.

## 5. Reading the result

- DRC findings that involve KiKit items (`KiKit_MB_*` mouse bites, `KiKit_FID_*`, tooling holes) are usual: the holes sit on the break line, closer to each other and to copper than the board's own rules allow. The script counts them apart from findings between the boards' own items, which need a fix.
- Look at the panel render (`kicad-cli pcb render`) or KiCad's 3D view: rails, fiducials, tooling holes, tabs away from connectors and antennas.
- In JLCPCB's order, choose "panel by customer", the panel size from `panel.json`, and check every polarised part in the placement preview.
