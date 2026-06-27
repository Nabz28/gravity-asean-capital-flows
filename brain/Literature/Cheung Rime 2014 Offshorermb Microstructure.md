---
title: "The Offshore Renminbi Exchange Rate: Microstructure and Links to the Onshore Market"
authors: "Yin-Wong Cheung; Dagfinn Rime"
year: 2014
venue: "Journal of International Money and Finance (working-paper version)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [microstructure, order-flow, VECM, cointegration, Granger-causality, rolling-regression, out-of-sample-forecast, Diebold-Mariano]
alpha: [A1, A3, L1, L3, L5]
markets: [HKG, CHN, USA]
relevance: 5
pdf: "research/papers/cheung_rime_2014_offshoreRMB_microstructure.pdf"
tags: [gravity/lit]
---

# Cheung & Rime 2014 — Offshore RMB (CNH) Microstructure & Onshore Links
> **One-line:** CNH order flow has strong, signed price impact on the offshore RMB rate (adj-R² 8%→20%, a 1-SD order-flow shock ≈ half a 1-SD exchange-rate move), and the offshore CNH return + its order flow both predict the official onshore RMB central parity OUT-OF-SAMPLE (beating a random walk, Diebold-Mariano t up to 2.77), while the onshore CNY does not — order flow detects flow and leads the managed rate.

## Citation
Cheung, Y.-W., & Rime, D. (2014). *The Offshore Renminbi Exchange Rate: Microstructure and Links to the Onshore Market.* (City University of Hong Kong / Norges Bank). JEL F31, F33, G14, G15, G21, G28.

## The question
(1) Does the Evans-Lyons order-flow microstructure model explain the new offshore CNH exchange rate? (2) What is the lead-lag/causal structure between offshore CNH, onshore CNY, and the official PBoC central parity ("fixing")? (3) Can offshore market variables predict the official RMB rate better than the onshore rate?

## Method & data
- **Microstructure dataset:** Reuters D2000-2 interdealer platform — signed transactions (+1 at ask, −1 at bid) summed daily and normalized by trade count = **order flow**; limit-order book → **limit-order imbalance** (bid minus offer limit orders / volume). Daily, **27 Sep 2010 – 27 Aug 2013** (~3 yrs).
- **Models:** OLS price-impact regression ΔH = α + βΔX + γΔF + ε; trivariate and bivariate **VECM/cointegration** (Johansen + Phillips-Ouliaris) on (CNH, CNY, fixing); Granger block-exogeneity; **200-day rolling** VECM and forecast regressions; **out-of-sample** one-step forecasts of Δ(central parity) vs random-walk-with-drift, evaluated by RMSE/MAE + Diebold-Mariano.
- Controls: 3-month CNH-USD interest differential (F), JP Morgan EM currency-volatility index (risk-on/off).

## Key findings (with numbers)
- **Order-flow price impact (Table 1):** adding order flow lifts adj-R² from **8% (with EM-vol) to 20%**; order-flow coef **0.095, t=5.55**; limit-order imbalance coef 0.006, t=2.11. A 1-SD order-flow change ≈ **half** a 1-SD CNH move — comparable in magnitude to GBP order-flow effects.
- **EM currency-vol** (risk-off) coef ~2.2, t≈4 — accounts for ~7% of CNH variation; risk drives capital away from CNH.
- **VECM (CNH, CNY):** cointegrating vector ≈ (1, −1.0735), t=−27.78 (near 1:1). **The offshore CNH, not the onshore CNY, bears the equilibrium-correction** (CNH error-correction coef −0.026, t=−3.07; CNY's is insignificant).
- **Central-parity dominates CNY:** including Δ(fixing) raises CNY adj-R² from 6%→28%; Δ(fixing) coef ~0.57, t≈13 — the fixing explains ~½ of daily CNY moves. CNH is better explained by its *deviation* from the fixing (adj-R² up to 39%).
- **Time-varying causality (Granger, 3 subsamples):** early sample (2010–11) causality runs **CNY → CNH** (p=0.026, 0.001); late sample (post-Apr-2012 band widening to ±1%) it flips to **CNH → CNY** (p=0.002). The offshore market's information increasingly leads the onshore.
- **Out-of-sample forecast of the official fixing (Table 7):** CNH order flow ΔX gives the lowest RMSE (0.538) and MAE (0.418), DM t=2.54/2.77 vs random walk; CNH return ΔH also beats RW (MAE DM t=2.56); **onshore CNY ΔY does NOT beat the random walk** (DM t=−0.27 / 0.09). In the joint regression both ΔH (β=0.087, t=2.76) and ΔX (β=0.0002, t=2.23) carry **non-overlapping** information.
- CNH annualized return SD = 44.4 vs CNY 26.3 (offshore more volatile); CNH ~80% of global offshore RMB volume sits in HK.

## Mechanism
Because China's capital controls segregate onshore (CNY, band-anchored to the daily PBoC fixing) from offshore (CNH, freely floated in HK), the **offshore market aggregates the demand pressure of internationally-active participants via order flow**. Order flow is the observable footprint of net cross-border RMB demand; it moves CNH contemporaneously and with a lagged (slow-learning/illiquidity) component, and — because the offshore market has the extra degree of freedom the banded CNY lacks — it *anticipates* the future managed rate, giving the fixing predictive content.

## -> Gravity application
- **This is a flagship L1 + A1 + A3 paper — arguably the cleanest "detect flow, trade the price consequence" template in the whole corpus.** Order flow IS the flow sensor; its signed, contemporaneous-plus-lagged price impact IS the tradable A1 flow-momentum signal. Gravity's L1 for any country with a usable order-flow/dealer feed should replicate this exactly: sign trades, normalize by count, regress returns on flow.
- **A3 lead-lag, time-varying:** the documented CNH→CNY causal flip post-2012 gives Gravity a concrete, regime-dependent spillover edge (offshore leads onshore in the modern regime). The rolling-window methodology is the right way to let Gravity's L3 keep the lead-lag direction *current* rather than static.
- **L5 validation discipline:** the paper is a model for honest evaluation — out-of-sample rolling forecasts, RMSE/MAE, Diebold-Mariano vs a random-walk benchmark. Gravity should adopt this exact benchmark (beat RW-with-drift, DM-test the improvement) before believing any flow signal.
- **Doctrinal fit:** it predicts the *managed* official rate from market flow without forecasting fundamentals — pure "read the flow, infer the price." For the HKG/CHN node, route CNH order flow into the signal engine and trade both CNH and the anticipated fixing/CNY drift.
- Concrete rule: build the CNH order-flow sensor; expect ~half-SD price impact contemporaneously + lagged component; trade CNH directionally and the CNH→CNY spillover in the current regime; validate with rolling OOS DM tests.

## Limitations & caveats
- **R² modest in levels (VECM adj-R² often 0.05–0.11)** — most CNH variation is still unexplained; the order-flow edge is real but not large in absolute fit.
- Single platform (Reuters D2000-2), single currency, **3-year early-CNH sample (2010–13)** — the market was nascent and small (CNH trade frequency ~10× less than GBP, spreads ~4× wider); results may not transfer to the much larger modern CNH market or to other countries lacking such data.
- Order-flow data are **proprietary and hard to obtain** — a practical feasibility constraint for Gravity if it wants this exact sensor for many countries.
- Contemporaneous order-flow/return regression has endogeneity (return can attract flow); authors address it with VECM/lags but the cointegration evidence is itself "mixed" across tests.
- Forecast gains are statistically significant but economically small (RMSE 0.538 vs 0.546 RW); no trading P&L / Sharpe reported.

## Verdict
**Core.** The single most important paper in the HKG batch and a methodological cornerstone for Gravity: it operationalizes "order flow = detectable cross-border demand pressure," shows it has signed price impact and out-of-sample predictive power over a managed official rate, and demonstrates the time-varying offshore→onshore lead-lag. Adopt its sensor (L1/A1), its spillover framing (A3/L3), and especially its OOS Diebold-Mariano validation discipline (L5).

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
