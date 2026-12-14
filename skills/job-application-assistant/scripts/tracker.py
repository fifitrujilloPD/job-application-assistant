#!/usr/bin/env python3
"""Application tracker in <workspace>/tracker/applications.xlsx.

Run from your job-search workspace (or set JOB_WORKSPACE):
  python3 tracker.py add --company X --role Y --link URL --source LinkedIn --score 82 \
      [--location "Remote"] [--status "Ready for review"] [--folder applications/...] [--notes ...]
  python3 tracker.py update --link URL --status Submitted [--notes ...]
  python3 tracker.py list [--status ...]

Statuses: Found · Discarded · Ready for review · Submitted · Interview · Rejected · Offer
"""
import argparse
import os
from datetime import date
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

PATH = Path(os.environ.get("JOB_WORKSPACE", Path.cwd())) / "tracker" / "applications.xlsx"
COLS = ["Date found", "Company", "Role", "Link", "Source", "Location / mode", "Score",
        "Status", "Folder", "Date submitted", "Notes"]
WIDTHS = [11, 22, 30, 40, 13, 20, 8, 18, 34, 13, 40]
STATES = ["Found", "Discarded", "Ready for review", "Submitted", "Interview", "Rejected", "Offer"]
C = {name: i for i, name in enumerate(COLS)}


def open_wb():
    if PATH.exists():
        return load_workbook(PATH)
    PATH.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Applications"
    ws.append(COLS)
    for i, w in enumerate(WIDTHS, 1):
        cell = ws.cell(1, i)
        ws.column_dimensions[cell.column_letter].width = w
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="0F5573")
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{ws.cell(1, len(COLS)).column_letter}1"
    dv = DataValidation(type="list", formula1='"' + ",".join(STATES) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    col = ws.cell(1, C["Status"] + 1).column_letter
    dv.add(f"{col}2:{col}5000")
    return wb


def find(ws, link):
    for row in ws.iter_rows(min_row=2):
        if row[C["Link"]].value == link:
            return row
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["add", "update", "list"])
    for f in ("company", "role", "link", "source", "location", "status", "folder", "notes"):
        ap.add_argument("--" + f)
    ap.add_argument("--score", type=int)
    a = ap.parse_args()
    wb = open_wb()
    ws = wb.active

    if a.cmd == "list":
        for row in ws.iter_rows(min_row=2, values_only=True):
            if not a.status or row[C["Status"]] == a.status:
                keep = (row[C["Date found"]], row[C["Company"]], row[C["Role"]], row[C["Score"]], row[C["Status"]], row[C["Link"]])
                print(" | ".join("" if v is None else str(v) for v in keep))
        return

    if a.cmd == "add":
        if not a.link:
            raise SystemExit("--link is required")
        if find(ws, a.link):
            print("Already tracked:", a.link)
            return
        ws.append([date.today().isoformat(), a.company, a.role, a.link, a.source, a.location, a.score,
                   a.status or "Found", a.folder, None, a.notes])
        cell = ws.cell(ws.max_row, C["Link"] + 1)
        cell.hyperlink = a.link
        cell.font = Font(color="1A56DB", underline="single")
    else:
        row = find(ws, a.link)
        if not row:
            raise SystemExit("Not found: " + str(a.link))
        if a.status:
            row[C["Status"]].value = a.status
            if a.status == "Submitted":
                row[C["Date submitted"]].value = date.today().isoformat()
        for key, val in (("Score", a.score), ("Folder", a.folder), ("Notes", a.notes), ("Location / mode", a.location)):
            if val is not None:
                row[C[key]].value = val
    wb.save(PATH)
    print("OK →", PATH)


if __name__ == "__main__":
    main()
