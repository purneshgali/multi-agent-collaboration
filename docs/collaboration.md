# Reviews, follow-ups and handoffs

A **review** gives another agent the text you choose to share. A **handoff** lets another agent continue in the same folder. Both run through the receiving agent’s command-line tool (CLI). The session may only appear in the terminal.

## Sign in

Install the helpers with `--collaboration`. Only the three clients below can receive automated requests. The sending app needs permission to run Python locally. A handoff also requires a supported sender and a verified session ID. Check each receiver’s CLI version and sign-in. Let the user finish login directly with the provider. Never collect login codes.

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

Repeat for the other selected agents. Use `--replace` only for an approved change. Status shows installed tools and saved choices. Use the [first live request](verification.md#check-optional-collaboration) to verify access.

## Choose a command

Work in the task folder. Send the request through standard input. Use `--dry-run` to preview it. Check the exit status and each JSON result.

| Goal | Follow these instructions |
| --- | --- |
| Get a fresh review or second opinion, or return to the same discussion | [Review and follow-up commands](../skills/workspace-consult/SKILL.md) |
| Let another agent continue in the same folder | [Handoff commands and permissions](../skills/workspace-handoff/SKILL.md#transfer-the-task) |
| Read approved messages from before a handoff | [Conversation lookup](../skills/workspace-handoff/SKILL.md#look-up-earlier-messages) |

A task reference (`HANDLE`) is tied to the folder and, in Git, the branch and commit. For a follow-up on the same commit, include any uncommitted edits the reviewer needs to see. Start a new review after a commit. For a handoff, keep one writer active. The helper locks the folder only while it sends the request.

## Ask Codex desktop

This experimental macOS feature needs collaboration enabled with Codex, a signed-in CLI that supports [queue](https://learn.chatgpt.com/docs/developer-commands#codex-queue), and a local Codex chat. It uses that chat’s model, context and permissions. The desktop app may ask for [Computer Use approval](https://learn.chatgpt.com/docs/computer-use). The sending app must be able to run the helper and read local Codex session data.

1. Open a fresh local chat in Codex. Ask it to reply with its current thread ID. Keep the app running and reserve that chat for this task.
2. From Antigravity or Claude Code, name that thread and the exact task. For example, “Ask Codex desktop in thread THREAD_ID to use Computer Use to check the public demo page. Tell me what the Export button says. Don’t click it. Bring the answer back here.”
3. Approve only the intended request. Your agent can [retrieve its reply](../skills/workspace-consult/SKILL.md#codex-desktop) in the original chat. If you prefer to review the message in Codex first, ask for an unsent draft instead.

Use short, non-sensitive text. Briefs pass through local process arguments or a desktop link. The helper records a request hash and thread ID locally. It reads only a matching turn’s final answer for return. The local history format may change. If access is blocked, check Codex directly. Never give another app unrestricted access to your chats.

## Resume a handoff

If the sender cannot verify its current session ID, offer to share a brief manually. After a handoff, resume from the original folder using the returned command. Interactive sessions use the client’s normal permissions.

| Client | Current session | Resume a handoff |
| --- | --- | --- |
| Codex | `CODEX_THREAD_ID` | `codex resume ID` |
| Claude Code | `CLAUDE_CODE_SESSION_ID` | `claude --resume ID` |
| Antigravity | `ANTIGRAVITY_CONVERSATION_ID` | `agy --conversation ID` |

## Optional conversation access

History requires the live sender’s session ID. A manually supplied ID alone can only send a brief and reference. Filtering can miss secrets. Follow the [handoff skill](../skills/workspace-handoff/SKILL.md) for consent and lookup steps.

### Technical details

- The helper reads local Codex, Claude Code or Antigravity CLI records. It selects visible messages and filters common secret patterns. Missing, unreadable or unsupported records and exports over 512,000 bytes fall back to the brief.
- A private file holds the filtered text during the first turn. Normal exit removes it. Later lookups require the accepted recipient’s session and folder. They return up to eight messages at a time and exclude messages after the handoff. If earlier messages change, lookup stops.
- `~/.agents/.workspace/sessions/` stores preferences, IDs, paths and transfer details. Providers may retain the text they receive. Other programs running as the same local user may access these files. Keep them private.
