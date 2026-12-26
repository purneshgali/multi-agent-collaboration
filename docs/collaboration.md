# Set up collaboration

## Configure each selected provider

Install with `--collaboration`. Each receiver needs its signed-in CLI. A desktop sender needs to run the local helper and access the task folder. For a handoff it also needs a verified source session ID. If the app cannot provide one, share an approved brief manually without claiming session continuity.

Automated reviews run in a separate, restricted session. Include the approved slide text or checklist in the request. Do not assume a reviewer can load a personal skill, plugin or file from the sender's app.

Run from an ordinary task folder or the intended checkout. Map Claude to `claude`, Codex to `codex` and Gemini or Antigravity to `agy`. Check the installed version, launch permissions, local account, model ID and effort. Use exact IDs reported by the installed client. Ask which defaults the user wants. Do not assume the same model exists on another machine.

```sh
agent="$HOME/.agents/.workspace/agent.py"
python3 -I "$agent" status
python3 -I "$agent" configure claude "$MODEL_ID" "$EFFORT"
```

Repeat with the other selected client names and their own approved values. An existing preference needs `--replace` to change it. Status reports executable discovery and saved defaults. It cannot confirm login, quota or model availability. Verify each with one approved synthetic test. Never place credentials in these settings.

The local adapters target the standard Codex ChatGPT login, first-party Claude login and default Antigravity CLI configuration. The helper leaves API keys out of the environment it passes to the CLI. Local account settings still apply. Leave them unchanged and check costs before use.

## Choose the operation

All requests use standard input. Append `--dry-run` to review, ask, follow or handoff for a local preview. Check command status and every JSON result. Use the exact working folder for all related operations.

| Operation after `python3 -I "$agent"` | Behavior |
| --- | --- |
| `review claude agy` | Run two independent read-only reviews concurrently. Supply a scoped excerpt or diff. |
| `ask codex` | Start an independent discussion. Supply the question and evidence. |
| `follow HANDLE` | Resume the same provider session with the saved route. The reviewer has only the supplied material. |
| `list` or `show HANDLE` | Find matching local task references. A handoff includes the native interactive resume command. |
| `handoff agy --source claude` | Start a read-only recipient in the same folder. Supply a brief of at most 12,000 characters. |
| `handoff codex --source agy --edit` | Authorize the recipient to make the already approved changes. |
| `history HANDLE SOURCE_ID --find WORD` | Search an approved source conversation from the matching recipient. Use `--before INDEX` to page backward. |

A new question or review starts a new conversation. Resume by handle only when the user means the same discussion. The folder identity, Git branch and commit when applicable, and saved model and effort must still match. Changed uncommitted files are not automatically sent. Supply any approved updates yourself. If the user switches to a different provider, use a handoff.

## How transfer works

1. Pause the original writer. Verify the current folder, exact checkout, existing changes and task scope.
2. Send the minimum brief. Include decisions, files to leave alone, verification and an actionable next step. Use the sending client's actual session. If no verified ID is available, stop.
3. The helper takes a nonblocking lock during dispatch. It starts the recipient in the same folder, records verified native IDs and checks for explicit acceptance. The lock does not prevent a human or an unrelated tool editing the files. Keep the sender paused while the recipient owns the task.
4. Verify the response and the files. Acceptance does not prove completion. For interactive approvals, use the returned resume command from the same folder. An interrupted or failed call can leave a live session or edits. Inspect before trying again.

| Provider | Session source | Native continuation |
| --- | --- | --- |
| Codex | `CODEX_THREAD_ID` | `codex resume ID` |
| Claude Code | `CLAUDE_CODE_SESSION_ID` | `claude --resume ID` |
| Antigravity CLI | `ANTIGRAVITY_CONVERSATION_ID` | `agy --conversation ID` |

Results are local CLI sessions. They may not appear in a desktop sidebar. Interactive resumes use the client's normal permissions. The helper never uses a global “last session” shortcut.

## Conversation access is optional

The default sends only a brief and source reference. A user-approved `--history` transfer requires the source ID exposed by the live host. The source user must be comfortable sharing all filtered messages with the recipient. Do not enable it for sensitive or mixed conversations. An explicit ID supplied on the command line alone cannot enable history.

The helper reads known local Codex thread records, Claude Code JSONL or Antigravity CLI conversation records. These formats can change. It selects visible text, excludes tool and reasoning records and withholds common secret patterns. The filter is heuristic. If records are missing, unsupported, unparseable or larger than 512,000 encoded bytes, the recipient gets the brief. Confirm `history_available` before claiming history access.

On an eligible transfer, a private temporary file is available during the first turn. It is removed on normal exit. Later lookups re-read the source up to the recorded cutoff, verify the digest and require the accepted receiver's session and folder. Results contain at most eight messages per page. A changed prefix invalidates lookup. The helper stores IDs, local paths, preferences and transfer metadata in `~/.agents/.workspace/sessions/`. It does not save prompts, replies or transcripts there. Provider histories may retain transmitted text.

These checks prevent accidental mix-ups. They do not establish a security boundary between programs running as the same OS user. Do not give another person access to this state or expose it to a shared repository.
