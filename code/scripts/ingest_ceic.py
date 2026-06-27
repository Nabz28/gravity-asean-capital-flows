#!/usr/bin/env python3
"""
Gravity — CEIC web-export ingester (purpose-built for CEIC's "My Series" xlsx layout).

CEIC's Download produces a WIDE sheet: one row per series, metadata in the first columns
(Series name, Region, Subnational, Frequency, Unit, Source, Status, Series ID, SR Code,
Trade Code, Mnemonic, Function Description, First/Last Obs Date, Last Update Time), then
one column per observation date (datetime headers) holding the values.

This script melts that into the tidy long panel data/processed/panel_long.csv:
    country, indicator, indicator_name, series_id, date, value, unit, frequency, source

Indicator code is taken from the filename prefix, e.g. B1_CPI.xlsx -> indicator B1.
Country (Region) is mapped to ISO3 via config/countries.json (+ aliases).

Usage:
    python ingest_ceic.py                      # ingest every new file in data/raw/manual/
    python ingest_ceic.py --file path.xlsx     # one file
    python ingest_ceic.py --rebuild            # wipe panel + re-ingest all manual files
"""
from __future__ import annotations
import argparse
import csv
import json
import re
from datetime import datetime, date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CFG = ROOT / "config"
MANUAL = ROOT / "data" / "raw" / "manual"
PANEL = ROOT / "data" / "processed" / "panel_long.csv"
INGESTED_LOG = ROOT / "data" / "ingested_files.json"
MANUAL.mkdir(parents=True, exist_ok=True)
PANEL.parent.mkdir(parents=True, exist_ok=True)

META_HEADERS = {  # normalised header label -> our slot
    "region": "region", "subnational": "subnational", "frequency": "frequency",
    "unit": "unit", "source": "source", "status": "status", "series id": "series_id",
    "sr code": "sr_code", "trade code": "trade_code", "mnemonic": "mnemonic",
    "function description": "func", "first obs. date": "first_obs",
    "last obs. date": "last_obs", "last update time": "last_update",
}

PANEL_HEADER = ["country", "indicator", "indicator_name", "series_id",
                "date", "value", "unit", "frequency", "source"]


def build_country_map() -> dict:
    countries = json.load(open(CFG / "countries.json", encoding="utf-8"))["countries"]
    m = {}
    for c in countries:
        names = {c["geo"], c["name"], c["code"]}
        for alt in c.get("alt_geo", []):
            names.add(alt)
        for n in names:
            m[n.strip().lower()] = c["code"]
    # explicit aliases CEIC uses
    aliases = {
        "united states": "USA", "us": "USA", "usa": "USA",
        "korea": "KOR", "south korea": "KOR", "korea, rep.": "KOR", "republic of korea": "KOR",
        "russia": "RUS", "russian federation": "RUS",
        "european union": "EMU", "euro area": "EMU", "eurozone": "EMU", "euro area (eurozone)": "EMU",
        "hong kong": "HKG", "hong kong sar (china)": "HKG", "hong kong sar": "HKG",
        "taiwan": "TWN", "chinese taipei": "TWN",
        "vietnam": "VNM", "viet nam": "VNM",
        "united kingdom": "GBR", "uk": "GBR",
        "saudi arabia": "SAU", "south africa": "ZAF",
    }
    m.update(aliases)
    return m


def indicator_from_filename(name: str) -> str:
    m = re.match(r"^([A-Z]\d{1,2})(?:[_\-.]|$)", name, re.IGNORECASE)
    return m.group(1).upper() if m else ""


def norm_date(v) -> str:
    if isinstance(v, (datetime, date)):
        return v.strftime("%Y-%m-%d")
    s = str(v).strip()
    # handle "2026-05-01 00:00:00"
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    return m.group(1) if m else s


def ingest_file(path: Path, cmap: dict, rows_out: list) -> dict:
    import openpyxl
    indicator = indicator_from_filename(path.name)
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    stats = {"file": path.name, "indicator": indicator, "series": 0, "rows": 0,
             "unmapped_regions": set(), "sheets": []}
    for sn in wb.sheetnames:
        ws = wb[sn]
        it = ws.iter_rows(values_only=True)
        try:
            header = next(it)
        except StopIteration:
            continue
        # locate metadata columns by header label; date columns = datetime headers
        slot = {}
        date_cols = []  # (col_index, iso_date)
        name_col = 0  # col 0 is the series-name column (header often '0' or blank)
        for idx, h in enumerate(header):
            if isinstance(h, (datetime, date)):
                date_cols.append((idx, norm_date(h)))
                continue
            label = str(h).strip().lower() if h is not None else ""
            if label in META_HEADERS:
                slot[META_HEADERS[label]] = idx
        if not date_cols:
            continue
        stats["sheets"].append(sn)
        for row in it:
            if row is None or len(row) == 0:
                continue
            name = row[name_col]
            region = row[slot["region"]] if "region" in slot else None
            if not name or not region:
                continue
            code = cmap.get(str(region).strip().lower())
            if not code:
                stats["unmapped_regions"].add(str(region))
                continue
            series_id = row[slot["series_id"]] if "series_id" in slot else ""
            unit = row[slot["unit"]] if "unit" in slot else ""
            freq = row[slot["frequency"]] if "frequency" in slot else ""
            source = row[slot["source"]] if "source" in slot else ""
            subnat = row[slot["subnational"]] if "subnational" in slot else None
            if subnat:  # skip subnational rows — national only
                continue
            n_pts = 0
            for cidx, iso in date_cols:
                if cidx >= len(row):
                    continue
                val = row[cidx]
                if val is None or val == "":
                    continue
                rows_out.append([code, indicator, str(name), series_id, iso, val,
                                 unit, freq, source])
                n_pts += 1
            if n_pts:
                stats["series"] += 1
                stats["rows"] += n_pts
    stats["unmapped_regions"] = sorted(stats["unmapped_regions"])
    return stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=None)
    ap.add_argument("--rebuild", action="store_true")
    args = ap.parse_args()

    cmap = build_country_map()
    ingested = {}
    if INGESTED_LOG.exists() and not args.rebuild:
        ingested = json.load(open(INGESTED_LOG, encoding="utf-8"))
    if args.rebuild and PANEL.exists():
        PANEL.unlink()
        ingested = {}

    if args.file:
        files = [Path(args.file)]
    else:
        files = sorted(p for p in MANUAL.glob("*.xlsx") if p.name not in ingested)

    if not files:
        print(f"No new files in {MANUAL} (already ingested: {len(ingested)}).")
        return

    rows = []
    all_stats = []
    for f in files:
        st = ingest_file(f, cmap, rows)
        all_stats.append(st)
        ingested[f.name] = {"indicator": st["indicator"], "series": st["series"],
                            "rows": st["rows"]}
        flag = f"  UNMAPPED: {st['unmapped_regions']}" if st["unmapped_regions"] else ""
        print(f"  {f.name}: indicator={st['indicator']} series={st['series']} rows={st['rows']}{flag}")

    new = not PANEL.exists()
    with open(PANEL, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(PANEL_HEADER)
        w.writerows(rows)
    json.dump(ingested, open(INGESTED_LOG, "w", encoding="utf-8"), indent=2)
    print(f"Wrote {len(rows)} rows -> {PANEL} | total files ingested: {len(ingested)}")


if __name__ == "__main__":
    main()
