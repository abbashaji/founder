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
