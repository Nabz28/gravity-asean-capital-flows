---
title: "Exchange Rate Forecasting, Order Flow and Macroeconomic Information"
authors: "Dagfinn Rime, Lucio Sarno, Elvira Sojli"
year: 2010
venue: "Journal of International Economics, 80(1): 72-88 (working-paper version Oct 2006, Norges Bank / Warwick / CEPR)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [out-of-sample-forecasting, mean-variance-portfolio, Sharpe-ratio-evaluation, recursive-regression, microstructure]
alpha: [A1, A3, A5, L1, L3]
markets: [global, USA, EUR, GBR, JPN]
relevance: 4
pdf: "research/papers/rime_sarno_sojli_2010_exchange_rate_forecasting_order_flow.pdf"
tags: [gravity/lit]
---

# Rime Sarno Sojli 2010 — Exchange Rate Forecasting, Order Flow & Macro Information

> **One-line:** Order flow overturns the Meese-Rogoff "no model beats a random walk" curse in an *economic-value* sense: a mean-variance investor trading daily on interdealer order-flow forecasts earns an **out-of-sample Sharpe ratio averaging 1.52** (range 0.48-2.74) vs **~0.4-0.5 for S&P buy-and-hold** — and order flow raises the contemporaneous FX R² from **1-5% (rates only) to 40-60%**, because order flow is the *vehicle* that maps dispersed macro-fundamentals information into prices.

## Citation
Rime, D., Sarno, L. & Sojli, E. (2010). "Exchange Rate Forecasting, Order Flow and Macroeconomic Information." *Journal of International Economics* 80(1): 72-88. JEL F31, F41, G10.

## The question
Two linked questions: (1) Can simple microstructure models based on **order flow** beat a naive random walk **out-of-sample** in an *economically meaningful* (not just statistical-RMSE) sense — i.e., would a real investor make money? (2) **Where does the information in order flow come from** — is order flow just noise, or does it aggregate macroeconomic-fundamentals information and expectational errors about those fundamentals? This bridges the micro (order-flow) and macro (fundamentals) approaches to exchange-rate determination.

## Method & data
- **Data:** tick-by-tick **interdealer** order flow + best bid/ask quotes for three major pairs **USD/EUR, USD/GBP, JPY/USD**, from the **Reuters D2000-2** electronic trading system "on special order," **13 Feb 2004 - 14 Feb 2005** (~1 year). BIS estimates these pairs are ~60% of FX spot transactions (53% interdealer) → substantial market coverage. Aggregated daily over the liquid window **07:00-17:00 GMT**; weekends/holidays/feed-failure days dropped.
- **Order flow** xₜ = buyer-initiated minus seller-initiated transactions in the base currency. Interest rates = overnight LIBOR (EUR, GBP, USD), spot/next for JPY. **Macro expectations** from the InformaGM Money Market Survey (weekly surveys of expected/announced/revised indicators).
- **Forecasting / economic-value setup:** the Evans-Lyons price-determination equation sₜ = β₁rₜ + β₂xₜ + vₜ. First **third** of sample = in-sample model selection; **remaining two-thirds (15 Jun 2004 - 14 Feb 2005)** = strict **out-of-sample**. A **mean-variance investor** forms a dynamically rebalanced, Sharpe-maximizing portfolio across the currencies (no short-selling; falls back to overnight deposit when no forecast beats benchmark). Parameters **re-estimated recursively daily**, separately for each closing hour 7-17 (to capture intraday liquidity variation). Models compared: **M1** (order-flow model: own + other currencies' flow) vs M2/M3/M4 (alternatives incl. random walk / macro variables).
- **Macro link (question 2):** regress order flow on a broad set of macro indicators *and* on expectational errors (announced minus surveyed-expected).

## Key findings (with numbers)
- **Contemporaneous explanatory power is huge.** Regressing daily FX change on interest-rate differentials alone gives **R² ≈ 1-5%**; adding order flow lifts it to **R² ≈ 40-60%** (consistent with Evans-Lyons 2002: order flow explained 63% of DEM/USD, 40% of JPY/USD).
- **Out-of-sample economic value (headline).** The order-flow model **M1** delivers OOS annualized **Sharpe ratios from 0.48 to 2.74** across closing hours, **average 1.52** with std **0.56** — consistently positive throughout the day.
- **Benchmarks crushed.** Average Sharpe 1.52 vs **S&P 500 buy-and-hold ~0.4-0.5**; vs onshore hedge funds ~0.36 and offshore hedge funds ~0.94-1.19. Even the worst hour (13:00, lowest liquidity) beats those benchmarks.
- **Order flow, not other variables, is the source.** Adding extra explanatory variables (M2-M4) usually *worsens* OOS performance; M2-M4 beat M1 in only 4 of 11 cases, and **M1's average Sharpe is at least 4× higher** than the others with the lowest std → predictive power comes specifically from **own + cross-currency order flow**.
- **In-sample Sharpe ~4** (very high, but flagged as in-sample/upper-bound). Wealth evolution shows returns come from active trading; worst-case drawdown only ~2%.
- **Order flow is tied to fundamentals.** Order flow is significantly related to a broad set of macro indicators **and to expectational errors** about them → supports the interpretation that **order flow is the transmission vehicle** carrying fundamentals information into prices (Evans-Lyons 2002/2005), reconciling micro and macro views.

## Mechanism
Macro fundamentals *do* drive exchange rates, but conventional macro proxies measure expectations so imprecisely that fundamentals-only models fail (Engel-West: with near-random-walk fundamentals and a discount factor near 1, FX is unforecastable even if the model is true). Order flow is a **better proxy for the market's evolving expectations** about fundamentals: it represents agents "backing their beliefs with real money," aggregating dispersed private interpretations of public news. So information impounds into price *both* directly *and* via order flow — and because flow leads the full impounding, lagged flow has out-of-sample forecasting value.

## -> Gravity application
This is the **proof-of-concept that order-flow-based FX trading produces real, out-of-sample, risk-adjusted profit** — the economic-value bar Gravity must clear, demonstrated on majors with Sharpe >1.
1. **L5 validation methodology (key contribution for Gravity).** The paper's evaluation design is a direct template for Gravity's L5: **strict recursive out-of-sample, judged by realized Sharpe / economic value, not RMSE**, with a no-short / cash-fallback portfolio and benchmark comparison. Gravity should adopt this "would a real investor have made money?" standard rather than statistical fit.
2. **A1 + A3 — flow forecasts price.** Lagged own- and cross-currency order flow forecasts FX returns OOS → validates A1 (flow-momentum) and especially A3 (the *cross-currency* term: one currency's flow predicts another → spillover/lead-lag alpha). The "other currencies' order flow" matters, mirroring Evans-Lyons portfolio-balance effects.
3. **L1/L3 — order flow as the master signal, beware overfitting extras.** The finding that *adding* variables hurts OOS Sharpe is a discipline warning: Gravity's signal engine should keep flow central and resist piling on macro regressors that look good in-sample but degrade live performance.
4. **A5 + intraday liquidity regime.** Sharpe varies by hour with liquidity (lowest at 13:00 GMT thin window) → flow's price impact is regime/liquidity-dependent (ties to Kyle's λ rising in thin markets); L2 should down-weight signals in low-liquidity windows.
5. **Bridges to the macro X-block.** The order-flow ↔ fundamentals-expectational-errors link supports Gravity's design of pairing flow detection (Y: FX/yields) with macro surprise data (X: CEIC/expectational errors) — flow is how the macro surprise reaches price.

## Limitations & caveats
- **Only 1 year of data (2004-05) and 3 major pairs** — short sample, no EM, no crisis period; the impressive Sharpe is over a benign year. External validity to Gravity's EM/cross-border universe is unproven here.
- **Interdealer** order flow from Reuters "on special order" — proprietary/hard to obtain; later work (Menkhoff et al. 2016) argues the information actually lives in *customer*, not interdealer, flow. Gravity's accessible proxies differ from this dataset.
- In-sample Sharpe ~4 is not achievable live; even OOS, daily re-estimation per closing-hour is a flexible, lightly-multiple-tested setup — some optimism likely.
- No volume data (flow = number of buyer- minus seller-initiated trades); transaction costs/slippage on dynamic daily rebalancing are not the central focus (worst-case drawdown reported but cost drag understated).
- Establishes flow→price *forecasting*, not how to *detect* cross-border flow in real time, which is Gravity's harder upstream problem.

## Verdict
**Supporting (validation + FX evidence).** Strong, citable evidence that order flow beats the random walk in *economic-value* terms (OOS Sharpe ~1.5 on majors) and that order flow carries fundamentals/expectational-error information — directly underpins Gravity's A1/A3 FX signals and, most usefully, supplies the **out-of-sample, Sharpe-based, economic-value evaluation standard** for L5. One notch below Menkhoff et al. 2016 only because it uses interdealer (not customer) flow, a short single-year sample, and no EM.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
