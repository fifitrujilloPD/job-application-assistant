# Using Job Application Assistant in ChatGPT

ChatGPT doesn't install "skills" the way Claude does, but you can get the same behavior with a **Project** or a **Custom GPT**.

## Option A: ChatGPT Project (easiest)
1. In ChatGPT, click **Projects → New project**, name it "Job Search".
2. Open the project's **Instructions** and paste everything from `instructions.md` (in this folder).
3. Under **Files**, upload:
   - `skills/job-application-assistant/SKILL.md`
   - everything in `skills/job-application-assistant/references/`
   - the three templates in `skills/job-application-assistant/templates/` (`answers.md`, `master-resume.md`, `preferences.md`)
   - your current resume (.docx or .pdf)
4. Start a chat in the project and say: **"Set up my job-search profile."** It will interview you.
5. When it finishes, ask it to give you the filled `answers.md`, `master-resume.md` and `preferences.md`. Re-upload them to the project's Files so every future chat knows your profile.

## Option B: Custom GPT (needs a paid plan)
1. **Explore GPTs → Create → Configure**.
2. Name: "Job Application Assistant". Instructions: paste `instructions.md`.
3. Knowledge: upload the same files as in Option A.
4. Capabilities: turn on **Web Search** and **Code Interpreter & Data Analysis** (so it can run the resume and ATS scripts if you upload `scripts/`).

## What works differently in ChatGPT
- **Filling forms:** regular ChatGPT can't click inside websites. Use **Agent mode** (if your plan has it) to let it browse and fill forms; it will still stop before Submit. Without Agent mode, it gives you answers to copy and paste.
- **Resumes:** with Code Interpreter on and `scripts/build_resume.py` uploaded, it can produce the .docx (PDF export needs LibreOffice, which isn't available there; open the .docx in Word or Google Docs and export to PDF).
- **Memory:** your profile lives in the files you upload. Re-upload them when they change.
