---
name: hardware-build
description: This skill should be used when the user asks to "plan and build everything", "run the whole project", "take this from idea to finished work", "make the plan, split it into tickets and start building" or "do it all step by step" for a board, device, firmware or IoT system. It runs one fixed path, interview first, then the spec, the tickets, a plan page that shows every step, and the build ticket by ticket, and stops wherever a person must decide, pay or measure.
---

# Build: from a request to finished work, on one path

The order is fixed and no step is skipped: **interview, spec, tickets, plan page, build**. Each step ends in something the user confirms, and the next step starts from that confirmed thing, not from the conversation.

## 1. Interview first, always

Load `hardware-grilling` and run it to its confirmed summary before anything else. No spec, no ticket and no project file is written until the user has confirmed that summary.

- The interview must reach the detail the tickets need: every function with its numbers, every interface, who decides what, who orders and who measures, what waits on a delivery or a reply, and how each piece will be checked.
- A summary or an agreed spec that already exists for exactly this scope replaces the interview only after the user has been shown it and asked what has changed since.
- An answer held by someone else becomes an open point; the questionnaire of `hardware-grilling` goes to that person. Work that depends on it becomes a ticket that waits; work that survives either answer goes ahead.
- In a folder without the project files, run `setup-boulder-hardware-skills` once before the interview.

## 2. Spec

`hardware-spec` writes the confirmed decisions as requirements with a number, a unit and the way each is verified. The user agrees to it; open points stay listed with their owners.

## 3. Tickets

`hardware-tickets` cuts the spec into tickets that each end in a check. Show the list, ask the three questions of that skill (size, edges, who does each person and decision ticket) and repeat until the user approves. `tickets.py check` reports 0 errors.

## 4. The plan page

Run `hardware-tickets/scripts/tickets.py page`. It writes one self-contained HTML page: progress, what can start now, the waiting time nothing shortens, and every step in order with who acts and what it waits for.

- Where the harness can publish a page the user keeps and reopens, publish it there (with `--fragment` when the host adds its own page frame) and publish again after every ticket, so the same link always shows the current state.
- Elsewhere the file is `plan.html` in the tickets folder.

Show the page and ask for the go-ahead to build. This is the last question before work starts.

## 5. Build

Repeat until nothing is left that Claude can do alone:

1. `tickets.py next --kind agent` gives the ticket. Say its number and title, set it to `doing`.
2. Load the skill named in the ticket and do the work.
3. Run every check of the ticket. Tick the ones that pass, and close the ticket with the numbers and files in its result line. A check that fails keeps the ticket open: fix it, or record the finding and make a ticket for it.
4. Write the plan page again.

Stop and report when one of these is reached; each is a place where a person acts, never Claude:

| Stop | What to hand over |
|---|---|
| a `decision` ticket is ready | the options with cost and risk and a recommendation |
| a `person` ticket is ready (an order, a solder job, a measurement) | everything they need: the files to upload, the parts list, the procedure with limits |
| money leaves or something cannot be undone | the review result and the exact order; the user places it |
| a check fails and the cause is not in the files | what was measured, what was expected, the next test |
| no ticket is ready | who or what the open tickets wait for, and for how long |

Every report has the same four parts: what was finished with its numbers, what waits on whom, the plan page, and the next step.

## Rules of the path

- One ticket at a time, in the order `tickets.py` gives: the longest waiting chain first.
- The review before ordering is a ticket like any other and is never skipped (`board-review`).
- A new wish in the middle of the build goes back through the path in small: a short interview on that wish, the spec line, its tickets, the page.
- When the session ends with work open, `hardware-handoff` writes the note; when a revision is finished, `hardware-retro` closes it.

## Next step

When this is done, say what comes next: `hardware-handoff` when the session ends with work open, `hardware-retro` when the revision is finished.
