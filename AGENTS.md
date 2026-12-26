# Set up the user’s agents

Follow these steps when the user asks for setup. For questions and reviews, stay read-only. Work from a separate copy of this kit. Keep personal files, credentials and session records out of the repository.

## 1. Check the machine

Read [where files go](docs/workspace.md#where-to-edit), the installer and the skills you plan to install. Check the OS, Python 3.9+, Git 2.31+, symbolic links, installed apps and any custom settings folders. Inspect existing instructions and links for conflicts. Leave credentials and chat histories alone.

Run the offline tests from the kit root. Stop if any fail.

```sh
python3 -I -B -m unittest discover -s tests -v
```

## 2. Ask only what you need

Group unanswered questions in one short message.

- Which desktop apps and terminals should share instructions and skills? Which existing files can they share? Start with personal files and optionally one project.
- Should agents review or take over work? Which ones should receive requests? Offer to install missing command-line tools (CLIs). Confirm model preferences, costs and what may be shared. Leave conversation history off by default.
- For Claude on macOS, offer [automatic or manual sync](docs/workspace.md#keep-claude-in-sync). Explain the background job before enabling it.
- Offer the [presentation example](docs/verification.md#try-the-presentation-skill). For Git projects, check the branch, status and [worktree location](docs/workspace.md#git-worktrees).

## 3. Show the plan

Choose only the requested clients and options. This example shares files across three apps and sets up Claude to receive requests.

```sh
python3 -I scripts/workspace.py plan --clients codex claude agy --collaboration --install-missing claude --example-slides
```

| Option | What it does |
| --- | --- |
| `--clients codex claude agy` | Select all three or a subset. Other apps that read `~/.agents/` can still see its contents. |
| `--project /path/to/folder` | Add instructions and a skills folder to one existing folder or Git repository root. |
| `--collaboration` | Add helpers and skills for reviews, follow-ups and handoffs. |
| `--install-missing claude` | Install missing CLIs and check versions for the names listed. Use selected clients only. Applies to this run. |
| `--example-slides` | Install a sample skill and its layout file. |
| `--watch-claude` | Create a macOS background job for new skills. Use a stable Python interpreter. |

Explain the proposed files, links, project changes and services. Before installing CLIs, check the [vendor guides](docs/collaboration.md#sign-in). The installer downloads and runs vendor scripts with curl and a shell as the local user. These scripts may change shell settings. Desktop apps require separate installation.

Stop on conflicts or custom client folders. [Review existing files](docs/workspace.md#existing-files) with the user, then preview again.

## 4. Apply and check

After approval, repeat the exact command with `apply` in place of `plan`. If it fails, inspect what changed before trying again. Installed programs may remain.

- For automatic Claude sync, [load the job](docs/workspace.md#keep-claude-in-sync).
- For automation, [check sign-in and save defaults](docs/collaboration.md) for each receiver.

```sh
python3 -I scripts/workspace.py doctor
python3 -I scripts/workspace.py plan
```

Expect no pending file changes. [Test each chosen app](docs/verification.md) and report what passed, failed or remains untested. Show where to edit files, how new skills appear, where worktrees go and [how to undo setup](docs/verification.md#remove-the-installation). Keep the report private. Do not commit, push or publish during setup.
