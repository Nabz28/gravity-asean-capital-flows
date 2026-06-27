---
title: "Do domestic investors have an edge? The trading experience of foreign investors in Korea"
authors: "Hyuk Choe, Bong-Chan Kho, René M. Stulz"
year: 2005
venue: "Review of Financial Studies 18(3), 795–829 (NBER WP 8073)"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, trade-price-comparison, price-impact-analysis, intraday-microstructure]
alpha: [A2, A3, L1, L5]
markets: [KOR]
relevance: 4
pdf: "research/papers/choe_2005_domestic_edge_foreign_korea.pdf"
tags: [gravity/lit]
---

# Choe, Kho & Stulz 2005 — Do Domestic Investors Have an Edge? (Korea)

> **One-line:** Trade-level KSE data (1996–98) show foreign investors are **systematically disadvantaged vs domestic individuals** — they pay **~0.144% more on buys and receive ~0.162% less on sells (round-trip ~0.306%)**, and they **sell *before* large positive abnormal returns and buy *before* large negative ones** while domestic individuals do the opposite — so the foreign informational handicap is trivial for buy-and-hold but a **306 bps/year drag at 10x turnover**, i.e. active foreign flow trades *against* short-lived private information held domestically.

## Citation
Choe, H., Kho, B.-C. & Stulz, R.M. (2005). "Do Domestic Investors Have an Edge? The Trading Experience of Foreign Investors in Korea." *Review of Financial Studies* 18(3), 795–829. (Earlier: NBER WP 8073, 2001.)

## The question
Are foreign investors informationally disadvantaged relative to domestic investors when trading individual stocks — i.e., do domestic investors have access to short-lived *private* information that foreigners lack? This tests the home-bias / asymmetric-information foundation used to explain contagion and volatile equity flows, in a market (Korea) where insider-trading enforcement is considered weak.

## Method & data
- **Data:** All KSE trades, **Dec 2, 1996 – Nov 30, 1998 (586 trading days)**, tagged by residence (domestic vs non-resident foreign) and type (individuals; securities/mutual/pension = "money managers"; banks/insurance/merchant = "banks"); up to **785 eligible stocks**. End-1998 ownership: foreigners **18%** of market cap, domestic banks 7.3%, money managers 6.3%, individuals 28.9%. Individuals do **77.43%** of gross sales value; foreigners just **5.9%**.
- **Methods:** (1) compare **volume-weighted trade prices** (B/A ratio = investor-class avg price ÷ stock's all-trade avg price) across classes, by trade size, equal- and value-weighted; (2) **event study around |abnormal return| ≥ 5%** days (market-model residual) — buy/sell proportions by class on the ±5 days; (3) **price-impact** study (intraday matched large trades; interday ±10-day on the 10 largest daily net-buy/sell imbalances per stock), using raw, mean-adjusted, and market-adjusted (excess-over-KOSPI) returns.

## Key findings (with numbers)
- **Foreigners trade at worse prices than domestic individuals**, concentrated in **medium and large trades**: foreign money managers buy at **+0.144%** vs individuals and sell at **−0.162%** — **round-trip ~0.306%**. Trivial for a buy-and-holder, but an active foreigner turning over 10x/yr underperforms by **~306 bps/yr**.
- **Disadvantage is largest in small/illiquid firms** (value-weighting kills the medium-trade gap) — explaining why foreigners hold large stocks (consistent with Choe-Kho-Stulz 1999).
- **vs domestic institutions, foreigners are roughly even** — only large trades show a residual foreign disadvantage; domestic *institutions* were under stress in this sample, so the edge is specifically a *domestic-individual* edge.
- **Anticipation (the sharpest result):** foreign investors are **significant net BUYERS before negative abnormal-return events and net SELLERS before positive ones** (wrong-footed); on the event day they buy after positive and sell after negative returns. Domestic individuals show the textbook informed pattern — buy proportion rises monotonically over the 5 pre-event days before good news, sell proportion falls.
- **Price impact / who profits:** permanent (10-day market-adjusted) impact is **insignificant for foreign institutions** (buy or sell) and **wrong-signed for domestic institutions**; only **domestic individuals'** imbalances have an information-consistent permanent impact — individual net-buy permanent effect **+0.172% (t 3.37)**, and they *gain* from both buys and sells. Matched large trades: **foreign institutions have a larger immediate price impact than domestic institutions** but no significant permanent (positive) impact — i.e., the market reads foreign trades as informative even though they aren't profitable.
- **No imitation value:** a stock shows a **negative** abnormal return the day *after* large foreign buying and a **positive** one after large foreign selling — front-running foreigners loses money.

## Mechanism
Residence proxies for access to *short-lived private information* in a lax-enforcement market: domestic individuals (some with insider/local information) trade ahead of large price moves; foreigners, who must trade through public information and at arm's length, are the natural counterparties and absorb adverse selection — paying up on buys, conceding on sells, and being positioned wrong into firm-specific news. The effect is short-lived (impounded within days), so it barely dents buy-and-hold returns but heavily taxes high-turnover foreign activity.

## -> Gravity application
A **cross-sectional + execution-realism reference** that sharpens A2 and disciplines L5/L4 cost assumptions for the Korea (and EM) node.
1. **A2 cross-sectional / counterparty edge (key use):** the systematic foreign disadvantage vs domestic individuals is a *persistent cross-sectional* asymmetry — Gravity's A2 market-neutral book in EM should recognize that detected foreign flow is, on average, the *less-informed* side on short-horizon firm-specific moves. Foreign buying ahead of negative events / selling ahead of positive events means raw foreign flow can be a **contrarian** signal at the single-stock, short-horizon level (opposite of the index/market-level momentum in the 1999 paper).
2. **L1 sign-and-horizon nuance:** reconcile with Choe-Kho-Stulz 1999 — foreign flow is *momentum at the market level* but *adversely-selected at the firm-specific-news level*. Gravity must separate market/flow-beta signals from stock-specific information events.
3. **L4/L5 transaction-cost realism:** the ~0.306% round-trip foreign disadvantage and the 306 bps/yr-at-10x-turnover figure are concrete **execution-cost / adverse-selection haircuts** to embed in Gravity's EM backtests; ignoring them inflates A1/A2 Sharpe. High turnover in EM single names is expensive for the flow-following side.
4. **A3 concentration:** foreign disadvantage shrinks in large/liquid stocks — Gravity should bias EM single-name expression toward large caps where the flow side is least penalized.

## Limitations & caveats
- Single market, **1996–98**, spanning the crisis when domestic *institutions* were stressed/politically constrained — the "edge" is cleanest vs individuals and may not generalize to normal regimes or other countries.
- Foreign nominee accounts could mislabel some domestic trades as foreign (acknowledged).
- The information edge is **short-lived and firm-specific**; it does *not* explain aggregate home bias and says nothing about long-horizon allocation alpha.
- Effects are small in absolute terms (sub-1% round-trip) — material only for active/high-turnover strategies; identification is associational (event windows), not a structural information model.

## Verdict
**Supporting (strong)** — the definitive evidence that the *foreign* side of EM equity flow is, at short horizons and firm-specific events, the **less-informed, adversely-selected** counterparty paying a measurable price penalty. For Gravity this delivers (a) a contrarian nuance to firm-level foreign-flow signals, (b) a hard ~0.3% round-trip cost/adverse-selection haircut for EM backtests, and (c) a large-cap concentration rule — a crucial counterweight to naive "follow the foreigner" momentum.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
