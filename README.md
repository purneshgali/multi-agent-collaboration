# Multi-Agent Collaboration

Write your instructions and skills once and reuse them across local AI agents. Ask one agent to check another’s work, then pick up the task in the same folder.

**Beta · Not actively maintained.** Try it in a spare folder first.

## Get started

Paste this into a local agent that can read files and run commands.

> Read https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to select the latest stable release. Use the latest pre-release only if there’s no stable release. Follow the selected release’s setup guide. Ask which agents I use and what I want to share. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

## Update an existing setup

> Update my Multi-Agent Collaboration setup. Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me the changes before applying them.

Updates preserve your instructions, personal skills and settings. If you edited a bundled file, the upgrade stops so you can review it. Keep the setup folder until the update succeeds.

## Which agents can I use?

**Shared files.** You can set up other agents manually. [OpenCode](https://opencode.ai/docs/skills/) and [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) can read skills from `.agents/skills/`. Try the [presentation skill](examples/decision-slides/SKILL.md) in a [shared project](docs/workspace.md#other-agents).

**Built-in setup and automation.** The installer supports Codex, Claude Code and Antigravity. All three can review your work. Automated handoffs require one of these agents on each end. The sender needs permission to run Python. The receiver needs its command-line tool (CLI) installed and signed in.

```mermaid
flowchart TB
  A["Codex, Claude Code<br/>and Antigravity"]:::client
  B["Other local agents<br/>e.g. OpenCode, Copilot"]:::client
  B --> S["Shared instructions<br/>and skills"]:::shared
  A --> S
  A --> T["Optional CLI automation"]:::shared
  T --> R["Review selected text<br/>and ask follow-up questions"]:::action
  T --> H["Hand off a brief<br/>and keep the same folder"]:::action
  classDef client fill:#183252,stroke:#183252,color:#fff
  classDef shared fill:#E5F6F1,stroke:#237765,color:#124A40
  classDef action fill:#EEF2FF,stroke:#586CA3,color:#20365F
```

## Try it on a proposal

- **“Ask Claude which claims lack evidence.”** Claude reviews the text you agree to share in a fresh session.
- **“Ask Claude to explain its second point.”** Continue that review.
- **“Let Antigravity finish the draft.”** The first writer pauses. Antigravity gets a brief and access to the folder. The helper shares earlier messages only with your approval.

A second opinion helps challenge an assumption. For a typo, stick with one agent. Each request can use quota and send material to another provider.

## Before you install

- Setup requires Python 3.9+ and Git 2.31+. We tested the three built-in integrations on macOS and fresh CLI installs on Linux ARM64.
- Apps share files on the same computer. This setup doesn’t cover web, mobile, remote sessions or native Windows. Automated sessions may appear only in the terminal.
- Edit a shared skill once and open a new chat. Claude needs [sync](docs/workspace.md#keep-claude-in-sync) for new skill folders.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Automation](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

Fork the repository and open a pull request. The maintainer reviews and merges changes. Keep personal files and session data out of submissions.
