# DEPENDENT VARIABLES (Y) — asset-price footprints of capital flows (source: TradingView)
`y_assets_daily_long.csv` (raw daily OHLCV), `y_assets_monthly.csv` (monthly moves + inflow proxy).
| Field | Meaning | Sign convention |
|---|---|---|
| fx_app | Currency appreciation vs USD, monthly % | + = local-currency APPRECIATION (inflow) |
| d_y10 | 10Y sovereign-yield change, monthly (pp) | - = yield compression (inflow) |
| y10_infl | = -d_y10 (yield-compression leg) | + = inflow |
| eq_ret | Equity-composite monthly return % | + = inflow |
| z_fx / z_yld / z_eq | pooled z-scores of the three legs | comparable scale |
| capflow | CAPITAL-INFLOW INDEX = mean(z_fx, z_yld, z_eq), >=2 legs | + = stronger inflow |
