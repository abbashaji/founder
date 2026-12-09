# P-011: Human approval ledger

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
A cell's pull request auto-merges when its acceptance commands pass, so a merge proves checks passed, not that a human agreed. Charter constraint H-6 says judgment calls (scope, stage exit, release, decisions) are approved by the owner and that a merge is not an approval. The glossary already defines an accepted artifact as one approved in the ledger this ADR specifies. Modules read only accepted artifacts, and the build gate and the release step (for example SD-DEPLOY-01) need a check a script can run. H-1 and H-3 add that it must cost nothing and live in git, since no chat remembers anything.

Engine facts that shape the answer: cells cannot write `docs/decisions.md`, `.github/**`, `tools/**` or `cells/**`; a cell can write any other path its `allowed_paths` lists. Pull-request approvals and releases live in the GitHub API, not in the files a fresh chat reads.

## Options
**A. Owner-committed ledger file** in the style of `docs/decisions.md`. Append-only, in git, readable by any validator offline. Cost: the owner must commit it, and the file sits outside the engine's protected list, so protection needs a rule of our own.

**B. GitHub releases or tags.** Fits releases naturally. Does not fit per-artifact approval (tag sprawl), and a tag cannot say "approved this file's content". Reading it needs API calls from CI.

**C. Pull-request approval flow in a separate workflow.** Familiar UI, but the approval is stored outside git, a lone owner cannot approve their own pull request, and the workflow lives under `.github/**`, which only the owner can edit.

**D. A `status: accepted` front-matter field.** Easy to read, but cells can edit front-matter, so a bare field is a self-approval hole. Usable only as a mirror of A.

## Decision
Adopt A. Front-matter status is never trusted (D is rejected as a source of truth).

1. **File and writer.** `docs/approvals.md`, written only by the owner, in direct commits to main. No cell may list it in `allowed_paths`.
2. **Line format**, one approval per line, append-only:
   `YYYY-MM-DD | kind | subject | pin | note`
   `kind` is `artifact`, `stage-exit`, `release` or `revoke`. `subject` is a file path, `stage:<name>` or `release:<version>`. `pin` is the git blob sha of the file (artifact) or the commit sha of main (stage-exit, release). `revoke` repeats the subject and pin it cancels.
3. **Acceptance test.** An artifact is accepted iff a line exists whose pin equals the file's current blob sha on main and no later `revoke` names that subject and pin. Any edit after approval therefore voids it.
4. **Readers.** A validator in the trace module parses the ledger. Triggers and the build gate call that validator; they do not parse the file themselves. A stage's implementation cells are not published without a `stage-exit` line for the previous stage.
5. **Protection check.** A validator fails the pull request if any commit subject starting `cell(C-` touched `docs/approvals.md`, and if a previous ledger line is changed or deleted. Whether CI history depth allows this is an open point.
6. **Batching.** The owner approves in one commit, any number of lines. A panel view or script may print candidate lines (path plus current blob sha) for the owner to paste; it never commits them.
7. **Audit trail.** `git log` on the ledger gives who and when; the pin gives exactly what.

## Consequences
Easier: one cheap, offline check for every module; approvals survive chat loss; edits after approval are caught. Harder: the owner has a recurring manual commit and must hold the line against cells touching the ledger, because the engine does not enforce it. Impossible: a cell approving its own work without failing the protection check. Free-tier cost: no API, no extra service; the check adds seconds of CI time per pull request, a number to verify against current GitHub limits (H-5).

## Open points
- The concept ID SD-DEPLOY-01 is cited from the glossary's ID format; this cell was not given the coverage matrix, so confirm or replace it.
- Owner: accept file-level protection, or ask for `docs/approvals.md` to join the engine's never-writable list (a kernel change, restricted before phase 4 by D-007)?
- Owner: is a weekly batch acceptable, and does an urgent release need a same-day line?
- Unverified: whether pull-request checkouts keep enough git history for check 5.
- Touches P-001 and P-002 (artifact and front-matter formats) because the pin must be computable from the file as stored.
