# kicad-cli 10 for checks and production outputs

Use this file when Claude runs KiCad's command-line tool on a user's project: to run ERC, DRC and schematic parity, to plot Gerbers and drill files, to turn KiCad's position file into a JLCPCB CPL with rotation offsets, to export BOMs, netlists, PDFs and STEP, to run a KiCad 10 jobset, or to work out why an export failed. The commands are wrapped by `scripts/kicad_project.py export` and `check` in this skill; taking over and versioning a project is in `kicad-projects/references/existing-projects.md`. Elsewhere: JLCPCB fabrication limits, assembly tiers and the pre-order checklist in `pcb-design/references/jlcpcb-dfm-assembly.md`; ERC / DRC findings inside a design review in `board-review/references/automated-checks.md` (also Docker and CI); the generator's own production files in `kicad-generator/references/production-files.md`; revision image diffs in `pcb-design/references/layout-eco-playbook.md` section 5.6.

Markers: **(verified in KiCad 10.0.6)** means the command or option was run with KiCad 10.0.6 kicad-cli in Claude's workspace, or read from its `--help`; KiCad 7.0.11 results are named as such. **(KiCad docs)** is the KiCad 10.0 CLI or user documentation. **(JLCPCB)** is JLCPCB's own help centre. **(common practice)** is widely used without an authoritative source.

## Quick rules

1. Check the version first: `kicad-cli version`. This skill runs KiCad 10's kicad-cli only: `kicad_project.py` refuses an older one (`KICAD_CLI_TOO_OLD`) and skips it when searching. An older kicad-cli also refuses KiCad 10 files (KiCad 7.0.11 did, verified).
2. Older kicad-cli versions lack what the checks and exports here use: KiCad 7.0.11 has no `sch erc`, no `pcb drc`, no `--exclude-dnp` and no PDF modes (verified with its `--help`).
3. ERC and DRC exit 0 even with violations unless `--exit-code-violations` is given; then they exit 5 when the reported severities contain violations (KiCad docs for DRC; ERC gave 5 with 22 warnings and 0 with `--severity-error`, verified in KiCad 10.0.6). Read the JSON report instead of trusting the exit code.
4. Run DRC with `--schematic-parity` and `--refill-zones`. The board is saved only with `--save-board` as well (verified in KiCad 10.0.6 help).
5. KiCad 10.0.6 reports value, footprint, DNP and field mismatches in parity as warnings (verified). A release needs zero parity items, not zero parity errors.
6. kicad-cli ignores KiCad lock files (verified). Exports from a project open in KiCad contain the last saved state.
7. Always pass `--units mm` to `pcb export pos`: the default is inches (verified in KiCad 10.0.6 help and output).
8. Use one origin for Gerbers, drill and CPL: `--use-drill-file-origin` (Gerbers, position file) goes with `--drill-origin plot` (drill files); both mean the drill/place origin (verified in KiCad 10.0.6 by comparing coordinates).
9. Plot Gerbers with `--check-zones` so stale zone fills are refilled; JLCPCB's KiCad guide also asks to check zone fills, use Protel extensions and subtract solder mask from silkscreen (JLCPCB).
10. JLCPCB's CPL needs Designator, Mid X, Mid Y, Layer (Top / Bottom) and Rotation, in millimetres, positive rotation counter-clockwise, Mid X / Mid Y the component centroid (JLCPCB).
11. KiCad's position file gives the footprint anchor, not the centroid. KLC F6.2 puts SMD anchors at the body centre and KLC F7.2 puts through-hole anchors on pin 1, so through-hole parts move.
12. No rotation offsets are built in: JLCPCB publishes no offset table. Find offsets in the placement preview and give them per footprint pattern.
13. With a chroot or container, every path passed to kicad-cli must be visible inside it: give a path map and work on a copy under the mapped folder.
14. Keep ERC / DRC reports with the release (`reports/` in the export) so the order can be traced to a clean check.

## 1. Finding and running kicad-cli

| Platform | Location |
|---|---|
| macOS | `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli` (KiCad docs) |
| Linux packages | `/usr/bin/kicad-cli` (verified with KiCad 10.0.6) |
| Windows | the `bin` folder of the KiCad 10.0 installation (unverified: not named in the CLI docs) |
| Docker | `kicad/kicad:10.0.x` images, see `board-review/references/automated-checks.md` section 8 |

`kicad_project.py` searches `--kicad-cli`, then `[kicad_project] kicad_cli`, then `BOULDER_KICAD_CLI`, the kicad-generator's `KICAD_CLI` or the older `KICAD10_CLI`, then the locations above, then `PATH`. A command line with a wrapper works, with a host-to-guest path map:

```bash
kicad_project.py export /tmp/claude-0/pro/work/board \
  --kicad-cli "chroot /opt/k10 /usr/bin/env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin HOME=/root kicad-cli" \
  --path-map /tmp/claude-0/pro=/pro
```

Only KiCad 10 or newer is used. Capabilities are still read from each sub-command's `--help` (for example whether `pcb drc --help` mentions `--schematic-parity`), and the script says what it skipped.

KiCad 7.0.11's kicad-cli offers `fp`, `pcb export` (drill, dxf, gerber, gerbers, pdf, pos, step, svg), `sch export`, `sym` and `version` (verified). On a KiCad 10 board it printed "KiCad was unable to open this file because it was created with a more recent version than the one you are running" and exited 255; on a KiCad 10 schematic, "Failed to load schematic file", exit 3 (verified). `kicad_project.py` compares `generator_version` with the kicad-cli version first and stops with `KICAD_CLI_TOO_OLD`.

## 2. Checks: ERC, DRC and schematic parity

```bash
kicad-cli sch erc --format json --severity-all --units mm -o erc.json board.kicad_sch
kicad-cli pcb drc --format json --severity-all --units mm --schematic-parity --refill-zones -o drc.json board.kicad_pcb
```

Options (verified in KiCad 10.0.6 help):

| Option | ERC | DRC | Meaning |
|---|---|---|---|
| `--format json` / `report` | yes | yes | report format (default `report`) |
| `--units mm` / `in` / `mils` | yes | yes | report units (default mm) |
| `--severity-all`, `--severity-error`, `--severity-warning`, `--severity-exclusions` | yes | yes | what goes into the report; the last three combine |
| `--exit-code-violations` | yes | yes | exit 5 when reported violations exist (KiCad docs for DRC; same for ERC, verified) |
| `-D KEY=VALUE` | yes | yes | override a project text variable |
| `--schematic-parity` | | yes | compare the board with the schematic of the same name |
| `--refill-zones` | | yes | refill zones before checking |
| `--save-board` | | yes | save the refilled board; only with `--refill-zones` |
| `--all-track-errors` | | yes | every error per track, not only the first |

JSON layout: ERC has `sheets[]` with `path` and `violations[]`; DRC has `violations[]`, `unconnected_items[]` and `schematic_parity[]`. Each item has `type`, `severity`, `description`, `items[]` and `excluded` when the user excluded it (layout as in `board-review/references/automated-checks.md` section 5).

How `check` and `export` use them: they call board-review's `kicad_review.run_kicad_cli` (ERC, then DRC with parity and zone refill), keep the two JSON files, and count items by severity, leaving out excluded items. Errors in ERC, DRC violations, unconnected items or parity stop `export` unless `--force`. `check` shows parity warnings as a warning item and fails through its own comparison of the files on missing footprints and on value or footprint differences.

What KiCad 10.0.6 reported on this skill's fixture (verified):

| Case | ERC | DRC | Parity |
|---|---|---|---|
| Rev A as written | 22 warnings, all `lib_symbol_issues` (no standard libraries in the workspace) | 0 | 0 |
| Rev B (C1 turned, D11 flipped, tracks left) | as rev A | 4 `shorting_items` / `solder_mask_bridge` errors, 4 unconnected, 2 dangling-track warnings, 1 `lib_footprint_mismatch` | 0 |
| Rev A with value, footprint, DNP and LCSC changed in the schematic only | | 0 | 4 warnings: `footprint_symbol_mismatch` ×3, `footprint_symbol_field_mismatch` ×1 |

Lock files: KiCad names them `~<file name>.lck` next to the file, with a JSON body holding user name, host name and a token (KiCad source). kicad-cli 10.0.6 ran ERC, DRC and `sch upgrade --force` with foreign locks present and left no locks behind (verified); a KiCad 10.0.0-rc1 issue report describes a project lock left behind by `sch erc` (a lead, not seen with 10.0.6).

## 3. Gerbers and drill files

```bash
kicad-cli pcb export gerbers -o fab/ -l F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts \
  --subtract-soldermask --check-zones --use-drill-file-origin board.kicad_pcb
kicad-cli pcb export drill -o fab/ --format excellon --excellon-units mm --excellon-separate-th \
  --generate-map --map-format pdf --drill-origin plot board.kicad_pcb
```

Gerber options used or worth knowing (verified in KiCad 10.0.6 help):

| Option | Use |
|---|---|
| `-l` / `--layers` | untranslated layer names; add `In1.Cu` ... on multilayer boards |
| `--cl` / `--common-layers` | layers added to every plot (rarely wanted for fab files) |
| `--board-plot-params` | use the plot settings saved in the board instead of the command line |
| `--subtract-soldermask` | remove silkscreen where the mask is open |
| `--check-zones` | check and refill zones if needed before plotting |
| `--use-drill-file-origin` | plot from the drill/place origin |
| `--no-protel-ext` | KiCad `.gbr` names instead of `.gtl` / `.gbl` ...; the default is Protel extensions |
| `--no-x2`, `--no-netlist`, `--disable-aperture-macros` | for old CAM tools that reject Gerber X2 attributes |
| `--precision 5` / `6` | coordinate digits (default 6) |
| `--variant` | plot one design variant (KiCad 10) |

Output names on the fixture: `demo-F_Cu.gtl`, `demo-B_Cu.gbl`, `demo-F_Paste.gtp`, `demo-B_Paste.gbp`, `demo-F_Silkscreen.gto`, `demo-B_Silkscreen.gbo`, `demo-F_Mask.gts`, `demo-B_Mask.gbs`, `demo-Edge_Cuts.gm1`, plus the job file `demo-job.gbrjob` (verified in KiCad 10.0.6).

Drill options (verified in KiCad 10.0.6 help): `--format excellon|gerber`, `--drill-origin absolute|plot`, `--excellon-zeros-format decimal|suppressleading|suppresstrailing|keep` (default decimal), `--excellon-oval-format route|alternate` (default alternate), `-u mm|in` (default mm), `--excellon-separate-th`, `--generate-map` with `--map-format pdf|gerberx2|ps|dxf|svg`, `--generate-report`. Without `--excellon-separate-th` the fixture gave one `demo.drl`; with it `demo-PTH.drl` and `demo-NPTH.drl` with one map each (verified). JLCPCB's KiCad guide asks for alternate oval mode, millimetres and decimal zeros, which are kicad-cli's defaults (JLCPCB). Its guide uses the absolute drill origin with Gerbers at their default absolute origin; the drill/place origin for all files works as well, as long as Gerbers, drill files and CPL share it (common practice).

Origin check on the fixture (drill/place origin at 100, 130 mm): a via at board position (110, 118.5) appeared in the drill file as `X110.0Y-118.5` with the absolute origin and as `X10.0Y11.5` with `--drill-origin plot`; the Edge.Cuts Gerber started at `X0Y30000000` with `--use-drill-file-origin` and at `X100000000Y-100000000` without (verified in KiCad 10.0.6).

`kicad_project.py export` uses the drill/place origin for all three when the board has one (`origin = auto`), else the absolute origin for all three and a note; `--origin absolute|aux` forces either.

## 4. Pick and place: from KiCad's position file to a JLCPCB CPL

### 4.1 KiCad's position file

```bash
kicad-cli pcb export pos --format csv --units mm --side both --use-drill-file-origin -o pos.csv board.kicad_pcb
```

| Option | Meaning (verified in KiCad 10.0.6 help) |
|---|---|
| `--side front|back|both` | default both |
| `--format ascii|csv|gerber` | default ascii |
| `--units in|mm` | default in |
| `--bottom-negate-x` | negative X for bottom parts |
| `--use-drill-file-origin` | coordinates from the drill/place origin |
| `--smd-only`, `--exclude-fp-th` | leave out through-hole footprints |
| `--exclude-dnp` | leave out DNP footprints (not in KiCad 7) |
| `--variant` | one design variant |

CSV header `Ref,Val,Package,PosX,PosY,Rot,Side`; Side is `top` or `bottom`; Y grows upwards; a footprint stored at 270° is written as `-90`; footprints with "exclude from position files" are left out; DNP footprints are listed unless `--exclude-dnp` (verified in KiCad 10.0.6).

### 4.2 What JLCPCB asks for

JLCPCB's pick-and-place article lists Designator, Mid X / Mid Y ("the X/Y coordinate of the component centroid"), Layer (Top / Bottom) and Rotation, with metric units and positive rotation counter-clockwise; CSV, XLS or XLSX (JLCPCB). Its KiCad article renames Ref, PosX, PosY, Rot and Side to Designator, Mid X, Mid Y, Rotation and Layer, and asks for millimetres (JLCPCB). Neither defines the zero orientation or how bottom-side rotations are read.

### 4.3 What `export` writes

For each row of the position file the script:

1. drops parts that are DNP (schematic or board), excluded from the BOM, board-only, or not in the schematic's BOM;
2. checks that the position file's point equals the footprint's anchor in the board file (with the same origin); if not, it keeps the anchor and warns;
3. moves the point to the body centre: the centre of the footprint's fab-layer outline, else its courtyard, else its pads (`--cpl-centre anchor` keeps KiCad's anchor);
4. adds the first matching rotation offset, then reduces the angle to 0–360°;
5. writes `Designator, Mid X, Mid Y, Layer, Rotation` with `Top` / `Bottom`, millimetres with an `mm` suffix (as the plugin's generator writes them, common practice; `cpl_mm_suffix = false` for plain numbers).

Fixture example (verified in KiCad 10.0.6): J1 is a 1 × 2 header whose anchor is pin 1 at (3.000, 22.000) mm from the drill/place origin; its fab outline runs from −1.27 to +3.81 mm along the pins, so the CPL gives Mid Y 20.730 mm (computed: 22.000 − 1.27). R1, stored at 270°, comes out as 270, not −90.

The BOM written next to the CPL lists exactly the CPL's designators; BOM parts without a CPL row (excluded from position files, loose items) go to `<name>-not-assembled.csv`, and the script warns about designators found in one file only.

### 4.4 Rotation offsets

JLCPCB places its own library part at Mid X / Mid Y and turns it by Rotation. When its part's zero orientation differs from KiCad's footprint, the preview shows the part turned by 90°, 180° or 270°. Offsets depend on the part JLCPCB stocks, not only on the package, so this skill ships none (common practice; `pcb-design/references/jlcpcb-dfm-assembly.md` section 13 lists the packages that most often need one).

Give offsets as `PATTERN=DEGREES`, first match wins:

```bash
kicad_project.py export hw/board --rot "SOT-23*=180" --rot "bottom:QFN-*=90" --rot ref:J3=270
```

```toml
[kicad_project.cpl_rotation]
"PinSocket_2x08_P2.54mm_Vertical" = 90      # seen in the preview on 5 Oct 2026 (the generator's note)
"bottom:SOIC-8*" = 180
"ref:U4" = 270
```

```csv
pattern,degrees,side
SOT-23*,180,
QFN-*,90,bottom
```

Patterns match the footprint name (`SOT-23-6`) or the full library ID (`Package_TO_SOT_SMD:SOT-23-6`) with shell wildcards; `top:` / `bottom:` restrict the side; `ref:` matches references. Order: `--rot` options, then `--rot-file`, then `boulder.toml`. The export lists which parts got which offset; write the date and the preview that showed it next to each entry.

Procedure: export without offsets, upload BOM and CPL, inspect every polarised or asymmetric part in the preview (pin 1, cathode, connector opening), add an offset per wrong footprint, export again, re-upload, repeat until clean. Bottom-side parts need their own entries when the preview shows them wrong; there is no documented rule to derive them from the top side.

## 5. The export package

| Path | Contents |
|---|---|
| `fab/` | Gerbers, drill files, drill maps, Gerber job file |
| `<name>-fab.zip` | everything in `fab/`, for the board house |
| `assembly/<name>-pos-kicad.csv` | KiCad's position file as written |
| `assembly/<name>-cpl-jlcpcb.csv` | JLCPCB CPL |
| `assembly/<name>-bom-jlcpcb.csv` | JLCPCB BOM, designators equal to the CPL |
| `assembly/<name>-bom.csv`, `-bom.md` | full BOM with MPN, LCSC and DNP lines |
| `assembly/<name>-not-assembled.csv` | BOM parts not in the CPL (only when there are some) |
| `docs/<name>-schematic.pdf` | all sheets |
| `docs/<name>-pcb.pdf` | one page per layer (`--mode-multipage`, Edge.Cuts on every page) |
| `docs/<name>.step` | with `--step` (`--subst-models` replaces VRML with STEP models of the same name) |
| `reports/erc.json`, `reports/drc.json` | the checks the export passed |
| `manifest.json` | kicad-cli version, origin, sha256 of inputs and outputs, git state, warnings |

The output folder defaults to `<project>/production/<name>-<timestamp>` and is never reused unless `--overwrite`. On the fixture the whole export took a few seconds (verified in KiCad 10.0.6).

Typical packages (common practice):

| Order | Send |
|---|---|
| Bare PCB (any fab) | `<name>-fab.zip`; board options (thickness, finish, colour) in the order form |
| JLCPCB PCB + assembly | the zip, `bom-jlcpcb.csv`, `cpl-jlcpcb.csv`; check the placement preview |
| Assembler with own sourcing | the zip, `bom.csv` (MPN and manufacturer), the position file or CPL, `pcb.pdf` with fab layers, and the DNP list |
| Mechanical integration | `<name>.step` and the outline size from `info` |

## 6. Other kicad-cli exports

BOM with kicad-cli alone (verified in KiCad 10.0.6; footprints keep their library nickname):

```bash
kicad-cli sch export bom --fields "Value,Reference,Footprint,LCSC" \
  --labels "Comment,Designator,Footprint,LCSC Part #" --group-by "Value,Footprint,LCSC" \
  --ref-range-delimiter "" --exclude-dnp -o bom.csv board.kicad_sch
```

Parts with "Exclude from bill of materials" are left out; `--include-excluded-from-bom` is marked deprecated with no effect; `--preset` and `--format-preset` use BOM presets saved in the schematic; the default fields are `Reference,Value,Footprint,QUANTITY,DNP` (verified in KiCad 10.0.6 help). `kicad_project.py bom` adds alias handling, DNP lines, consistency checks and the JLCPCB footprint names without nickname.

Other commands (verified in KiCad 10.0.6 help unless marked):

| Task | Command |
|---|---|
| Netlist | `kicad-cli sch export netlist --format kicadsexpr` (also kicadxml, cadstar, orcadpcb2, spice, spicemodel, pads, allegro) |
| Schematic PDF | `kicad-cli sch export pdf -o out.pdf board.kicad_sch` (`--black-and-white`, `--pages 1,3`, `--exclude-drawing-sheet`) |
| Board PDF | `kicad-cli pcb export pdf --mode-multipage -l F.Cu,B.Cu,F.SilkS --cl Edge.Cuts -o out.pdf board.kicad_pcb` (`--mode-single`, `--mode-separate`, `--mirror`, `--scale`) |
| STEP | `kicad-cli pcb export step --force --subst-models -o board.step board.kicad_pcb` (`--no-dnp`, `--board-only`, `--include-tracks`) |
| Save in the current format | `kicad-cli sch upgrade [--force]`, `pcb upgrade [--force]`, `sym upgrade`, `fp upgrade` |
| Jobset | `kicad-cli jobset run [--stop-on-error] -f outputs.kicad_jobset [--output <description or id>] board.kicad_pro` |

Jobsets (KiCad 10): a `.kicad_jobset` file lists output jobs (Gerbers, BOM, PDFs, ERC / DRC and others, each configured like the manual export) and destinations (a folder or a zip archive). Create one in the project manager with File → New Jobset File…; jobs run into a temporary folder and move to the destination when all its jobs finished (KiCad docs). Without `--stop-on-error` later jobs still run after a failure (KiCad docs). `export --jobset FILE` runs a jobset after the ERC / DRC gate; the CPL with offsets and the checked BOM still come from `kicad_project.py`, because a jobset has no JLCPCB rotation table.

## 7. Variants, CI gating and a worked release

### 7.1 Design variants (KiCad 10)

KiCad 10's `sch export netlist`, `sch export bom`, `sch export pdf`, `pcb export gerbers`, `pcb export pdf`, `pcb export pos` and `pcb export step` take `--variant NAME`, repeatable, with `${VARIANT}` in the output path for one file per variant; without it the default variant is written (verified in KiCad 10.0.6 help). `kicad_project.py` reads the default values only and `set` warns when a symbol carries variant overrides. For a variant order, export its BOM and position file with kicad-cli's `--variant` and build the CPL from that position file.

### 7.2 Gating CI on the JSON reports

The exit code with `--exit-code-violations` counts warnings too when they are reported. To fail a CI job on errors but keep warnings visible, read the report (own example):

```python
import json, sys

def errors(path):
    rep = json.load(open(path, encoding="utf-8"))
    groups = [s.get("violations", []) for s in rep.get("sheets", [])]          # ERC
    groups += [rep.get(k, []) for k in ("violations", "unconnected_items", "schematic_parity")]  # DRC
    return sum(1 for g in groups for v in g if v.get("severity") == "error" and not v.get("excluded"))

n = errors("erc.json") + errors("drc.json")
print("%d error(s)" % n)
sys.exit(1 if n else 0)
```

`kicad_project.py check --json` does the same and more (parity warnings, file comparison, BOM fields); its exit code is 1 when any check fails. Workflow files for GitHub Actions with the KiCad 10 container are in `board-review/references/automated-checks.md` section 8.

### 7.3 Worked release of the fixture

On the rev A fixture with KiCad 10.0.6 kicad-cli (verified):

1. `kicad_project.py check demo_revA --fab jlcpcb`: locks, annotation, footprints, outline (40.00 × 30.00 mm), file parity, DRC (0 / 0) and parity (0 / 0) pass; ERC shows 22 library warnings; `bom_fields` fails on J1 and U1 without LCSC numbers, so the summary is "not ready: bom_fields failed" and the exit code 1.
2. `kicad_project.py export demo_revA`: the gate passes (no errors), the fab folder gets nine Gerbers, `demo-PTH.drl` and `demo-NPTH.drl` with their maps and the job file; the CPL has ten rows (R4 DNP and TP1 out of the BOM are left out, H1 is not in the position file); the JLCPCB BOM lists the same ten designators, J1 and U1 with an empty LCSC column; status warn.
3. Rev B (C1 turned and D11 flipped without rerouting): the gate stops on DRC errors (shorts, unconnected items), writes only `reports/`, and exits 1; `--force` would export anyway, which is only for files nobody orders.

## 8. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| "unable to open this file because it was created with a more recent version" | kicad-cli older than the files | KiCad 10 kicad-cli |
| `KICAD_CLI_TOO_OLD` | the kicad-cli found or given is older than KiCad 10 | KiCad 10's kicad-cli (`--kicad-cli`, `BOULDER_KICAD_CLI`) |
| ERC exit 0 with errors in the report | no `--exit-code-violations` | Read the JSON; `check` does |
| Hundreds of `lib_symbol_issues` / `lib_footprint_issues` warnings | libraries not available where kicad-cli runs | Project-local libraries (`existing-projects.md` section 3) or KiCad's libraries in the container |
| DRC unconnected items that KiCad's GUI does not show | zones not filled in the saved file | `--refill-zones` (and `--check-zones` for Gerbers) |
| Position file values about 25 times too small | inches | `--units mm` |
| CPL parts offset by the same amount in the JLCPCB preview | Gerbers and CPL from different origins | Same origin everywhere (section 3) |
| Through-hole parts off their pads in the preview | CPL uses the anchor (pin 1) | Body centres (`--cpl-centre body`, the default) |
| Part turned 90° or 180° in the preview | JLCPCB's part zero differs from KiCad's | Rotation offset (section 4.4) |
| "is outside the path map" | project not under the mapped folder of a wrapped kicad-cli | Copy the project under the host folder of `--path-map` |
| Export stops on parity | schematic changed, board not updated | Update PCB from Schematic, then export |

## Corrections to common advice

- "kicad-cli's DRC fails the build when it finds problems." It exits 0 unless `--exit-code-violations` is given (KiCad docs; verified in KiCad 10.0.6).
- "The position file is in millimetres." kicad-cli's default unit for `pcb export pos` is inches (verified in KiCad 10.0.6 help and output).
- "JLCPCB has a standard rotation table you can apply." JLCPCB's help pages give none; offsets are found per part in the placement preview, and any table you keep is your own record.
- "Gerbers with `--use-drill-file-origin` and drill files with the absolute origin are fine." The files then disagree by the origin offset; use `--drill-origin plot` with `--use-drill-file-origin` (verified coordinates in section 3).
- "Plotting refills zones." Only with `--check-zones`; otherwise the saved fills are plotted (KiCad 10.0.6 help).
- "Parity warnings are cosmetic." In KiCad 10.0.6 a different value, footprint, DNP flag or LCSC field between symbol and footprint is a parity warning (verified); the BOM comes from the schematic and the CPL from the board, so they would disagree.

## Sources

https://docs.kicad.org/10.0/en/cli/cli.html
https://docs.kicad.org/10.0/en/kicad/kicad.html
https://docs.kicad.org/doxygen/lockfile_8h_source.html
https://docs.kicad.org/doxygen/wildcards__and__files__ext_8cpp_source.html
https://gitlab.com/kicad/code/kicad/-/issues/23220
https://klc.kicad.org/footprint/f6/f6.2
https://jlcpcb.com/help/article/46-pick-place-file-for-pcb-assembly
https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad
https://api.jlcpcb.com/help/article/how-to-generate-bom-and-centroid-files-from-kicad-8
https://jlcpcb.com/help/article/2201-how-to-generate-gerber-and-drill-files-in-kicad-8
