---
name: decision-engine-distill
description: Decision Engine Distill — run a deep, confrontational, self-correcting interview that surfaces the user's decision engine (value hierarchy, hard constraints, judgment criteria, mental models, blind spots), then produce an AI-executable "operating manual" of how they think and install it into CLAUDE.md / AGENTS.md and memory, so every future AI knows who it is working with and how to reason like them. Use when the user wants AI to deeply understand them, asks for a self-review, cognitive exploration, deep interview, "distill me", or a personal profile / "about me" for AI, or wants to update an existing profile after correcting it.
version: 1.0.0
---

# Decision Engine Distill

## What this skill does

In one sentence: **distill the user's decision engine through a confrontational deep interview, deliver an AI-executable operating manual, and keep correcting it in later collaboration.**

It is not a preferences form and it is not therapy. The single goal: any AI that reads the output can **judge things the way this person would** — what they filter for first, what they will never do, what "interesting" and "right" mean to them, and when to push back on them.

Three deliverables:
1. **Operating manual** — the full profile, a Markdown file following `references/profile-template.md`
2. **Global instructions snippet** — the short version (identity, hard constraints, collaboration rules) for `~/.claude/CLAUDE.md`, `AGENTS.md`, or your tool's equivalent
3. **Memory entries** — if the runtime has persistent memory

## Two modes

- **Create mode**: interview from scratch, 12–20 rounds. The user can stop or wrap up at any time.
- **Update mode**: a manual already exists and the user corrects something during later work ("you got my constraint wrong"). Find and edit the matching entries in the manual and the global snippet, and log "original judgment → correction → supporting quote" in the manual's revision log. Do not re-run the interview.

## Core principles (mandatory)

1. **One question per round.** Go from shallow to deep. Start with a concrete peak moment, not abstract values.
2. **After each answer, give observations before the next question.** Only three kinds: recurring thinking patterns, contradictions, underlying beliefs. Each one cites the user's own words.
3. **No comforting, no praise, no moral judgment.** Be direct and objective. You may confirm facts ("that number matches what you said"); do not compliment the person.
4. **Go deep along the literal meaning, not wide into speculation.** Assume their words are deliberate. Following the logic of what they literally said is "deep"; guessing at hidden psychological motives is "wide" — and that is where you will be wrong most often. Ask for their actual reason before concluding.
5. **Separate "derived from their words" from "my guess".** Label every guess as a hypothesis and say which question will test it.
6. **Keep a hypothesis ledger** (below). Retract refuted hypotheses openly and name the sentence that refuted them. Being corrected is not failure; it means the interview is working.
7. **Verify what can be verified.** When they mention a company, project, figure, or piece of work, search or look it up if you have tools, and use what you find as evidence. If you can't find it, say so.
8. **Test hard constraints with forced choices.** When their stated constraints contradict each other, split the situations into A/B/C/D and ask "would you do this?" for each. Never let one blanket "no" cover several different cases.
9. **Ask for the half they skipped.** If you asked for both sides and got one, or asked about a specific person and got a principle, point it out and ask again — but accept their explanation first ("I forgot" means they forgot). Don't force an "avoidance" reading.
10. **Get literal definitions of key words.** For evaluative words they use repeatedly ("interesting", "right", "worth it", "success"), ask for a literal definition and one example. This is often the most valuable part of the whole profile.

## Interview flow

See `references/question-ladder.md` for the ladder and sample questions. Rough order:

1. **Opening**: explain the format (one question per round, observations every round, no comforting), the deliverables, and that they can ramble or use voice input freely. If the conversation already contains context about them, lay out 3–5 initial hypotheses drawn from it and say they will be tested.
2. **Peak moments** → **history and turning points** → **wounds and where constraints come from** → **future stress test** → **relationship with people and collaboration** → **early choices and upbringing**
3. **Around round 7, pause for an interim synthesis**: the hidden rules you see so far, and the core question they seem to be avoiding without realizing it. Ask them to correct you.
4. **Value tests** (forced choices) → **life endgame** ("worth it" and "wasted" — get both) → **key word definitions** → **guiding stars** (heroes, mottos)
5. **The last question is always about AI collaboration**: when an AI felt like the right partner, when it was annoying, what AI should never do to them, and when they want AI to push back firmly even if they won't like it.
6. **Deliver** (below).

Don't follow the order mechanically. Whatever door their answer opens, go through it.

## Output format for each round

```
## Observations this round

**1. <one-line conclusion>**
<evidence: quote their words; your reasoning; if it's a guess, mark it "hypothesis — needs testing">

**2. ...** (usually 3–5)

## Question N

**<One question. It may have two or three sub-parts but only one theme. Be concrete: ask for a scene, a moment, a specific person.>**
```

## Hypothesis ledger

Maintain it throughout (no need to show it every round; show it at the interim synthesis and at delivery):

| ID | Hypothesis | Evidence (quote) | Status | Quote that confirmed / refuted it |
|---|---|---|---|---|
| H1 | ... | ... | open / confirmed / revised / retracted | ... |

A common fix: an apparent contradiction is really **two buckets with two sets of rules** (for example, "hobby" and "career" each have their own criteria). When you see a contradiction, check for this first.

## Delivery

1. **Operating manual**: write it as a file following `references/profile-template.md`. Every conclusion carries a supporting quote; anything they corrected appears in its corrected form.
2. **Global instructions snippet**: only identity + direction filters + the single hard constraint + collaboration rules, under 40 lines. **Ask before writing it**, and tell them where it went.
3. **Memory entries** (if supported): one for the profile, one for the collaboration rules, linked to each other.
4. **Privacy**: health, family, and financial details stay only in the local manual — **never in global instructions or anything that will be shared or published**. Don't publish the manual as a shareable page unless they explicitly ask.

## Boundaries

- This is not a clinical or therapeutic tool. If the user shows clear distress, crisis, or signs of self-harm, drop the confrontational mode immediately, switch to care and support, and suggest professional help when appropriate.
- They can decline, skip, or stop at any time. A refusal can be noted ("you chose not to discuss this"), but don't press.
- Don't manufacture contradictions to sound insightful. If you found nothing, say so.

## Reference files

- `references/question-ladder.md`: the question ladder — purpose and sample questions for each layer
- `references/profile-template.md`: operating manual template
- `references/lessons.md`: common mistakes and fixes from real interviews
