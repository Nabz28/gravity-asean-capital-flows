#!/usr/bin/env python3
"""
Gravity — feature builder.

Turns the raw tidy panel (data/processed/panel_long.csv) into a model-ready, aligned,
monthly wide matrix of candidate X-features for the capital-flow algo.

Per-indicator transform logic (see docs/DATA_PLAN.md). Series fall into 3 natures:
  * INDEX   (need YoY%): B1 CPI, I6 REER
  * LEVEL-FLOW (USD; need YoY%, keep level too): D3 exports, D4 imports, D5 reserves
  * ALREADY-YoY / RATE / DIFFUSION (keep as-is): A1 policy, G1 unemp, C2 debt, E4 PMI,
        F1 CLI, F3 confidence, E1 GDP, E2 IP, E3 retail, B3 PPI, D1 current account
Quarterly/annual series are forward-filled to monthly (macro releases persist until revised).

Derived features:
  * A9  real policy rate         = A1 − B1_yoy
  * A1_dUS  carry vs US          = A1 − A1[USA]      (the cross-border carry signal)
  * I1_dUS  (if 10Y present)     = yield − US yield
  * <ind>_z   rolling z-score (60m) of each feature  (cross-sectionally comparable)

Outputs:
  data/processed/features_monthly.csv   wide: index=month, cols="{CC}_{IND}[_suffix]"
  data/processed/features_coverage.csv  per (country,indicator) start/end/n
Usage: pip install pandas ; python build_features.py
"""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "data" / "processed" / "panel_long.csv"
OUT = ROOT / "data" / "processed" / "features_monthly.csv"
COV = ROOT / "data" / "processed" / "features_coverage.csv"

INDEX_YOY = {"B1", "I6"}                       # index -> 12m % change
LEVEL_FLOW = {"D3", "D4", "D5"}                # USD level -> keep level + 12m % change
# everything else kept as published (already YoY, a rate, a ratio, or a diffusion index)


def main():
    import pandas as pd
    import numpy as np

    df = pd.read_csv(PANEL)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["value", "date"])
    # one row per country/indicator/date (keep last source if dup slipped dedup)
    df = df.sort_values("date").drop_duplicates(["country", "indicator", "date"], keep="last")

    # coverage report
    cov = (df.groupby(["country", "indicator"])
             .agg(start=("date", "min"), end=("date", "max"), n=("value", "size"))
             .reset_index().sort_values(["indicator", "country"]))
    cov.to_csv(COV, index=False)

    cols = {}
    for (cc, ind), g in df.groupby(["country", "indicator"]):
        s = g.set_index("date")["value"].sort_index()
        # collapse to month-end, forward-fill lower-freq releases onto the monthly grid
        s = s.resample("MS").last()
        base = f"{cc}_{ind}"
        if ind in INDEX_YOY:
            cols[base + "_yoy"] = s.pct_change(12) * 100.0
        elif ind in LEVEL_FLOW:
            cols[base] = s
            cols[base + "_yoy"] = s.pct_change(12) * 100.0
        else:
            cols[base] = s

    wide = pd.DataFrame(cols).sort_index()
    # forward-fill within each column so quarterly/annual values persist between releases
    wide = wide.ffill(limit=11)

    # ---- derived cross-country features -------------------------------------------------
    countries = sorted({c.split("_")[0] for c in wide.columns})
    for cc in countries:
        a1, b1 = f"{cc}_A1", f"{cc}_B1_yoy"
        if a1 in wide and b1 in wide:
            wide[f"{cc}_A9_realrate"] = wide[a1] - wide[b1]          # real policy rate
        if a1 in wide and "USA_A1" in wide:
            wide[f"{cc}_A1_dUS"] = wide[a1] - wide["USA_A1"]         # carry vs US

    # ---- rolling z-scores (60m) for every column ----------------------------------------
    z = {}
    for c in wide.columns:
        col = wide[c]
        mu = col.rolling(60, min_periods=24).mean()
        sd = col.rolling(60, min_periods=24).std()
        z[c + "_z"] = (col - mu) / sd.replace(0, np.nan)
    wide = pd.concat([wide, pd.DataFrame(z, index=wide.index)], axis=1)

    # trim to the modern modelling window where coverage is real
    wide = wide.loc["1995-01-01":]
    wide.index.name = "date"
    wide.to_csv(OUT)

    nfeat = wide.shape[1]
    nfull = int((wide.loc["2015":].notna().mean() > 0.8).sum())
    print(f"Wrote {OUT}")
    print(f"  shape: {wide.shape[0]} months x {nfeat} features")
    print(f"  {nfull} features with >80% coverage since 2015")
    print(f"  countries: {len(countries)} | coverage report -> {COV.name}")


if __name__ == "__main__":
    main()
