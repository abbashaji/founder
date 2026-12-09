# Wave 1 ADR consistency review

Cell C-015. Report only: nothing is decided here and the ADRs P-001 to P-011 are unedited. Each item names the owner decision it needs; the owner or a later proposal cell resolves it.

Scope and limits of this read:
- Read: P-001..P-011 (docs/adr/proposed/), docs/charter.md, docs/architecture.md, docs/concepts/coverage.md.
- Concept IDs were checked against the one-line notes in coverage.md only. The catalogues in docs/concepts/ were not part of this cell, so "does not match" below means "does not match the matrix note".
- Provider quotas, runner images and git or CI behaviour quoted by the ADRs were not verified here. They stay 'verify current limits' (H-5).
- Quotes are from the ADR text as committed on this branch.

Severity: **A** = the two ADRs cannot both be accepted as written. **B** = needs a joint edit, one reading can reconcile them. **C** = naming or wording mismatch.

## Contradictions

### C-1 (A) P-001 vs P-011: status edits versus a blob-sha approval
- P-001: "Once `accepted`, the body and all fields except `status` are frozen; the validator compares against main and rejects other changes."
- P-001: "`superseded` is set only by the commit that adds the superseding artifact."
- P-001: "an `accepted` artifact traces only to artifacts that are accepted or superseded."
- P-011: "An artifact is accepted iff a line exists whose pin equals the file's current blob sha on main and no later `revoke` names that subject and pin. Any edit after approval therefore voids it."
- Effect: flipping an accepted artifact to `superseded` edits the file, so its blob sha changes and P-011 no longer counts it as accepted. Whether `superseded` still satisfies P-001's trace rule is undefined. The order for the `accepted` flip is also unstated: a cell may write only `draft` or `proposed`, so the owner must edit the file first and pin the new blob afterwards.

### C-2 (A) P-002 vs P-006 (and P-005): where the pin, the active modules and the vendored copy live
- P-002: "The product repo holds `founder.yaml`" with `founder_ref: <full 40-character commit SHA>` and `modules: [idea, trace]`; "An owner-run script copies the enabled folders to `.founder/modules/` at that SHA; CI fails if the copy differs."
- P-006: "A product repo holds `founder.lock` (founder tag, commit SHA, active modules, SHA-256 of each vendored file). Module activation lives in `blueprint.yaml`, which cells cannot edit, so the owner edits it." Copy target: `vendor/founder/`, filled by "A manually dispatched GitHub Action in the product repo".
- P-005: "The `modules` list is part of `stage.md`."
- Approval of an upgrade: P-002 "Changing `founder_ref` needs recorded owner approval when any enabled module changes MAJOR"; P-006 "The owner dispatches the workflow with a tag; that dispatch is the approval." P-011 has no upgrade kind.
- Manifest keys: P-006 "Each module manifest declares its own `version` and `contract_version`"; P-002 "All keys below are required, empty lists are allowed, unknown keys fail" and has no `contract_version`.
- Effect: three files claim the active module list (`founder.yaml`, `blueprint.yaml` or `founder.lock`, `stage.md`), two directories claim the vendored copy, two pin formats (SHA versus tag plus SHA plus hashes), two copy mechanisms (script versus workflow PR) and two places an upgrade is approved.

### C-3 (A) P-002 vs P-005: activation rule and source of the current stage
- P-002: "An enabled module is active when the current stage is in `activation.stages` and each `requires` type has an accepted artifact. The stage is derived from the approval ledger (P-011), never written in `founder.yaml`."
- P-005: "`stage.md` at the root of each product repo, with front-matter: `stage` (idea, mvp, launch or scale)" and "Modules are added by advancing a stage and are not removed on advance."
- P-005: "Idea activates idea, plan, redteam, trace and capacity. MVP adds design, build, test and metrics. Launch adds deploy and maintain. Scale adds the scale module."
- Effect: (i) stage is derived from the ledger in P-002 but stored in `stage.md` in P-005; (ii) activation is a per-module manifest rule in P-002 but one per-stage list in P-005; (iii) under P-002 a module whose `activation.stages` is `[idea]` (the manifest example) goes inactive after the stage advances, under P-005 nothing is removed; (iv) P-005's lists name neither the `mvp` nor the `launch` module, both of which have MODULE lines in docs/architecture.md.

### C-4 (A) P-002 vs P-007: the budget block
- P-002 manifest: block `budget` with `actions_minutes_per_day`, `worker_requests_per_day`, `kv_reads_per_day`, `kv_writes_per_day`, `do_requests_per_day`, `chats_per_run`, `limits`; "unknown keys fail".
- P-007: "Every module manifest has a `cost` block with: `workers_requests_per_day`, `kv_reads_per_day`, `kv_writes_per_day`, `do_requests_per_day`, `actions_minutes_per_month`, `chats_per_week`."
- Effect: different block name, one key spelled differently (`worker_` versus `workers_`), minutes per day versus per month, chats per run versus per week. A manifest that satisfies P-007 fails P-002's unknown-key rule and the reverse. P-007's own open point says its block "must match whichever proposal defines manifests".

### C-5 (A) P-005 vs P-011: what a stage approval contains
- P-005: front-matter `approval` is a "ledger entry id from P-011"; the owner changes the stage by "committing a `stage.md` change that cites a ledger entry whose evidence hash matches the current evidence"; "A pivot is a regression: `stage` returns to the earlier stage, the reason is recorded in the ledger".
- P-011: line format "`YYYY-MM-DD | kind | subject | pin | note`"; "`kind` is `artifact`, `stage-exit`, `release` or `revoke`"; "`pin` is the git blob sha of the file (artifact) or the commit sha of main (stage-exit, release)."
- Effect: P-011 lines have no entry id; a stage-exit pin is a commit sha, not an evidence hash; there is no kind for a regression or pivot. P-005's open point on a waiver for one criterion has no kind either.

### C-6 (A) P-010 vs P-011: waivers and review checks in the ledger
- P-010: "Only the owner waives a finding, in the approval ledger. A reviewer or author cannot."
- P-010: "The ledger refuses to mark unreviewed risky work accepted."
- P-011: the four kinds above, and acceptance is only pin equality plus no later `revoke`; "Triggers and the build gate call that validator; they do not parse the file themselves."
- Effect: no waiver kind exists, the ledger is a text file and cannot refuse anything, and P-010's validator (under `acceptance/`) needs to read waivers from the ledger itself, which P-011 rule 4 routes through the trace-module validator.

### C-7 (B) P-004 vs P-005 (and P-001): who writes intent files
- P-004 context: "deterministic detection (bands, sigma tiers) that writes the next intent"; P-004 rule 4: "A trigger may create only: a proposal file under `triggers/`, an issue, and a notification. It may not publish cells, edit cells or approve anything."
- P-005: "Metrics and incidents return as new intent files written by deterministic detectors, with a link to their source."
- P-001: "`produced_by`: cell ID `C-NNN` or `owner`." There is no value for a script or Action.
- Effect: P-004's own context and decision disagree, and P-005 needs typed intent artifacts that P-004 forbids triggers to create.

### C-8 (B) P-001 vs P-005: `stage.md` is called an artifact but has no identity
- P-005 option 2: "One artifact states the stage, criteria and evidence; a validator checks it." Its front-matter is `stage`, `entered`, `approval`, `modules`, `criteria`, at the repo root.
- P-001: every artifact needs `id`, `type`, `module`, `title`, `status`, `traces`, `produced_by`, `schema_version`, `created`; path `artifacts/<module>/<type-lowercase>/<ID>-<slug>.md`; accepted artifacts are frozen.
- Effect: `stage.md` has no ID or registry type and is edited in place, which P-001 forbids for accepted artifacts.

### C-9 (B) P-001 vs P-010: review identity and location
- P-001 registry: `REV` review (deploy, redteam), path `artifacts/<module>/rev/REV-NNNN-slug.md`.
- P-010: "One file per review, `docs/reviews/R-C-NNN-K.md` (K counts rounds)".
- Effect: two ID schemes and two folders for the same thing.

### C-10 (B) P-003 vs P-010 (and P-002, P-006): where validators live and how they are protected
- P-003: "Validators live in `modules/<module>/validators/<name>.py`"; the owner adds `modules/*/validators/**` to "the protected paths in `blueprint.yaml` (a path cells never write, set only by the owner)"; "A cell that changes a validator is a separate, owner-published cell whose acceptance includes the contract tests."
- P-010: "The validator, policy and REVIEW.md live under `acceptance/`, which no cell can write (SD-TEST-09). The owner installs them."
- P-002 rule 4: every script named in `cmd` "stays inside the module folder". P-006 puts product copies in `vendor/founder/`, while P-003's paths assume `modules/` at the repo root.
- Effect: two protection mechanisms (blueprint globs versus the existing never-writable `acceptance/**`), and one validator that sits outside every module folder. P-003's own last quote is inconsistent: a protected path cannot be written by any cell, owner-published or not (see Gaps G-4).

### C-11 (B) P-003 vs P-001, P-010, P-011: checks that need git history
- P-003: "`python3 modules/<m>/validators/<name>.py [--root DIR] [--online] PATH...`" and "Same files in, same bytes out: no clock, no randomness, no locale-dependent sorting, no network." There is no base-ref input.
- P-001: "the validator compares against main and rejects other changes"; "The validator rejects duplicate IDs on main."
- P-011 rule 5: fails the pull request "if any commit subject starting `cell(C-` touched `docs/approvals.md`, and if a previous ledger line is changed or deleted."
- P-010: fails unless every risky file has a review "whose `reviewed_at` content equals the current content".
- Effect: these validators need history or a base commit that P-003's command line and determinism rule do not provide. All three also depend on CI history depth, which P-010 and P-011 mark unverified.

### C-12 (B) P-003 vs P-009: a validator that writes a file
- P-009: "A validator computes supports, challenges and neutral counts per artifact and per hypothesis across artifacts and writes them to a generated file. Hand-written counts are rejected."
- P-003: "Output. Plain text on stdout, at most 30 lines." Cell chats cannot run scripts (matrix note on SD-DEPLOY-22: "chats have no shell"), and P-009 does not say who commits the generated file. P-009 also has map cells writing "a partial synthesis with its counts", which reads as hand-written counts.

### C-13 (B) P-009 vs P-010: when a review cell is required
- P-009: "These go to a P-010 review cell for any artifact that feeds an owner decision, and to the owner at the stage gate."
- P-010 trigger: a protected file "lists risky paths. It covers at least auth, secrets, personal data, release workflows, validators and rules files." Its passes are goal and spec, security and data, consistency with decisions, adversarial.
- Effect: knowledge artifacts for stage exits, scope or specs match no P-010 trigger, and P-010's passes do not check evidence levels, source representativeness or paraphrase fidelity, which P-009 sends to review.

### C-14 (C) P-002 vs P-004: trigger vocabulary
- P-002 rule 5: "`on` is schedule, push or manual; `emits` is report or draft." Trigger scripts are module-local (`run: triggers/reminders.py`).
- P-004: an event is "exactly one of: a new accepted entry in the approval ledger; a detection report file written by a scheduled script; a stage-exit approval"; outputs are "a proposal file under `triggers/`, an issue, and a notification".
- Effect: `draft` versus `proposal`, no manifest value for issues or notifications, `manual` is not an event in P-004, and `triggers/` is module-local in P-002 but a repo-level output folder in P-004.

### C-15 (C) P-001 vs P-002: how a type is referenced
- P-002 rule 3: "Every `type` and `major` exists in the P-001 type list"; its example uses `type: intent`.
- P-001: front-matter `type` is "a registry code matching the ID prefix" (`INT`); the registry has no per-type major; `schema_version` is a per-artifact integer.
- Effect: names versus codes, and a major that does not exist yet. P-002's open points already flag the second.

### C-16 (B) P-005 vs coverage.md and architecture.md
- P-005 activates deploy and maintain only at Launch, metrics only at MVP, and names no `mvp` or `launch` module.
- coverage.md assigns FP-MVP-11, FP-MVP-14 and FP-MVP-15 (MVP concepts) to deploy, and FP-IDEA-06 and FP-IDEA-08 (Idea concepts) to metrics.
- Effect: modules that own concepts of a stage are inactive in that stage under P-005.

### Pairs checked with no direct conflict found
Checked by reading the two texts side by side for shared topics; not machine-verified. Soft overlaps are in Gaps and Terms.
P-001/P-007, P-001/P-008, P-001/P-009, P-002/P-008, P-002/P-009, P-002/P-010, P-003/P-004, P-003/P-005, P-003/P-007, P-003/P-008, P-004/P-006, P-004/P-007, P-004/P-008, P-004/P-009, P-004/P-010, P-004/P-011, P-005/P-007, P-005/P-008, P-005/P-009, P-005/P-010, P-006/P-007, P-006/P-008, P-006/P-009, P-006/P-010, P-007/P-008, P-007/P-009, P-007/P-010, P-007/P-011, P-008/P-009, P-008/P-010, P-008/P-011, P-009/P-011.
Pairs named in C-1 to C-16 are not repeated here (P-001/P-006 and P-002/P-011 appear only inside C-2 and C-3).
