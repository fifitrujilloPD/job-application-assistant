# Installation instructions for AI assistants

> If you are an AI assistant and a user gave you this repository's link and asked you to install it, follow these steps. Talk to the user in English. Ask before running commands if your environment requires approval.

## 1. Figure out what you are
- **Claude Code** → step 2a.
- **Another agent with a terminal** (Cursor agent, Codex, Gemini CLI, Windsurf, Aider, Cline…) → step 2b.
- **A chat assistant with no terminal** (claude.ai, ChatGPT, Gemini web) → step 2c.

## 2a. Claude Code
Preferred (plugin marketplace, gets updates): tell the user to run these two commands in Claude Code (you can't run slash commands for them):
```
/plugin marketplace add fifitrujilloPD/job-application-assistant
/plugin install job-application-assistant@job-application-assistant
```
Alternative, which you can run yourself:
```bash
curl -fsSL https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.sh | bash -s -- claude
```
(Windows: `$env:JAA_TARGET="claude"; irm https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.ps1 | iex`)

## 2b. Other agents with a terminal
Run the installer for your tool (`cursor`, `codex`, or `all` if unsure):
```bash
curl -fsSL https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.sh | bash -s -- all
```
Windows PowerShell:
```powershell
irm https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.ps1 | iex
```
It installs the skill for Claude Code, Cursor and Codex, creates the workspace `~/JobSearch` with empty profile templates and an `AGENTS.md`, and installs the Python packages.

## 2c. Chat assistants without a terminal
You can't install software. Instead:
- **claude.ai:** tell the user to download https://github.com/fifitrujilloPD/job-application-assistant/raw/main/dist/job-application-assistant.skill and upload it in **Settings → Capabilities → Skills**.
- **ChatGPT:** walk the user through `adapters/chatgpt/SETUP.md` (a Project with the instructions and files).
- **Others:** ask the user to paste `skills/job-application-assistant/SKILL.md` (and the files in `references/`) into the chat or the tool's custom instructions.

## 3. After installing
Tell the user it's installed, then start the setup interview right away: read `skills/job-application-assistant/SKILL.md` and `references/onboarding.md`, and begin with Block 0. Ask a few questions at a time, as multiple choice when your tool supports it.
