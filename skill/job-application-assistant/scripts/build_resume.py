#!/usr/bin/env python3
"""Build an ATS-safe, single-column resume (.docx + .pdf) from a JSON file.

Usage: python3 build_resume.py <resume.json> <output.docx> [--no-pdf]

JSON schema (see templates/resume_example.json):
{
  "name": str, "headline": str, "keywords": str (optional, file metadata),
  "contact": [{"text": str, "url": str|null}, ...],
  "summary": str,
  "sections": [
    {"title": "Experience", "entries": [
        {"title": str, "org": str, "dates": str, "bullets": [str, ...], "org_url": str (optional)}]},
    {"title": "Skills", "lines": [{"label": str, "text": str}]}
  ],
  "style": {"font": "Calibri", "accent": "0F5573", "body_pt": 9.5}   (optional)
}
**bold** inside bullets/text is kept. PDF export needs LibreOffice installed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

TEAL = RGBColor(0x0F, 0x55, 0x73)
LINK = RGBColor(0x1A, 0x56, 0xDB)
BLACK = RGBColor(0x1A, 0x1A, 0x1A)
FONT = "Calibri"
BODY = Pt(9.5)


def find_soffice():
    import os, shutil
    for c in ("soffice", "libreoffice"):
        if shutil.which(c):
            return shutil.which(c)
    for c in ("/Applications/LibreOffice.app/Contents/MacOS/soffice",
              r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
        if os.path.exists(c):
            return c
    return None


def run(p, text, size=None, bold=False, italic=False, color=None):
    size = size or BODY
    color = color or BLACK
    r = p.add_run(text)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    r.font.size = size
    r.bold, r.italic = bold, italic
    r.font.color.rgb = color
    return r


def rich(p, text, **kw):
    """Write text keeping **bold** segments."""
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            run(p, part, bold=(i % 2 == 1), **kw)


def hyperlink(p, text, url, size=None, bold=True):
    size = size or BODY
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    for tag, val in (("w:rFonts", None), ("w:color", "1A56DB"), ("w:u", "single"), ("w:sz", str(int(size.pt * 2)))):
        el = OxmlElement(tag)
        if tag == "w:rFonts":
            el.set(qn("w:ascii"), FONT)
            el.set(qn("w:hAnsi"), FONT)
        else:
            el.set(qn("w:val"), val)
        rpr.append(el)
    if bold:
        rpr.append(OxmlElement("w:b"))
    r.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    r.append(t)
    h.append(r)
    p._p.append(h)


def spacing(p, before=0, after=0):
    pf = p.paragraph_format
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.line_spacing = 1.05


def bottom_border(p):
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "808080")):
        b.set(qn(k), v)
    bdr.append(b)
    ppr.append(bdr)


def accent():
    return TEAL


def apply_style(data):
    global FONT, TEAL, BODY
    st = data.get("style") or {}
    FONT = st.get("font", FONT)
    if st.get("accent"):
        TEAL = RGBColor.from_string(st["accent"].lstrip("#").upper())
    if st.get("body_pt"):
        BODY = Pt(float(st["body_pt"]))


def build(data, out):
    apply_style(data)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.left_margin = sec.right_margin = Inches(0.55)
    sec.top_margin = sec.bottom_margin = Inches(0.5)
    right_tab = sec.page_width - sec.left_margin - sec.right_margin
    doc.styles["Normal"].font.name = FONT
    doc.styles["Normal"].font.size = BODY
    # File metadata some ATS read (author/title)
    cp = doc.core_properties
    cp.author = cp.last_modified_by = data["name"]
    cp.title = f'{data["name"]} — {data["headline"]} — Resume'
    cp.keywords = data.get("keywords", "")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    spacing(p)
    run(p, data["name"], Pt(16), bold=True, color=accent())

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    spacing(p)
    run(p, data["headline"], Pt(11), bold=True, color=accent())

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    spacing(p, after=8)
    for i, c in enumerate(data["contact"]):
        if i:
            run(p, " | ", Pt(10), bold=True, color=accent())
        if c.get("url"):
            hyperlink(p, c["text"], c["url"], Pt(10))
        else:
            run(p, c["text"], Pt(10), bold=True, color=accent())

    if data.get("summary"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        spacing(p, after=6)
        rich(p, data["summary"])

    for s in data["sections"]:
        p = doc.add_paragraph()
        spacing(p, before=8, after=4)
        bottom_border(p)
        run(p, s["title"].upper(), Pt(10), bold=True, color=accent())

        for e in s.get("entries", []):
            p = doc.add_paragraph()
            spacing(p, before=4)
            p.paragraph_format.tab_stops.add_tab_stop(right_tab, WD_TAB_ALIGNMENT.RIGHT)
            run(p, e["title"], Pt(10), bold=True, color=accent())
            if e.get("dates"):
                run(p, "\t" + e["dates"], Pt(9.5), color=accent())
            if e.get("org"):
                p = doc.add_paragraph()
                spacing(p, after=2)
                if e.get("org_url"):
                    hyperlink(p, e["org"], e["org_url"], bold=False)
                else:
                    run(p, e["org"], italic=True, color=accent())
            for b in e.get("bullets", []):
                p = doc.add_paragraph()
                spacing(p)
                p.paragraph_format.left_indent = Inches(0.14)
                p.paragraph_format.first_line_indent = Inches(-0.14)
                run(p, "• ")
                rich(p, b)

        for ln in s.get("lines", []):
            p = doc.add_paragraph()
            spacing(p, after=1)
            run(p, ln["label"] + ": ", bold=True, color=accent())
            rich(p, ln["text"])

    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    return out


def to_pdf(docx_path):
    soffice = find_soffice()
    if not soffice:
        print("LibreOffice not found: skipped PDF export (install it from libreoffice.org, or export the .docx to PDF from Word).")
        return None
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(docx_path.parent), str(docx_path)],
                   check=True, capture_output=True)
    return docx_path.with_suffix(".pdf")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    docx_path = build(data, sys.argv[2])
    print(docx_path)
    if "--no-pdf" not in sys.argv:
        print(to_pdf(docx_path))
