---
title: "Tapering Talk: The Impact of Expectations of Reduced Federal Reserve Security Purchases on Emerging Markets"
authors: "Barry Eichengreen, Poonam Gupta"
year: 2014
venue: "World Bank Policy Research Working Paper No. 6754"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [cross-sectional-OLS, event-study, exchange-market-pressure-index]
alpha: [A3, A4, L2, L4]
markets: [global, BRA, IND, IDN, ZAF, TUR, PER, RUS, CHN]
relevance: 4
pdf: "research/papers/eichengreenGupta_2014_taperingtalk.pdf"
tags: [gravity/lit]
---

# Eichengreen & Gupta 2014 — Tapering Talk

> **One-line:** In the 2013 taper tantrum, the **size/liquidity of a country's financial market** — not its macro fundamentals — predicted who got hit; better fundamentals provided NO insulation, and larger markets suffered *more* pressure (the "liquidity is where you can sell" mechanism).

## Citation
Eichengreen, B. & Gupta, P. (2014). "Tapering Talk: The Impact of Expectations of Reduced Federal Reserve Security Purchases on Emerging Markets." World Bank Policy Research Working Paper No. 6754, January 2014.

## The question
After Bernanke's May 22, 2013 tapering hint hit EMs hard but *unevenly*, which countries got hit and why? Specifically: do strong macro fundamentals (budget deficit, debt, reserves, growth) insulate a country from a US-driven flow reversal, or does something else — market size, prior real-appreciation, prior CA-deficit widening — determine vulnerability?

## Method & data
**Cross-sectional** event study of ~53 EMs (regressions on 30–45 depending on data). Window: end-April 2013 (pre-taper) to end-Aug 2013 (response largely complete). Dependent variables: % change in nominal/real exchange rate, % change in reserves, stock-index change; plus two composite **Capital Market Pressure Indices** (Index I = weighted ER + reserves; Index II = + stock prices), weights = inverse standard deviations à la Eichengreen-Rose-Wyplosz (1995). RHS (all pre-taper, 2010–12 values): macro fundamentals (GDP growth, budget deficit, public debt, inflation, reserves/M2); prior real-exchange-rate appreciation and CA-deficit widening; **market size** (log private external financing / portfolio liability stock / stock-mkt cap / GDP); exchange-rate regime; capital-account openness; institutional quality. Variables entered parsimoniously (one per category) due to collinearity.

## Key findings (with numbers)
- **Market size dominates:** log private external financing coefficient +1.2 to +1.42 (t≈3.1–3.85) on % exchange-rate depreciation — bigger market → *more* depreciation/reserve loss. Standardized coefficients: market size is the **largest** of all predictors, then RER appreciation, then CA deficit.
- **Prior real appreciation predicts the reversal:** avg annual % RER change 2010–12 coefficient ≈ −0.35 to −0.54 (t≈2.3–3.7) — countries that appreciated most in the QE boom depreciated most in the tantrum.
- **Prior CA-deficit widening:** +0.20 to +0.33 (significant) on depreciation.
- **Fundamentals do NOT insulate:** GDP growth, budget deficit, public debt, reserves/M2, governance — all statistically insignificant. Reserves/M2 t-stats ≈0.1–1.4 throughout.
- **Capital controls ineffective:** prior controls / tightening of controls show no moderating effect; if anything tighter controls associated with *more* depreciation (endogenous vulnerability signal). Lose significance in composite-index regressions.
- **Exchange-rate regime:** peggers depreciated less (coefficient +0.61, significant) — but no separate effect on reserves or equities.
- R² ≈ 0.43–0.58 for exchange-rate regressions; sample of 7 BRICS+IDN+TUR: Brazil worst (−12.5% ER, −8.9% stocks), Peru stock index −24%.
- Bivariate correlations across the three impact variables are LOW (e.g. ER-depreciation vs stock-decline ρ=0.05, p=0.75) — impacts highly heterogeneous; only stocks-vs-bond-spreads correlate (0.57***).

## Mechanism
When global investors must de-risk after a US policy shock, they sell where they *can* sell cheaply — large, liquid markets. Liquidity becomes a liability: portfolio rebalancing concentrates outflows in deep markets. Prior real-appreciation and CA-deficit-widening flag where positioning had built up most, so the unwind there is largest. This is a **mechanical/positioning** story, not a fundamentals-screening story.

## -> Gravity application
Strong input to **L2 regime-detector** and **A3 lead-lag/spillover** + **A4 mechanical flows**. Concretely: (1) During risk-off / US-rate-shock regimes, Gravity's cross-sectional ranking (A2) should *invert the naive prior* — do NOT assume "strong-fundamentals EM = safe." The tradable cross-sectional spread is **market depth × prior-appreciation × CA-deficit**, which Eichengreen-Gupta show dominates fundamentals. (2) **Liquidity-as-vulnerability** is directly usable: tag each country in the cross-section by financial-market size/turnover; in a detected outflow regime, the deep markets are where price impact of the unwind is most tradable (where flow goes, price moves most predictably). (3) **A4**: prior-period positioning build-up (cumulative inflows, real appreciation) is a stock variable the flow-sensor can carry as "fuel for reversal." (4) Confirms regime-conditioning: the same liquidity that pulls inflows in calm regimes pushes the sharpest reversals in stress regimes — L2 must flip the sign of the depth signal by regime.

## Limitations & caveats
- **Single event** (one tantrum, summer 2013) — n=1 in the time dimension; external validity to other reversals is assumed, not proven.
- Pure cross-section, ~40 obs — low power, collinear regressors forced into one-at-a-time entry.
- Window endpoints (Apr–Aug) chosen ex-post; results "broadly hold" for Apr–Jul but timing is judgment.
- Capital-control measure is 2010–12, misses early-2013 tightening (acknowledged); endogenous.
- Measures *price/pressure consequences*, not flows directly — consistent with Gravity's detect-consequence philosophy but means it does not validate a flow-nowcast.
- No micro/intraday data; cannot speak to the trading horizon directly.

## Limitations & caveats (extra)
Fundamentals-don't-insulate finding contrasts with Sahay/Ahmed et al. who find fundamentals *did* help — the literature is split (Cerutti et al. note this), so treat "fundamentals irrelevant" as event-specific.

## Verdict
**Supporting (high)** — a clean, frequently-cited demonstration that in a US-policy-driven reversal, *liquidity and positioning beat fundamentals* in determining cross-country price impact. It is the empirical justification for Gravity's regime-flipped, liquidity-weighted cross-sectional spread (A2/A3) during risk-off. Supporting rather than core because it is a single-event cross-section and price-consequence (not flow) study — it shapes the cross-sectional signal design rather than the flow sensor itself.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
