# Reviews, follow-ups and handoffs

A **review** gives another agent the text you choose to share. A **handoff** lets another agent continue in the same folder. Both run through the receiving agent’s command-line tool (CLI). The session may only appear in the terminal.

## Sign in

Install the helpers with `--collaboration`. The sending app needs permission to run Python locally. Check each receiver’s CLI version and sign-in. Let the user finish login directly with the provider. Never collect login codes.

| Receiver | Sign in if needed | Check |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/codex/cli) | `codex login` | `codex login status` |
| [Claude Code](https://code.claude.com/docs/en/setup) | `claude auth login` | `claude auth status` |
| [Antigravity](https://antigravity.google/docs/getting-started/?tab=cli) | `agy login` | `agy login --status` |

Use ChatGPT sign-in for Codex, a direct Claude account and the default Antigravity configuration. The helper omits API keys from the environment it passes to each CLI. Existing account settings still apply. Check costs before sending anything.

## Save defaults

Each agent’s model and effort settings apply across folders for this local user. You can check and save them from any folder. For personal setup without a project, use a spare folder for the sample request.

Ask which model and effort to use for each receiver. Check the exact values in that client. Set `MODEL_ID` and `EFFORT` before running this example for Claude.

```sh
agent="$HOME/.agents/.workspace/agent.py"
python3 -I "$agent" status
python3 -I "$agent" configure claude "$MODEL_ID" "$EFFORT"
printf '%s\n' 'Which claim needs evidence?' | python3 -I "$agent" ask claude --dry-run
```

Repeat for the other selected agents. Use `--replace` only for an approved change. Status shows installed tools and saved choices. Verify login, quota and model access with an approved sample request.

## Choose a command

Work in the task folder. Run `python3 -I "$agent"` followed by one command below. Send the question or brief through standard input. Add `--dry-run` to preview a review, question, follow-up or handoff. Check the exit status and each JSON result.

| Command | What happens |
| --- | --- |
| `review claude agy` | Two fresh, independent reviews run in parallel. |
| `ask codex` | Start a new conversation for a second opinion. |
| `follow HANDLE` | Continue the same review or discussion. |
| `list` or `show HANDLE` | Find a task in this folder or get the command to resume a handoff. |
| `handoff agy --source claude` | Start Antigravity in Claude’s folder with read-only access. |
| `handoff codex --source agy --edit` | Let Codex make the changes the user approved. |

`HANDLE` is the local task reference returned by the helper. Match the task and agent before resuming. The folder, Git branch and commit must still match. Follow-ups also require the same model and effort. If several tasks fit, ask the user.

Reviewers start in an empty folder. Include the relevant text, evidence or diff, up to 40,000 characters. A file path alone won’t work. Include any approved updates when following up. See [review examples](../skills/workspace-consult/SKILL.md).

## Hand off a task

1. Pause the sender. Verify the folder, branch, pending changes and ownership. Keep one writer at a time.
2. Use the current source session ID. If you cannot verify it, stop automated transfer and offer to share a brief manually.
3. Send up to 12,000 characters covering the goal, decisions, files to preserve, checks and next step. Keep history off unless separately approved.
4. Check `accepted`, errors and the actual files. If interrupted, check for a live session or edits before retrying. The helper’s lock covers dispatch only.

Resume from the same folder using the returned command. Interactive sessions use the client’s normal permissions.

| Client | Current session | Resume a handoff |
| --- | --- | --- |
| Codex | `CODEX_THREAD_ID` | `codex resume ID` |
| Claude Code | `CLAUDE_CODE_SESSION_ID` | `claude --resume ID` |
| Antigravity | `ANTIGRAVITY_CONVERSATION_ID` | `agy --conversation ID` |

## Optional conversation access

By default the receiver gets a brief and a source reference. Use `--history` only when the user approves sharing the filtered conversation with that recipient. Use a brief alone for sensitive or mixed conversations. Filtering can miss secrets.

History requires the live sender’s session ID. If you supply an ID through `--session` alone, the receiver gets just the brief and reference. Check `history_available` before promising access. See [handoff and lookup examples](../skills/workspace-handoff/SKILL.md).

### Technical details

- The helper reads local Codex, Claude Code or Antigravity CLI records. It selects visible messages and filters common secret patterns. Missing, unreadable or unsupported records and exports over 512,000 bytes fall back to the brief.
- A private file holds the filtered text during the first turn. Normal exit removes it. Later lookups require the accepted recipient’s session and folder. They return up to eight messages at a time and exclude messages after the handoff. If earlier messages change, lookup stops.
- `~/.agents/.workspace/sessions/` stores preferences, IDs, paths and transfer details. Providers may retain the text they receive. Other programs running as the same local user may access these files. Keep them private.
