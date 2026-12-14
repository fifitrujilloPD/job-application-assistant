# Resume tailoring rules

## Honesty (top priority)
- Every company, date, title, metric, tool and achievement comes from `profile/master-resume.md`. Never invent or inflate numbers.
- Allowed: rephrase using the posting's vocabulary when the meaning is the same, reorder bullets, pick a different headline from the user's approved list, drop irrelevant bullets, move relevant skills first.
- Never change job titles.
- If an important keyword has no support in `master-resume.md`, list it as missing in `ats-report.md` and ask the user whether they have real experience with it. Add it only if they confirm, and then save it to `master-resume.md` too.

## Format
- Build with `scripts/build_resume.py` from a `resume.json` (schema: `templates/resume_example.json`). If the user wants to keep their own resume design, copy its style choices (font, colors, section order) into the JSON's `style` block, but keep it single-column.
- Max 2 pages (1 page if the user asked or has < 5 years of experience).
- 3–5 bullets for recent roles, 2–3 for older ones. Bullet = action verb + what + impact/metric.
- Present tense for current roles, past tense for previous ones. US English spelling.
- File name: `<First>_<Last>_Resume_<Company>.pdf`.

## Passing ATS filters (required: `scripts/ats_check.py` must pass)
ATS systems (Workday, Greenhouse, Lever, iCIMS, Taleo, LinkedIn Easy Apply) parse the file's text and recruiters filter by exact keywords and job title.

**Keywords**
- `job.md` must have `## Keywords to target in resume` with 15–25 terms **copied exactly as the posting writes them** (hard skills, tools, methods, domain, the role title). No synonyms: "usability testing" ≠ "user testing".
- Target **≥ 80% coverage** of keywords backed by the master resume. Unbacked ones stay missing; ask the user, never slip them in.
- Put important keywords **in context** (summary or bullets), not only in Skills. The top 5 ideally appear twice. No stuffing (> 3 times looks like spam).
- First mention: acronym + long form when the posting uses either ("Search Engine Optimization (SEO)").
- Match the posting's word form when natural ("prototyping" vs "prototypes").
- No hidden, white or tiny text. Ever.

**Title**
- The headline uses the posting's exact title (without level, e.g. "Data Analyst") if that's truthful for the user; otherwise the closest approved headline. Past job titles never change.
- The summary opens with that title + years of experience from the master resume.

**Format the ATS can read** (build_resume.py already does this; don't break it)
- One column; no tables, images, icons, text boxes, or text in headers/footers.
- Standard headings: `Experience`, `Education`, `Skills` (`Skills & Languages`, `Certifications`, `Projects` are fine).
- Contact info as **visible plain text**: City, State · phone · email · written-out URLs (`linkedin.com/in/...`), not just the word "LinkedIn" as a link.
- Each role: Title · Company, City · `Mon YYYY – Mon YYYY` / `Present`.
- Standard font, "•" bullets, no emojis.
- Deliver a text PDF and keep the .docx; if a portal's parser chokes on the PDF, upload the .docx.

**Check**
`python3 <skill>/scripts/ats_check.py applications/<folder>/` → writes `ats-report.md`. Fix and rebuild until it passes, or until the only gaps are unsupported keywords (explain them).

## Summary
2–3 lines, tailored to the role: title + years + 2 strongest relevant achievements/skills. Avoid "passionate", "dynamic", "results-driven", "team player".

## Cover letter (only if requested or the user's preference says so)
3 short paragraphs, ≤ 250 words: (1) why this company/product, specifically; (2) two achievements from the master resume that connect to the role; (3) availability and a polite close. Same header as the resume. Use the tone from `preferences.md`.
