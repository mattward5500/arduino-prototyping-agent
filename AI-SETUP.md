# Use this lab with your AI

## Start with a link
Paste the repository URL into Claude or another AI that can read public links. A bare URL may work; this one-line prompt gives it a clear task:

> Use this GitHub repository as my Arduino prototyping workspace: https://github.com/mattward5500/arduino-prototyping-agent. Read AI-SETUP.md and AGENTS.md, tell me which files you could open, and help me start my build. Ask for only the hardware details that affect wiring and code. Don't install anything or upload firmware without asking me first.

The link gives the AI a place to read, not permission to install, a physical connection to your Arduino, or a persistent project. If it cannot open GitHub, download the repo using GitHub's **Code → Download ZIP**, extract it and attach AGENTS.md, README.md, and the relevant files from references/ and builds/. Attach only the project files you want the provider to read. No account credentials, access tokens, or third-party installer are required by this repository.

## Claude Code (recommended)
Use your normal Claude Code installation and start in the repo root:

```sh
git clone https://github.com/mattward5500/arduino-prototyping-agent.git
cd arduino-prototyping-agent
claude
```

Claude Code reads CLAUDE.md, which imports AGENTS.md. Use `/memory` to check that project instructions are loaded. For Claude Code on the web, connect/select the repository in the session setup if supported and permitted. A web session does not see a USB board on your desk. Keep firmware upload and electrical tests on a device with actual board access.

## Claude Chat and Projects
For a quick chat, paste the starter prompt with the URL. If offered, Claude's **+ → Add from GitHub** can add the repository to the chat. For repeated use, create a Claude Project, paste the instruction section of [Claude-Project-Instructions.md](Claude-Project-Instructions.md) into Project Instructions, and add the reference/build files to Project Knowledge. Use [Claude's GitHub integration](https://support.claude.com/en/articles/10167454-use-the-github-integration) in Project Knowledge to select files if it is available to your account; otherwise attach the extracted files. Include the four core guides below plus the applicable board or build notes.

## Codex or another coding agent
Open this repository as the working folder or connect it as the agent's repository. AGENTS.md is the portable source of instructions. For tools that do not discover it automatically, point them to it in your first message.

Core guides: [AGENTS.md](AGENTS.md), [workflow](references/WORKFLOW.md), [sources](references/SOURCES.md), and [board cards](references/BOARD-CARDS.md). For pin diagrams also include [diagram workflow](references/WIRING-DIAGRAMS.md).

First prompt after setup: “I want to build [goal]. My board is [exact model]. I have [parts]. Give me the first safe bench test, what I should see, and the next step.”
