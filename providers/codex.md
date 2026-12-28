# Codex

For a missing CLI, follow the [official install guide](https://learn.chatgpt.com/docs/codex/cli) for the current stable release. Verify `codex --version`, `codex exec --help`, `codex exec resume --help` and `codex login status`. Use `codex login` for user sign-in. Confirm the approved account and provider.

Use the common precautions in the calling skill. Feed the brief on standard input. These are argument examples for a local shell. Keep the verified executable path. Add `--model MODEL` and `-c 'model_reasoning_effort="EFFORT"'` before the final input marker for explicit preferences.

- **Review** using `codex exec --sandbox read-only --skip-git-repo-check --ignore-user-config -c 'approval_policy="never"' -c 'web_search="disabled"' --enable skip_host_skill_discovery --disable shell_tool --disable view_image --disable multi_agent --disable apps --disable hooks --disable plugins --disable image_generation --json -`.
- **Follow-up** using the same options, replacing the final `-` with `resume ID -`. Never select the latest conversation.
- **Handoff** in the agreed trusted folder using `codex exec --sandbox read-only --ignore-user-config -c 'approval_policy="never"' -c 'web_search="disabled"' --disable multi_agent --disable apps --disable hooks --disable plugins --disable image_generation --json -`. Use `workspace-write` only for authorized edits. Check the scope of shell access first.
- **Result** requires one `thread.started` ID, a completed agent message and a successful `turn.completed`. Read the last completed agent message. Check for failure events, tool activity and settings warnings. Distinguish a feature warning from a failed turn.
- **Reference** the current sender's `CODEX_THREAD_ID`. For an explicit interactive continuation in this folder use `codex resume ID` with normal user permissions.

For a handoff with restricted reads, read-only mode alone may still expose other folders. Check the installed CLI for a temporary, per-call permission profile. Before sharing an excerpt, verify that the same profile can launch the actual executable, read the agreed worktree and its Git metadata, and read a harmless test file in the transfer's context folder. Check that an unrelated test folder is inaccessible. Require observed results. If the limits cannot be verified, stop. Never edit global settings.

For a local desktop request use [Codex queue](https://learn.chatgpt.com/docs/developer-commands#codex-queue) as described in workspace-desktop. A new CLI execution doesn't inherit desktop Computer Use.
