---
name: ask-gela
description: This skill should be used when the user asks which skill or order of steps fits a hardware task, or how to organise a whole product from requirements to production, for example "ask Gela", "which skill fits", "where to start", "what comes next" or "plan the hardware for a client". It names the path through the plugin's skills and the first step.
---

# Ask Gela: which skill, in which order

A user needs to remember three requests; everything else is reached from them:

- "set up boulder hardware skills" prepares a project folder (`setup-boulder-hardware-skills`);
- "ask Gela" names the path for a situation (this skill);
- "plan and build everything" runs the whole path with the interview first (`hardware-build`).

Answer with three things: the path (two to five steps), the step to run now, and what can be skipped with the reason. Ask one question first only when the situation fits two paths. Before telling the user in detail what a skill will do, read that skill's SKILL.md; the lines here are for orientation.

The skill carries the name of the plugin's author; the answers come from the skills below. A request to reach a person called Gela (send a message, ask a colleague) is not a question for this skill.

## The main path: from an idea to a working board

Before the first step in a project folder, `setup-boulder-hardware-skills` creates the files the other skills expect (settings, index, decision log, tickets folder, the owner's standing rules) without overwriting anything.

1. **`hardware-grilling`** interviews the user until every decision that changes cost, safety, size, parts or schedule has been made.
2. **A question that talk cannot settle** is tried out: `circuit-simulation` for analog and power behaviour, `engineering-calculators` for a number, a dev kit on the bench with `microcontrollers` and `peripherals`. The answer goes back into the interview.
3. **More than one session of work?**
   - Yes: `hardware-spec` writes the requirements, `hardware-tickets` cuts them into tickets, and the work goes ticket by ticket.
   - No: build now.
4. **Build.** `kicad-generator` makes the board from a template and circuit blocks, with `microcontrollers`, `peripherals`, `interfaces-and-protocols`, `motion-control`, `electronics-fundamentals` and `pcb-design` for the circuit and layout decisions; `firmware-build` for the firmware (it follows the knowledge in `embedded-firmware`); `iot-systems` or `embedded-linux` for a connected or Linux-class device.
5. **Before any order:** `board-review` on the board, `parts-sourcing` for stock, alternates and the cost of the batch.
6. **The order** is placed by a person. Then `bringup-and-test` for the first power-up and the production test.
7. **`hardware-retro`** after every revision turns what went wrong into checks.

`hardware-build` runs steps 1 to 4 and the tickets in one go: interview first, then the spec, the tickets, a plan page that shows every step, and the build ticket by ticket, stopping wherever a person must decide, pay or measure.

`references/project-phases.md` has the ten phases of a whole product with the output of each, the folder layout of a project, the decision log and the rules that hold across phases. Read it when the user organises a product or a client project end to end.

## Other ways in

| The situation | Start with | Then |
|---|---|---|
| A KiCad project exists already (hand-made or from someone else) | `kicad-projects` | `board-review` |
| "Is this board ready to order?" | `board-review` | `parts-sourcing` |
| The board is on the bench and does not work | `bringup-and-test` | `electronics-fundamentals` (measuring), `embedded-firmware` (flashing, debugging), then `hardware-retro` |
| A change to a finished board | `pcb-design` (its ECO playbook) | `kicad-projects` for the diff and the release |
| A client wants a price | `parts-sourcing` | `hardware-spec` when the scope is unclear |
| The answers are in the client's head | `hardware-grilling` (it writes the questionnaire) | the interview again with the answers |
| A large effort full of unknowns | `hardware-grilling`, one broad round | `hardware-tickets` with decision tickets and a "not yet specified" list |
| Firmware for a board that exists, or "is the firmware ready to release?" | `firmware-build` | `bringup-and-test` |
| A part has no footprint or symbol | `kicad-library` | `kicad-generator` |
| A case for the board | `enclosure-design` | |
| A long session, a new chat, a colleague takes over | `hardware-handoff` | |
| A rule that every later session must keep | `setup-boulder-hardware-skills` (it adds the rule to the project's standing rules) | |
| Something went wrong and must not happen again | `hardware-retro` | |
| Learning, not delivering | `embedded-mentor` | |

`references/skill-map.md` lists every skill with what it answers and the scripts it brings, for a single question that needs one skill.

## Sessions

- Keep the interview, the spec and the tickets in one session: the tickets need the reasoning behind them.
- A large ticket gets a session of its own. The ticket file carries the context in, and its result line carries the outcome out.
- A change of tool, computer, person or working day gets a `hardware-handoff` note.
- A long job that needs no decisions (rebuilding every template, a review over many boards) can run unattended; it comes back as files and numbers to read.

## What a path never skips

Whatever is skipped on a small job, three steps stay: a part and stock check before ordering, a `board-review`, and the human checks before money leaves (1:1 footprint print, the fab's placement preview, a current-limited first power-up).
