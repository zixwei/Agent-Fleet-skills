# Models and effort

The one place for exact model IDs and effort in a coordinator run; in that run it replaces parallel-goal-fleet's model and effort defaults. The table holds the defaults the example run used, as written on 16 Nov 2026, with that run's reasons. They are an example, not a ranking: put in the models your account offers, and change a row when a run has shown how a model does, never just because a newer one came out. Herdr launch flags: SKILL.md (Runtime) and `references/herdr.md` §0; T3 option ids: `references/t3.md`; Orca flags: `references/orca.md`; Paseo fields and the user's profiles: `references/paseo.md`.

## Overrides

- The user's explicit choice wins: a model for one lane, or a policy for the run ("Opus for every review"). Write it in the run record with where it came from.
- Write the model and effort each lane actually starts on in the Lanes table (`Kind / model / effort`), and update the cell if the lane restarts on another.
- A fallback (end of "Reaching each model") goes in the record with its reason; never swap models silently.

## Defaults (example run, 16 Nov 2026)

| Work | Model / effort | Why |
| --- | --- | --- |
| Front end, design drafts, UI polish, logo, motion | Claude Opus 5.5 (`claude-opus-5-5`), high; xhigh for design drafts or the judging lane | Opus writes the design directly from the first step; Codex never edits front-end files. |
| Back end, SQL, migrations, payments, MCP | Codex `gpt-6.1-sol`; xhigh when hard or risky, else high | Strong at back-end work. |
| Review of risky changes or difficult cross-module diagnosis | Codex `gpt-6-astra`, xhigh when warranted | Raise effort for money, sign-in or permissions, outbound messages, durable writes to external systems or production, privacy, or costly cross-module failures. Name the exact head, affected paths and shared callers, and why they need deeper review. |
| Routine review, test-only follow-ups, scans, audits | Codex `gpt-6.1-sol`, high | Start here. Apply the risk row if a test change alters the evidence for a required check on a sensitive path. Codex may review front-end lanes; it never edits them. |
| Gates, ship lane, mechanical follow-ups | Codex `gpt-6.1-sol`, medium (Opus 5.5 medium for front-end files) | Long, mechanical work. |
| Lists, extraction, formatting | Claude Sonnet 5.5 (`claude-sonnet-5-5`), medium | Cheap volume. |
| Reader for what users see and read (Review, below) | Gemini through an approved [pay-per-use API](#gemini-routes) | Report only. Another vendor's read of the screenshots and words, beside code review. |

Fable is not in the table. `max` only when the user asks; an Opus max round took over an hour on a loaded machine.

For money and auth, the example run used two reviewers on different models because each caught a serious defect the other missed. Adopt that per run when the stakes justify it.

Codex flags inherit the host's sandbox and network settings; `--add-dir` adds a writable directory, it does not make a reviewer read-only. With full access, "read-only" (reviewers, the reader in Review) is something the brief asks for and the coordinator checks in the diff.

## Review

**Who counts as a reviewer.** Define three review jobs for the run and map each to a model and effort your runtime can start: a routine code review lane (the routine row above), a higher-effort lane for risky changes (the risk row), and an independent second code reviewer on another model when the change calls for one (money and auth, above). Start the selected reviewer as a lane, with a brief and a review file. Write its role in the Lanes table's Kind cell beside the model and effort it actually ran on; its review file names the revision it reviewed and its findings. A harness helper (a subagent, a quick second opinion) can assist your own checks, but it never stands in for a review lane, and the record never lists it as a reviewer. The reader below adds evidence beside code review; it is not a code review.

**Review scores.** Every review brief, on any model, asks the reviewer to rate each finding from 1 to 10 for how often it would happen and how bad it would be, and to multiply the two. Set a threshold for the project: 15 is a starting point to try, then tune it. A finding below the threshold goes into the record or an issue for later, not into the repair message, and does not block the merge. A confirmed finding involving money, privacy or sign-in with a severity of 8 or more is always fixed, whatever its product. The score only ranks extra findings: a failed required check, a broken stated requirement or a crossed release boundary blocks whatever its score (`references/pipeline.md`, What blocks a review). Before dispatching a repair, verify the triggering path and the scores: a frequency above 2 needs evidence of a path users take, not a setting the project doesn't use or a fault injected by hand. The rule comes from a [Copybook tip](https://copybook.page/t/bug-score-rule-for-astras-code-reviews) that stops a loop in which a reviewer flags a case that almost never happens, the builder fixes it, and the next round flags another. The tip starts at 5. At 5, rare cases of middling severity kept changes in review for several rounds, which is why 15 is the one to try; its effect has not been measured yet.

**Reader for what users see and read.** When a change affects what users see or read, use a report-only reader from another vendor beside code review. Use a provider approved for the run and send only the evidence approved for that provider. Give the reader before and after screenshots at the changed widths and themes, or the old and new text in each changed language, and both when both change. Do the same for visual drafts the user will choose between. Ask the reader again when the evidence changes. Skip the reader for back-end, test-only and tooling changes with no screen or words. Save the reader's report to `<run-dir>/review-<lane>-reader.md`, ending `REVIEW-READY <lane>-reader <verdict>`. Check each finding against the screenshot or text it names; a confirmed finding gets a score and goes into the repair message like any reviewer's, and a wrong one is dropped. You own the merge recommendation: the reader never approves or blocks a merge alone. When no approved reader is available, write "Reader skipped: <reason>" in the record and go on.

## Quota

Weekly quotas are shared by every project on the machine. Claude Code usage shows on a worker's status line or `/usage`; Codex shows `weekly NN% left`. For unattended runs ask the user for a stop threshold.

Some plans keep running on paid credits once the quota is used up. Before an unattended run, agree with the user whether lanes may use credits and where they stop (an amount, or none at all), and write it with the run's grant. Once a run is on credits, say so in the record and in progress reports.

## Reaching each model

| Model | Herdr | T3 Code | Orca | Paseo |
| --- | --- | --- | --- | --- |
| Claude | `--kind claude`, `--model <id>` | `claudeAgent` child task, option `effort` | `--agent claude --model <id> --effort <e>` | `create_agent` `provider: "claude/<id>"` (or a custom Claude provider for another account), `settings.thinkingOptionId` |
| Codex | `--kind codex`, `-m <id>` | `codex` child task, option `reasoningEffort` | `--agent codex --model <id> --effort <e>` (no speed-tier flag: `references/orca.md`) | `create_agent` `provider: "codex/<id>"`, `settings.thinkingOptionId`, speed tier in `settings.features.service_tier` |

When a model is out of reach (quota, outage, provider disabled): Codex Astra review → Codex Sol xhigh plus a second Claude reviewer, flagged in the record; reader for what users see and read → another approved pay-per-use Gemini route if available, else a second Claude reviewer, flagged in the record as the same vendor, else decide alone and mark the decision for the user's confirmation; front-end work never falls back to Codex.

## Gemini routes

Use a pay-per-use API for every Gemini read. Do not run Antigravity (`agy`) as a worker lane or any other lane. [Google's FAQ](https://antigravity.google/docs/faq) explains the risk of suspension when third-party agents use an Antigravity login.

Ask the Gemini reader to check wording and tone in the languages used for a copy review. For a visual review, give the reader the screenshots and the brief, and use a model that accepts images. Give the reader the applicable rules and the run's taste notes (`<run-dir>/taste.md`).

- **Vercel AI Gateway.** The default route uses the bundled `scripts/gemini.mjs` with `AI_GATEWAY_API_KEY`. Set `GEMINI_MODEL` to [`google/gemini-4-argon`](https://vercel.com/ai-gateway/models/google/gemini-4-argon) for images or [`google/gemini-4-neon`](https://vercel.com/ai-gateway/models/google/gemini-4-neon) for words alone. Run `node <skill>/scripts/gemini.mjs <prompt.md> <run-dir>/review-<lane>-reader.md [images…]`.
- **Gemini API key.** If you already have a paid Gemini API key, send the prompt and any images directly using the [Gemini API quickstart](https://aistudio.google.com/docs/get-started).
- **Google Cloud pay-as-you-go.** If you already have a billed Google Cloud project, send the prompt and any images directly using Application Default Credentials and the [Google Cloud quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start).

Keep every call report-only with no tools. Use a route only when the user agreed to the cost. Ask the reader to end its report with `REVIEW-READY <lane>-reader <verdict>` and save the response to `<run-dir>/review-<lane>-reader.md` whichever route you use.

## Images

Follow the image-review rule the run sets. The example run had Claude and Gemini both pass each generated image before it went on the site; if one of them couldn't review, the image waited. Generation costs credits: stay inside the budget the user gave. Generate through the project's own image account, never another product's; if a lane used the wrong one, save the outputs, delete what it created there, and switch.
