# Glossary

One line per term. New terms are added by the consistency-review cell or by an accepted ADR, never invented inside another document.

- **cell**: an immutable YAML task in `cells/` that one stateless chat claims and executes; the unit of work.
- **wave**: a batch of cells published together; planning is done one wave ahead (rolling wave).
- **module**: a folder with a manifest, validators, cell templates and a panel view that owns one part of the lifecycle; a contract, not a service.
- **artifact**: a file in git with front-matter that one module produces and another reads; the only interface between modules.
- **accepted artifact**: an artifact the owner has approved as recorded in the approval ledger (P-011); a merge alone does not make it accepted.
- **gate**: the deterministic checks that must pass before work is accepted; the merge gate runs a cell's acceptance commands.
- **stage gate**: the exit evidence a product needs to leave Idea, MVP, Launch or Scale, approved by the owner.
- **kernel**: the panel engine core: cells, claim and lease, the merge gate, the Worker, the panel shell.
- **Steward**: a special chat role that reads the problem briefing, leaves notes, takes over dead cells and publishes plans; it never merges.
- **ADR**: architecture decision record; a proposal lives in `docs/adr/proposed/` and becomes a decision when the owner adds it to `docs/decisions.md`.
- **concept ID**: a stable identifier (`FP-<STAGE>-NN` or `SD-<STAGE>-NN`) for one concept of a playbook, used to trace requirements back to the source.
- **coverage matrix**: `docs/concepts/coverage.md`, mapping every concept ID to a module or to an explicit gap; checked by CI.
- **product repo**: a private repository for one startup that activates founder modules and pins a version.
- **hotspot**: a file many cells need to change; hotspots are avoided by splitting paths or giving one cell ownership.
- **handoff**: passing a half-finished cell to a fresh chat with a `next:` line and optional `know:` note; the repo, not the chat, carries the state.
- **founder**: this project and repository (lower case); the person is called the owner.
- **owner**: the human who holds the admin key and approves decisions, stage exits and releases.
- **build gate**: the rule that implementation cells for a stage are not published until the previous stage's exit evidence is approved.
- **cold-start drill**: a check where a fresh chat with only the repo must explain the project and propose the next cell without contradicting a decision.
