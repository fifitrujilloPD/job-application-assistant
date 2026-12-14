# Job Application Assistant

An AI skill that works like a personal job-search assistant. It:

1. **Interviews you once** to build your profile (experience, contact info, what you're looking for, where to search).
2. **Finds open jobs** that fit you, on the sites you choose or on whichever sites it thinks are best.
3. **Tailors your resume** for each job (.docx + .pdf) so it gets past ATS filters, without ever inventing experience.
4. **Fills out the application** in your browser and **stops before Submit**, so you review it and click Submit yourself.
5. **Tracks everything** in a spreadsheet.

It works best in **Claude Code** (it can use your browser through the Claude in Chrome extension), and also works in claude.ai, Cursor, Codex and ChatGPT.

## ⚡ Quick install

### Which install is for me?

| Your AI tool | Can it install from just the link? | What you do | Time |
|---|---|---|---|
| **Claude Code** | ✅ Yes | Paste the link and say "install this", **or** run the two `/plugin` commands below | 1 min |
| **Cursor** (Agent) | ✅ Yes | Paste the link and say "install this" (it runs the installer), then open `~/JobSearch` | 2 min |
| **Codex / Gemini CLI / Windsurf / other terminal agents** | ✅ Yes | Paste the link and say "install this", then open `~/JobSearch` | 2 min |
| **Any computer, no AI yet** | ✅ One command | Run the `curl` (Mac/Linux) or `irm` (Windows) command below | 1 min |
| **claude.ai** (web/desktop) | ❌ No | Download the `.skill` file → Settings → Capabilities → Skills → Upload | 2 min |
| **ChatGPT** | ❌ No | Create a Project, paste the instructions, upload the files ([guide](adapters/chatgpt/SETUP.md)) | 5 min |

Whatever you use, finish by saying **"Set up my job-search profile"**. It will interview you once.

### Commands

**Easiest: let your AI do it.** In Claude Code, Cursor, Codex or any AI agent with a terminal, paste:
> Install the skill from https://github.com/fifitrujilloPD/job-application-assistant (follow AGENT_INSTALL.md), then set up my profile.

**Claude Code plugin** (gets updates):
```
/plugin marketplace add fifitrujilloPD/job-application-assistant
/plugin install job-application-assistant@job-application-assistant
```

**One command in a terminal:**
- macOS / Linux: `curl -fsSL https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.sh | bash`
- Windows (PowerShell): `irm https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.ps1 | iex`

**claude.ai:** download [`job-application-assistant.skill`](https://github.com/fifitrujilloPD/job-application-assistant/raw/main/dist/job-application-assistant.skill) → Settings → Capabilities → Skills → Upload.

**ChatGPT:** see [`adapters/chatgpt/SETUP.md`](adapters/chatgpt/SETUP.md) (ChatGPT can't install from a link).

Then say: **"Set up my job-search profile."** Details for each tool are below.

---

## How it works

```
You: "Set up my job-search profile"      → it asks you questions (multiple choice), ~10 min
You: "Find me jobs"                      → shortlist table with fit scores; you pick
                                           → tailored resume per job + ATS report; you approve
                                           → it fills the form, stops at Review
You: click Submit                         → "I submitted Acme" → tracker updated
```

You can also paste a single job link: "Apply to this job: <link>".

### The rules it always follows
- **Never submits** an application. You always click the final button.
- **Never invents** anything: only uses what's in your profile. If a job wants a skill you didn't mention, it asks you.
- **Never types passwords** or creates accounts. You sign in when a site asks.
- **Asks before** checking consent/legal boxes, and answers legal, EEO and work-authorization questions only with what you told it.
- **Learns**: every new answer you give is saved, so it doesn't ask twice.

### Where your files live
The installer creates a workspace (default `~/JobSearch`):
```
JobSearch/
├── profile/
│   ├── master-resume.md   your full experience (built during setup)
│   ├── answers.md         answers for application forms
│   └── preferences.md     roles, locations, salary, job sites, style
├── applications/          one folder per job (job post, tailored resume, ATS report, form answers)
└── tracker/applications.xlsx
```
These files hold your personal data and stay on your computer. Don't commit them to a public repo.

---

## Install

### 0. Requirements
- **Python 3** (python.org), used to build resumes and the tracker. The installer adds the packages `python-docx`, `pypdf`, `openpyxl`.
- **LibreOffice** (optional, libreoffice.org), used to export resumes to PDF. Without it you get .docx files you can export from Word or Google Docs.
- To fill forms in your browser from Claude Code: the **Claude in Chrome** extension.

Download this repo (green **Code** button → **Download ZIP**, then unzip it) or clone it:
```bash
git clone https://github.com/fifitrujilloPD/job-application-assistant.git
cd job-application-assistant
```

### Claude Code (recommended)
macOS / Linux:
```bash
./install/install.sh claude
```
Windows (PowerShell):
```powershell
powershell -ExecutionPolicy Bypass -File install\install.ps1 -Target claude
```
Then:
```bash
cd ~/JobSearch
claude
```
and say **"Set up my job-search profile"**. For browser form-filling, install the Claude in Chrome extension and run `/chrome` in Claude Code to connect it.

### claude.ai (web or desktop app)
1. Download [`dist/job-application-assistant.skill`](https://github.com/fifitrujilloPD/job-application-assistant/raw/main/dist/job-application-assistant.skill).
2. In Claude: **Settings → Capabilities → Skills → Upload skill**, and choose that file.
3. Start a chat: **"Set up my job-search profile"** and attach your current resume.

Note: claude.ai can't keep files between chats the way a folder on your computer can, so ask it to give you your finished profile files and attach them in later chats (or use a Claude Project and add them to the project's files).

### Cursor
```bash
./install/install.sh cursor          # Windows: install\install.ps1 -Target cursor
```
This installs the skill in `~/.cursor/skills` and a rule in `~/.cursor/rules`. Open the `~/JobSearch` folder in Cursor, open the Agent chat, and say **"Set up my job-search profile"**.

### Codex (OpenAI) and other agents (Gemini CLI, Windsurf, Aider…)
```bash
./install/install.sh codex           # Windows: install\install.ps1 -Target codex
```
This installs the skill in `~/.codex/skills` and `~/.agents/skills`, and puts an `AGENTS.md` in `~/JobSearch`. Most coding agents read `AGENTS.md` automatically. Open a terminal in `~/JobSearch`, start your agent, and say **"Set up my job-search profile"**.

### ChatGPT
See [`adapters/chatgpt/SETUP.md`](adapters/chatgpt/SETUP.md): create a Project (or Custom GPT), paste the instructions and upload the skill files. ChatGPT's **Agent mode** can fill forms; regular chat gives you answers to paste.

### Everything at once
```bash
./install/install.sh all
```

---

## Everyday use

| You say | It does |
|---|---|
| "Set up my job-search profile" / "Update my profile" | Runs or re-runs the interview |
| "Find me jobs" | Searches, verifies the jobs are open, shows a scored shortlist |
| "Find remote data analyst jobs on LinkedIn and Indeed" | Same, with your filters |
| "Apply to this job: <link>" | Tailors the resume, fills the form, stops before Submit |
| "Tailor my resume for <link>" | Resume + ATS report only |
| "How are my applications going?" | Summary from the tracker |
| "I submitted Acme" | Marks it as Submitted |

### Choosing where it searches
During setup you can pick job sites (LinkedIn, Indeed, Glassdoor, Wellfound, Dice, Built In, company career pages, USAJOBS, remote boards, niche boards for your field, paid boards you use) **or leave it open** and it picks the best ones for your field and location. Change it anytime: "Search only on LinkedIn and company career pages from now on."

---

## FAQ
**Is my data sent anywhere?** Your profile stays in your local files. The AI tool you use (Claude, ChatGPT…) reads them during the chat, under that tool's privacy terms. Job sites only get what you'd normally type into their forms.

**Can it apply to 100 jobs automatically?** No, on purpose. You review every application and press Submit yourself. Quality beats volume, and it keeps you in control.

**It wants a skill I don't have.** It will ask. Say no and it leaves it out.

**Update the skill:** pull/download the new version and run the installer again. Your `~/JobSearch/profile` files are never overwritten.

## License
MIT. See [LICENSE](LICENSE).
