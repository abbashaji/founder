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
| SD-DEPLOY-01 | The agent both gives and receives pull request reviews | p.37 | play | Independent reviewer cells | P |
| SD-DEPLOY-02 | Same review passes on every PR, findings ranked by severity | p.37 | shift | Review template applied uniformly | F |
| SD-DEPLOY-03 | Human attention moves to intent and risk | p.37 | shift | Owner reads ranked findings | F |
| SD-DEPLOY-04 | Review runs as managed service or in own CI | p.37-38 | config | Managed service is paid; free chat reviewers instead | X |
| SD-DEPLOY-05 | Review policy file: passes, severity, what to skip | p.38-39 | artifact | Review policy file | F |
| SD-DEPLOY-06 | Findings alone neither approve nor block; protection does | p.38 | governance-control | Owner approval stays the gate | F |
| SD-DEPLOY-07 | Review comments are addressed by tagging the agent | p.38 | step | Follow-up fix cells | P |
| SD-DEPLOY-08 | Repeated review findings feed the rules file | p.38 | step | Rules updated on second occurrence | F |
| SD-DEPLOY-09 | Tune the review setup monthly | p.38 | step | Monthly tuning cell | F |
| SD-DEPLOY-10 | The author agent cannot approve its own work | p.39 | governance-control | Separate reviewer chat | P |
| SD-DEPLOY-11 | Time to first review; comments resolved without human edit | p.39 | leading-metric | Git data | F |
| SD-DEPLOY-12 | Defects caught before merge versus escaping to production | p.39 | lagging-metric | Pull request history and incidents | F |
| SD-DEPLOY-13 | A hook can ask: pause until a named person approves | p.40 | governance-control | Human release authorisation step | X |
| SD-DEPLOY-14 | List the approval gates that must survive automation | p.40 | step | Gate register | F |
| SD-DEPLOY-15 | Team hooks live in the repo, non-negotiable ones in managed settings | p.40 | config | Protected and owner-controlled files | P |
| SD-DEPLOY-16 | A block explains itself and names the route to approval | p.40 | step | Validator messages | F |
| SD-DEPLOY-17 | Production deploy requires a named release authorisation | p.41 | config | Human-triggered release workflow | P |
| SD-DEPLOY-18 | Gate decisions are logged with timestamps | p.41 | governance-control | Workflow logs | P |
| SD-DEPLOY-19 | Deny reads of secrets and arbitrary network tools | p.42-43 | config | No agent access to production or secrets | P |
| SD-DEPLOY-20 | Pre-approve the safe inner loop to avoid prompt fatigue | p.42-43 | config | Not applicable to chat cells | X |
| SD-DEPLOY-21 | Lock permission rules so nobody can widen them | p.42-43 | config | Owner-only protected files | P |
| SD-DEPLOY-22 | OS-level sandbox with domain allowlist | p.42-43 | config | CI runners are ephemeral; chats have no shell | P |
| SD-DEPLOY-23 | Sandbox fails closed, no unsandboxed retry | p.43 | config | Not applicable to chat cells | X |
| SD-DEPLOY-24 | Deny credential files and strip secret variables | p.42-43 | config | Secrets never reach chats | P |
| SD-DEPLOY-25 | Only managed hooks, tool servers and plugin sources load | p.43 | config | Single allowlisted connector | P |
| SD-DEPLOY-26 | Refuse to start below an approved version floor | p.43 | config | Kit version marker check | P |
| SD-DEPLOY-27 | The example is a starting point; each deny trades capability | p.43 | step | Tailor per data class | F |
| SD-DEPLOY-28 | Waiting time at each approval gate | p.44 | leading-metric | Workflow logs | F |
| SD-DEPLOY-29 | Gate violations that reached production | p.44 | lagging-metric | Incident tracker | F |
| SD-DEPLOY-30 | Run the agent non-interactively in the pipeline for judgment steps | p.44-45 | play | No model API in CI; judgment steps become cells | X |
| SD-DEPLOY-31 | Start with read-only pipeline steps such as build triage | p.45 | step | Deterministic triage script | P |
| SD-DEPLOY-32 | Agent writes arrive as PRs through branch protection | p.45 | governance-control | Cells already work this way | F |
| SD-DEPLOY-33 | Agent jobs hold no standing production credentials | p.45-46 | governance-control | No credentials in chats | F |
| SD-DEPLOY-34 | Deploy, status and rollback exposed as scoped tools | p.45 | step | Human-triggered workflows | P |
| SD-DEPLOY-35 | Autonomy is tiered by environment | p.45 | governance-control | Dev free, staging middle, production human | P |
| SD-DEPLOY-36 | Rollback is the most rehearsed path in the pipeline | p.45 | step | Rehearsal cell in staging | P |
| SD-DEPLOY-37 | The agent acts up to the production gate, never past it | p.46 | governance-control | Core deploy rule of the system | F |
| SD-DEPLOY-38 | Share of pipeline failures triaged without paging | p.46 | leading-metric | CI logs | P |
| SD-DEPLOY-39 | Standard delivery performance measures | p.46 | lagging-metric | Deployment metrics from CI | P |
| SD-MAINTAIN-01 | Old maintenance is reactive and waits on a person | p.48 | shift | Replace waiting with triggers | F |
| SD-MAINTAIN-02 | A trigger invokes the agent with no person in the path | p.48 | shift | Trigger prepares work; a human starts the chat | X |
| SD-MAINTAIN-03 | Findings re-enter the pipeline as intent | p.48 | play | Incident intent artifact | F |
| SD-MAINTAIN-04 | Headless stages use an independent confidence gate | p.48 | governance-control | Deterministic check or reviewer cell | P |
| SD-MAINTAIN-05 | Detection stays deterministic with no model | p.49 | governance-control | Script with rolling baseline | F |
| SD-MAINTAIN-06 | Begin with one metric that has a stable baseline | p.49 | step | Starter metric choice | F |
| SD-MAINTAIN-07 | Rolling mean and deviation with run rules catch drift | p.49 | step | Detection script | F |
| SD-MAINTAIN-08 | Tiers: log at one sigma, diagnose at two, act at three | p.49-50 | config | Bands configuration file | F |
| SD-MAINTAIN-09 | Agent acts only via pull request or pre-approved runbook | p.49-50 | governance-control | Approved runbook list | P |
| SD-MAINTAIN-10 | Trigger layer: scheduled workflow, webhook or cron | p.50 | step | Actions cron | P |
| SD-MAINTAIN-11 | Stateless non-interactive run needs no one to start it | p.50 | step | Unavailable; a human starts the chat | X |
| SD-MAINTAIN-12 | The agent writes its diagnosis as intent | p.50 | step | Diagnosis cell | P |
| SD-MAINTAIN-13 | Owner triages queue: fix now, schedule or dismiss | p.50 | step | Owner triage | F |
| SD-MAINTAIN-14 | Dismissals tune the bands to cut noise | p.50 | step | Band tuning cell | F |
| SD-MAINTAIN-15 | A shipped fix adds an eval for the incident | p.50 | step | Regression task | F |
| SD-MAINTAIN-16 | Tier boundaries live in config; runbooks pre-approved | p.50 | governance-control | Version-controlled config | F |
| SD-MAINTAIN-17 | Time from band breach to triage queue | p.51 | leading-metric | Script logs | F |
| SD-MAINTAIN-18 | Findings that become fixes; repeat incidents fall | p.51 | lagging-metric | Incident tracker | F |
| SD-MAINTAIN-19 | Worked cases: flaky test, 5xx rollback, cycle-time drift | p.51 | step | Example runbooks | P |
| SD-MAINTAIN-20 | Agent as first responder in the incident channel | p.52 | play | Notification plus prepared cell; no Claude Tag | X |
| SD-MAINTAIN-21 | The channel conversation is the audit trail | p.52 | governance-control | Incident log file | P |
| SD-MAINTAIN-22 | Verify the metric is back at baseline; write the lesson | p.52 | step | Lessons file | F |
| SD-MAINTAIN-23 | Tagged tickets are triaged: small fix as PR, large as intent | p.52 | step | Triage cell | P |
| SD-MAINTAIN-24 | Human review reserved for regulated and critical code | p.6 | governance-control | Owner approval for risky cells | F |
