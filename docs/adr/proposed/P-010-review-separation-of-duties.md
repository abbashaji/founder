# P-010: review and separation of duties

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
Independent reviewer cells (SD-DEPLOY-01, SD-DEPLOY-10) and human sign-off for auth, secrets and data work (FP-MVP-15) must work on an engine that merges any pull request whose acceptance commands pass. A merge is not an approval (H-6). Workers are free chats with no verified identity (H-2), started by people (H-4). The kernel does not change before phase 4. Chats also have no diff tool: they read whole files or line ranges.

## Options
1. **Self-review inside the authoring cell.** No extra chat, but no separation: the author grades its own work.
2. **Paired review cell plus a downstream validator.** No kernel change; costs one chat per risky change. The work merges before review, so the block applies to what comes after.
3. **Block the work cell's own merge until a review exists.** Strongest, but a reviewer cannot hold a second claim on the author's branch without kernel work.
4. **GitHub required reviewers.** Real accounts and a real block, but changes how the engine merges, and chats have no reviewer identity. Availability on free private repos: verify current limits.

## Decision
Adopt option 2.

**Trigger**
- A protected policy file under `acceptance/review/` lists risky paths. It covers at least auth, secrets, personal data, release workflows, validators and rules files.
- Whoever publishes a wave (owner or Steward) publishes, for each cell whose `allowed_paths` can touch a risky path, a review cell `after:` it. A check reports risky changes with no review. A person starts each review chat.

**Independence**
- A review is always a separate cell in a fresh chat. It writes only its review file, never the reviewed paths.
- The review records `author_who` and `reviewer_who` from the launcher's `who` field. A different person is preferred.
- If either value is missing or both are equal, independence is `weak`: the owner must read the pull request diff before approving.
- FP-MVP-15 changes need owner sign-off whatever the independence level.

**Review policy** (`acceptance/review/REVIEW.md`, SD-DEPLOY-05)
- Passes: (1) goal and spec, (2) security and data, (3) consistency with decisions, (4) adversarial: how would this fail?
- Severity: `blocker` (harm, data exposure or breaks a decision), `major` (wrong behaviour, fix before release), `minor` (improvement).
- Every pass states what was checked, even with no findings.

**Findings**
- One file per review, `docs/reviews/R-C-NNN-K.md` (K counts rounds): target cell, both `who` values, `reviewed_at` commit, passes, and findings with ID, severity, file and line, claim.
- The review cell's acceptance checks the format, not the verdict, so bad news still merges.
- Fixes are follow-up cells (SD-DEPLOY-07) followed by a new review round.
- Only the owner waives a finding, in the approval ledger. A reviewer or author cannot.

**Gating**
- A protected validator fails unless every risky file in scope has a review whose `reviewed_at` content equals the current content, with no unwaived `blocker` or `major`.
- It runs in the acceptance of dependent cells, in the release workflow and before a stage-gate approval. The ledger refuses to mark unreviewed risky work accepted.
- The validator, policy and REVIEW.md live under `acceptance/`, which no cell can write (SD-TEST-09). The owner installs them.

**Diff gap**
- Now: the review cell's `read` list names the changed files and the relevant spec. The author's description is a hint, not evidence.
- Deletions are easy to miss this way, so for `weak` or FP-MVP-15 cases the owner reads the diff in GitHub.
- Later: consider a read-only `read_diff` tool as an additive phase 4 hook. A CI-generated diff file is the fallback; it spends Actions minutes and adds commits.

**Steward**
- The Steward may publish review and fix cells. It never writes a verdict or waives a finding.
- A Steward that took over and edited a branch counts as an author.

**Red team and pre-mortem**
- Same pattern with different passes: a separate cell, a findings file and an owner decision (FP-IDEA-10, FP-MVP-19, FP-SCALE-05). The redteam module owns those briefs; the stage-gate pack is their trigger.

## Consequences
- Review leaves an audit trail in git and needs no paid service (H-1).
- Unreviewed code can sit on main. It must not be released or accepted, so release has to run the validator.
- Independence is declared, not proven. A person can type another name; the control is owner accountability.
- Each round costs one chat plus owner attention, so review capacity bounds parallel work (SD-BUILD-27).
- The validator is a small script using Actions minutes (H-5, verify current limits).

## Open points
- Does git keep the author's `who` after merge? This proposal has not verified it. If not, every review is `weak` until it does.
- The kit offers `cell_note` and `cell_fix` to a worker for its own cell without an admin key, so an author may be able to amend or replace its own task. This appears to differ from the engine fact on who publishes cells. Should risky cells forbid it, or should the owner review every such change? This proposal's own cell used `cell_note` to read `docs/concepts/coverage.md`.
- Does the CI checkout have enough history to compare against `reviewed_at`?
- With a one-person team, is owner diff reading enough?
- Which paths are risky in each product repo?
- Touches P-001 and P-002 (artifact formats) and P-011 (approval ledger).
