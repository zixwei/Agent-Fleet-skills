# VRM polish evidence contracts

## Contents

1. Authority model
2. Backup contract
3. Candidate transaction contract
4. Offline verification contract
5. Live capture contract
6. Analysis contract
7. Review and claim ladder
8. Promotion contract
9. Terminal closure contract

## 1. Authority model

Define these roles before editing:

- **original source:** user-supplied untouched model/package;
- **production:** currently loaded asset;
- **frozen control:** byte-identical comparison authority;
- **candidate:** additive experimental runtime/source/model state;
- **immutable ingress:** verified ordinary-file copy used for isolated inspection instead of reading original roots;
- **derived ingress:** separately versioned remapped inspection authority with exact source-to-derived path mapping, hashes, semantic-difference flag, and reduced claim ceiling;
- **receipt epoch:** runner + pinned sources + outputs + receipt + analyses;
- **promotion target:** exact candidate that may later replace production.

Hash all authoritative files with SHA-256 and record byte counts. A Blender-only or static project may mark production, runtime, or frozen control `N/A + reason`; never fabricate missing layers. If a claimed production and control differ, stop and resolve that ambiguity before comparing candidates.

**Untrusted authoring receipt:** for every untrusted-file Phase A/B execution, bind the ingress identity to the sandbox/policy hash, disposable principal/profile, filesystem mounts, environment/argument allowlists, handle-inheritance policy, denied host capabilities, child-process/job policy, network/loopback denial, device policy, synthetic negative controls, full process-tree teardown, and output manifest. Missing mechanical enforcement is `BLOCKED`; a clean observed run is not a substitute.

## 2. Backup contract

Before every persistent/file mutation:

1. choose a timestamped additive backup directory;
2. copy the files being changed plus the complete frozen dependency closure required to reopen or promote them;
3. compute source and backup byte counts/SHA-256;
4. fail if any copy differs;
5. write a checkpoint or manifest describing purpose and rollback;
6. never overwrite an earlier backup.

Do not call a directory a backup until equality is verified.

## 3. Candidate transaction contract

A runtime candidate must use exactly one contract.

**Transactional contract:**

- validate mode and incompatible combinations before mutation;
- enumerate exact engine-specific ownership;
- for VRM, include joints, colliders/groups, expressions, manager order, and mutable properties;
- for MMD/Ammo, include rigid bodies and modes, joints/constraints, collision groups/masks, solver/world state, morph/material state, and reset behavior;
- snapshot every owned state surface before mutation;
- apply changes atomically;
- emit candidate identity in telemetry;
- rollback in reverse order;
- verify restored identity, order, solver/world state, and visible output as applicable;
- fail closed when expected ownership is missing or duplicated.

**Process-isolated disposal contract:**

- freeze all control/candidate inputs and identities before launch;
- run control and candidate in separate fresh processes/worlds;
- share no mutable manager, solver, cache, output root, listener, or runtime state;
- emit the candidate identity in telemetry;
- tear down every process, listener, cache, and temporary output on success or failure;
- verify production bytes/hashes stayed unchanged;
- reopen the control in another clean process and verify baseline identity/state;
- fail closed on any shared mutable state, incomplete teardown, or unexpected production change.

**Composite candidate rule:** runtime isolation and file-candidate isolation are independent proof obligations. Loading or exercising a copy-on-write file candidate in a runtime requires both the complete file backup/COW/dependency/reopen receipt and exactly one complete runtime transaction-or-disposal receipt, tied to the same candidate epoch. Do not report a globally exclusive choice between COW and runtime isolation.

Do not share mutable candidate state across control/candidate jobs.

## 4. Offline verification contract

Require tests for:

- parser and invalid modes;
- exact ownership/census;
- the selected runtime isolation mode: transaction apply/rollback, or process disposal with teardown, unchanged-production proof, and clean-process reopen;
- deterministic schedule;
- sidecar schema;
- fail-closed source/runner pins;
- output-root create-only behavior;
- cleanup on success and injected failure;
- untrusted-authoring capability-policy schema, synthetic denied-capability controls, zero/default or exact child-process allowlist, no-breakaway process-tree cleanup, and failure cleanup;
- negative controls capable of making every claimed gate fail.

Offline green authorizes a bounded live run, not promotion.

## 5. Live or rendered capture contract

Use this contract only for fields the active engine actually exposes. Mark live-runtime, listener, port, or GPU fields `N/A + reason` for CPU-only, Blender-only, static, or offline-rendered work.

Pin and record:

- executable and full ordered arguments;
- working directory;
- runner bytes/SHA-256;
- source/test bytes/SHA-256;
- production/control bytes/SHA-256 before and after;
- model/candidate identity;
- one ingress tagged union: `none` with `N/A + reason` when no ingress-derived artifact underlies the claim; `immutable` with artifact identity; or `derived` with complete original-to-derived mapping, both identities/hashes, semantic-difference flag, and claim ceiling;
- fixed time step, warmup, capture frames, and pose/motion;
- camera/lighting/view identity;
- port, timeout, GPU acknowledgement, and VRAM headroom;
- per-job exit code and artifact counts;
- cleanup state and exact listeners/processes;
- output manifest;
- promotion flag defaulting to false.

Use create-new-only output roots. Never reuse a failed or historical output directory as a new epoch.

## 6. Analysis contract

An analyzer must:

- verify the receipt, source pins, output root, and artifact census before metrics;
- classify ingress authority as exactly one discriminated branch: **none**, with `N/A + reason` only when no ingress-derived artifact underlies the claim; **immutable ingress**, with the immutable artifact identity (path or stable artifact ID, bytes, and hash); or **derived ingress**, with the complete original-to-derived mapping, both identities and hashes, semantic-difference flag, and lowered claim ceiling;
- reject an ingress authority with a missing discriminator, missing required fields, multiple/ambiguous branches, an invalid `none` claim, or a receipt mismatch. The original identity nested inside `derived` is part of that branch, not a second `immutable` branch;
- reject mixed capture epochs;
- distinguish command/current state from actual rendered/mesh output;
- state all thresholds before adjudication;
- keep missing evidence as unsupported rather than PASS;
- emit machine-readable and human-readable outputs;
- set the claim ceiling explicitly;
- refuse promotion authorization.

## 7. Review and claim ladder

Use the following strict ladder:

1. **static/code PASS:** source and invariants are internally consistent;
2. **offline test PASS:** deterministic contracts work;
3. **live telemetry PASS:** the intended runtime output occurred when a live solver/runtime is in scope;
4. **geometric PASS:** sampled positions/distances/crossings meet gates;
5. **static-frame visual PASS:** frozen views satisfy defined silhouette, clearance, material, and pose items;
6. **motion visual PASS:** motion satisfies defined timing, continuity, secondary-motion, settle, and reset items when motion is in scope;
7. **user/model-owner acceptance:** the owner personally accepts the exact candidate;
8. **promotion:** a separate transaction replaces production.

Never silently skip or conflate levels. Mark a genuinely unavailable rung `N/A + reason`; for example, a static Blender repair can have live telemetry and motion visual review marked N/A. A higher applicable level may still reject a lower-level green candidate.

## 8. Promotion contract

Promotion requires:

- exact candidate path, bytes, and SHA-256;
- exactly one ingress discriminator for every dependent claim: `none` with a valid `N/A + reason` when no ingress-derived artifact underlies it, `immutable` with artifact identity, or `derived` with the complete original-to-derived mapping, both hashes, semantic-difference flag, and lowered claim ceiling; reject missing, ambiguous, invalid-`none`, or receipt-mismatched authority, and never attribute derived-ingress evidence directly to original bytes;
- final representative live evidence or deterministic matched render/pose evidence appropriate to the engine;
- no unresolved material blocker hidden by the promotion;
- explicit user/model-owner approval for that exact candidate;
- fresh production backup and hash manifest;
- promotion method matched to the artifact: same-volume atomic replace for one file; versioned-directory creation plus atomic pointer/manifest swap for multi-file packages; otherwise an explicitly non-atomic two-phase copy with predeclared rollback and no atomicity claim;
- post-copy bytes/SHA-256 verification;
- live or rendered smoke and rollback test where applicable;
- durable ledger/checkpoint update where the project has one.

Without explicit approval, preserve candidates only.

## 9. Terminal closure contract

Close a bounded program in this order:

1. freeze issue-level verdicts;
2. rerun final relevant regressions at exact current hashes;
3. adjudicate known failures instead of hiding them;
4. lock review authority: use independent code/provenance/claim reviewers who did not author the candidate when available; otherwise record `independent review unsupported`, use role-separated self-review, lower the claim ceiling, and permit candidate-only closure unless the user or promotion contract explicitly requires independence;
5. finalize handoff and evidence inventory;
6. hash final documents;
7. create a checkpoint containing those hashes;
8. append a canonical change ledger through its locked interface if one exists, otherwise record `N/A + reason`;
9. create a detached seal when document/checkpoint hashes would otherwise self-reference, otherwise record `N/A + reason`;
10. perform a final read-only audit;
11. verify production/control unchanged and every runtime/listener/GPU resource actually used is quiescent;
12. stop the bounded keep-awake guard if this workflow started one.

The closure can be complete while the visual repair remains candidate-only or rejected. State both facts.
