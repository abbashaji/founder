# Open questions

Each is answered by one proposal cell as a record in `docs/adr/proposed/`. Proposals become decisions only when the owner accepts them in `docs/decisions.md`.

- **P-001 Artifact identity and front-matter:** every module reads other modules' output, so IDs, types, statuses and traces must be uniform and machine-checkable.
- **P-002 Module manifest:** without one schema, modules cannot declare what they consume, produce and gate, and the router cannot wire them.
- **P-003 Gate and validator interface:** validators run as ordinary acceptance commands, so their contract, runtime and tamper-resistance decide whether gates mean anything.
- **P-004 Triggers and events:** nothing can call a model and `publish_plan` is owner or Steward only, so the next stage must start from deterministic code and a human.
- **P-005 Stage model and stage gates:** this is what stops the product from building before the idea is validated.
- **P-006 Repo topology and module sync:** modules live in one public repo but products live in private ones, with no package registry.
- **P-007 Free-tier budget and degrade modes:** the free quotas are shared across everything we add; running out ends the project.
- **P-008 Privacy and PII:** discovery data is personal data and workers are consumer chats, in a public repo.
- **P-009 Acceptance proxies for knowledge cells:** CI cannot judge quality, so structural checks must stand in for it.
- **P-010 Review and separation of duties:** chats are anonymous and the gate does not block on review findings.
- **P-011 Human approval ledger:** cells auto-merge, so merge cannot mean approval; approval must be recorded somewhere only the owner can write.

Raised by the wave 1 consistency review (`docs/adr/review-wave1.md`, cell C-015). Each is for the owner or a later proposal cell; none is decided.

- **R1-01 Status edits versus approval pins:** how can an accepted artifact become `superseded` without its P-011 blob-sha approval being voided, and in what order are the `accepted` flip and the pin taken? (C-1: P-001, P-011)
- **R1-02 One pin, one active-module list:** which of `founder.yaml`, `founder.lock`, `blueprint.yaml` and `stage.md` is authoritative; `.founder/modules/` or `vendor/founder/`; script or workflow; where an upgrade approval is recorded. (C-2, C-3: P-002, P-005, P-006)
- **R1-03 Budget schema owner:** is it `budget` (P-002) or `cost` (P-007), and which keys and periods? (C-4)
- **R1-04 Ledger kinds and fields:** are entry ids, stage regression, criterion waivers, finding waivers, upgrade approvals and data-handling approvals ledger kinds, and what does a stage-exit pin cover? (C-5, C-6: P-005, P-006, P-008, P-010, P-011)
- **R1-05 Trigger output and producer:** may detectors write typed intent artifacts or only `triggers/` proposals, and what is `produced_by` for an Action? Can an Action or the owner push to main given branch protection? (C-7, G-3: P-001, P-004, P-005, P-011; unverified)
- **R1-06 Identity of non-registry files:** do `stage.md`, review files, proposal files and generated count files get IDs and types, and which review scheme wins (`REV-NNNN` or `R-C-NNN-K`)? (C-8, C-9)
- **R1-07 Validator location and protection:** `modules/**` with blueprint globs, or `acceptance/**`; how the first validators are written; how vendored validators are protected from a non-cell sync PR. (C-10, G-4: P-003, P-006, P-010)
- **R1-08 Validators that need history:** does the validator contract get a base ref, and does CI keep enough history (and the launcher's `who`) for P-001, P-010 and P-011? (C-11, G-12; unverified)
- **R1-09 Generated files:** who runs the count validator and commits its generated file when chats have no shell? (C-12: P-003, P-009)
- **R1-10 Review of knowledge artifacts:** what triggers a P-010 review for an artifact that feeds an owner decision, and which passes apply? (C-13: P-009, P-010)
- **R1-11 Stage-to-module mapping:** which stage activates the `mvp`, `launch` modules, and deploy and metrics given FP-MVP-11, -14, -15 and FP-IDEA-06, -08? (C-16: P-005)
- **R1-12 Vocabulary alignment:** type name or code in manifests; how `schema_version`, type major, module version and `contract_version` relate; the P-004 and P-002 trigger vocabularies. (C-14, C-15, G-5)
- **R1-13 Product data into git:** who commits product metrics for detectors, as which artifact type, without CI network access? (G-7: P-002, P-004)
- **R1-14 Panel-dependent concepts:** FP-FRAME-03, FP-LAUNCH-08, FP-SCALE-01, SD-FRAME-05 and SD-MAINTAIN-13 need a founder view; only data can exist before the phase 4 hook. Keep them as matrix rows? (G, concepts: P-002, D-007)
- **R1-15 Owner workload:** the recurring manual duties the ADRs add, and the fallback when the owner is away. (G-13)
- **R1-16 Cell templates:** format, parameters and whether engine cell YAML accepts a `template:` key. (G-6: P-002, P-006; unverified)
- **R1-17 Wrong concept IDs in ADR texts:** correct the descriptions cited in P-001, P-004, P-006, P-008, P-009, P-011 (see Gaps, 'Concept IDs cited incorrectly'). The ADRs were not edited in this cell.
- **R1-18 Privacy checks in product repos:** who installs pattern checks where interview notes live, and are ledger notes and issues covered by the data classes? Participant codes like `P-017` clash with ADR numbering. (G-10: P-008, P-009)
