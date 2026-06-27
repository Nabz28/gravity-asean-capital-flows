---
title: "Dollar Reserves and U.S. Yields: Identifying the Price Impact of Official Flows"
authors: "Rashad Ahmed, Alessandro Rebucci"
year: 2022
venue: "NBER Working Paper No. 30476"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [structural-VAR, heteroskedasticity-identification, OLS, event-study]
alpha: [A1, A4, L1, L3, L5]
markets: [USA, CHN, SAU]
relevance: 5
pdf: "research/papers/ahmed_2022_dollarreservesyields.pdf"
tags: [gravity/lit]
---

# Ahmed & Rebucci 2022 — Dollar Reserves and U.S. Yields

> **One-line:** Once you fix simultaneity (price↔flow) and omitted-variable bias (foreign yields + Fed shocks), a **$100B foreign-official UST sale raises the 5/10/30-yr yield by 112/125/126 bps on impact** — roughly *twice* the literature's 13–68 bps — so a 1% China de-dollarization (-$19.5B) lifts the 10-yr ~24 bps and FO sales drove ~60 bps of the March-2020 yield spike.

## Citation
Ahmed, R. & Rebucci, A. (2022). "Dollar Reserves and U.S. Yields: Identifying the Price Impact of Official Flows." *NBER Working Paper No. 30476*, September 2022. JEL E4, F2, F30, G1.

## The question
What is the *causal* contemporaneous price impact of foreign-official (FO) purchases/sales of U.S. Treasuries on U.S. yields? Prior estimates (13–68 bps per $100B) are biased by (i) simultaneity — yields attract flows just as flows move yields — and (ii) omitted variables, specifically foreign government-bond yields and Federal Reserve policy, never jointly controlled before. The paper re-identifies the impact without assuming FO demand is price-inelastic.

## Method & data
- **Data:** Benchmark-consistent (BC) FO flows of Bertaut–Tryon [2007] / Bertaut–Judson [2014] (combining the SHLA annual survey with TIC SLT monthly), **monthly Jan-1999–Dec-2018, N=240**. Flows scaled by 12-month-lagged U.S. marketable debt. TIC raw flows are only a lower bound (misses third-party intermediated official trades) so BC is preferred.
- **Baseline OLS** à la Warnock & Warnock [2009]: 10-yr yield on 3M yield, GDP/inflation forecasts, VIX, structural budget surplus, plus L lags of FO flows.
- **Identification — SVAR via heteroskedasticity** (Rigobon 2003; Brunnermeier et al. 2021; Lewis 2022). A VAR(4) in [FO flow, 3M, 2Y, 5Y, 10Y, 30Y yields as spreads over the Fed Funds Rate], controlling for foreign short/long yield factors (GDP-weighted across **19 advanced economies**) and Swanson [2021] monetary-policy shocks (rate / forward-guidance / **LSAP**). Identification exploits a **structural break in volatility at Sep-2008 (Lehman)**: FO-flow variance *rose* (SD 0.17%→0.23%, +30%, F-test sig. 1%) while yield-spread variances *fell* by maturity-specific amounts (post-2008 variances 10–29% of pre). Non-proportionality of the variance shift (the key identifying condition) is confirmed by a **Wald test = 55.70, 20 df**, rejecting equal shifts; Bai–Perron unknown-break tests flag Apr-2003 / May-2008 / May-2011.

## Key findings (with numbers)
- **OLS (literature-consistent):** 12-month FO multiplier −0.348 (weakly sig.) → a $100B sale ≈ **+19 bps** on the 10-yr over a year (44 bps if sample ends 2007). Contemporaneous coefficient ≈ −0.156, insignificant.
- **Omitted-variable bias is large and signed as predicted:** adding foreign yields pushes the FO coefficient from −0.348 to **−1.108***; adding Fed shocks to **−0.983*** (LSAP innovation does most of the work). Both directions consistent with omitting a factor positively correlated with both flows and yields.
- **SVAR (causal) impact of a $100B FO sale, on impact:** 5Y **+112 bps**, 10Y **+125 bps**, 30Y **+126 bps** (90% sig.); 2Y +70 bps (only 68% sig.); 3M ~0 (short end is monetary-policy-driven). Shock dies out in 5–6 months; 10Y/30Y still ~50 bps at one year.
- **Robustness:** across five alt-VARs (domestic-only controls; endogenized private flows; endogenized foreign yields; both) the 10Y contemporaneous impact ranges **100–150 bps**, always outside the 13–68 bps literature band; ≥30% larger than prior estimates in every spec.
- **Shock validation:** the identified FO shock explains ~30% of FO-flow FEVD; its cumulant correlates **0.58** with EM FX-reserve growth (0.48 ex-China), both sig. 1%.
- **Economic significance:** March-2020 — assuming $50–67B of FO sales over the 10-day stress window (Mar 9–18, of $150–200B official of ~$300B total foreign), implies a **56–80 bps** push on the 10-yr (vs. the 64 bps nominal / 100 bps real actual move). De-dollarization — a **1% reserve shift by China = -$19.5B** (assuming 60% USD share) → +21.8 bps (5Y) / **+24.4 bps (10Y)**; Saudi Arabia 1% = -$2B → +2.2/2.5 bps. FO impact (per $100B) far exceeds QE's typical 5–15 bps because foreign inflows add purchasing power rather than swapping duration.

## Mechanism
FO Treasury demand is partly precautionary/mercantilist/FX-smoothing and partly cyclical (FX intervention responds to rate differentials). Because *some* market segment (foreign private, domestic levered) is price-elastic, OLS confounds the true negative flow→yield effect with a positive yield→flow response, **understating** the impact even if FO demand itself is inelastic. Foreign yields co-move with global growth, FO demand, and U.S. yields, so omitting them biases the estimate toward zero. The heteroskedasticity break severs the simultaneity: post-2008 a louder flow-variance signal against quieter yields lets the structural flow shock be point-identified.

## -> Gravity application
This is a **core L3/L1 calibration anchor for A4 (mechanical/official flows) and A1 (flow-momentum) in the bond leg**, and the cleanest available *price-impact elasticity* for sovereign flows.
1. **L3 signal sizing (the headline use):** the per-$100B → bps map (5Y 1.12, 10Y 1.25 bps per $1B) is a directly usable **flow-to-price transfer function** for the U.S. Treasury node. When L1 detects a FO outflow of size X, expected yield move = 1.25·X(in $B) bps on the 10Y — trade the realized consequence (sell duration / curve steepener), do not forecast the flow.
2. **A4 mechanical flows:** the China/Saudi de-dollarization arithmetic is a template for any reserve-rebalancing or COFER-composition event — convert a documented reserve shift into a basis-point target.
3. **L1 flow-sensor input quality:** use **benchmark-consistent (BC) flows, not raw TIC** — TIC misses intermediated official trades and is only a lower bound; this is a data-construction rule for Gravity's U.S. flow feed.
4. **L2 regime gating:** the Sep-2008 volatility regime break shows flow→price elasticity is **state-dependent** (impact was *stronger* pre-GFC in OLS); size positions larger when flow volatility is high relative to yield volatility.
5. **L5 validation:** the result that controlling for foreign yields & Fed shocks doubles the coefficient is a warning — any Gravity flow→return regression that omits the global rate factor and central-bank policy will *understate* impact; include both as controls.

## Limitations & caveats
- Monthly frequency — cannot resolve the intra-month March-2020 dynamics without a one-third-of-flows assumption; the March-2020 and de-dollarization numbers are explicit back-of-envelope (assume 60% USD share, all FO = reserves, all USD = USTs).
- BC flow data ends Dec-2018, so the headline sample deliberately excludes COVID; the most policy-relevant episode is out-of-sample and inferred.
- Heteroskedasticity identification leans on a single assumed break (Sep-2008) and on the labeling heuristics (largest own-response, FEVD, B-matrix sign) — not an instrument; "agnostic" on the other five structural shocks.
- Contemporaneous impacts are an order of magnitude above the consensus; wide bootstrap bands at longer horizons; the magnitude is contested precisely because it is so large.

## Verdict
**Core** — this is the single best-identified flow→yield elasticity for the U.S. sovereign node and gives Gravity a concrete, large, and defensible price-impact coefficient (10Y ≈ 1.25 bps per $1B official flow) plus a reusable reserve-rebalancing event template. The honest tension — monthly data, assumed break, contested magnitude — is itself instructive: treat the coefficient as a regime-dependent upper-ish bound and trade detected flow, never forecast it.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
