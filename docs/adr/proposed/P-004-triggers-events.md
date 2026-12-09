# P-004: Triggers and events

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
An accepted artifact must start the next stage, but nothing may invoke a model (H-4) and `publish_plan` is usable only by the owner or the Steward (engine facts in `docs/architecture.md`). A merge is not approval (H-6), so a trigger cannot treat "merged" as "accepted". The Maintain loop adds a second need: deterministic detection (bands, sigma tiers) that writes the next intent, as in concept SD-MAINTAIN-01 (ID to be matched against the catalogue by the consistency review). All of it must stay inside free quotas (H-1, H-5; every number below: verify current limits).

The question: what counts as an event, where the router runs, how it stays idempotent, and what a trigger may create versus what needs a human.

## Options
**A. GitHub Action on push to main.** A workflow reads the approval ledger (P-011) diff, finds newly accepted artifacts and runs a router script. Cost: Actions minutes only, roughly one short run per push; no Worker requests. Weakness: workflows may not be edited by cells, so the owner installs it once; it cannot call `publish_plan`.

**B. Router in the Worker.** A webhook hits the Worker, which routes in code. Cost: one request per push plus KV or Durable Object writes against daily quotas, which can run out and drop events. Adds logic to the kernel, against D-007.

**C. Action plus an authenticated publish route (later, additive).** The Action calls a new Worker route that publishes cells directly. Removes the human step but puts a credential in CI, widens the blast radius of a bad artifact, and changes the kernel; allowed only in phase 4, optional and off by default.

**D. Manual only.** A person reads `docs/CONTINUE.md` and asks the Steward. Zero cost, no automation, high risk of forgotten stages.

## Decision
Adopt A now; keep C as a documented, not yet accepted, later option.

1. An event is exactly one of: a new accepted entry in the approval ledger; a detection report file written by a scheduled script; a stage-exit approval. A bare merge is never an event.
2. The router runs as a GitHub Action on push to main, plus a daily schedule for detectors. It is deterministic code, with no model call.
3. Idempotency: each event has a key made of the artifact ID, its content hash and the target stage. The router writes `triggers/<key>.md` only if absent; a rerun on the same push creates nothing.
4. A trigger may create only: a proposal file under `triggers/`, an issue, and a notification. It may not publish cells, edit cells or approve anything.
5. Publishing stays with the owner or the Steward, who reads the proposal files and runs `publish_plan`. A person then starts the chat (H-4).
6. Detectors for Maintain are scripts that compare metrics to bands and sigma tiers, and write a report only when a tier is crossed; reports are events under rule 1.
7. Any publish route (option C) needs its own ADR, a scoped token, and a rate cap.

## Consequences
Easier: stages cannot be forgotten; the audit trail records every trigger; zero Worker load. Harder: the owner or Steward is a bottleneck between proposal and cell, by design (H-6). Impossible: unattended stage progression.

Free-tier cost: about one Action run per push to main plus one daily detector run; at under a minute each this is a small fraction of the monthly minutes (verify current limits). Worker requests: none. Missed schedule runs are possible on GitHub; detectors must tolerate a skipped day.

## Open points
- Owner: install and maintain the workflow, since `.github/**` is not writable by cells.
- Owner: is a human step between proposal and publish acceptable long term, or should C be scheduled for phase 4?
- Touches P-011 (approval ledger format, which defines "accepted"), P-001 and P-002 (artifact formats and hashes), and any capacity or metrics proposal that sets the detector bands.
