# Form-filling tips by application system

## General
- Prefer element references (from the page's accessibility tree) over screen coordinates. Layouts shift after cookie banners close, dropdowns open or the page scrolls, and a coordinate click can land on the wrong control (or type into the wrong field).
- After typing into a long text area, verify the saved value (read it back). Some sites drop characters; if so, set the value directly and nudge with a keystroke so the site registers it.
- Decline non-essential cookies.
- Never click a button whose label means "submit" (Submit, Apply, Send, Enviar, Finish application).
- If a dropdown is searchable, type, press Enter, then pick the exact option. Check the chosen value afterwards, since some widgets pick the first fuzzy match (e.g. the wrong field of study).
- Closing a picker with Escape can undo the selection on some sites (Workday); click outside instead.
- "How did you hear about us?": answer truthfully (the site where the user found the job). If that site isn't listed, use the closest truthful option (e.g. "Company website" when the aggregator sent them to the company's page).

## LinkedIn Easy Apply
- Contact info is prefilled from the profile; check phone, email and location match `answers.md`.
- File upload uses a native picker → ask the user to upload the PDF.
- Multi-page modal: "Next" and "Review" are fine; the last button ("Submit application") is the user's.

## Workday
- Requires an account per company: the user must sign in or create it themselves.
- Has a real `input[type=file]` → upload with the browser tool.
- Resume parsing is often off, so fill Work Experience, Education, Languages and Skills manually from the resume.
- Skills: type, press Enter, then select the exact option; repeat.
- Address is usually required (street + ZIP).
- Steps: My Information → My Experience → Application Questions → Voluntary Disclosures → (Self-Identify) → Review. Stop at Review.

## Greenhouse / Lever / Ashby
- Single page, no account. Resume upload is a file input. Custom questions are at the bottom; EEO is a separate optional section.
- Stop before "Submit application".

## iCIMS / Taleo / Oracle (Candidate Experience)
- Often ask for login or email verification codes, so let the user handle those.
- Long multi-step forms; save progress per step. Stop at the final review/e-signature page; the e-signature itself is the user's.

## Open-ended questions
80–150 words, first person, concrete (one real example with a result from `master-resume.md`), tailored to the company, no clichés. Save the final text in the job folder's `answers.md` so it can be reused.
