# Multi-Agent Collaboration

Let Claude Code, Codex, and Antigravity work together from your preferred desktop app. Use each agent for what it does best without switching apps.

[Give your agent these skills](#setup) and it will connect the apps you already use. There’s no software to install from this repo. You can customize the skills or create your own workflows.

## Examples

### Code review

> Codex, build the export feature. Ask Claude and Gemini to review it independently. Fix the issues you can confirm, run the tests, and tell me what changed.

```mermaid
flowchart TD
  A["You ask Codex to build a feature"]
  A --> B["Claude reviews it"]
  A --> C["Gemini reviews it"]
  B --> D["Codex checks the feedback, fixes issues,<br/>runs tests and reports back to you"]
  C --> D
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

### Computer Use

> Ask Codex to open the reports page in my browser and tell me which export formats are available.

```mermaid
flowchart TD
  A["You ask Claude or Antigravity"] --> B["A new Codex chat checks the page<br/>with Computer Use"]
  B --> C["Your original app shows the result"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

Keep Codex open after the [one-time setup](skills/workspace-desktop/SKILL.md). Each request starts a fresh chat unless you ask to reuse one. Use non-sensitive requests because Codex saves the request text and uses your existing browser profile.

### Opening a chat or handing over work

- “Open a new Claude chat here” opens the same project without sending your conversation.
- “Have Claude finish this fix and run the tests” gives Claude the context and hands over the work in the same folder.

### Research

> Ask Gemini to find gaps in my notes, then have Claude turn the findings into a presentation outline.

## Setup

Paste this into your agent’s desktop app.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to set up Multi-Agent Collaboration. Ask which agents I want to connect and what they can share. Show me the plan before making changes. Once I approve, set it up and check that the agents can work together.

Basic setup takes **about five minutes** if your agents’ command-line tools are ready. Your agent asks before installing any missing tools. Downloads, sign-in, and desktop checks can take longer.

## How it works

- **Shared skills** live in `~/.agents/skills/`. Edit your [presentation format](examples/decision-slides/SKILL.md) once and every linked app can use it.
- **[Reviews](skills/workspace-consult/SKILL.md)** run through each agent’s command-line tools. You get the feedback in your original chat. Each reviewer starts fresh and can answer follow-up questions.
- **[Handoffs](skills/workspace-handoff/SKILL.md)** open a task in the receiving app’s sidebar with your uncommitted changes and usual permissions. If your agent can’t open that app, it gives you a prompt to paste there.

## Compatibility

We tested local sessions on macOS with Codex, Claude Desktop’s Code tab in Local mode, and Antigravity’s This Computer mode. Other agents such as OpenCode and GitHub Copilot can use compatible shared files. Windows and Linux desktop support is unverified.

Your agent needs file and terminal access. Web, mobile, and remote sessions may lack access to your local tools. Requests may count toward your provider’s usage limits.

## Updates

> Update my Multi-Agent Collaboration setup using https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md. Preserve my settings and show me what would change before applying it.

[Setup guide](AGENTS.md) · [Updates and migration](docs/workspace.md#update) · [Removal](docs/workspace.md#remove)

## Contributing

Fork the repository and open a pull request. Leave out personal files and session data.

## License

[MIT](LICENSE). If you build on this project, a link back is welcome but optional.
