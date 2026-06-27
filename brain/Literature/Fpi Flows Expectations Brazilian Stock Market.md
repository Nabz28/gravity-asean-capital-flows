---
title: "Foreign portfolio investment flows, expectations, and Brazilian stock market returns"
authors: "Roberto Meurer"
year: 2022
venue: "Brazilian Review of Finance (Revista Brasileira de Finanças), Vol. 20, No. 3"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [VAR, VEC, Johansen-cointegration, Granger-causality, generalized-IRF]
alpha: [A1, A3, L1, L3]
markets: [BRA, USA]
relevance: 4
pdf: "research/papers/fpi_flows_expectations_brazilian_stock_market.pdf"
tags: [gravity/lit]
---

# Meurer 2022 — FPI Flows, Expectations & Ibovespa Returns
> **One-line:** Foreign equity inflows and Ibovespa returns are strongly *contemporaneously* correlated (+0.40) but flows have only a **temporary** price impact (IRF fades within months) and fail Granger tests — while exchange-rate, country-risk (EMBI), interest-rate and US-stock shocks have *permanent* effects on the index level.

## Citation
Meurer, R. (2022). *Foreign portfolio investment flows, expectations, and Brazilian stock market returns.* Brazilian Review of Finance, 20(3), 50–78.

## The question
Do foreign portfolio investment (FPI) flows drive Brazilian stock returns once you explicitly control for *expectations* of local macro fundamentals (output, inflation, policy rate) and commodity prices? Which shocks have permanent vs temporary effects on the index?

## Method & data
- **Data:** monthly, Jan 2003 – Dec 2018 (192 obs, window set by BCB activity index LIBCBR). Gross FPI by foreigners into securities traded *in Brazil*, split EQFLOW (equity) and FIXFLOW (fixed income), purchases−sales, USD CPI-deflated, BCB-SGS.
- **Key novelty:** survey **expectations** (EXPGDP, EXPIPCA, EXPSELIC, 12m-ahead, from BCB Focus) + non-energy commodity index (LCOMM) as regressors, alongside REER, EMBI+ (LEMBI), SELIC, S&P500, T3M, VIX, traded volume (LLIQ).
- **Methods:** ADF/KPSS stationarity → VAR/VEC; Johansen trace test (5 cointegrating relations); Granger causality; generalized (order-invariant, Pesaran-Shin 1998) impulse-response functions, 12m horizon. Foreign investors = ~20%→~50% of trading volume 2003–2018; avg flow ~USD 9.4bn.

## Key findings (with numbers)
- **Contemporaneous correlations (Table 3):** EQFLOW vs DLIBOV **+0.401**; FIXFLOW vs DLIBOV +0.095 (insignificant). DLIBOV vs EMBI change **−0.600**, vs REER **−0.435**, vs S&P500 **+0.573**, vs SELIC change −0.287, vs VIX −0.164, vs commodity +0.356.
- **Granger (Table 4):** CANNOT reject "EQFLOW does not Granger-cause DLIBOV" (p=0.71) nor FIXFLOW (p=0.79) — flows do **not** lead returns at monthly frequency (fast adjustment). DLIBOV *does* lead EMBI, REER, commodities, output (LIBCBR), inflation, GDP/inflation expectations, VIX — returns predict macro, not vice-versa (except interest rates: DSELIC and DEXPSELIC lead returns).
- **Cointegration (Coint(1)):** LIBOV = −0.275·SELIC + 0.044·EXPGDP + 0.337·EXPSELIC* − 0.084·LEMBI + 0.630·LSP500* + 0.029·T3M — significant long-run positive link to the **S&P500** and EXPSELIC; FX (REER) error-correction speed ≈ one-third per month.
- **IRF (permanent vs temporary):** **Temporary +** impact: EQFLOW, FIXFLOW, S&P500 returns, traded volume, US T3M (index level returns to baseline). **Permanent −** impact: REER depreciation, SELIC hikes, EMBI (country-risk) increases, interest-rate-expectation shocks. Own-return shock = permanent +.

## Mechanism
At monthly frequency the flow→return relation is *simultaneous*, not lead-lag — flows and prices clear within the month (info-flow channel, Tille-van Wincoop / Sanvicente). The lasting drivers of the *level* are macro/risk: currency depreciation and rising EMBI mark deteriorating risk perception that permanently re-rates the market; flows themselves are a transient liquidity/marginal-buyer effect. Brazil is globally integrated — S&P500 carries a permanent co-movement.

## -> Gravity application
Direct, sobering input for **A1 flow-momentum** and **L3 signal-engine** design. (1) **Frequency matters:** the monthly-flow→return edge is *contemporaneous, not predictive* and dies in Granger tests — so Gravity's flow-momentum signal must operate at *higher frequency* (daily/intraday) to capture lead-lag, exactly as the author recommends ("use transaction-level data to detect trend-chasing"). At monthly resolution, flow is a coincident detector, not a forecaster — consistent with Gravity's "detect flow, don't forecast it" rule. (2) **A3 lead-lag/spillover:** the permanent S&P500 cointegration and US-T3M linkage give a concrete cross-border spillover channel to exploit. (3) **Trade the durable driver:** since FX/EMBI shocks have *permanent* level effects while flow shocks are *temporary*, the price-consequence trade should fade flow-only spikes but ride FX/country-risk regime shifts (an L2 regime distinction). (4) FIXFLOW's null result says equity flows, not bond flows, carry the BR equity signal.

## Limitations & caveats
- Monthly frequency is the binding constraint — author explicitly flags it kills the lead-lag detection; daily/tick data needed.
- Granger "causality" = temporal precedence only; gross flows (issued-in-Brazil) exclude offshore/ADR secondary trading.
- VEC with 5 cointegrating vectors + many variables / 192 obs → parameter-heavy; some coefficients marginal.
- Single country; period excludes COVID and the 2020s flow regime.
- Cannot separate trend-chasing from price-pressure with this data.

## Verdict
**Core (cautionary).** One of the cleanest statements that *monthly* foreign-flow signals are coincident-not-predictive for EM equity returns, with the exact remedy (go higher-frequency) Gravity needs — and it pins down the durable, tradable drivers (FX, EMBI, S&P500 spillover) vs the transient ones (flows). Shapes both the sampling-frequency decision for L1/L3 and the regime split in L2.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
