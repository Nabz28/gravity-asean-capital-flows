---
title: "How Important is the Global Financial Cycle? Evidence from Capital Flows"
authors: "Eugenio Cerutti, Stijn Claessens, Andrew K. Rose"
year: 2017
venue: "BIS Working Papers No. 661 (also IMF WP)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [panel-OLS, fixed-effects, dynamic-factor-models, event-study]
alpha: [A1, A3, L1, L2, L5]
markets: [global]
relevance: 5
pdf: "research/papers/ceruttiClaessensRose_2017_globalfinancialcycle.pdf"
tags: [gravity/lit]
---

# Cerutti, Claessens & Rose 2017 — How Important is the Global Financial Cycle?

> **One-line:** The Global Financial Cycle (VIX + common factors) explains **less than a quarter** of the variation in capital flows — typical push-factor R² is **<0.15**, even <0.10 — so most flow variation is idiosyncratic, not a common global shock.

## Citation
Cerutti, E., Claessens, S. & Rose, A. K. (2017). "How Important is the Global Financial Cycle? Evidence from Capital Flows." BIS Working Papers No. 661, August 2017.

## The question
Rey's Jackson Hole thesis claims a powerful Global Financial Cycle (GFCy) — co-moving gross flows, asset prices, leverage and credit, all driven by US monetary policy via the VIX. This paper asks the *quantitative* question the GFCy literature skipped: **what fraction of the variation in capital flows does the GFCy actually explain?** Not "is the VIX coefficient significant" but "how much does it matter."

## Method & data
Unbalanced quarterly panel, **85 countries, Q1 1990–Q4 2015** (core focus on 63 "small" countries, excluding US/UK/euro-area/Japan centre economies). BOP flows disaggregated by **direction** (in/out) × **type** (FDI, portfolio equity, portfolio debt, bank credit), all as % of GDP. Two ways to measure the unobservable GFCy, both deliberately *generous* to it: (1) **direct** — 8 US centre-country variables (VIX, real GDP growth, nominal & real policy rate, TED spread, yield-curve slope, REER change, M2 growth); plus robustness with VDAX/VSTOXX/UK-IVI, euro-area and UK variables; (2) **indirect** — dynamic common factors extracted from the flows themselves via factor models (attributing ALL commonality to the GFCy = upper bound). Estimated by LS with country FE; specifications allow common slopes, then country-specific slopes, then lags. Plus event studies around 8 high-VIX (>30) quarters and individual-country regressions. Focus is on **goodness-of-fit (R²)**, not coefficient sign/size.

## Key findings (with numbers)
- **Time-FE panel (most generous, absorbs all common shocks):** all 16 within/overall R² measures are "low" — common-time phenomena barely move flows when constrained to a common response.
- **Push regressors (8 US vars + flow factors, common slopes):** standard push factors explain only a "small fraction" of variation; adding 1 and 4 lags improves fit only marginally.
- **VIX with country-specific slopes (contemporaneous + 4 lags):** **maximum R² remains < 0.15.**
- **All 8 US vars country-specific slopes + 1 lag:** fit improves "but in no case does R² approach 0.5," and only via profligate parameterization (best case FDI inflows within-R²=0.42 but >300 regressors, ~5.8 obs/coef, overall R²=0.08).
- **Headline:** GFCy explains **less than a quarter (<25%)** of flow variation; median country-level R² well below this.
- **Event study (8 quarters with VIX>30):** capital flows show NO statistically significant systematic movement in the 12 quarters around high-VIX events — robust to VIX>25 (19 events), VIX-rise>5, average-VIX>30, and >3.5% USD REER appreciation.
- **Confirms** the partial truth: portfolio flows (especially debt) co-move *negatively* with VIX more than FDI/credit do — but even there the fit is weak.
- Comparison anchors from lit cited: Forbes-Warnock logit pseudo-R²=0.04 (flight) to 0.15 (stops); Bruno-Shin banking-flow R²≤0.1.

## Mechanism
There is no single dominant mechanism — that is the point. The VIX/US-policy channel is real but small; the bulk of flow variation is country-idiosyncratic (domestic fundamentals, local shocks, composition shifts). Sensitivities vary enormously by flow type, direction, country openness and regime, so the "one global cycle" framing over-aggregates. Credit growth (median R²≈0.3) is somewhat more GFCy-linked than flows.

## -> Gravity application
This is the **discipline / falsification anchor** for the whole Gravity premise, and it is why the project's core rule is *detect flow, never forecast it*. Concretely: (1) **L1 flow-sensor** must NOT try to predict flows from VIX/US-macro push factors at quarterly frequency — Cerutti proves that ceiling is R²<0.15. Instead detect realized/contemporaneous flow from price-side and high-frequency proxies. (2) Validates the move to **higher frequency and price consequence** (L3/L4): the GFCy may matter "for short periods at higher frequencies" — exactly the regime Gravity trades, which BOP-quarterly studies cannot see. (3) **L2 regime-detector** should treat "risk-on/risk-off via VIX" as a *weak* conditioner, not a master switch — country idiosyncrasy dominates, so cross-sectional (A2) and country-specific (A3) signals carry more weight than a single global factor. (4) **L5 validation**: sets the honest benchmark — any push-factor flow model claiming high R² is overfit; demand out-of-sample evidence.

## Limitations & caveats
- Quarterly BOP frequency — explicitly cannot rule out a strong GFCy at higher (weekly/daily) frequency, which is *precisely* Gravity's trading horizon. The "limited importance" verdict is a low-frequency result.
- Focuses on goodness-of-fit, deliberately ignoring coefficient signs — a model can have a real, tradable signal embedded in a low-R² equation (most of finance does).
- Country may be the wrong unit of analysis (authors concede); sectoral or fund-level flows may be more GFCy-driven.
- Static models, no intrinsic dynamics (no VAR), no domestic-response feedback.
- BOP net-ish flows; gross-flow commonality (Rey's actual claim) is partly distinct.

## Verdict
**Core** — the essential skeptical counterweight to the entire push-pull / GFCy literature. It does not kill Gravity; it *shapes* it: low-frequency macro push factors cannot forecast flows, so the engine must detect realized flow at higher frequency and trade its price consequence. Read directly against Ahmed-Zlate and Forbes-Warnock as the "how much does this actually explain" reality check.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Feasibility Verdict]] · [[Alpha Engine]] · [[Research Foundation]]
