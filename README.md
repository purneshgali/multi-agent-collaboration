# Multi-Agent Collaboration

**Let Codex, Claude Code and Antigravity talk to each other.**

Start a task in one desktop app. Bring in the other agents for what they do best. Get the result in your original chat.

Here are a few examples of what you can do.

- **Code.** Build a feature in Claude and ask Codex and Gemini to review it.
- **Research.** Ask Gemini to check your notes for missing evidence, then have Claude draft a [presentation outline](examples/decision-slides/SKILL.md).
- **Computer Use.** From Claude or Antigravity, ask Codex to work in a browser or desktop app.

## One request, two independent reviews

Any of the three agents can lead. Here’s how it works when you start in Codex.

```mermaid
flowchart TD
  A["You ask once<br/>Codex writes the code"]
  A --> B["Claude reviews the code"]
  A --> C["Gemini reviews the code"]
  B --> D["Codex checks both reviews"]
  C --> D
  D --> E["Codex fixes issues,<br/>runs tests and replies<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

> Build this feature. Ask Claude and Gemini to review the code independently and in parallel. Check their feedback, fix the issues you confirm, run the tests and report back here.

To repeat a workflow, save it as a [shared skill](docs/workspace.md#make-a-skill-portable) and specify what the agents can share.

## Computer Use from another app

On macOS, [connect a dedicated Codex chat once](docs/collaboration.md#ask-codex-desktop). Keep Codex open. You can then ask Claude Code or Antigravity for help without looking up a session ID.

```mermaid
flowchart TD
  A["Claude or Antigravity<br/>sends your request to<br/>your saved Codex chat"]
  A --> B["Codex works in the app<br/>with Computer Use"]
  B --> C["You get the result<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

> Ask Codex to open the reports page with Computer Use and tell me which export formats are available.

Codex may ask you to approve access to an app.

## Get started

This is a personal experiment. I don’t actively maintain it. Try it in a spare folder first.

Paste this into a local agent that can read files and run commands.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to set up reviews and handoffs from the recommended release. Ask which agents I use, what I want to share and whether I want Computer Use. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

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
