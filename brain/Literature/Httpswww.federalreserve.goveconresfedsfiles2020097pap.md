---
title: "Arbitrage and Liquidity: Evidence from a Panel of Exchange Traded Funds"
authors: "David E. Rappoport W., Tugkan Tuzun"
year: 2020
venue: "Finance and Economics Discussion Series (FEDS) 2020-097, Federal Reserve Board"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [panel-VAR, granger-causality, impulse-response, error-correction, microstructure]
alpha: [A4, L1, A3]
markets: [USA]
relevance: 4
pdf: "research/papers/httpswww.federalreserve.goveconresfedsfiles2020097pap.pdf"
tags: [gravity/lit]
---

# Rappoport & Tuzun 2020 — Arbitrage and Liquidity in a Panel of ETFs
> **One-line:** Across **584 US ETFs (509 equity + 75 bond), Feb-2012→Dec-2017**, ETF mispricing mean-reverts with a **half-life of 0.37 days (equity) vs 1.36 days (bond)**, and arbitrage↔liquidity is a **two-way Granger-causal** relation that is stronger and more persistent — with liquidity spillovers from constituents to ETF shares — precisely where the underlying is *illiquid* (bonds).

## Citation
Rappoport W., D. E., & Tuzun, T. (2020). "Arbitrage and Liquidity: Evidence from a Panel of Exchange Traded Funds." *FEDS Working Paper* 2020-097. Board of Governors of the Federal Reserve System. doi:10.17016/FEDS.2020.097.

## The question
Does the *liquidity* of an arbitraged asset govern how effectively arbitrage closes mispricing, and does arbitrage activity in turn feed back into market liquidity — especially for fixed-income instruments where this two-way relationship was previously unexplored? ETFs are the laboratory because their premium/discount (price − NAV) is a clean, observable proxy for arbitrage activity.

## Method & data
- **Data:** a unique panel built from **big trade-level data**; final sample **>400,000 observations, 584 domestic ETFs (509 equity, 75 bond), Feb 1 2012 – Dec 28 2017**. Effective bid-ask spreads computed from trade-level prints for both ETF shares and their *portfolio constituents*.
- **Mispricing & arbitrage:** ETF *premium* = (price − NAV)/NAV in basis points; |premium| proxies arbitrage trades because Authorized Participants (APs) lock in profit via in-kind creation (buy basket, short ETF) / redemption baskets at end of day.
- **Speed of adjustment:** error-correction / mean-reversion regressions on mispricing; **half-life = −ln(2)/ln(1+φ)** where φ is the EC coefficient.
- **Joint dynamics:** **panel vector autoregressions (PVARs)** estimated separately for equity and bond ETFs, with three endogenous variables — ETF spread, ETF portfolio (constituent) spread, ETF mispricing — detrended/de-seasonalized; **Granger-causality tests + impulse responses** (builds on Roll-Schwartz-Subrahmanyam 2007's VAR, extended to a panel and to the *derivative's own* liquidity).

## Key findings (with numbers)
- **Fast, transient mispricing:** average mean-reversion implies a mispricing **half-life of 0.44 days** overall; EC coefficient ≈ **−0.79** pooled. Splitting: equity EC ≈ **−0.85 → half-life 0.37 days**; bond EC ≈ **−0.40 → half-life 1.36 days**. Illiquid-underlying (bond) arbitrage is materially slower.
- **Liquidity levels:** pooled averages — portfolio (constituent) spread **16 bps**, ETF-share spread **12 bps**, mispricing **11 bps**. For **bond** ETFs constituent **portfolio spreads ≈ 60 bps** (reflecting corporate-bond illiquidity) vs equity ~11 bps; ETF-share spreads are similar across types (~12-14 bps).
- **Two-way Granger causality:** statistically significant *both* directions — mispricing ↔ ETF-share spreads *and* mispricing ↔ constituent-portfolio spreads, for equity and bond ETFs alike. Granger tests also reject that ETF premium does *not* cause arbitrage activity (net-asset-flow proxy).
- **Stronger/persistent for bonds:** impulse responses show that for bond ETFs, a shock to either spread produces *larger and more persistent* mispricing responses, and vice versa.
- **Liquidity spillovers:** statistically significant in some cases — **shocks to bond-portfolio (constituent) spreads predict future bond-ETF-share spreads** (illiquidity transmits from the underlying basket into the wrapper), and to a lesser extent vice versa.

## Mechanism
APs arbitrage the ETF premium via in-kind creation/redemption: when price > NAV they buy the basket and short the ETF, deliver the basket for new shares, and pocket the premium (Figure 1 example: shares at 100 vs NAV 98 → 2/share). This trading both *extinguishes mispricing* and *consumes/contributes liquidity* in the constituents. When the underlying is illiquid (corporate bonds), arbitrage is costlier and slower, so mispricing persists longer and the liquidity feedback (constituent illiquidity → wider ETF spreads) is stronger — a microstructure channel linking the fund wrapper to its basket.

## -> Gravity application
A microstructure foundation for **A4 (mechanical / index-rebalancing & ETF-arbitrage flows)** and for **L1 (flow-sensor)**. (1) **ETF premium/discount is a free, high-frequency flow proxy** — |premium| signals creation/redemption pressure, i.e. real money entering/leaving the wrapped basket. For Gravity's country nodes, the relevant analogue is a **country/EM equity or bond ETF** (e.g. EWZ, EWY, EMB): a persistent premium = inbound foreign demand the L1 sensor can read *before* the NAV/underlying fully reflects it. (2) The **half-life numbers calibrate the tradable window**: equity-ETF mispricing closes in ~0.37 days, bond in ~1.36 days — so A4's price-consequence trade has a tight, asset-class-specific horizon; bond-ETF flows give Gravity a longer, more exploitable persistence. (3) The **liquidity-spillover result** (illiquid constituents → wider ETF spreads, stronger for bonds) is an execution-cost warning for L4: trading the price consequence of detected flow in illiquid-underlying ETFs incurs the very spread widening the paper documents — size and cost accordingly. (4) Two-way Granger causality means Gravity should treat ETF mispricing and spreads as a *joint* state, not a one-way signal, when building the A4 detector. Caveat: this is *US domestic* ETFs — the mechanism is the template; Gravity must re-estimate half-lives/spreads for each country-ETF it actually trades.

## Limitations & caveats
- **US domestic ETFs only**, 2012-2017 (a low-volatility, post-GFC bull regime) — half-lives and spillovers may widen sharply in stress (the 2020 bond-ETF dislocation, post-sample, is the obvious counterexample).
- Country/international ETFs — the actual Gravity flow proxy — are *not* in the sample; stale NAVs and time-zone mismatches make foreign-ETF premiums noisier than the domestic case studied here.
- Mispricing is a *proxy* for arbitrage; it conflates AP arbitrage with ordinary order-flow and stale-NAV effects.
- PVAR results are reduced-form (Granger/IRF), not structural causal identification.
- Short time-series dimension per ETF (offset by panel breadth) limits dynamic inference.

## Verdict
**Supporting.** Not a cross-border-flow paper, but it rigorously establishes the ETF-premium → arbitrage → liquidity mechanism that underpins Gravity's A4 mechanical-flow alpha and the use of ETF premiums as an L1 flow sensor, with concrete half-life and spread numbers to calibrate tradable windows. Peripheral-to-supporting because it studies US domestic ETFs, while Gravity needs the *international/country* ETF analogue.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
