---
title: "The Relationship between Portfolio Flows and Asset Prices in South Africa"
authors: "Mulalo Mamburu, Mpumi Ngwenya"
year: 2025
venue: "SARB Topical Briefing TB/02/2025 (Financial Stability Department)"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [rolling-correlation, orthogonalisation-regression, data-source-comparison, descriptive-co-movement]
alpha: [A1, A3, A4, L1, L2]
markets: [ZAF, global]
relevance: 5
pdf: "research/papers/mamburu_2025_portfolioflows_assetprices.pdf"
tags: [gravity/lit]
---

# Mamburu 2025 — Portfolio Flows vs Asset Prices in South Africa
> **One-line:** SA non-resident bond flows co-move with GLOBAL prices (EMBI, UST, GBI-EM) far more than domestic prices, while equity flows track domestic equities RELATIVE to DM — and the JSE non-resident transactions series (median corr 0.887 with BoP for equities) is the right daily flow proxy, not EPFR.

## Citation
Mamburu, M. & Ngwenya, M. (2025). *The Relationship between Portfolio Flows and Asset Prices in South Africa*. South African Reserve Bank Topical Briefing TB/02/2025, Financial Stability Department.

## The question
Two-part: (1) Which available dataset best proxies South African non-resident portfolio flows at high frequency? (2) Do non-resident debt and equity flows co-move more strongly with GLOBAL asset prices (push) or DOMESTIC asset prices (pull), and what does that imply for SA's vulnerability to external shocks?

## Method & data
- **Data sources compared:** (a) Balance-of-Payments net foreign liabilities (SARB, quarterly, lagged — the academic benchmark); (b) EPFR fund flows (monthly/daily, >95% of fund AUM, but EXCLUDES pension/hedge funds); (c) JSE non-resident secondary-market transactions (daily, all foreign-counterparty trades).
- **Validation method:** 8-quarter rolling pairwise correlations between the three datasets, 2007Q1–2024Q1, separately for equities and bonds.
- **Equity-decomposition method:** regress JSE All Share Index (ALSI) on a market-cap-weighted "foreign shares index" (AB InBev, BAT, Richemont, etc.); the residual = orthogonalised "domestic ALSI" (the part of the index unrelated to foreign-domiciled listings).
- **Co-movement analysis:** 1-year rolling-average non-resident flows (proxied by JSE net purchases) plotted against UST 10Y, GBI-EM EM local yields, Global EMBI spread, SA GBI-EM local yields, ZAR/USD, and MSCI SA/DM ratio.

## Key findings (with numbers)
- **Proxy choice (equities):** JSE-transactions vs BoP median correlation = **0.887**, vs EPFR-BoP = only **0.152**. JSE transactions are the clear daily proxy for equity flows.
- **Proxy choice (bonds):** JSE-BoP median = **0.62**, EPFR-BoP = **0.677**, BUT EPFR-BoP **collapsed from 2022Q1** (turning negative), while JSE-BoP stayed stable → use JSE for bonds too; EPFR only for cross-country comparison.
- **Bond flows are global-driven (push dominance):** 1-yr-avg bond flows track the aggregate EMBI spread (flows fall as spreads rise); SA bond flows co-move with global prices MORE than domestic prices throughout the sample.
- **Index inclusion buffered domestic deterioration:** despite SA sovereign yields rising steadily since 2012 and ZAR depreciating from ~8 to ~19/USD, bond flows only had a "slight negative bias." ~**USD230bn AUM** tracks the GBI-EM Global Diversified index (JP Morgan 2024); these flows respond to aggregate EM allocation, not SA-specific news.
- **Mechanical/index events:** China's 2019 GBI-EM inclusion (max 10% weight, phased from Feb 2020) cut SA's index weight by **0.98 pp**; SA was also excluded from WGBI April 2020. Non-resident SAGB holdings fell from **37.3% (Jan 2020) to 28.2% (Dec 2021)**.
- **Equity flows are RELATIVE-performance-driven:** ALSI rose absolutely but the "foreign shares index" outperformed while "domestic ALSI" lagged. Equity inflows averaged R0–R2bn/month until late-2015, then turned persistently negative. Equity flows tracked the **MSCI SA/DM ratio** (which fell from ~0.8 to ~0.45) and co-moved with the ZAR even more strongly than bond flows did.
- **Concentration risk:** Naspers ≈ **20% of JSE market cap**, holds ~**29% of Tencent** → any China/Tencent shock transmits to the benchmark index and hence to equity flows.

## Mechanism
Two distinct channels by asset class. **Debt:** benchmark-driven (index) investing synchronises SA bond flows with aggregate EM allocation (Raddatz et al. 2017; Arslanalp et al. 2020) — push factors / global risk appetite (EMBI, UST, USD) dominate, making flows insensitive to domestic fiscal rot but MORE exposed to external shocks. **Equity:** foreign demand keys off the relative attractiveness of SA equities vs DM (a cross-sectional allocation decision), so steady ZAR depreciation and relative underperformance drive persistent equity outflows even as absolute prices rise. Resident institutional investors (pensions) absorb foreign retrenchment, cushioning shocks.

## -> Gravity application
- **L1 flow-sensor (ZAF):** This note hands Gravity its measurement playbook for South Africa — use **JSE daily non-resident transactions** as the bond AND equity flow sensor (validated corr 0.887 equities; stable 0.62 bonds), with EPFR reserved only for cross-country normalisation. Critically flags that JSE transactions are NOT cross-border flows (non-residents can fund from local cash/repo), so treat as a price-consequence detector, not a balance-of-payments truth.
- **A4 mechanical/index flows:** Direct evidence for the index-rebalancing alpha — China GBI-EM inclusion (-0.98pp SA weight) and India 2024 inclusion are datable, sign-known mechanical flow events. Gravity's A4 layer should pre-position around GBI-EM/WGBI rebalances for ZAF.
- **A3 lead-lag/spillover & L2 regime-detector:** Because SA bond flows are push-driven, Gravity should gate ZAF bond signals on a GLOBAL regime block (EMBI spread, UST 10Y, USD, GBI-EM yield) rather than domestic macro — confirming detect-flow-via-global-state logic.
- **A2 cross-sectional market-neutral:** The MSCI SA/DM ratio is an explicit relative-value signal for equity flow; the orthogonalised "domestic ALSI" trick lets Gravity strip foreign-domiciled noise (Naspers/Tencent, AB InBev) to isolate genuinely domestic equity exposure for the long/short book.

## Limitations & caveats
- Descriptive co-movement only — NO formal econometrics, NO causal identification, NO regression coefficients/t-stats/R2 on flow→price. Authors explicitly call for a formal model.
- Flows and sovereign yields are jointly determined (Pandolfi & Williams 2019); confounding index events (Covid + WGBI exclusion + China inclusion coincided in 2020) make isolation hard.
- JSE transactions ≠ true flows (repo funding, off-exchange trades break the link); relationship may be asymmetric (selloffs vs risk-on) but this is untested here.

## Verdict
**Core.** The single most directly operational note for the ZAF country dossier: it tells Gravity exactly which data series to use as the flow sensor, the validated correlations, and the key empirical regularity (bonds = global/push, equities = relative-to-DM + ZAR). Maps cleanly onto A2, A3, A4 and L1/L2.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
