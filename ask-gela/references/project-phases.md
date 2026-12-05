# Project phases, folder layout and decision log

A hardware project fails at the seams: a pin map that differs between schematic and firmware, a part that is out of stock at order time, a spacing promised in a document but not on the board. Run the project in phases with written outputs, and check every phase against the files of the phase before.

## Phases

| # | Phase | Output | Use |
|---|---|---|---|
| 1 | Requirements | one-page spec: function, I/O list with levels, supply, environment, enclosure, quantity, budget, certification | `hardware-grilling` (interview with recommended answers, and the questionnaire for answers the client holds), `hardware-spec` (the spec, every requirement with a number and a way to verify it); `/engineering:system-design` |
| 2 | Architecture | block diagram, power tree with currents, MCU and connectivity choice, interface list, decision log entries | `microcontrollers` (MCU, module or dev board), `peripherals` (sensors, displays, radios, RFID, input devices), `interfaces-and-protocols` (buses, ports, cables), `motion-control` (steppers, servos), `electronics-fundamentals` (power tree, interfaces), `pcb-design`; `/engineering:architecture` (decision records) |
| 3 | Parts | part table with LCSC numbers verified on their pages, alternates, cost per board at the target quantities | `engineering-calculators` (sizing with sourced formulas), `electronics-fundamentals` (derating), `parts-sourcing` (stock, price breaks, lifecycle, BOM cost via distributor APIs), `kicad-library` (footprints and symbols missing from KiCad), `pcb-design/references/part-selection.md`, `jlcpcb-dfm-assembly.md` |
| 4 | Schematic | `netlist.py`, `parts.json`, GPIO map shared with firmware | `kicad-generator` (its new-board workflow starts from the template for the MCU), `microcontrollers` (minimum circuit), `electronics-fundamentals` |
| 5 | Layout | `config.py`, `placement.py`; placed, copper drawn, routed or autorouted copy | `kicad-generator`, `pcb-design/references/stackups-and-routing.md` |
| 6 | Review | findings list, all blockers fixed, review record in the decision log | `board-review`, `pcb-design/references/design-review-checklist.md`, `parts-sourcing/scripts/bom_check.py` (stock and lifecycle of the BOM); `/engineering:code-review` for firmware |
| 7 | Production files | KiCad 10 project, Gerbers, BOM, CPL, parts not assembled, assembly guide, schematic + PCB PDF | `kicad-generator/references/production-files.md` (generated boards), `kicad-projects` (`kicad_project.py export` for any KiCad project); `/engineering:deploy-checklist` before ordering |
| 8 | Firmware | firmware with config.h matching the board, host tests, README with board settings | `embedded-firmware` (toolchain per MCU, production rules); `/engineering:testing-strategy` |
| 9 | Bring-up | power-up procedure, measurements per rail, test log, fixes back into the design | `electronics-fundamentals/references/measurement-and-debug.md`, `embedded-firmware/references/flashing-and-debugging.md`; `/engineering:debug`; the guide's power-up checks |
| 10 | Release and field | versioned files, changelog, field-issue handling | `/engineering:documentation`, `/engineering:incident-response`, `/engineering:tech-debt` |

Skip phases only on purpose and say so (a quick breakout board needs no architecture document; it still needs a part check and a review).

## Folder layout for the user's project

```
<Project>/
  README.md                  index: what is where, current revisions, open items
  hardware/
    <BOARD>/                 KiCad 10 project (generated, then reviewed / routed by hand)
    production/              BOM, CPL, parts not assembled, guide PDF, schematic + PCB PDF
    autorouted/              autorouted copy + Gerber zip (when made)
    generator/               copy of the generator + the project files (config.py, netlist.py, parts.json, placement.py)
  firmware/<NAME>/           firmware with README, tests/, tools/
  docs/                      reference pages, datasheets, images, decision log
  archive/                   earlier revisions, never overwritten
```

`setup-boulder-hardware-skills` creates what is missing of this layout (settings, index, decision log, lessons, tickets folder) and a block of the owner's standing rules in the project's `CLAUDE.md`; it never overwrites a file. At the start of a session on an existing project, read that block and `boulder.toml` first.

Keep one source of truth per fact: circuit in `netlist.py`, parts in `parts.json`, pins in `netlist.py` and `config.h` (kept identical), decisions in the decision log.

## Planning the work

A project larger than one session is cut into tickets with `hardware-tickets`: one checkable outcome each, the tickets that block it, and who must act (Claude, a person, a decision). Orders, deliveries and client replies are tickets with a waiting time, started as early as their blockers allow; `tickets.py plan` shows the chain of waiting that sets the delivery date. When work moves to another session, tool or person, `hardware-handoff` writes the note from measured file facts. After every revision, order or bring-up, `hardware-retro` turns what went wrong into checks. `hardware-build` runs the whole path in order: interview, spec, tickets, plan page, build.

## Decision log

Append an entry for every decision that changes the board or firmware: date, who decided, the options with their cost and risk, the choice, and what it changed. Write the facts that later work needs (part numbers, prices with dates, check results with numbers). When the session is attached to a claude.ai project, keep the log there as a project document so later sessions find it.

## Rules across phases

- Ask before choosing for the user when a decision changes cost, safety, size or the parts they must buy; present two or three options with the trade-off, recommend one.
- Check prices and stock on the live pages and date them; never quote a remembered price.
- Re-check the pin map between `netlist.py` and the firmware `config.h` whenever either changes.
- Every number in a document comes from the design data or a measurement, recomputed after changes.
- Deliver into the user's folder only after comparing checksums with the last delivery (the user may have edited files) and looking for KiCad lock files.
- After a delivery, list the changed files and the checks that only a human can do (1:1 footprint print, JLCPCB placement preview, first power-up with a current-limited supply).
- Keep revisions: bump the board revision (`REV`) and firmware version for every change that leaves the workspace; archive the previous files.

## Starting points

- A vague request, or a plan to challenge before work starts: `hardware-grilling`.
- New board: the `kicad-generator` skill's "Starting a new board" workflow (asks the questions, copies the template for the chosen MCU or job, builds the first checked version).
- Existing KiCad project: `kicad-projects` (inventory, BOM, revision diff, safe field edits, production export); to review it, the `board-review` skill.
- Choosing the MCU, sensors, displays or radios: `microcontrollers` and `peripherals`; buses, connectors and cables: `interfaces-and-protocols`; steppers and servos: `motion-control`; sizing circuits: `engineering-calculators` (trace / via / impedance, regulators, heat, MOSFETs, battery life, dividers, filters, crystals, timing) and `electronics-fundamentals`; parts missing from the KiCad library: `kicad-library`; stock, prices and obsolete parts: `parts-sourcing`.
- Firmware for the board: `firmware-build` for the path, `embedded-firmware` for the rules and tools.
- Connected products: `iot-systems` (protocols, radios, provisioning, fleet OTA, backend); Linux-class devices and gateways: `embedded-linux`.
- Checking an analog or power circuit before building it: `circuit-simulation` (ngspice, tolerance corners).
- EMC and CE / FCC marking: `pcb-design/references/emc-design-and-precompliance.md` and `pcb-design/references/compliance-ce-fcc.md`; changes after a board exists: `pcb-design/references/layout-eco-playbook.md`.
- Someone learning embedded systems or PCB design: `embedded-mentor` (levels, exercises with measurable exit criteria, reviews).
- Worked examples: the 19 templates of `kicad-generator` (each builds and is checked as its README says) and the ticket set in `hardware-tickets/examples/din-io-24v-tickets/`.
