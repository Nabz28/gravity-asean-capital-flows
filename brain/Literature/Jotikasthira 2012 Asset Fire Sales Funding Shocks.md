---
title: "Asset Fire Sales and Purchases and the International Transmission of Financial Shocks"
authors: "Chotibhak Jotikasthira, Christian Lundblad, Tarun Ramadorai"
year: 2012
venue: "Journal of Finance, 67(6) (working paper Feb 2011)"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [event-study, panel-regression, Fama-MacBeth, realized-correlation, structural-model-calibration]
alpha: [A1, A2, A3, A4, L1, L3]
markets: [global, THA, IDN, KOR, IND, HUN]
relevance: 5
pdf: "research/papers/jotikasthira_2012_asset_fire_sales_funding_shocks.pdf"
tags: [gravity/lit]
---

# Jotikasthira, Lundblad & Ramadorai 2012 — Asset Fire Sales & the "At-Risk" Channel

> **One-line:** Sorting 25 EMs each week by "Capital At-Risk" (fund flows × prior country allocation), the top-minus-bottom quintile earns **+176 bps in week 0** (top +118bps / bottom -58bps) and then **reverts almost fully over the next 12 weeks** — flow-induced trading is a temporary, predictable, tradeable price impact, not information.

## Citation
Jotikasthira, C., Lundblad, C. & Ramadorai, T. (2012). "Asset Fire Sales and Purchases and the International Transmission of Financial Shocks." *Journal of Finance* 67(6): 2015–2050. (This is the Feb 2011 working-paper version.)

## The question
Through what channel are financial shocks transmitted across borders, and what drives time-varying co-movement between developed and emerging markets? Specifically: do forced trades by developed-market-domiciled funds (driven by *their* investors' flows) mechanically move EM equity prices, correlations, and betas?

## Method & data
- **Data:** EPFR global fund database, Feb 1996–Jun 2009. 1,598 funds screened to **1,175 funds** investing in **25 emerging markets**. Funds hold on average **6.47% of float-adjusted EM market cap** (max 17%). 85% domiciled in Ireland/Lux/UK (39%) and US (46%) → investor base = developed markets. Returns/volume from S&P EMDB, MSCI, World Bank WDI.
- **Key construct — "Capital At-Risk":** for country c, period t: At-Risk = Σ over funds of (fund's 3-month cumulative flow × prior-period country allocation × prior TNA), normalized by country market cap. Captures dollars that *could* enter/exit a market from the flows hitting funds holding it.
- **Methods:** (1) decile sorts of funds by flow (Coval-Stafford 2007 applied internationally); (2) **weekly event-study** of CARs on long-top/short-bottom At-Risk quintile portfolios; (3) Anton-Polk-style panel regressions of monthly **realized correlations** and **realized G-7 betas** on At-Risk quintile indicators; (4) Fama-MacBeth flow-prediction regression; (5) a calibrated structural model decomposing flows into information vs push vs performance-chasing.

## Key findings (with numbers)
- **Forced reallocation:** funds with top-decile inflows experience +12.8% flow; bottom -10.9%. They expand positions in ~48% more markets (17% using predicted flows) than outflow funds — and **cash buffers do NOT mute this** (forced trading regardless of cash).
- **Price effect (headline):** long-top/short-bottom At-Risk = **+176 bps in week 0** (top quintile +118bps, bottom -58bps), highly significant. **Reverts almost fully over 12 weeks** → temporary liquidity-driven, not information.
- **Tradeable structure:** with lagged/predicted At-Risk, the long-short peak *precedes* the sort week by 1 week, then reverses — "to take advantage one would need to trade the **reversal** rather than the run-up." Flow-prediction model R² = 29%.
- **Push amplification:** week-0 long-short return is **+68 bps larger** when G-7 returns are below 20th / above 80th percentile; **+137 bps larger** when IMF EM Financial Stress Index ≥ 1 (and reversal only partial in stress → info component appears).
- **Correlation effect:** average EM-EM realized correlation = 21%; **+22% higher** when both countries simultaneously in extreme At-Risk quintiles (+30% using predicted At-Risk) — magnitude comparable to being in the same geographic region, and distinct from it.
- **Beta effect:** average EM daily beta on MSCI G-7 = 0.74; **+8–15% higher** in extreme At-Risk quintiles. Conditional on sign: top quintile (buying pressure) has higher beta when G-7 up; bottom quintile (selling pressure) has higher beta when G-7 down (Wald rejects equality).
- **Holdings alone do nothing:** sorting on holdings without flows → no significant CARs, no conditional beta effect. It is the **interaction of flows × holdings** that matters.
- **Flow/G-7 link:** contemporaneous correlation between aggregated fund flows and G-7 returns = **0.48** (the push factor).
- **Liquidity:** funds strategically trade more liquid markets, but liquidity-modified At-Risk gives near-identical CARs (-1→0 return 0.311% vs 0.259%). **Momentum is orthogonal** — controlling for 12-1 momentum leaves results unchanged.

## Mechanism
Developed-market investors' flows to global funds force proportional scaling of EM positions (fire sales/purchases). Because funds hold *baskets* of EMs, an information shock about one country triggers rebalancing trades across *all* held countries — generating correlated, non-fundamental price pressure. A "push" factor (G-7 performance → fund flows, corr 0.48) plus performance-chasing creates positive feedback and overreaction, which then reverts to the information-driven permanent component.

## -> Gravity application
- **L1 flow-sensor — this IS Gravity's detection target, formalized.** "At-Risk" = a *constructable proxy for forced flow* from fund-flow data × allocations. Gravity should build a country-level At-Risk analogue (from EPFR-style flow data + index weights) as a flagship L1 signal — it predicts the price consequence Gravity trades.
- **A1 flow-momentum + the reversal is the actual trade.** The paper's explicit conclusion — trade the *reversal*, not the run-up — directly shapes A1: detect the forced-flow impulse, then position for the 12-week mean-reversion. 176bps week-0 spread reverting over 12 weeks gives a concrete signal horizon and decay profile for L4 holding-period sizing.
- **A2 cross-sectional market-neutral.** The whole result is a *cross-sectional* quintile long/short across countries — exactly Gravity's A2. Top-minus-bottom At-Risk is a ready-made market-neutral country sort with documented Sharpe-relevant spread.
- **A3 lead-lag/spillover.** +22% correlation and +8-15% beta from common At-Risk give a flow-based, time-varying connectedness signal: when two Gravity countries are simultaneously At-Risk, expect elevated co-movement → adjust hedge ratios and basket construction in L3.
- **A4/A5 regime gate.** Push amplification (G-7 tails +68bps, stress +137bps) tells Gravity to *scale up* flow-trade conviction in developed-market tail weeks and EM stress regimes — a direct L2 regime multiplier.
- **Thailand relevance (cluster):** THA is one of the 25 EMs; the At-Risk channel applies to the SET, complementing the BOT papers in this batch on foreign-flow price impact.

## Limitations & caveats
- EPFR captures only a *subset* of global funds (6.5% of float cap) — At-Risk is a proxy, not total foreign flow; EPFR-TIC correlation only 22%.
- Weekly allocations not observed (uses prior-month allocations for all weeks in the month) — introduces measurement error in event timing.
- Sample ends Jun 2009; passive/ETF flows have grown enormously since, possibly strengthening the mechanical channel but changing magnitudes.
- 176bps is gross, country-index level; EM transaction costs (the paper's own Elkins/McSherry data) would erode a live strategy materially.
- Reversal predictability is in event-time on index returns; real-time tradeability depends on flow data latency (EPFR reporting lag is the binding constraint for Gravity).

## Verdict
**Core.** This is arguably the single most load-bearing paper for Gravity's thesis: it operationalizes "detect flow → trade the price consequence" with a constructable measure (At-Risk), proves the price impact is temporary and reverting (so the trade is the reversal), shows it is cross-sectional and market-neutral (A2), drives correlations/betas (A3), and is amplified in push/stress regimes (L2). The flagship empirical template for the entire engine.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
