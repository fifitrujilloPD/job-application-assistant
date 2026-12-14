# Scoring jobs (0–100)

Read the user's targets from `profile/preferences.md` first; the weights below assume nothing about their field.

## Automatic discards (don't show; count them in the summary)
- Closed, expired, or not verifiable (you couldn't open the direct link this session).
- Posted longer ago than the user's recency limit (default 21 days).
- Seniority clearly outside the user's range (e.g. Director when they're mid-level, or entry-level when they're senior), or years required ≥ their years + 4.
- Work mode or location they ruled out (e.g. on-site in a city they won't move to).
- Requirements they can't meet and said so (clearance, license, degree...).
- Companies or industries on their "avoid" list, including their current employer.
- Vague staffing-agency posts with no identifiable client company.
- Already in the tracker.

## Score
| Criterion | Weight | How |
|---|---|---|
| Role fit | 30 | Title and responsibilities match a target role = 30; adjacent role = 15–20 |
| Skills match | 25 | Share of the posting's must-have skills backed by `master-resume.md` |
| Seniority | 15 | Inside their range = 15; one level off = 8 |
| Location / work mode | 15 | Matches their preferred mode and location = 15; acceptable but not preferred = 8 |
| Pay & company | 15 | Posted pay meets their range (or not posted but typical for the company) and a stable company or funded startup = 15; partial = 8; pay below range = 0 |

**Threshold:** show jobs ≥ the user's minimum (default 60). If fewer than 5 qualify, lower to 50 and say so.

## "Why it fits" column
One line: main strength + main risk. Example: "Design systems + fintech match your last two roles · Risk: asks for 5+ years".
