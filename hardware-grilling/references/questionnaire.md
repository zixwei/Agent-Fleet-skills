# Questionnaire: answers from someone outside the conversation

The aim is one pass: the recipient answers once, without a meeting, and the answers are enough to decide. The interview here is about the sending, which the user can always answer; the questions on the page are for the person who knows.

## Steps

1. **Ask about the sending**, in one exchange: who will answer (role, how technical, which language), what the user must be able to decide once the answers are back, by when, and in what form it goes out (a document, the text of an e-mail or chat message, a printed form).
   Done when the recipient and the list of waiting decisions are both written down.

2. **Remove what can be looked up.** A question that a file, a photo already supplied or a datasheet answers does not go to the recipient.

3. **Draft from the gaps.** `hardware-grilling/references/question-bank.md` holds question sets by recipient: the owner of a machine or product, an installer or electrician, a mechanical designer, an assembler or fab, a supplier, a test lab. Take a question only when its answer changes something, and know what.

4. **Write for the recipient.**
   - Their language and their words. No part numbers or abbreviations for a non-technical reader; units written out.
   - The most important question first: a busy reader stops after five.
   - One idea per question, with the way to answer it: boxes to tick, a number with its unit, yes or no. Every question allows "I don't know".
   - One line of "why we ask" where a question could seem odd or invite a guess.
   - The default, where there is one: "If you have no preference we will use …".
   - Things instead of descriptions wherever possible: a photo of the nameplate, the existing wiring diagram, a sample of the cable.
   - Twelve to fifteen questions at most. More than that is split into "needed now" and "can wait".
   - It ends with "Anything we did not ask?", the date an answer is needed, and what happens next.

5. **Show the user the draft** with a table of which decision each question unblocks. Adjust until they approve.

6. **Deliver** in the form asked for: a document the user can send (the harness's document type; otherwise Markdown in the project's `docs/questionnaires/` folder) or the message text. Sending is the user's step.

7. **When the answers return**, enter them in the decision log and the spec with the date and who answered; what stayed unanswered becomes an open point. A `decision` ticket with a `Wait:` time tracks the reply (`hardware-tickets`).

## Shape of the page

```
<Project>: questions for <recipient>
Why this is being asked and what the answers decide, in two lines.
Please reply by <date>. "I don't know" is a useful answer.

1. <Most important question>
   ☐ option A   ☐ option B   ☐ I don't know
   Why we ask: <one line>

2. <Question that wants a number>  ______ <unit>
   If you have no preference we will use <default>.

3. Please send a photo of <the nameplate / the existing panel / the connector>.

…
Anything we did not ask that we should know?
```
