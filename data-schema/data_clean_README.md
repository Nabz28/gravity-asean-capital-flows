# Gravity — cleaned, categorised data (export-ready)
- **independent/** = X (macro drivers, CEIC): pull (per-country) + push (global) factors.
- **dependent/**   = Y (asset-price moves, TradingView): FX, 10Y yield, equity -> capital-inflow proxy.
- **analysis/analysis_panel.csv** = merged country-month panel (X lagged 1m + Y), the estimation dataset.
30 economies, monthly 1997-2026. Built by scripts/build_analysis_panel.py. Econometrics: analysis/run_econometrics*.R.
