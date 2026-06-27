---
title: "Evaluating Foreign Exchange Market Intervention: Self-selection, Counterfactuals and Average Treatment Effects"
authors: "Rasmus Fatum, Michael M. Hutchison"
year: 2006
venue: "Journal of International Money and Finance (working-paper manuscript; related to JIMF 25:199-219)"
type: literature-note
category: "Backtest & Validation Index"
methods: [propensity-score-matching, ATE, logit-reaction-function, nearest-neighbor, radius-matching, instrumental-variables]
alpha: [A1, A4, L2, L5]
markets: [JPN, USA]
relevance: 5
pdf: "research/papers/fatum_2006_boj_intervention_jimf.pdf"
tags: [gravity/lit]
---

# Fatum 2006 — ATE/propensity-score matching for FX intervention: only infrequent (surprise) flow is effective

> **One-line:** Using a propensity-score-matched counterfactual on 159 BoJ intervention days (Jan-1999 to Mar-2004), the average treatment effect of a USD-support intervention is +0.61% same-day (t, 95%) when interventions are rare (3% of days), 0.00% (insignificant) at 32% of days, and −0.13% (wrong sign, 90%) at 73% of days.

## Citation
Fatum, R. & Hutchison, M.M. (2006). "Evaluating Foreign Exchange Market Intervention: Self-selection, Counterfactuals and Average Treatment Effects." Manuscript / *Journal of International Money and Finance*.

## The question
Intervention is self-selected, not random, and the no-intervention counterfactual is never observed — a missing-data problem that biases naive event studies. Can a treatment-effects framework (propensity-score matching) recover an unbiased "average treatment effect" (ATE) of intervention on the JPY/USD exchange rate, and does effectiveness vary across intervention-frequency regimes?

## Method & data
- **Data:** 159 official MOF/BoJ daily JPY/USD interventions, 1 Jan 1999 – 31 Mar 2004, all USD purchases / JPY sales (US did not intervene). NY-close JPY/USD from Global Financial Data. Bloomberg macro-surprise (GDP, CPI, unemployment, trade-balance) news variables.
- **Three regimes** by frequency: Sample 1 = 1999-2002 (30 days, ~3%); Sample 2 = 2003 (82 days, 32%); Sample 3 = Q1-2004 (47 days, 73%). Wald tests confirm reaction-function parameter instability across regimes.
- **Step 1 — propensity score:** logit intervention reaction function (per Ito-Yabu 2007) on lagged JPYUSD return, 21-day & 1-yr moving averages, lagged intervention indicator, and macro-surprise news. McFadden R² 0.27–0.41.
- **Step 2 — matching:** nearest-neighbor (and radius) matching of each intervention day to the no-intervention day with the closest propensity score; ATE = mean difference in next-day JPY/USD change. Robustness: radius matching, dropping post-intervention control days (serial dependence), IV (Wooldridge Procedure 18.1) for simultaneity, news exclusion.

## Key findings (with numbers)
- **Reaction function (Table 3):** lagged intervention IINT(-1) is the dominant predictor of next-day intervention in every regime (coef ~2.6–4.0, 99%) → intervention is strongly **clustered/autocorrelated**. Lagged JPYUSD enters negative (depreciation → less USD-support next day); 1-yr MA significant full-sample.
- **ATE by regime (nearest-neighbor, Table 6):** Full sample +0.0014 (90%). 1999-2002 **+0.0061 (95%)** correct sign — driven by stand-alone (SA) days +0.0080 (95%) and first-days (FD) +0.0072 (99%). 2003 +0.0002 (insignificant). Q1-2004 **−0.0013 (90%) wrong sign**, with cluster-first-day CLFD −0.0031 (95%).
- **Matching matters:** without matching (Table 5) Q1-2004 is +0.0001 (insignificant, correct sign); with matching it flips to significantly negative — selection correction changes the conclusion.
- **IV robustness:** IV-ATE = +0.0013 (90%) ≈ matching ATE +0.0014 → simultaneity is not severely biasing results.

## Mechanism
Effectiveness is conditional on the **surprise element**. When intervention is infrequent and stand-alone, it surprises the market and moves the rate in the intended direction. When it becomes a high-frequency, autocorrelated, fully-anticipated process (73% of days), it is priced in and can even be counterproductive (signalling desperation / providing liquidity to opposing flow). Self-selection means observed intervention days are non-random (cluster on abnormal-FX days), so the counterfactual must be constructed, not assumed.

## -> Gravity application
This is a **methodological core paper for L5 validation and L2 regime detection**, relevance 5. (1) The propensity-score/ATE matching design is exactly how Gravity should *measure the price consequence of a detected flow*: build a counterfactual from look-alike no-flow days (matched on the same observable pre-flow signals), then take the difference — this defends every backtested A1/A4 signal against the selection bias that flows cluster on already-volatile days. (2) The "surprise-only" result hardens a Gravity invariant: a detected flow has tradeable price impact only to the extent it is *unanticipated by the market's own reaction function* — Gravity should model the expected/baseline flow and trade the residual (flow surprise), not the level. (3) The clustering (IINT(-1) dominance) is a direct A1 flow-momentum fact: flows are highly autocorrelated, so first-day/stand-alone flow carries the alpha while continuation days are already discounted — argues for an "innovation" rather than "level" flow signal. (4) IV-vs-matching agreement is a template for cross-validating Gravity signals two independent ways.

## Limitations & caveats
- Matching addresses selection but not within-day endogeneity in the reaction function (omitted-variable bias acknowledged); reaction-function propensity scores are "imprecise."
- Third regime (Q1-2004) poorly suited to matching — too few control (no-intervention) days; authors flag caution on the counterfactual there.
- Binary treatment only (intervention/no), discards magnitude; USD-support only, one currency pair, one central bank.
- Three regimes = effectively three observations for the frequency hypothesis.

## Verdict
**Core.** The cleanest treatment-effects template in the batch for turning "we detected a flow" into "here is its causal, selection-corrected price consequence," plus a robust quantitative statement that only surprise flow trades. Anchors both the validation layer and the flow-innovation design choice.

**Category:** [[Backtest & Validation Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
