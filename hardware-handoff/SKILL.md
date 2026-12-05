---
name: hardware-handoff
description: This skill should be used when the user asks to "write a handoff", "continue in a new chat", "summarise where the project stands" or "notes for a colleague", or when a long hardware session ends unfinished. It writes a handoff note from measured file facts (boards, check results, tickets) with the standing rules, what is on order or on the bench, and the next steps.
---

# Handoff: a note the next session can trust

A fresh session knows nothing, and a summary written from memory is where wrong revisions and stale check results come from. So the note carries three things in three ways: the state of the files is **measured**, decisions are **pointed to**, and the user's rules are **quoted**.

## Steps

1. **Name the reader.** Ask what the next session is for, unless it has been said: the same work continued, a different task on the same project, a colleague, another tool. Write for that reader.

2. **Measure the files.** Run `scripts/project_state.py <project folder> --md <file>` and paste its block unchanged. It lists every KiCad board with revision and lock files, every check report with its error counts and whether it is older than its board, the tickets and what is ready, firmware versions, and the files changed lately with MD5 sums of the deliverables. Archived copies (anything under a folder named like `archive` or `backup`) are counted instead of listed, and a plugin folder inside the project is skipped; `--all` and `--exclude` change that. The script runs where the files are: for a folder on the user's computer, copy it to a scratch place outside the project and run it there, or collect the same facts with shell commands (file times, `md5sum`, the title block of each board, lock files).
   Done when the block is in the note and every warning in it (a lock file, a stale report) is mentioned in the text.

3. **Write the note**, about one page plus the measured block:

   | Section | Content |
   |---|---|
   | Goal | what is being built, for whom, and why, in three lines |
   | Where it stands | done, in progress, not started: one line each, pointing at tickets or files |
   | State of the files | the measured block |
   | Off the screen | what is ordered (number, promised date), what is on the bench (which boards, which rework, what was measured), what was sent to the client and not yet answered |
   | Standing rules | the user's instructions that outlive the session, in their words, with the date; the block that `setup-boulder-hardware-skills` keeps in the project's `CLAUDE.md` is their home, so add new ones there and point to it |
   | Decisions | pointers to the decision log and the spec sections; no copies |
   | Traps | what went wrong and must not be repeated: a tool version, a host that is blocked, a file that must not be overwritten |
   | Next steps | in order, each with the skill to load; the first one concrete enough to start without a question |
   | Open questions | what only the user can answer |

   "Off the screen" cannot be measured. Ask the user for whatever is not in the conversation; an empty row says "nothing ordered, nothing on the bench", not nothing.

4. **Leave out** keys, passwords and tokens, personal data the work does not need, and anything a file already says.

5. **Check the note against the folder.** Every path in it exists, every number has its source, and the first next step can be done with the note and the folder alone.

6. **Save it** as `docs/handoff/YYYY-MM-DD-<topic>.md` in the project folder; with a claude.ai project attached, also as a project document so the next session finds it. Give the user the opening line for the next session, for example: "Read docs/handoff/2026-11-11-rev-b.md and continue with step 1."

## When to hand off

- Stay in the session while the next step needs the reasoning of this one and earlier details are still being recalled correctly.
- Hand off when the tool, the computer or the person changes, at the end of a working day with orders or builds in flight, and when a long session starts to lose early details.
- Tickets make handoffs small: the result of a finished ticket already hands that piece over (`hardware-tickets`).

## Next step

When this is done, say what comes next: the next session opens with the note and continues at its first step.
