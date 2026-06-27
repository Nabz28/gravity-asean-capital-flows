---
title: "The index premium and its hidden cost for index funds"
authors: "Antti Petajisto"
year: 2011
venue: "Journal of Empirical Finance, 18(2), 271-288"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [event-study, cumulative-abnormal-returns, Fama-MacBeth, demand-elasticity-estimation]
alpha: [A4, A2, L1, L3]
markets: [USA]
relevance: 5
pdf: "research/papers/httpswww.petajisto.netpaperspetajisto20201120jef20-20hidden20cost20for20index20funds.pdf"
tags: [gravity/lit]
---

# Petajisto 2011 — The Index Premium & Its Hidden Cost for Index Funds
> **One-line:** Mechanical index demand is a clean uninformed demand shock: S&P 500 additions earn +8.8% / deletions −15.1% (t≈15-18) from announcement to effective day, 1990-2005, implying a near-unit price elasticity of demand (≈−0.84) — direct, causal proof that flow moves price and the cornerstone of A4 mechanical-flow alpha.

## Citation
Petajisto, A. (2011). "The index premium and its hidden cost for index funds." *Journal of Empirical Finance*, 18(2), 271-288. doi:10.1016/j.jempfin.2010.10.002. (Revised from his 2003 MIT Sloan dissertation, Ch. 1.)

## The question
When index funds mechanically buy a stock added to an index, the demand is *uninformed* (membership conveys no fundamental news, especially for the cap-only Russell 2000). How big is the resulting price impact ("index premium"), what does it imply about the slope of the stock demand curve, and what recurring "hidden" cost does the premium impose on the index funds themselves?

## Method & data
- **Data:** All S&P 500 additions/deletions 1980-2005 (321 additions, 156 deletions in the clean 1990-2005 sample) and all Russell 2000 reconstitution changes 1990-2005 (~360 additions, ~266 deletions *per year* crossing the lower cutoff). CRSP daily returns; Frank Russell Co. data.
- **Method:** Event study of cumulative abnormal returns (CAR), where abnormal = stock return minus CRSP value-weighted market (and a Carhart four-factor alternative). Effective day = event day 0; S&P announces ~5 trading days prior (since Oct 1989). Russell: May 31 composition determined, June 30 effective. Price elasticity inferred as ΔQ/Q ÷ ΔP/P. Cross-sectional **Fama-MacBeth** regression (16 annual cross-sections) of CAR on idiosyncratic vol and log market equity.

## Key findings (with numbers)
- **S&P 500 (1990-2005):** additions CAR **+8.8%** (t=17.39), deletions **−15.1%** (t=−15.00); add-minus-delete spread **23.9%** (t=21.22). Four-factor alphas similar (+8.1% / −14.7%). The premium grew through the 1990s with indexing, peaking in 2000 (add-delete spread **32.2%**), then fell to ~4.6% additions in 2001-05 — an apparent **regime shift** as arbitrage capital grew.
- **Persistence/reversal:** ~0.5-1% per-day drift *between* announcement and effective day (a robust, un-arbitraged effect). S&P additions: ~half the alpha reverses within 4 months, leaving ~5% after 6 months; deletions reverse fully within ~2 months.
- **Russell 2000 (lower cutoff, 1990-2005):** additions **+4.7%** (t=4.75), deletions **−4.6%** (t=−4.11); spread peaked 37.4% in 2000. Upper-cutoff crossings show ~no effect (offset by Russell 1000 indexers).
- **Demand elasticity:** S&P ≈ **−0.84** (10% indexer demand shock vs 11.9% premium); Russell ≈ **−0.43** (2% shock vs 4.7%). Russell demand curve ~twice as steep (smaller, less liquid stocks).
- **Cross-section (Fama-MacBeth):** idiosyncratic risk coefficient ≈ **+0.031** (t=10.42 univariate, 8.37 with size); market equity coefficient **negative** (t≈−3 to −6). Economically, +10% idiosyncratic vol → +0.3% price impact (Russell), +3% (S&P). Steeper demand curves for small, high-idio-risk stocks.
- **Index turnover cost (the "hidden" cost):** 1990-2005 average **21-28 bp/yr** for S&P 500, **38-77 bp/yr** for Russell 2000; peak in 2000 of 65-82 bp (S&P) and **232-463 bp** (Russell). In dollars: ~$2.5-3.4 bn/yr (S&P), $160-330 mn/yr (Russell). Note S&P retail index-fund fees were only ~9-10 bp — the hidden drag dwarfs the explicit fee.

## Mechanism
Demand curves for individual stocks slope *down* (not horizontal as CAPM/APT predict), because absorbing a concentrated demand shock requires bearing idiosyncratic risk that arbitrageurs price. Index funds' mechanical, predictable, calendar-clustered buying is the textbook uninformed shock; the resulting premium is larger where the demand curve is steeper (small/illiquid/high-idio-risk names). The "turnover cost" arises because mechanical indexers always buy *with* the premium and sell *without* it, versus an "index-neutral" strategy that harvests the premium.

## -> Gravity application
Foundational evidence for **A4 (mechanical / index-rebalancing flows)** and the whole "detect flow → trade the price consequence, never forecast" thesis. Concrete uses: (1) The **±8.8%/−15.1% effective-day CARs and the 0.5-1%/day announce→effective drift** are a directly tradable, pre-dated event template — Gravity's A4 sleeve front-runs the *known* index demand into the effective day for any market with a transparent reconstitution rule (Russell/S&P here; MSCI/FTSE for EM nodes). (2) The **elasticity estimates (−0.84 S&P, −0.43 Russell)** calibrate L3's price-impact-per-unit-flow kernel and tell us small/EM markets (steeper curves) give bigger bang per detected dollar of flow. (3) The **cross-sectional result — impact rises with idiosyncratic risk, falls with size** — is a ready-made conditioning variable for **A2 cross-sectional sizing**: overweight the flow signal on small, high-idio-risk names. (4) Petajisto's policy point that *predictability helps* arbitrageurs spread the trade means well-telegraphed index events are exactly where Gravity's flow-front-running is most reliable.

## Limitations & caveats
- US-only (S&P 500, Russell 2000); EM index-rebalancing magnitudes/elasticities must be re-estimated per market (likely *steeper* given even smaller floats).
- Long-horizon reversal is statistically imprecise (large SEs) — the paper cannot pin down whether the premium is permanent or fully reverses; this matters for holding-period choice in A4.
- Post-2000 regime shift shows the edge **decays as arbitrage capital arrives** — front-running profits in mature, transparent indices are competed down; the live edge sits in less-arbitraged (EM, opaque-float) reconstitutions.
- Standard errors likely understated (cross-correlation, residual systematic risk in market-adjusted returns), and the turnover-cost figures are explicitly a *lower bound* (ignore pre-May-31 anticipation).

## Verdict
**Core.** This is one of the canonical empirical demonstrations that uninformed flow has a large, signed, causal, and *cross-sectionally predictable* price impact — the intellectual bedrock for A4 and for the entire detect-flow-then-trade-the-consequence design. Numbers (CARs, elasticities, idio-risk coefficient) are directly portable into Gravity's L3 impact kernel and A2 sizing.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
