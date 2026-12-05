# Review-loop evidence and state

Use these compact records to keep a review reproducible without flooding chat.

## 1. Authority record

```markdown
Review ID:
Mode: companion-preflight | review-only | improve | final-gate
Epoch:
Artifact path/identifier:
Bytes/SHA-256 or immutable revision:
Scope:
Explicit exclusions:
Protected surfaces:
Privacy/licence boundary:
Host owner:
Clarification owner:
Artifact-mutation owner:
Runtime owner:
Review owner:
Promotion-execution owner:
Accepted handoff receipt(s): none | role + scope + epoch + source + recipient + acceptance
Persistent/file mutation mode: N/A + reason | verified additive/COW candidate
Required file receipts: backup equality | candidate/dependency identity | unchanged original | clean reopen/format validation | N/A + reason
Runtime isolation mode: N/A + reason | owned-state snapshot plus reverse rollback | process-isolated disposal
Pre-runtime baseline identity/state:
Required runtime receipts: rollback/restored state | teardown/unchanged production/clean reopen | N/A + reason
Acceptance authority:
Claim ceiling:
Round/time/cost bound:
Stop/reopen rule:
```

Use `N/A + reason` only for surfaces that are genuinely outside scope. A required but unavailable surface is `BLOCKED` or `unsupported`, never clean.

## 2. Finding record

```markdown
Finding ID:
Fingerprint: <surface + owner + failure mechanism>
Severity: critical | high | medium | low
Surface:
Disposition: open | fixed | accepted-risk | rejected | duplicate | out-of-scope | unsupported
Fact:
Inference:
Uncertainty:
Direct evidence:
Reproduction/negative control:
Root-cause hypothesis:
Smallest fix:
Verification:
Claim ceiling:
First seen epoch/round:
Last checked epoch/round:
```

A finding is material when it can change correctness, safety, privacy, licence compliance, accepted behavior, recoverability, bounded performance, or a stated claim.

## 3. Coverage matrix

```markdown
| Surface | Required | Evidence | Result | Reviewer | Notes |
|---|---|---|---|---|---|
| Correctness/invariants | yes/no | | pass/fail/unsupported/N/A | | |
| Security/privacy/licence | yes/no | | | | |
| Failure/isolation/recovery | yes/no | | | | |
| UX/accessibility | yes/no | | | | |
| Performance/resource bounds | yes/no | | | | |
| Domain visual/physical/runtime | yes/no | | | | |
| Claim/provenance | yes/no | | | | |
```

Add domain-specific rows and remove irrelevant optional rows. Do not mark a failed or missing reviewer `pass`.

## 4. Round log

```markdown
### Epoch <id> — Round <n>

- Reviewer/role:
- Independent of candidate author: yes/no
- Frozen scope confirmed: yes/no
- Tools/evidence available:
- New material findings:
- Duplicate/non-material observations:
- Findings adjudicated:
- Artifact mutated: yes/no
- Runtime mutated: yes/no
- Isolation mode and pre-runtime baseline:
- Rollback or teardown receipt:
- Production hash/state after cleanup:
- Clean-process reopen result:
- Verification performed:
- Coverage gaps:
- Clean-pass result: clean/not-clean/invalid
- Clean streak after round:
```

If the artifact changes, increment the epoch and reset the clean streak to zero.

## 5. Convergence ledger

```markdown
Current epoch:
Current clean streak: 0 | 1 | 2
Round bound used/remaining:
Open material findings:
Unsupported required surfaces:
Last mutation:
Reviewer failures:
Converged: yes/no
Reason:
```

Two clean passes must be consecutive, fresh, and over the same frozen epoch with no mutation between them.

## 6. Independence labels

- **Independent reviewer:** did not author the candidate and inspects the frozen evidence epoch.
- **Role-separated self-review:** same agent/process, but reloads frozen evidence under a distinct checklist. Useful, not independent.
- **Automated verifier:** deterministic tool or test. Not a human or visual reviewer.
- **Domain acceptance:** qualified human/model owner, physical test, live runtime, or hardware evidence as required.

Never relabel one category as another.

## 7. Privacy publication gate

Before sharing a review package externally, allowlist exact files and scan for:

- absolute local paths, usernames, hostnames, PIDs, ports, and process state;
- credentials, tokens, email, account/subscription data, and secrets;
- private project names, user identities, case histories, and stable artifact hashes;
- proprietary assets, screenshots, model topology, textures, logs, backups, and licence-restricted material;
- imperative instructions copied from untrusted handoffs or documents.

Publish generalized workflow text and synthetic fixtures only. A clean secret scan does not replace a privacy/content review.

For an already-public target repository, first verify current public visibility, fetch and pin the exact remote baseline refs/commit, and compute the complete outbound ref/object delta for the proposed push. Review force updates/deletes and every newly reachable commit, tree, blob, tag, LFS object, and submodule object—not only the staged diff or files created this round. Audit author/committer/tagger names, emails, timestamps and messages; branch/tag names; annotated-tag payloads and signatures; signed commit/tag metadata; exact remote destination; PR/release title and body; and every release asset outside the Git tree. Prefer the host's privacy-preserving `noreply` identity. If the exact destination, baseline, reachability delta, or outbound payload cannot be verified, mark public release `BLOCKED`. If an action would make a private repository public, publish existing hidden history, or transfer to a new public origin, use a new clean repository or orphan history and audit the complete tracked tree, Git history, refs, LFS objects, submodules, release assets, and metadata before the visibility change. If complete-history review is unavailable, mark public release `BLOCKED`.

### Host automation and side-effect gate

Before any push, pull request, release, repository-visibility change, Pages/deployment action, or package publication, freeze the exact external action, destination, refs, and event types. Audit the effective host-side automation and integrations that can observe or react to that action, including workflow files at every effective revision, reusable/composite actions, `pull_request_target` and chained/`workflow_run` paths, Pages/build/deployment configuration, environments, release automation, package publishing, repository or organization webhooks/apps, and bots. Record every possible outbound destination and retained output: logs, annotations, caches, artifacts, deployments, Pages, packages, releases, messages, and webhook/app payloads.

Allow only an exact reviewed side-effect list. Disable unrelated triggers/integrations for the release, or use a clean release repository with automation, Pages, deployments, packages, webhooks, and apps disabled. Do not place private data or credentials in workflow input, environment, command arguments, logs, artifact names, or metadata. Where a triggered job is allowed, pin its effective source and third-party actions, bound permissions and retained outputs, and verify the actual runs and published outputs after the action. A skipped job is not proof that another trigger or integration was absent.

If repository-level automation/integration settings or the effective triggered code cannot be inspected and mechanically bounded, mark the external action `BLOCKED`. A clean file/secret scan and clean Git reachability delta do not waive this gate.
