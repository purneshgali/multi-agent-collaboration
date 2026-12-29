# Antigravity

## Desktop chats and handoffs

On **This Computer**, select the project for the exact worktree. If missing, use [New Project → Add Folder](https://antigravity.google/docs/getting-started/) for that existing folder. Start a **New Conversation** directly in the folder. Check the branch and project before sending. A CLI project selection alone does not open a desktop chat.

## CLI reviews and background tasks

For a missing CLI use the [official installation guide](https://antigravity.google/docs/getting-started/?tab=cli) for the stable release. Check `agy --version`, `agy --help`, `agy login --status` and `agy models`. Use `agy login` for user sign-in. Confirm the intended account, model provider and credit settings.

Use the calling skill's precautions. Use `--model MODEL` for a selected model. Some IDs include effort. Add `--effort EFFORT` only for a supported combination.

- **Review** using `agy --no-server --mode plan --sandbox --settings '{"useG1Credits":false,"allowNonWorkspaceAccess":false,"permissions":{"deny":["command(*)","mcp(*)","read_url(*)","execute_url(*)","write_file(*)","read_file(*)"]},"toolPermission":"request-review"}' --input-format stream-json --output-format stream-json`.
- Send one JSON line on standard input with `event` set to `user` and `message.content` set to the brief. Example input is `{"event":"user","message":{"content":"Check the dates."}}`. Encode quotes and newlines as JSON data. Close input.
- **Follow-up** with the same options and `--conversation ID`.
- **Background handoff only** from the agreed folder with the same format. Remove only `read_file(*)` from the denied list for reading. For approved edits also remove `write_file(*)`, omit the request-review override and use `--mode accept-edits`. Keep other restrictions.
- **Result** requires matching initial and final `conversation_id`, the selected model when specified, final `result.status` of `SUCCESS`, no denied actions and a nonempty `result.response`. Reject tool or subagent steps in a review.
- **Reference** the current sender's `ANTIGRAVITY_CONVERSATION_ID` if available. Resume interactively with `agy --conversation ID` only when requested. A remote conversation ID may have no local equivalent.
- A desktop conversation may be unavailable to the CLI. For a live handoff, return the question to the original chat.
