---
title: "Capital flows and financial assets in Colombia: recent behaviour, consequences and challenges for the central bank"
authors: "Hernando Vargas, Carlos Varela"
year: 2009
venue: "BIS Papers No 44 (pp. 153-178)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [narrative-policy-case-study, GARCH-conditional-volatility, correlation-analysis, VEC-money-demand]
alpha: [A5, A3, L2]
markets: [COL, USA]
relevance: 3
pdf: "research/papers/vargas_2009_capital-flows-financial-assets-colombia.pdf"
tags: [gravity/lit]
---

# Vargas & Varela 2009 — Capital Flows & Financial Assets in Colombia

> **One-line:** Colombia's mid-2000s inflow boom was FDI-led (oil/mining FDI 19.6%→41% of total; FDI ~2.9%→~6% of GDP) with tiny portfolio flows, yet domestic asset markets stayed *vulnerable* because in stress "many players take the same position" — TES/Yankees/stock conditional-volatility correlations of 23-32% mean external shocks transmit even without large foreign holdings.

## Citation
Vargas, H., & Varela, C. (2009). "Capital flows and financial assets in Colombia: recent behaviour, consequences and challenges for the central bank." *BIS Papers No 44*, pp. 153-178. Bank for International Settlements.

## The question
How did capital flows into Colombia evolve over ~2002-2008, what were their consequences for the financial system (asset prices, bank balance sheets, market risk), and what challenges did they pose for monetary and exchange-rate policy (appreciation, sterilisation, capital-control reactivation)?

## Method & data
Descriptive/narrative central-bank case study, 1990s-2008, using quarterly BoP, a weekly "Foreign exchange cash balance" (released with a 2-week lag) that approximates portfolio/debt/some-FDI flows, plus the net external asset position of financial intermediaries (captures cash + derivative/NDF FX). Quantitative pieces: GARCH conditional-volatility estimates and correlation coefficients across daily returns on TES (local govt bonds), "Yankees" (USD Colombian govt bonds) and stocks; a quarterly VEC real broad-money-demand equation 1986-2007.

## Key findings (with numbers)
- **Composition = FDI-led, portfolio-light.** Latest boom (from 2004) shifted from the 1990s' external-borrowing reliance to FDI. FDI rose from ~2.9% of GDP (start of decade, one of the lowest in LatAm) to ~6% of GDP (2004-2006, among the highest). Oil/mining share of total FDI jumped 19.6% (1990s) → 41% (2000s); manufacturing 22.7%→27.4% (but ~40% of recent FDI was foreigners buying large Colombian firms). Imported-capital-goods "component" of FDI = 20.6% (oil) / 38% (mining) in 2006.
- **Portfolio flows small but rising in 2007**, loosely tied to interest-rate differentials; resident pension-fund managers dominate resident flows and trade FX very actively (herding linked to regulatory minimum-return rules — Suárez 2007).
- **Integrated, externally-driven asset prices.** Post-Jul-2002 the correlation of daily TES vs stock returns (positive) and TES vs exchange rate (negative) strengthened. Conditional-variance (GARCH) correlations: Yankees↔TES ≈ 30% (2000-07); TES↔stocks ≈ 23%; TES↔FX ≈ 12.9%; stocks↔FX ≈ 32%; FX↔Yankees only 6.6%. → significant external influence on both the *level* and (sometimes) *volatility* of domestic asset prices.
- **Vulnerability mechanism (2002-03 & 2006).** In the 2002 Brazil-election EM crisis, brokers leveraged TES with bank credit using the same bonds as collateral; when banks lost external credit lines and Yankee collateral values fell, they cut broker credit and bought dollars → forced TES liquidation amplified the bond plunge + COP spike. In Q2-2006 a policy-stance shift + external turbulence again forced bank TES losses.
- **FX/monetary policy:** discretionary FX intervention (from 2004) "relatively successful until 2006" (Kamil 2007) then lost credibility/effectiveness; abandoned Apr-2007. Sterilisation constrained — by law since 1999 the central bank can't issue its own paper, so it sterilised via reserve sales to govt, outright bond sales, repo reduction, and govt/financial deposits.
- **Capital-control reactivation (May 2007):** 40% URR-style deposit on external loans (6-month hold) + a similar requirement on portfolio investment + a cap on FX-derivatives-to-net-worth for banks. "So far the measures seem to have worked" (portfolio inflows halted, net debt inflows fell, no offsetting FDI surge) — but effectiveness "wears off the longer the measure is in place."
- VEC money demand: +1pp interest-rate differential → +1.6% real M3 demand (long run).

## Mechanism
Push (low AE rates, falling EMBI risk premium) + pull (commodity terms-of-trade boom → oil/mining FDI) drove a *permanent-type* inflow that appreciates the real and nominal COP (Elbadawi-Soto framing). Even though foreign portfolio holdings were small, domestic markets are vulnerable because the investor base is *homogeneous and procyclical* (pension funds herd; brokers run leveraged collateralised TES carry). In stress everyone wants the same side → no natural contrarian → the central bank/government is forced to be the residual buyer. The hoped-for stabiliser (more diverse, less-procyclical foreigners) was largely absent in this period.

## -> Gravity application
- **L2 regime-detector / A5 risk-switch (homogeneity-of-positioning):** the durable, transferable idea is that *price fragility is a function of investor-base homogeneity, not just foreign-holding size*. For a country dossier, Gravity should carry a "crowded/homogeneous-base" flag (e.g. pension-fund-dominated, leveraged-broker carry) → when detected outflow hits such a market, expect amplified, gap-prone price consequences (fatter tails, larger A1 momentum follow-through, sudden-stop risk). COL pre-2014 is the canonical homogeneous-base case.
- **A3 cross-asset spillover sizing:** the GARCH correlation matrix (Yankees↔TES ~30%, stocks↔FX ~32%, TES↔stocks ~23%) is a concrete prior for COL cross-asset covariance — useful for the L4 portfolio layer when a detected flow in one COL asset should propagate to siblings (e.g. flow into TES → expect COP and equity co-moves of the documented magnitudes).
- **L2 capital-control switch:** documents the *trigger conditions* and *toolkit* (40% URR, portfolio deposit, FX-derivative caps) Colombia reaches for under appreciation pressure — a state-action regime that distorts the price-consequence of detected inflow. Pair with the Uribe 2005 note for the COL control-history dossier.
- Net: a **Country Dossier / push-pull context** input for COL, sharpening conditional sizing and tail-risk flags rather than a standalone signal.

## Limitations & caveats
- Almost entirely descriptive; the few numbers are simple correlations/GARCH coefficients and one VEC equation — no causal identification, no out-of-sample test.
- Pre-2014, so it predates the GBI-EM opening that transformed COL foreign participation (the homogeneous-base premise is exactly what later broke).
- "Intervention was successful until 2006" rests on a cited study (Kamil 2007), not re-estimated; credibility/effectiveness claims are qualitative.
- Capital-control "it seems to have worked" verdict is from <1 year of data and the authors themselves caveat that effectiveness decays.
- FX cash-balance proxy excludes most oil-FDI and NDF positions → measured flows are incomplete.

## Verdict
**Supporting.** No alpha and no rigorous identification, but a high-value COL context dossier with two reusable ideas for Gravity: (i) investor-base *homogeneity* as a fragility/regime variable, and (ii) a concrete COL cross-asset GARCH correlation prior plus the capital-control toolkit. Relevance 3.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
