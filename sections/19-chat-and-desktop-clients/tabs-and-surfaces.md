---
title: "Chat, Projects, Cowork, Code and mobile"
parent: "Desktop, Web & Mobile Apps"
nav_order: 3
last_updated: "2026-12-02"
---

{% include page_nav.html %}

# Chat, Projects, Cowork, Code and mobile

The Claude apps on desktop, web and mobile now have several places to work, and each supports a different share of a harness.

- The surfaces: Chat, Projects, Cowork and the Code tab, plus Claude Code on the web and ways to reach a running session from a phone.
- For each one: what it is, what is new, and how the harness concepts from this site map onto it.
- At the end: Remote Control, which links a Claude Code session on your machine to the web and mobile apps.

## Surfaces at a glance

| Surface | Where | Where the work runs | Harness support |
|---|---|---|---|
| Chat | Web, desktop, mobile | Anthropic's servers | Instructions, memory, connectors, interactive apps |
| Classic Projects | Web, desktop, mobile | Anthropic's servers | Shared instructions and files |
| New Projects (beta) | claude.ai/code, the Code tab, mobile | Cloud Claude Code threads, or your computer | Project instructions and memory, repositories, connectors |
| Cowork | Desktop, web, mobile, the Chrome side panel | An isolated environment on Anthropic's servers | Skills, plugins and connectors from your claude.ai settings |
| Code tab | Desktop | Your machine, the cloud, SSH or WSL | Almost the whole harness |
| Claude Code on the web | Web | A cloud session | The repository's harness |
| Mobile | iOS and Android apps | The surface you connect to | Whatever that surface supports |

## If you reach Claude through an API key or a cloud provider

Much of this page needs a claude.ai subscription. Anthropic's feature-availability page lists these as "not reachable with an Anthropic Console API key or from a third-party provider":

- Cloud sessions and Claude Code on mobile.
- Claude Code Desktop, cloud scheduled tasks and Remote Control.
- Code Review (Team and Enterprise), Ultrareview, PR Steward and Claude Approvals (Team and Enterprise), the Chrome extension, computer use (Pro, Max and Ultra), Artifacts and voice dictation ([Claude Code docs: Feature availability](https://code.claude.com/docs/en/feature-availability)).

| Route | What you get |
|---|---|
| Claude Code CLI on any provider, Bedrock included | Everything local: sub-agents, hooks, commands, skills, `CLAUDE.md`, plugins, MCP servers, sandboxing and managed settings "work on every provider" |
| Claude Desktop on third-party providers (Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, a gateway, or the Claude API with a Console key) | "The full Claude Desktop experience (Chat, Cowork, and Code, including file creation, multi-step research, and sub-agent coordination)", with a local device identity, conversations stored on your disk and configuration through device management or the admin console |
| Not available on those routes | Remote Control, cloud sessions and mobile Code; claude.ai account features such as Projects and memory are not listed for this mode (my reading of the sources) |

Anthropic also notes that standard Desktop with Cowork on Team or Enterprise "is simpler to deploy and releases new features more quickly than Claude Desktop on 3P."

## Chat

### What it is

- An ordinary conversation in the web, desktop or mobile app.
- On desktop, web and mobile, chat and Cowork now "share one home".

### What is new

- Chat and Cowork share one home on desktop, web and mobile, per the Cowork help article; the release notes date the rollout to Pro and Max from 2026-09-16. Code stays a separate tab.
- Memory saved as editable topics, a memory per project, and sensitive topics kept out unless you turn them on ([release notes](https://support.claude.com/en/articles/12138966-release-notes), 2026-08-25; [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-cowork)).
- Design, deck and document artifacts that can be created in any conversation (release notes, 2026-09-16).
- Interactive connectors, built on [MCP Apps]({{ '/sections/19-chat-and-desktop-clients/mcp-apps.html' | relative_url }}), on web, desktop and mobile.

### How the harness maps onto it

| Concept | In Chat |
|---|---|
| Context files | Your preferences and memory act as standing context; keep them short |
| Skills | Skills from your claude.ai settings, read as procedures |
| Enforcement | None by program; you run the checklist |
| Connectors and MCP | Connectors from the directory, and custom connectors |
| Delegation | None you control |
| Human gates | You decide what to send or act on |

## Projects

Two versions of Projects exist side by side:

- Classic Projects, in Chat and Cowork. New Projects is rolling out across chat, Cowork and Claude Code; existing projects stay on the classic version for now ([Claude help: What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)).
- New Projects, a public beta built on Claude Code threads.

### Classic Projects

Self-contained workspaces with their own chat histories, uploaded files (the knowledge base) and project instructions.

| Property | Detail |
|---|---|
| Plans | All plans; Free is capped at five projects |
| Large knowledge bases | On paid plans, when knowledge nears the context limit, Claude switches to a retrieval mode with "up to 10x" capacity |
| Sharing | View or edit sharing, with individuals or the whole organisation, on Team and Enterprise only |
| Cowork | New Projects is rolling out across chat, Cowork and Claude Code; existing projects stay on the classic version for now |

### New Projects (public beta)

A project is one ongoing conversation. Claude starts a thread for each task, usually a cloud Claude Code session, and threads run in parallel and keep going after you close the laptop.

- Availability: public beta on Pro, Max, Ultra, Team and Enterprise; on Team and Enterprise an Owner turns it on (from 2026-11-30). Pro, Max and Ultra still roll out gradually, with a waitlist ([Claude Code docs: Projects](https://code.claude.com/docs/en/claude-projects); [release notes](https://support.claude.com/en/articles/12138966-release-notes)).
- Where: claude.ai/code, the desktop app's Code tab, and the iOS and Android apps.
- Standing context:
  - Project instructions, up to 16,000 characters, sent to every new thread.
  - Project memory: files with a `MEMORY.md` index that every cloud thread reads at the start, separate from local Claude Code memory.
  - Repositories, uploaded files and Google Drive folders, and a Library tab for outputs.
- Set the model and effort for new threads in Project settings, General, Threads.

#### What a cloud thread does and does not load

| Loads | Does not load |
|---|---|
| Each repository's `CLAUDE.md`, rules, skills, agents and commands, with some exceptions such as a repository whose name starts with a dot ([Claude Code docs: Projects](https://code.claude.com/docs/en/claude-projects)) | `.mcp.json` servers, and the `.claude/settings.json` hooks, permission rules and `env` |
| claude.ai connectors | Anything from your local Claude Code setup |
| Project instructions and project memory | Permission rules: cloud threads run in auto mode, with approvals inside each thread |

Anthropic's documentation states the systems point directly: preferences Claude saves to memory "are instructions Claude keeps to, not enforced settings, so a thread limit you give this way isn't a hard cap."

#### Running a thread on your own computer

A project thread can run on your machine through Remote Control. That thread uses the machine's files, tools, MCP servers and Claude Code settings, "including its hooks and permission rules", and starts with the project instructions but not the project memory.

1. In the desktop app (v2.1.302 or later), turn on Settings, Code, "Let your phone and claude.ai start sessions here", and add the folder. On Team and Enterprise an Owner turns on Remote Control first ([Claude Code docs: Projects](https://code.claude.com/docs/en/claude-projects)).
2. Or, in a terminal, run `claude remote-control --spawn worktree`.

### How the harness maps onto Projects

Classic Projects map like Chat: project instructions, your claude.ai skills and connectors, and no enforcement by program or delegation you control (see [Chat and classic Projects](#chat-and-classic-projects) below). New Projects differ by where the thread runs:

| Concept | Cloud thread | Thread on your computer |
|---|---|---|
| Context files | Project instructions, project memory, `CLAUDE.md` | Project instructions, `CLAUDE.md` |
| Skills | Each repository's skills, agents and commands | Your local skills |
| Enforcement | No local hooks or permission rules | Your local hooks and permission rules |
| Connectors and MCP | claude.ai connectors | Your local MCP servers |
| Delegation | One thread per task, in parallel | One thread per task |

## Cowork

### What it is

In Anthropic's words, "Claude Cowork uses the same agentic architecture that powers Claude Code, with no terminal required": Claude plans and runs multi-step knowledge-work tasks and delivers finished files.

| Property | Detail |
|---|---|
| Surfaces | Desktop app (macOS, Windows; Linux in beta), web, mobile, and the Claude in Chrome side panel |
| Where it runs | "On Anthropic's servers, in an isolated environment", and it continues if you close the laptop |
| Local files | Desktop only: "Claude can only read and write files in folders you've connected" |
| Sub-agents | "Claude may coordinate multiple sub-agents working simultaneously" |
| Scheduled tasks | `/schedule`, or Scheduled in the sidebar; "Scheduled tasks run in the cloud, with no device online" |
| Plans | Paid plans only (Pro, Max, Ultra, Team, Enterprise); web and mobile access depend on plan and admin settings |

### What is new

- Cowork on mobile and web, with sessions running remotely, in beta (release notes, 2026-07-07).
- Cowork features available from any conversation, rolling out to Pro and Max on web, desktop and mobile (release notes, 2026-09-16).
- Interactive connectors, per Anthropic's January 2026 announcement.

### Approvals and safety

| Approval mode | Behaviour |
|---|---|
| Manual | Asks each time |
| Auto | Keeps working, reviews each action and blocks unsafe ones; Anthropic adds that "no mode replaces your judgment" |
| Skip | Only when you trust everything involved |

- Team and Enterprise admins control whether "Automatically approve" is available.
- Cowork asks for explicit permission before permanently deleting files.
- "Isolation protects your computer; it doesn't change what Claude can read or do through the access you've granted."
- Network egress settings do not apply to web fetch, web search, MCP servers or Chrome.

### How the harness maps onto it

| Concept | In Cowork |
|---|---|
| Context files | Memory shared with chat; your claude.ai settings |
| Skills and plugins | Plugins bundle skills, connectors and sub-agents; Cowork takes them from your claude.ai account's Customize settings, not from `~/.claude` |
| Enforcement | The approval modes and the isolated environment; not your local Claude Code hooks |
| Connectors and MCP | The "+" menu or Customize, Connectors |
| Delegation | Sub-agents that Cowork coordinates |
| Human gates | Manual approval mode, and deletion prompts |

## Code tab and Claude Code on the web

### The Code tab

"In the Claude Desktop app, Claude Code is the Code tab." It runs the same engine as the terminal, so the whole harness applies.

| Feature | Detail |
|---|---|
| Sessions | Each conversation is a session with its own folder; several can run in parallel |
| Worktrees | Turn on Worktree to isolate each session in a git worktree, by default under `.claude/worktrees/` in the project |
| Environments | Local, Cloud (Anthropic-managed, continues when the app is closed), SSH, WSL |
| Review and shipping | A diff view with line comments, a Browser pane where Claude runs your dev server and checks its changes ([Claude Code docs: Desktop](https://code.claude.com/docs/en/desktop)), and pull request monitoring with auto-fix or merge when ready (needs `gh`) |
| Skills and plugins | Local sessions load personal skills from `~/.claude/skills/`; plugins add skills, agents, hooks, MCP servers and language-server configuration |
| Permissions | Bypass permissions can be self-enabled on Pro, Max and Ultra; on Team and Enterprise, organisation policy controls it |

### Claude Code on the web

Claude Code sessions that run in the cloud.

- A cloud session runs in an isolated, Anthropic-managed virtual machine, or in your organisation's own environment, and keeps running after you close the laptop.
- The repository's `CLAUDE.md`, its `.claude/agents/` sub-agents and its `.claude/settings.json` apply, for single-repository sessions outside a project; `SessionStart` hooks run, with a timeout.
- Local-only plugins and commands such as `/plugin` and `/resume` do not.
- Start one from claude.ai/code, the mobile app, the desktop app's Cloud environment, or `claude --cloud "task"`; pull one back to your terminal with `/teleport`.
- It needs a claude.ai sign-in, and organisations with Zero Data Retention, HIPAA or customer-managed keys cannot use cloud sessions.
- Plugins from your local settings do not load in a cloud session.
- Team and Enterprise organisations can run cloud sessions in their own environment ("self-hosted environments").

## Mobile

| What you can do from the phone | Where the work runs |
|---|---|
| Chat, Projects and interactive connectors | Anthropic's servers |
| Cowork | An isolated environment on Anthropic's servers |
| New Projects threads | The cloud, or your computer through Remote Control |
| Remote Control: drive a running Claude Code session | Your machine |

Remote Control sends push notifications to the phone when a long task finishes or Claude needs a decision; permission prompts and questions stay open until you answer from any device.

Dispatch, which sent a task from the phone to the desktop app, "is being retired and isn't available to new users" ([Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms.md)).

## Remote Control

### What it is

- Remote Control connects claude.ai/code or the Claude iOS and Android apps to a Claude Code session running on your machine.
- Claude keeps running locally, so your files, MCP servers, tools and project configuration stay on your machine.
- The conversation, and the progress of sub-agents, stay in sync across the terminal, browser and phone.

### Starting it

```text
claude remote-control          # server mode; can serve several sessions
claude --remote-control        # or --rc: an interactive session that is also reachable remotely
/remote-control                # or /rc: inside a session already running
```

The Code tab in the desktop app and the VS Code extension also accept `/remote-control` and `/rc`. In server mode, `--spawn worktree` gives each session started on demand its own git worktree.

### Availability

| Situation | Remote Control |
|---|---|
| Pro, Max or Ultra subscription, signed in with claude.ai | Available |
| Team or Enterprise | Available once an Owner turns on the Remote Control toggle in Claude Code admin settings; custom roles must grant both the cloud sessions permission and the "Claude Code remote control" permission |
| Signed in with an API key (`ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` or an `apiKeyHelper`) | Not available: "API keys are not supported." ([Claude Code docs: Remote Control](https://code.claude.com/docs/en/remote-control)) |
| Amazon Bedrock, Google Cloud's Agent Platform (formerly Vertex AI), Microsoft Foundry | Not available |
| `ANTHROPIC_BASE_URL` pointing at an LLM gateway or proxy, or an enterprise Claude apps gateway | Not available |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` or `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` set | Not available; with only `DISABLE_TELEMETRY` or `DO_NOT_TRACK` set it stays available unless the organisation requires Trusted Devices |
| Organisations with Zero Data Retention or the HIPAA configuration | Cannot enable it |
| The `disableRemoteControl` setting | Turns it off |

So on a company setup that reaches the model through an API key, a cloud provider or a gateway, Remote Control does not work. On a personal subscription it does, and on Team or Enterprise it depends on the admin settings.

### Security settings

- Trusted Devices is off by default. On Team and Enterprise an Owner can require a verified device before anyone views or steers a Remote Control session from claude.ai, mobile or the desktop app (Organization settings, Capabilities, Remote sessions). On Pro, Max and Ultra you can turn on "Require trusted devices" yourself ([Claude Code docs: Remote Control, Trusted Devices](https://code.claude.com/docs/en/remote-control)).
- Code and files stay on your machine; the remote surface sends messages and attachments to the local session, which downloads attached files as `@` references.

### Ways to work away from the terminal

| Mode | Trigger | Runs on |
|---|---|---|
| Remote Control | Drive a running session from claude.ai/code or mobile | Your machine (CLI, desktop app, VS Code) |
| Channels | Push events from Telegram, Discord or your server | Your machine (CLI) |
| Claude Tag | Mention @Claude in Slack, as your organisation's shared identity | Anthropic's cloud (Team and Enterprise; [Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms.md)) |
| Self-hosted environments | Start a cloud session in your organisation's environment | Your organisation's infrastructure (Team, Enterprise) |
| Scheduled tasks | A schedule | CLI, desktop app, or the cloud |

## How the harness maps across surfaces

Each surface below lists the same six harness concepts, so you can compare them one surface at a time.

### Chat and classic Projects

| Concept | How it maps |
|---|---|
| Context files | Preferences, memory and project instructions |
| Skills | Skills from your claude.ai settings |
| Enforcement (hooks, linters, tests) | None by program |
| Connectors and MCP | claude.ai connectors |
| Delegation | None you control |
| Human gates | Your review |

### New Projects, cloud thread

| Concept | How it maps |
|---|---|
| Context files | Project instructions and memory, plus `CLAUDE.md` |
| Skills | Each repository's skills, agents and commands |
| Enforcement (hooks, linters, tests) | No local hooks, and none of the repository's settings hooks; CI still runs |
| Connectors and MCP | claude.ai connectors |
| Delegation | A thread per task |
| Human gates | Approvals inside each thread |

### Cowork

| Concept | How it maps |
|---|---|
| Context files | Memory, and your claude.ai settings |
| Skills | Skills and plugins from your claude.ai settings |
| Enforcement (hooks, linters, tests) | Approval modes and the isolated environment |
| Connectors and MCP | Connectors |
| Delegation | Sub-agents |
| Human gates | Manual approval mode and deletion prompts |

### Code tab, local session

| Concept | How it maps |
|---|---|
| Context files | `CLAUDE.md` |
| Skills | `~/.claude/skills/` and plugins |
| Enforcement (hooks, linters, tests) | Full |
| Connectors and MCP | Local and remote MCP servers |
| Delegation | Sub-agents and parallel sessions |
| Human gates | Permission rules |

### Remote Control from mobile

| Concept | How it maps |
|---|---|
| Context files | Your local `CLAUDE.md` |
| Skills | Your local skills |
| Enforcement (hooks, linters, tests) | Your local hooks |
| Connectors and MCP | Your local MCP servers |
| Delegation | Sub-agents, in sync across devices |
| Human gates | Prompts answered from any device |

<!-- IMAGE NEEDED: a screenshot of the Claude desktop app showing the Chat, Cowork and Code tabs, or the Remote Control session view on a phone. -->

## References

- [Claude Code docs: Continue local sessions from any device with Remote Control](https://code.claude.com/docs/en/remote-control), read 2026-12-02; Remote Control commands, availability, settings and the table of ways to work away from the terminal.
- [Claude Code docs: Let Claude coordinate ongoing work with Projects](https://code.claude.com/docs/en/claude-projects), read 2026-12-02; new Projects, Team and Enterprise availability, what cloud threads load, the desktop switch.
- [Claude Code docs: Claude Code Desktop](https://code.claude.com/docs/en/desktop), read 2026-12-02; the Code tab, the Browser pane, and where Cowork takes its skills from.
- [Claude Code docs: Platforms](https://code.claude.com/docs/en/platforms.md), read 2026-12-02; the Dispatch retirement and Claude Tag.
- [Claude Code docs: Feature availability](https://code.claude.com/docs/en/feature-availability), read 2026-12-02; what needs a claude.ai subscription, and the Agent Platform name.
- [Claude Code docs: Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web), read 2026-12-02.
- [Claude Code docs: Claude Code on mobile](https://code.claude.com/docs/en/mobile), read 2026-11-09; not re-read on 2026-12-02.
- [Claude Desktop on third-party providers: Overview](https://claude.com/docs/third-party/claude-desktop/overview), read 2026-12-02.
- [Claude help: What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects), read 2026-12-02; classic Projects and the rollout of new Projects.
- [Claude help: Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-cowork), read 2026-12-02; Cowork and per-project memory.
- [Claude help: Release notes](https://support.claude.com/en/articles/12138966-release-notes), read 2026-12-02; the dated entries on this page.
- [Claude Code docs: Plugins](https://code.claude.com/docs/en/plugins/overview.md), verified 2026-12-02.
- [Anthropic, Your favorite work tools are now interactive connectors inside Claude](https://claude.com/resources/articles/interactive-tools-in-claude), 2026-01-26, read 2026-12-02.

{% include page_nav.html %}
