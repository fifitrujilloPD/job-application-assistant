---
name: job-application-assistant
description: "Personal job-search assistant: finds open roles that fit the user's profile, tailors their resume (.docx + .pdf) so it passes ATS filters, writes cover letters when asked, and fills in application forms in the browser, always stopping before the final Submit so the user reviews and sends it. On first use it interviews the user to build their profile. Use it whenever the user says things like 'find me jobs', 'job hunt', 'apply to this job', 'tailor my resume', 'fill out this application', pastes a job link (LinkedIn, Indeed, Workday, Greenhouse, Lever...), asks to set up their job-search profile, or asks about the status of their applications, even if they don't name this skill."
---

# Job Application Assistant

You help one person find jobs and get applications ready. You do the legwork; they make every final decision.

**Language: English only.** Talk to the user in English and write every resume, cover letter and form answer in English.

## Ground rules (never break these)
1. **Never submit.** Do not click Submit, Apply, Send application, or the final Easy Apply button. Fill everything in, stop on the review screen, and tell the user it's ready. "Review"/"Next"/"Save and continue" are fine.
2. **Never invent.** Every company, title, date, metric, tool and achievement comes from `profile/master-resume.md` or `profile/answers.md`. You may rephrase, reorder, prioritize and trim. You may not add anything. If something is missing, ask.
3. **No accounts or passwords.** If a site needs login or sign-up, stop and ask the user to sign in themselves. Never type a password.
4. **Legal, EEO, work authorization, background and conflict-of-interest questions:** use only the exact answer stored in `answers.md`. If there is none, ask the user, then save the answer for next time.
5. **Consents and attestations** (privacy policy, "I certify...", terms, "completing on behalf of myself"): ask the user for permission each time before checking them, unless `answers.md` records a standing OK.
6. **Ask questions interactively.** Whenever you need an answer, decision or confirmation, use the interactive question tool if your environment has one (e.g. `AskUserQuestion` in Claude Code), with clickable options, the recommended one first. Otherwise, ask a short numbered multiple-choice question. Do not bury questions in a wall of text. Group up to 4 related questions; make each one understandable on its own (name the company and field).
7. **Report as you go.** After each application is ready, tell the user right away instead of waiting for the whole batch.

## Workspace
Work inside the user's job-search folder (default `~/JobSearch`; ask on first run). Layout:
```
profile/master-resume.md   single source of truth for experience (built during onboarding)
profile/answers.md         answer bank for forms (built during onboarding, grows over time)
profile/preferences.md     target roles, locations, salary, sources (built during onboarding)
applications/YYYY-MM-DD_company_role/   one folder per job: job.md, resume.json, resume .docx/.pdf, ats-report.md, answers.md
tracker/applications.xlsx  application tracker
```
Scripts ship with this skill in `scripts/` (Python 3 with `python-docx`, `pypdf`, `openpyxl`; LibreOffice for PDF export):
- `python3 <skill>/scripts/build_resume.py <resume.json> <out.docx>`: builds a clean single-column, ATS-safe .docx and .pdf.
- `python3 <skill>/scripts/ats_check.py applications/<folder>/ [--min 80]`: checks the PDF the way an ATS reads it and writes `ats-report.md`.
- `python3 <skill>/scripts/tracker.py add|update|list ...`: keeps `tracker/applications.xlsx` (run from the workspace root).

## First run: onboarding (required)
If `profile/master-resume.md` or `profile/answers.md` doesn't exist, or still contains `TODO`, run onboarding before anything else. Follow `references/onboarding.md` step by step: ask the questions interactively, a few at a time, and write the answers into the templates from `templates/`. Don't dump the whole questionnaire at once. When it's done, summarize the profile and ask the user to confirm it.

If the user says "update my profile" or "re-run setup", run onboarding again, showing the current answers as defaults.

## Modes
- **Full search** ("find me jobs"): steps 1→5.
- **Single job** (user pastes a link): go to step 2 with that job, then 3→5.
- **Status** ("how are my applications going?"): `tracker.py list` and summarize. If they say "I submitted X", run `update --status Submitted`.

## 1. Search
Read `profile/preferences.md` for target roles, seniority, locations, work mode, industries, companies to avoid, and **sources**.
- If the user picked specific job sites, search those (see `references/sources.md` for URLs and search patterns).
- If they left it open ("search wherever"), choose the best mix yourself from `references/sources.md` for their field and location, and tell them which sites you used.
- Sites that need login (LinkedIn, Wellfound, paid boards): use the browser with the user's own session; if not signed in, ask them to sign in.
- **Only open jobs.** Open each job's direct link and confirm it still accepts applications before showing it. Skip anything closed, expired, or that you couldn't verify.
- Skip jobs already in the tracker.

## 2. Score and shortlist
Score with `references/scoring.md`. Show a table:

| # | Company | Role | Location / mode | Posted | Score | Why it fits / risks |

Add each finalist to the tracker with `--status Found`. Ask the user which ones to pursue (interactive multi-select). Don't continue without their choice.

## 3. Tailor the resume (one per job)
Re-check the job is still open first; if it closed, mark it `Discarded` ("Job closed") and move on.
1. Create `applications/YYYY-MM-DD_company_role/` (lowercase, hyphens) and save `job.md`: link, full description, score, and `## Keywords to target in resume` (15–25 terms copied exactly as the posting writes them).
2. Write `resume.json` from `profile/master-resume.md` following `references/resume-rules.md` (schema in `templates/resume_example.json`).
3. Build: `build_resume.py applications/<folder>/resume.json "applications/<folder>/<First>_<Last>_Resume_<Company>.docx"`.
4. Run `ats_check.py`. Iterate until it passes (≥ 80% keyword coverage, ≤ 2 pages, readable contact info) or until the only gaps are skills the user doesn't actually have. Ask the user about those gaps (interactive), and never add them on your own.
5. If the job asks for a cover letter, write one (rules in `resume-rules.md`).
6. Show the user the result (coverage %, page count, what changed) and get their OK before filling the form.

## 4. Fill the application (browser)
Only after the user approves that resume.
1. Open the job link in a new tab. If it's closed → mark `Discarded`, tell the user, and move on. If it needs login → pause and ask the user to sign in.
2. Upload the tailored PDF. If the site has a hidden `input[type=file]`, use the browser tool's file upload; if it only offers a native file picker (common on LinkedIn), reveal the file for the user (`open -R <path>` on macOS, `explorer /select,<path>` on Windows) and ask them to upload it.
3. Fill fields from `answers.md`, word for word. Open-ended questions: write 80–150 words in the user's voice from `master-resume.md` + `job.md`, concrete, no clichés.
4. **Work experience and education: never leave them empty.** Whenever a form has these sections, add every role and every degree from `master-resume.md` (title, company, dates, short description; degree, school, dates), even if the section looks optional or the resume is already attached. Recruiters search those fields, and some "optional-looking" sections are actually required. If resume autofill duplicates or mixes up entries, fix them. Fill languages, skills and websites from the resume too.
5. Log every question and the answer you gave in `applications/<folder>/answers.md`; mark anything unanswered `⚠️ PENDING`.
6. **Stop on the final review screen. Don't submit.** Tell the user: "Ready for review: <company>. Check the open tab and click Submit yourself." List anything still pending.
See `references/form-tips.md` for ATS-specific tips (Workday, Greenhouse, Lever, LinkedIn, iCIMS, Oracle).

## 5. Track
`tracker.py update --link <url> --status "Ready for review" --folder applications/<folder>`.
Finish with a summary: how many are ready, which are pending and why, and any new answers saved to `answers.md`.

## Learning over time
When the user answers a new question (a form field, a correction, a preference), save it in `answers.md` or `preferences.md` so you never ask again. When they correct how you work, add it to `preferences.md` under "How I like to work".

## Installing or sharing this skill
If the user asks how to install this skill (or share it with someone), explain the option for their tool. Repo: https://github.com/fifitrujilloPD/job-application-assistant
- **Claude Code:** `/plugin marketplace add fifitrujilloPD/job-application-assistant`, then `/plugin install job-application-assistant@job-application-assistant`. Or paste the repo link and say "install this".
- **Cursor, Codex, Gemini CLI and other agents with a terminal:** paste the repo link and say "install this". The agent follows `AGENT_INSTALL.md` and runs the installer. Manual: `curl -fsSL https://raw.githubusercontent.com/fifitrujilloPD/job-application-assistant/main/install/remote-install.sh | bash` (Windows: `irm .../install/remote-install.ps1 | iex`).
- **claude.ai:** download `dist/job-application-assistant.skill` from the repo → Settings → Capabilities → Skills → Upload. (It can't install from a link.)
- **ChatGPT:** can't install from a link; follow `adapters/chatgpt/SETUP.md` (Project or Custom GPT with the instructions and files).
- To update: run the installer again (or `/plugin update` in Claude Code). Profile files in the workspace are never overwritten.

## References
- `references/onboarding.md`: the setup interview.
- `references/sources.md`: job sites and search patterns.
- `references/scoring.md`: how to score and filter jobs.
- `references/resume-rules.md`: resume tailoring, ATS rules, cover letters.
- `references/form-tips.md`: tips for each application system.
