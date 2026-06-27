---
title: "What Drives Capital Flows to Emerging Markets? A Survey of the Empirical Literature"
authors: "Robin Koepke (Institute of International Finance / University of Würzburg)"
year: 2019
venue: "Journal of Economic Surveys 33(2): 516-540 (MPRA Paper No. 62770, April 2015)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [literature-survey, qualitative-meta-analysis, push-pull-taxonomy, cyclical-vs-structural-framework, component-by-driver-matrix]
alpha: [A1, A2, A5, L1, L2, L5]
markets: [global]
relevance: 5
pdf: "research/papers/koepke_2019_survey.pdf"
tags: [gravity/lit]
---

# Koepke 2019 — Survey of EM Capital-Flow Drivers (the meta-analysis matrix)
> **One-line:** Across 40+ studies: **push factors dominate portfolio flows, pull factors dominate banking flows, FDI is least driven by either** — and within drivers, **global risk aversion (VIX) and mature-economy rates push portfolio flows hard (especially bonds), while domestic output growth is the single most robust pull factor** for every flow type.

## Citation
Koepke, R. (2019). "What Drives Capital Flows to Emerging Markets? A Survey of the Empirical Literature." *Journal of Economic Surveys* 33(2): 516-540. MPRA Paper No. 62770 (April 2015). JEL F21, F32, F34, F41, F42, G1.

## The question
A structured stocktake of the sprawling EM capital-flow literature: *which* drivers reliably move *which* type of flow, *at which frequency*, and *in which regime*? Koepke organizes the chaos along three axes — (1) time/history, (2) the dependent variable (a taxonomy of flow concepts), (3) the independent variables (the push-pull framework, augmented by a cyclical-vs-structural cut) — and runs a qualitative meta-analysis over 40+ studies to grade the strength of each driver-component relationship. For Gravity this is the *map of the whole territory* — it tells us which signals are worth building and which are mirages.

## Method & data
- **Qualitative meta-analysis**, not new estimation. Synthesizes 40+ empirical papers into a single driver × component evidence matrix (Figure 8), grading each cell: strong/some/mixed evidence for positive/negative relationship.
- **Flow taxonomy (the key contribution):** flows must be classified by — *residency* (non-resident inflows vs resident outflows vs net); *component* (FDI / portfolio equity / portfolio debt / banking); *investor type* (institutional vs retail); *frequency* (daily→annual); *official vs private*; *currency* (LC vs hard); *maturity*; *geography*. Drivers differ across every one of these cuts — the central methodological warning.
- **Driver framework:** 3 push factors (global risk aversion, mature-economy interest rates, mature-economy output growth) × 3 pull factors (domestic output growth, asset-return indicators, country-risk indicators), each crossed with cyclical vs structural.
- **Focus:** non-resident, private-sector, cyclical drivers (the most-studied and most volatile slice).

## Key findings (with numbers)
- **The component ranking:** **Push matters MOST for portfolio flows, less for banking, LEAST for FDI. Pull matters for all three but MOST for banking flows.** FDI is driven by long-term real-economy considerations, largely immune to short-term financial swings.
- **Global risk aversion (VIX / BBB spread):** *strong* negative evidence for portfolio equity, portfolio debt, AND banking flows; *mixed/no* relationship for FDI. No conclusive evidence that debt vs equity is more risk-sensitive. This is the single most reliable push driver for tradeable flows.
- **Mature-economy interest rates:** *strong* negative for portfolio equity and debt; *some* negative for banking; *mixed* for FDI. **Bond flows are more rate-sensitive than equity flows** (Taylor-Sarno, Koepke 2014, Dahlhaus-Vasishtha — converges with the two other batch papers).
- **Mature-economy output growth:** only *some* positive evidence for portfolio; *mixed* for banking/FDI. Weakest of the three push factors.
- **Domestic output growth:** **the single most consistently robust driver** — strong positive evidence for ALL four flow components. The one pull factor you can always trust.
- **Asset-return indicators:** *some* positive for portfolio; *strong* positive for banking; *mixed* FDI.
- **Country-risk indicators:** *some* negative for portfolio; *strong* negative for banking; *strong* negative FDI.
- **Frequency dependence (critical for Gravity):** at HIGH frequency (weekly/monthly), external/risk push factors dominate short-run movements and pull/macro factors are nearly silent (Fratzscher 2012, Koepke 2014 find limited macro role weekly/monthly); at LOW frequency (quarterly+), domestic output growth and fundamentals reassert (Baek 2006, De Vita-Kyaw). Ananchotikul-Zhang: push contributions are volatile, pull contributions small-but-persistent.
- **Regime dependence:** Lo Duca (time-varying coefficients) — pull factors matter MORE when risk aversion is elevated, BUT *extreme* risk aversion generates panics where local developments are ignored entirely. Fratzscher: push dominant in crisis, pull dominant in recovery.
- **Reject the "differentials" critique:** EM and AE effects differ in magnitude/significance and sometimes share sign (e.g., faster *AE* growth can *support* some EM flows) — so it is NOT just growth/rate *differentials* that matter. Interest-rate differentials get "little support" as a portfolio-flow driver (endogeneity: EM rates are themselves partly driven by AE rates).
- **Currency/maturity nuances:** local-currency debt flows driven by inflation track record, central-bank credibility, creditor rights, liquidity (Burger-Warnock, Burger et al.); long-maturity bond flows more rate-sensitive than short (Koepke 2014).
- **Data-proxy warning:** EPFR fund flows diverge massively from BoP flows; "justified questions" about whether fund-flow findings generalize.

## Mechanism
The push-pull dichotomy is an organizing heuristic, not a clean causal partition: contagion, return-chasing-vs-rebalancing, and information asymmetries straddle the boundary, and external/domestic variables interact (low US rates *improve* EM creditworthiness → looks like a pull effect but is push-driven, per Fernandez-Arias). Different flow *components* have different "physics" — portfolio flows are fast, financial, risk-driven (push-dominated at high frequency); FDI is slow, real, fundamentals-driven; banking sits between. The frequency of observation determines which physics you see.

## -> Gravity application
This is the **strategic map** for Gravity's whole signal architecture — it dictates *what to detect, where, and at what frequency*. It informs L1 (sensor design), L2 (regime), A1/A2/A5 (signal families), and L5 (validation discipline).
- **Build Gravity primarily on PORTFOLIO flows, not FDI.** The component ranking is decisive: portfolio equity+debt are the push-driven, high-frequency, tradeable flows whose price consequence Gravity can detect and trade. FDI is slow real-economy capital — drop it from the flow-sensor. This scopes L1.
- **Frequency-match the driver to the signal (core design rule).** At Gravity's likely operating frequency (daily/weekly), the survey says *risk aversion and rate-expectations push factors carry the signal; domestic macro is nearly silent*. So A1 flow-momentum and A5 risk-switch should lean on VIX/BBB/rate-expectation regime axes at high frequency, and only bring in pull/fundamental (A2 cross-sectional quality) signals at lower frequencies / longer horizons. Don't expect GDP-growth signals to fire weekly.
- **L2 regime-detector — two confirmed axes + a nonlinearity.** (1) global-risk axis (VIX/BBB) and (2) mature-rate-expectations axis are the two robust push regimes. Plus Lo Duca's nonlinearity: pull matters more at *moderate* risk but is *overwhelmed* at extreme risk (panic) — Gravity's regime detector must have a distinct "panic" state where cross-sectional/quality signals are switched OFF and everything trades the common factor.
- **A2 cross-sectional ranking uses domestic output growth + country risk.** The two most robust pull factors (growth strong+positive, country-risk strong+negative for all components) are the natural cross-sectional scoring variables for a market-neutral long-good/short-bad book — but only deploy them when L2 says risk is moderate, not panic.
- **Bonds-first detection (third convergence).** All three batch papers agree: bond flows are more rate-sensitive than equity. Gravity weights the EM-bond/local-rates price-consequence trade higher when the driver is a rate/rate-expectation shock.
- **Drop differential-based and naive-carry signals for portfolio flows.** The survey's rejection of the differentials framing (and weak carry-differential evidence) tells Gravity not to wire A5 portfolio signals on EM-minus-US rate/growth spreads.
- **L5 validation — flow-proxy and endogeneity discipline.** The EPFR-vs-BoP divergence and the pervasive endogeneity (flows ↔ growth ↔ rates ↔ asset prices all co-determined) are explicit warnings: validate signals on the cleanest available flow measure, and prefer *detected-flow → price-consequence* designs (which sidestep the "what drives the flow" endogeneity entirely) over structural forecasting — exactly Gravity's mandate.

## Limitations & caveats
- **Qualitative, not quantitative meta-analysis:** grades evidence direction/strength but produces no pooled effect sizes — Gravity gets a *map*, not calibrated coefficients (use the companion empirical papers for magnitudes).
- **2015 vintage:** predates much ML/nowcasting and post-2015 episodes (China, COVID, 2022 tightening); structural shifts since are uncovered.
- **EM-centric:** the framework is for flows *into emerging markets*; Gravity's 30-country universe includes AEs where the push-pull mapping may differ.
- **Author's own work featured** (Koepke 2014) — mild self-citation bias, though balanced.
- **Endogeneity acknowledged but unsolved:** the survey repeatedly flags that true causal drivers are "notoriously difficult" to establish — which is precisely why Gravity should detect rather than forecast.

## Verdict
**Core.** This is the indispensable orientation document: it tells Gravity *which flows to instrument* (portfolio, not FDI), *which drivers carry signal at which frequency* (risk/rates push at high frequency; growth/quality pull at low), *which regimes exist* (risk axis, rate axis, plus a panic nonlinearity), and *which popular signals to discard* (differentials, naive carry). It converges with Fratzscher and Koepke-2018 on the bonds>equity rate-sensitivity result and on the frequency/regime dependence of push vs pull. Not docked despite being a survey — for a *build* like Gravity, the meta-map of "what reliably works" is worth a 5.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Research Foundation]] · [[Alpha Engine]] · [[Feasibility Verdict]]
