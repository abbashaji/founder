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
