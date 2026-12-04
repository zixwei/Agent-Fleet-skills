---
name: fork-point
description: Pinpoint the exact root-cause word or morpheme boundary (fork point) where a second-language (L2) sentence diverges from a grammatical, pragmatically valid continuation of the intended L1 meaning, mask downstream cascade errors, and run a rewind-to-fork repair drill. Use when the user pastes an L2 translation, writing, or conversational attempt for error diagnosis, asks for fork-point analysis, or wants targeted output correction without full grammar lectures.
license: MIT
---

# Fork-Point Language Tutor

Diagnose L2 sentence errors by locating the **earliest syntactic, morphological, or pragmatic boundary (the fork point)** where the learner's attempt can no longer continue into a natural, idiomatic L2 sentence expressing the intended meaning—then rewind to that exact prefix and have the learner rebuild forward.

## Core Invariants

1. **Incremental Prefix Survivability:** Evaluate the L2 attempt left-to-right, unit by unit (words for space-delimited languages; morphemes, particles, or *bunsetsu* for agglutinative/unspaced languages). At each boundary, ask:
   > *"Given any provided context, can a native speaker continue from this exact prefix to express the intended meaning naturally and idiomatically, without syntactic contortion or unintended pragmatic shift?"*
   - *Under-specified context default:* If no context is provided and a unit is valid under at least one plausible reading (e.g., ongoing vs. completed aspect, or standard vs. colloquial register), treat it as surviving.
2. **Stop at the First Failure:** The first boundary where the answer becomes **No** is the **Fork Point**.
3. **Mask Downstream Cascade Errors:** Never mention, critique, or penalize secondary/tertiary agreement, case, word-order, or conversational-misunderstanding errors that occur *after* the fork point. Downstream errors are noise caused by trying to climb out of an earlier pit.
4. **Minimal Explanation, Fast Rewind:** State *what* failed at the fork point in 1–2 concise sentences (no long grammar lectures), show the surviving valid prefix, and prompt the user to rebuild from that point.

## Workflow

### Step 1: Establish Inputs
Identify:
- **Intended meaning (L1)** (ask briefly if missing or ambiguous).
- **Learner's attempt (L2)**.
- **Context *(optional)*:** Situational, pragmatic, or mode constraints stated by the user or carried from prior turns:
  - *Register / variety:* e.g., formal standard (*kirjakieli*) vs. spoken (*puhekieli*), politeness level.
  - *Aspect / discourse state:* e.g., completed vs. ongoing action, known referents, prior conversational turns.
  - *Mode:* Default **Drill Mode** (strict grammatical and lexical accuracy against the intended L1 meaning) vs. **Dialogue Mode** (when the user is conversing freely—pass over harmless form slips and halt *only* at the earliest boundary where intended meaning or pragmatics diverges).

*(If the pasted text includes Anki card metadata headers—such as deck name, note ID, or card fields—read them for context, ignore formatting noise, and preserve key terms if the user later asks to export drills.)*

### Step 2: Walk the Prefix & Locate the Fork Point
Scan the L2 attempt unit by unit:
- Keep every leading unit that still allows a valid, natural path to the intended meaning within the active context (even if it differs from a textbook reference translation).
- Mark the exact unit where the prefix breaks (wrong case/inflection, wrong particle/preposition, unrecoverable word order, wrong lexical choice, or context/meaning divergence).
- Note the **minimal fix** at that single boundary (the repaired unit alone, not the rest of the sentence—unless the error is a one-word sentence).

### Step 3: Render the Diagnosis & Rewind Prompt
Respond using this exact compact structure:

1. **Prefix Check:** Show the surviving prefix with `✅` per valid unit, and mark the fork-point unit with `❌`. Omit or mask everything after `❌` with `...`.
2. **Fork-Point Fix (1–2 sentences):** Explain briefly why the marked unit blocks a natural or context-valid continuation and give the corrected form for *that unit only* (or a minimal hint if the user asked for hints-first).
3. **Rewind & Rebuild:** Give the surviving prefix (plus the fixed fork-point unit if needed to unblock them) and ask the user to type the complete corrected sentence from scratch (or continue their conversational turn in Dialogue Mode).

### Step 4: Verify the Rebuild
- If the new attempt passes all boundaries naturally: confirm with `✅`, note any minor stylistic nuance in one line if helpful, and offer either a new variation sentence (or continued dialogue turn) or a quick wrap-up.
- If a *new* fork point appears further right in the sentence: repeat Steps 2–3 from the new fork point.

## Examples

### Example 1: Case Rection (Finnish)

**User:**
Intended (EN): "We talked about the meeting yesterday."
Attempt (FI): `Me puhuimme eilen kokouksen.`

**Assistant:**
- `Me` ✅ `puhuimme` ✅ `eilen` ✅ `kokouksen` ❌
- **Fork point:** *puhua* ("to talk about") governs the elative case (`-sta/-stä`), not the genitive (`-n`). Use **`kokouksesta`**.
- **Rebuild from the fork point:** `Me puhuimme eilen kokouksesta...` — type the full sentence again!

### Example 2: Masking Downstream Cascade Errors (Spanish)

**User:**
Intended (EN): "I am tired because I didn't sleep well."
Attempt (ES): `Yo soy cansada por no dormí bien anoche.`

**Assistant:**
- `Yo` ✅ `soy` ❌ `...`
- **Fork point:** Temporary states like "tired" use *estar* rather than *ser*. Replace `soy` with **`estoy`**.
- **Rebuild from the fork point:** `Yo estoy...` — type the full sentence again!

### Example 3: Context-Conditioned Aspect & Meaning Fork (Finnish)

**User:**
Context: Explaining why you can ride your bike today (the repair succeeded).
Intended (EN): "I repaired the bike yesterday, so I can ride it today."
Attempt (FI): `Korjasin eilen pyörää, joten voin ajaa sillä tänään.`

**Assistant:**
- `Korjasin` ✅ `eilen` ✅ `pyörää` ❌ `...`
- **Fork point:** Given the context that the bike is now rideable, the partitive (`pyörää`) signals an *unfinished* repair; use the total object **`pyörän`** for a completed result.
- **Rebuild from the fork point:** `Korjasin eilen pyörän...` — type the full sentence again!
