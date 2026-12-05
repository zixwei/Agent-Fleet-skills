---
name: hardware-tickets
description: This skill should be used when the user asks to "split this into tickets", "break the work into tasks", "what can be done next", "which ticket is ready" or "work the next ticket" on a hardware, firmware or IoT project. It cuts the work into tickets that each end in a check, with blocking edges, waiting times and who must act, kept as files with a script that shows what is ready.
---

# Tickets: small pieces of work that end in a check

A ticket is one outcome that can be checked, small enough for one sitting, with the tickets that must be done before it. Tickets live as files in the project's `tickets/` folder; `scripts/tickets.py` reads them and answers "what can be done now".

## Cutting the work

`references/slicing.md` has the reasons, the ticket file format and worked sets for a new board, a firmware feature, a change to a finished board and a project full of unknowns. The rules:

1. **Thin board first.** Ticket 01 takes the smallest possible thing through the whole path: the template builds, the checks run, the firmware answers on a dev kit. Every later ticket adds one function to a path known to work.
2. **Slice by function, through every layer.** "RS-485 port, end to end" covers circuit, parts, placement, firmware and test. "Draw the schematic" is a layer, and nothing about it can be checked alone.
3. **Every ticket ends in a check with a limit**: ERC 0 and DRC 0, a calculator margin, a simulation result, a passing host test, a measured value inside limits.
4. **Kind says who must act**: `agent` (Claude alone), `person` (hands, eyes or money: an order, a solder joint, a measurement), `decision` (someone chooses: the user or their client).
5. **Waiting time is a ticket.** Orders, deliveries, lab slots and replies get a `Wait:` time and start as early as their blockers allow, because nothing shortens them.
6. **Gates before money and copper.** "Review before ordering" then "Order" are tickets; everything that changes copper on a revision blocks that revision's review.
7. **Wide changes first.** A change that touches everything (another MCU, a renamed net in the netlist and the firmware) is one ticket ahead of the functions that depend on it.
8. **Fog stays out of the tickets.** Work that cannot be stated as a ticket yet goes under "Not yet specified" in the folder's index with the ticket whose result will make it clear; work ruled out goes under "Out of scope".

## Making the tickets

1. Interview first. Tickets are cut from confirmed decisions, never from a first description: unless an agreed spec (`hardware-spec`) or a confirmed interview summary exists for this scope, run `hardware-grilling` now and come back with its summary. The interview has to reach what the tickets need: each function with its numbers, who decides, who orders and measures, what waits on a delivery or a reply, and how each piece is checked. Then gather the spec, the summary and the project files.
2. Draft the list as a table: title, kind, blocked by, wait, the check.
3. Ask the user three things and repeat until they approve: is the size right (merge or split), does each ticket wait only for what really gates it, and who does each `person` and `decision` ticket.
4. Write the approved list to a JSON file and run `scripts/tickets.py import <file>`: it numbers the tickets blockers first and refuses a cycle. Fill in the goal, "Not yet specified" and "Out of scope" in the index it creates.
5. Run `scripts/tickets.py check` until it reports 0 errors, then show the user the plan: `scripts/tickets.py page` writes one HTML page with the progress, what can start now, the waiting chain and every step in order. Publish it where the harness can publish a page (with `--fragment` when the host adds its own frame), otherwise open `plan.html` from the tickets folder; write it again after every ticket.

## Working a ticket

1. `scripts/tickets.py next` picks the ticket (or take the number the user names). Say its number and title.
2. `set NN doing`. Load the skill named in the ticket and read what its notes point to.
3. Do the work and run every check. A check that fails keeps the ticket open: fix it, or record the finding and make a new ticket.
4. `tick NN <box>` for each check that passed, then `set NN done --note "<the numbers and the files>"`. The result line is what the next session reads, so it carries values, not "done".
5. Show what became ready. One ticket at a time.

By kind:

- `agent`: do it.
- `person`: prepare everything the person needs (procedure, limits, parts list, files to upload), set the ticket to `waiting` when they start, and record what they report. An order, a payment or a measurement is never marked done on their behalf.
- `decision`: lay out the options with cost and risk and a recommendation; record the answer and who gave it. When the answer is in someone else's hands, the questionnaire of `hardware-grilling` carries the questions and the ticket's `Wait:` counts the days.

## The script

```
tickets.py import plan.json      tickets.py list            tickets.py set 03 doing
tickets.py new --title ...       tickets.py ready           tickets.py tick 03 1 2
tickets.py check                 tickets.py next            tickets.py set 03 done --note "..."
tickets.py plan                  tickets.py graph           tickets.py export --csv tickets.csv
tickets.py page [--out plan.html] [--fragment] [--title "..."]
```

- `ready` and `next` put the ticket with the most waiting time behind it first: the parts order and the board order start before the work that fits in an afternoon.
- `plan` prints the longest chain of waiting time; that chain, not the work, sets the delivery date.
- `set NN done` refuses a ticket with open check boxes or unfinished blockers. `--force` overrides it and writes the reason into the ticket.
- `graph` writes a Mermaid diagram of the blocking edges; `export --csv` gives a table for a spreadsheet or for import into an issue tracker. A team that already works in a tracker keeps the same fields there and uses its own blocking links.
- The folder comes from `--dir`, then `[tickets] dir` in `boulder.toml`, then `BOULDER_TICKETS_DIR`, then `tickets`.
- The script runs where the files are. The tickets are plain Markdown, so where it cannot reach the folder the same rules are applied by hand: edit the `Status:` line, tick the boxes, add the dated result line.

To run the whole path in one go (interview, spec, tickets, plan page, then the build ticket by ticket) use `hardware-build`.

`examples/din-io-24v-tickets/` is a set in the middle of a project: three tickets done, one waiting for a delivery, two ready.

## Next step

When this is done, say what comes next: show the plan page, then work the tickets one by one; `hardware-build` runs that loop.
