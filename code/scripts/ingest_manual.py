#!/usr/bin/env python3
"""
Gravity — manual CEIC export ingester.

Fallback path for when you only have CEIC *web* access (no API). You select series in
the CEIC Insights UI, click Download (Excel/CSV), and drop the files into
gravity/data/raw/manual/. This script parses them into the same tidy long panel
(panel_long.csv) the API scraper produces.

Filename convention (recommended, lets us auto-tag country + indicator):
    {COUNTRY}_{INDICATOR}.xlsx        e.g.  IDN_B1.xlsx   (Indonesia, CPI)
    {COUNTRY}_{INDICATOR}_anything.csv
If the filename doesn't match, the file is still parsed but country/indicator are left
blank for you to fill (the script logs which files need attention).

CEIC Excel exports vary, but the common shape is: a few metadata rows at top
(Country / Series / Source / Frequency / Unit), then a table of Date | Value(s).
This parser is best-effort and handles wide (many series in columns) and tall layouts.

Install:  pip install pandas openpyxl
Usage:    python ingest_manual.py
          python ingest_manual.py --dir /path/to/exports
"""
from __future__ import annotations
import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = ROOT / "data" / "raw" / "manual"
PANEL = ROOT / "data" / "processed" / "panel_long.csv"
DEFAULT_DIR.mkdir(parents=True, exist_ok=True)
PANEL.parent.mkdir(parents=True, exist_ok=True)

FNAME_RE = re.compile(r"^([A-Z]{3})_([A-Z]\d{1,2})", re.IGNORECASE)
DATE_RE = re.compile(r"\d{4}[-/.]\d{1,2}([-/.]\d{1,2})?|\d{1,2}[-/.]\d{4}|^\d{4}$|[A-Za-z]{3,9}\s+\d{4}")


def parse_filename(name: str):
    m = FNAME_RE.match(name)
    if m:
        return m.group(1).upper(), m.group(2).upper()
    return "", ""


def looks_like_date(x) -> bool:
    return bool(x) and bool(DATE_RE.search(str(x).strip()))


def ingest_file(path: Path, rows_out: list) -> int:
    try:
        import pandas as pd
    except ImportError:
        raise SystemExit("pandas required: pip install pandas openpyxl")

    country, indicator = parse_filename(path.name)
    added = 0
    try:
        if path.suffix.lower() in (".xlsx", ".xls"):
            raw = pd.read_excel(path, header=None, dtype=str)
        else:
            raw = pd.read_csv(path, header=None, dtype=str)
    except Exception as e:
        print(f"  ! cannot read {path.name}: {e}")
        return 0

    # find the header row = first row whose first cell looks like a date in the row BELOW,
    # i.e. locate the column where dates start.
    n_rows, n_cols = raw.shape
    # Find date column: the column with the most date-like cells.
    date_col, best = 0, -1
    for c in range(min(n_cols, 5)):
        cnt = sum(looks_like_date(raw.iat[r, c]) for r in range(n_rows))
        if cnt > best:
            best, date_col = cnt, c
    if best <= 0:
        print(f"  ! no date column detected in {path.name} (cols={n_cols}); skipping")
        return 0

    # first data row = first row in date_col that is a date
    first_data = next((r for r in range(n_rows) if looks_like_date(raw.iat[r, date_col])), None)
    if first_data is None:
        return 0

    # series header = the metadata above the data; series names usually on a row just above
    # the first data row, across the value columns.
    value_cols = [c for c in range(n_cols) if c != date_col]
    # series name candidate: scan upward for a non-empty text row
    name_row = None
    for r in range(first_data - 1, -1, -1):
        if any(str(raw.iat[r, c]).strip() not in ("", "nan", "None") for c in value_cols):
            name_row = r
            break

    for c in value_cols:
        series_name = ""
        if name_row is not None:
            series_name = str(raw.iat[name_row, c]).strip()
            if series_name in ("nan", "None"):
                series_name = ""
        for r in range(first_data, n_rows):
            d = str(raw.iat[r, date_col]).strip()
            v = str(raw.iat[r, c]).strip()
            if not looks_like_date(d) or v in ("", "nan", "None"):
                continue
            rows_out.append([country, indicator, series_name, "", d, v, "", "", f"manual:{path.name}"])
            added += 1
    flag = "" if (country and indicator) else "  <-- needs country/indicator tag"
    print(f"  {path.name}: +{added} rows{flag}")
    return added


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(DEFAULT_DIR))
    args = ap.parse_args()
    src = Path(args.dir)
    files = sorted([p for p in src.glob("**/*") if p.suffix.lower() in (".xlsx", ".xls", ".csv")])
    if not files:
        print(f"No .xlsx/.csv files in {src}. Drop CEIC exports there and re-run.")
        return
    print(f"Ingesting {len(files)} files from {src} ...")
    rows = []
    for f in files:
        ingest_file(f, rows)

    new = not PANEL.exists()
    with open(PANEL, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["country", "indicator", "indicator_name", "series_id",
                        "date", "value", "unit", "frequency", "source"])
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows -> {PANEL}")


if __name__ == "__main__":
    main()
