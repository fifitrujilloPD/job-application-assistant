#!/usr/bin/env python3
"""Check whether a tailored resume passes ATS filters, reading the PDF the way an ATS does.

Usage: python3 ats_check.py applications/<folder>/ [--min 80]

Reads from the folder:
  - the resume PDF/.docx (any *Resume*.pdf, or the only PDF in the folder)
  - resume.json (for the candidate's name, optional)
  - job.md (role title on the first line "# <Role> — <Company>", and a
    "## Keywords to target in resume" section with comma-separated terms)
Writes ats-report.md in the folder; exits 1 if anything critical fails.

Checks: extractable text and <= 2 pages; contact info as text (name, email, phone,
city/state, LinkedIn/portfolio URLs); standard section headings; .docx structure
(no tables, images, text boxes, header/footer text, multiple columns); readable
date ranges; odd characters; the posting's job title; keyword coverage >= --min %.
"""
import json
import re
import sys
from pathlib import Path

from docx import Document
from pypdf import PdfReader

STD_SECTIONS = {
    "experience": ["experience", "work experience", "professional experience", "employment"],
    "education": ["education"],
    "skills": ["skills"],
}
MONTH = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? \d{4}"
DATE_RANGE = re.compile(MONTH + r"\s*[–-]\s*(" + MONTH + r"|Present)")


def norm(s):
    s = s.lower().replace("‑", "-").replace("‐", "-")
    s = re.sub(r"[‐-―]", "-", s)
    s = re.sub(r"\s+", " ", s)
    return s


def variants(kw):
    """Equivalent forms of a keyword (plural, hyphen/space, '/' and '&')."""
    k = norm(kw.strip())
    out = {k, k.replace("-", " "), k.replace(" ", "-"), k.replace(" & ", " and "), k.replace(" and ", " & "),
           k.replace("/", " / "), k.replace(" / ", "/")}
    out |= {v[:-1] for v in list(out) if v.endswith("s") and len(v) > 4}
    out |= {v + "s" for v in list(out) if not v.endswith("s")}
    return {v for v in out if v}


def found(kw, text):
    return any(re.search(r"(?<![a-z0-9])" + re.escape(v) + r"(?:ly|ed|ing)?(?![a-z0-9])", text) for v in variants(kw))


def parse_job(job_md):
    t = job_md.read_text(encoding="utf-8")
    first = t.splitlines()[0].lstrip("# ").strip()
    role = re.split(r"\s+[—–]\s+", first)[0].strip()
    if " - " in role:  # "Senior Associate - Product Designer" / "Product Designer - Dashboard"
        parts = [x.strip() for x in role.split(" - ")]
        role = next((x for x in parts if re.search(r"designer|manager|researcher|engineer", x, re.I)), parts[0])
    m = re.search(r"## Keywords to target in (?:resume|CV)\s*\n(.+?)(\n## |\Z)", t, re.S)
    kws = []
    if m:
        raw = re.sub(r"\([^)]*\)", lambda x: x.group(0).replace(",", ";"), m.group(1))
        kws = [k.strip(" .\n-*") for k in re.split(r",|\n", raw) if k.strip(" .\n-*")]
    return role, kws


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    minimum = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 80
    pdfs = sorted(folder.glob("*[Rr]esume*.pdf")) or sorted(folder.glob("*[Cc][Vv]*.pdf")) or sorted(folder.glob("*.pdf"))
    if not pdfs:
        sys.exit(f"No resume PDF found in {folder}")
    name = ""
    if (folder / "resume.json").exists():
        name = json.loads((folder / "resume.json").read_text(encoding="utf-8")).get("name", "")
    pdf, docx = pdfs[0], pdfs[0].with_suffix(".docx")
    crit, warn, ok = [], [], []

    reader = PdfReader(str(pdf))
    raw = "\n".join(p.extract_text() or "" for p in reader.pages)
    text = norm(raw)
    pages = len(reader.pages)
    (ok if len(text) > 800 else crit).append(f"Extractable PDF text: {len(text)} characters")
    (ok if pages <= 2 else crit).append(f"Pages: {pages}")

    # Contact
    checks = {
        "Name": bool(name) and norm(name) in text,
        "Email": bool(re.search(r"[\w.+-]+@[\w-]+\.\w+", text)),
        "Phone": bool(re.search(r"\+?\d[\d\s().-]{8,}\d", text)),
        "City/State": bool(re.search(r"\b[a-z .]+, ([a-z]{2}|[a-z]+ ?[a-z]*)\b", text)),
        "LinkedIn URL visible": "linkedin.com/in/" in text,
        "Portfolio/website URL visible": bool(re.search(r"(https?://|www\.)\S+|\b[a-z0-9-]+\.(com|io|me|dev|design|website|site|net|org)\b", text.replace("linkedin.com", ""))),
    }
    for k, v in checks.items():
        if v:
            ok.append(f"Contact: {k}")
        else:
            (crit if k in ("Name", "Email", "Phone") else warn).append(f"Contact: missing {k} as text")

    # Sections
    lines = [norm(l).strip() for l in raw.splitlines()]
    for sec, names in STD_SECTIONS.items():
        hit = any(any(l == n or l.startswith(n + " ") or l.endswith(" " + n) or n in l and len(l) < 45
                      for n in names) for l in lines)
        (ok if hit else warn).append(f"Standard section '{sec.title()}'" + ("" if hit else " not found (use that heading)"))

    # .docx structure
    if docx.exists():
        d = Document(str(docx))
        body = d.element.body.xml
        issues = []
        if d.tables:
            issues.append(f"{len(d.tables)} table(s)")
        if d.inline_shapes or "<w:drawing" in body or "<pic:pic" in body:
            issues.append("images/drawings")
        if "<w:txbxContent" in body:
            issues.append("text boxes")
        for s in d.sections:
            if any(p.text.strip() for p in s.header.paragraphs + s.footer.paragraphs):
                issues.append("text in header/footer")
                break
        if len(d.sections) > 1 or "<w:cols w:num=" in body and 'w:num="1"' not in body:
            issues.append("multiple columns/sections")
        (crit if issues else ok).append(".docx structure: " + (", ".join(issues) if issues else "single column, no tables/images/text boxes"))
        author = d.core_properties.author or ""
        (ok if author and (not name or name.split()[0].lower() in author.lower()) else warn).append(f"Author metadata in .docx: '{author or 'empty'}'")

    # Dates
    n_dates = len(DATE_RANGE.findall(raw))
    (ok if n_dates >= 3 else warn).append(f"Readable date ranges: {n_dates}")

    # Odd characters
    weird = sorted({c for c in raw if 0xE000 <= ord(c) <= 0xF8FF or 0xFB00 <= ord(c) <= 0xFB06 or ord(c) in (0xFFFD,)})
    (warn if weird else ok).append("Odd characters: " + (" ".join(repr(c) for c in weird) if weird else "none"))

    # Role and keywords
    role, kws = parse_job(folder / "job.md") if (folder / "job.md").exists() else ("", [])
    if role:
        role_core = re.sub(r"\b(i|ii|iii|iv|1|2|3|jr\.?|sr\.?|senior|junior|associate|lead)\b", "", norm(role.split(",")[0]))
        role_core = re.sub(r"\s+", " ", role_core).strip(" ,-")
        (ok if found(role_core, text) else warn).append(
            f"Job title ('{role}') in resume" + ("" if found(role_core, text) else ": not found; use it in the headline/summary if truthful"))

    skills_idx = max(text.rfind("skills"), 0)
    body_text, skills_text = text[:skills_idx] if skills_idx else text, text[skills_idx:]
    covered, missing, only_skills = [], [], []
    for k in kws:
        if found(k, text):
            covered.append(k)
            if skills_idx and not found(k, body_text) and found(k, skills_text):
                only_skills.append(k)
        else:
            missing.append(k)
    pct = round(100 * len(covered) / len(kws)) if kws else 0
    if kws:
        (ok if pct >= minimum else crit).append(f"Keyword coverage: {pct}% ({len(covered)}/{len(kws)}), minimum {minimum}%")
    else:
        warn.append("job.md has no '## Keywords to target in resume' section: coverage not measured")

    status = "❌ FAIL" if crit else ("⚠️ PASS WITH WARNINGS" if warn else "✅ PASS")
    out = [f"# ATS check — {pdf.name}", "", f"**Result:** {status} · Keywords {pct}%", ""]
    for title, items in (("Critical", crit), ("Warnings", warn), ("OK", ok)):
        if items:
            out += [f"## {title}"] + [f"- {i}" for i in items] + [""]
    if kws:
        out += ["## Keywords", "| Keyword | Status |", "|---|---|"]
        out += [f"| {k} | {'✅ only in Skills' if k in only_skills else '✅'} |" for k in covered]
        out += [f"| {k} | ❌ missing (add only if master-resume.md supports it) |" for k in missing]
    report = "\n".join(out) + "\n"
    (folder / "ats-report.md").write_text(report, encoding="utf-8")
    print(report)
    sys.exit(1 if crit else 0)


if __name__ == "__main__":
    main()
