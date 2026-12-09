# P-002: module manifest

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
A module is a folder and a contract, not a service, but nothing yet says how it declares itself. FP-FRAME-09 needs modules activated per stage through a repo pin. H-3 requires the declaration to be a small file in git that a fresh chat can read. H-4 forbids triggers that call a model, and H-5 requires every module to declare its budget.

## Options
- **A. One static `module.yaml` per module, one founder pin per product.** Easy to check in free CI. All modules upgrade together.
- **B. Independent module pins with version ranges and a resolver.** Flexible upgrades, but more code, more CI minutes and combinations a stateless chat cannot easily reason about.
- **C. Folder conventions without a manifest.** Cheapest to start, but budgets, inputs and outputs cannot be tested.

## Decision
Adopt A.

### Location and schema
Each manifest is `modules/<name>/module.yaml` in `founder`. The kernel has none. All keys below are required, empty lists are allowed, unknown keys fail.

```yaml
schema: 1
name: idea
version: 1.0.0
loop: outer            # outer | inner | cross
stage: idea            # omitted when loop is cross
consumes: [{type: intent, major: 1, required: false}]
produces: [{type: hypothesis, major: 1}]
gate: [{id: specificity, cmd: "python3 validators/specificity.py"}]
templates: [{id: landscape, path: templates/landscape.yaml}]
triggers: [{id: reminders, on: schedule, run: triggers/reminders.py, emits: report}]
views: [{id: evidence, title: Evidence, source: views/evidence.json}]
metrics: [{id: interviews, unit: count, kind: leading, source: git}]
budget:
  actions_minutes_per_day: 2
  worker_requests_per_day: 0
  kv_reads_per_day: 0
  kv_writes_per_day: 0
  do_requests_per_day: 0
  chats_per_run: 1
  limits: verify current limits
activation: {stages: [idea], requires: []}
```

Type names in the example are illustrative.

### Validation rules
`checks/check_modules.py` runs in CI without network or model and fails unless:
1. `name` equals the folder name and a `MODULE:` line in `docs/architecture.md`.
2. `stage` is idea, mvp, launch or scale for `outer`; plan, design, build, test, deploy or maintain for `inner`.
3. Every `type` and `major` exists in the P-001 type list.
4. Every `path`, `run`, `source` and script named in `cmd` stays inside the module folder. Template and view files exist.
5. `on` is schedule, push or manual; `emits` is report or draft. A draft is never written to `cells/`; only the owner or Steward publishes.
6. Metric `kind` is leading or lagging; `source` is git or product.
7. Every budget number is a non-negative integer.
8. `activation.stages` holds outer stages or `any`; `requires` holds artifact types, never module names.

Validators exit 0 to pass and use no network, secrets or model. Views are declarations only: no panel rendering is promised before an additive kernel hook (D-007).

### Enabling modules in a product
The product repo holds `founder.yaml`:

```yaml
founder_ref: <full 40-character commit SHA>
modules: [idea, trace]
```

An owner-run script copies the enabled folders to `.founder/modules/` at that SHA; CI fails if the copy differs. An enabled module is active when the current stage is in `activation.stages` and each `requires` type has an accepted artifact. The stage is derived from the approval ledger (P-011), never written in `founder.yaml`. Modules consume only accepted artifacts.

### Compatibility
- Versions are `MAJOR.MINOR.PATCH`. MAJOR: a produced type changes major or is removed, a required input is added, or a validator can reject previously valid artifacts. MINOR: optional additions. PATCH: fixes.
- In an enabled set, each required `consumes` type and major must be produced by an enabled module.
- A change inside a module folder without a version increase fails CI.
- Changing `founder_ref` needs recorded owner approval when any enabled module changes MAJOR; that release includes a migration note.

## Consequences
Easier: a chat learns a module from one file, budgets can be summed, and upgrades are one reproducible line. Harder: one module cannot be upgraded alone, and vendored copies add repo noise. Impossible: direct module-to-module dependencies and triggers that start chats.

Cost: no new service, no Worker, KV or Durable Object use. The checker and copy comparison use Actions minutes; private product repos draw on a limited free allowance (verify current limits). Declared budgets are estimates, not enforcement.

## Open points
- Is one pin for all modules acceptable to the owner?
- The coverage matrix assigns FP-FRAME-09 to the kernel. This proposal meets it in product files with no kernel change; should ownership stay there until phase 4?
- P-001 must supply type names and an integer major per type; if it versions types differently, rule 3 and compatibility change.
- P-011 must define how stage and upgrade approvals are recorded.
