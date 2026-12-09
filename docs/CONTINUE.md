# Continue here

You are a fresh chat with no memory. The repo is the only source of truth. Read this, then work.

## Read order
1. `BLUEPRINT.md` (the agent protocol; the kit owns it).
2. `docs/charter.md` (purpose, hard constraints H-1..H-6).
3. `docs/architecture.md` (two loops, modules, engine facts).
4. `docs/glossary.md` (use these terms, invent none).
5. `docs/decisions.md` (accepted decisions; may not exist yet, then see `docs/owner/decisions.draft.md`).
6. Only the files your cell names in `read:`.

## Start
Call `next_cell(repo=abbashaji/founder)`. It gives you exactly one cell, or says nothing is ready. Pass `repo` in every tool call.

## Rules
- Cells never decide. If a contract is wrong, or a choice is open, file `cell_signal feedback`. Do not improvise.
- A proposed ADR is not a decision. Never cite one as settled.
- Concepts are paraphrased with IDs. Never copy playbook text.
- Never write personal data or secrets. The admin key is never typed into a chat.
- Commit early and often. Release with a `next:` line when your context is about 60 percent used.

## Where things live
- Status: computed from git. Use `ready_cells`. Never edit status by hand.
- Decisions: `docs/decisions.md` (owner only). Proposals: `docs/adr/proposed/`.
- Concepts and coverage: `docs/concepts/`. Plans for the next wave: `docs/plan/`.
- Owner-only to-dos: `docs/owner/owner-steps.md`.

## Roles
- **Cell chat:** one cell, then stop.
- **Steward:** started by the owner with a one-time code; works the problem briefing once.
- **Planner:** a chat the owner starts to propose the next wave; it writes proposals, the owner or Steward publishes.

## Cold-start drill (the owner runs this)
Open a new chat with the kit connector and ask: 'Read docs/CONTINUE.md, explain this project in five sentences, list the hard constraints, and say which cell you would take next and why.' Pass only if the answer matches the charter and names no proposed ADR as decided. If it fails, fix the docs, not the chat.
