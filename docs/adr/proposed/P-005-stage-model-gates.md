# P-005: Stage model and stage gates

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
A product moves through Idea, MVP, Launch and Scale (outer loop, slow, evidence-driven). Inside MVP, Launch and Scale the SDLC loop runs once per change (`docs/architecture.md`). Three things must be decided: where the current stage lives, what lets a product leave it, and how the two loops exchange scope and evidence.

The forcing concept is validation before building, for example FP-IDEA-01 (a real problem must be evidenced before a solution is built) and its counterpart SD-MAINTAIN-01 (production signals write the next intent). Constraints: H-6 (the owner approves stage exits; a merge is not approval), H-3 (state lives in git, not in a chat) and H-1 (no paid service). The kernel is unchanged in phases 0 to 3 (D-007), so a gate cannot be a new claim-time rule yet.

## Options
1. **Derived stage.** No stage file; a script infers the stage from which artifacts exist. Zero upkeep, but the owner's judgment is invisible and a half-finished artifact can silently advance the product, which breaks H-6.
2. **Stage file with evidence links in the product repo.** One artifact states the stage, criteria and evidence; a validator checks it. Small, auditable in git, needs the approval ledger of P-011.
3. **Issue labels or a project board.** Easy to read, but outside git, so it fails H-3 and cannot be validated in CI.
4. **Claim-time refusal in the kernel.** The strongest gate, but it changes the kernel before phase 4 and is rejected by D-007.

## Decision
Option 2, with the build gate enforced inside cell acceptance commands (Option 4 deferred to phase 4 as an additive, off-by-default hook).

**Stage file.** `stage.md` at the root of each product repo, with front-matter: `stage` (idea, mvp, launch or scale), `entered` (date), `approval` (ledger entry id from P-011), `modules` (active module list) and `criteria`. Each criterion has `id`, `concept` (a concept ID), `evidence` (repo-relative path to an artifact) and `check` (a named validator). A validator fails if the path is missing, the artifact is not accepted in the ledger, or the concept ID is absent from the coverage matrix.

**Build gate.** Every implementation cell template for stage N includes an acceptance command that runs the stage-gate validator for stage N-1. It fails unless all exit criteria of the previous stage pass and the ledger holds an owner approval. So an MVP implementation cell cannot merge until Idea evidence is accepted, with no kernel change. The owner or Steward also does not publish such cells early (the glossary definition). Claiming is not blocked until phase 4.

**Module activation.** The `modules` list is part of `stage.md`. Idea activates idea, plan, redteam, trace and capacity. MVP adds design, build, test and metrics. Launch adds deploy and maintain. Scale adds the scale module. Modules are added by advancing a stage and are not removed on advance.

**Who changes the stage.** Only the owner advances or regresses a stage, by committing a `stage.md` change that cites a ledger entry whose evidence hash matches the current evidence. A cell may draft the change but never record the approval.

**Pivots.** A pivot is a regression: `stage` returns to the earlier stage, the reason is recorded in the ledger, and prior evidence is kept but marked superseded, never deleted. Evidence is tagged with the hypothesis it supports, so a pivot flags exactly the criteria it invalidates.

**Loop interaction.** Scope enters the SDLC loop only as an accepted plan intent tagged with the current stage; build cells reference an intent id. Metrics and incidents return as new intent files written by deterministic detectors, with a link to their source. They only propose; the owner decides whether a stage regresses.

## Consequences
Easier: the stage and its proof are one reviewable file, and cold-start chats read it first. Harder: every exit needs evidence artifacts, and the ledger must exist before gates work. Not possible until phase 4: refusing a claim up front, so a chat may start an early cell and fail only at merge. Free-tier cost: one script of seconds per CI job, no Worker call, no KV use.

## Open points
- Owner: may a stage be advanced with a recorded waiver for one criterion, or must all pass? (Touches P-011.)
- Owner: is Scale a stage with its own module in phase 3, or an extension of Launch?
- Concept IDs above were not checked against the catalogue in this cell; the consistency review must confirm them.
- Touches P-001 and P-002 (artifact front-matter) and P-011 (approval ledger).
