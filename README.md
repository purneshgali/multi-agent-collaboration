# Multi-Agent Collaboration

**One agent writes the code. Two review it. You get one result.**

Start in the desktop app you prefer. Codex, Claude Code and Antigravity can talk to each other through their command-line tools. You can stay in your original chat without copying code or feedback between apps.

## Build and review a feature

Ask the agent you’re working with to coordinate the whole task.

> Add CSV export to the reports page. Have the other two agents review the changes independently and in parallel. Check their feedback, fix the issues you confirm, run the tests and give me the finished change and test results here.

Any of the three can lead. This example starts in Codex. Choose models available in your accounts.

```mermaid
flowchart TD
  B["You ask Codex once<br/>GPT-6.3 Astra writes code"]
  B --> C["Claude Code · Opus 5.6<br/>Reviews independently"]
  B --> D["Antigravity · Gemini 4 Neon<br/>Reviews independently"]
  C --> E["Codex checks both reviews"]
  D --> E
  E --> F["Codex fixes issues,<br/>runs tests and returns one<br/>result in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

Want this on every feature? Save the request as a [shared instruction or skill](docs/workspace.md#where-to-edit) and specify what code may be shared. The lead agent follows that instruction. The kit doesn’t automatically trigger reviews after every edit.

## Get started

**Beta · Not actively maintained.** Try it in a spare folder first.

Paste this into a local agent that can read files and run commands.

> Read https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and follow its release selection and setup instructions. Help me connect my agents for reviews and handoffs. Ask which agents I use and what I want to share. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

## How it works

- **Connect the agents.** Your starting app needs permission to run Python locally. Each agent you want to contact needs its [command-line tool (CLI)](docs/collaboration.md#sign-in) installed and signed in. The setup agent can help you install missing CLIs and save model preferences.
- **Ask for a review.** Your agent sends only the text or code changes you approve. Each reviewer starts in a fresh, read-only session and replies to your agent. Requests can use your account quota.
- **Ask a follow-up.** The helper saves the session IDs returned by the CLIs. On the same code revision, you can say “Ask Claude how to handle quotes inside a field” to continue that review.
- **Hand off a task.** With a verified source session ID, another agent can [continue in the same folder](docs/collaboration.md#resume-a-handoff) using a brief. Sharing earlier messages requires separate approval.

## Ask another desktop app for help

On macOS, you can ask Antigravity to send a task to a dedicated Codex desktop chat and bring the answer back. For example, ask Codex to use Computer Use to check the export button in a browser. You may need to approve the command or app access.

This [experimental feature](docs/collaboration.md#ask-codex-desktop) is on `main` and isn’t included in v0.2.0. Regular reviews stay read-only.

## Create your own workflow

Turn a repeatable task into a [shared skill](docs/workspace.md#make-a-skill-portable). Choose which agents to ask, what they should check and how the lead agent should use their feedback.

For example, use the [presentation skill](examples/decision-slides/SKILL.md) to draft a slide outline. Ask one agent to challenge the recommendation and another to flag claims that need evidence.

## Where it works

- On the same computer, use a local Codex thread, Claude Desktop’s Code tab in Local mode or Antigravity’s This Computer mode. You can also start in a terminal. Some sessions appear only in the terminal.
- Setup requires Python 3.9+ and Git 2.31+. We tested the three built-in integrations on macOS and fresh CLI installs on Linux ARM64. Web, mobile, remote sessions and native Windows are outside this setup.
- You can [share instructions and skills with other agents](docs/workspace.md#other-agents), including OpenCode and GitHub Copilot. Built-in reviews and handoffs support Codex, Claude Code and Antigravity.
- Edit a shared skill once and open a new chat. Claude needs [sync](docs/workspace.md#keep-claude-in-sync) for new skill folders.

## Update an existing setup

> Update my Multi-Agent Collaboration setup. Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me the changes before applying them.

Updates preserve your instructions, personal skills and settings. If you edited a bundled file, the upgrade stops so you can review it. Keep the setup folder until the update succeeds.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

Fork the repository and open a pull request. The maintainer reviews and merges changes. Keep personal files and session data out of submissions.

## License

[MIT](LICENSE). If you build on this project, a link back is appreciated and optional.
