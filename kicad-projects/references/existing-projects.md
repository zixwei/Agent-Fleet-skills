# Taking over an existing KiCad project

Use this file when the user hands over a KiCad project they or someone else drew (not one built by `kicad-generator`) and Claude has to find out what is in it, clean up its libraries, put the BOM fields in order, keep it under version control, compare revisions, carry an engineering change through, package a release, or move it from KiCad 7 to KiCad 10. Commands are those of `scripts/kicad_project.py` in this skill; the kicad-cli side is in `kicad-projects/references/kicad-cli-production.md`. Elsewhere: revision naming, ECO records, rework and the KiCad change workflow in `pcb-design/references/layout-eco-playbook.md`; JLCPCB fabrication and assembly rules in `pcb-design/references/jlcpcb-dfm-assembly.md`; design review detectors in `board-review/references/automated-checks.md`; new footprints and symbols in `kicad-library/references/footprints-from-datasheets.md` and `kicad-library/references/symbols-and-pin-tables.md`; stock and prices in `parts-sourcing/references/sourcing-and-lifecycle.md`.

Markers: **(verified in KiCad 10.0.6)** means the behaviour was observed with KiCad 10.0.6 kicad-cli in Claude's workspace (or with KiCad 7.0.11 where named). **(KiCad source)** means the KiCad source code as published in KiCad's own Doxygen documentation. **(common practice)** is widely used without an authoritative source.

## Quick rules

1. Run `kicad_project.py info` before anything else and read the "written by" line of every file. Mixed KiCad versions in one project are the first thing to fix.
2. Never edit a project that is open in KiCad. A lock file `~<file>.lck` next to a file means it is open, or a crash left the lock behind (KiCad source).
3. kicad-cli does not check lock files: ERC, DRC and even `sch upgrade --force` ran beside foreign locks (verified in KiCad 10.0.6). Check them yourself; `set` refuses to write when one exists.
4. Edit fields with `set --dry-run` first, then without. Every write is backed up to `boulder-backups/` with a time stamp, and refused if the file changed after it was read.
5. Change the schematic, then update the board from it (Update PCB from Schematic, F8). A footprint swap is never done by text edits on the board.
6. A symbol inside a sheet that is used twice stores its fields once. Changing R10 changes R11; `set` refuses unless both get the same value or `--all-instances` is given.
7. Keep libraries with the project: a project `sym-lib-table` / `fp-lib-table` with `${KIPRJMOD}` paths and the `.kicad_sym` / `.pretty` folders in the repository.
8. Commit `.kicad_pro`, every `.kicad_sch`, `.kicad_pcb`, both library tables, project libraries, `.kicad_dru`, `.kicad_wks` and `.kicad_jobset`. Ignore `.kicad_prl`, `fp-info-cache`, `*-backups/`, `.history/`, `~*.lck` and `boulder-backups/`.
9. Pick one LCSC field name per project (default `LCSC`) and one MPN field name (`MPN`). Check every LCSC number on its lcsc.com page before it goes into the schematic.
10. DNP lives in two places: the symbol flag and the footprint attribute. They disagree until Update PCB runs; `check` and `export` report it.
11. Compare revisions from data, not by eye: `kicad_project.py diff old new` for parts, nets and placement, plus the layer image diff of `pcb-design/references/layout-eco-playbook.md` section 5.6 for copper and silkscreen.
12. Re-annotate only new parts. The diff recognises a renumbered part by its symbol ID, but BOMs, CPLs and ECOs still name parts by reference.
13. Upgrade KiCad 7 projects on a branch or a copy, commit the format change on its own, and never open the result in KiCad 7 again: older KiCad cannot read files written by newer KiCad (KiCad 10 documentation).
14. Release only from a clean, tagged commit: `check` passes, `export` writes a manifest with the checksums of the inputs and outputs.
15. Schematic/PCB parity in KiCad 10.0.6 reports value, footprint, DNP and field differences as warnings, not errors (verified in KiCad 10.0.6). Read the warnings, or rely on `check`, which fails on value and footprint mismatches.

## 1. Inventory: what is in the folder

### 1.1 Files

| File | Role | In git |
|---|---|---|
| `<name>.kicad_pro` | project settings shared by schematic and board (JSON) | yes |
| `<name>.kicad_prl` | local view settings (layer visibility, selection filter) | no: "does not need to be ... put under version control" (KiCad 10 docs) |
| `*.kicad_sch` | root schematic and every sub-sheet | yes |
| `<name>.kicad_pcb` | board, with a copy of every footprint used | yes |
| `sym-lib-table`, `fp-lib-table` | project library tables | yes |
| `*.kicad_sym`, `*.pretty/*.kicad_mod` | project symbol and footprint libraries | yes |
| `*.kicad_dru` | custom design rules | yes |
| `*.kicad_wks` | drawing sheet (title block) | yes |
| `*.kicad_jobset` | output jobs and destinations (KiCad 10) | yes |
| `fp-info-cache` | footprint list cache | no (KiCad 10 docs) |
| `<name>-backups/` | zip backups made by KiCad | no |
| `.history/` | KiCad 10 local history, a hidden git repository KiCad manages | no ("you may want to exclude" it, KiCad 10 docs) |
| `~<file>.lck` | lock of an open file | never |
| `boulder-backups/` | backups written by `kicad_project.py set` | no |

File extensions (`kicad_dru`, `kicad_wks`, `kicad_jobset`, `kicad_prl`) and the lock-file name are KiCad constants (KiCad source, `wildcards_and_files_ext.cpp`).

### 1.2 Which KiCad wrote a file

Every S-expression file starts with `(version YYYYMMDD)`. Files from KiCad 8 and newer also carry `(generator_version "10.0")`; the schematic format history marks it "20231120 generator_version; V8 cleanups" (KiCad source, `sch_file_versions.h`). KiCad 5 boards carry `(host pcbnew "5.1.x")`. KiCad 5 schematics are the legacy `.sch` text format.

| File | Version KiCad 10.0.6 writes (verified in KiCad 10.0.6) |
|---|---|
| `.kicad_sch` | 20260306 |
| `.kicad_pcb`, `.kicad_mod` | 20260206 |
| `.kicad_sym` | 20251024 |

`info` reports "KiCad 10.0" when `generator` is `eeschema` / `pcbnew` and `generator_version` is 10.0, "<tool> (KiCad 10.0 format)" for third-party writers, and "KiCad 7 or older" when the token is missing. It warns when a file is newer than KiCad 10.0.6 writes, because a 10.0.x kicad-cli may then refuse it.

### 1.3 Reading the hierarchy

A sheet symbol names its file (`Sheetfile`) and its instance name (`Sheetname`). One file can be placed several times; each placement has its own instance path `/<root uuid>/<sheet uuid>`. Since schematic format 20221004 (KiCad source: "Move instance data back into symbol definition") each placed symbol lists its references per path:

```
(instances (project "demo"
    (path "/f0b7.../a1c2..." (reference "R10") (unit 1))
    (path "/f0b7.../9e44..." (reference "R11") (unit 1))))
```

Value, Footprint and the other fields are stored once in the symbol (format 20221126: "Remove value and footprint from instance data"), so all instances share them. Older KiCad 6 files kept references in the root sheet's `symbol_instances`; `set` refuses those until they are saved by KiCad 7 or newer.

### 1.4 The `info` report

```bash
kicad_project.py info hw/board
kicad_project.py info hw/board --kicad-config-dir ~/.config/kicad/10.0 --json
```

On this skill's fixture it reports 12 parts on 3 sheets (one sub-sheet used twice), 14 symbol units (U1 has three units), 13 footprints, 8 nets, 2 copper layers, a closed 40 × 30 mm outline, R4 as DNP, TP1 out of the BOM, H1 board-only, and J1 / U1 without MPN or LCSC. Read it as a checklist:

| Item | Why it matters | Action |
|---|---|---|
| Files written by different majors | KiCad rewrites all files on the next save | Upgrade on a branch (section 7) |
| Missing sub-sheet file | KiCad opens an empty sheet | Restore the file from git or the sender |
| Unannotated references (`R?`) | BOM, CPL and diff cannot name the part | Annotate in KiCad, keep existing annotations |
| Parts without footprint | Not on the board, parity errors | Assign footprints, then Update PCB |
| Library nicknames in no table | Library updates fail, ERC `lib_symbol_issues` | Section 3 |
| Lock files | Project open in KiCad | Ask the user to save and close |
| Jobsets present | The project already defines outputs | Run them (`export --jobset`) or compare with `export` |
| Uncommitted KiCad files | The release would not match a commit | Commit before `export` |

## 2. Inspecting and editing without KiCad

The script reads the files with `board-review/scripts/kisexp.py`, a standard-library S-expression reader that understands KiCad 7 and KiCad 10 syntax (nets by name since board format 20251028, "Stop writing netcodes", KiCad source). That gives inventory, BOM, diff and checks on any machine. kicad-cli is only needed for ERC, DRC, parity, netlists and plotted outputs.

`set` edits the text itself. It locates each symbol, property and flag with a position-tracking parser and replaces only those bytes, so the rest of the file stays byte for byte, including line endings and the formatting style (KiCad 10 writes one token per line; older files and hand-written ones mix styles). A new field is a copy of the symbol's hidden Footprint field with the name and value replaced, inserted after the last field, so it gets KiCad's own layout and stays hidden. The new text is parsed before anything is written.

What `set` does and does not edit:

| Item | Edited | Notes |
|---|---|---|
| Value, Footprint, Datasheet, any field | yes | all units of a multi-unit symbol; the existing alias field (for example `LCSC Part #`) is reused for `--lcsc` |
| `dnp`, `in_bom`, `on_board` | yes | present since format 20220914 (DNP) |
| `in_pos_files`, `exclude_from_sim` | only when the file has them | KiCad 10 writes both (verified in KiCad 10.0.6) |
| Reference | no | annotation belongs to KiCad |
| Library symbol (`lib_id`) | no | use KiCad's symbol change dialog |
| Board fields and attributes | with `--sync-pcb` | values, fields, DNP, exclude from BOM / position files; board format 20230620 or newer |
| Footprint swap on the board | no | Update PCB from Schematic |
| Variant overrides (KiCad 10) | no | default values only; `set` warns when a symbol has variants |

After `set` with `--sync-pcb` on the fixture, KiCad 10.0.6 read both files and DRC with `--schematic-parity` reported 0 violations, 0 unconnected items and 0 parity issues (verified in KiCad 10.0.6). Without `--sync-pcb`, the same edits gave four parity warnings: value, footprint, DNP and the LCSC field (verified in KiCad 10.0.6).

## 3. Library tables and project-local libraries

KiCad looks up a `Library:Item` nickname in the project table first and then in the global table. The global tables live in the user configuration folder: `~/.config/kicad/10.0` on Linux, `/Users/<username>/Library/Preferences/kicad/10.0` on macOS, `%APPDATA%\kicad\10.0` on Windows; `KICAD_CONFIG_HOME` moves the base folder and KiCad adds a subfolder per minor version (KiCad 10 docs). KiCad 7 used the same folders with its own version subfolder (KiCad 7 docs).

Path variables in table URIs:

| Variable | Meaning |
|---|---|
| `${KIPRJMOD}` | the project folder; set by KiCad, cannot be overridden (KiCad 10 docs) |
| `${KICAD10_SYMBOL_DIR}`, `${KICAD10_FOOTPRINT_DIR}`, `${KICAD10_3DMODEL_DIR}` | KiCad 10's standard libraries (KiCad 10 docs) |
| `${KICAD7_SYMBOL_DIR}`, `${KICAD7_FOOTPRINT_DIR}`, `${KICAD7_3DMODEL_DIR}` | KiCad 7's names (KiCad 7 docs); a KiCad 7 project that hard-codes them in a table or 3D model path needs them defined or replaced |

A project opens without its libraries because the schematic embeds every symbol it uses (`lib_symbols`) and the board stores every footprint. The costs show later: ERC adds `lib_symbol_issues` warnings (22 on the fixture in a workspace without KiCad's standard libraries, verified in KiCad 10.0.6), DRC adds `lib_footprint_issues` / `lib_footprint_mismatch`, and "update from library" fails.

Cleanup procedure (common practice):

1. `info` lists nicknames found in no table and items missing from project libraries. Pass `--kicad-config-dir` when the user's global table is elsewhere; without a global table the script reports what it could not check rather than guessing.
2. Create `<name>.kicad_sym` and `<name>.pretty` in the project folder and add them to the project tables with `${KIPRJMOD}` URIs.
3. Copy every symbol and footprint the project uses from personal or downloaded libraries into the project libraries; keep KiCad's standard libraries as they are.
4. Point the Footprint fields at the new nickname with a CSV and `set --csv` (a Reference column and a Footprint column), then Update PCB from Schematic. Change symbol library links with KiCad's symbol change dialog.
5. Check new or copied footprints with `kicad-library/scripts/lib_check.py` before relying on them.
6. Commit the libraries and tables together with the design.

The fixture's own tables are an example:

```
(fp_lib_table
	(version 7)
	(lib (name "demo") (type "KiCad") (uri "${KIPRJMOD}/demo.pretty") (options "") (descr "Project footprints"))
)
```

## 4. Fields, BOM and JLCPCB conventions

### 4.1 Field names

Use `MPN`, `Manufacturer` and `LCSC` (common practice in this plugin; the defaults of `kicad_project.py`, `board-review` and `parts-sourcing`). Projects from other tools often use `LCSC Part #`, `JLCPCB Part #`, `Manufacturer Part Number` or `MFR Part`. The BOM reads these aliases automatically (`kisexp.LCSC_FIELDS`, `kisexp.MPN_FIELDS`); `--lcsc-field` and `[kicad_project] lcsc_field` choose the primary name. Do not rename fields in a released design just for style: it shows up as a change on every part in the next diff.

### 4.2 The flags

| Schematic symbol (KiCad 10) | Board footprint attribute | Effect |
|---|---|---|
| `(dnp yes)` | `dnp` | not fitted; in the BOM as DNP, left out of the CPL |
| `(in_bom no)` | `exclude_from_bom` | not in any BOM |
| `(on_board no)` | footprint absent | symbol only (no footprint) |
| `(in_pos_files no)` | `exclude_from_pos_files` | not in the position file |
| `(exclude_from_sim yes)` | (none in 10.0.6) | ignored by the simulator |
| none | `board_only` | footprint without a symbol (mounting holes, logos, fiducials) |

Flag names as written by KiCad 10.0.6 (verified in KiCad 10.0.6).

### 4.3 BOM output

`bom` groups by value + footprint + MPN + LCSC (`--group-by` changes the key), keeps DNP parts on their own lines (`--dnp separate`), lists BOM-excluded parts separately, and fails when references are unannotated or one reference carries two different values. The generic CSV has `Item, Qty, References, Value, Footprint, Manufacturer, MPN, LCSC, DNP`; references are compressed to ranges (`R1-R4`) unless `--no-ranges`.

The JLCPCB CSV follows JLCPCB's help: columns Comment, Designator, Footprint and the part number (JLCPCB's KiCad article uses both "LCSC Part #" and "JLCPCB Part #"; the script writes `LCSC Part #`). Designators are listed one by one, not as ranges, and DNP or excluded parts are left out so the designators match the CPL. In `export`, parts that are in the BOM but not in the CPL go to `<name>-not-assembled.csv`.

Every LCSC number must come from its lcsc.com product page (manufacturer part, package, value). `check --fab jlcpcb` fails on fitted parts without a number and warns on numbers that do not look like `C` followed by digits; it never invents or corrects a number. Stock and prices: `parts-sourcing/scripts/bom_check.py`.

## 5. Version control

### 5.1 What to commit and ignore

A `.gitignore` for a KiCad project (common practice, built from the KiCad 10 docs' list of files that need no version control):

```gitignore
# KiCad local state
*.kicad_prl
fp-info-cache
*-backups/
.history/
~*.lck
# kicad_project.py
boulder-backups/
production/
```

Running kicad-cli on a project without a `.kicad_prl` created one (verified in KiCad 10.0.6), which is one more reason to ignore it.

Keep release outputs out of the main history (`production/` above) and attach the zip and manifest to the git tag or a release page instead (common practice). The manifest's `inputs` checksums tie the outputs to the committed files.

### 5.2 Working with git

- One change per commit, the ECO number in the message (`pcb-design/references/layout-eco-playbook.md` section 2).
- Avoid editing the same sheet or the board on two branches: KiCad files are text, but a textual merge can produce a file KiCad rejects or a board whose copper no longer matches its nets (common practice). Merge by redoing one side's change in KiCad.
- Tag every board that goes to a fab (`v1.0`, `revB`), then `diff v1.0 --project hw/board` shows everything since the order.
- KiCad 10's project manager has its own git integration and local history (KiCad 10 docs); either works with the commands here because they read the files on disk.
- Line endings: `set` keeps whatever the file uses. Do not let git convert line endings in KiCad files (common practice).

## 6. Revision diffs and the ECO flow

### 6.1 `diff`

```bash
kicad_project.py diff old_rev/ new_rev/ --md changes.md            # two folders
kicad_project.py diff v1.0 --project hw/board                      # tag against the working tree
kicad_project.py diff git:v1.0 v1.1 --project hw/board             # two revisions
kicad_project.py diff v1.0 --project hw/board --connectivity netlist --kicad-cli kicad-cli
```

An argument that is an existing path is a folder or project file; anything else (or a `git:` prefix) is a git revision of `--project`, extracted with `git show` into a temporary folder that is deleted afterwards.

What the report contains (examples from the fixture's rev A → rev B; the re-annotation example is from the tests):

| Section | Example | How it is found |
|---|---|---|
| Re-annotated | R5 → R6 | same symbol instance (sheet path + uuid) or footprint path, new reference |
| Parts | C2 added, TP1 removed, R2 value 4.7k → 10k with LCSC and MPN, R4 DNP → fitted | schematic symbols merged by reference; every field compared |
| Renamed nets | `/led1/LED_A` → `/led1/LED_ANODE` | a net whose pin set is identical under a new name |
| Moved pins | R5.2: `/IN2` → `/IN1` | pin-to-net map after renames, from PCB pads (default) or kicad-cli netlists |
| Footprints | H1 moved 0.5 mm, C1 rotated 180°, D11 flipped to the bottom | position, angle, side and library ID per reference |
| Board | outline 40 × 30 → 45 × 30 mm, copper layers, thickness | Edge.Cuts outline, layer table |
| Track length | GND 84.96 → 87.96 mm, vias 6 → 7 | sum of segment and arc lengths per net |

Not compared: graphics, silkscreen, zones and fills, text, design rules. Use the PDF image diff in `pcb-design/references/layout-eco-playbook.md` section 5.6 for copper and silkscreen.

### 6.2 ECO flow with this skill

1. Write the ECO (`pcb-design/references/layout-eco-playbook.md` section 2).
2. Branch, or copy the project folder for the new revision.
3. Field changes: `set ... --dry-run`, review, `set ...`. Circuit changes: in KiCad.
4. Update PCB from Schematic; route; refill zones.
5. `check` (ERC, DRC, parity, files, outline).
6. `diff <last tag> --project ...` and compare the report with the ECO; anything unexpected is a mistake until explained.
7. `export`, review the outputs, commit, tag, archive.

## 7. KiCad 7 → 10 upgrade

What changes (verified in KiCad 10.0.6 by saving KiCad 7-format files with `kicad-cli sch upgrade --force` and `pcb upgrade --force`, and in the KiCad source format histories):

| Change | Where you see it |
|---|---|
| Older KiCad cannot open the saved files | KiCad 10 docs; KiCad 7.0.11's kicad-cli refused the fixture: "created with a more recent version" |
| Format versions | schematic 20260306, board 20260206, symbol library 20251024 |
| `generator "eeschema"` + `generator_version "10.0"` | file headers |
| One token per line, `(hide yes)` booleans | whole-file diff on the first save (schematic 20241004 "Use booleans for 'hide' in symbols") |
| `in_pos_files`, `exclude_from_sim`, `body_style` on symbols | every symbol |
| `~` no longer means empty text | Datasheet `"~"` becomes `""` (schematic 20250318) |
| Board layer numbers renumbered | `(2 "B.Cu" signal)`, `(1 "F.Mask" user)` in the layer table |
| Nets written by name, no net codes | `(net "GND")` on pads and tracks (board 20251028) |
| New setup keys (tenting, covering, plugging) | board `setup` section |
| Variants, jobsets, local history | new features; old projects use none of them |

Procedure:

1. Commit or archive the KiCad 7 state and tag it (`kicad7-final`).
2. On a branch, open the project in KiCad 10 and save every sheet and the board (or run `kicad-cli sch upgrade` on every sheet and `pcb upgrade` on the board, which save in the latest format, verified in KiCad 10.0.6). Upgrade project libraries with `kicad-cli sym upgrade` and `fp upgrade`.
3. Commit this as one "format upgrade to KiCad 10" commit with no design changes, so later diffs stay readable.
4. Run `info` (all files 10.0), then `check`. New ERC / DRC checks in KiCad 10 can report items KiCad 7 did not; review each before excluding anything.
5. Run `diff kicad7-final --project ...`: parts, nets and placement must show no changes; field changes limited to Datasheet `~` → empty are expected.
6. Fix library tables and path variables (section 3): KiCad 10 reads `KICAD10_*` variables.
7. Tell everyone who opens the project to use KiCad 10 from now on.

## 8. Release packaging

1. `check --fab jlcpcb` until every item passes or each warning is explained.
2. Commit; `git status` clean.
3. `export`: ERC / DRC gate, then `fab/`, `assembly/`, `docs/`, `reports/`, `<name>-fab.zip` and `manifest.json` (contents in `kicad-projects/references/kicad-cli-production.md` section 5).
4. Open the Gerbers in a viewer and the CPL in JLCPCB's placement preview; add rotation offsets and export again until every part sits right.
5. Tag the commit, attach the zip, BOM, CPL and manifest to the tag or the order record.
6. Write down what was not checked by Claude: preview, viewer, stock, fit.

## 9. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `set` says LOCKED | KiCad has the project open, or a stale lock after a crash | Save and close KiCad; delete a stale `~*.lck` only after checking no editor has the file |
| `set` says FILE_CHANGED | The file was saved by KiCad or another tool during the run | Rerun the command |
| `set` says SHARED_SYMBOL | The symbol is in a sheet used more than once | Give the same values for all instances, `--all-instances`, or make the sheets separate files in KiCad |
| `set` says OLD_FORMAT | KiCad 6 schematic, or a board older than format 20230620 with `--sync-pcb` | Save the project in KiCad 7 or newer on a copy, or use Update PCB |
| `set` says FLAG_UNSUPPORTED | `in_pos_files` / `exclude_from_sim` on a KiCad 7 file | Save in KiCad 10 first |
| BOM shows two lines for one part | Fields differ (often an empty MPN on one symbol) | Make the fields equal with `set`, or `--group-by value,footprint` |
| JLCPCB reports designators missing in the CPL | Parts in the BOM but excluded from the position file | Use `export`, which moves them to `not-assembled.csv` |
| Diff shows every pin of a net moved | The net was renamed and its pins changed too | Read it as a rename plus the listed pin moves |
| Diff shows a part removed and another added | Re-annotation without a common symbol ID (part deleted and re-added) | Keep existing annotations; never delete and re-add to change a footprint |
| `info` lists libraries in no table | Global table not found or personal libraries missing | `--kicad-config-dir`, then section 3 |
| ERC `lib_symbol_issues` warnings | Libraries not available where kicad-cli runs | Project-local libraries, or KiCad's libraries in the container |
| `export` stops with KICAD_CLI_TOO_OLD | Files saved by a newer KiCad than the kicad-cli | Use KiCad 10 kicad-cli (`--kicad-cli`, path map for containers) |

## Corrections to common advice

- "kicad-cli will not touch a file that is open in KiCad." Wrong: kicad-cli 10.0.6 ran ERC, DRC and `sch upgrade --force` beside foreign lock files (verified in KiCad 10.0.6). Check `~*.lck` before writing.
- "A clean parity check means schematic and board values match." Not in KiCad 10.0.6 with default severities: value, footprint, DNP and field differences were reported as parity warnings (verified in KiCad 10.0.6). Treat them as errors before a release.
- "Commit `fp-info-cache` and the `.kicad_prl` file so others see the same project." The KiCad 10 documentation says neither needs to be under version control.
- "Change a value in one copy of a repeated sheet." Fields of a symbol in a repeated sheet are stored once for all instances (KiCad source, schematic format 20221126); KiCad 10 variants are the tool for per-instance differences.
- "A project saved in KiCad 10 can be opened by colleagues on KiCad 7." KiCad documents that files written by one version cannot be opened by older versions.
- "KiCad's position file is the JLCPCB CPL after renaming the columns." JLCPCB asks for the component centroid; KiCad's position file gives the footprint anchor, which KLC F7.2 places on pin 1 for through-hole footprints. Use body centres for those.

## Sources

https://docs.kicad.org/10.0/en/kicad/kicad.html
https://docs.kicad.org/7.0/en/kicad/kicad.html
https://docs.kicad.org/10.0/en/cli/cli.html
https://docs.kicad.org/doxygen/lockfile_8h_source.html
https://docs.kicad.org/doxygen/wildcards__and__files__ext_8cpp_source.html
https://docs.kicad.org/doxygen/sch__file__versions_8h_source.html
https://docs.kicad.org/doxygen/pcb__io__kicad__sexpr_8h_source.html
https://dev-docs.kicad.org/en/file-formats/sexpr-schematic/index.html
https://klc.kicad.org/footprint/f6/f6.2
https://jlcpcb.com/help/article/how-to-generate-the-bom-and-centroid-file-from-kicad
https://jlcpcb.com/help/article/46-pick-place-file-for-pcb-assembly
