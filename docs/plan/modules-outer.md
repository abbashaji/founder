# Module briefs: outer loop

Cell C-016. Input to the wave 2 contract cells. Everything here is a **proposal, pending until the ADRs under 'Depends on:' are accepted**. Nothing is decided.

## Reading notes
- Type codes (HYP, ASM, EVD, MPL, DEC, REV, REL, INC, MET, RSK, INT) are those named in docs/adr/review-wave1.md; MPL is assumed to mean measurement plan. Types written in words with '(new)' have no code named there; the contract cells must check the P-001 registry (gap G-9).
- 'Owner approval' means a line the owner writes in the P-011 ledger: kind `artifact` (pins a file) or `stage-exit` (subject `stage:<name>`). A merge is never approval.
- Costs are unmeasured planning estimates for one product, one pass through the stage. Provider limits: verify current limits.
- Open conflicts that affect these briefs: C-1, C-3, C-5, C-6, C-11 and C-16 of the review. In particular P-005 activates no `mvp` or `launch` module as written.

## Module: idea
Status: pending (proposal).
Purpose: Establish with human evidence that a specific problem is real, for whom, and that a solution concept fits it, before anything is built.
Consumes: INT intent (plan, or owner); red-team findings REV (redteam); evidence-to-activity ratio MET (metrics).
Produces: HYP hypothesis; ASM assumptions register; EVD interview notes, desk research and prototype findings (kept apart); target profile and guides (new); landscape, sizing, buyer and trend research (new); synthesis with derived counts (new); solution concept (new); exit form (new).
Gate: Validators pass for: HYP has persona, frequency and severity; claims link to interview notes; synthesis counts are derived and include disconfirming evidence; the three most load-bearing ASM entries have a test status; the exit form has three rows (real problem, right solution, enough signal), each citing evidence; five prototype sessions have findings, never counted as problem evidence. Minimum interview count: fixed by the owner before interviews start. Human judgment: whether the signal is enough. Owner approval (P-011): `artifact` line for the exit form, then `stage-exit` `stage:idea`.
Failure modes guarded: building mistaken for validating; execution ahead of validation; confirmation bias; competitor neglect; hypothetical or leading questions; prototype treated as evidence.
Concepts: FP-IDEA-01..05, FP-IDEA-07, FP-IDEA-11, FP-IDEA-13..24, FP-IDEA-27..30; with redteam FP-IDEA-09, -10, -12, -25; with metrics FP-IDEA-06, -08. Gap: FP-IDEA-26 (drafts only; a human sends).
Depends on: P-001, P-002, P-003, P-005, P-008, P-009, P-011.
First cells: Idea artifact contracts and fixtures; Hypothesis specificity and assumptions validators; Interview guide and note templates with question audit; Synthesis counts and asymmetry validator; Market research cell templates; Idea exit form and stage gate validator.
Free cost: about 150 to 400 Worker requests; 20 to 60 Actions minutes; 15 to 30 chats. Interviews are human time and the real bottleneck.

## Module: mvp
Status: pending (proposal).
Purpose: Turn a validated problem into the smallest focused product and gather product-market-fit evidence against targets registered before the first user.

Consumes: the inputs below.
- Validated problem: accepted HYP, exit form and `stage:idea` exit line (idea).
- Assumptions register ASM (idea).
- Solution concept (idea).
- Prototype findings EVD (idea); a design input only, never traction.
- Architecture decisions DEC (design); security and scanner findings REV (test, deploy); skeptic's findings REV (redteam); usage measures MET (metrics).

Produces: the outputs below.
- Scope document (new): does, does not, evidence needed to add; amendment criteria; each amendment cites EVD.
- Architecture context (new, drafted with design): structure, data classes, constraints, links to DEC; debt log kept by build.
- Measurement plan MPL: activation, retention, day-7 and day-30 targets, survey wording, minimum respondents, cohort and cycle definitions, false-positive list.
- Feedback intake (new): templates for sessions, bugs and requests, weekly synthesis; pseudonymised.
- PMF evidence pack (new): survey results, retention by cohort, effort log, named group that retains, pays or refers, skeptic review.
- Pivot diagnostic (new): fixed three questions after three flat cycles, ending in a proposed DEC: persevere, new segment, new value proposition, or return to idea.

Order: (1) scope and architecture context accepted; (2) MPL accepted and frozen; (3) build in the inner loop; (4) security review; (5) release to users; (6) iteration cycles; (7) evidence pack; (8) owner decision.

Gate: all checks below pass, then the owner judges. Proposed checks:
- Sean Ellis test: more than 40 percent answer 'very disappointed', with respondents at or above the MPL minimum.
- Retention at day 7 and at day 30 meets the pre-registered targets, per cohort, over at least 2 consecutive cycles (proposed number).
- Effort test: the effort log shows pull replacing push; the owner records the judgment in the pack.
- Pre-registration: the MPL ledger line predates the first user release; a changed MPL does not count earlier data toward the gate.
- Scope: no scope change without recorded user evidence; every superseding scope version traces to at least one EVD and is owner-approved.
- Security: a REV covering auth, data exposure, injection and dependencies, with scanner output and no open blocker, is accepted BEFORE any user touches the product; a `release` ledger line without it fails. Auth, secrets and personal-data cells carry human sign-off.
- False positives: signups without use and revenue without retention are excluded by the plan's definitions; the skeptic review is present.
- Owner approval (P-011): `artifact` lines for scope, MPL and evidence pack; a `release` line per release; `stage-exit` `stage:mvp`. Human judgment: whether the pattern is real fit. Passing thresholds never exits the stage by itself.

Needs a ruling: ordering checks need git history, which P-003 does not provide (C-11); superseding an accepted scope voids its approval pin (C-1).

Failure modes guarded: false product-market fit; scope creep; AI technical debt; insecure generated code; AI review taken as sufficient; moving targets after seeing data; feedback interpreted without a human.
Concepts: FP-MVP-01, -02, -05, -07..09, -16..18, -20..26; FP-FRAME-11; owned elsewhere: FP-MVP-03, -04, -13 (build), -06, -12 (design), -10 (test), -11, -14, -15 (deploy), -19 (redteam).
Depends on: P-001, P-002, P-003, P-004, P-005, P-007, P-008, P-009, P-010, P-011.
First cells: Scope document contract with amendment validator; Measurement plan contract with freeze check; Architecture context template; Feedback intake templates and weekly synthesis cell; PMF evidence pack and threshold validator; Pivot diagnostic cell template. The pre-release security review rule is a seventh need, proposed to sit with deploy.
Free cost: module work about 300 to 800 Worker requests, 60 to 150 Actions minutes, 20 to 40 chats over several cycles; product build cells are extra and likely larger. Private product repos consume metered Actions minutes (verify current limits). Survey and analytics must use free tools; user data stays out of the public repo.

## Module: launch
Status: pending (proposal).
Purpose: Make growth repeatable and operations independent of the founder, on a hardened and compliant product.
Consumes: PMF evidence pack, scope and MPL (mvp); architecture context (design, mvp); debt log (build); usage measures MET (metrics); incidents INC (maintain); release records REL (deploy).
Produces: unit economics with CAC, LTV and payback (new); hardening and compliance checklist and gap analysis (new); debt remediation sequence (new); operations inventory and load classes (new); workflow specs (new); product operating system: cadence, spec, triage, brief (new); risk entries RSK; expansion baseline MET.
Gate: Validators pass for: unit-economics inputs cite dated data and name the channel; checklist items are closed or carry an owner-recorded risk; debt log reviewed at the gate; every operations item has a named owner and class (automate, delegate, keep); baseline metrics exist before any new market. Human judgment: growth is repeatable and a gap analysis is adequate; it is not qualified legal or security review. Owner approval (P-011): `artifact` lines for economics and checklist, `stage-exit` `stage:launch`.
Failure modes guarded: MVP shortcuts coming due; founder bottleneck; deferred security and compliance; premature expansion.
Concepts: FP-LAUNCH-01..06, -08..15; with design FP-LAUNCH-07. Gap: FP-LAUNCH-16 (substitute: scheduled report scripts; a human starts chats).
Depends on: P-001, P-002, P-003, P-004, P-005, P-007, P-008, P-010, P-011.
First cells: Unit-economics contract and validator; Hardening and compliance checklist; Architecture audit and remediation sequencing templates; Operations inventory with absence of owner check; Product operating-system templates; Launch stage gate validator.
Free cost: about 200 to 500 Worker requests; 60 to 120 Actions minutes per month including reports; 15 to 30 chats, then recurring compliance cells.

## Module: scale
Status: pending (proposal).
Purpose: Build a durable business with go-to-market, enterprise readiness and a moat from domain knowledge, data and integrations.
Consumes: unit economics, operations inventory and compliance documents (launch); incidents INC (maintain); measures MET (metrics); moat review REV (redteam).
Produces: moat narrative with three evidence sections (new); bottleneck map, handoff criteria and absence drill result (new); domain and playbook files; edge-case corpus (new); enterprise readiness and gap analysis (new); go-to-market and messaging set (new); integration depth map and audit (new); scale evidence pack (new).
Gate: Validators pass for: moat narrative has expertise, integration and data sections with cited evidence and an accepted red-team REV; the domain edge-case corpus passes in CI; bottleneck map names a handler for each item and records one absence drill; the evidence pack states the chosen exit target (profitability, IPO readiness or acquisition readiness) with its measures. Human judgment: whether users would stay if an incumbent copied the product. Owner approval (P-011): `artifact` line for the pack, `stage-exit` `stage:scale`.
Failure modes guarded: untrusted delegation; unmet reliability and support expectations; missing company functions; organic growth ceiling; shallow moat.
Concepts: FP-SCALE-02..04, -06..13, -15..21; with redteam FP-SCALE-05; with maintain FP-SCALE-14; with metrics FP-SCALE-01.
Depends on: P-001, P-002, P-003, P-005, P-007, P-008, P-010, P-011.
First cells: Moat artifact contract and red-team template; Bottleneck map and absence drill; Domain files and edge-case corpus check; Enterprise gap analysis template; Go-to-market and messaging artifacts; Scale evidence pack validator.
Free cost: about 150 to 400 Worker requests; 30 to 90 Actions minutes per month; 15 to 30 chats. Hiring, payroll, accounting and legal providers are external and not free.
