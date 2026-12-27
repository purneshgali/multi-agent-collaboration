# Check your setup

Use sample data. Get approval before live requests, which can use account quota. Keep results and session IDs private.

## Check shared files

If you used the installer, run this once from the original kit. Expect no pending changes. For a manual setup, check only the files you agreed to share.

```sh
python3 -I scripts/workspace.py doctor
```

As the setup agent, run these checks in fresh chats in each selected app and terminal. If you can’t open an app, give the user the prompt to try there. Record that check as pending until they confirm the result. On macOS, use a local Codex thread, Claude Desktop’s Code tab in Local mode or Antigravity’s This Computer mode.

1. Pick a harmless detail from each shared instruction file. Ask about it without giving away the answer. For example, “Using only instructions loaded at startup, where should I save personal skills?”
2. Run one shared skill. Check for a result that comes from the skill itself. If you chose the presentation example, use the prompt below.
3. If the app misses a new skill, check the folder, name conflicts and [Claude sync](workspace.md#keep-claude-in-sync). Start a fresh chat. Only test editing and renaming if you need to diagnose refresh problems.

## Try the presentation skill

Use this prompt if you added `decision-slides` manually or with `--example-slides`.

> Use decision-slides and its linked layout to outline a presentation in chat. The library board must decide whether to open on Sundays. Forty visitors requested it. Staffing costs are unknown. A four-Sunday trial is possible. Use only these facts. Report any missing files. Make no edits.

Expect three headings in order, “The call to make”, “What we can prove” and “The smallest useful test”. Check that the answer keeps staffing costs unknown and names the library board as the decision owner. The headings and final label come from the [layout file](../examples/decision-slides/references/layout.md).

This checks a text outline. If the user also needs PowerPoint, verify export separately and open the file.

## Check optional collaboration

Use a disposable folder and the [collaboration commands](collaboration.md#choose-a-command). Run only the checks for features the user chose. Reuse the same sample where possible.

- **Review or second opinion.** Give each selected receiver a short note with conflicting dates. Check that it identifies the conflict. Confirm each review has a fresh session ID.
- **Follow-up.** Ask which dates conflicted without repeating them. Check the answer and confirm the session ID stayed the same.
- **Handoff.** Put a unique word in a sample file. Ask the receiver to read it without giving away the word. Confirm the answer, folder and unchanged file.
- **Computer Use.** After [connecting a dedicated chat](collaboration.md#ask-codex-desktop), ask each sender to have Codex open an approved sample page and report its heading. Omit the thread ID. Verify the answer in the original app and the matching action in Codex. If blocked, check the same request handle. Never resend automatically.
- **History.** Only with explicit approval, ask about a detail present in the sample chat but absent from the file and brief. Confirm `history_available` and the answer.

Report what worked, what failed and what you skipped for each app. The [offline tests](../tests/test_collaboration.py) cover rejected requests and which messages can be shared without using account quota.

## Remove the installation

For manual changes, review your setup notes with the user and undo only approved changes. The installer tracks only files it created.

If the user wants to forget the saved Codex chat, run `python3 -I ~/.agents/.workspace/agent.py desktop-setup --clear` before removal. Otherwise the setting stays with the sessions. Preview removal from the original kit and review the list with the user.

```sh
python3 -I scripts/workspace.py uninstall
```

After approval, unload the Claude sync job only if this installation created it and it is running.

```sh
launchctl bootout "gui/$(id -u)/local.multi-agent-collaboration.link-skills"
```

Remove the unchanged files and links recorded during setup.

```sh
python3 -I scripts/workspace.py uninstall --confirm
```

The installer removes its receipt. It keeps edited files, pre-existing files, nonempty folders, user skills and worktrees. Review retained files and restore any approved backups separately. Recheck the apps and Git status.

Installed CLIs, shell changes, logins, provider conversations and local settings in `~/.agents/.workspace/sessions/` remain. Ask before removing any of them.
