---
title: "Longer-term Yield Decomposition: An Analysis of the Czech Government Yield Curve"
authors: "Adam Kučera, Michal Dvořák, Luboš Komárek, Zlatuše Komárková"
year: 2017
venue: "Czech National Bank Working Paper Series 12/2017"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [affine-term-structure, shadow-rate, Kalman-filter, VARX, CDS, correlation-analysis]
alpha: [A1, A4, A5, L1, L3]
markets: [CZE, USA, EUR]
relevance: 4
pdf: "research/papers/kucera_2017_longterm_yield_decomposition.pdf"
tags: [gravity/lit]
---

# Kučera, Dvořák, Komárek & Komárková 2017 — Czech Govt Yield Curve Decomposition
> **One-line:** Decomposing the Czech govt bond yield into risk-neutral yield + term premium + credit-risk premium + a "portfolio effect" residual shows the **portfolio effect (foreign-flow demand) drove 1Y yields negative in 2015-16**, and it correlates −0.62 with the non-resident-holder share and −0.52 with FX-hedged carry — i.e. the residual *is* the cross-border flow signal.

## Citation
Kučera, A., Dvořák, M., Komárek, L. & Komárková, Z. (2017). "Longer-term Yield Decomposition: An Analysis of the Czech Government Yield Curve." CNB Working Paper 12/2017.

## The question
Why have Czech govt bond (CGB) yields fallen so far (negative out to 6 years by 2016) when neither rate expectations nor sovereign risk fully explain it? Can the yield be split into components that isolate the part driven by *specific demand for the bonds as an asset* (foreign portfolio flow / speculation)?

## Method & data
- **Data:** month-end zero-coupon CGB yields and CZK interest-rate-swap (IRS) rates, maturities 1-15y, Jul-2003 to Dec-2016 (162 months); CDS quotes (1-5,10,20,30y); Fama-Bliss bootstrap for zero curves.
- **Novel 4-way decomposition:** yield = **risk-neutral yield** (expectations hypothesis) + **term premium** + **credit-risk premium** + **portfolio effect** (residual). Risk-neutral + term premium from an **affine model (shadow-rate, Stationary Gaussian SR-SGA, Krippner 2015)** estimated on the IRS curve via Kalman filter (3 latent factors, Ornstein-Uhlenbeck dynamics). Credit-risk premium from CDS (Nelson-Siegel smoothed). Portfolio effect = bond-swap spread (ASWS) minus credit premium = **residual capturing flight-to-quality, search-for-yield, and speculation**.
- **Validation:** correlate the 4 components with macro/financial/flow variables; a VARX (7 endogenous vars incl. ASWS level/slope, VIX exogenous, 162 months) for impulse responses.

## Key findings (with numbers)
- **Portfolio effect drove the negative-yield episode:** in 2015 the (negative) portfolio component exceeded all other components combined → 1Y CGB yield turned negative, reflecting "strong interest among foreign investors speculating on CZK appreciation upon exit from the FX commitment."
- **Portfolio effect IS a foreign-flow signal (10Y component correlations, levels):**
  - **−0.62** with proportion of foreign holders of CGBs
  - **−0.52** with FX-hedged carry profit on Czech assets
  - −0.54 with GDP growth, −0.53 with CZK/EUR
  - Term premium −0.73 with foreign-holder share (foreign inflow compresses term premium too).
- **Credit-risk premium** correlates 0.93 with 5Y CDS, 0.82 with the Czech-German 5Y yield spread, 0.72 with VIX, 0.67 with CPI — but only −0.02 with debt/GDP (low debt level).
- **Risk-neutral yield** correlates 0.95 with 1Y-ahead expected policy rate (validates the expectations component).
- **VARX impulse responses:** +1pp quarterly GDP → short end +7bp at 6m (policy-reaction expectation), long end −35bp (term + credit + portfolio drop as bonds get more attractive), lasts ~2y. +1pp expected inflation → short end +60bp (risk-neutral). VIX 12→30 → curve rotates +10bp slope (risk-neutral down, but credit premium + ASWS up as foreign investors retreat).

## Mechanism
A small, open, single-liquid-asset market: CGBs are the only liquid CZK asset, so foreign capital seeking carry/appreciation or fleeing risk loads into them, and that *specific demand* shows up as a residual "portfolio effect" that the standard 2-component (risk-neutral + term-premium) decomposition misattributes. When foreign flow surges (FX-floor exit speculation, ECB QE search-for-yield), the portfolio effect goes deeply negative and yields fall below the expectations-implied level; when uncertainty spikes (VIX), foreign investors retreat and the ASWS widens.

## -> Gravity application
**Directly operational for L1/L3.** The **portfolio-effect residual is a constructed, model-based proxy for cross-border flow pressure on a sovereign bond market** — exactly what Gravity's **L1 flow-sensor** needs where direct flow data is missing. Concretely:
- **L1:** build the 4-component decomposition (shadow-rate affine on IRS + CDS-based credit premium + residual) for each Gravity country with an IRS market; the residual = detectable flow demand, validated here to correlate −0.62 with actual foreign-holder share.
- **A1 (flow-momentum):** the portfolio effect trended negative *as* foreign flow built — trade the bond as the residual extends.
- **A4/A5:** the residual spiked on the FX-floor exit-speculation flow — links the policy/carry flow to a tradable yield move.
- **L3 (signal-engine):** the VARX gives concrete, signed, magnitude-calibrated yield-curve responses to GDP/inflation/VIX shocks — a ready transfer function from regime state to curve shape, and shows components *offset* each other (so the headline yield understates the flow signal — decompose first).
- **L2:** VIX as the global-risk exogenous gate (foreign retreat widens ASWS) is a clean regime trigger.
This is the most directly transferable methodology in the CZE batch for *constructing* a flow signal from prices.

## Limitations & caveats
- The portfolio effect is a **residual** — it absorbs all model misspecification, not only flow; clean interpretation relies on the credit premium being well-estimated from thin CDS markets (Czech sovereign CDS turnover is low, mostly 5Y).
- Affine measurement error shows residual autocorrelation/heteroscedasticity (though avg |error| < 2bp).
- Correlations limited by short, trending samples; VARX is first-order, single-lag, Cholesky-identified (acknowledged as illustrative, not structural).
- Requires liquid IRS + CDS markets — not all 30 Gravity countries qualify (CZK swaps liquid only to ~10y).
- Single country; the "only liquid CZK asset" framing may not generalise.

## Verdict
**Core.** Provides Gravity with a concrete, validated method to *manufacture* a cross-border-flow signal out of bond/swap/CDS prices (the portfolio-effect residual), with hard correlations to actual foreign-holder share and a VARX transfer function from regime to curve — directly feeding L1, L3, and the CZE dossier.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
