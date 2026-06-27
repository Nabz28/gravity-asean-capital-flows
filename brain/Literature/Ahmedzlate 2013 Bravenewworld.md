---
title: "Capital Flows to Emerging Market Economies: A Brave New World?"
authors: "Shaghil Ahmed, Andrei Zlate"
year: 2013
venue: "Federal Reserve Board, International Finance Discussion Papers No. 1081"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [panel-OLS, fixed-effects, structural-break-tests, instrumental-variables]
alpha: [A1, A5, L1, L2]
markets: [IND, IDN, KOR, MYS, PHL, TWN, THA, ARG, BRA, CHL, COL, MEX]
relevance: 4
pdf: "research/papers/ahmedZlate_2013_bravenewworld.pdf"
tags: [gravity/lit]
---

# Ahmed & Zlate 2013 — Brave New World (EME Capital Flow Determinants)

> **One-line:** In the post-crisis regime, a 1pp rise in the EME–US policy-rate differential pulls in ~0.7% of GDP in net inflows (vs. ~0 pre-crisis) and the VIX sensitivity of portfolio flows jumps ~70% — the *sensitivities*, not the flows' inherent instability, changed.

## Citation
Ahmed, S. & Zlate, A. (2013). "Capital Flows to Emerging Market Economies: A Brave New World?" Board of Governors of the Federal Reserve System, International Finance Discussion Paper No. 1081, June 2013.

## The question
What drives net private capital inflows to EMEs, and did the drivers structurally change from pre- to post-GFC? Five sub-questions: (1) main drivers? (2) sea-change in behavior? (3) do post-2009 capital controls work? (4) does limited FX flexibility amplify inflows? (5) did US unconventional policy (LSAPs) spur EME inflows?

## Method & data
Balanced quarterly **panel of 12 EMEs** (7 Asia: IND, IDN, KOR, MYS, PHL, TWN, THA; 5 LatAm: ARG, BRA, CHL, COL, MEX), **2002:Q1–2012:Q2**. Excludes China (no quarterly BOP pre-2010), Hong Kong, Singapore (financial hubs). Dependent var: net private inflows (total *and* portfolio) as % of GDP. Core regressors form **return differentials**: (a) EME–AE 4-quarter real GDP growth differential, (b) EME policy rate − US Fed Funds, (c) 8-quarter cumulative FX intervention/GDP, (d) US LSAP measures; plus VIX as global risk aversion and a constructed capital-controls count. Estimated by OLS and fixed-effects; structural breaks via post-crisis dummy interactions; LSAP yield effect isolated via IV (regress 10y yield on 1-quarter-ahead Fed asset purchases). Pre-crisis 2002:Q1–2008:Q2, post-crisis 2009:Q3–2012:Q2.

## Key findings (with numbers)
- **Growth differential:** +1pp → +0.3 to +0.5% of GDP in total net inflows, roughly equal pre/post-crisis.
- **Policy-rate differential:** +1pp → +0.2% (pre-crisis) to +0.7% (post-crisis) of GDP in total inflows. For portfolio inflows: +0.16% (pre) vs. +0.34% (post) per 1pp (OLS). FE model: pre-crisis effect ≈ negligible, post-crisis ≈ +0.7% GDP (total), +0.6% GDP (portfolio).
- **VIX / risk aversion:** insignificant for *total* inflows but strongly significant & negative for *portfolio* inflows; post-crisis VIX sensitivity rises ~70% (economically large, not always statistically significant).
- **Structural break:** post-crisis model *fits better* (higher R²), so the acceleration of portfolio flows is a sensitivity change, not noise. Pre-crisis model vastly underpredicts post-crisis portfolio inflows.
- **Capital controls:** the post-2009 count of measures-in-place has a significant negative coefficient on both total and portfolio inflows (robust to a separate time trend); new measures bite with a lag (portfolio adjustment is slow).
- **FX intervention (pre-crisis only):** $1bn of lagged FX purchases → ~$0.2bn portfolio + ~$0.45bn total net inflows down the line. No identifiable effect post-crisis. FX purchases to stem appreciation tend to be *followed by* capital controls.
- **US LSAPs:** NO statistically significant effect on *total* net inflows. Effect is on **composition** — significant positive for portfolio inflows. A 10bp LSAP-attributable fall in 10y Treasury yield → ~+0.2% of recipient GDP in portfolio inflows. US policy is "only one among several" factors.

## Mechanism
Flows respond to expected return differentials. Higher EME growth and rate differentials raise expected returns; VIX proxies risk appetite that gates the *portfolio* component specifically. FX intervention to resist appreciation generates expectations of *future* appreciation → raises expected return → pulls flow later (a self-reinforcing inflow/appreciation loop). LSAPs work through lowering US long yields, which reallocates global portfolios toward EME assets.

## -> Gravity application
Directly informs **L1 flow-sensor** and **L2 regime-detector**. Concretely: (1) Use the EME–US **rate differential**, **growth differential**, and **VIX** as the contemporaneous push-pull state vector that conditions the L1 nowcast of where flow is going. (2) The paper's headline lesson is regime-dependence — the *same X moves flow differently in different regimes* — so L2 must carry at least a pre-crisis / post-crisis (risk-on / risk-off) switch and re-estimate sensitivities per regime, never assume a static beta. (3) For **A5 carry+risk-switch**: the rate-differential coefficient roughly doubling post-crisis, gated by VIX, is the empirical backbone of a carry signal that we *throttle by* the regime detector. (4) The FX-intervention→future-inflow result supports treating reserve accumulation as a *leading* flow signal (8-quarter window) for the flow-sensor — a detect-not-forecast input.

## Limitations & caveats
- R² is only "moderate" — much flow variation unexplained; commodity prices deliberately omitted (mixed exporter/importer sample).
- Net (not gross) flows; conflates foreign-buying with domestic-retrenchment (the authors argue gross/net are similar for this sample, but Forbes-Warnock dispute this).
- Capital-control variable is a count/indicator, ignores intensity; controls are endogenous (imposed during heavy inflows), only partially handled with lags.
- Post-crisis FX-intervention null is partly a data/collinearity artifact (crisis-period intervention contaminates the 2-year lag window).
- Quarterly, low-frequency, 12-country panel — not tradable as-is; gives *direction and conditioning*, not a daily price signal.

## Verdict
**Core** — for the push-pull conditioning layer. This is a clean, well-identified statement of *which macro differentials move EME flows and how those betas shift across regimes*. It anchors the Gravity premise that flow sensitivity is regime-dependent and that intervention/rate differentials are leading inputs. Not a price-signal paper, so it feeds L1/L2 design rather than L3 alpha directly.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
