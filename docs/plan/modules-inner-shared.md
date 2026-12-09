# Module briefs: inner loop and shared services

Cell C-017. Input to the wave 2 contract cells. Every line below is a proposal and is **pending until its ADR is accepted**. Nothing here decides anything; the owner decides through the approval ledger (P-011).

How to read a brief:
- Concept IDs are the SD- and FP- IDs of docs/concepts/coverage.md. Where the matrix marks a concept `gap` the brief says so and names the free substitute.
- P-numbers are the proposed ADRs P-001 to P-011 (P-001 artifact identity, P-002 module manifest, P-003 validators, P-004 triggers, P-005 stage model, P-006 topology and sync, P-007 free-tier budget, P-008 privacy, P-009 knowledge-cell proxies, P-010 review and separation of duties, P-011 approval ledger).
- The wave 1 review (docs/adr/review-wave1.md) lists contradictions between those ADRs (C-1 to C-16). A brief that depends on an unresolved point says so; none of them is resolved here.
- Cost figures are estimates for the P-007 `cost` block. Provider limits are unverified (H-5) and must be re-checked before use.
- Common limits that hold for every module: chats have no shell and no browser; no model API exists in CI; cells write only inside `allowed_paths`; a merge is not human approval; accepted means a ledger line (P-011).

## Module: plan

Purpose: Capture intent as a version-controlled artifact that the next stage can act on, from any of three entry routes, without assuming headcount.
Consumes: Owner conversation or notes (free chat), detector proposals from maintain and metrics (P-004), the current stage file and its exit criteria (P-005), domain knowledge files.
Produces: Intent artifacts (type INT, P-001) in the intent folder of the product repo, an intake template, a planning-chat prompt file, and a stage-map artifact with owners and handoffs.
Gate: Machine-checkable: an intent validator (P-003) checks front-matter, required sections (scope, users, constraints) and that traces resolve. Human judgment, explicit: the owner reads the intent before it is committed and approves it with a ledger line pinned to the file's blob sha (P-011); a merged intent is only `proposed`.
Playbook controls realised: SD-FRAME-01, SD-FRAME-03, SD-FRAME-17, SD-PLAN-01, SD-PLAN-02, SD-PLAN-03, SD-PLAN-04, SD-PLAN-05, SD-PLAN-07, SD-PLAN-08, SD-PLAN-09, FP-FRAME-01, FP-FRAME-02, FP-FRAME-04, FP-FRAME-11. SD-PLAN-06 stays with the kernel (cell commit via the connector).
Depends on: P-001, P-002, P-003, P-005, P-011. P-004 for intents written by detectors; the conflict C-7 (who may write an intent file) is open.
First cells: Intent template and intake format; Intent validator with fixtures; Planning-chat prompt and policy files; Stage-map artifact template with owners and handoffs; Manual-first walkthrough on the toy example.
Free cost: No Worker requests. Validator runs in the cell's CI job, estimated under 1 Actions minute per intent. One owner chat per intent. Triggers come later (SD-FRAME-17: manual first).

## Module: design

Purpose: Turn an accepted intent into a requirements and design spec with the policies applied while the spec is written.
Consumes: An accepted intent (INT), policy files with their versions, the architecture context artifact, earlier accepted specs.
Produces: Spec artifacts with a concerns table (owner and answer per concern), policy versions recorded in the spec, architecture decision records written as artifacts, a spec prompt template and a review checklist.
Gate: Machine-checkable: a spec validator checks the concerns table is complete (owner and answer per row), the policy version line matches the files in the repo, and traces point to an accepted intent. Human judgment, explicit: the owner approves the spec in the ledger (P-011); an agent cell never decides an architecture choice, it records the owner's decision.
Playbook controls realised: SD-FRAME-07, SD-DESIGN-01, SD-DESIGN-02, SD-DESIGN-03, SD-DESIGN-05, SD-DESIGN-06, SD-DESIGN-07, SD-DESIGN-08, SD-DESIGN-11, FP-MVP-06, FP-MVP-12, FP-LAUNCH-07. SD-DESIGN-04 is a gap (design tool is paid); free substitute is describing the mock in chat and committing the description.
Depends on: P-001, P-002, P-003, P-005, P-010, P-011. P-009 applies because a spec is a knowledge artifact; the conflict C-13 (when a review is required for specs) is open.
First cells: Spec artifact template with concerns table; Spec validator with fixtures; Policy files with versions and read-list rule; Spec prompt template and review checklist; Trigger test: accepted intent prepares a spec proposal; Retroactive ADR cell template.
Free cost: No Worker requests. About 1 Actions minute per spec for validation (estimate). One chat per spec plus one review chat for risky specs (P-010). The trigger (SD-DESIGN-06) prepares a proposal file only; a human starts the chat.

## Module: build

Purpose: Plan and implement changes inside cells, with project rules, policies and guardrails kept as files that every cell reads.
Consumes: An accepted spec (design), the rules file, policy files, the cell text with its read list and allowed paths, a build plan artifact.
Produces: Build plan artifacts, a short project rules file with a size validator, policy files with named owners and one validator each, a debt log, per-cell know notes, and the code a cell commits.
Gate: Machine-checkable: acceptance commands of the cell, the plan-versus-diff validator (SD-BUILD-06), the rules-file size validator, the secret scan and path rules in CI. Human judgment, explicit: an accepted plan is approved by the owner in the ledger before implementation cells are published (SD-BUILD-07, P-011); risky paths need a separate review cell (P-010) and the owner decides any waiver.
Playbook controls realised: SD-BUILD-01, SD-BUILD-02, SD-BUILD-03, SD-BUILD-04, SD-BUILD-05, SD-BUILD-06, SD-BUILD-07, SD-BUILD-10, SD-BUILD-11, SD-BUILD-12, SD-BUILD-13, SD-BUILD-14, SD-BUILD-15, SD-BUILD-16, SD-BUILD-18, SD-BUILD-19, SD-BUILD-20, SD-BUILD-21, SD-BUILD-23, SD-BUILD-24, FP-FRAME-05, FP-FRAME-07, FP-MVP-03, FP-MVP-04, FP-MVP-13.
Depends on: P-001, P-002, P-003, P-005, P-010, P-011. SD-BUILD-23 depends on the owner installing CI workflows, since cells cannot write `.github/**`.
First cells: Build plan artifact template and validator; Plan-versus-diff validator; Project rules file template with size validator; Policy file format with owner and validator pairing; Autonomy tiers by cell risk; Debt log template.
Free cost: No Worker requests. About 2 Actions minutes per cell for the added validators (estimate). No extra chat beyond the cell itself; plan review is one extra short chat for risky cells.

What build adds beyond the kernel: the kernel already provides cells, claim and lease, allowed paths, acceptance commands, the merge gate, know notes and unattended chat cells (SD-BUILD-10 is already true). Build adds only files and validators: the plan artifact and its check against the diff, the rules and policy files, the autonomy tiers, the debt log. It changes no kernel code.

## Module: test

Purpose: Give every cell a way to verify its own work, and regression-test the configuration that steers the agents.
Consumes: Cell acceptance commands, the rules file section of healthy commands, protected test and validator paths, incident artifacts (for regression tasks), the task corpus.
Produces: Acceptance wrappers that fail non-zero, a security checklist, scanner configuration for CI, a task corpus in the repo, a tracked eval pass-rate list, reviewer and verifier cell templates, regression tasks created from incidents.
Gate: Machine-checkable: acceptance green on the pull request, wrapper self-tests, scanner exit codes, corpus format validator. Human judgment, explicit: eval cells are run by humans in chats and the owner decides the manual eval gate (SD-TEST-16); the decision is a ledger line (P-011), not a chat message.
Playbook controls realised: SD-FRAME-04, SD-FRAME-08, SD-BUILD-26, SD-TEST-01, SD-TEST-02, SD-TEST-03, SD-TEST-04, SD-TEST-05, SD-TEST-06, SD-TEST-08, SD-TEST-09, SD-TEST-10, SD-TEST-13, SD-TEST-15, SD-TEST-16, SD-TEST-17, SD-MAINTAIN-15, FP-MVP-10. Gaps stated honestly: SD-TEST-07 (chats have no browser; free substitute is a manual owner check) and SD-TEST-14 (no model API in CI; free substitute is scheduled human-run evals).
Depends on: P-003, P-001, P-009, P-010, P-011. Free scanners need an owner-installed workflow and an answer to the open point on P-003's standard-library-only validators.
First cells: Acceptance wrapper library and self-tests; Security checklist and scanner workflow proposal for the owner to install; Task corpus format and validator; Eval-cell template and pass-rate list; Regression-task-from-incident template; Verifier cell template.
Free cost: No Worker requests. Scanners add an estimated 3 to 5 Actions minutes per pull request, to be measured. Eval cells cost one human-started chat per run, so their cadence is bounded by capacity.

What test adds beyond the kernel: the kernel already runs each acceptance command as its own job and refuses merges on failure (SD-TEST-01, SD-TEST-08, SD-TEST-10 exist today). Test adds the conventions and files around it: wrappers, scanners, the corpus, the independent verifier, and tests of the steering configuration (rules and policies) itself.

## Module: deploy

Purpose: Put independent review, a human-triggered release and a rehearsed rollback between a merged change and production.
Consumes: Merged cells and their review findings, the review policy file, the gate register, the security review artifact, the release workflow definition, the kit version marker.
Produces: Review cells and findings files, a gate register, a human-triggered release workflow proposal, a rollback rehearsal cell for staging, a deterministic triage script, release ledger entries.
Gate: Machine-checkable: every risky path has a review whose recorded commit equals the current content (P-010), the security review artifact exists for a release, the release workflow checks for a ledger `release` line pinned to the commit (P-011), the kit version marker matches. Human judgment, explicit: the owner triggers production release by hand and records the release approval in the ledger (P-011); a passing check never releases anything.
Playbook controls realised: SD-FRAME-06, SD-FRAME-11, SD-DEPLOY-01, SD-DEPLOY-02, SD-DEPLOY-03, SD-DEPLOY-05, SD-DEPLOY-06, SD-DEPLOY-07, SD-DEPLOY-08, SD-DEPLOY-09, SD-DEPLOY-10, SD-DEPLOY-14, SD-DEPLOY-15, SD-DEPLOY-16, SD-DEPLOY-17, SD-DEPLOY-18, SD-DEPLOY-19, SD-DEPLOY-21, SD-DEPLOY-22, SD-DEPLOY-24, SD-DEPLOY-25, SD-DEPLOY-26, SD-DEPLOY-27, SD-DEPLOY-31, SD-DEPLOY-32, SD-DEPLOY-33, SD-DEPLOY-34, SD-DEPLOY-35, SD-DEPLOY-36, SD-DEPLOY-37, SD-MAINTAIN-24, FP-MVP-11, FP-MVP-14, FP-MVP-15. Gaps: SD-DEPLOY-04 (managed review is paid; chat reviewers instead), SD-DEPLOY-13 (no pause-for-approval hook; human-triggered workflow instead), SD-DEPLOY-20, SD-DEPLOY-23 (not applicable to chat cells), SD-DEPLOY-30 (judgment steps stay cells).
Depends on: P-010, P-011, P-006, P-003, P-005, P-008. Open: P-006 and P-011 do not yet say who may trigger a release or whether an Action may write to main (G-3).
First cells: Review policy file and review template; Gate register and owner-only protected file list; Human-triggered release workflow proposal for the owner to install; Staging rollback rehearsal cell; Deterministic triage script and fixtures; Security review artifact template.
Free cost: No Worker requests. Release and rehearsal workflows are manual dispatch, an estimated 5 to 10 Actions minutes per release. One reviewer chat per risky cell, started by a different person or chat than the author where possible (P-010 records independence).

Production rule, stated plainly: agents never hold production credentials. Secrets never reach chats (SD-DEPLOY-24, SD-DEPLOY-33); chats have no shell and cells arrive only as pull requests. Production release always needs a human trigger: a manually dispatched workflow run by the owner, with the approval written by the owner in the ledger. Dev is free, staging is middle, production is human (SD-DEPLOY-35). No scheduled or event job may release to production.

## Module: maintain

Purpose: Detect drift and incidents deterministically and write the next intent, so that a human can start a response.
Consumes: Metric snapshots committed to the repo (from metrics), the bands configuration file, the approved runbook list, the incident log and lessons file, free monitoring output.
Produces: Detection scripts with a rolling baseline, a bands configuration, detection report files, incident intent artifacts (INT or INC, P-001), runbooks, an incident log, a lessons file, diagnosis and triage cell templates, band-tuning cells.
Gate: Machine-checkable: the detection script and bands file pass their validators and fixtures (P-003), every incident links to a source report, every runbook used is on the approved list. Human judgment, explicit: the owner triages the queue and approves any risky response cell (SD-MAINTAIN-24); the approval is a ledger line (P-011).
Playbook controls realised: SD-MAINTAIN-01, SD-MAINTAIN-03, SD-MAINTAIN-04, SD-MAINTAIN-05, SD-MAINTAIN-06, SD-MAINTAIN-07, SD-MAINTAIN-08, SD-MAINTAIN-09, SD-MAINTAIN-10, SD-MAINTAIN-12, SD-MAINTAIN-13, SD-MAINTAIN-14, SD-MAINTAIN-16, SD-MAINTAIN-19, SD-MAINTAIN-21, SD-MAINTAIN-22, SD-MAINTAIN-23, FP-SCALE-14. Gaps: SD-MAINTAIN-02, SD-MAINTAIN-11 (no person-free agent run), SD-MAINTAIN-20 (no Claude Tag; notification plus a prepared cell instead).
Depends on: P-004, P-001, P-003, P-005, P-007, P-011. Open: P-004 forbids triggers to create typed intents while P-005 expects detectors to write them (C-7).
First cells: Bands configuration format and validator; Detection script with rolling baseline and fixtures; Incident intent template and incident log; Approved runbook list and two example runbooks; Cron workflow proposal for the owner to install; Triage and diagnosis cell templates.
Free cost: No Worker requests. One scheduled Actions job per day, an estimated 1 to 2 minutes a day (about 30 to 60 minutes a month), counted against P-007. Under red degrade mode the job may be paused.

Honest limit: detection is deterministic and runs without a chat. Response is not automatic. A script finds a breach and writes a report, a proposal file or a notification; a human starts the chat that diagnoses or fixes it. No agent is invoked without a person, because chats cannot be started by a schedule here. Time from breach to a started chat therefore depends on the owner's or a teammate's availability, and the metrics module should report that wait (SD-MAINTAIN-17).

## Module: trace

Purpose: Link intent, spec, cell, review, release and incident so the audit trail can be followed in both directions.
Consumes: Artifact front-matter traces (P-001), the approval ledger (P-011), cell commits in git, review findings, release and incident artifacts.
Produces: A trace validator, computed reverse links, a source-of-truth declaration per artifact type, an owner approval ledger view and a trace report from intent to release.
Gate: Machine-checkable: every trace ID resolves, links exist in both directions once reverse links are computed, ledger lines are append-only and no `cell(C-` commit touched the ledger (P-011 rule 5), an accepted artifact traces only to accepted or superseded ones. Human judgment, explicit: none is decided by trace itself; it reports, and the owner's approvals live in the ledger (P-011).
Playbook controls realised: SD-FRAME-09, SD-FRAME-12, SD-FRAME-13, SD-FRAME-14, SD-FRAME-18, SD-FRAME-19, SD-PLAN-10, SD-DESIGN-09, SD-DESIGN-10. Founder concepts it supports: the build gate (FP-IDEA-01) and stage exit evidence (FP-IDEA-04, FP-SCALE-04), through the single `accepted` check that triggers and gates call.
Depends on: P-001, P-011, P-003, P-004, P-005. Open: C-1 (a `superseded` flip changes the blob sha, so the accepted check and the trace rule disagree) must be settled first.
First cells: Trace validator with fixtures; Accepted-state check library used by triggers and gates; Reverse-link report script; Source-of-truth declaration per artifact type; Ledger append-only check.
Free cost: No Worker requests. Validator and report run in CI, an estimated 1 Actions minute per pull request that touches artifacts. History checks need CI checkout depth (open point, unverified).

## Module: metrics

Purpose: Derive leading and lagging measures from git and from product data for stage gates and the founder view.
Consumes: Git history (commit times, cell commits, heals, reopens), CI and workflow logs, the approval ledger, committed product data snapshots, targets from measurement plans.
Produces: Derived metric files, a founder decision queue file, cycle-time and waiting-time reports, an evidence-versus-cell-count ratio, alarms as report files (not as cells), a tracked eval pass-rate list.
Gate: Machine-checkable: the same inputs give the same bytes out (P-003), a derived file matches a fresh computation, product data only enters through a committed snapshot artifact. Human judgment, explicit: metrics never decides a stage exit; the owner reads the figures and records the exit in the ledger (P-011).
Playbook controls realised: FP-FRAME-03, FP-FRAME-12, FP-IDEA-06, FP-IDEA-08, FP-SCALE-01, SD-FRAME-02, SD-FRAME-05, SD-PLAN-11, SD-PLAN-12, SD-DESIGN-12, SD-DESIGN-13, SD-BUILD-08, SD-BUILD-09, SD-BUILD-17, SD-BUILD-22, SD-BUILD-28, SD-BUILD-29, SD-TEST-11, SD-TEST-12, SD-TEST-18, SD-TEST-19, SD-DEPLOY-11, SD-DEPLOY-12, SD-DEPLOY-28, SD-DEPLOY-29, SD-DEPLOY-38, SD-DEPLOY-39, SD-MAINTAIN-17, SD-MAINTAIN-18. Rendering of the founder view and queue is not promised before a kernel hook (see Kernel changes).
Depends on: P-001, P-002, P-004, P-005, P-007, P-011. Open: G-7 (who commits product data and as which type) and G-1 (where the ledger lives).
First cells: Git-derived cycle-time script and fixtures; Founder-only decision queue file generator; Evidence-versus-cell ratio and zero-interview alarm; Product data snapshot artifact format; CI and workflow log summary script; Metrics definitions file with targets.
Free cost: No Worker requests. A scheduled or on-demand script, an estimated 1 Actions minute a day. A generated file needs a committer; chats have no shell, so an Action or the owner commits it (open, G-3).

## Module: capacity

Purpose: Track the free-tier budget and teammates' chat capacity, and size cells to fit.
Consumes: The limits file with checked dates (P-007), module cost blocks (P-002, P-007), teammates' stated availability, open and running cell counts, review load.
Produces: A capacity artifact per teammate (days and chats per week), a budget meter report, a cell-sizing guide, a concurrency bound tied to reviewers, an amber and red degrade-mode report.
Gate: Machine-checkable: summed module costs stay under 50 percent of each quota, every limit has a source URL and a `checked` date no older than 90 days, a capacity artifact exists for each named teammate. Human judgment, explicit: the owner confirms the limit figures pasted from provider dashboards and any decision to enable another module; both are ledger lines (P-011).
Playbook controls realised: FP-FRAME-10, SD-BUILD-25, SD-BUILD-27. Founder concepts it supports: the free-first rule and the cost blocks of P-007, so that every other brief's Free cost line can be summed.
Depends on: P-007, P-002, P-001, P-011. Open: G-14 (capacity as data has no artifact type yet), C-4 (two cost block shapes).
First cells: Limits file format and validator; Budget meter script; Capacity artifact type and template; Cell-sizing guide; Concurrency-versus-reviewers rule; Degrade-mode classification of scheduled jobs.
Free cost: No Worker requests. The meter runs on demand, a fraction of an Actions minute. The real cost is human: owner pastes dashboard figures about every 90 days (P-007).

## Module: redteam

Purpose: Provide structured adversarial review (devil's advocate, pre-mortem, competitor red team) that any other module can call on.
Consumes: The artifact under review, its traces, disconfirming evidence sections, metrics definitions, moat and competitor artifacts.
Produces: Red-team cell templates with required findings, review artifacts (REV, P-001), an asymmetry check result, red-team findings on measurement plans and moat narratives.
Gate: Machine-checkable: required sections present, the minimum count of findings, the asymmetry rule (minimum share of challenging claims) computed by a validator (P-009), every finding has a severity. Human judgment, explicit: whether to accept or waive a finding is the owner's alone, recorded as a waiver in the ledger (P-010, P-011); a red-team cell cannot waive its own finding.
Playbook controls realised: FP-IDEA-09, FP-IDEA-10, FP-IDEA-12, FP-IDEA-25, FP-MVP-19, FP-SCALE-05. It also serves the independence rules of SD-DEPLOY-10 for non-release reviews.
Depends on: P-009, P-010, P-001, P-003, P-011. Open: C-6 (no waiver kind in the ledger), C-9 (two review identity schemes), and P-009's wrong citation of FP-IDEA-01 for the asymmetry check (should be FP-IDEA-25).
First cells: Devil's advocate cell template; Pre-mortem cell template; Competitor red-team template; Asymmetry-check validator; Findings format with severity and owner response; Red-team on measurement plan template.
Free cost: No Worker requests. About 1 Actions minute per review for validation. One extra chat per review, started in a separate chat from the author (P-010 independence); weak independence is recorded, not hidden.

## Kernel changes

Every change to the panel kernel that any brief above implies. The kernel stays untouched in phases 0 to 3 (D-007). Each item is a proposal, **pending until its ADR is accepted**, **additive**, **opt-in** (off by default per repo), and not needed before phase 4.

- Build gate hook (phase 4). An optional check at publish or claim time that refuses build cells while the module or stage evidence is missing, calling the ledger check of the trace module. Implied by plan, design, build, deploy (FP-IDEA-01, SD-BUILD-07). Additive and opt-in.
- Founder view and queue rendering (phase 4). An optional panel view that reads the generated decision queue and metrics files. Implied by metrics and maintain (FP-FRAME-03, FP-LAUNCH-08, FP-SCALE-01, SD-FRAME-05, SD-MAINTAIN-13). Additive and opt-in; the data exists without it.
- Cell template key (phase 4). Optional `template: module@version` accepted in cell YAML and ignored when unset. Implied by every module's first cells (G-6). Additive and opt-in; whether the engine accepts extra keys is unverified.
- Path protection globs in `blueprint.yaml` (phase 4). Optional globs for module validator folders. Implied by test and build (SD-TEST-09, P-003). Additive and opt-in; the owner may instead use the existing `acceptance/**` rule and need no change.
- Launcher identity retained on the cell branch (phase 4). Optional record of which chat or person launched a cell, used for reviewer independence. Implied by deploy and redteam (P-010, SD-DEPLOY-10). Additive and opt-in; whether git already keeps it is unverified.
- Module prerequisite graph and play template (phase 4). An optional tool that reads module manifests. Implied by capacity and the manifest (SD-FRAME-15, SD-FRAME-16). Additive and opt-in.
- Concurrency hint at claim (phase 4). An optional warning when open cells exceed the reviewer bound. Implied by capacity (SD-BUILD-27). Additive and opt-in.

Not a kernel change, listed so nobody adds it: detection, triggers, release workflows and scanner workflows all run as owner-installed Actions or scripts in the product repo, not in the engine; no kernel code is needed for maintain, deploy or test beyond the items above.
