# Charter

## Purpose
`founder` is a modular companion system that takes a startup from idea to scale. It covers every concept of two Anthropic playbooks: *The Founder's Playbook* (Idea, MVP, Launch, Scale) and *The AI-Native SDLC Playbook* (Plan, Design, Build, Test, Deploy, Maintain). Coverage is proven by a CI-checked matrix (`docs/concepts/coverage.md`), not asserted.

It runs on the Blueprint Panel engine (repo `abbashaji/panel`, left untouched). Stateless chats claim cells through the kit connector. GitHub is the only database.

## Users
A founder (the owner) and a small team. Each teammate runs free claude.ai chats in a browser. The owner is the only approver of decisions, stage exits and releases.

## Hard constraints
Every design must respect all of them. A design that cannot is rejected or redesigned, never waived silently.

- **H-1 Free infrastructure.** 100 percent free: GitHub, Cloudflare free plan, free CI minutes. No paid service anywhere.
- **H-2 Free chats are the workers.** AI work happens in free claude.ai chats in teammates' browsers. No API, no Claude Code, no Cowork, no Claude Tag.
- **H-3 Stateless and context-limited.** A chat can end at any time and is replaced by a fresh one. All state lives in git. A cell must fit one chat context.
- **H-4 Humans start every chat.** Nothing invokes a model automatically. Triggers are deterministic code that prepare work; people start it.
- **H-5 Free-tier limits are real.** Cloudflare Workers, KV and Durable Object daily quotas and GitHub Actions minutes can run out. Every module declares its budget. All numbers are marked 'verify current limits' until checked against the provider's page.
- **H-6 Humans stay accountable.** Judgment calls (scope, stage exit, release, decisions) are approved by the owner. A merge is not an approval.

## Non-goals
- Replacing the panel engine or changing its kernel before phase 4 (see D-007).
- Autonomous operation without a human.
- Storing customer personal data in the public repo.
- Copying the playbooks' text. Concepts are catalogued in our own words.

## Principles
1. The repo is the memory. If it is not in git, it does not exist for the next chat.
2. Cells never decide. They execute, or they propose an ADR and stop.
3. Modules touch each other only through accepted artifacts, never internals.
4. Prefer deterministic checks to model judgment; keep model judgment visible and human-approved.
5. Plan in rolling waves: detail only the next wave.

## Success test
A fresh chat given only this repository can explain the project, name the next cell, and continue the work without contradicting a recorded decision. The owner runs this cold-start drill (see `docs/CONTINUE.md`) after each phase.
