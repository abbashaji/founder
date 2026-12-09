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
