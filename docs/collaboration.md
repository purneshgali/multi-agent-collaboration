# Reviews, follow-ups and handoffs

A **review** gives another agent the text you choose to share. A **handoff** lets another agent continue in the same folder with read-only access unless you explicitly allow edits. Both run through the receiving agent’s command-line tool (CLI). The session may only appear in the terminal.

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

Run these commands from the task folder. For reviews, questions and handoffs, pass the brief through standard input and preview with `--dry-run`. Check the exit status and each JSON result.

A review or follow-up can include up to 40,000 characters, counting the question and the approved text or diff together. The reviewer starts in an empty folder. If the change is too large, agree on which parts to send and report what the review covered.

| Goal | Follow these instructions |
| --- | --- |
| Get a fresh review or second opinion, or return to the same discussion | [Review and follow-up commands](../skills/workspace-consult/SKILL.md) |
| Ask Codex to use a browser or desktop app | [Codex desktop commands](../skills/workspace-consult/SKILL.md#codex-desktop) |
| Let another agent continue in the same folder | [Handoff commands and permissions](../skills/workspace-handoff/SKILL.md#transfer-the-task) |
| Read approved messages from before a handoff | [Conversation lookup](../skills/workspace-handoff/SKILL.md#look-up-earlier-messages) |

A task reference (`HANDLE`) is tied to the folder and, in Git, the branch and commit. For a follow-up on the same commit, include any uncommitted edits the reviewer needs to see. Start a new review after a commit. For a handoff, keep one writer active. The helper locks the folder only while it sends the request.

## Ask Codex desktop

On macOS, enable collaboration with Codex and sign in to a Codex CLI that supports [codex queue](https://learn.chatgpt.com/docs/developer-commands#codex-queue). The sending app needs permission to run the helper and read local Codex session data.

**Connect once.** After setup or upgrade, open a new local chat in Codex desktop. Give it this prompt.

> Save this chat for Computer Use requests from my other agents. Run `python3 -I ~/.agents/.workspace/agent.py desktop-setup` here and confirm it worked.

If the first message isn’t available yet, finish that turn and repeat the setup request in the same chat. Codex saves its own thread ID and a message ID in `~/.agents/.workspace/sessions/desktop.json`. Keep Codex open and reserve that chat for these requests. It keeps its context, model and permissions.

**From Claude Code or Antigravity**, ask Codex to use Computer Use. Specify the app or page and allowed actions. The [shared skill](../skills/workspace-consult/SKILL.md#codex-desktop) sends the request and waits for its answer. You don’t need to supply a session ID. Keep requests short and non-sensitive because the text appears in local process arguments.

If the saved chat can’t be verified, stop. Never guess another chat. To switch, ask the new Codex chat to run `desktop-setup --replace` with the same helper. To forget the connection, use `desktop-setup --clear`. Neither command deletes conversations or changes app permissions.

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
