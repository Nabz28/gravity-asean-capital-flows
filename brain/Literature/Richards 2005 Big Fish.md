---
title: "Big Fish in Small Ponds: The Trading Behaviour and Price Impact of Foreign Investors in Asian Emerging Equity Markets"
authors: "Anthony Richards"
year: 2005
venue: "Journal of Financial and Quantitative Analysis (RBA Research Discussion Paper 2004-05)"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [OLS, VAR, impulse-response, variance-decomposition, Choleski-ordering, event-study]
alpha: [A1, A3, L1, L3]
markets: [IDN, KOR, PHL, THA, TWN]
relevance: 5
pdf: "research/papers/richards_2005_big_fish.pdf"
tags: [gravity/lit]
---

# Richards 2005 — Big Fish in Small Ponds
> **One-line:** Daily total-foreign-flow data for 6 Asian markets show foreigners are fast positive-feedback traders chasing *US* returns (push ≥ pull), and net inflows of 1% of market cap move local prices ~38% — most of it same-day — far larger than prior emerging-market estimates.

## Citation
Richards, A. (2005). *Big Fish in Small Ponds: The Trading Behaviour and Price Impact of Foreign Investors in Asian Emerging Equity Markets.* Journal of Financial and Quantitative Analysis (RBA RDP 2004-05).

## The question
Two linked questions, both at daily frequency: (1) Do foreign investors' flows respond to *prior* returns — domestic or foreign ("push") — i.e. are they positive-feedback traders, and which returns matter? (2) What is the contemporaneous and dynamic price impact of foreign net inflows on local equity prices?

## Method & data
- **Data:** precise daily net purchases of *all* registered foreign investors (brokers report nationality) on 6 Asian exchanges — Jakarta (JSX), Korea (KSE), Kosdaq, Philippines (PSE), Thailand (SET), Taiwan (TWSE) — Jan 1999–Sep 2002 (~850–886 obs/market). Flows normalised by previous day's market cap. KSE includes Kospi-200 futures flow. This is a census of foreign trading, not a custodian/fund subsample (vs Froot et al's State Street settlement-date data).
- **Returns→flows:** OLS of flows on 5 lags of flows + contemporaneous domestic return + 5 lags of candidate return series (domestic, S&P 500, Nasdaq, Philadelphia Semiconductor, MSCI World, MSCI EM). Then 3-variable VARs {US return_{t-1}, flow_t, domestic return_t}, Choleski ordering, 5 lags, impulse responses + variance decomposition over 20 days.
- **Flows→prices:** average-return event split (inflow vs outflow days, raw and "abnormal" controlling for prior US + same-day Japan/HK/Singapore returns); bivariate and control-augmented OLS of returns on flows; expected-vs-unexpected flow decomposition (Warther); VAR impulse responses of returns to flow innovations.

## Key findings (with numbers)
**Returns drive flows (push ≥ pull):**
- Flow regressions reach **median adjusted R² ≈ 0.38** — daily foreign flows are highly predictable from a few lagged returns.
- Overnight **US return t-stats: >5 for Kosdaq, KSE, Thailand; >15 for Taiwan.** First lag of domestic return: t>12 for Thailand, ~5 for JSX/Kosdaq/TWSE.
- US-tech indices (Nasdaq, Philly Semiconductor) dominate in tech-heavy Korea/Taiwan, consistent with information extraction about fundamentals.
- VAR impulse responses: cumulative inflow response to a **1pp US-return innovation = median 0.88 bps of market cap**, vs **0.39 bps for a 1pp domestic-return innovation** — US shocks ~2× larger. Variance decomposition (20-day): foreign returns explain **median 6.1%** of flow variance vs **3.3%** for domestic returns. Conclusion: **push factors ≥ pull factors.**
- Domestic individuals are **contrarian** (net purchases negatively correlated with returns, median corr −0.40); foreigners are momentum (median +0.33). Individuals supply the liquidity foreigners demand.

**Flows move prices, mostly same-day:**
- Inflow vs outflow days: median raw returns **+0.33% vs −0.44%**; abnormal returns **+0.27% vs −0.26%** (diff **0.53%**) — directly contradicts Froot et al's "no contemporaneous impact."
- Bivariate OLS: 1% of market cap in net inflow ≈ **+21% contemporaneous price** (median t≈10). With global/regional controls the coefficient falls ~30% but stays highly significant.
- **VAR: median cumulative price impact of a 1%-of-cap inflow innovation ≈ +38%**, with **>50% realised same-day, ~80% by next day, complete within ~10 days.** Vs Froot et al's 15-days-to-half-impact protracted pattern.
- Price impact is **larger in less-liquid markets** (PSE, JSX) and smaller in liquid ones (Kosdaq, KSE, TWSE) — the signature of a *price-pressure* (downward-sloping demand) effect, not pure information. For 3 of 5 currencies, positive flow innovations also produce significant **currency appreciation**.

## Mechanism
Foreign institutional inflows act as **demand shocks against a downward-sloping local demand curve**: domestic individuals move *along* their curve (passive liquidity, partly via heavier limit-order use — KSE limit-order share 81% individuals vs 75% foreigners), so foreign buying permanently lifts prices. The positive-feedback toward US/tech returns reflects foreigners extracting fundamental information from global returns (and/or sentiment), not annual portfolio rebalancing — rebalancing is ruled out because Asian prices already move ~1-for-1 with mature markets, leaving portfolio weights unchanged.

## -> Gravity application
This is a **keystone empirical anchor for Gravity's central wager: detected flow has a tradable price consequence.** Concretely:
1. **L1/A1 — flow→price is the engine:** quantifies the price multiplier (≈38% per 1% of cap, mostly same-day) and its **liquidity scaling** — impact is *larger in thinner markets*. Gravity should size A1 flow-momentum signals inversely to market depth/turnover (the price kick per unit detected flow is bigger in illiquid country/equity ponds).
2. **L3/A3 — US is the lead node:** US (especially US-tech) returns lead Asian foreign flows by a day with huge t-stats. This validates a lead-lag/spillover layer where US close → next-day EM foreign-flow → EM price. Use overnight US return as a *detector* of incoming flow (consistent with Gravity's "detect, don't forecast" rule — we condition on realised US returns, not forecast them).
3. **L2/A2 caveat:** because the foreign-flow signal is dominated by a common US factor, cross-sectional market-neutral A2 must residualise country flow against the global/US factor before ranking — otherwise the long/short just reloads the push factor.
4. **Execution warning:** the same large price impact means *unwinding* foreign positions is costly; paper alpha overstates realised alpha. Feeds directly into L4 capacity/impact modelling.

## Limitations & caveats
- **Sample is 1999–2002, 6 Asian markets only** — post-Asian-crisis recovery window; the author explicitly flags possible structural change vs Froot et al's crisis-era sample. Generalisation to bonds, FX, and other regions/eras is untested.
- The ~38% price impact is a **VAR-identified, ordering-dependent** estimate (Choleski: flows→prices within day, no reverse) — assumes contemporaneous causality runs one way; reverse intraday momentum (foreigners buying *after* intraday rises) is acknowledged as unresolved and would inflate the estimate.
- Ongoing (beyond same-day) price effect is partly attributed to non-trading/stale-price effects, so **not exploitable** for trading — predictability ≠ profit.
- Cannot cleanly separate price-pressure from information; flows are "not completely uninformed."

## Verdict
**Core.** Among the strongest direct evidence that foreign portfolio flows are (a) push-driven and lead-laggable off US returns, and (b) carry a large, fast, liquidity-scaled price impact — exactly the two empirical pillars Gravity monetises. The daily-census methodology and the impact-vs-liquidity finding should shape both signal construction (A1/A3) and position sizing (L4).

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
