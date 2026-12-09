# Architecture

## Two loops, not one chain
The two playbooks describe different clocks.

- **Outer loop, Founder lifecycle (slow, evidence-driven):** Idea, MVP, Launch, Scale. A stage ends when its exit evidence exists and the owner approves.
- **Inner loop, SDLC (fast, once per change):** Plan, Design, Build, Test, Deploy, Maintain. It runs many times inside MVP, Launch and Scale, and in miniature inside Idea for the prototype.

The outer loop decides what to build and whether. The inner loop builds it. Scope flows down; evidence and metrics flow up; Maintain writes the next intent.

## The artifact interface
Modules never call each other. A module reads accepted artifacts that other modules produced and writes its own. An artifact is a file in git with front-matter (identity, type, status, traces). Stage output is committed; the next stage begins by reading it. The chain of commits is the audit trail. Exact formats are decided in P-001, P-002 and P-011.

## Modules
A module is a folder: a manifest, validators, cell templates and a panel view. It is a contract, not a service. There is one Worker.

MODULE: kernel - the existing panel engine: cells, claim and lease, the merge gate, the Worker and the panel shell; kept minimal.
MODULE: idea - validates that a real problem exists before building: hypotheses, assumptions, discovery, competitor and market evidence, solution concept.
MODULE: mvp - turns a validated problem into a scoped first product and gathers product-market-fit evidence with a pre-registered measurement plan.
MODULE: launch - makes growth repeatable and operations founder-independent: unit economics, hardening, compliance, processes.
MODULE: scale - builds the durable business: go-to-market, enterprise readiness, moat from domain knowledge, data and integrations.
MODULE: plan - captures intent as a version-controlled artifact the next stage can act on.
MODULE: design - turns accepted intent into a requirements and design spec with policy applied while writing.
MODULE: build - plans and implements changes inside cells, with project rules, policies and guardrails as files.
MODULE: test - gives every cell a way to verify its own work and regression-tests the configuration that steers the agents.
MODULE: deploy - independent review, human-gated release and rehearsed rollback; agents never hold production credentials.
MODULE: maintain - deterministic detection of drift and incidents that writes the next intent; a human starts the response chat.
MODULE: trace - links intent, spec, cell, review, release and incident so the audit trail can be followed in both directions.
MODULE: metrics - derives leading and lagging measures from git and from product data for stage gates and the founder view.
MODULE: capacity - tracks the free-tier budget and teammates' chat capacity and sizes cells to fit.
MODULE: redteam - structured adversarial review (devil's advocate, pre-mortem) available to every other module.

## Kernel scope
The kernel is cells, claim, lease, gate and the panel shell. Phases 0 to 3 change nothing in it (D-007). Later changes are additive, optional and off by default per repo. Anything a module needs beyond that is a smell and goes through an ADR.

## Repo topology
- `abbashaji/panel`: the engine. Untouched.
- `abbashaji/founder` (this repo, public): contracts, module folders, validators, cell templates, docs, a toy example.
- One private repo per product: its plan, discovery data, code. It activates modules and pins a version.

## How a stateless chat continues
Read `docs/CONTINUE.md`. Then call `next_cell`. The cell names the files to read. Decisions live in `docs/decisions.md`, proposals in `docs/adr/proposed/`, concepts in `docs/concepts/`. Status is computed from git, never written by hand.

## Phases
0. Design freeze: genesis docs, concept catalogues, coverage matrix, ADR proposals, module briefs (wave 1).
1. Bootstrap and contracts as code.
2. First modules: idea and trace; plan and design with triggers; a walking-skeleton check.
3. Remaining modules by stage.
4. Additive kernel hooks and the stage build-gate.
Each phase ends when the walking-skeleton check and the cold-start drill pass.

## Engine facts
These are properties of the panel engine this project runs on. Treat them as fixed.

- Cells are immutable YAML files in `cells/`. A new cell is added, never edited.
- Only the owner (with the admin key) or the Steward publishes cells with `publish_plan`.
- A chat claims one cell at a time through `next_cell`; the lock is a branch `cell/C-NNN` with a lease renewed by commits.
- A cell's pull request auto-merges when its acceptance commands pass, so a merge is NOT human approval.
- Acceptance commands run in the pull request checkout, each as its own job.
- A cell writes only inside its `allowed_paths`.
- Never writable by a cell: `cells/**`, `blueprint.yaml`, `BLUEPRINT.md`, `tools/**`, `.github/**`, `acceptance/**`, `docs/decisions.md`.
- Status is computed from git: merged means a `cell(C-NNN):` commit on main.
- At most 8 outputs per cell; parallel cells may not share paths.
- No model API is available in CI.
