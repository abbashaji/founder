# Decisions

Accepted decisions of the `founder` project. Owner-only file (protected by the kit). A decision is one entry; to change it, add a new entry that supersedes it, never edit an old one. To accept a proposed ADR from `docs/adr/proposed/`, append an entry that cites its P-number.

## D-001 Three repo kinds
Status: accepted. Date: 2026-12-09. Supersedes: none.
`abbashaji/panel` stays the untouched engine; `abbashaji/founder` (this repo, public) holds contracts, modules, validators and docs; each product gets its own private repo.
Why: the engine must stay stable while it builds founder; a public repo keeps CI minutes free (verify current limits) provided an Actions policy allows pull_request_target for the merge gate and restricts who may trigger workflows (see docs/owner/owner-steps.md step 7); product repos hold personal data and strategy and must be private.

## D-002 Two loops, not one chain
Status: accepted. Date: 2026-12-09. Supersedes: none.
The Founder lifecycle (Idea, MVP, Launch, Scale) is the slow outer loop decided by evidence. The SDLC (Plan, Design, Build, Test, Deploy, Maintain) is the fast inner loop run once per change.
Why: the playbooks describe different clocks; chaining them would make founder judgment wait behind code review or the reverse.

## D-003 Modules interact only through accepted artifacts
Status: accepted. Date: 2026-12-09. Supersedes: none.
A module reads other modules' accepted artifacts and never their internals. The kernel (cells, claim, gate, panel shell) stays minimal.
Why: this keeps modules replaceable and the system understandable by a stateless chat.

## D-004 Modular by contract, not by deployment
Status: accepted. Date: 2026-12-09. Supersedes: none.
One Worker. Modules are folders with a manifest, validators, cell templates and a panel view.
Why: free-tier quotas are shared per account, so splitting into services adds overhead and saves nothing.

## D-005 Built by cells, planned in rolling waves, cells never decide
Status: accepted. Date: 2026-12-09. Supersedes: none.
This project is built through the panel. Only the next wave is planned in detail. Cells execute or propose an ADR; decisions are made only when the owner accepts a proposal here.
Why: parallel stateless chats that decide independently produce contradictions.

## D-006 Hard constraints
Status: accepted. Date: 2026-12-09. Supersedes: none.
See `docs/charter.md` H-1..H-6: 100 percent free infrastructure; free claude.ai chats as workers; stateless context-limited chats; humans start every chat; free-tier limits are real; humans stay accountable.
Why: these are the project's fixed reality; every design is judged against them.

## D-007 No kernel changes before phase 4
Status: accepted. Date: 2026-12-09. Supersedes: none.
Phases 0 to 3 need no change to the panel kernel. Later changes are additive and opt-in per repo, and only after a rehearsed rollback exists.
Why: the engine builds this project; breaking it blocks everything.

## D-008 Concepts catalogued in our own words with CI-checked coverage
Status: accepted. Date: 2026-12-09. Supersedes: none.
Playbook concepts get stable IDs (FP-*, SD-*) in `docs/concepts/`, paraphrased, never copied. The coverage matrix maps each to a module or an explicit gap, and a checker fails CI on any hole.
Why: it proves the 'covers every concept' goal mechanically and avoids reproducing the source text.

## D-009 This file is the decision log; proposals live elsewhere
Status: accepted. Date: 2026-12-09. Supersedes: none.
`docs/decisions.md` is owner-only. Proposed ADRs live in `docs/adr/proposed/`. The owner accepts one by appending an entry here.
Why: the kit protects this path from cells, which gives the human approval gate without new machinery.
