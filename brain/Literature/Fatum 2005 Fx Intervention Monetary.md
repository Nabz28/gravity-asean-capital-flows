---
title: "Foreign exchange intervention and monetary policy in Japan, 2003-04"
authors: "Rasmus Fatum, Michael M. Hutchison"
year: 2005
venue: "International Economics and Economic Policy 2(3): 241-260"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, matching-methods, OLS, Chow-test, out-of-sample-forecast]
alpha: [A1, A3, L2]
markets: [JPN, USA]
relevance: 4
pdf: "research/papers/fatum_2005_fx_intervention_monetary.pdf"
tags: [gravity/lit]
---

# Fatum 2005 — BoJ's record 2003-04 yen intervention: effectiveness decays with frequency

> **One-line:** Japan sold ¥35tn (~USD 316bn) of yen for dollars across Jan-2003 to Mar-2004 — the largest FX intervention in history — yet the yen still appreciated 14% (119→104), and effectiveness collapsed as frequency rose (3% of business days → effective; 35% → no effect; 85% → wrong-signed/counterproductive).

## Citation
Fatum, R. & Hutchison, M.M. (2005). "Foreign exchange intervention and monetary policy in Japan, 2003-04." *International Economics and Economic Policy*, 2(3), 241-260.

## The question
Two questions about the unprecedented 2003-04 BoJ/MOF dollar-support intervention: (1) Was it effective at slowing yen appreciation versus a no-intervention counterfactual? (2) Did MOF intervention decisions force the BoJ into a more expansionary (unsterilized) monetary stance, i.e. did intervention drive base-money creation?

## Method & data
- **Data:** Official daily MOF intervention in JPY/USD; BoJ current account balances (CAB, daily); monetary base (monthly, 1991:12–2004:09); reserves; financing-bills.
- **Effectiveness:** Survey + re-presentation of event-study (Fatum-Hutchison 2003), GARCH(1,1) (Ito 2003/2004), and propensity-score **matching methods** (Fatum-Hutchison 2004) that build a counterfactual by matching intervention days to no-intervention days with similar intervention probability (logit propensity score), then difference-in-means.
- **Sterilization:** OLS of ΔCAB on contemporaneous + 5 (3) lags of intervention; Wald F-test that coefficient sum = 0. Monthly correlation of intervention vs CAB change. Base-money equation with 12 lags + call rate + intervention; Chow structural-break tests; dynamic out-of-sample forecasts.

## Key findings (with numbers)
- **Scale:** 2003 sold ¥20.2tn (USD 177bn); Q1-2004 another ¥14.8tn (USD 139bn). Reserves jumped ~80%, from USD 451.5bn (end-2002) to USD 806.0bn (Mar-2004) — ~one-third of all world FX reserves. Despite this, yen rose 14%.
- **Effectiveness decays with frequency (matching ATE, Table 4):** 1999-2002 (intervention on 3% of business days) → +0.005110 (t=2.27), significant, correct sign. 2003 (35% of days) → +0.000179 (t=0.24), insignificant. Q1-2004 (85% of days) → −0.001340 (t=−1.57), **wrong sign / counterproductive**. The significant effects come from single-day ("stand-alone") and first-day-of-cluster operations.
- **Sterilization:** Daily ΔCAB regressions — intervention coefficients jointly insignificant (F-test sum=0 not rejected); R²≈0.04 (2003), 0.18-0.20 (Q1-2004). Monthly intervention–CAB correlation only 0.34 (full) / 0.28 (2003). Cumulative ¥35tn intervention vs only ¥16.8tn base-money rise (intervention exceeded base money by 116%).
- **Base money:** Structural break in base-money growth occurs in **2001**, NOT 2003 (Chow F=2.15 rejects at 2001:01; F=0.34 fails to reject at 2003:01). Out-of-sample forecast from 2001-2002 tracks actual base money closely through the heavy-intervention period → intervention did NOT cause faster money creation.

## Mechanism
Intervention is technically auto-sterilized: MOF issues yen-denominated Financing Bills first, then buys USD assets, so no base-money injection. Sterilized intervention can only move FX via signalling/portfolio-balance channels. Crucially, **predictability kills the signal**: when operations become frequent and mechanical (85% of days), the market fully anticipates them, prices them in, and the surprise component (the only thing that moves price) vanishes — leaving intervention ineffective or even perverse.

## -> Gravity application
Directly informs **L2 regime-detector** and **A3 lead-lag**. (1) The frequency→effectiveness decay is a *regime-conditioning rule*: a large official flow only has tradeable price consequence when it is a SURPRISE. Gravity should flag whether detected official/mechanical flow is novel vs anticipated — sustained, predictable flow (announced QE, scheduled reserve ops) carries little incremental price signal. (2) The matching-counterfactual design is the template for L5 validation: never judge a flow's price impact by raw co-movement during turmoil; match to similar non-flow days. (3) The 2001-vs-2003 break finding is a caution: a visible policy/flow shift (2003 intervention) need not be the true regime break (2001 money expansion) — guard against attributing price moves to the wrong, more salient flow. (4) Confirms the core Gravity rule "detect flow, never forecast it" — even a USD 316bn known flow failed to forecast the yen's direction.

## Limitations & caveats
- Three sub-samples essentially = three "observations"; the frequency-effect is suggestive, not a formal test.
- Daily-frequency endogeneity (within-day FX moves trigger intervention) is acknowledged but only partly addressed (deferred to the 2006 companion paper's IV).
- Effectiveness measured as same-day/short-horizon JPY/USD change; says little about multi-week persistence.
- JPY/USD, one central bank, USD-support only — external validity to two-sided or EM interventions is unclear.

## Verdict
**Supporting.** Not a flow-detection method per se, but a sharp, quantified lesson on when official/mechanical flows (A4-adjacent) actually move price: only when unanticipated. Strong input to the regime layer and to validation discipline. JPN country-microstructure anchor.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
