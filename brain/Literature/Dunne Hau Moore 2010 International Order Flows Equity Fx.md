---
title: "International Order Flows: Explaining Equity and Exchange Rate Returns"
authors: "Peter Dunne, Harald Hau, Michael Moore"
year: 2010
venue: "Journal of International Money and Finance (working paper, Nov 2005 draft)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [structural-microstructure-model, reduced-form-OLS, 2SLS-IV, SUR, Chow-test, uncovered-equity-parity]
alpha: [A2, A3, A1, L1, L3]
markets: [USA, FRA, "EMU"]
relevance: 5
pdf: "research/papers/dunne_hau_moore_2010_international_order_flows_equity_fx.pdf"
tags: [gravity/lit]
---

# Dunne-Hau-Moore 2010 — Cross-Border Equity Flow + FX Jointly Explain ~60% of S&P100 Returns
> **One-line:** A two-country microstructure model in which order flow proxies investor belief changes; empirically, **home + foreign equity order flow plus the EUR/USD return jointly explain ~60% of daily S&P100 returns (~40% for CAC40)** — and crucially *overseas* order flow and the exchange rate add explanatory power beyond home flow, identifying the international component of flow.

## Citation
Dunne, P., Hau, H., & Moore, M. (2010). *International Order Flows: Explaining Equity and Exchange Rate Returns.* (Queen's Belfast / INSEAD working paper, Nov 2005).

## The question
Macro models explain ~0% of daily equity and FX returns. Can a *microstructure* variable — order flow — do better, and more importantly, can a **structural multi-market** model link domestic equity returns to *foreign* equity order flow and the exchange rate? I.e., is aggregate home order flow a sufficient statistic for home equity returns, or do cross-border flow and FX carry independent information (because international equity markets are only partially integrated)?

## Method & data
- **Model:** 4 investor groups (international equity, international bond, home, foreign funds) with CARA utility, segmented markets, simultaneous-trade structure (Evans-Lyons). Belief changes trigger market orders → order flow is a *linear* function of belief changes. Yields a **reduced form**: home and foreign equity returns are linear in (RE, OF_home, OF_foreign), with the theoretical restriction that **own-market flow coefficient = 2× overseas-flow coefficient**.
- **Data:** Jan 1999–Dec 2003 (5 yrs), daily. **US (home):** S&P100 stocks, all AMEX/NASDAQ/NYSE trades (~600M), signed by quote-midpoint rule → aggregate buyer- minus seller-initiated, normalized by volume to bounded [-1,1] flow. **France (foreign):** CAC40, Euronext data, Lee-Ready signing (~200M trades). **FX:** EBS brokered interdealer EUR/USD order flow (electronically signed) for 1999 only, used as IV.
- **Estimation:** OLS of the reduced form; 2SLS using FX order flow as instrument for RE (endogeneity); SUR with theoretical restrictions imposed; Chow tests for stability; an uncovered-equity-parity (R^H − R^F − R^E) regression.

## Key findings (with numbers)
- **R² ≈ 60% (S&P100), ≈ 40% (CAC40)** of daily index returns explained jointly by FX return + home & foreign equity order flow — astonishing vs. ~0% for macro models.
- **All four flow coefficients correctly signed.** Own-flow t-stats: 27.58 (US eq.), 16.69 (FR eq.); **overseas-flow** highly significant too (t = 9.12, 8.39) — confirming cross-border flow has *independent* explanatory power.
- Local returns more sensitive to local flow than to overseas flow (consistent with the model's 2:1 prediction in sign, though exact restriction rejected: Wald χ²(3)=397.66).
- **FX coefficients negative in both equations ⇒ λ_f > λ_h:** domestic-vs-international supply elasticity larger for France than US. Explains the **asymmetry**: US equity appreciation comes with USD appreciation (positive corr), but euro-area equity gains come with euro *depreciation* (negative corr).
- **Uncovered-equity-parity:** deviations R^H − R^F − R^E are explained with **R²=40%** by RE and cross-market flow difference — a structural account of the time-varying equity risk premium (analogue to the UIP puzzle).
- **EBS price-impact reinterpreted structurally:** RE = [ρ_b(1+r)σ²_E]·OF_E + ε, i.e. FX return is proportional to FX order flow with impact governed by FX-return volatility × risk aversion. Hausman tests fail to reject exogeneity → OLS ≈ 2SLS; 2SLS confirms results.
- Imposing the theory restrictions (SUR) keeps the CAC40 R² nearly unchanged and only drops US R² to ~47% — model is parsimonious yet retains power.

## Mechanism
Heterogeneous belief changes across segmented investor groups generate market orders; because residual asset-supply elasticities differ across countries, the *same* belief shock produces opposite-signed equity/FX correlations at home vs. abroad. International equity funds rebalancing across borders simultaneously generate **FX order flow** (to finance overseas positions), tying equity flow → FX flow → FX return. Order flow is the observable proxy for the unobservable belief shock.

## -> Gravity application
This is the **single most directly Gravity-aligned paper in the batch**: it formalizes exactly Gravity's thesis — *cross-border portfolio flow drives both equity AND FX returns jointly, and the price consequence is detectable and large.* It justifies the multi-asset, multi-country structure of the engine.
- **A2 cross-sectional market-neutral & A3 spillover (L3):** the result that *overseas* equity order flow has independent power for *home* equity returns is the literature warrant for Gravity's lead-lag/spillover alpha — detected flow into country A's equities should be traded as a price signal for country A *and* its FX, with cross-border flow as a distinct factor.
- **L1 flow-sensor:** normalized (volume-scaled, bounded) order flow is the recommended construction — Gravity should normalize detected flow per-market to make cross-country flows comparable.
- **A1 + FX leg:** the structural link RE ∝ OF_E (FX impact = vol × risk-aversion) gives Gravity a regime-dependent FX sizing rule — impact scales with FX volatility, so conviction should rise in high-vol regimes (L2).
- **Uncovered-equity-parity** as a tradable: the long-home/short-foreign-equity-minus-FX spread, explained by flow differences, is a candidate A2 market-neutral signal — go where cross-market flow imbalance predicts the parity deviation.

## Limitations & caveats
- Only one country pair (US/France, treated as EMU proxy); identification rests on France representing the euro-zone — strong assumption.
- FX order flow (the IV) available **only for 1999** → instrument is thin; endogeneity of RE not fully resolved out-of-sample.
- Exact theoretical restrictions are *rejected* (Wald χ²=397.66); the model is a useful organizing frame, not a literal data-generating process.
- Contemporaneous (same-day) explanatory R² — not a predictive/tradable out-of-sample result; flow and returns are measured over the same day, so a real Gravity strategy needs *detected* (lagged or nowcast) flow, which the paper does not test.
- Developed large-cap markets only; EM flow dynamics (Gravity's universe) may differ.

## Verdict
**Core.** It is the cleanest structural statement that cross-border equity flow + FX jointly and powerfully explain returns, directly underwriting Gravity's "detect cross-border flow, trade equity AND FX consequence" design — and supplies the overseas-flow-has-independent-power result that is the backbone of the A3 spillover alpha.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
