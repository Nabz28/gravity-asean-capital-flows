---
title: "Fed Policy Expectations and Portfolio Flows to Emerging Markets"
authors: "Robin Koepke (Institute of International Finance / University of Würzburg)"
year: 2015
venue: "MPRA Paper No. 63519 (posted Apr 2015); later International Review of Economics & Finance"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [time-series-OLS, lagged-dependent-variable, fed-funds-futures-surprise, asymmetric-dummy-model, dual-dataset-EPFR-vs-BoP]
alpha: [A1, A5, L1, L2]
markets: [global, USA]
relevance: 4
pdf: "research/papers/koepke_2018_fedpolicyexpectations.pdf"
tags: [gravity/lit]
---

# Koepke 2015 — Fed Policy *Expectations* Drive EM Portfolio Flows
> **One-line:** It is the **surprise**, not the level, of Fed policy that moves EM flows — a +1pp shift in the **fed funds rate expected 3 years out** cuts EM portfolio flows by **~$15bn** (BoP) / **$11.5bn short-run, $21bn long-run** (fund flows), and the effect is **2-2.5× larger for tightening surprises than easing**, driven by retail investors.

## Citation
Koepke, R. (2015). "Fed Policy Expectations and Portfolio Flows to Emerging Markets." MPRA Paper No. 63519 (this version April 2015; original May 2014). JEL E43, F32, F41, F42, G11.

## The question
The standard literature says low US rates "push" capital to EMs, implying Fed tightening will drain EM flows. Koepke argues the literature mis-specified the channel: capital flows respond to the *unanticipated* component of monetary policy — the revision in the **expected future rate path** — not the level or even the realized rate change. Anticipated hikes (already priced) should have ~zero flow effect; only surprises matter. First study to link EM flows directly to *changes in monetary-policy expectations* via fed funds futures.

## Method & data
- **Two flow datasets (deliberate cross-check):** (1) **EPFR** EM-dedicated equity (from Feb 1996) + bond (from Nov 2003) fund flows — $1,027bn equity / $320bn bond AUM as of Mar 2014; high-frequency proxy for gross non-resident flows. (2) **IIF BoP-consistent** monthly portfolio flows from national sources across 14 EMs (~70% of total non-resident portfolio flows) — much closer to true BoP than EPFR (2010-13 avg inflows: $290bn BoP vs $205bn BoP-consistent vs only $45bn EPFR — EPFR is biased low).
- **Key regressor (MonPol):** 1-month change in the fed funds rate expected **34 months ahead** (most distant available point), from fed funds futures (post-Feb 2011) / eurodollar futures (pre-2011; 0.98 correlation). This isolates the *expectations revision* = the policy surprise.
- **Model:** Flowsₜ = α₀ + α₁·Flowsₜ₋₁ + β·MonPolₜ + Σγ·PullFactors + Σδ·PushFactors + εₜ. Pull = MSCI EM return, EMBIG spread, EM economic-surprise index. Push (risk) = US BBB corporate spread over Treasuries (or VIX). Lagged dependent variable for fund flows (strong autocorrelation = momentum); constant for BoP flows (no serial correlation).
- **Asymmetric variant:** split MonPol into D1 (months expectations rose) and D2 (months they fell) to test sign-asymmetry.
- **Samples:** chosen to be US-expansion phases only (recessions excluded): Jan 2010–Dec 2013 (n=48) and Jul 2002–Mar 2007. Disaggregated by investor type (institutional vs retail).

## Key findings (with numbers)
- **Headline magnitude:** +1pp upward revision in the 3-yr-ahead expected fed funds rate → **−$15.3bn** total EM portfolio flows (BoP, highly sig); **−$11.5bn** EM fund flows contemporaneously, **~−$21bn** long-run (via the 0.55 autocorrelation multiplier). Models explain **45-65%** of monthly flow variation (adj. R² up to 0.65).
- **Bonds > equities:** the policy-expectations coefficient is highly significant for **debt** flows (−$6 to −7bn short-run, −$15 to −18bn long-run for fund flows; significance <1% across specs) but weak/insignificant for **equity** flows (right sign, only sig with VIX control). Bond prices are mechanically tied to rates; this matches Taylor-Sarno and Dahlhaus-Vasishtha.
- **Asymmetry (important):** the tightening-surprise coefficient is **2-2.5× the easing-surprise coefficient** for fund flows (even larger for BoP flows). Tightening surprises hurt EM inflows much more than easing surprises help them.
- **Asymmetry is a retail phenomenon:** disaggregating by investor type, the asymmetric over-reaction to tightening surprises is driven by **retail** investors, not institutional — both equity and debt retail flows respond much more strongly. Institutions are steadier.
- **Risk push factor confirmed:** +1pp BBB spread → −$21bn fund / −$39bn BoP total flows (highly sig). VIX gives similar results. Risk aversion is a major independent push driver.
- **Pull factors:** +1% MSCI EM → +$1.2bn fund / +$1.3bn BoP flows. EMBIG spread significant (wider spread → outflows). **EM economic-surprise index** significant for *equity* flows (a rare monthly pull driver that works) but not bonds.
- **QE / asset purchases:** a $10bn cut in the *pace* of Fed asset purchases → ~−$2bn EM fund flows long-run — an effect *above and beyond* the expectations channel, but small.
- **Two clean negatives:** (i) **policy rate differentials** (EM minus US) are **NOT** a statistically robust driver of portfolio flows in either sub-period — challenges the naive carry-trade story for portfolio (vs FX) flows. (ii) Core results **hold across both EPFR and BoP datasets** despite their large level differences — robustness to the flow proxy.

## Mechanism
By the expectations theory of the term structure, a Treasury yield = expected future short-rate path + term premium. The expected-path component jumps the instant markets revise their Fed view — *before any actual rate change*. Investors rebalance portfolios on that revision: a shift toward expected easing → reach-for-yield into EM; expected tightening → retreat to US. Using fed funds futures isolates the path-revision (the "surprise") and strips out term-premium noise that contaminates raw yields. Asymmetry arises because easing-by-design is gradual/telegraphed while tightening surprises trigger sharper, fear-driven retail exits.

## -> Gravity application
This paper is a precision instrument for Gravity's **L2 regime-detector** and the **A5 carry+risk-switch** family, and it operationalizes "detect, don't forecast" at the macro-driver level.
- **Use the futures-implied path revision as an L1/L2 *detected* push signal — never a forecast.** The whole point is that Gravity should read the *change* in market-implied Fed expectations (fed funds / SOFR futures, 2-3yr point) as an observed shock, then trade the EM-flow price consequence. We do not predict the Fed; we detect the revision the moment the curve moves. This is a directly codeable real-time input.
- **A5 risk-switch sizing with asymmetry baked in.** The 2-2.5× tightening/easing asymmetry means Gravity's exposure response to a hawkish surprise should be ~2× the response to an equivalent dovish surprise. Hard-coding symmetric sensitivity would under-react to the more dangerous direction. Condition the asymmetry on the investor-mix regime (retail-heavy markets/episodes react harder).
- **Channel the signal into bonds first.** Bond flows carry the robust, significant response; equity flows are noisy. Gravity's L1 should weight the EM-bond/local-rates price-consequence trade higher than the equity leg when the driver is a rate-expectations surprise (mirror image of Fratzscher's bond>equity sensitivity finding — two papers converge).
- **Drop naive carry-differential signals for portfolio flows.** The clean null on rate differentials warns Gravity *not* to build A5 portfolio-flow signals on raw EM-minus-US policy spreads; the tradeable driver is the *surprise/revision*, not the static carry. (Carry still lives in FX, not portfolio flows.)
- **Risk push factor (BBB/VIX) as a second independent L2 axis.** Confirms a separate global-risk regime axis ($21-39bn per 1pp BBB) orthogonal to the rate-expectations axis — Gravity's regime detector should track both.
- **Flow-proxy discipline (L5/L1).** The EPFR-vs-BoP gap ($45bn vs $205bn vs $290bn for the same year) is a stark calibration warning: EPFR is a *biased-low proxy* with its own dynamics. Gravity must treat any EPFR-style sensor as a directional indicator, not a level, and cross-validate against BoP-consistent national-source data where available.

## Limitations & caveats
- **Short samples (n=48 in main spec), expansion-only:** recessions deliberately excluded, so the model says nothing about crisis-regime behavior (the exact regime Fratzscher shows flips signs). Complementary, not overlapping, coverage.
- **Aggregate EM, monthly:** no country cross-section, no high-frequency price-impact kernel — it's a driver-attribution model, not a trading signal.
- **Single 34-month futures point** as the expectations proxy; results could be sensitive to the horizon choice (author argues distant points are best because near-term had no expected moves).
- **No out-of-sample / backtest:** explanatory R² only; Gravity must validate the futures-revision signal itself.
- **QE effect small and "tentative"** — the asset-purchase channel is weakly identified.
- **Causality vs reflexivity:** futures revisions and EM flows could be jointly driven by a common global shock; the paper leans on timing/exogeneity arguments rather than a clean identification design.

## Verdict
**Core (high-supporting).** This is the cleanest argument in the batch for *why Gravity detects rather than forecasts*: the tradeable macro driver is the **revision in market-implied Fed expectations**, an observable real-time quantity, not the realized policy. It hands Gravity (1) a concrete, codeable L1/L2 input (futures-path change), (2) a calibrated magnitude (~$15bn per 1pp, bonds-first), (3) a directional-asymmetry rule (2-2.5× hawkish), and (4) a sharp warning to drop naive carry-differential signals for portfolio flows. Docked from a 5 only because the samples are short/expansion-only and there's no trading test — but the structural lessons are immediately actionable.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
