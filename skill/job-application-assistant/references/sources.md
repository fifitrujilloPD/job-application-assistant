# Job sources and search patterns

Use the sources the user chose in `profile/preferences.md`. If they said "search wherever", pick the 3–5 best for their field and location from this list and say which ones you used. Replace `<role>` with each target title and `<location>` with their city/state (or "United States").

## General boards
- **LinkedIn** (browser, user's session): `https://www.linkedin.com/jobs/search/?keywords=<role>&location=<location>&f_TPR=r604800` (past week; `r1209600` = 2 weeks, `r2592000` = 30 days). Work mode: `&f_WT=2` remote, `1` on-site, `3` hybrid. Skip anything marked "No longer accepting applications".
- **Indeed**: `https://www.indeed.com/jobs?q=<role>&l=<location>&fromage=14` (`&sc=0kf%3Aattr(DSQF7)%3B` = remote).
- **Glassdoor**: `https://www.glassdoor.com/Job/jobs.htm?sc.keyword=<role>&locKeyword=<location>`.
- **ZipRecruiter**: `https://www.ziprecruiter.com/jobs-search?search=<role>&location=<location>&days=14`.

## Company career sites (often fresher, fewer applicants)
Search engines with site filters:
- `site:boards.greenhouse.io "<role>" "<location or remote>"`
- `site:jobs.lever.co "<role>"`
- `site:jobs.ashbyhq.com "<role>"`
- `site:myworkdayjobs.com "<role>" "<location>"`
- `site:apply.workable.com "<role>"`

## Startups and tech
- **Wellfound** (browser, login): `https://wellfound.com/role/r/<role-slug>` (e.g. `product-designer`, `software-engineer`).
- **Built In**: `https://builtin.com/jobs?search=<role>` (city editions: builtinnyc, builtinboston, builtinsf...).
- **Dice** (tech): `https://www.dice.com/jobs?q=<role>&location=<location>`.
- **Y Combinator jobs**: `https://www.workatastartup.com/jobs`.

## Remote-first
- We Work Remotely `https://weworkremotely.com/remote-jobs/search?term=<role>`
- Remote OK `https://remoteok.com/remote-<role-slug>-jobs`
- Working Nomads, FlexJobs (paid), Remote.co.

## Public sector, education, nonprofit
- **USAJOBS**: `https://www.usajobs.gov/Search/Results?k=<role>&l=<location>`.
- **HigherEdJobs** (universities): `https://www.higheredjobs.com/search/advanced_action.cfm?Keyword=<role>`.
- **Idealist** (nonprofits): `https://www.idealist.org/en/jobs?q=<role>`.

## Niche by field (pick what matches the user)
- Design: Dribbble Jobs, Behance Jobs, AIGA Design Jobs, Coroflot.
- Product: Mind the Product jobs, Product Hunt jobs.
- Engineering/data: Hacker News "Who is hiring" (monthly thread), Stack Overflow alumni boards, Kaggle jobs.
- Marketing: MarketingHire, Growth.Design jobs.
- Healthcare, finance, legal, etc.: ask the user which boards their industry uses and save them in `preferences.md`.

## Paid boards the user subscribes to
Use the user's browser session. Note in `preferences.md` how that site works (filters, where the "Apply" link goes). A date like "Added 3d ago" on an aggregator does **not** prove the job is open: always click through to the employer's own application page and check there.

## Verifying a job is open
- The employer's application page loads and shows an Apply button.
- No "no longer accepting applications", "position filled", "job removed", or 404.
- If the aggregator says removed but the employer's ATS still shows Apply, the ATS is what counts.
