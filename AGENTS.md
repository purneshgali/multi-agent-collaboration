# Set up the user’s agents

Any local agent with access to GitHub, the user’s files and a terminal can run setup for the others. You don’t need to be one of the agents the user wants to connect. For example, Codex can set up Claude Code and Antigravity with `--clients claude agy`.

When the user asks for setup or an update, run the commands yourself. Reuse the user’s answers, group remaining questions and show a plan for approval. Leave sign-in and app permissions to the user. If you can’t complete a step, explain what remains and why. For questions and reviews, stay read-only.

Keep personal files, credentials and session records out of both the kit and the user’s repository.

## Choose a release before setup

For a new setup or upgrade, use the most recently published stable release. Use the newest pre-release only if no stable release exists. If the user requested a specific release, use that version. For checks or removal, use the last successfully installed release and skip release selection.

To find the default tag, run this with `python3 -I`. It checks every page of GitHub releases and ignores drafts.

```python
import json
from urllib.request import urlopen

url = "https://api.github.com/repos/purneshgali/multi-agent-collaboration/releases"
published = []
page = 1
while True:
    with urlopen(f"{url}?per_page=100&page={page}", timeout=20) as response:
        releases = json.load(response)
    published.extend(r for r in releases if not r["draft"] and r["published_at"])
    if len(releases) < 100:
        break
    page += 1

if not published:
    raise SystemExit("No published releases found.")
stable = [r for r in published if not r["prerelease"]]
print(max(stable or published, key=lambda r: r["published_at"])["tag_name"])
```

1. Set `TAG` to the selected tag and `KIT` to a new folder outside the user’s project. Run `git clone --depth 1 --branch "$TAG" https://github.com/purneshgali/multi-agent-collaboration.git "$KIT"`.
2. In that folder, verify that `git rev-parse HEAD` matches `git rev-parse --verify "refs/tags/$TAG^{commit}"`. If selection, cloning or verification fails, stop and explain why. Never fall back to `main`.
3. Report the tag and commit. Keep the user’s choices, including which agents to connect. Use only the verified checkout’s instructions, tests and scripts from here on. In its `AGENTS.md`, go to **Upgrade an existing setup** for updates or **Check the machine** for new setups. If the selected release lacks upgrade support, stop. Never reinstall to upgrade.

## Upgrade an existing setup

Start with **Choose a release before setup** unless you already verified the target. Keep the current setup folder. Ask the user to pause other work with the helpers during the upgrade.

1. Review the changes and run the offline tests below from the verified checkout. Stop on failure. Run `python3 -I scripts/workspace.py upgrade` to preview. It reads the saved options. Never pass setup options or run `uninstall`.
2. Show the installed and target versions and every proposed change. Older receipts, including v0.1.0, have no version. Report it as unknown. Stop on a downgrade, missing receipt or conflict. Explain which files need attention. Preserve edits and ask before resolving differences. Preview again after any change.
3. If updates are available, wait for approval. Use the exact value printed after `--approve` in `python3 -I scripts/workspace.py upgrade --approve "$DIGEST"`. Never reuse approval after the preview changes.
4. Run `python3 -I scripts/workspace.py doctor` from the new checkout. Report the result and the private backup location. Keep this checkout for future checks. [Verify the selected apps](docs/verification.md) in fresh chats. For macOS users with Codex collaboration enabled, offer [one-time Computer Use setup](docs/collaboration.md#ask-codex-desktop). Keep any existing connection.

The installer backs up affected files and the receipt before writing. If its checks fail, it tries to restore only files that still match what it wrote. If interrupted or unable to restore a file, stop and compare the private backup with the live files before taking further action.

## 1. Check the machine

Check [where files go](docs/workspace.md#where-to-edit). Read the installer and the skills you plan to install. Check the OS, Python 3.9+, Git 2.31+, symbolic links, installed apps and any custom settings folders. Inspect existing instructions and links for conflicts. Leave credentials and chat histories alone.

Run the offline tests from the kit root. Stop if any fail.

```sh
python3 -I -B -m unittest discover -s tests -v
```

## 2. Ask only what you need

Use the checks above to propose the smallest setup that meets the request. Group unanswered questions in one short message. Skip options that don’t apply.

- Explain that the installer links the selected apps to shared instructions and skills in `~/.agents/`, even for reviews alone. Confirm which apps and files to include. Offer project files only if relevant.
- Which agents should receive reviews or handoffs? Offer to install missing command-line tools (CLIs). Confirm model preferences, costs and what may be shared. Handoffs start read-only. Require separate approval for edits and for sharing conversation history.
- On macOS, ask whether Claude Code or Antigravity should be able to request Codex Computer Use. If yes, include Codex and `--collaboration`. Explain that a dedicated local chat retains its context and app permissions.
- For Claude on macOS, offer [automatic or manual sync](docs/workspace.md#keep-claude-in-sync). Explain the background job before enabling it.
- If the user wants a sample skill, offer the [presentation example](docs/verification.md#try-the-presentation-skill). For Git projects, check the branch, status and [worktree location](docs/workspace.md#git-worktrees).

## 3. Show the plan

The installer accepts only `codex`, `claude` and `agy`. For [other agents](docs/workspace.md#other-agents), check which files they can read. If none of the three built-in clients are selected, follow that guide through verification and skip the installer steps below.

For reviews and handoffs between Claude Code and Antigravity, preview the following plan. Substitute only the clients the user selected. Reuse installed tools and add `--install-missing` only for missing CLIs the user wants. For shared files alone, omit `--collaboration`.

```sh
python3 -I scripts/workspace.py plan --clients claude agy --collaboration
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
- For reviews and handoffs, [check sign-in and save defaults](docs/collaboration.md) for each receiver. Preview each request with `--dry-run`. A preview doesn’t verify sign-in or a live response.
- If the user chose Computer Use, [connect a dedicated Codex chat](docs/collaboration.md#ask-codex-desktop) once. Give the user the setup prompt for that chat. Never register the setup agent’s own conversation by default.

[Check each chosen app](docs/verification.md) and report what passed, failed or remains untested. Show where to edit files, how new skills appear, where worktrees go and [how to undo setup](docs/verification.md#remove-the-installation). Keep the report private. Do not commit, push or publish during setup.
