# Multi-Agent Collaboration

**Start in one desktop app. Let the other agents help you finish.**

Codex, Claude Code and Antigravity can talk to each other through their command-line tools. The agent you start with can ask the others for feedback, follow up on their answers or hand off the task. You stay in one chat.

## Build and review a feature

This is one example workflow. Codex takes the lead here, but any of the three can start.

> Add CSV export to the reports page. Ask Claude Code and Antigravity to review the code changes independently. Check their feedback, fix any issues you confirm, run the tests and show me the result.

```mermaid
flowchart TB
  C["Codex in your desktop app<br/>Builds, fixes and tests"]:::lead
  C -->|"Code diff"| A["Claude Code<br/>Independent review"]:::reviewer
  A -->|"Escape quotes"| C
  C -->|"Code diff"| G["Antigravity<br/>Independent review"]:::reviewer
  G -->|"Test empty files"| C
  classDef lead fill:#183252,stroke:#183252,color:#fff
  classDef reviewer fill:#E5F6F1,stroke:#237765,color:#124A40
```

The reviews run in parallel. Codex checks their suggestions, makes the fixes and reports the test results in your original chat.

## Get started

**Beta · Not actively maintained.** Try it in a spare folder first.

Paste this into a local agent that can read files and run commands.

> Read https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and follow its release selection and setup instructions. Help me connect my agents for reviews and handoffs. Ask which agents I use and what I want to share. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

## How it works

- **Connect the agents.** Your starting app needs permission to run Python locally. Each agent you want to contact needs its [command-line tool (CLI)](docs/collaboration.md#sign-in) installed and signed in. The setup agent can help you install missing CLIs and save model preferences.
- **Ask for a review.** Your agent sends only the text or code changes you approve. Each reviewer starts in a fresh, read-only session and replies to your agent. Requests can use your account quota.
- **Ask a follow-up.** The helper saves the session IDs returned by the CLIs. On the same code revision, you can say “Ask Claude how to handle quotes inside a field” to continue that review.
- **Hand off a task.** With a verified source session ID, another agent can [continue in the same folder](docs/collaboration.md#resume-a-handoff) using a brief. Sharing earlier messages requires separate approval.

## Create your own workflow

Turn a repeatable task into a [shared skill](docs/workspace.md#make-a-skill-portable). Choose which agents to ask, what they should check and how the lead agent should use their feedback. The kit runs reviews on request. It doesn’t trigger them after every edit.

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
