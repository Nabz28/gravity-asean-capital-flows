---
title: "Order Flow and Exchange Rate Dynamics in Electronic Brokerage System Data"
authors: "David W. Berger, Alain P. Chaboud, Sergey V. Chernenko, Edward Howorka, Jonathan H. Wright"
year: 2006
venue: "Federal Reserve Board, International Finance Discussion Paper No. 830r"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [high-frequency-regression, cross-correlogram, rolling-regression, nonparametric-Nadaraya-Watson, event-study]
alpha: [A1, A3, L1, L2, L3]
markets: [global, USA, "EMU", JPN]
relevance: 5
pdf: "research/papers/berger_chaboud_etal_2008_order_flow_electronic_brokerage.pdf"
tags: [gravity/lit]
---

# Berger 2006 — Order Flow & FX at Every Horizon (EBS, 6 years)
> **One-line:** Interdealer order flow explains ~45-50% of *daily* EUR/USD and USD/JPY return variation (≈40 bp per $1bn imbalance), but its R² collapses toward ~20% at monthly and keeps falling beyond — order flow drives short/medium-term price, not the long-run level.

## Citation
Berger, D.W., Chaboud, A.P., Chernenko, S.V., Howorka, E., & Wright, J.H. (2006). *Order Flow and Exchange Rate Dynamics in Electronic Brokerage System Data.* FRB International Finance Discussion Paper 830r.

## The question
Earlier studies disagreed sharply: Evans-Lyons' "strong flow-centric" view (order flow permanently moves the fundamental FX level via private information) vs. Froot-Ramadorai's "weak flow-centric" view (order flow only moves prices transitorily / via liquidity). The disagreement was driven by datasets that were short, partial, or single-institution. This paper uses an unusually long, near-comprehensive interdealer dataset to ask: **at which horizons does the order-flow → return link actually hold, and is the impact permanent?**

## Method & data
- **Data:** EBS proprietary tick data — the platform that *dominates* global interdealer spot trading in the two most-traded pairs. Six years, Jan 1999–Dec 2004, **EUR/USD and USD/JPY**, one-minute frequency. Three series per pair: buyer-initiated volume, seller-initiated volume, and 1-min returns. Trades are signed by the EBS engine itself (no Lee-Ready estimation needed). Sample = 2,152,800 one-minute obs.
- **Order flow** = buyer-initiated minus seller-initiated volume (base currency, billions).
- **Core regression:** r_{t,h} = α + β·O_{t,h} + ε, run at horizons h from 1 min to 3 months (overlapping obs at sub-daily horizons, Newey-West SE).
- Extensions: cross-correlograms (leads/lags ±30 weeks, ±6 months), intraday half-hour-dummy betas, rolling 30-day (1-min) and 252-day (daily) regressions, Nadaraya-Watson nonparametric fit, and event regressions of order flow on standardized 8:30am macro surprises.

## Key findings (with numbers)
- **1-minute:** β significantly positive, R²=36% (EUR), 30% (JPY). A $1bn order imbalance ≈ **+55 bp (EUR/USD)** and **+72 bp (USD/JPY)** appreciation.
- **Daily:** R² ≈ **45-50%**; β ≈ **40 bp per $1bn** (just below Evans-Lyons 2002).
- **Monthly:** R² falls to ~20% (EUR) / ~30% (JPY); β ≈ 20 bp. **2- and 3-month:** R² keeps declining → little long-run cumulative-flow / level association.
- **Nonlinearity (1-min):** *large* imbalances (both signs) have *smaller* incremental price impact (concave) — opposite to the "big trades are more informed" intuition; matches Jones-Kaul-Lipson equity result.
- **Intraday:** price impact β is *lowest* when trading is most active (≈3am-11am NY) — i.e. impact is a liquidity measure; 1-min β ranges 40-80 bp (EUR), 40-100+ bp (JPY) across 30-day windows.
- **Time variation:** impact peaked for windows ending 2001, then declined (liquidity improving). Order flow is ~70% positive on daily, ~99% positive on monthly aggregation (persistent buy imbalance puzzle).
- **Macro news:** in the 8:30-8:31 minute, every announcement-surprise type is significantly correlated with order flow (stronger activity → buy USD), but the correlation *vanishes* in the next 29 minutes — consistent with mechanical sweeping of stale quotes (Carlson-Lo), not information.

## Mechanism
At high frequency, order flow IS the price-discovery channel: aggressor trades move the quote. But the persistence of that move is limited — much of it is a long-lasting **liquidity/inventory effect** rather than revelation of long-run fundamentals. Because the active (initiating) side has no detectable edge about long-run FX values, there is little information asymmetry about fundamentals between active and passive interdealer participants.

## -> Gravity application
This is a **foundational L1 flow-sensor calibration paper** and a hard constraint on Gravity's horizon design. It says: detect flow and trade its price consequence at **intraday-to-2-week horizons** (where R² is 30-50% and impact is real and largely permanent enough to harvest), but **do NOT expect cumulative flow to forecast multi-month FX levels** — that is exactly where the signal decays. Concretely:
- **A1 flow-momentum / L3 signal-engine:** size positions on detected net flow at daily-to-weekly horizons; the ~40 bp/$1bn daily impact is the calibration anchor for expected price consequence.
- **L2 regime-detector:** the intraday/rolling β variation (impact higher in thin liquidity, peaked 2001) is a direct template for a *liquidity-regime* gate — scale conviction up when liquidity is thin (impact larger) and down when markets are most active.
- **A4 mechanical / news handling:** treat the first-minute post-announcement order flow as mechanical noise to *exclude*, not signal — protects against false flow detection around 8:30am releases.

## Limitations & caveats
- **Interdealer** flow only — anonymous, no customer-segment identity. The authors explicitly note that customer-to-dealer flow (which Gravity's CEIC/portfolio-flow side proxies) may still carry the fundamental information that interdealer flow lacks. So the "no long-run link" result does not rule out a long-run link in *customer* flow.
- Two majors only (EUR/USD, USD/JPY); EM relevance (Gravity's core universe) must be assumed, not proven.
- Sample ends 2004 (pre-GFC, pre-algo-dominance) — impact magnitudes likely smaller today.
- Contemporaneous association ≠ tradable predictability out-of-sample; the paper is careful that low-frequency predictability "should be slight."

## Verdict
**Core.** This is one of the cleanest, largest-sample statements of *how much* FX price moves per unit of flow and *at which horizons the link survives* — the empirical backbone for setting Gravity's detection horizon and impact-sizing. The horizon-decay result is a design rule, not a footnote.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
