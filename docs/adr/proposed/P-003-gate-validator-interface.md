# P-003: Gate and validator interface

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
Every module must enforce its stage gate with the engine we already have. The engine runs each acceptance command of a cell as its own job in the pull request checkout, and merges when they pass (docs/architecture.md, Engine facts). Cells cannot write `tools/**`, `.github/**`, `acceptance/**`, `cells/**` or `blueprint.yaml`, and no model API exists in CI.

The need is concrete: the Test-stage idea that a cell must be able to verify its own work (concept ID SD-TEST-01; the ID follows the catalogue naming scheme and was not checked against `docs/concepts/` in this cell) means validators must be ordinary commands a cell can name. Charter constraints apply: H-1 (free infrastructure), H-5 (Actions minutes can run out) and H-6 (a merge is not owner approval, so a validator proves evidence exists, never that it is good). Principle 4 prefers deterministic checks to model judgment.

## Options
**A. Shell and grep one-liners inside each cell.** Zero setup, already used by this cell. Unreadable past a few rules, untestable, copied between cells, drifts.

**B. Python 3 standard library validators in module folders, one shared command-line contract, with fixtures and contract tests.** Needs no install step and no paid service. Costs one small contract test runner. **[UNVERIFIED]** Python 3 is preinstalled on the free `ubuntu-latest` runner; check the runner image page before accepting.

**C. Node or TypeScript validators with npm dependencies.** Richer parsing, but adds an install step to every job, which costs minutes and a supply-chain surface.

**D. Validation inside the Cloudflare Worker.** Spends the Worker's daily quota (H-5), couples modules to the kernel, and cannot run as an acceptance command.

## Decision
Choose B. Rules a validator could test:

1. **Location.** Validators live in `modules/<module>/validators/<name>.py`; fixtures in `modules/<module>/fixtures/<name>/`; the shared runner in `tests/contract/run.py`.
2. **Command line.** `python3 modules/<m>/validators/<name>.py [--root DIR] [--online] PATH...`. Paths are files or folders under the root, processed in sorted order.
3. **Exit codes.** 0 = all checks pass, 1 = at least one finding, 2 = usage or internal error. Any other code is a contract failure.
4. **Output.** Plain text on stdout, at most 30 lines. Line 1 is `RESULT: PASS|FAIL <name>`. Each finding is `path:line: RULE-ID: message`, one per line. If findings exceed the space, the last line is `... N more findings`. Nothing on stderr except for exit code 2.
5. **Determinism.** Same files in, same bytes out: no clock, no randomness, no locale-dependent sorting, no network. Network checks such as link checking run only with `--online`, and `--online` is forbidden in cell acceptance commands. Online checks belong to a scheduled workflow added by the owner that reports but never gates a merge.
6. **Use in cells.** A validator is an ordinary acceptance command, for example `cmd: python3 modules/idea/validators/check_gate.py docs/stage/idea`. One validator per command, because each command is a separate job.
7. **Tamper resistance.** The owner adds `modules/*/validators/**`, `modules/*/fixtures/**` and `tests/contract/**` to the protected paths in `blueprint.yaml` (a path cells never write, set only by the owner). A cell's acceptance may only call validators that already exist on main and are outside its own `allowed_paths`. A cell that changes a validator is a separate, owner-published cell whose acceptance includes the contract tests.
8. **Fixtures and contract tests.** Each validator has `pass/` and `fail/` fixture sets and an `expected.txt` holding exact output. `tests/contract/run.py` (standard `unittest`) checks the expected exit code and output, the 30-line cap, and equality of two consecutive runs.
9. **Plan check.** A validator `check_cell_paths.py` scans `cells/*.yaml` and fails when an acceptance command invokes a file inside the same cell's `allowed_paths`.

## Consequences
Easier: one contract for every module, reviewable rules, regression tests for the gates themselves. Harder: changing a validator needs an owner-published cell and a blueprint change, which is slower on purpose. Impossible in the merge gate: checks that need the network or judgment; those become reports for the owner (H-6).

Free-tier cost: each validator command is one job, roughly one billed minute after checkout and rounding. A typical cell with two validators costs about 2 minutes; the contract tests add one job only for validator-touching cells. **[UNVERIFIED]** standard runners are free and unlimited for public repositories; private product repos have a monthly free allowance. Every figure is marked verify current limits (H-5). Each module declares a validator runtime budget; this proposal suggests 20 seconds per command.

## Open points
- Does `blueprint.yaml` accept glob patterns for protected paths? Only the owner can confirm. The decision depends on it.
- Is the 20 second budget acceptable, and who adds the scheduled online-check workflow?
- Confirm SD-TEST-01 against the catalogue before acceptance.
- Touches P-001 and P-002 (artifact formats a validator parses) and P-011 (approval ledger, which validators must not treat as approval).
