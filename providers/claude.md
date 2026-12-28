# Claude Code

For a missing CLI, install the stable channel from the [official setup guide](https://code.claude.com/docs/en/setup). Verify `claude --version`, `claude --help` and `claude auth status`. Use `claude auth login` for user sign-in. Check account and provider before sending content.

Use the calling skill's precautions. Pass the brief on standard input. Add `--model MODEL --effort EFFORT` when configured, using supported values.

- **Review** using `claude -p --safe-mode --restricted --strict-mcp-config --permission-mode plan --tools "" --output-format json`. The empty tool list matters.
- **Follow-up** with the same options and `--resume ID`.
- **Handoff** from the agreed folder using `claude -p --safe-mode --strict-mcp-config --permission-mode plan --tools "Read,Grep,Glob" --output-format json`. Only for approved edits use `--permission-mode acceptEdits` and `--tools "Read,Grep,Glob,Edit,Write"`. If tools are unavailable or require consent, report the block.
- **Result** requires a successful result, no error or relevant permission denial, a nonempty `result` and a single `session_id`. Check `modelUsage` for an explicit model.
- **Reference** the current sender's `CLAUDE_CODE_SESSION_ID` if exposed. For an explicit interactive continuation use `claude --resume ID` from the same directory with normal user permissions.
