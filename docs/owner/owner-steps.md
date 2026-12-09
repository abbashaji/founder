# Owner steps

Things only the owner can do. Cells cannot write protected files, and the chat that built this has no GitHub write access. Do them in this order.

1. **Commit the decision log.** Create `docs/decisions.md` on `main` with the exact content of `docs/owner/decisions.draft.md` (GitHub web editor is enough). Until you do, new chats see decisions only in the draft.
2. **Rotate the admin key.** The current key was pasted into a chat. Generate a new one, update the Worker's `ADMIN_TOKEN` secret, and never type it into a chat again. Use the Steward one-time-code flow for chat access.
3. **After this cell merges, optionally protect the foundations.** In `blueprint.yaml` add `protected_paths` for `docs/charter.md` and `docs/architecture.md`. Do this only after C-000 is merged, otherwise this cell's own paths become invalid. Do not protect `docs/glossary.md` or `docs/open-questions.md`: the review cell C-015 appends to them.
4. **Check repository settings the gate needs.** Confirm GitHub Actions is enabled, workflow permissions allow the gate to merge pull requests, and the default branch is `main`. If the first cell fails to merge, read the panel repo's deploy notes and the failing run.
5. **Run the cold-start drill** from `docs/CONTINUE.md` in a fresh chat once wave 1 has merged.
6. **Accept proposals.** For each proposed ADR you agree with, append an entry to `docs/decisions.md` citing its P-number and the date. Do not edit existing entries. The consistency review (`docs/adr/review-wave1.md`) recommends an order.
7. **Decide the visibility of this repository.** The plan assumes public (free Actions minutes and code scanning). Verify the current GitHub terms before relying on that.
