# Set up a shared agent workspace

Use this guide for an explicit installation request. Stay read-only for questions or reviews. Run commands from a separate copy of this kit. Keep user files, preferences, credentials and session records outside it.

## 1. Inspect before changing anything

Read [the file map](docs/workspace.md), [collaboration guide](docs/collaboration.md) and [verification steps](docs/verification.md). Inspect the installer and selected skills. Check the OS, Python 3.9+, Git 2.31+ for the tests and worktrees, symbolic links, current app versions, client home overrides and existing instructions or skills. For a Git project check status, branches and registered worktrees. Avoid credentials and transcripts.

Run the offline tests. Stop if they fail.

```sh
python3 -I -B -m unittest discover -s tests -v
```

## 2. Ask only what is unclear

Ask in one short message. Skip choices the user has already made.

- Which local apps and terminals should share instructions and skills? Start with personal files and optionally one existing project folder. Which existing rules or skills may be shared?
- Which agents should receive automated requests? Offer to install their missing CLIs. Include any other CLI the user wants for terminal use. Ask about preferred models, effort, quota and what may be shared. Start with brief-only handoffs.
- For Claude on macOS, offer automatic links for new skills. Explain that this adds a background job at login. Otherwise use manual sync.
- Offer the optional three-slide example to test each app. For Git, suggest a sibling `<repo>-worktrees/` folder. Confirm any unclear base branch or naming policy.

## 3. Preview

Example for three local apps with Claude as the only recipient and an optional test skill. Use only the selected options. For shared files alone, omit `--collaboration` and `--install-missing`.

```sh
python3 -I scripts/workspace.py plan --clients codex claude agy --collaboration --install-missing claude --example-slides
```

| Option | Effect |
| --- | --- |
| `--clients` | Choose which apps to set up. Omitting an app does not hide `~/.agents/` from apps that read it automatically. |
| `--project /path/to/folder` | Add project instructions and a skill folder. Use the absolute folder or repository root. |
| `--collaboration` | Add local helpers and skills for reviews, follow-ups and handoffs. |
| `--install-missing codex claude agy` | List only approved CLI names from the selected clients. This option applies to this run only. |
| `--example-slides` | Add a portable example with a linked layout. |
| `--watch-claude` | Create the macOS job definition. Choose a stable Python interpreter. |

- Explain the files, links, project edits, proposed installers and any background job. Ask before sharing existing private content.
- Stop on conflicts. Back up originals privately before an approved manual migration. Preserve client-specific rules and preview again after resolving conflicts.
- Use standard client homes and one project per installation. A writing or research folder needs no Git repository.

## 4. Apply the agreed plan

Repeat the same command with `apply` in place of `plan` after approval. The installer creates shared folders, starter instructions, client links and a task skill. It preserves existing shared instructions. Record agreed worktree settings in personal guidance if needed.

For each requested CLI, setup skips installation if it finds the executable and checks `--version`. Missing tools use the vendor's current HTTPS installer with curl and a shell as the local user. Vendor scripts can change the shell profile. Explain this before approval. Check the current vendor instructions first.

| Client | Vendor guide | User sign-in if needed | Local check |
| --- | --- | --- | --- |
| Codex | [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) | `codex login` | `codex login status` |
| Claude | [Claude Code](https://code.claude.com/docs/en/setup) | `claude auth login` | `claude auth status` |
| AGY | [Antigravity CLI](https://antigravity.google/docs/getting-started/?tab=cli) | `agy login` | `agy login --status` |

Let the user complete sign-in in the vendor app. Never collect login codes. If a command is missing from the shell, run `doctor` and use the absolute path it reports. The kit does not install desktop apps. If a vendor fails or changes a planned path, inspect what remains and preview again. Installed programs can remain after a failure.

For automation, [configure each receiving agent](docs/collaboration.md#configure-each-selected-provider). Check status, save the approved model and effort and preview an ask request with `--dry-run`. Keep settings private. Verify access with an approved sample before reporting readiness.

For an approved macOS watcher, check for an existing job with the label below. Never replace an unrelated job. If absent, load the new job and check it.

```sh
launchctl bootstrap "gui/$(id -u)" "$HOME/Library/LaunchAgents/local.multi-agent-collaboration.link-skills.plist"
launchctl print "gui/$(id -u)/local.multi-agent-collaboration.link-skills"
```

## 5. Verify and report

```sh
python3 -I scripts/workspace.py doctor
python3 -I scripts/workspace.py plan
```

Expect no pending file changes. Run the [acceptance checks](docs/verification.md) separately in every selected terminal and desktop app. Ask before live calls unless already authorized. Report what passed, failed, was skipped or blocked. Include where to edit, how new skills appear, the worktree location and [how to undo changes](docs/verification.md#remove-the-installation). Do not publish, commit or push during setup.
