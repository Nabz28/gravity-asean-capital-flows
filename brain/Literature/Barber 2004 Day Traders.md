---
title: "Do Individual Day Traders Make Money? Evidence from Taiwan"
authors: "Brad M. Barber, Yi-Tsung Lee, Yu-Jane Liu, Terrance Odean"
year: 2004
venue: "Working paper, UC Davis / UC Berkeley / National Chengchi University"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, portfolio-sort, limit-order-classification, persistence-test]
alpha: [A2, A3, L1, L3]
markets: [TWN]
relevance: 3
pdf: "research/papers/barber_2004_day_traders.pdf"
tags: [gravity/lit]
---

# Barber 2004 — Do Taiwan Day Traders Make Money?

> **One-line:** Heavy day traders earn gross profits (top group's buys beat sells by 31bp/day) but lose net of costs; >80% of day traders lose money — yet a persistent ~1% subgroup keeps a 62bp/day edge that survives transaction costs.

## Citation
Barber, B.M., Lee, Y-T., Liu, Y-J., Odean, T. (2004). "Do Individual Day Traders Make Money? Evidence from Taiwan." Working paper. Companion to the RFS 2009 "Just How Much Do Individual Investors Lose by Trading?" paper, using the same complete TSE order+trade dataset.

## The question
Do individual day traders make money, and is there persistent skill? Using the entire TSE order+trade book (not a handful of accounts as in prior US studies), can a forward-looking ranking identify a subgroup whose subsequent trades beat costs?

## Method & data
- **Data:** complete transaction history + underlying order data + trader identity, Taiwan Stock Exchange (TSE), Jan 1995–Dec 1999. ~900,000 individuals trade in a typical month; ~925,841 mean accounts/month. World's 12th largest market at the time.
- **Day trade definition:** buy and sell the same stock same day by same investor. 64% of day trades are share-balanced (zero net position at close).
- **Two-step procedure (strictly out-of-sample):** rank investors on months t-6..t-1 (by past day-trade *volume* in 7 buckets, or by *standardized past profit* = mean daily profit / SD of daily profit, requiring ≥35 obs), then evaluate the *aggregated* trades of each group in month t. Ranking period always precedes evaluation — kills endogeneity.
- **Performance:** intraday return from transaction price to same-day close (robust to 10-day horizon). Gross profit = (buy shares × (close − buy price)) − (sell shares × (close − sell price)), summed across stocks/accounts. Net = minus 10bp commission + 30bp sales tax. t-stats from time series of daily profits.
- **Order classification:** match orders to TSE real-time display (best unfilled bid/ask) to tag trades aggressive / passive / indeterminate; 90% classifiable.

## Key findings (with numbers)
- Day trading = **>20% of total TSE volume** 1995–99; **97.5%** of day trading is individual investors; ~1% of individuals = half of all day trading and a quarter of total individual volume.
- **Gross (Table 3A):** top day-trade-volume group's buys beat sells by **30.5bp/day** (t=37.99), gross profit **$NT 21.4mn/day**; combined top-3 groups **$NT 36.4mn/day**. Less active groups have *negative* gross returns.
- **Net (Table 4A):** strong gross does NOT survive costs — top group loses **$NT 8,443/account/day**. As a group day traders lose net.
- **Persistence (Table 3B/4B/6B):** clean monotonic relation between past standardized profit and subsequent return. Top past-profit group's buys beat sells by **62.2bp/day** (t=61.73), nets **$NT 7,532/account/day** ≈ $NT 2.1mn/yr (vs mean Taiwan wage $NT 390k). Top group: **65.9%** of investors profitable; mean 6-mo profit $NT 1.14mn.
- **Loss base rate:** using the $NT 90mn tight definition, only **19%** of day traders earn net profit in a 6-month period; >8 in 10 lose.
- **Order aggressiveness:** 74% of heavy day traders' trades are aggressive (vs 56% for occasional); 83% of heaviest day traders' gross profit traced to aggressive orders → they **forecast short-term price trends, not supply liquidity.**
- **Feedback (Table 7):** profitable day traders *increase* activity (+19.4%), losers cut by a third — day-trading intensity is endogenous to past performance.

## Mechanism
A small persistent group profits by reacting faster than other participants to changing market conditions (like SOES bandits) via aggressive limit orders that anticipate very-short-horizon price moves. The counterparties are less-active day traders and individuals in aggregate, who lose even before costs. This is an *informed-aggressive-flow → price* mechanism at intraday horizon. Most participants are overconfident and lose.

## -> Gravity application
- **L1 flow-sensor sanity / counterparty model:** confirms that in an order-driven Asian market the *aggressive* side of order flow carries the short-horizon information. Gravity detects foreign/institutional flow; this paper shows the domestic-individual aggressive flow is mostly *noise that loses* — useful as the "who is on the other side" prior for A3 spillover and for not mistaking retail churn for informed flow.
- **A2 cross-sectional / persistence design template:** the strict rank-then-evaluate split (form on t-6..t-1, trade in t, never contemporaneous) is exactly the OOS discipline L5 validation should impose on any Gravity flow-momentum signal — and the monotonic past-profit→future-return table is the shape we want our flow-skill backtest to reproduce.
- **Caution flag for A1:** even a real edge (62bp/day gross) barely survives 40bp round-trip costs. Reinforces Gravity's execution-cost gating in L4.

## Limitations & caveats
- Single market (Taiwan), 1995–99, very high turnover (~300%/yr) — external validity to lower-turnover or quote-driven markets is unclear.
- Intraday/very-short horizon; says little about the multi-week cross-border flow horizon Gravity mostly trades.
- Transaction-cost assumptions (7–10bp commission) are estimates, not observed per-account; persistence result is sensitive to them.
- About day-trader *individuals*, not foreign cross-border institutions — only indirectly informs Gravity's flow source.

## Verdict
**Supporting / peripheral.** Not a cross-border-flow paper, so peripheral to Gravity's core detect-the-flow thesis. But it is core *methodologically* (the OOS rank-then-trade persistence design) and as a microstructure prior on who profits from aggressive order flow in an emerging Asian market. Pair with the 2009 companion for the foreign-institution angle.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Backtest & Validation Index]] · [[Research Foundation]]
