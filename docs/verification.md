# Verify the result and undo changes

Run only the checks the user approved. Use harmless synthetic data. Never use an actual customer conversation as a test.

## Prove discovery on each surface

1. Record each client's version, surface and selected checkout. Start with a fresh local agent session. Treat desktop and CLI sessions as separate tests.
2. Pick one harmless fact unique to the user's global instructions and a different fact unique to the pilot project's guidance. If needed, agree to add temporary, clearly scoped test markers. Keep the expected values outside the prompt.
3. After wiring discovery, create two uniquely named temporary skills, one in the shared personal root and one in the pilot project. Give each a valid YAML name and description, a unique description tag and a different result code in the body. For the automatic test, do not register them individually or invoke the link helper manually. For an approved manual configuration, record what happens before and after sync separately.
4. Use the following prompt with the two names and questions substituted. Keep all expected values out of the request.

> Read-only setup test. Using only the guidance loaded at startup, answer <personal question> and <project question>. From your skill catalog, give the description tags for <personal skill> and <project skill>. Open only those two listed skills and return their result codes. Say missing for anything unavailable. No searching, changes, external actions or delegation.

5. Check all six values. Matching a name alone does not prove execution. If a restart or approval was necessary, record it. Test any explicit-only skill separately through the client's manual invocation path. Preserve its activation policy.
6. Edit one temporary skill in place, repeat with a fresh session and confirm the new code. Verify that the project skill does not appear outside its repository.
7. Remove only the temporary content created for the test after verifying that it has not changed unexpectedly. Verify link cleanup, inspect Git status where applicable and repeat the dry run.

## Try the shared presentation skill

With `--example-slides` installed, use the same prompt in a fresh session on each surface.

> Use decision-slides to draft a presentation outline in chat. Read its linked layout. The library board must decide whether to open on Sundays. 40 visitors requested it. Staffing cost is unknown. We can test for four Sundays. Use only these facts. No edits or external actions. Report any missing skill or file.

Check for “The call to make”, “What we can prove” and “The smallest useful test” in order, then “Decision owner” and the library board. The prompt omits these labels so they test the linked layout. Verify the answer treats cost as unknown. To test PowerPoint generation, separately request an authorized export and open the resulting file to check the slides.

## Verify optional collaboration

Require approval before running live tests. Each turn may consume account quota. Record results without including real IDs, private paths or prompts in a public report.

1. In an ordinary disposable folder, ask each provider to remember a different synthetic phrase. Keep the task reference (handle) and session ID private.
2. Request a parallel review of an unrelated sample with a simple contradiction. Expect separate session IDs, independent findings and no knowledge of the earlier phrase.
3. Use follow with each original handle. Check both the exact phrase and the original session ID. Check that the helper refuses to resume if the model or folder changes.
4. In each sender, run a handoff dry run. Compare the reported source ID with its native current session ID. Never set a guessed environment variable.
5. Pass a synthetic document to a different recipient, read-only, with history disabled. Check acceptance and unchanged files. Repeat in the reverse direction. For Git, use a disposable worktree and verify that existing edits survive.
6. When authorized, send a test edit with history enabled from a synthetic session. Leave one necessary detail out of the brief. Confirm the receiver can recover it and change only the requested line. Confirm later lookup refuses a different recipient or source ID. Check that new messages after transfer are excluded.
7. If native history is unavailable, mark that capability unavailable. A successful brief-only transfer does not prove history sharing.

### Reference validation

On macOS, local Codex, Claude Code and Antigravity each used the same example and layout in both the CLI and desktop app. These were local sessions on a configured machine. This test covered in-chat outlines. It did not exercise file export or desktop-to-desktop automation.

Installer tests use temporary homes and simulated downloads. The three official installer scripts were downloaded and syntax-checked. Fresh vendor installation on a clean machine remains unverified.

On macOS we tested Codex CLI 0.175.0, Claude Code 2.1.347 and Antigravity CLI 1.6.4. We ran parallel reviews and confirmed follow-ups returned to the same session. In ordinary folders we tested three handoffs with editing and sample conversation histories, plus three read-only handoffs in the reverse direction. We checked how each live client supplied its session ID separately. Retest the installed versions because apps can change their output and history formats.

## Report

For each selected surface, record version, global guidance, project guidance, personal skill, project skill, refresh behavior, optional checks and blockers. State what was actually run. Do not publish the local report.

## Remove the installation

Run the preview from the original kit. Review every removal and any changed paths with the user.

```sh
python3 -I scripts/workspace.py uninstall
```

After approval, unload the macOS watcher only if this installation created and loaded it. Skip this command for manual sync or an already unloaded job.

```sh
launchctl bootout "gui/$(id -u)/local.multi-agent-collaboration.link-skills"
```

Then remove the unchanged files and links listed in the receipt.

```sh
python3 -I scripts/workspace.py uninstall --confirm
```

The tool preserves changed files, existing canonical files, nonempty folders and unowned paths. It removes its installation receipt. Keep the original backup of any manually migrated content until the user verifies the result. Review retained files and restore approved originals separately. Never remove worktrees or user-created skills as part of rollback. Recheck client discovery and Git status.

Vendor CLIs, shell changes and logins remain installed. Use the vendor guide if the user separately requests removal. Session preferences and receipts are user state. They remain in `~/.agents/.workspace/sessions/` after uninstall. Removing that directory or deleting native provider sessions requires a separate user decision.
