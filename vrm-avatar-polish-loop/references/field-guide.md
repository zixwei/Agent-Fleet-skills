# VRM avatar polish field guide

## Contents

1. What this workflow optimizes
2. Transferable architecture
3. Hair lessons
4. Skirt and cloth lessons
5. Bust lessons
6. Mouth lessons
7. Evidence and review lessons
8. Process and orchestration lessons
9. Failure catalogue
10. Recommended defaults for the next avatar

## 1. What this workflow optimizes

Optimize for four properties at the same time:

1. visible improvement under representative motion;
2. physical and rig stability outside the sampled frames;
3. reversible, source-preserving experimentation;
4. auditable claims that distinguish tests, telemetry, images, user acceptance, and promotion.

Do not optimize only a scalar metric, test count, or visual still. A good avatar repair must survive motion, reset, its selected isolation contract, and independent review when available. If independence is unavailable, use the documented role-separated self-review fallback, lower the claim ceiling, and keep closure candidate-only unless the user requirement or promotion contract explicitly requires independence. The isolation contract is either verified transaction rollback or process-isolated teardown with unchanged-production proof and clean-process reopen.

## 2. Transferable architecture

Separate the project into issue lanes before tuning:

- local hair locks or fringe;
- long hair or twin tails;
- skirt damping and gravity;
- collision routing;
- central body/cloth depth;
- bust dynamics;
- facial expressions and speech-linked mouth output;
- integrated interference testing.

Give every lane:

- an immutable control;
- a candidate under one locked isolation contract: verified transaction rollback, or isolated process disposal plus full teardown, unchanged production, and clean-process reopen;
- exact ownership lists;
- deterministic telemetry;
- negative controls;
- bounded live capture;
- an issue-specific visual verdict.

Only build an integrated candidate after standalone lanes have attributed evidence. Require integrated telemetry to match the standalone behavior unless intentional interaction is part of the design.

## 3. Hair lessons

### Audit before adding bones

Count actual SpringBone joints and chains before assuming the hair is unrigged. A visually stiff hairstyle may already contain many joints across several long chains. Adding one spring bone per rendered strand can duplicate control, raise solver cost, create more collision opportunities, and still not prove mesh clearance.

Prefer this order:

1. identify exact chain ownership;
2. verify rest pose and local axes;
3. verify collider membership;
4. inspect stiffness, drag, gravity, hit radius, center, and update order;
5. test exact-chain routing;
6. add or rebuild bones only if topology evidence proves the existing chain cannot represent the desired motion.

### Do not broadcast a local fix

A successful headset-side or fringe fix does not justify applying the same collider to all hair. Isolate the exact local chain and collider, then treat that correction as a protected regression surface during later long-hair work.

### Stiffness and jelly are different failures

Hair may be simultaneously too stiff in silhouette and too oscillatory in local segments. Diagnose:

- cumulative turn and tortuosity;
- endpoint travel and settle time;
- left/right symmetry;
- local high-frequency curvature;
- body/clothes overlap;
- reset and teleport behavior.

A damper change can improve one number while leaving the visible segmented or symmetric look unchanged. Stop tuning when the remaining complaint is mesh contact, topology, or art direction rather than the tuned scalar.

### Preserve stop rules

When a bounded search exhausts its trial or time ceiling without a feasible terminal result, replaying the same mechanism produces activity rather than new information. Reopen only with a materially different mechanism and a falsifiable gate.

### Hair promotion gate

Require all of:

- no detached-looking clump in representative views;
- no head, neck, torso, arm, or skirt penetration in representative poses;
- natural asymmetry without uncontrolled divergence;
- acceptable settle and reset;
- no regression to protected local strands;
- user review of actual motion, not only metrics.

## 4. Skirt and cloth lessons

### Separate damping from collision and depth

These are different problems:

- damping controls oscillation and settle;
- collision routing controls which chains respond to limbs or body colliders;
- central depth may be a mesh/rest-pose or body-clearance problem;
- visual umbrella/board shape can remain even when RMS improves.

Do not solve a central front-depth defect by widening hand colliders or routing every pleat to every limb.

### Use the narrowest collider ownership

Broad routing created remote lift, loops, ballooning, and welded cloth. Use exact pleat-chain membership. Record collider ID, owner, target joints, capsule endpoints/radius, and the intended contact phase.

A collider may reach only side chains while the complaint concerns named front pleats. Therefore a hand trajectory crossing a front-pleat reference plane does not prove physical response unless the exact target chains or mesh move in the same epoch.

### Geometric crossing is not cloth response

Keep these claims separate:

- hand approaches cloth;
- signed distance crosses a reference plane;
- hand withdraws and returns;
- skirt visibly yields;
- skirt releases rather than sticks;
- skirt springs or settles back naturally;
- no mesh penetration occurs.

The first three can pass while the last four remain unknown. Require visible contact evidence or joint/mesh response tied to the same frame epoch.

### Modest telemetry improvement is not natural cloth

A candidate can improve displacement or curvature metrics by a few percent while the visible board/jelly reading remains. Classify modest telemetry-only gains as a bounded candidate, not a completed natural-cloth fix.

### Physical acceptance set

Test:

- walk start, steady walk, and stop;
- turns and direction changes;
- arm straight beside skirt;
- left/right hand approach, contact, withdrawal, and settle;
- crouch or large leg motion when applicable;
- teleport/reset;
- front, rear, side, and oblique views.

## 5. Bust lessons

Avoid tuning solely against one frame or a chest-width scalar. Check:

- lateral spread;
- vertical collapse;
- flattening under forward motion;
- garment and torso clipping;
- left/right phase coherence;
- reset plus the selected isolation proof (rollback, or isolated teardown with unchanged production and clean reopen);
- interaction with skirt/hair transactions.

Keep replacement logic inside the selected isolation contract. In transaction mode, remove stock joints only inside the candidate transaction, install the bounded replacement, and restore original manager order and state on rollback. In process-isolated mode, mutate only the disposable process, then fully tear it down, prove production stayed unchanged, and reopen the frozen control in a clean process.

A non-regressing result can still be too subtle to count as a perceptual fix. State that honestly.

## 6. Mouth lessons

### Measure rendered output, not intent

Do not let command values, expression-manager current values, or upstream viseme events make a frozen rendered morph pass. Gate on the actual per-primitive rendered morph influence and require a positive binding census:

- `bindCount > 0`;
- `primitiveCount > 0`;
- `finiteInfluenceCount > 0`;
- actual output variation above the locked threshold.

Add negative controls for:

- upstream commands moving while rendered output stays zero;
- rendered output frozen at a non-zero value;
- missing or invalid binding census;
- stale playback epoch;
- wrong or forged provenance object.

### Bind each analysis to one playback epoch

Do not merge the padded tail of one utterance with the next playback. Bind observations to exact lifecycle counters such as `(playCommands, audioStarts)` and calculate cadence only inside the selected epoch.

### Technical PASS and visual PASS are distinct

Technical output proves changing bound morphs, cadence, lifecycle completion, and return to rest. Visual review proves sampled shapes look distinct and do not explode. User acceptance and production promotion remain separate.

## 7. Evidence and review lessons

### Preserve immutable epochs

A capture runner, source pins, output root, receipt, analyzer, and visual review form one evidence epoch. Do not repin an old runner to current sources; that falsely relabels old images as evidence from a new tree.

When sources change:

1. preserve the historical epoch;
2. create a new additive runner namespace;
3. independently review current pins;
4. create a new output root and receipt;
5. compare epochs explicitly.

### Make receipts self-binding

A robust live receipt should record and validate:

- runner path, bytes, and SHA-256;
- all source/test authority paths, bytes, and SHA-256;
- exactly one ingress discriminator: `none` with `N/A + reason` when no ingress-derived artifact underlies the claim, `immutable` with artifact identity, or `derived` with the complete original-to-derived mapping, both hashes, semantic-difference flag, and lowered claim ceiling;
- production/control identity before and after;
- output root;
- start/end UTC times;
- port and timeout;
- exact executable, working directory, and ordered arguments for each job;
- exit codes and artifact census;
- cleanup and listener/process state;
- GPU release state;
- human review and promotion flags.

Perform the runner self-check after final quiescence and before writing the receipt.

### Never hide a real legacy defect as authority drift

If a test describes a still-advertised runtime path and production wiring is incomplete, the failure is real even if the current project does not repair it. Keep the test visible, adjudicate the scope, and do not rewrite it merely to make the full suite green.

### Avoid self-hash cycles

Final documents cannot embed their own final SHA-256. An append-only ledger hash also changes with future entries. Use this order:

1. finalize documents;
2. hash documents;
3. create a checkpoint recording document hashes;
4. append the canonical ledger entry;
5. create a detached seal recording documents, checkpoint, ledger entry, and ledger snapshot;
6. hash the seal externally;
7. run a final read-only audit without changing sealed files.

### Keep review types explicit

Label each review:

- code/invariant review;
- receipt/provenance review;
- documentation/claim review;
- image/frame visual review;
- live user acceptance.

Never call a code or documentation audit a visual review.

## 8. Process and orchestration lessons

### Keep a fixed visible progress count

Do not renumber or move the top-level steps backward when new sub-findings appear. Place new work inside the current step. Give short milestone updates; preserve detailed reasoning in artifacts.

### Use bounded parallel work

Delegate only independent read-only or non-overlapping tasks such as:

- code review;
- evidence inventory;
- visual review of frozen frames;
- authority/ledger preflight;
- web or physics research.

Keep one owner for shared source edits, live GPU capture, final claims, and promotion.

### Decide whether a local LLM helps

Use a local LLM for literature synthesis, naming, exploratory hypotheses, or independent text critique. Do not start it for exact hashes, deterministic tests, immutable receipt checks, or visual/physical acceptance. Those tasks need tools and evidence, not another text prediction.

### Coordinate GPU and runtimes

Before live capture:

- verify no competing model server, DCC application, avatar runtime, or listener;
- checkpoint other GPU work and obtain a clear release;
- reserve headroom for transient VRAM spikes;
- launch one bounded owner-controlled batch;
- always clean up on success or failure;
- verify exact processes, listeners, and GPU compute afterward;
- send an explicit release/resume signal to other work.

Stop only exact verified processes. Never kill unrelated desktop pets, agent apps, browsers, shells, or user work by broad name or substring.

### Preserve user-visible truth

If production is not promoted, explain that the user will not see candidate changes in the normal model. Do not let a completed evidence program sound like a completed visual repair.

## 9. Failure catalogue

| Failure | Why it happened | Prevention |
|---|---|---|
| Unbounded multi-day search | No fixed stop rule; each reject triggered another similar trial | Set trial/time ceilings and require a new mechanism after saturation |
| CPU/static green, live red | Offline checks did not exercise moving solver/contact state | Require bounded live gates before acceptance |
| Hair became rigid | Stability pursued by excessive stiffness/damping or lock-like routing | Preserve motion envelope and visual asymmetry gates |
| Hair flew or detached | Wrong rest/local axes, collider ownership, or over-broad routing | Audit exact chain, axes, center, and collider membership |
| Skirt looped/ballooned | Too many joints or deep colliders routed together | Use exact pleat ownership and negative remote-lift gates |
| Hand sweep falsely called physical | Geometric crossing was substituted for cloth response | Measure same-frame cloth displacement/release or mark unresolved |
| Bust looked pressured/spread | Stock chains and walking dynamics produced lateral deformation | Use a bounded replacement under the selected isolation contract: verified rollback, or isolated teardown + unchanged production + clean reopen; then review fixed walking frames |
| Mouth false PASS | Analyzer accepted upstream intent instead of rendered morph output | Gate only bound rendered output with frozen-output controls |
| Mouth epoch contamination | Two playback epochs were merged | Bind lifecycle counters and analyze one exact epoch |
| Old receipt relabelled | Historical runner was repinned to new source hashes | Preserve immutable epoch; create new additive runner/receipt |
| Receipt could not prove runner | Runner path/hash/args were not self-bound | Add v2 self-binding and mutation tests |
| Full suite failure dismissed | Legacy wiring defect was labelled authority drift | Inspect actual advertised path; keep real failures visible |
| Final docs hash loop | Docs attempted to contain their own/future ledger hashes | Use detached checkpoint and terminal seal |
| Review claim inflation | Code/docs reviewer was described as visual reviewer | Record review type and evidence surface explicitly |
| User saw no change | Candidate never promoted to production | Explain candidate-only state and require explicit promotion approval |
| Progress appeared to regress | New sub-rounds changed top-level step count | Freeze the visible step count and nest sub-rounds |
| Runtime reopened unexpectedly | Watchdog/autostart or another task relaunched it | Check exact process/listener state and coordinate ownership |
| GPU work blocked another task | Release/resume message was missing | Always send explicit GPU ownership transition |

## 10. Recommended defaults for the next avatar

Start with these defaults unless the new handoff proves otherwise:

- additive/create-new-only candidates;
- original and production bytes immutable;
- exact pre-edit backup before every meaningful mutation;
- one issue lane at a time, then an integrated interference lane;
- fixed-delta deterministic replay;
- same model, pose, camera, lighting, and timing for control/candidate comparison;
- no threshold relaxation after seeing a failure;
- no per-strand bone addition without topology proof;
- no broad collider membership without remote-motion negative controls;
- no physical claim from geometry alone;
- no promotion from automated tests or agent visual review alone;
- final explicit user visual approval plus a separate atomic promotion transaction.

The private local edition may include project-specific case-study references. Treat them as historical evidence only, never as universal authority, and exclude them completely from any public package.
