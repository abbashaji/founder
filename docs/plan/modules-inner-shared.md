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
