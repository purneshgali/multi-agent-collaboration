# Multi-Agent Collaboration

**Beta · Not actively maintained.** Test in a spare folder first. Updates to an app can change what works.

Use Codex, Claude Code and Antigravity (AGY) on the same computer. Write your instructions and skills once. Start a proposal in one app, ask another agent to challenge it, then continue in the same folder.

## Shared instructions and skills

Local desktop apps can read the same files without installing all three command-line tools (CLIs). Edit a skill once. Start a new local chat to pick up changes. For new personal skills, Claude needs the optional macOS watcher or a [manual sync](docs/workspace.md#connect-the-clients).

We tested one [presentation skill](examples/decision-slides/SKILL.md) in all six apps and terminals below. Each read the same layout and wrote a three-slide outline in chat. PowerPoint export needs a compatible tool and permission in each app. Sharing a skill does not share plugins or accounts.

## Optional CLI automation

Only the receiving agent needs its CLI installed and signed in. The sender needs permission to run a local Python helper.

For example, Codex Desktop can request a review through the Claude CLI if local commands are allowed. Claude answers in a separate CLI session. There may be no new chat in Claude Desktop. We tested CLI automation and desktop skill use separately.

- **“Review with Claude.”** Start a fresh review with the text you choose to share.
- **“Ask Claude about its second point.”** Continue that review in the same session.
- **“Let AGY finish the draft.”** Pause the first writer. Give AGY the same folder, a brief and a verified source session ID. Reading the original conversation also requires permission and compatible local records. It is off by default.

## Ask an agent to set this up

Choose shared files alone or add automation. Optional vendor installers can change your shell settings. Fresh installs on a clean machine are unverified.

> Read AGENTS.md in this kit. Check my local apps and ask which ones I want to use. Show me what will change. Once I approve, install missing CLIs for the agents I want to receive work, set up shared files and test each selected app. Preserve my existing files and explain how to undo the setup.

[Installer instructions](AGENTS.md) · [Shared folders](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Tests and removal](docs/verification.md)

## How it works

```mermaid
flowchart TB
  classDef client fill:#183252,stroke:#183252,color:#FFFFFF,stroke-width:1.5px
  classDef shared fill:#E5F6F1,stroke:#237765,color:#124A40,stroke-width:1.5px
  classDef work fill:#EEF2FF,stroke:#586CA3,color:#20365F,stroke-width:1.5px
  classDef action fill:#FFF4DF,stroke:#BA8033,color:#73461A,stroke-width:1.5px
  C["Claude Code"]:::client
  X["Codex"]:::client
  G["Antigravity"]:::client
  C --> S["Shared instructions<br/>and skills"]:::shared
  X --> S
  G --> S
  S --> W["Same task folder<br/>or Git worktree"]:::work
  W --> R["Review<br/>Start a fresh chat"]:::action
  W --> F["Follow up<br/>Resume the same chat"]:::action
  W --> H["Hand off<br/>Keep files and context"]:::action
```

## When is another agent worth it?

| Task | Bring in another agent | Stay with one agent |
| --- | --- | --- |
| Board presentation | Have Claude outline the slides. Send AGY the outline and evidence to flag unsupported claims. | Fix a typo or change the footer. |
| Research | Ask two agents to challenge a recommendation independently using the same evidence. | Check one number against its original source. Two agents agreeing cannot verify it. |
| Project work | Have one agent analyze survey results while another checks the questionnaire for bias. | Keep one writer when both would change the same file at once. |

Each extra agent takes time, can use account quota and may send content to another provider. Skip it if you cannot share the material.

## Where does it work?

| Agent | Terminal tested on macOS | Desktop tested on macOS | Shared instructions and example skill |
| --- | --- | --- | --- |
| Codex | `codex` | Codex, local thread | Passed in both |
| Claude Code | `claude` | Claude Desktop, Code tab, Local | Passed in both |
| Antigravity | `agy` | Antigravity, This Computer | Passed in both |

These checks used the same local user account. Start a fresh session after setup. The kit does not sync to web chats, mobile apps, remote machines or cloud sessions. Other modes such as Claude Cowork are untested. Linux is unverified. Native Windows is unsupported.
