# Release tests for maintainers

For everyday setup, use only [Check the setup](../AGENTS.md#check-the-setup). Run these tests separately with approval. Live calls consume quota.

Use synthetic data in disposable folders. Never redirect live profiles or copy credentials. Keep results private. Record versions, expected and observed results and blocked cases. Distinguish a local trial using signed-in apps from a clean global install.

## Setup and updates

- Start from each supported app. Check new and existing tools, a rejected install, a conflict and a repeat setup. Confirm the kit can move away. Verify a shared instruction and a new skill by name in fresh chats. Check menu discovery separately.
- After linking, add a disposable copy of [decision-slides](../examples/decision-slides/SKILL.md). Edit a heading in its reference, rename the folder and skill together, then delete the copy. Check each step in fresh sessions. Verify a permanent skill still appears and no watcher or individual link was created.
- Test absent, empty and already linked Claude folders. Rehearse [upgrades](workspace.md#update) with recorded links, simulated `synced` and `.trash` contents and an existing Codex setting. Verify only the intended paths are disabled. Repeat setup, interrupt a move and roll back. Compare original bytes, targets and later edits.
- Confirm custom files, hidden entries, wrong or dangling links, unverified jobs and destination collisions stop conversion without changing the originals. Check lookup by name separately.

## Collaboration

- In each app, try “open a new chat here” with an existing project and a missing one. Check the exact worktree, including two paths with the same folder name. Expect a blank composer, no new checkout, no handoff note and no message. Do not use desktop controls just to check a sidebar for a blank chat.
- Ask for a new chat with a short question. Verify one submission or a clearly reported draft. Then request “a new chat to finish this fix” and verify a full transfer instead. Check that an ordinary review still runs in the background.

- Send one disposable [handoff](../skills/workspace-handoff/SKILL.md) to each supported local desktop app. Record sender, receiver and whether the sender could submit directly. Confirm the sidebar entry, native session reference, physical folder, branch, commit and uncommitted detail. Verify a shared skill, `git diff --check` and a harmless local test. Check that no extra worktree or CLI worker appears.
- Try an existing draft, wrong branch, changed checkout, missing UI access and an already pending transfer. Require a stop or a pending status without a duplicate submission. Confirm only explicit background transfers use the restricted CLI route. Leave approvals to the user.
- In each app, change a test word while the task is running. Verify the same run uses the correction exactly once. Repeat with an explicit queue request and verify the next run uses it. Check idle delivery, unavailable steering and uncertain delivery. Never resend or change app settings.

- From each desktop app, ask two independent reviewers about conflicting dates and a random word. Check fresh IDs, no tool use and separate replies. Ask for the word without repeating it. Verify the same IDs. Change the commit and check that stale follow-ups stop.
- Create a sibling worktree with an uncommitted detail. Check reuse and collisions. Test a requested in-repo root and reject tracked or unignored folders. Hand off read-only to another agent. Withhold a needed decision from the brief. Verify the receiver asks the original chat, then gets the answer in the same receiver session. Check acceptance, both IDs, folder, revision and unchanged edits.
- For a later question, put a random choice only in a disposable CLI session. From another desktop app use its task note to recover that choice without supplying the answer or ID. Require the exact resumed source ID. Test a wrong receiver, expired scope, missing or non-resumable source and a changed commit. No fallback to another session or transcript search. Never report recollection as an exact quote.
- Have an open Codex chat write its own handoff note. Pick it up by name in another desktop app. Check that one approved question reaches the original chat and the omitted detail comes back without changing the Computer Use connection.
- From Claude and Antigravity desktops, request different unknown values on harmless local pages. Verify two distinct new Codex sidebar IDs, separate from the routing ID. Match each browser action and result to the original sender chat. Explicitly continue one task with a third page. Require a new request ID and the same task ID. Check pending, stale, duplicate and wrong-ID results without resending.
