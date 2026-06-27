---
title: "Just How Much Do Individual Investors Lose by Trading?"
authors: "Brad M. Barber, Yi-Tsung Lee, Yu-Jane Liu, Terrance Odean"
year: 2009
venue: "Review of Financial Studies, 22(2), 609–632"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [portfolio-mimicking, four-factor-alpha, event-study-CAR, Newey-West, limit-order-classification]
alpha: [A2, A3, L1, L3]
markets: [TWN]
relevance: 4
pdf: "research/papers/barber_2009_individual_losses.pdf"
tags: [gravity/lit]
---

# Barber 2009 — Just How Much Do Individuals Lose by Trading?

> **One-line:** In Taiwan, individuals' aggregate portfolio loses 3.8pp/yr (≈2.2% of GDP) to institutions; foreigners are the single most profitable and most aggressive group (68.4% aggressive), capturing ~46% of all institutional profit — direct evidence that foreign cross-border flow systematically wins.

## Citation
Barber, B.M., Lee, Y-T., Liu, Y-J., Odean, T. (2009). "Just How Much Do Individual Investors Lose by Trading?" *Review of Financial Studies* 22(2):609–632. Same complete TSE dataset as the 2004 day-trader paper.

## The question
How large, in aggregate dollars and abnormal return, are individual investors' trading losses — and to whom do they accrue? Can the losses be attributed to aggressive vs passive orders, and which investor type (corporations, dealers, foreigners, mutual funds) is the winner?

## Method & data
- **Data:** entire transaction + underlying-order book + trader identity, TSE, Jan 1995–Dec 1999 (1,397 trading days). ~3.9mn individuals, 24,000 corporations, 83 dealers, ~1,600 foreigners, 289 mutual funds. Turnover ~300%/yr (vs NYSE ~97%).
- **Mimicking portfolios:** for each investor group, build buy-portfolio and sell-portfolio from *net* daily trades by stock; mark to market over horizons of 1, 10, 25, 140 trading days. Daily **dollar profit** = value of buy portfolio × (buy-portfolio return − market return) minus analogous sell term. Dollar profits sum to exactly zero across groups (clean accounting of wealth transfer).
- **Robustness:** monthly **four-factor (Fama-French + momentum) alphas** on buy/sell/buy-less-sell portfolios; market-timing decomposition via CAPM long/short; Newey-West (6-day lag) SEs; CARs in event time.
- **Order classification:** aggressive limit buy = price ≥ last unfilled best ask; aggressive sell = price ≤ last unfilled best bid (analogous passive). 90% classifiable; **64% of all executed trades are aggressive.**

## Key findings (with numbers)
- **Aggregate individual loss = $NT 935bn (≈$US 32bn) over 1995–99, ≈$NT 187bn/yr**, = **2.2% of Taiwan GDP** / 2.8% of personal income / **−3.8pp/yr** on the aggregate individual portfolio.
- Loss decomposition: trading losses $NT 249bn (27%), commissions $NT 302bn (32%), transaction taxes $NT 319bn (34%), market-timing $NT 65bn (7%).
- **Institutions gain +1.5pp/yr** net of commissions+taxes (mean $NT 126.3mn/day, t=3.58). Each institution type profits.
- **Foreigners are the standout:** garner **46.2%** of institutional trading+market-timing profit; net daily profit **$NT 75.5mn (t=3.90)** — the largest of any group; the most **aggressive** group (**68.4%** aggressive vs 64.9% individuals, 52.2% corporations). Their profits represent an unambiguous wealth transfer from Taiwanese individuals to foreigners.
- **Horizon dynamics (Table 4):** individual loss grows from $NT 35.3mn/day (1d, t=−13.42) to $NT 178.7mn/day (140d). Institutional gains asymptote at ~6 months (140d), CAR of net-bought-less-net-sold ≈ **4pp at 140d** (Fig 1B).
- **Aggressive vs passive (key):** virtually ALL individual losses come from **aggressive** orders (e.g. 1d: individuals −$NT 100.9mn aggressive vs +$NT 71.5mn passive). Institutions profit from BOTH; institutional aggressive profit *grows* with horizon (information), passive profit realized fast (liquidity provision). Foreigners' 140d aggressive profit $NT 54.2mn (t=3.60).
- Monthly buy-sell alpha: 10.97%/mo at 1d (t=19.92) decaying to 0.76%/mo at 140d (t=5.77); risk/style adjustment barely changes results.
- Foreigners increase positions before positive earnings surprises (cites Seasholes 2000) — informed cross-border flow.

## Mechanism
Two channels. (1) **Information:** institutions (esp. foreigners) place aggressive orders ahead of fundamentals; price impact is permanent and grows over weeks/months as information diffuses. (2) **Liquidity provision:** institutions' passive orders earn a quick, sustained premium supplying liquidity to overconfident, uninformed individual aggressive flow. Individuals demand liquidity (aggressive) precisely when uninformed → systematic loss. Overconfidence + gambling motive (turnover fell ~25% after the 2002 legal lottery, lottery dummy β=−5.62, t=−3.69) sustains the loss-making churn.

## -> Gravity application
- **A3 + L1 core validation:** this is among the cleanest micro-level proofs of Gravity's central premise — *foreign cross-border flow systematically precedes and captures price moves*. Foreigners' aggressive trades earn growing abnormal returns over 1→140 days; that 1-to-6-month build-up is exactly the price-consequence window Gravity's A1 flow-momentum and A3 spillover signals trade.
- **Horizon calibration for L4:** gains asymptote at ~140 trading days (6mo). Use as a prior for holding-period / signal-decay in the portfolio layer — flow alpha is not instantaneous, it accrues over weeks.
- **L1 flow-sign interpretation:** "net-bought-by-foreigners − net-sold" beating by ~4pp over 6mo is the *return* signature Gravity should expect when its sensor correctly flags foreign inflow into a country/name; gives a target effect size for backtest plausibility (L5).
- **A2 / counterparty prior:** confirms domestic-individual flow is the losing, uninformed side — so in a long/short market-neutral book, lean with detected foreign-institutional flow, against retail-aggressive flow.
- **Cost realism (L4):** institutions net only +1.5pp/yr after 14.25bp commission + 30bp tax; Gravity must keep turnover/costs disciplined or the detected-flow edge evaporates.

## Limitations & caveats
- One market (Taiwan), 1995–99, extreme turnover and a unique tax/commission regime — magnitudes (3.8pp, 2.2% GDP) are Taiwan-specific, not directly portable to IDX/other Gravity countries.
- "Foreigners win" is an *aggregate group* result; it does not tell you which *individual* foreign flows are informed, nor give a tradeable real-time signal (foreigners here are identified ex post in the exchange data, not via Gravity's external macro/FX detectors).
- Sample spans the Asian crisis — results may be partly crisis-period specific (though robust across the five years).
- Wealth-transfer framing assumes foreigners' edge is information; cannot fully rule out compensation for risk-bearing/liquidity.

## Verdict
**Core (supporting evidence tier).** One of the strongest empirical anchors for Gravity's thesis that foreign cross-border flow is informed and its price consequence is exploitable over weeks-to-months. Directly informs A3/L1 and horizon calibration. Caveat: it's a microstructure ex-post-identity study in one market, so it validates the *premise* rather than providing Gravity's *signal* — keep it as a foundational citation, not a strategy template.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
