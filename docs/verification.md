# Release tests for maintainers

For everyday setup, use only [Check the setup](../AGENTS.md#check-the-setup). Run these tests separately with approval. Live calls consume quota.

Use synthetic data in disposable folders. Never redirect live profiles or copy credentials. Keep results private. Record versions, expected and observed results and blocked cases. Distinguish a local trial using signed-in apps from a clean global install.

## Setup and updates

- Start from each supported app. Check new and existing tools, a rejected install, a conflict and a repeat setup. Confirm the kit can move away. Verify a shared instruction and a new skill by name in fresh chats. Check menu discovery separately.
- Try [decision-slides](../examples/decision-slides/SKILL.md) with its reference. Change a heading centrally and confirm each agent uses the new version. Test a rename and a collision.
- Rehearse [upgrades](workspace.md#from-v03x) with both linked and mixed Claude skills folders. Compare existing files and backups. Test an edited file, interrupted update and removal. Preserve all user content and sign-ins.

## Collaboration

- From each desktop app, ask two independent reviewers about conflicting dates and a random word. Check fresh IDs, no tool use and separate replies. Ask for the word without repeating it. Verify the same IDs. Change the commit and check that stale follow-ups stop.
- Create a sibling worktree with an uncommitted detail. Check reuse and collisions. Test a requested in-repo root and reject tracked or unignored folders. Hand off read-only to another agent. Withhold a needed decision from the brief. Verify the receiver asks the original chat, then gets the answer in the same receiver session. Check acceptance, both IDs, folder, revision and unchanged edits.
- For a later question, put a random choice only in a disposable CLI session. From another desktop app use its task note to recover that choice without supplying the answer or ID. Require the exact resumed source ID. Test a wrong receiver, expired scope, missing or non-resumable source and a changed commit. No fallback to another session or transcript search. Never report recollection as an exact quote.
- Have an open Codex chat write its own handoff note. Pick it up by name in another desktop app. Check that one approved question reaches the original chat and the omitted detail comes back without changing the Computer Use connection.
- From two senders, use the saved Codex chat to retrieve different hidden headings on harmless local pages. Check the actual browser actions and corresponding replies in the sending apps. Test pending, stale and wrong-ID results without resending.
