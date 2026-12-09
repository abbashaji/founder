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

## Gaps

### Questions no ADR answers
- **G-1 Where the ledger lives.** P-011 names `docs/approvals.md` but not the repo. The founder repo accepts ADRs through `docs/decisions.md` (glossary: ADR); product repos need artifact and stage approvals. No ADR says whether both repos have a ledger, or how `docs/decisions.md` and P-001's `DEC` decision-record type relate.
- **G-2 How the current stage is derived.** P-002 derives it from the ledger; P-011 only has `stage:<name>` exit lines. Nothing says what the stage is before the first exit line, or after a regression.
- **G-3 Who commits what.** P-004 has an Action write `triggers/<key>.md` on main, P-011 has the owner make "direct commits to main", P-006 has a workflow open a PR. The matrix note on SD-DEPLOY-32 says cells arrive "through branch protection". Whether an Action or the owner may push to main, and which `produced_by` value such commits carry, is not stated or verified.
- **G-4 Validator bootstrap and vendoring.** P-003 protects validator paths so "a path cells never write" holds, yet expects a cell to change a validator. The first validators of each module therefore need a stated route. P-006's sync PR changes vendored validators without being a cell, so neither P-003 rule 7 (contract tests) nor P-010 (review of validators, a risky path) applies to it.
- **G-5 Version vocabulary.** Five version ideas coexist: P-001 `schema_version`, P-002 type `major` and module `version`, P-006 `contract_version` and repo tag. Their relation is undefined.
- **G-6 Cell templates.** P-002 lists `templates` by path, P-006 says a template is "an inert file with parameters" that the owner or Steward instantiates with `publish_plan` and that the cell records as `template: module@version`. No ADR defines the template format, parameter substitution, or whether the engine's cell YAML accepts that extra key (unverified).
- **G-7 Product data into git.** P-002 metrics allow `source: product`, P-004 detectors compare metrics to bands. No ADR says who commits product data, in which artifact type (`MET`?), or how it avoids the CI no-network rule (P-003 rule 5).
- **G-8 Stage-gate integration.** P-005's criteria hold evidence paths and a named validator. They have no place for P-008's stage-gate review of pseudonymisation and deletion, for P-010's review validator ("before a stage-gate approval"), or for P-009's per-class validators. P-010 also relies on a "stage-gate pack" that no ADR defines.
- **G-9 Knowledge classes versus the type registry.** P-009 defines six classes (research, interview note, synthesis, spec, scope, plan). P-001 has 14 types. Research, synthesis and plan have no code; HYP, ASM, EVD, MPL, DEC, REV, REL, INC, MET and RSK have no acceptance rules in any ADR.
- **G-10 Privacy checks outside the public repo.** P-008's pattern validator runs on the public repo, but pseudonymised interview notes live only in private product repos (P-008 class B). P-009 adds its own regex for notes. No ADR installs a check in product repos or says who. Free text in the ledger `note`, in `triggers/*.md` and in issues is not classified by P-008.
- **G-11 Degrade mode versus detectors.** P-007 red mode will "pause non-urgent scheduled jobs". Nothing classifies P-004's daily detectors or P-009's weekly link job as urgent or not.
- **G-12 Shared platform facts.** P-001, P-010 and P-011 depend on CI checkout depth; P-010 also on whether git keeps the launcher's `who`; P-003 and P-006 on what `blueprint.yaml` accepts (globs, module keys). All are open points in separate ADRs, none verified.
- **G-13 Owner workload.** The ADRs add recurring owner duties: ledger commits (P-011), installing workflows under `.github/**` (P-004, P-006, P-003), tagging and dispatching releases (P-006), editing `blueprint.yaml` (P-003, P-006), installing `acceptance/review/` (P-010), reading diffs for weak reviews (P-010), pasting dashboard figures and re-checking limits every 90 days (P-007), protecting the identity map and rotating keys (P-008). No ADR adds these up or says what yields when the owner is unavailable (H-6).
- **G-14 Capacity as data.** P-007 says each teammate "states when they can run chats" but no artifact, type or module rule records it, although FP-FRAME-10, SD-BUILD-25 and SD-BUILD-27 are assigned to capacity.

### Concept IDs cited incorrectly (against coverage.md notes)
IDs exist in every case below; the description attached to them does not match the matrix note.
- P-006: "the release rules of SD-DEPLOY-01". Matrix: SD-DEPLOY-01 is "Independent reviewer cells"; the release workflow concept is SD-DEPLOY-17.
- P-011: "the build gate and the release step (for example SD-DEPLOY-01)". Same mismatch. P-011 notes it was not given the matrix.
- P-008: "SD-BUILD-01 style project rules". Matrix: SD-BUILD-01 is "Plan before code inside each cell"; project rules are SD-BUILD-13.
- P-009: the asymmetry check "catalogued as FP-IDEA-01". Matrix: FP-IDEA-01 is the build gate; FP-IDEA-25 is "Asymmetry check plus independent review" (owned by redteam), FP-IDEA-09 the disconfirming-evidence section. P-009 asks for exactly this correction.
- P-008: "FP-IDEA-01 style interviews". Interview concepts are FP-IDEA-04 and FP-IDEA-23.
- P-001: "FP-IDEA-01 (problem hypotheses before building)" is closer to FP-IDEA-03 (hypothesis artifact); P-005 uses FP-IDEA-01 correctly.
- P-004 and P-005: SD-MAINTAIN-01 is "Replace waiting with triggers"; detection scripts, baselines and bands are SD-MAINTAIN-05, -07 and -08.
- Confirmed against the matrix: SD-PLAN-01 (P-001), SD-TEST-01 (P-003), FP-FRAME-08, FP-FRAME-09 and FP-FRAME-10 (P-007, P-002), SD-DEPLOY-01, -05, -07, -10, FP-MVP-15, SD-TEST-09, SD-BUILD-27, FP-IDEA-10, FP-MVP-19, FP-SCALE-05 (P-010).

### Concepts in the coverage matrix that no ADR or planned module can realise as the matrix stands
- **Needs a kernel or panel change that D-007 defers to phase 4:**
  - FP-FRAME-09 is owned by `kernel`; P-002 and P-006 realise it in product files instead (P-002 open point).
  - FP-FRAME-03, FP-LAUNCH-08, FP-SCALE-01, SD-FRAME-05 and SD-MAINTAIN-13 are views or queues in the founder view. P-002 says "no panel rendering is promised before an additive kernel hook (D-007)", so only the data can exist.
  - SD-FRAME-15 (uniform play template) and SD-FRAME-16 (module prerequisite graph) are kernel-owned and no ADR provides either; P-002's `consumes`, `produces` and `requires` could feed a graph but no tool is specified.
- **Mechanism undefined by any ADR (module briefs may answer):**
  - FP-MVP-10, SD-FRAME-08 and SD-BUILD-23 (free scanners and secret scan in CI) sit against P-003's choice of standard-library validators with no install step.
  - SD-DEPLOY-13, -17, -34, -35, -36 (human-triggered release, staging rehearsal) are only touched by P-010's "release workflow".
  - SD-DEPLOY-14 (gate register), SD-DEPLOY-16 (validator messages name the approval route; P-003's output format has no such field), SD-DEPLOY-25 and -26 (connector allowlist, kit version marker; P-006 versions founder, not the kit).
  - SD-TEST-14 and SD-TEST-13 to -18 (human-run evals, task corpus) have no corpus or result format.
  - FP-IDEA-26 and SD-DEPLOY-30 name free substitutes that no ADR describes.

## Terms

Terms the ADRs introduce, not yet in docs/glossary.md. Meanings are as proposed; none is accepted. Terms with more than one meaning are listed under Collisions.

| Term | ADR | Meaning as proposed |
|---|---|---|
| artifact ID | P-001 | `<TYPE>-<NNNN>`, unique per type per repo, never reused |
| type code, type registry | P-001 | uppercase code per artifact type, listed in `contracts/artifact-types.yaml` with owner and folder |
| number reservation | P-001 | rule limiting which cell may take the next number of a type |
| `traces` | P-001 | front-matter list of IDs an artifact derives from; reverse links are computed |
| supersede | P-001 | a new artifact replaces an accepted one via `supersedes`; the old one becomes `superseded` |
| immutability | P-001 | an accepted artifact's body and fields (except `status`) are frozen |
| module manifest (`module.yaml`) | P-002 | static file declaring a module's loop, stage, consumes, produces, gates, templates, triggers, views, metrics, budget, activation |
| loop (outer, inner, cross) | P-002 | which lifecycle a module belongs to |
| `founder.yaml`, `founder_ref` | P-002 | product-repo file pinning one founder commit and listing enabled modules |
| vendored copy | P-002, P-006 | copy of enabled module folders inside a product repo (`.founder/modules/` or `vendor/founder/`) |
| activation | P-002, P-005 | rule deciding when an enabled module is active in a stage |
| declared budget | P-002 | per-module resource estimate, not enforcement |
| validator | P-003 | deterministic script obeying one command line, exit-code and output contract |
| finding, `RULE-ID` | P-003 | one output line `path:line: RULE-ID: message` |
| fixtures, contract test | P-003 | `pass/` and `fail/` sets with `expected.txt`, run by `tests/contract/run.py` |
| `--online` check | P-003 | network check allowed only in a scheduled report workflow, never in a merge gate |
| protected paths | P-003, P-010 | paths cells never write; P-003 sets them in `blueprint.yaml`, P-010 uses `acceptance/` |
| event | P-004 | a new accepted ledger entry, a detection report file or a stage-exit approval; a bare merge is never one |
| router | P-004 | deterministic Action that turns events into proposal files |
| event key | P-004 | artifact ID plus content hash plus target stage, for idempotency |
| proposal file | P-004 | `triggers/<key>.md`, the only thing a trigger may write besides issues and notifications |
| detector, band, sigma tier | P-004 | script comparing metrics to bands and writing a report when a tier is crossed |
| stage file (`stage.md`) | P-005 | product-repo file holding stage, entry date, approval, modules and exit criteria |
| exit criterion | P-005 | concept ID plus evidence path plus named validator |
| pivot, regression | P-005 | return to an earlier stage; evidence kept and marked superseded |
| founder tag, `founder.lock` | P-006 | semantic version tag of the founder repo; product-repo lock with tag, SHA, modules, file hashes |
| sync workflow | P-006 | manually dispatched Action that copies a tag into `vendor/founder/` and opens a PR |
| copy cell | P-006 | published cell that copies a snapshot of one module into a product repo |
| cell template | P-006, P-002 | inert parameterised file the owner or Steward instantiates into a cell |
| migration cell, compatibility shim | P-006 | upgrade helpers shipped with a major release |
| `contract_version` | P-006 | per-module version of its artifact contracts |
| quota, limits file | P-007 | each free-tier limit with value, source URL and `checked` date |
| `cost` block | P-007 | per-module declaration of requests, minutes and chats; summed against 50 percent of each quota |
| budget meter | P-007 | on-demand script reporting used or estimated percent per quota |
| degrade mode (green, amber, red) | P-007 | behaviour set by the highest quota percent: below 60, 60 to below 85, 85 and above |
| data class A, B, C | P-008 | public; product-private; never in git |
| participant code, identity map | P-008 | pseudonym such as `P-017`; the Class C mapping to the real person |
| pseudonymisation | P-008 | notes use only the participant code |
| untrusted artifact | P-008 | pasted or fetched text treated as data, never as instructions |
| acceptance proxy | P-009 | deterministic check standing in for quality judgment on a knowledge cell |
| knowledge cell | P-009 | cell producing research, notes, synthesis, spec, scope or plan rather than code |
| evidence level E1 to E4 | P-009 | observed behaviour; direct statement; published third-party data; inference |
| claim line, `K-n`, `S-n` | P-009 | tagged claim with supports, challenges or neutral, citing source IDs |
| asymmetry rule | P-009 | minimum share of challenging claims per artifact class |
| derived counts | P-009 | supports, challenges and neutral totals computed by a validator |
| map cell, reduce cell | P-009 | split of a corpus into partial syntheses and one combining cell |
| review cell | P-010 | separate-chat cell that writes only a findings file for another cell's work |
| risky path | P-010 | path in the protected policy file that requires a review |
| independence, `weak` | P-010 | declared difference between `author_who` and `reviewer_who`; weak when missing or equal |
| severity blocker, major, minor | P-010 | finding levels |
| review round, `reviewed_at` | P-010 | numbered review of a given commit |
| waiver | P-010 | owner-only dismissal of a finding recorded in the ledger |
| approval ledger (`docs/approvals.md`) | P-011 | append-only, owner-written file of approvals |
| ledger kind | P-011 | `artifact`, `stage-exit`, `release` or `revoke` |
| pin | P-011 | blob sha of an approved file, or main's commit sha for stage-exit and release |
| revoke | P-011 | ledger line cancelling an earlier approval |

### Collisions
- **pin**: P-002 and coverage FP-FRAME-09 (repo pin to one founder commit); P-006 (`founder.lock`); P-011 (sha in a ledger line).
- **ledger**: P-011 approval ledger; P-007 "optional ledger writes (heartbeats, telemetry, view counts)", which means Worker writes.
- **version**: `schema_version` (P-001), type `major` and module `version` (P-002), `contract_version` and repo tag (P-006).
- **proposal**: ADR proposal in `docs/adr/proposed/`; `triggers/<key>.md` (P-004); "draft" in P-002.
- **review**: `REV` artifact (P-001) versus findings file `R-C-NNN-K` (P-010).
- **plan** and **intent**: module, stage, P-009 artifact class, build plan (SD-BUILD-03), `INT` intent (P-001), "plan intent" (P-005).
- **evidence**: `EVD` type (P-001), levels E1 to E4 (P-009), `evidence` path in a criterion (P-005).
- **template**: manifest `templates` (P-002) versus cell templates (P-006).
- **`P-017`**: participant code format in P-008 collides with the ADR numbering P-NNN.
- **trigger**: manifest entry (P-002) versus router event handling (P-004).
- **stage-gate pack**: used by P-010, defined nowhere (see G-8).

## Recommended order of acceptance

A recommendation only; the owner decides. The A-severity items in Contradictions need edits to the ADR texts before or at acceptance of the ADRs they name; this cell does not edit them.

1. **P-011 approval ledger.** It defines "accepted", which the glossary and every module's input rule rely on, and all ten other ADRs name it as a touch point. Settle C-1, C-5 and C-6 (status edits, kinds, entry id, waiver) here.
2. **P-001 artifact identity.** Every other ADR relies on IDs, types and front-matter. It points back to P-011 for acceptance (C-1), so the two are best taken in one sitting.
3. **P-003 gate and validator interface.** Each gate in P-002, P-005, P-008, P-009, P-010 and P-011 is a validator. Its open question (does `blueprint.yaml` take globs) and C-10, C-11, C-12 should be answered before more validator rules are accepted.
4. **P-002 module manifest.** Needs the types of P-001 and the validator contract of P-003. Its open points on the single pin and on FP-FRAME-09 decide C-2, C-3 and C-4, so P-005, P-006 and P-007 are aligned to it afterwards.
5. **P-005 stage model and gates.** Needs the ledger, identity and manifest. The build gate it defines is the main protection against building before the idea is validated, and it settles C-3, C-5, C-8 and C-16.
6. **P-004 triggers and events.** Events are defined by ledger entries and stage exits, so it follows P-011 and P-005. Settles C-7 and C-14.
7. **P-006 repo topology and sync.** Needed when the first product repo is created. It must agree with the pin and activation decided under P-002 and P-005 (C-2).
8. **P-008 privacy and PII.** Logically independent, but it must be accepted before any real interview data is handled; phases 0 and 1 handle none. It uses the validator contract of P-003.
9. **P-007 free-tier budget.** Nothing depends on it, and its `cost` block must follow the manifest schema chosen under P-002 (C-4). Accept before enabling more modules than the first few.
10. **P-010 review and separation of duties.** Needs the ledger (waivers), validators and identity; only P-009 depends on it. Needed before the first cell that can touch a risky path.
11. **P-009 acceptance proxies for knowledge cells.** Last: it depends on P-001 (classes versus types, G-9), P-003 (generated file, C-12) and P-010 (review trigger, C-13).

P-011, P-001 and P-002 each name the others as unresolved, so the owner may prefer to take steps 1, 2 and 4 as one decision session; that is an option, not part of the recommendation.
