# P-007: free-tier budget and degrade modes

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
H-1 requires 100 percent free operation and H-5 says free quotas can run out. As teammates, products and cells grow, something must say who spends what, how close we are, and what slows down first. Concepts: FP-FRAME-10 (free chat for questions, cells for finished files; owned by capacity) and FP-FRAME-08 (scheduled Actions scripts plus a human starting chats).

Quotas that matter, checked by web search on 2026-12-10. Every number is a planning value only.

| Quota (free plan) | Value | Status and source |
|---|---|---|
| Workers requests, per account | 100,000 per day | verify current limits: [pricing](https://developers.cloudflare.com/workers/platform/pricing/) |
| Workers CPU per invocation | 10 ms | verify current limits: same page |
| KV reads | 100,000 per day | verify current limits: same page |
| KV writes, deletes, lists (each) | 1,000 per day | verify current limits: same page |
| Durable Object requests | 100,000 per day | verify current limits: same page |
| Actions, public repo, standard runners | free | verify current limits: [billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| Actions, private repos, GitHub Free | 2,000 minutes per month | verify current limits: same page; a third-party report says this became a dollar allowance in 2026 |
| claude.ai free usage, per teammate | no number relied on | verify current limits: [usage limits](https://support.claude.com/en/articles/11647753) |

The likely first walls are KV writes, private-repo minutes and chat capacity. Actions rounds each job up to a whole minute and the engine runs each acceptance command as its own job, so a private-repo gate run costs at least one minute per command.

## Options
1. **Watch provider dashboards by hand.** No build cost, but nothing warns a chat or a module, and failures arrive as errors.
2. **Declared budgets, a computed meter and fixed degrade modes.** Small validator and script work; estimates can drift from real use.
3. **Live per-request accounting in the Worker.** Accurate, but counting spends the scarce writes and CPU, and changes the kernel early.
4. **More accounts when a quota is hit.** Rejected: it evades provider limits, risks losing the accounts and hides real capacity.

## Decision
Adopt option 2.

**Cost declaration.** Every module manifest has a `cost` block with: `workers_requests_per_day`, `kv_reads_per_day`, `kv_writes_per_day`, `do_requests_per_day`, `actions_minutes_per_month`, `chats_per_week`. All are non-negative integers; zero is written, never omitted. A validator fails a missing field, and fails when the sum over active modules exceeds 50 percent of any quota above (the rest is headroom for the kernel and spikes).

**Limits file.** One file holds each quota with value, source URL and `checked` date. Until a person has checked it on the provider page, it reads `verify current limits`. The meter warns when a check is older than 90 days.

**Budget meter.** A deterministic script reports used or estimated percent per quota, and labels which of the two it is. Inputs are git history, declarations and figures a person pastes from provider dashboards. It runs on demand and spends no KV writes.

**Degrade modes**, set by the highest quota percent:
- `green` (below 60): normal.
- `amber` (60 to below 85): double polling intervals; batch several state changes into one write.
- `red` (85 and above): poll only on user action; drop optional ledger writes (heartbeats, telemetry, view counts); pause non-urgent scheduled jobs.

No mode drops or delays an owner approval, a claim or lease write, or a gate check. A mode never weakens acceptance commands.

**Scheduling.** One person uses one account per provider. No rotating, pooling or sharing accounts to get past a limit. Schedule by capacity per person instead: each teammate states when they can run chats; cells are sized to fit one chat; a chat nearing its limit releases the cell with a `next:` line; with nobody available, work waits.

**Panel Worker, proposals for the owner only, not decided here.** Under D-007 none happens in phases 0 to 3.
- A configurable polling interval that honours the degrade mode.
- Caching of read-only panel responses.
- Write coalescing, and a switch for optional ledger writes.
- A read-only budget view.

## Consequences
- Easier: a module's cost is visible before activation, and shortages degrade predictably instead of failing at random.
- Harder: each module must estimate and maintain its numbers; someone must check sources and paste dashboard figures.
- Impossible: buying extra capacity, or multiplying it with extra accounts.
- Free-tier cost: no Worker, KV or Durable Object use from the meter. The validator adds one short job per run, free on the public repo and counted in minutes on private ones.

## Open points
- Does the owner accept the 50 percent headroom and the 60 and 85 thresholds?
- Are private product repos on a personal account or an organisation, and who watches their minutes?
- Which storage and polling the existing Worker really uses was not read in this cell; confirm before sizing any Worker change.
- Related proposals: P-001, P-002 and P-011 (artifact formats and approval ledger). The manifest `cost` block must match whichever proposal defines manifests.
