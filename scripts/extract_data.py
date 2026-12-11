#!/usr/bin/env python3
"""Extract and validate Japan Internet traffic datasets from gt010108.xlsx and 001088242.pdf."""

import json
import re
from pathlib import Path
import openpyxl
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
XLSX_PATH = ROOT / "gt010108.xlsx"
PDF_PATH = ROOT / "001088242.pdf"
OUT_PATH = ROOT / "data" / "traffic_data.json"


def _num(v):
    if isinstance(v, (int, float)):
        return float(v)
    return None


def parse_sheet1(ws):
    """Parse Sheet 1 semi-annual traffic & estimation table (2004-09 to 2026-05)."""
    rows = []
    cur_year = None
    for r in range(7, 54):
        y_raw = ws.cell(r, 1).value
        m_raw = ws.cell(r, 2).value
        if y_raw is not None:
            m = re.search(r"(\d{4})", str(y_raw))
            if m:
                cur_year = int(m.group(1))
        if m_raw is None or cur_year is None:
            continue
        m = re.search(r"(\d{1,2})", str(m_raw))
        if not m:
            continue
        month = int(m.group(1))
        # Columns: 3..16 = 9-ISP (C..P), 17..30 = 5-ISP (Q..AD),
        # 31 = C (IX avg), 32 = IX peak, 33 = X9, 34 = X5, 35 = subs (thousands)
        rec = {
            "year": cur_year,
            "month": month,
            "date": f"{cur_year:04d}-{month:02d}",
            "isp9": {
                "total_in": _num(ws.cell(r, 3).value),
                "total_out": _num(ws.cell(r, 4).value),
                "per_sub_in": _num(ws.cell(r, 5).value),
                "per_sub_out": _num(ws.cell(r, 6).value),
                "a1_in": _num(ws.cell(r, 7).value),
                "a1_out": _num(ws.cell(r, 8).value),
                "a2_in": _num(ws.cell(r, 9).value),
                "a2_out": _num(ws.cell(r, 10).value),
                "b1_in": _num(ws.cell(r, 11).value),
                "b1_out": _num(ws.cell(r, 12).value),
                "b2_in": _num(ws.cell(r, 13).value),
                "b2_out": _num(ws.cell(r, 14).value),
                "b3_in": _num(ws.cell(r, 15).value),
                "b3_out": _num(ws.cell(r, 16).value),
            },
            "isp5": {
                "total_in": _num(ws.cell(r, 17).value),
                "total_out": _num(ws.cell(r, 18).value),
                "per_sub_in": _num(ws.cell(r, 19).value),
                "per_sub_out": _num(ws.cell(r, 20).value),
                "a1_in": _num(ws.cell(r, 21).value),
                "a1_out": _num(ws.cell(r, 22).value),
                "a2_in": _num(ws.cell(r, 23).value),
                "a2_out": _num(ws.cell(r, 24).value),
                "b1_in": _num(ws.cell(r, 25).value),
                "b1_out": _num(ws.cell(r, 26).value),
                "b2_in": _num(ws.cell(r, 27).value),
                "b2_out": _num(ws.cell(r, 28).value),
                "b3_in": _num(ws.cell(r, 29).value),
                "b3_out": _num(ws.cell(r, 30).value),
            },
            "ix_c": _num(ws.cell(r, 31).value),
            "ix_peak": _num(ws.cell(r, 32).value),
            "share_9isp": _num(ws.cell(r, 33).value),
            "share_5isp": _num(ws.cell(r, 34).value),
            "subscriptions_k": _num(ws.cell(r, 35).value),
        }
        rows.append(rec)
    return rows


def parse_sheet2(ws):
    """Parse Sheet 2 weekly 2-hour intraday traffic (9 Cooperative ISPs, May 2021-May 2026)."""
    years = [2021, 2022, 2023, 2024, 2025, 2026]
    ul_cols = {2021: 5, 2022: 7, 2023: 9, 2024: 11, 2025: 13, 2026: 15}
    dl_cols = {2021: 17, 2022: 19, 2023: 21, 2024: 23, 2025: 25, 2026: 27}
    # Rotate rows so slot 0 is Mon 00:00 (row 8: Sun/Mon 23:00-01:00) through Sun 22:00 (row 7)
    row_order = list(range(8, 91)) + [7]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    slots = []
    for idx, r in enumerate(row_order):
        day = days[idx // 12]
        hour = (idx % 12) * 2
        slots.append({"index": idx, "day": day, "hour": hour, "label": f"({day}){hour}h"})

    dl = {str(y): [round(_num(ws.cell(r, dl_cols[y]).value) / 1000.0, 4) for r in row_order] for y in years}
    ul = {str(y): [round(_num(ws.cell(r, ul_cols[y]).value) / 1000.0, 4) for r in row_order] for y in years}
    return {"slots": slots, "download_tbps": dl, "upload_tbps": ul}


def extract_mobile_from_pdf():
    """Extract quarterly mobile DL/UL series (2011-03 to 2026-03) from Page 10 vector curves."""
    doc = pymupdf.open(PDF_PATH)
    page = doc[9]
    y_top, y_bot = 120.85198974609375, 413.85498046875

    def y_to_tbps(y):
        return 60.0 * (y_bot - y) / (y_bot - y_top)

    dl_pts, ul_pts = None, None
    for d in page.get_drawings():
        col = d.get("color")
        if not col:
            continue
        rgb = tuple(round(c, 2) for c in col)
        if rgb not in ((1.0, 0.6, 0.2), (0.0, 0.69, 0.31)):
            continue
        pts = []
        for it in d["items"]:
            if it[0] == "l":
                if not pts:
                    pts.append(it[1])
                pts.append(it[2])
        if len(pts) == 61:
            vals = [round(y_to_tbps(pt.y), 3) for pt in pts]
            if rgb == (1.0, 0.6, 0.2):
                dl_pts = vals
            else:
                ul_pts = vals

    assert dl_pts and ul_pts and len(dl_pts) == 61 and len(ul_pts) == 61, "Failed to extract 61 mobile points"
    records = []
    year, month = 2011, 3
    for i in range(61):
        records.append({
            "date": f"{year:04d}-{month:02d}",
            "year": year,
            "month": month,
            "download_tbps": dl_pts[i],
            "upload_tbps": ul_pts[i],
        })
        month += 3
        if month > 12:
            month -= 12
            year += 1
    assert records[-1]["date"] == "2026-03"
    return records


def validate(data):
    """Assert headline May 2026 metrics & YoY percentages match 001088242.pdf."""
    ts = {r["date"]: r for r in data["timeseries"]}
    r26, r25 = ts["2026-05"], ts["2025-05"]

    def yoy(a, b):
        return (a / b - 1.0) * 100.0

    checks = [
        ("Total DL Tbps", round(r26["isp9"]["total_out"] / 1000, 1), 48.0),
        ("Total UL Tbps", round(r26["isp9"]["total_in"] / 1000, 1), 5.2),
        ("Total DL YoY %", round(yoy(r26["isp9"]["total_out"], r25["isp9"]["total_out"]), 1), 15.5),
        ("Total UL YoY %", round(yoy(r26["isp9"]["total_in"], r25["isp9"]["total_in"]), 1), 15.1),
        ("Share X %", round(r26["share_9isp"] * 100, 1), 55.3),
        ("A1 Out Tbps", round(r26["isp9"]["a1_out"] / 1000, 1), 26.5),
        ("A1 In Tbps", round(r26["isp9"]["a1_in"] / 1000, 1), 2.9),
        ("A2 In Tbps", round(r26["isp9"]["a2_in"] / 1000, 1), 7.5),
        ("A2 Out Tbps", round(r26["isp9"]["a2_out"] / 1000, 1), 7.0),
        ("B1 In Tbps", round(r26["isp9"]["b1_in"] / 1000, 2), 4.56),
        ("B1 Out Tbps", round(r26["isp9"]["b1_out"] / 1000, 2), 0.97),
        ("IX C Tbps", round(r26["ix_c"] / 1000, 1), 14.2),
        ("B2 In Tbps", round(r26["isp9"]["b2_in"] / 1000, 1), 24.1),
        ("B2 Out Tbps", round(r26["isp9"]["b2_out"] / 1000, 1), 3.6),
        ("B3 In Tbps", round(r26["isp9"]["b3_in"] / 1000, 1), 3.5),
        ("B3 Out Tbps", round(r26["isp9"]["b3_out"] / 1000, 2), 1.09),
        ("Subs Million", round(r26["subscriptions_k"] / 1000, 1), 47.4),
        ("Mobile DL 2026-03", round(data["mobile"][-1]["download_tbps"], 1), 10.2),
        ("Mobile UL 2026-03", round(data["mobile"][-1]["upload_tbps"], 1), 0.9),
    ]
    for name, got, exp in checks:
        assert got == exp, f"Mismatch on {name}: got {got}, expected {exp}"
    print(f"Validated {len(checks)} headline metrics successfully.")


def main():
    wb = openpyxl.load_workbook(XLSX_PATH, data_only=True)
    data = {
        "timeseries": parse_sheet1(wb.worksheets[0]),
        "weekly": parse_sheet2(wb.worksheets[1]),
        "mobile": extract_mobile_from_pdf(),
    }
    validate(data)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(data['timeseries'])} semi-annual rows, 84 weekly slots, {len(data['mobile'])} mobile rows).")


if __name__ == "__main__":
    main()
