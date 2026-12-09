# Coverage matrix

Every concept ID of the two catalogues, mapped to the one module that will own it, or to `gap` where a paid feature or a capability chats lack blocks it. Module names come from the MODULE lines of docs/architecture.md. Checked by `python3 checks/check_coverage.py`. Same order as the catalogues; IDs are never renumbered, only appended.

| ID | Module | Note |
|---|---|---|
| FP-FRAME-01 | plan | Stage plan artifact with no headcount assumption |
| FP-FRAME-02 | plan | Stage file with four states and exit gates |
| FP-FRAME-03 | metrics | Founder-only decision queue in the founder view |
| FP-FRAME-04 | plan | Domain knowledge files that chats read |
| FP-FRAME-05 | build | Research, build and ops cell families |
| FP-FRAME-06 | idea | Research and drafting cells in free chats |
| FP-FRAME-07 | build | Build cells through the connector |
| FP-FRAME-08 | gap | Paid Cowork feature; free substitute is Actions cron scripts and a human starting chats |
| FP-FRAME-09 | kernel | Modules activated per stage via repo pin |
| FP-FRAME-10 | capacity | Free chat for questions, cells for finished files |
| FP-FRAME-11 | plan | Scope and evidence gates ahead of build cells |
| FP-FRAME-12 | metrics | Cycle times derived from git history |
| FP-IDEA-01 | idea | Build gate refuses MVP cells without approved evidence |
| FP-IDEA-02 | idea | Idea checklist with linked evidence per question |
| FP-IDEA-03 | idea | Hypothesis artifact with persona, frequency, severity |
| FP-IDEA-04 | idea | Idea gate needs links to interview notes |
| FP-IDEA-05 | idea | Three-row exit form approved by the owner |
| FP-IDEA-06 | metrics | Alarm when cells merge with zero interviews |
| FP-IDEA-07 | idea | Prototype findings kept apart from evidence |
| FP-IDEA-08 | metrics | Cell count versus evidence ratio |
| FP-IDEA-09 | redteam | Mandatory disconfirming evidence section |
| FP-IDEA-10 | redteam | Devil's advocate cell with required findings |
| FP-IDEA-11 | idea | Specificity validator on hypothesis fields |
| FP-IDEA-12 | redteam | Competitor red-team cell |
| FP-IDEA-13 | idea | Landscape artifact with four tiers |
| FP-IDEA-14 | idea | Review synthesis cell on pasted or searched reviews |
| FP-IDEA-15 | idea | Sizing artifact with sourced assumptions |
| FP-IDEA-16 | idea | Buyer map inside the market artifact |
| FP-IDEA-17 | idea | Trend artifact with tailwind or headwind tags |
| FP-IDEA-18 | idea | Research templates re-run on hypothesis change |
| FP-IDEA-19 | idea | Target profile artifact |
| FP-IDEA-20 | idea | Guide validator flags future-tense questions |
| FP-IDEA-21 | idea | Question audit cell |
| FP-IDEA-22 | idea | One guide file per persona |
| FP-IDEA-23 | idea | Interview note template with three tags |
| FP-IDEA-24 | idea | Map-reduce synthesis with supports and challenges counts |
| FP-IDEA-25 | redteam | Asymmetry check plus independent review |
| FP-IDEA-26 | gap | Sending mail needs Cowork (paid); free substitute is prospect file and drafts, human sends |
| FP-IDEA-27 | idea | Deterministic reminder report from the tracking file |
| FP-IDEA-28 | idea | Assumptions register with test status |
| FP-IDEA-29 | idea | Prototype cell scoped to one interaction |
| FP-IDEA-30 | idea | Findings artifact from five sessions |
| FP-MVP-01 | mvp | Evidence plan written before build cells |
| FP-MVP-02 | mvp | MVP scope artifact |
| FP-MVP-03 | build | Architecture rules and a debt log |
| FP-MVP-04 | build | Charter, architecture and rules files read by every cell |
| FP-MVP-05 | mvp | PMF evidence pack validated and owner-approved |
| FP-MVP-06 | design | Architecture decisions as ADRs; cells never decide |
| FP-MVP-07 | mvp | False-positive definitions in the measurement plan |
| FP-MVP-08 | mvp | Scope gate with amendment criteria |
| FP-MVP-09 | mvp | Scope artifact with amendment rule |
| FP-MVP-10 | test | Security checklist and free scanners in CI |
| FP-MVP-11 | deploy | Release needs a security review artifact |
| FP-MVP-12 | design | Architecture context artifact |
| FP-MVP-13 | build | Cell rules, know notes and a per-cell log |
| FP-MVP-14 | deploy | Review cell with fixed brief plus scanner output |
| FP-MVP-15 | deploy | Human sign-off for auth, secrets and data cells |
| FP-MVP-16 | mvp | Measurement plan frozen before launch |
| FP-MVP-17 | mvp | Targets recorded in the measurement plan |
| FP-MVP-18 | mvp | False-positive list in the plan |
| FP-MVP-19 | redteam | Red-team cell on the metrics |
| FP-MVP-20 | mvp | Intake templates and a weekly synthesis cell |
| FP-MVP-21 | mvp | Owner reads synthesis before analysis |
| FP-MVP-22 | mvp | Survey results artifact with threshold check |
| FP-MVP-23 | mvp | Effort log and owner judgment |
| FP-MVP-24 | mvp | Gate needs several cycles of evidence |
| FP-MVP-25 | mvp | Pivot decision artifact |
| FP-MVP-26 | mvp | Diagnostic cell with fixed questions |
| FP-LAUNCH-01 | launch | Launch stage gate |
| FP-LAUNCH-02 | launch | Unit-economics artifact linked to data |
| FP-LAUNCH-03 | launch | Hardening and compliance checklist |
| FP-LAUNCH-04 | launch | Operations inventory with named owners |
| FP-LAUNCH-05 | launch | Debt log reviewed at stage gate |
| FP-LAUNCH-06 | launch | Audit cell then remediation sequencing cell |
| FP-LAUNCH-07 | design | Retroactive ADR cells |
| FP-LAUNCH-08 | launch | Founder-only decision queue and stall alarms |
| FP-LAUNCH-09 | launch | Operations load artifact with three classes |
| FP-LAUNCH-10 | launch | Workflow spec artifact; running it needs a scheduler |
| FP-LAUNCH-11 | launch | Compliance workstream inside the cell plan |
| FP-LAUNCH-12 | launch | Gap analysis cell; not a substitute for qualified review |
| FP-LAUNCH-13 | launch | Compliance documents updated by recurring cells |
| FP-LAUNCH-14 | launch | Expansion gate requiring baseline metrics |
| FP-LAUNCH-15 | launch | Operating-system artifact with four parts |
| FP-LAUNCH-16 | gap | Needs a scheduler chats lack; free substitute is Actions cron report scripts |
| FP-SCALE-01 | metrics | Founder view highlights founder-only work |
| FP-SCALE-02 | scale | Scale stage gate |
| FP-SCALE-03 | scale | Moat artifact with three evidence sections |
| FP-SCALE-04 | scale | Scale gate evidence pack |
| FP-SCALE-05 | redteam | Moat narrative reviewed by a red-team cell |
| FP-SCALE-06 | scale | Bottleneck map and handoff criteria |
| FP-SCALE-07 | scale | Domain knowledge and playbook files |
| FP-SCALE-08 | scale | Enterprise readiness documents |
| FP-SCALE-09 | scale | Function checklists; providers are external |
| FP-SCALE-10 | scale | GTM artifacts set |
| FP-SCALE-11 | scale | Messaging architecture artifact |
| FP-SCALE-12 | scale | Bottleneck map and absence drill |
| FP-SCALE-13 | scale | Enterprise gap analysis artifact |
| FP-SCALE-14 | maintain | Detection and incident logging with free monitoring |
| FP-SCALE-15 | scale | Domain files and policy files; no skills feature assumed |
| FP-SCALE-16 | scale | Domain edge-case corpus checked in CI |
| FP-SCALE-17 | scale | Feedback loop design artifact; no model training here |
| FP-SCALE-18 | scale | Moat narrative artifact |
| FP-SCALE-19 | scale | Integration depth map |
| FP-SCALE-20 | scale | Audit artifact with switching-cost estimate |
| FP-SCALE-21 | scale | Demo and docs cells |
| SD-FRAME-01 | plan | Plan around human-speed stages, not coding |
| SD-FRAME-02 | metrics | Waiting time between stages from git |
| SD-FRAME-03 | plan | Stage map with owners and handoffs |
| SD-FRAME-04 | test | Layered checks replace per-line review |
| SD-FRAME-05 | metrics | Cycle-time view by stage |
| SD-FRAME-06 | deploy | Risk-tiered review rules |
| SD-FRAME-07 | design | Pre-approved policies encoded as files |
| SD-FRAME-08 | test | Free scanners in CI ahead of human review |
| SD-FRAME-09 | trace | Accepted artifacts trigger the next stage |
| SD-FRAME-10 | kernel | Gates in CI instead of meetings |
| SD-FRAME-11 | deploy | Owner approvals at gates |
| SD-FRAME-12 | trace | Artifact chain in git |
| SD-FRAME-13 | trace | Trace from intent to release |
| SD-FRAME-14 | trace | Owner approval ledger |
| SD-FRAME-15 | kernel | Uniform play template for modules |
| SD-FRAME-16 | kernel | Module prerequisite graph |
| SD-FRAME-17 | plan | Manual first, triggers later |
| SD-FRAME-18 | trace | Source-of-truth declaration per artifact type |
| SD-FRAME-19 | trace | Link IDs both ways as the minimum |
| SD-PLAN-01 | plan | Intent artifact |
| SD-PLAN-02 | plan | Three entry routes into one intake format |
| SD-PLAN-03 | plan | Planning chat prompt asks scope, users, constraints |
| SD-PLAN-04 | plan | Intent template plus validator |
| SD-PLAN-05 | plan | Template and policy files; skills not assumed |
| SD-PLAN-06 | kernel | Cell commit via the kit connector |
| SD-PLAN-07 | plan | Intent folder in the product repo |
| SD-PLAN-08 | plan | Owner review step before commit |
| SD-PLAN-09 | plan | Git history as evidence of author and time |
| SD-PLAN-10 | trace | Ledger entry plus status |
| SD-PLAN-11 | metrics | Time to committed intent, derived from git |
| SD-PLAN-12 | metrics | Accepted share and spec changes from git |
| SD-DESIGN-01 | design | One spec-writing cell |
| SD-DESIGN-02 | design | Policy files in the cell read list |
| SD-DESIGN-03 | design | Spec artifact with concerns section |
| SD-DESIGN-04 | gap | Design tool is beta and paid; free substitute is describing the mock in chat |
| SD-DESIGN-05 | design | Spec prompt template |
| SD-DESIGN-06 | design | Trigger prepares proposal; human starts chat |
| SD-DESIGN-07 | design | Review checklist |
| SD-DESIGN-08 | design | Concerns table with owner and answer |
| SD-DESIGN-09 | trace | Paired files with trace links |
| SD-DESIGN-10 | trace | Approval ledger |
| SD-DESIGN-11 | design | Policy versions recorded in the spec |
| SD-DESIGN-12 | metrics | Git timestamps intent to spec |
| SD-DESIGN-13 | metrics | Spec commits after first plan commit |
| SD-BUILD-01 | build | Plan before code inside each cell |
| SD-BUILD-02 | build | Read-only planning step in the cell |
| SD-BUILD-03 | build | Plan artifact |
| SD-BUILD-04 | build | Plan review prompt |
| SD-BUILD-05 | build | Self-sufficiency check |
| SD-BUILD-06 | build | Validator compares plan and diff |
| SD-BUILD-07 | build | Plan accepted before implementation cells |
| SD-BUILD-08 | metrics | Attempts per cell from git |
| SD-BUILD-09 | metrics | Heals and reopens from git |
| SD-BUILD-10 | build | Cells already run unattended; no editor |
| SD-BUILD-11 | build | Autonomy tiers per cell risk |
| SD-BUILD-12 | build | Artifact-based review |
| SD-BUILD-13 | build | Project rules file read by every cell |
| SD-BUILD-14 | build | Short rules file |
| SD-BUILD-15 | build | Rules changes reviewed like code |
| SD-BUILD-16 | build | Size validator for the rules file |
| SD-BUILD-17 | metrics | Repeated mistakes and first-merge time from git |
| SD-BUILD-18 | build | Policy files with named owners |
| SD-BUILD-19 | build | Policy-versus-rule test |
| SD-BUILD-20 | build | Policy files in repo; trigger test cell |
| SD-BUILD-21 | build | Validator behind each policy |
| SD-BUILD-22 | metrics | Findings by policy from reviews |
| SD-BUILD-23 | build | Gate path rules and secret scan in CI |
| SD-BUILD-24 | build | Cheap validators per cell |
| SD-BUILD-25 | capacity | Parallel cells run by different teammates |
| SD-BUILD-26 | test | Reviewer and verifier cells |
| SD-BUILD-27 | capacity | Concurrency bounded by reviewers |
| SD-BUILD-28 | metrics | Cell concurrency against rework |
| SD-BUILD-29 | metrics | Merged cells per person |
