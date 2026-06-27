---
title: "Exchange rate volatility and the effectiveness of FX interventions: the case of Chile"
authors: "Alejandro Jara, Marco Piña"
year: 2022
venue: "Central Bank of Chile Working Paper N° 962"
type: literature-note
category: "Country Microstructure Index"
methods: [Markov-Switching-EGARCH, GARCH-model-selection, Local-Projection, event-study]
alpha: [L2, L4, A5]
markets: [CHL]
relevance: 4
pdf: "research/papers/jara_2022_fx_intervention_effectiveness.pdf"
tags: [gravity/lit]
---

# Jara & Piña 2022 — Exchange-rate Volatility & FX-Intervention Effectiveness (Chile)
> **One-line:** CLP/USD daily volatility is well described by a 2-state Markov-Switching EGARCH(1,1) with a very persistent low-vol state (π₁₁=0.993) and a less-persistent high-vol state (π₂₂=0.852); FX interventions tend to occur in/after high-vol states, and the 2019 (volatility-targeting) intervention *worked* — reducing exchange-rate volatility for >20 days and cutting the probability of the high-vol state — while the 2008/2011 reserve-accumulation interventions did not durably dampen vol (vol fell briefly then high-vol-state probability rose).

## Citation
Jara, A. & Piña, M. (2022). "Exchange rate volatility and the effectiveness of FX interventions: the case of Chile." Central Bank of Chile Working Paper N° 962.

## The question
Since Chile floated (Sep-1999), have the five FX interventions (2001, 2002, 2008, 2011, 2019) actually dampened excess exchange-rate volatility and reduced the probability of being in a high-volatility regime? Adds the 2019 intervention (volatility-motivated) to the literature and a regime-switching + Local-Projection methodology.

## Method & data
- Daily CLP/USD returns 4-Jan-2000 → 21-Feb-2020. Mean: ARMA(0,1). Variance: compares ARCH/GARCH/EGARCH/TGARCH/GJR-GARCH(1,1) with Student-t errors; EGARCH(1,1) wins on MSE/MAD loss functions.
- Parameter-stability tests (Hansen individual, Nyblom joint) → asymmetry parameter γ unstable ⇒ motivate regime switching. Estimates a 2-state Markov-Switching EGARCH(1,1) (Haas et al. 2004), keeping ν fixed (better regime classification, RCM 10.0 vs 22.2).
- Effectiveness via Local Projections (Jordà 2005), h up to ~30 days, on: ΔlnE, EGARCH vol, Δvol, P(high-vol), Parkinson vol, EWMA vol — controlling for copper, IPSA, EMBI-CL, US-spread, DEPU (Twitter EPU), VIX, USDX + linear/quadratic trend; each intervention "j" estimated separately with others as controls.

## Key findings (with numbers)
- **Two volatility regimes.** MS(2)-EGARCH(1,1): low-vol state transition π₁₁=0.993 (very sticky), high-vol π₂₂=0.852; stable probabilities ~95.5% / 4.5%. Asymmetry (γ) significant only in the low-vol regime — the leverage/asymmetry effect "vanishes" in the high-vol state.
- **Interventions cluster in high-vol periods** correlated with domestic + foreign financial factors (VIX correlates ~0.20 with the FX-intervention dummy; copper, IPSA, EMBI, USDX matter for returns/vol). But not exclusively — 2011 followed *low* vol then jumped.
- **Static average effect ≈ nil.** In the EGARCH mean/variance equations with FX dummies (Table 7), aggregate, directional, and episode dummies are mostly insignificant; only the 2008 intervention shows a significant *mean* (return) effect. ⇒ As a contemporaneous average, interventions look ineffective.
- **Dynamic (Local Projection) effect is where it shows.**
  - *2019 (downward-pressure, vol-targeting):* short-lived drop in daily return; EGARCH & EWMA volatility **fall and stay down >20 days**; P(high-vol) reduced *more persistently*; Parkinson vol falls briefly. → effective, consistent with the stated goal.
  - *2008 & 2011 (reserve accumulation, upward pressure):* combined effect = brief vol drop then **rising** vol and **rising** P(high-vol); 2008 raised the daily return (CLP strong at the time), 2011 negligible on return. → not a durable volatility dampener.
  - *2001 & 2002 (misalignment, external spillovers):* mixed — vol rose after 2001, fell after 2002; assessment least robust (control vars like US-spread, DEPU unavailable pre-2007/2012).
- Robust across three vol proxies (EGARCH, Parkinson high-low, EWMA λ=0.94).

## Mechanism
Volatility is genuinely regime-switching: a sticky calm state punctuated by short, sharp high-vol bursts tied to global risk (VIX) and local shocks (copper, social unrest 2019). FX interventions succeed only when *designed* against volatility (announced, vol-targeting, 2019) — they then coordinate expectations and provide liquidity that pulls the process back toward the calm regime. Reserve-accumulation interventions (2008/2011), not aimed at vol, don't durably change the regime and can coincide with rising high-vol probability. "Effectiveness depends on intervention design."

## -> Gravity application
- **L2 regime-detector — direct methodological template.** The MS(2)-EGARCH(1,1) on FX returns is essentially a ready-made volatility-regime classifier for Gravity's L2. Use it to flag the calm vs turbulent state per currency; the high persistence of calm (0.993) means once detected, the regime is durable — informs holding horizons for FX/carry positions. The high-vol state is where flow-driven price consequences are largest and where carry blows up.
- **L4 portfolio/execution & A5 risk-switch.** FX interventions are an *exogenous policy shock* to the very price Gravity trades. The actionable rule: a *vol-targeting, announced* intervention (2019-type) durably suppresses vol >20 days → Gravity should expect mean-reversion in FX vol and can lean into carry/short-vol post-announcement; a *reserve-accumulation* intervention (2008/2011-type) does NOT suppress vol and may precede rising high-vol probability → do not treat as a vol-dampener. Classify interventions by stated objective before trading the consequence.
- **L1/L3 conditioning.** Because interventions cluster in high-vol regimes correlated with VIX/copper/EMBI, Gravity's flow-driven FX signals should be conditioned on the same global-risk and commodity factors used here (copper for CLP especially) — these are the "push" determinants that co-move with both flow reversals and intervention timing.
- **Validation (L5):** The Local-Projection effectiveness framework (impact + persistence, model-free) is a clean way for Gravity to backtest the *price consequence horizon* of a detected event — adopt it for measuring how long Gravity's own flow signals persist.

## Limitations & caveats
- Only the *latest* (2019) intervention is cleanly identified as vol-reducing; the 2001/2002 assessments are explicitly "less robust" (missing pre-2007/2012 controls). Single country.
- Local Projections give *associations* around intervention windows, not strict causality (interventions are endogenous to vol — they "tend to occur during high-vol periods," so reversion to the calm regime could be partly mechanical mean-reversion, which the authors acknowledge).
- Does not separate spot vs forward intervention design (flagged as future work) — so "design matters" is asserted but not decomposed.
- Sample ends Feb-2020, just before COVID — excludes the largest recent vol regime.

## Verdict
**Supporting.** Best-in-batch for Gravity's L2 regime layer (the MS-EGARCH FX-vol classifier is directly reusable) and for the A5/L4 rule that *intervention design* determines the FX price consequence (vol-targeting → durable suppression; reserve-accretion → not). Pair with Valdés 2007 (the band-defence regime) and the broader FX-intervention literature (Fratzscher et al.).

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
