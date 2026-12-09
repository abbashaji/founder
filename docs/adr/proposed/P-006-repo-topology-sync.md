# P-006: Repo topology and module sync

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
Modules live in the public `abbashaji/founder` monorepo, but products run in private repos with their own cells. There is no package registry, and H-1 (free infrastructure) rules out paying for one. A product repo needs a way to receive a known version of a module, such as the release rules of SD-DEPLOY-01, without anyone editing internals by hand.

Engine facts constrain the answer. Cells are immutable and only the owner or the Steward publishes them. `blueprint.yaml`, `.github/**` and `cells/**` are never writable by a cell. A cell has at most 8 outputs and must fit one chat context (H-3). Nothing may start a model on its own (H-4), and a merge is not an approval (H-6).

## Options
1. Git submodule or subtree. No copy step, but chats never run git, and a submodule of a public repo inside a private one makes pins invisible to cells.
2. Copy cell. A published cell copies a tagged snapshot into the product repo. Fully visible and free, but bounded by 8 outputs and one context, so large modules need several cells.
3. Deterministic sync workflow. A manually dispatched GitHub Action in the product repo copies a tag into `vendor/founder/`, updates the lock and opens a PR. Cheap and complete, but `.github/**` must be installed by the owner and it uses private-repo Actions minutes (verify current limits).
4. Hybrid of 2 and 3. Workflow by default, copy cells as fallback for single modules.

## Decision
Adopt option 4.

- **Versioning.** The founder repo carries one semantic version tag `vMAJOR.MINOR.PATCH`, created by the owner on a merged commit only. Each module manifest declares its own `version` and `contract_version`. A change to an artifact contract bumps the contract major, and the repo major.
- **Pin.** A product repo holds `founder.lock` (founder tag, commit SHA, active modules, SHA-256 of each vendored file). Module activation lives in `blueprint.yaml`, which cells cannot edit, so the owner edits it. A validator fails if `vendor/founder/` differs from the lock hashes.
- **Sync.** The owner dispatches the workflow with a tag; that dispatch is the approval. The PR changes only `vendor/founder/**` and `founder.lock`. It never touches product code, and no one hand-edits vendored files.
- **Templates to cells.** A cell template is an inert file with parameters. The owner or Steward instantiates it with `publish_plan` into the product repo's `cells/` as a new immutable cell that records `template: module@version`. Correcting a cell means publishing a new one.
- **Breaking changes.** A major release ships `migrations/vX-to-vY/` with a compatibility shim kept for one minor release and a migration cell template. The product repo publishes the migration cell first, and bumps the lock only after it merges.
- **Public versus private.** Public: contracts, manifests, validators, cell templates, the toy example, docs. Private: plan, discovery data, code, `founder.lock`, the vendored copy, product cells. No customer personal data ever enters the public repo.

## Consequences
Easier: pins are auditable in git, upgrades are human-started, and no registry is needed. Harder: every upgrade needs an owner action, vendored copies enlarge private repos, and a module over 8 files needs several fallback cells. Impossible: automatic upgrades, and silent edits of vendored files. Free-tier cost: one workflow run per upgrade, well inside free minutes, but all numbers are 'verify current limits'.

## Open points
- Does the owner accept installing `.github/**` in each product repo by hand?
- Concept IDs cited here come from the glossary format and should be checked against the coverage matrix.
- Touches the artifact format proposals P-001 and P-002, and the approval ledger P-011.
