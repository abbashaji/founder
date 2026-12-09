# Concept catalogue: The AI-Native SDLC Playbook

One row per distinct concept of *The AI-Native SDLC Playbook* (54 pages), in our own words. Pages are the PDF's page numbers. Free: F doable with free chats and free infra, P partly, X needs a paid feature or a capability chats lack (the free substitute is in the last text column). IDs are stable; never renumber, only append.

| ID | Concept | Pages | Kind | Artifact or behaviour | Free |
|---|---|---|---|---|---|
| SD-FRAME-01 | Writing code is no longer the bottleneck | p.3 | shift | Plan around human-speed stages, not coding | F |
| SD-FRAME-02 | Processes around the code have not sped up | p.3 | shift | Measure waiting time between stages | F |
| SD-FRAME-03 | Traditional SDLC: six stages with different owners | p.3 | shift | Stage map with owners and handoffs | F |
| SD-FRAME-04 | Old controls assumed human-paced, human-written work | p.3 | shift | Replace per-line review with layered checks | F |
| SD-FRAME-05 | Bottleneck moves to plan, review, test and deploy | p.4 | shift | Cycle-time view by stage | F |
| SD-FRAME-06 | Controls stop matching reality once agents write most diffs | p.4 | shift | Risk-tiered review rules | P |
| SD-FRAME-07 | Governance cost grows while exceptions wait for committees | p.4 | shift | Pre-approved policies encoded as files | F |
| SD-FRAME-08 | Security review capacity must scale with agent output | p.4 | shift | Free scanners in CI ahead of human review | P |
| SD-FRAME-09 | The AI-native SDLC is a loop, not a line | p.5 | shift | Accepted artifacts trigger the next stage | P |
| SD-FRAME-10 | Keep the old control objectives, automate their enforcement | p.5 | governance-control | Gates in CI instead of meetings | F |
| SD-FRAME-11 | Humans sit above the loop: instigate, direct, govern | p.5 | role | Owner approvals at gates | F |
| SD-FRAME-12 | Every stage commits an artifact the next stage reads | p.7 | artifact | Artifact chain in git | F |
| SD-FRAME-13 | The commit chain is the audit trail | p.7 | governance-control | Trace from intent to release | F |
| SD-FRAME-14 | Humans stay accountable for every judgment decision | p.7 | governance-control | Owner approval ledger | F |
| SD-FRAME-15 | Each play states change, start, steps, governance, measures | p.8 | step | Uniform play template for modules | F |
| SD-FRAME-16 | Plays are modular and adopted in dependency order | p.8-9 | step | Module prerequisite graph | F |
| SD-FRAME-17 | Prompt each step by hand first, then let accepted artifacts fire gates | p.9 | step | Manual first, triggers later | P |
| SD-FRAME-18 | Name one source of truth per artifact when legacy tools exist | p.22 | governance-control | Source-of-truth declaration per artifact type | F |
| SD-FRAME-19 | Source of truth may be repo, legacy system, or two-way links | p.22 | config | Link IDs both ways as the minimum | F |
| SD-PLAN-01 | Capture intent once in the originator's own words | p.10-11 | play | Intent artifact | F |
| SD-PLAN-02 | Intent can start from an idea, a ticket or an incident | p.11 | play | Three entry routes into one intake format | F |
| SD-PLAN-03 | Brainstorm with the AI until the idea is concrete | p.12 | step | Planning chat asks scope, users, constraints | F |
| SD-PLAN-04 | Intent template: problem, outcome, users, constraints, questions | p.12-13 | artifact | Template file plus validator | F |
| SD-PLAN-05 | Repeated intake processes are encoded reusably | p.11-12 | config | Template and policy files; skills not assumed | P |
| SD-PLAN-06 | Non-engineers commit intent through a connector without git | p.12 | step | Cell commit via the kit connector | F |
| SD-PLAN-07 | Shared version-controlled home for intent next to the code | p.12 | config | Intent folder in the product repo | F |
| SD-PLAN-08 | Owner reviews and corrects the agent's draft before commit | p.11 | governance-control | Owner review step | F |
| SD-PLAN-09 | Evidence is the committed intent with author and time | p.13 | governance-control | Git history | F |
| SD-PLAN-10 | Accept or reject decision is recorded as merge or closure | p.13 | governance-control | Ledger entry plus status | P |
| SD-PLAN-11 | Time from first conversation to committed intent | p.13 | leading-metric | Derived from git | F |
| SD-PLAN-12 | Share of intents accepted; spec changes after first spec commit | p.13 | lagging-metric | Metrics derived from git | F |
| SD-DESIGN-01 | Requirements and design collapse into one session | p.14-15 | shift | One spec-writing cell | F |
| SD-DESIGN-02 | Apply brand, security, compliance, UX policy while writing | p.15 | play | Policy files in the cell read list | P |
| SD-DESIGN-03 | Spec carries flagged areas of concern | p.15 | artifact | Spec artifact with concerns section | F |
| SD-DESIGN-04 | Mock the front end from intent before building | p.15 | step | Describe mock in chat; design tool is beta and paid | X |
| SD-DESIGN-05 | Prompt names constraints and demands flagged conflicts | p.16 | step | Spec prompt template | F |
| SD-DESIGN-06 | Codify the spec pass and trigger it on intent acceptance | p.16 | step | Trigger prepares proposal; human starts chat | P |
| SD-DESIGN-07 | Owner reviews spec against the original idea | p.16 | governance-control | Review checklist | F |
| SD-DESIGN-08 | Resolve flagged concerns with policy owners first | p.16 | governance-control | Concerns table with owner and answer | F |
| SD-DESIGN-09 | Intent and spec are committed as a pair | p.16-17 | artifact | Paired files with trace links | F |
| SD-DESIGN-10 | A human accepts the spec, consulting a tech lead if risky | p.16 | governance-control | Approval ledger | F |
| SD-DESIGN-11 | Log the spec, its prompt and policy versions in force | p.17 | governance-control | Policy versions recorded in the spec | F |
| SD-DESIGN-12 | Time from intent commit to spec commit | p.17 | leading-metric | Git timestamps | F |
| SD-DESIGN-13 | Requirements rework after build starts | p.17 | lagging-metric | Spec commits after first plan commit | F |
| SD-BUILD-01 | Nothing is implemented without an accepted plan | p.18-19 | play | Plan before code inside each cell | F |
| SD-BUILD-02 | Start in plan mode; the agent interviews the engineer | p.19 | step | Read-only planning step in the cell | P |
| SD-BUILD-03 | Plan names files, order of work and proof | p.19-20 | artifact | Plan artifact | F |
| SD-BUILD-04 | Interrogate the plan for risks and discarded options | p.19 | step | Plan review prompt | F |
| SD-BUILD-05 | A newcomer could implement from the plan alone | p.20 | step | Self-sufficiency check | F |
| SD-BUILD-06 | Update the plan in the same commit when work departs | p.20 | step | Validator compares plan and diff | P |
| SD-BUILD-07 | Plan mode blocks edits until the plan is accepted | p.20 | governance-control | Plan accepted before implementation cells | P |
| SD-BUILD-08 | Share of changes merging from the first pass | p.21 | leading-metric | Attempts per cell from git | F |
| SD-BUILD-09 | Rework cycles and diff-to-plan match | p.21 | lagging-metric | Heals and reopens from git | F |
| SD-BUILD-10 | Auto mode applies edits without per-edit prompts | p.21 | play | Cells already run unattended; no editor | P |
| SD-BUILD-11 | Auto mode becomes default as guardrails mature | p.21 | governance-control | Autonomy tiers per cell risk | P |
| SD-BUILD-12 | Review moves from watching actions to reading artifacts | p.21 | shift | Artifact-based review | F |
| SD-BUILD-13 | Rules file: conventions, commands, architecture, repeat mistakes | p.23-24 | play | Project rules file read by every cell | F |
| SD-BUILD-14 | Generate a starter, trim to new-joiner essentials | p.23 | step | Short rules file | F |
| SD-BUILD-15 | Version-control it; correct repeated mistakes in it | p.23 | step | Rules changes reviewed like code | F |
| SD-BUILD-16 | Keep it under a page | p.23 | step | Size validator | F |
| SD-BUILD-17 | Track repeated mistakes and time to first merged change | p.24 | leading-metric | Git history | F |
| SD-BUILD-18 | Skills turn institutional knowledge into applied rules | p.25 | play | Policy files with named owners | P |
| SD-BUILD-19 | Write a skill only for knowledge needing consistency | p.25 | step | Policy-versus-rule test | F |
| SD-BUILD-20 | Skills ship in the repo or a plugin; test triggering | p.25 | step | Policy files in repo; trigger test cell | P |
| SD-BUILD-21 | A skill is advisory; a hook makes it enforceable | p.26 | governance-control | Validator behind each policy | F |
| SD-BUILD-22 | Review findings citing policy should trend to zero | p.26 | lagging-metric | Findings by policy from reviews | F |
| SD-BUILD-23 | Hooks block protected paths, run lint, keep secrets out | p.27 | governance-control | Gate path rules and secret scan in CI | P |
| SD-BUILD-24 | Build-time hooks stay fast; heavy checks run later | p.27 | step | Cheap validators per cell | F |
| SD-BUILD-25 | One engineer drives parallel sessions in separate worktrees | p.27-28 | play | Parallel cells run by different teammates | F |
| SD-BUILD-26 | Subagents are scoped helpers with their own context | p.27-29 | play | Reviewer and verifier cells | P |
| SD-BUILD-27 | Start with two or three streams; limit is review capacity | p.28 | step | Concurrency bounded by reviewers | F |
| SD-BUILD-28 | Concurrent sessions per engineer while review quality holds | p.29 | leading-metric | Cell concurrency against rework | F |
| SD-BUILD-29 | Merged changes per person read with rework rate | p.29 | lagging-metric | Merged cells per person | F |
| SD-TEST-01 | Always give the agent a way to verify its own work | p.31 | play | Acceptance commands in every cell | F |
| SD-TEST-02 | Feedback loop differs from a fresh-context verifier | p.31 | play | Independent verification cell | P |
| SD-TEST-03 | Wrap checks in one command that fails non-zero | p.32 | step | Acceptance wrappers | F |
| SD-TEST-04 | List commands with healthy output in the rules file | p.32 | step | Rules file section | F |
| SD-TEST-05 | State a quantifiable target for the work | p.32 | step | Measurable acceptance | F |
| SD-TEST-06 | Fix bugs by failing test first, then pass it unchanged | p.32 | step | Test-first cells | F |
| SD-TEST-07 | UI work verified by screenshot comparison | p.32 | step | Chats have no browser; manual owner check | X |
| SD-TEST-08 | Verification is part of the definition of done | p.32-33 | step | Done means acceptance green | F |
| SD-TEST-09 | The fix must not be able to weaken its own check | p.32 | governance-control | Protected paths for tests and validators | P |
| SD-TEST-10 | Evidence is the toolchain's literal output | p.33 | governance-control | CI logs on the pull request | F |
| SD-TEST-11 | First-pass CI success for agent changes | p.33 | leading-metric | CI results from git | F |
| SD-TEST-12 | Review time per PR and change failure rate | p.33 | lagging-metric | Metrics from git and incidents | F |
| SD-TEST-13 | Evals act as stage-gate QA for agent configuration | p.34 | play | Eval cells run by humans in chats | P |
| SD-TEST-14 | Run evals when configuration or model changes | p.34 | step | No model API in CI; scheduled human-run evals | X |
| SD-TEST-15 | Start from 20 to 50 real tasks with expected outcomes | p.34 | step | Task corpus in repo | F |
| SD-TEST-16 | Gate configuration changes on the eval pass rate | p.34-35 | governance-control | Manual gate by the owner | P |
| SD-TEST-17 | Each production incident becomes a permanent eval | p.35 | step | Regression task from incident | F |
| SD-TEST-18 | Eval pass rate and incident-to-eval time | p.35 | leading-metric | Tracked list in repo | F |
| SD-TEST-19 | Regressions caught in CI versus found in production | p.35 | lagging-metric | Incident tracker | F |
