# Check your setup

Use sample data. Get approval before live requests, which can use account quota. Keep results and session IDs private.

## Check the files

From the original kit, run both commands. Expect no pending file changes.

```sh
python3 -I scripts/workspace.py doctor
python3 -I scripts/workspace.py plan
```

Open a fresh chat in each selected app and terminal. On macOS, use a local Codex thread, Claude Desktop’s Code tab in Local mode or Antigravity’s This Computer mode. Check desktop and terminal sessions separately.

## Try the presentation skill

If installed with `--example-slides`, use this prompt.

> Use decision-slides and its linked layout to outline a presentation in chat. The library board must decide whether to open on Sundays. Forty visitors requested it. Staffing costs are unknown. A four-Sunday trial is possible. Use only these facts. Report any missing files. Make no edits.

Expect three headings in order, “The call to make”, “What we can prove” and “The smallest useful test”. Check that the answer keeps staffing costs unknown and names the library board as the decision owner. The headings and final label come from the [layout file](../examples/decision-slides/references/layout.md).

This checks a text outline. If the user also needs PowerPoint, verify export separately and open the file.

## Check instructions and new skills

For personal setup only, skip the project questions and checks.

1. Choose one harmless fact from personal instructions and another from the project’s instructions. If needed, agree on temporary markers with the user.
2. Create two temporary skills with unique names, one personal and one in the project. Give each a unique tag in its YAML description and a different code in its body. Keep the answers out of the prompt.
3. For automatic discovery, let the apps find the skills without manual links. For manual Claude sync, compare results before and after [sync](workspace.md#keep-claude-in-sync).
4. Substitute the two questions and skill names in this prompt.

> Using only instructions loaded at startup, answer [personal question] and [project question]. Give the description tags for [personal skill] and [project skill]. Open only those two listed skills and return their result codes. Say what’s missing. No searches, edits or delegation.

5. Check both answers, tags and codes. Edit one skill and check the new code in a fresh session. Verify that the project skill stays within its project. If an existing skill requires the user to invoke it manually, test it separately that way.
6. Remove only unchanged test files you created. Check links and Git status, then repeat the file checks.

## Check optional collaboration

Use a disposable folder and the [collaboration commands](collaboration.md#choose-a-command). Test only the features the user requested.

- **Second opinions.** Ask each agent to remember a different sample phrase. Save the task reference and session ID.
- **Independent reviews.** Send two agents a sample with conflicting dates. Expect fresh sessions, independent findings and no earlier phrases.
- **Follow-ups.** Resume each original discussion. Check the phrase and session ID. A different folder or model should block resumption.
- **Handoffs.** Preview from the sender and compare its ID with the current session. Transfer a sample read-only with history off. Check acceptance and unchanged files. Repeat in reverse. In a worktree, verify that pending edits survive.
- **History.** With explicit approval, leave a needed fact out of the brief. Check whether the receiver can recover it and make only the requested edit. Verify that lookup rejects the wrong recipient or source ID and excludes later messages. Report missing history separately.

For each app, note the version, checks passed, failures, skipped tests and any restart or approval needed. A clean file check alone cannot confirm that an app loaded a skill.

## Remove the installation

Preview from the original kit. Review the list with the user.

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
