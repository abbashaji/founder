# P-009: Acceptance proxies for knowledge cells

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
Many cells in the idea, mvp, plan and design modules produce knowledge, not code: research, interview notes, syntheses, specs, scope and plans. No model API runs in CI, and a cell's pull request merges when its acceptance commands pass, so a merge says nothing about quality and is not approval (H-6). Principle 4 asks for deterministic checks wherever they can stand in for judgment, with the remaining judgment visible and human-approved. The Founder's Playbook warns against collecting only confirming evidence; this proposal treats that as the asymmetry check, catalogued as FP-IDEA-01 (identifier to confirm, see Open points). Every artifact must fit one free chat context (H-2, H-3) and its checks must fit free CI minutes (H-1, H-5).

## Options
1. **Structure only.** Required headings and size limits. Cheapest, but empty or one-sided prose passes.
2. **Structure plus evidence tagging.** Every claim carries an evidence level and a supports or challenges tag; CI checks sources and counts tags. Cheap text parsing; catches unsourced and one-sided work, not shallow reasoning.
3. **Option 2 plus an independent review cell (P-010) for every knowledge artifact.** Strongest, but doubles chat cost per artifact.
4. **Option 2 plus review only where an artifact feeds an owner decision** (stage exit, scope, spec acceptance). Spends review where errors are costly.

## Decision
Option 4, as these testable rules.

**Common rules.** Front-matter carries `id`, `type`, `status`, `traces`. A claim is a list line `- [K-n] text {E1|E2|E3|E4} {supports|challenges|neutral} [S-n,...]`. E1 is observed behaviour or payment, E2 a direct interview statement, E3 published third-party data, E4 inference or opinion. Every E1 to E3 claim cites at least one source ID defined under `## Sources`. Each file is at most 1,200 words and 40 claims; larger material must use map-reduce.

**Per class (required sections; minimum sources; asymmetry rule):**
- research: Question, Method, Findings, Sources, Limits; at least 5 sources from at least 3 distinct domains; at least 1 challenges claim per 4 supports claims.
- interview note: Profile (pseudonymised), Context, Observations, Signals; exactly 1 interview source ID; a regex check rejects e-mail addresses and phone numbers, since personal data never enters the public repo.
- synthesis: Inputs, Patterns, Counter-evidence, Confidence, Next questions; at least 5 input notes; challenges claims are at least 20 percent of tagged claims, or Counter-evidence states why none were found.
- spec: Intent trace, Requirements, Non-goals, Risks; every numbered requirement names an acceptance test and traces to an accepted artifact.
- scope: In, Out, Assumptions, Kill criteria; every assumption links to a claim ID.
- plan: Goal, Steps, Measures, Budget, Rollback; Budget states free-tier cost with 'verify current limits'.

**Link liveness.** The merge gate checks links only syntactically and requires an access date for each web source. A weekly scheduled job requests each source URL with a short timeout and opens one issue listing dead links. No network check blocks a merge.

**Derived counts.** A validator computes supports, challenges and neutral counts per artifact and per hypothesis across artifacts and writes them to a generated file. Hand-written counts are rejected.

**Map-reduce.** A corpus that does not fit one context is split into map cells of at most 10 inputs, each writing a partial synthesis with its counts, and one reduce cell that reads only the partials. CI verifies the reduce counts equal the sum of the partials.

**What CI cannot judge.** Whether claims are true, whether evidence levels are honest, whether sources are representative, whether paraphrases are faithful, and whether reasoning holds. These go to a P-010 review cell for any artifact that feeds an owner decision, and to the owner at the stage gate.

## Consequences
Easier: one-sided or unsourced research fails fast and cheaply; counts are comparable across products; large corpora become ordinary cells. Harder: chats spend effort tagging claims, and a determined author can game tags, which is why review stays mandatory for decision artifacts. Impossible: CI certifying insight. Free-tier cost: validators are text parsing taking seconds per run; the weekly link job uses a few Actions minutes per product repo (verify current limits); review adds one chat per decision artifact.

## Open points
- Confirm the concept ID for the asymmetry check against `docs/concepts/` and correct it here if it differs.
- Are the thresholds (5 sources, 1 in 4, 20 percent, 1,200 words, 10 inputs per map cell) right for the owner's market?
- Should a third-party archive link be required for E3 sources?
- Touches P-001 and P-002 (artifact formats), P-010 (independent review) and P-011 (approval ledger).
