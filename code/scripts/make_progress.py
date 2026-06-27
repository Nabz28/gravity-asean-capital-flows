#!/usr/bin/env python3
"""
Gravity — regenerate docs/PROGRESS.md from config + live data/status.json.
Run any time during/after a scrape to refresh the coverage matrix.
Usage: python make_progress.py
"""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
CFG = ROOT / "config"
STATUS = ROOT / "data" / "status.json"
OUT = ROOT / "docs" / "PROGRESS.md"

SYM = {"done": "✅", "na": "—", "fail": "❌", "found": "🔎", None: "·"}


def main():
    countries = json.load(open(CFG / "countries.json", encoding="utf-8"))["countries"]
    smap = json.load(open(CFG / "series_map.json", encoding="utf-8"))
    inds = [i for i in smap["indicators"] if not i.get("derived")]
    status = json.load(open(STATUS, encoding="utf-8")) if STATUS.exists() else {}

    def st(code, icode):
        return status.get(f"{code}:{icode}", {}).get("state")

    total = len(countries) * len(inds)
    done = sum(1 for c in countries for i in inds if st(c["code"], i["code"]) == "done")
    na = sum(1 for c in countries for i in inds if st(c["code"], i["code"]) == "na")
    fail = sum(1 for c in countries for i in inds if st(c["code"], i["code"]) == "fail")
    pend = total - done - na - fail

    lines = []
    lines.append("# Gravity — Scrape Progress Tracker\n")
    lines.append(f"_Auto-generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC} by make_progress.py. "
                 "Do not hand-edit; it is overwritten._\n")
    lines.append(f"**Coverage:** {done}/{total} done · {na} N/A · {fail} failed · {pend} pending "
                 f"({100*done/total:.0f}% complete)\n")
    lines.append("Legend: ✅ done · 🔎 found (dry-run) · — N/A (no series) · ❌ failed · · pending\n")

    # per-tier summary
    lines.append("## By tier\n")
    lines.append("| Tier | Indicators | Jobs | Done | N/A | Fail | Pending |")
    lines.append("|------|-----------|------|------|-----|------|---------|")
    for t in (1, 2, 3):
        ti = [i for i in inds if i.get("tier") == t]
        jobs = len(ti) * len(countries)
        d = sum(1 for c in countries for i in ti if st(c["code"], i["code"]) == "done")
        n = sum(1 for c in countries for i in ti if st(c["code"], i["code"]) == "na")
        f = sum(1 for c in countries for i in ti if st(c["code"], i["code"]) == "fail")
        lines.append(f"| {t} | {len(ti)} | {jobs} | {d} | {n} | {f} | {jobs-d-n-f} |")
    lines.append("")

    # matrix: indicators as rows, countries as columns (compact codes)
    lines.append("## Coverage matrix (rows = indicator, cols = country)\n")
    codes = [c["code"] for c in countries]
    # split into two halves so the table is readable
    half = (len(codes) + 1) // 2
    for grp, label in ((codes[:half], "Group A"), (codes[half:], "Group B")):
        lines.append(f"### {label}\n")
        lines.append("| Ind | " + " | ".join(grp) + " |")
        lines.append("|-----|" + "|".join(["----"] * len(grp)) + "|")
        for i in inds:
            cells = []
            for c in countries:
                if c["code"] in grp:
                    cells.append(SYM.get(st(c["code"], i["code"]), "·"))
            lines.append(f"| {i['code']} | " + " | ".join(cells) + " |")
        lines.append("")

    # indicator legend
    lines.append("## Indicator legend\n")
    lines.append("| Code | Tier | Category | Name |")
    lines.append("|------|------|----------|------|")
    for i in inds:
        lines.append(f"| {i['code']} | {i.get('tier')} | {i.get('cat','')} | {i['name']} |")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} ({done}/{total} done)")


if __name__ == "__main__":
    main()
