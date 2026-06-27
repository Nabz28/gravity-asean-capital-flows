---
title: "Foreign institutional ownership and stock market liquidity: Evidence from Indonesia"
authors: "S. Ghon Rhee, Jianxin Wang"
year: 2009
venue: "Journal of Banking & Finance, 33(7), 1312-1324"
type: literature-note
category: "Country Microstructure Index"
methods: [Granger-causality, Fama-MacBeth-cross-sectional, panel, bid-ask-spread, depth, price-impact]
alpha: [A2, A3, L1, L3]
markets: [IDN]
relevance: 5
pdf: "research/papers/rhee_2009_foreign_institutional_liquidity.pdf"
tags: [gravity/lit]
---

# Rhee & Wang 2009 — Foreign Ownership & JSX Liquidity
> **One-line:** On the Jakarta Stock Exchange (2002-2007), a +10% rise in foreign institutional ownership *Granger-causes* worse liquidity next month — spread +~2%, depth -~3%, price-sensitivity +~4% — overturning the "foreigners add liquidity" story and giving Gravity a directly-estimated foreign-flow → price-impact transfer function for Indonesia.

## Citation
Rhee, S. G., & Wang, J. (2009). *Foreign institutional ownership and stock market liquidity: Evidence from Indonesia.* Journal of Banking & Finance, 33(7), 1312-1324. doi:10.1016/j.jbankfin.2009.01.008

## The question
Does the actual *level and change* of foreign institutional ownership Granger-cause better local-market liquidity in a heavily foreign-owned emerging market (Indonesia)? And separately, do foreign investors *prefer* liquid stocks (reverse causality)? Prior work tested only the liberalization date / openness ratio; this is the first paper to use stock-level foreign ownership as a direct, time-varying measure and to test causality in both directions.

## Method & data
- **Data:** JSX + KSEI (custodian) proprietary records. Daily scripless (free-float) holdings by investor type — foreign institutions (FINST), domestic financial institutions (DFIN), domestic non-financial corporations (DCORP) — plus daily best bid/ask, depth, high/low/close, volume. Sample **1 Jan 2002 - 31 Aug 2007**, monthly aggregation, **10,802 stock-month observations** (after trimming return/vol/turnover > 200%).
- **Three direct liquidity measures (Kyle 1985 spirit):** (1) proportional bid-ask spread S; (2) depth D = rupiah value at best quotes; (3) price sensitivity PS = daily volatility (ln high/low) per billion rupiah traded (AMIVEST-style). Log-transformed to tame skew/kurtosis.
- **Method:** monthly cross-sectional regressions, coefficients averaged Fama-MacBeth style with a modified (Cochrane 2001) standard error correcting for AR(1) in the coefficient series. Two lags of the dependent variable control for persistence. Squared ownership terms test non-linearity (Agarwal 2007); interaction terms FINST x {return, vol, turnover, size} capture indirect channels. Granger direction tested both ways. Robustness: total-shares vs free-float ownership measure; 2002-04 vs 2005-07 subperiods; joint inclusion of domestic owners.

## Key findings (with numbers)
- **Scale of foreign presence:** foreign institutions held ~**70% of free-float value** (79% of top-10 stocks; 72% of top size quintile) and **~41% of total market cap**; individuals held <5% of free-float. Indonesia is essentially an institutional, foreign-dominated tape — ideal for this test.
- **Liquidity *improved* over the window** anyway: top-quintile spread fell from 3.97% (2002) to **1.27% (2007)**; depth roughly tripled (Rp1.6bn → Rp5.4bn); price impact collapsed. So the raw "liberalization improves liquidity" correlation holds — but is *not* caused by foreigners.
- **Foreigners prefer liquid stocks (reverse causality):** a 10% rise in spread (4.1%→4.5%) → foreign ownership **-2.9%** next month; +10% depth → +1.9%; +10% price-sensitivity → -1.7%. Net purchase is driven almost entirely by lagged return (a +1% price move → +2.3% foreign net purchase of shares outstanding).
- **Foreign ownership → WORSE future liquidity (the headline):** standalone, a **+10% FINST** → spread **+2.38%**, depth **-8.48%**, price sensitivity **+11.34%** (all 1%). After adding the *positive* interaction channels (FINST x turnover reduces spread ~0.75%; FINST x size reduces spread ~1.17%), the **net** effect of +10% FINST is still spread **+1.94%**, depth **-3.11%**, PS **+4.00%** (Table 10 averages).
- **Domestic institutions are milder / mixed:** DFIN and DCORP impacts are roughly half (or positive) — DCORP actually *increases* depth and *reduces* price sensitivity. So the liquidity drag is specifically a *foreign*-institution effect, not a generic large-holder effect.
- **Subperiods:** negative impact strongest 2002-04 (when foreign ownership was *rising* hard); in 2005-07 (foreign ownership trending down) only the depth effect remains robust. Effect also *decays with firm size* — biggest liquidity damage in small/mid caps.

## Mechanism
Four (jointly operating) channels: (i) foreign institutions raise **information asymmetry** — perceived as better-informed, often take board seats, severing local informal information channels ("the company becomes foreign to local investors"); (ii) **large-trade volatility**; (iii) **reduced competition in liquidity supply** from dominant traders; (iv) **buy-and-hold inactivity** — high ownership + low turnover starves price discovery and concentrates the float. The net result: concentrated foreign ownership widens spreads and thins depth.

## -> Gravity application
This is a **rare, directly-estimated foreign-flow → microstructure transfer function for Indonesia** — the project's home market — and it feeds two layers concretely:
- **L1 flow-sensor / L3 signal-engine (A3 lead-lag, A2 cross-section):** the Granger result gives a calibrated next-month mapping — *detected* rising foreign ownership predicts widening spreads, falling depth, rising price-impact. We can use this to (a) **size positions to liquidity**: when our flow-sensor flags accelerating foreign accumulation in IDX small/mid caps, raise expected execution cost and price-impact, and tighten max position size; (b) build an **impact-cost overlay** in L4 execution that scales with the foreign-ownership level of each name (effect is monotone in FINST and worse for small caps).
- **A2 market-neutral cross-section:** because the liquidity drag is *concentrated in small/mid caps and absent in DCORP*, a long-liquid / short-illiquid or size-tilted neutral sleeve in IDX should account for the foreign-ownership-driven illiquidity premium rather than treating spread as exogenous.
- **Detection-not-forecast discipline:** the paper's clean causal direction (ownership → liquidity, not the reverse for trading) is exactly Gravity's rule — we *observe* the flow, then trade its mechanical price/liquidity consequence.

## Limitations & caveats
- Single market, single window (2002-08-07 cutoff, pre-GFC); the strong result is concentrated in the 2002-04 foreign-accumulation phase and weakens to depth-only in 2005-07 — i.e. the transfer function is **regime-dependent** and may not hold in outflow regimes.
- Monthly frequency: cannot capture intraday/weekly impact dynamics that L4 execution actually faces.
- Liquidity *improved* throughout despite the negative foreign effect — so the coefficient is a *partial* (ceteris paribus) effect, not a tradable directional return signal on its own.
- Economic mechanisms are inferred, not separately identified ("future research should explore the relative significance"); the alternative total-shares measure relies on the 2007 scripless ratio applied historically (acknowledged caveat).
- Says nothing about FX or bond flows — equity microstructure only.

## Verdict
**Core.** One of the few papers giving Gravity a numerically-calibrated, causally-clean foreign-flow → price-impact relationship *in Indonesia*. Even with the regime-dependence caveat, the magnitudes (spread +~2%, depth -~3%, PS +~4% per +10% foreign ownership, worse in small caps) are directly usable as an L1/L4 impact-cost and position-sizing overlay and as an A2/A3 cross-sectional input. The home-market relevance plus hard coefficients make it a foundation reference.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
