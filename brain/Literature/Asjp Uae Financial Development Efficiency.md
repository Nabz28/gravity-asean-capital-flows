---
title: "Examining Financial Development and its Impact on Economic Growth in the United Arab Emirates: An ARDL Analysis"
authors: "Djamila Bekhti"
year: 2026
venue: "Economic Studies Journal (ASJP / CERIST), Vol. 20 No. 1, pp. 64-81"
type: literature-note
category: "Country Microstructure Index"
methods: [ARDL, bounds-cointegration, Phillips-Perron-unit-root, error-correction-model, time-series]
alpha: [L1-flow-sensor, A4-mechanical]
markets: [ARE]
relevance: 1
pdf: "research/papers/asjp_uae_financial_development_efficiency.pdf"
tags: [gravity/lit]
---

# Bekhti 2026 — UAE Financial Development & Growth (ARDL)
> **One-line:** A long-run ARDL link from stock-market capitalization to GDP per capita in the UAE (long-run KB coefficient +0.827, t=3.26, p=0.006), but the short-run effect is statistically insignificant — a macro growth-causality paper with essentially no tradable flow content.

## Citation
Bekhti, D. (2026). "Examining Financial Development and its Impact on Economic Growth in the United Arab Emirates: An ARDL Analysis." *Economic Studies Journal* (ASJP/CERIST), 20(1), 64-81. ISSN 2602-7925.

## The question
Does stock-market development (proxied by market capitalization of listed domestic companies as a % of GDP) positively and significantly cause economic growth (GDP per capita) in the UAE, in the long run and/or short run, over 1993-2020? It is the classic Goldsmith/King-Levine "finance → growth" causality question applied to one Gulf oil exporter.

## Method & data
- **Sample:** UAE, annual data, 1993-2020 (28 observations; 25 after ARDL lag adjustment, 1996-2020). Source: World Bank + Dubai Financial Market.
- **Variables:** LNGDPP = ln(GDP per capita, proxy for growth, dependent); LNKB = ln(market cap of listed domestic firms, % of GDP, the "stock-market development" regressor); LNINF = ln(inflation, control). All in logs.
- **Method:** Autoregressive Distributed Lag (ARDL) bounds cointegration with an error-correction representation. Phillips-Perron unit-root tests first; lag length chosen by AIC over 100 candidate models; selected model ARDL(2,3,3).
- **Diagnostics:** Jarque-Bera normality (p=0.084, residuals normal), CUSUM and CUSUM-of-squares for parameter stability.

## Key findings (with numbers)
- **Unit roots (Phillips-Perron):** LNINF stationary at level I(0); LNGDPP and LNKB are I(1) (stationary only after first differencing) — the mixed order that justifies ARDL.
- **Short-run ECM (Table 2):** R² = 0.934, Adjusted R² = 0.886, F = 19.69 (p ≈ 1e-6), Durbin-Watson = 1.93.
  - LNGDPT(-1) coefficient +0.870 (t=3.50, p=0.0035); LNGDPT(-2) -0.578 (t=-2.40, p=0.031).
  - LNINF +0.117 (t=2.60, p=0.021) — inflation significant short-run.
  - **LNKB +0.141 (t=0.68, p=0.506)** — market cap positive but INSIGNIFICANT in the short run.
- **Long-run coefficients (Table 3):**
  - **LNKB +0.827 (t=3.26, p=0.0058)** — market-cap development positive and significant long-run.
  - LNINF +0.371 (t=4.54, p=0.0005); constant +5.094 (t=4.66).
- Descriptive context: UAE market cap rose from 26.35% of GDP (2012) to 84.36% (2020, peak); turnover ratio peaked 71.04% (2014), down to 12.72% (2020); inflation peaked 12.25% (2008), deflation -1.93%/-2.08% in 2019/2020.

## Mechanism
Standard finance-growth channel: a deeper/larger equity market improves liquidity, capital allocation, and risk diversification, which over time raises productive investment and GDP per capita. The author argues the short-run insignificance reflects the slow, structural nature of this channel — capital deepening pays off over years, not quarters. The result aligns with King-Levine and Levine-Zervos and contradicts the oil-exporter-MENA "finance doesn't help" finding of Goaied & Sassi (2005).

## -> Gravity application
**Peripheral / context only — no tradable signal here.** This is a macro growth-causality study at annual frequency on a single country; Gravity detects cross-border *flows* and trades their *price consequence*, and this paper contains neither flow data nor returns/price-impact estimates. Concrete (thin) uses:
- **L1 flow-sensor — ARE country dossier prior:** Documents UAE market-cap/GDP and turnover history (2012-2020 cap 26%→84%, turnover 71%→13%) — useful as a denominator/normalizer when sizing a given $-flow into the UAE relative to float, and as a regime note that liquidity has thinned post-2014 (turnover collapse) even as cap rose.
- **A4-mechanical context:** Confirms ADX/DFM listing growth (120→130 listed firms 2014-2020) — relevant when scoping MSCI/FTSE index-rebalancing flow events into UAE names, but the paper itself models nothing mechanical.
- Use as a **dossier citation** for "is the UAE equity market large/liquid enough to matter for flow detection," not as a model input.

## Limitations & caveats
- N=25 annual observations — tiny sample; ARDL(2,3,3) burns many degrees of freedom, so coefficient SEs are wide and the "significance" is fragile.
- Single country, no cross-section, no out-of-sample test, no flow variable at all (uses market cap, a *stock*, not portfolio inflows).
- Annual frequency is useless for a trading engine that operates at daily/weekly horizons.
- Endogeneity barely addressed: ARDL handles dynamics but does not identify a causal direction cleanly; the cited UAE literature is itself split (uni-directional, bidirectional, and negative findings all appear).
- Several typos/inconsistencies in the text (e.g. "1990-2023" vs the stated 1993-2020 sample) reduce confidence in editorial rigor.

## Verdict
**Peripheral.** Real numbers and a clean ARDL, but it answers a development-economics question (does finance cause growth in the UAE) that is orthogonal to Gravity's detect-flow / trade-the-consequence mandate. Keep only as a UAE country-dossier reference for market size/liquidity context; not a model input.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Research Foundation]]
