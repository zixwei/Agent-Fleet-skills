# Cutting hardware work into tickets

## Why hardware is cut differently from software

Software can ship one thin slice and then the next. A board cannot: every function that needs copper must be finished before the order, and the order then takes calendar weeks. So a hardware ticket set has two properties a software one does not:

- **Slices are proven before the board exists.** The circuit part of a slice is proven by the build checks, a calculation or a simulation; the firmware part on a dev kit or in host tests. The whole slice is proven a second time at bring-up.
- **Waiting time sets the date.** Lead times of parts, boards, test-lab slots and client replies are the long poles. The plan is good when every wait starts as early as its blockers allow and work fills the waiting.

## The ticket file

```markdown
# 06: RS-485 Modbus port, end to end

Kind: agent
Status: todo
Blocked by: 01
Skill: interfaces-and-protocols
Rev: A
Wait: 0

## Outcome

The module answers Modbus RTU requests at 115200 baud on a 100 m bus with 32 nodes.

## Check

- [ ] `rs485_bus.py`: margin ok for 32 nodes, 100 m, 115200 baud
- [ ] firmware host tests for the frame parser pass
- [ ] build: ERC 0, DRC 0, parity 0

## Notes

Spec section 4, requirement R3.

## Result
```

| Field | Values | Meaning |
|---|---|---|
| Kind | `agent`, `person`, `decision` | who must act |
| Status | `todo`, `doing`, `waiting`, `done`, `dropped` | `waiting` = started, now waiting on the world |
| Blocked by | ticket numbers or `none` | the tickets that must be done first |
| Skill | a skill name | what to load for the work (optional) |
| Rev | board revision | groups everything that must be in one order (optional) |
| Wait | `12 days`, `2 weeks` | calendar time after the start (optional) |
| Started, Done | dates | written by `tickets.py set` |

- **Outcome** says what works afterwards, seen by the user of the board. It is not a list of steps.
- **Check** lines carry a limit. "Looks fine" is not a check; "ripple below 30 mV at 1 A" is.
- **Notes** point to the spec section, the decision and the datasheet page. Text that lives elsewhere is pointed to, not copied; file paths that change with every build stay out.
- **Result** is written when the ticket closes: the measured numbers, the files produced, the date.

## Size

A ticket is the right size when one sitting finishes it and its checks fit in a handful of lines. Signs it is too big: more than eight check lines, an outcome with "and" in it, two skills needed. Signs it is too small: its check cannot fail on its own (a capacitor value changed in a file), or it only makes sense together with its neighbour.

## Blocking edges

An edge means "cannot start before". Draw only the edges that are real:

- a function waits for the thin board, not for the other functions;
- a ticket that moves connectors blocks the enclosure fit;
- everything that changes copper on revision A blocks "Review before ordering (rev A)";
- the order waits for the review; the bring-up waits for the boards and for any part ordered separately;
- a `decision` blocks only the tickets that cannot be started without its answer. Work that survives either answer does not wait.

Too many edges turn the set into one long chain and hide the work that could run during a wait. `tickets.py plan` shows the chain; if work tickets sit on it between two waits, look for an edge that is not real.

## Sets that work

### New board from a template

1. Thin board: the template builds, the firmware answers on a dev kit.
2. Stock and lead time of every BOM line (`parts-sourcing`); order long-lead parts at once (`person`, with `Wait:`).
3. One ticket per function, end to end (each input type, each output type, each bus, the power input, the radio).
4. Mechanical fit (`enclosure-design`), blocked by the tickets that can move connectors.
5. Review before ordering (`board-review`).
6. Order boards (`person`, with `Wait:`).
7. First power-up, then one ticket per function to prove it on the bench (`bringup-and-test`).
8. Lessons (`hardware-retro`); copper changes become tickets for the next revision.

### Firmware feature on an existing board

1. Host test that fails for the missing behaviour.
2. The feature, until the host test passes.
3. On the board: the behaviour measured (`person` when it needs the bench).
4. Release: version, changelog, SBOM (`embedded-firmware`).

### Change to a finished board (ECO)

1. The fault reproduced and measured (`person`).
2. The cause confirmed by calculation, simulation or a reworked board.
3. The change in the design files, with the diff against the released revision (`kicad-projects`).
4. Review of the changed area, then the order gate for the new revision.

### Project full of unknowns

When the way to the goal cannot be seen yet, most early tickets are `decision` tickets whose result is an answer, not a file:

- a question for the client (with the questionnaire of `hardware-grilling` and a `Wait:`),
- a fact to find in primary sources (an `agent` ticket whose result is a cited note in `docs/research/`),
- a trial that settles a design question (a simulation, a dev-kit test, a breadboard: `agent` or `person`).

Write only the tickets that can be stated sharply today. Everything else is a line under "Not yet specified" in the index, each with the ticket whose answer will turn it into tickets. Reread that list every time a decision ticket closes. The set is finished planning when "Not yet specified" is empty; from then on it is a normal build set.

## The JSON for `tickets.py import`

```json
[
  {"id": "thin", "title": "Thin board: the template builds and the firmware answers",
   "skill": "kicad-generator", "rev": "A",
   "outcome": "The unchanged template goes through the whole path once.",
   "check": ["build: ERC 0, DRC 0, parity 0", "dev kit answers on the bench adapter"]},
  {"id": "loads", "title": "Client confirms the load list", "kind": "decision", "wait": "5 days",
   "outcome": "Every output has a voltage, a current and a load type.",
   "check": ["I/O table returned with every row filled in"]},
  {"id": "outs", "title": "Four outputs sized for the confirmed loads", "blocked_by": ["thin", "loads"],
   "skill": "engineering-calculators", "rev": "A",
   "outcome": "Each output switches its load with margin.",
   "check": ["junction below 100 °C at 0.5 A", "build: ERC 0, DRC 0, parity 0"]}
]
```

`blocked_by` takes the `id` of another item, its title, or its position in the list. Tickets are numbered blockers first.
