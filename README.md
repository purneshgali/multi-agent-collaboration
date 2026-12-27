# Multi-Agent Collaboration

**Let Codex, Claude Code and Antigravity talk to each other.**

Start a task in one desktop app. Bring in the other agents for what they do best. Get the result in your original chat.

- **Code.** Build a feature in Claude and ask Codex and Gemini to review it.
- **Research.** Ask Gemini to check your notes for missing evidence, then have Claude draft a [presentation outline](examples/decision-slides/SKILL.md).
- **Browser checks.** From Claude or Antigravity, ask Codex to test a page with Computer Use.

## One feature, two independent reviews

Try this in Claude Code.

> Add CSV export to the reports page. Have Codex and Antigravity (Gemini) review the code in parallel. Check their feedback, fix the issues you confirm, run the tests and tell me what passed.

```mermaid
flowchart TD
  A["Claude adds CSV export"]
  A --> B["Codex reviews the code"]
  A --> C["Gemini reviews the code"]
  B --> D["Claude checks both reviews"]
  C --> D
  D --> E["Claude fixes issues,<br/>runs tests and replies<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

Any of the three can lead. To repeat a workflow, save it as a [shared skill](docs/workspace.md#make-a-skill-portable) and specify what the agents can share.

## A browser check from Claude

> Ask Codex in thread THREAD_ID to open the Export menu on the reports page with Computer Use. Which file formats can I choose?

```mermaid
flowchart TD
  A["Claude asks Codex<br/>to check the reports page"]
  A --> B["Codex opens the menu<br/>with Computer Use"]
  B --> C["Claude replies<br/>“CSV and PDF”"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

[Set up a dedicated Codex chat](docs/collaboration.md#ask-codex-desktop), keep Codex open and replace `THREAD_ID` with the chat’s ID. You may need to approve app access. This macOS helper is on `main` only. The default release (v0.2.0) doesn’t include it.

## Get started

This is a personal experiment. I don’t actively maintain it. Try it in a spare folder first.

Paste this into a local agent that can read files and run commands.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to set up reviews and handoffs from the recommended release. Ask which agents I use and what I want to share. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

## How it works

Your app runs Python locally to call each agent’s [command-line tool (CLI)](docs/collaboration.md#sign-in). The setup agent can install missing tools and save your model preferences. Sign in to each CLI you want to use. Requests may use your account quota.

- **Reviews** start in fresh, read-only sessions. Reviewers see the text or code you approve. They can’t browse the web.
- **Follow-ups** use saved session IDs. In the same folder and on the same commit, try “Ask Codex how to handle commas inside a CSV field.”
- **Handoffs** let another agent [continue in the same folder](docs/collaboration.md#resume-a-handoff) with a brief and a verified session ID. Sharing earlier messages requires separate approval.

## Where it works

- Use a local Codex thread, Claude Desktop’s Code tab in Local mode, Antigravity’s This Computer mode or a terminal on the same machine. Some sessions appear only in the terminal.
- Use Python 3.9+ and Git 2.31+. We tested all three agents on macOS and CLI installs on Linux ARM64. Web, mobile and remote sessions aren’t supported.
- [Computer Use](https://learn.chatgpt.com/docs/computer-use) is available on Windows, but the kit doesn’t run there natively. I tested the desktop helper only on macOS.
- [Other agents](docs/workspace.md#other-agents), including OpenCode and GitHub Copilot, can share instructions and skills. Open a new chat after edits. Claude needs [sync](docs/workspace.md#keep-claude-in-sync) for new skill folders.

## Update an existing setup

> Update my Multi-Agent Collaboration setup. Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me the changes before applying them.

Updates preserve your instructions, skills and settings. If you edited a bundled file, the upgrade stops for review. Keep the setup folder until the update succeeds.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

Fork the repository and open a pull request. Keep personal files and session data out of submissions.

## License

[MIT](LICENSE). A link back is appreciated and optional.
