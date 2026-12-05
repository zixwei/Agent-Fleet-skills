---
name: hardware-grilling
description: This skill should be used when the user wants to be questioned before work starts or wants a plan challenged ("grill me", "ask me questions first", "what do you need to know", "challenge my design"), when a request for a board, device or firmware is too vague to build from, or when someone else holds the answers ("write questions for the client"). It interviews in rounds with a recommended answer to every question and ends with a confirmed list of decisions.
---

# Grilling: the interview before the work

A board built on a guess costs a respin: weeks and money. Interview the user until every decision that changes cost, safety, size, parts or schedule has been made by them on purpose, write the decisions down, and stop there. Building is a later step.

Ask in the language the user writes in. When nobody is there to answer (a scheduled or unattended run), do not interview: write the assumptions down as "assumed until answered" and continue with the work that survives either answer.

## Facts and decisions

- A **fact** is something a file, a datasheet, a distributor page, a calculator or a measurement can answer. Find it: read the project folder and the KiCad files, fetch the maker's document, run the calculator. Ask the user for a fact only when it exists nowhere but in their head or on their bench (a nameplate, a cable length, a photo).
- A **decision** is a choice only the user or their client can make: what the device must do, what it may cost, which risk is acceptable. Put every decision to them.
- "I don't know" to a fact starts a lookup. "I don't know" to a decision that belongs to someone else (the client, the installer, the assembler) becomes an **open point** with that person's name, and a questionnaire goes to them (see below). A gap is never closed with a guess presented as decided: a default may stand in, labelled "assumed until answered".

## Rounds

Decisions hang off each other: the supply decides the regulator, the regulator decides the heat, the heat decides the enclosure. Hold the whole tree and ask it in rounds.

1. Start from what is known. Read the conversation, the project files and the project documents; state the known points in three to six lines so the user can correct them. Ask none of it again.
2. First round: the **deal breakers**, the answers that can end or reshape the project. What it must do and for whom, hazardous voltages, quantity, budget per unit, deadline, where it will be sold.
3. Every later round: only the **ready questions**, those whose prerequisites are answered. A question that depends on one still open waits.
4. At most five questions per round, the most expensive to get wrong first. One idea per question, with the unit and a sensible range.
5. Every question carries a recommendation and its reason in one line, worded so that "yes" accepts it. Where real options exist, offer two or three, each with its price in money, board area, risk or weeks.
6. Look up the facts a round rests on before asking it, so every recommendation stands on a number; where the harness can work in the background, start the next round's lookups while the user answers.

A round looks like this:

```
Round 2 of about 4: power

1. Supply: the machine's 24 V DC rail. Recommended: yes, accept 18 to 32 V with reverse-polarity and
   surge protection (about 6 parts, 1 cm²).
2. Peak current of everything the board feeds, valves included: 1.2 A from the load list.
   Recommended: size the input for 2 A. Yes?
3. On power loss: (a) outputs simply drop [recommended, no extra parts], (b) save the counters first
   (hold-up capacitor, about 2 cm²), (c) keep running for minutes (battery, charger, a different project).

Reply "ok" to accept every recommendation, or answer by number ("1 ok, 2 3 A, 3 b").
```

Where the harness has a multiple-choice question tool and the round fits it, use the tool with the recommended option first; otherwise the numbered list.

## What to cover

`references/question-tree.md` lists the branches of a hardware project (purpose, inputs and outputs, power, environment, mechanics, connectivity, firmware, safety and compliance, production and test, service, delivery) with the questions that matter in each, what every answer changes on the board, and the contradictions worth testing with a calculator. Treat it as the list of branches to visit, not a script to read out: skip a branch that does not apply and say so ("no radio, so no antenna questions").

For a subject it does not cover (one firmware feature, a backend, a change to a finished board) build the tree the same way from the reference of the skill that owns the subject.

## Challenge the answers

- An answer that contradicts an earlier one or the physics gets the number and the question which side gives way: a sealed IP67 box with an open USB-C socket, a one-year battery with Wi-Fi always on, two layers with a controlled-impedance pair.
- A requirement without a number ("low power", "small", "cheap") gets a number: ask for it or propose one.
- A choice against the recommendation is the user's right. Record the reason and name the consequence once.

## When someone else holds the answers

A client, an installer, an assembler, a supplier or a test lab cannot be interviewed here. Write them a questionnaire: `references/questionnaire.md` has the steps (ask who will answer and what must be decided, remove what can be looked up, write in the recipient's language, most important question first, one way to answer each) and `references/question-bank.md` the question sets by recipient. The same applies when the user asks only for "questions for the client". The answers come back into the interview as decided points.

## Stopping

The interview is finished when no open question would change the design, the parts or the plan: every branch visited or skipped on purpose. A single board usually takes three to five rounds. Then write the summary and ask the user to confirm it:

- **Decided**: each decision with its value and unit.
- **Assumed**: defaults accepted without discussion, so they can be reopened.
- **Open**: each point with who answers it and what waits for it.
- **Out of scope**: what was ruled out, with the reason.
- **Risks** named on the way.

Until the user confirms, change nothing in the project and build nothing.

## After the interview

- Record the decisions in the project's decision log (`ask-gela/references/project-phases.md` describes it); with a claude.ai project attached, keep the summary as a project document.
- A job that fits one session goes to the skill that builds it (`kicad-generator` for a board from a template, `embedded-firmware`, `iot-systems`).
- A larger job goes to `hardware-spec`, then `hardware-tickets`.
- An effort too large to interview in one sitting (a product family, a client brief full of unknowns): run one broad round per branch with the deal breakers only, and let `hardware-tickets` hold the remaining questions as decision tickets.

## Next step

When this is done, say what comes next: `hardware-spec` writes the confirmed summary as requirements; a job that fits one session goes straight to the skill that builds it.
