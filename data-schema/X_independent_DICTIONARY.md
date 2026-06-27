# INDEPENDENT VARIABLES (X) — macro drivers / "pull & push" factors (source: CEIC)
Country-month panel. `x_macro_monthly.csv` (per-country drivers), `x_global_push.csv` (global common factors).
Codes (suffix _yoy = year-on-year %, _z = 60-month rolling z-score, _dUS = differential vs US):
| Code | Meaning | Unit |
|---|---|---|
| A1 | Central-bank policy rate | % |
| A1_dUS | Carry: policy rate minus US policy rate | pp |
| A9_realrate | Real policy rate (A1 - CPI YoY) | pp |
| B1_yoy | CPI inflation | % YoY |
| B3 | PPI inflation | % YoY |
| C2 | Government debt / GDP | % |
| D1 | Current account (z-scored: D1_z) | USD / z |
| D3_yoy / D4_yoy | Export / import growth | % YoY |
| D5_yoy | FX-reserve growth | % YoY |
| E1 | Real GDP growth | % YoY |
| E2 | Industrial production growth | % YoY |
| E3 | Retail-sales growth | % YoY |
| F1 | OECD composite leading indicator | index (~100) |
| F3 | Consumer confidence | index |
| G1 | Unemployment rate | % |
| I6_yoy | Real effective exchange rate change | % YoY |
| E4 | Manufacturing PMI | index (50=neutral) |
| push_us10y_lvl/chg | US 10Y yield level / monthly change | % / pp |
| push_dxy_ret | US dollar index monthly return | % |
| push_spx_ret | US equity (S&P 500) monthly return = global risk | % |
