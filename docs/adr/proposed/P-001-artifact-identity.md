# P-001: Artifact identity and front-matter

Status: proposed
Date: 2026-12-10
Supersedes: none

## Context
The architecture says modules never call each other: they read accepted artifacts and write their own (charter principle 3). That only works if every artifact can be found, typed and traced without knowing which module wrote it. The trace module must follow intent to spec, cell, review, release and incident in both directions, and the coverage of concepts such as SD-PLAN-01 (intent captured as a version-controlled artifact) and FP-IDEA-01 (problem hypotheses before building) depends on stable references.

Constraints: H-3 (stateless chats; all state in git, so identity must be derivable from files alone), H-1 and H-5 (no database or paid index; checks must run in free CI minutes), H-6 (a merge is not an approval, so status must not be confused with acceptance). No model API exists in CI, so every rule below must be checkable by a deterministic script.

## Options
1. **File path is the identity.** No front-matter ID. Cheap, but renames break every trace and a reader must know folder conventions of the producing module.
2. **Random IDs (UUID) in front-matter.** Collision-free across parallel cells, but unreadable to humans and hard to cite in chat or commit messages.
3. **Typed sequential IDs (`<TYPE>-NNNN`) in front-matter, with the path derived from the ID.** Readable, greppable, validatable. Parallel cells could collide on the next number; mitigated by including the producing cell in the number reservation rule below.
4. **Typed IDs with a central counter file.** Avoids collisions but creates a hotspot every cell must edit.

## Decision
Option 3.

**ID scheme.** `<TYPE>-<NNNN>`: an uppercase type code, a hyphen, four digits. Regex: `^[A-Z]{2,4}-[0-9]{4}$`. Numbers are unique per type within one repo and never reused.

**Type registry.** `contracts/artifact-types.yaml` lists each type: code, name, owning module, folder. Initial registry: `INT` intent (plan), `SPEC` spec (design), `HYP` hypothesis (idea), `ASM` assumption (idea), `INV` interview note (idea), `EVD` evidence (idea, mvp, metrics), `SCP` scope (mvp), `MPL` measurement plan (mvp), `DEC` decision record (any), `REV` review (deploy, redteam), `REL` release (deploy), `INC` incident (maintain), `MET` metric snapshot (metrics), `RSK` pre-mortem or risk (redteam). A new type is added only by an accepted ADR.

**Number reservation.** A cell may create artifacts only with numbers its cell text names, or the next number above the highest existing on main for that type when the cell is the only one in its wave with that type in `allowed_paths`. The validator rejects duplicate IDs on main.

**Path convention.** `artifacts/<module>/<type-lowercase>/<ID>-<slug>.md`, slug `^[a-z0-9-]{1,48}$`. The ID in the filename must equal the front-matter `id`.

**Front-matter (YAML, required unless marked).**
- `id`: as above.
- `type`: a registry code matching the ID prefix.
- `module`: the registry owner of that type, or a module allowed by the registry entry.
- `title`: one line.
- `status`: one of `draft`, `proposed`, `accepted`, `superseded`, `withdrawn`.
- `traces`: list of IDs this artifact derives from; may be empty only for `INT` and `HYP`.
- `produced_by`: cell ID `C-NNN` or `owner`.
- `schema_version`: integer, starts at 1.
- `created`: ISO date.
- `supersedes` (optional): one ID of the same type.
- `concepts` (optional): list of concept IDs matching `(FP|SD)-[A-Z]+-[0-9]{2}`.

**Statuses and who changes them.** A cell may write `draft` or `proposed`. Only the owner moves an artifact to `accepted`; what that means and how it is recorded is defined by P-011, and the validator reads acceptance from there, not from this field alone. `superseded` is set only by the commit that adds the superseding artifact. `withdrawn` is owner-only.

**Immutability.** Once `accepted`, the body and all fields except `status` are frozen; the validator compares against main and rejects other changes. A change is a new artifact with `supersedes` pointing to the old one, which flips to `superseded` in the same commit. Chains must be acyclic.

**Trace validation.** For every artifact: each `traces` entry resolves to exactly one existing file; no self-reference; no cycles; an `accepted` artifact traces only to artifacts that are accepted or superseded. Reverse links are computed, never stored.

## Consequences
Easier: any module finds inputs by type and status with a grep; the trace module builds the graph from files alone; fresh chats cite artifacts by short readable IDs. Harder: renames are forbidden in practice, and cells creating artifacts must respect the reservation rule, which planners must honour when publishing waves. The validator is a single script over the repo: a few seconds of free CI per run, no Worker, KV or Durable Object use.

## Open points
- Is four-digit numbering enough per product repo, or should the pattern allow growth?
- Should interview notes containing customer data live only in private product repos, with the public repo holding toy examples?
- Exact acceptance semantics and ledger format: P-011. Body formats per type: P-002.
- Concept IDs cited above must be checked against the catalogue by the consistency review.
