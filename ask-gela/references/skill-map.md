# Skill map

Every skill of the plugin: what brings a user to it, and what it brings to the work. One line per skill is orientation; the skill's own SKILL.md is the authority.

## Working method

| Skill | Reach for it when | It gives |
|---|---|---|
| `ask-gela` | it is unclear which skill or order fits, or a whole product is being organised | a path through the skills; phases, folder layout and decision log of a project |
| `setup-boulder-hardware-skills` | a project folder is used with the plugin for the first time, or a standing rule must be recorded | the missing project files (settings, index, decision log, lessons, tickets, a block of standing rules) without overwriting; `project_init.py` |
| `hardware-grilling` | the request is vague, or a plan should be challenged before work starts | an interview in rounds with recommended answers; a list of decisions, assumptions and open points; a questionnaire with question sets by recipient when a client, installer, assembler, supplier or lab holds the answers |
| `hardware-spec` | the decisions are made and must be written down | a requirements spec in which every requirement has a number and a way to verify it |
| `hardware-tickets` | the work is larger than one session, or the next step is unclear | tickets with blocking edges, kinds and waiting times; `tickets.py` (check, ready, next, plan, graph, page, export) |
| `hardware-build` | the whole job should run on one path: "plan and build everything" | interview, spec, tickets, a plan page with every step, then the build ticket by ticket with stops for decisions, orders and measurements |
| `hardware-handoff` | the work moves to another session, tool or person | a handoff note built on measured file facts; `project_state.py` |
| `hardware-retro` | a revision, an order, a bring-up or a field problem is over | each problem turned into a check, a rule or a recorded lesson |
| `embedded-mentor` | the user wants to learn, not only to receive | levels, exercises with measurable exit criteria, graded hints |

## Circuit and parts

| Skill | Reach for it when | It gives |
|---|---|---|
| `electronics-fundamentals` | how a circuit works or how to choose its parts | formulas, defaults, part tables, measuring and debugging on the bench |
| `engineering-calculators` | a number is needed: width, impedance, regulator, heat, losses, battery life, divider, filter | 11 calculators with sources and margins |
| `circuit-simulation` | a circuit should be proven before it is built | ngspice runs, corners, Monte Carlo, E-series sweeps |
| `microcontrollers` | choosing or wiring an MCU, module, dev board or FPGA | selection, minimum circuits, boot and programming pins; `esp32_pincheck.py` |
| `peripherals` | a display, sensor, radio, reader, storage or input part | selection, wiring, addresses, layout, libraries; 3 calculators |
| `interfaces-and-protocols` | wiring a bus or port and making it survive the cable | wiring tables, termination, protection; 4 calculators |
| `motion-control` | a stepper or servo axis | driver and current setting, homing, sizing; 2 calculators |
| `parts-sourcing` | stock, price, lifecycle, an alternate, the cost of a batch, a quote | distributor lookups with the user's keys, BOM check, `quote.py` |

## Board

| Skill | Reach for it when | It gives |
|---|---|---|
| `pcb-design` | a layout, stackup, protection, mains, EMC or compliance rule | sourced rules, limits and checklists; the playbook for changes to a finished board |
| `kicad-generator` | a new board, or a KiCad project made or changed from code | 19 templates, 23 circuit blocks, placement, autorouting, KiCad 10 checks, JLCPCB files |
| `kicad-library` | a footprint, symbol or 3D model KiCad does not ship | generators and a checker against datasheet numbers |
| `kicad-projects` | an existing KiCad project: inventory, BOM, diff, safe edits, export, release, panel | `kicad_project.py`, `panelize.py`, a live server for the open board |
| `board-review` | "is it ready to order", a review after changes | KiCad 10 ERC and DRC plus detectors, findings by severity with evidence |
| `enclosure-design` | a case, cutouts or a drill drawing | a printable case or the drawing for a bought box, from the board file |
| `bringup-and-test` | first power-up, a board that does not start, test points, a jig, a production test | a bring-up plan from the netlist, instrument control, a per-unit test with logs |

## Firmware and systems

| Skill | Reach for it when | It gives |
|---|---|---|
| `firmware-build` | firmware has to be written for a board, or reviewed before a release | the path from the board's pin map to a reviewed release; `fw_review.py` (pin map against the board, watchdog, brown-out, timer wrap, interrupt handlers, secrets, updates) |
| `embedded-firmware` | firmware for any MCU: structure, build, flash, debug, test, OTA, release | 20 references, serial and CAN tools, backtrace decoder, SBOM |
| `iot-systems` | a connected device, a fleet or its backend | protocol and radio choice, provisioning, security baseline, a tested ingestion backend |
| `embedded-linux` | a product that runs Linux on an application processor | MCU or Linux, SoM choice, boot chain, device tree, A/B updates |

## Pairs that are often confused

| Not this | But this | Because |
|---|---|---|
| `kicad-generator` for a hand-made project | `kicad-projects` | the generator owns only boards described by its four project files |
| `pcb-design` to judge a finished board | `board-review` | rules explain; the review measures the files and reports findings |
| `electronics-fundamentals` for a value | `engineering-calculators` | the calculator shows the margin and its source |
| `embedded-firmware` for a Linux board | `embedded-linux` | different boot chain, drivers and update method |
