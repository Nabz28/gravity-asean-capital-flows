---
title: "Do foreign investors destabilize stock markets? The Korean experience in 1997"
authors: "Hyuk Choe, Bong-Chan Kho, René M. Stulz"
year: 1999
venue: "Journal of Financial Economics 54, 227–264"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [event-study, order-imbalance-regression, herding-measure-LSV, intraday-microstructure]
alpha: [A1, A3, L1, L3, L5]
markets: [KOR]
relevance: 5
pdf: "research/papers/choe_1999_foreign_destabilize_korea.pdf"
tags: [gravity/lit]
---

# Choe, Kho & Stulz 1999 — Do Foreign Investors Destabilize? (Korea 1997)

> **One-line:** Using trade-level KSE data (414 stocks, Dec-1996–Dec-1997) the canonical result is that foreign investors **are** positive-feedback traders and herd *enormously* (daily LSV herding up to **20.6%** vs Wermers' 4.1% max for US funds), yet they are **NOT destabilizing**: a large foreign buy's price impact is permanent within ~5 minutes and large foreign *sells* are followed by **reversals, not continuations** (crisis: −1.03% event return, +0.21% next interval) — because domestic individuals are the dominant counterparty and price-setters.

## Citation
Choe, H., Kho, B.-C. & Stulz, R.M. (1999). "Do foreign investors destabilize stock markets? The Korean experience in 1997." *Journal of Financial Economics* 54, 227–264.

## The question
During the 1997 Asian crisis, politicians and academics blamed foreign investors for destabilizing EM equity markets via positive-feedback trading and herding. Do trade-level data support this? Specifically: (a) Are foreign investors positive-feedback (momentum) traders? (b) Do they herd? (c) Crucially, do their trades *destabilize* prices — i.e., do large foreign imbalances cause price continuations/overshooting rather than permanent, information-based moves?

## Method & data
- **Data:** Every trade on the Korea Stock Exchange, **Dec 2, 1996 – Dec 27, 1997**, with each order tagged by investor type — **Korean individuals, Korean institutions, foreign investors** (47 countries, 14 investor types ⇒ 658 foreign classes) — plus daily foreign-ownership. Sample = **414 common stocks** (of ~760), excluding firms at the 20% foreign ceiling or thinly traded. Period split at **Oct 1, 1997** into pre-crisis vs crisis. A dollar in the KSE index on Oct-1-1997 was worth **35 cents** by year-end.
- **"Price-setting" trades:** because the data identify which side initiated, they isolate the aggressive (information-motivated) order — no tick-test needed.
- **Methods:** (1) order-imbalance means conditioned on lagged/contemporaneous/lead market and stock returns; (2) panel regressions of order imbalance on lagged stock-return residual, market return, and FX-return residual; (3) **LSV / Wermers herding measures** at a daily horizon, sorted by size and prior-week return; (4) two **event studies** — intraday (46 five-minute bins, ±5 intervals around the 5 largest |imbalances| per stock) and interday (±5 days around the 5 largest daily |imbalances|), with raw, mean-adjusted, and market-adjusted returns.

## Key findings (with numbers)
- **Positive-feedback / momentum (pre-crisis):** foreign order imbalance rises monotonically with prior-day stock excess return; the P5−P1 (best−worst prior-day quintile) foreign imbalance = **+1.400 (t 6.72)**. Lagged stock-return residual and lagged market return both load positively in the regression — foreigners chase both. **In the crisis the market-return effect vanishes** (foreigners net-sell every quintile).
- **Foreign imbalances are dwarfed by domestic individuals.** Contemporaneous individual imbalance swings **+5.00 / −4.13** with market up/down vs foreigners' tiny **+0.22 / −0.17** — Korean individuals are the price-setters and the counterparty.
- **No FX feedback:** the FX-return residual is insignificant for foreign trading throughout — foreigners did *not* trade Korean equities off won moves.
- **Massive herding pre-crisis:** LSV daily herding measures uniformly exceed Wermers' (1998) US-mutual-fund max of **4.10%**, peaking at **20.6%** (5× the US figure), strongest in **large stocks** and high-prior-return stocks; herding collapses to insignificance for small stocks during the crisis but persists for large winners. 14 of 16 reporting countries were net sellers over the sample (consistent with cross-country herding).
- **NOT destabilizing (the headline):** intraday, a large foreign *buy* has a large contemporaneous return + one more positive 5-min interval, then nothing — **permanent, fast price discovery**. Large foreign *sells* are **partially reversed** over the next ~25 min; pre-crisis, sell days even have *positive* market-adjusted returns (because they coincide with heavy domestic-individual buying). Crisis: net-sell event return **−1.027%** followed by **+0.209%** (cf. US block-sale benchmark −1.23% then +0.28%). Interday: pre-crisis foreign buys followed by 3-day reversal; crisis foreign selling follows *prior* negative returns and is **not** followed by significant further declines. "No convincing evidence that foreign investors played a destabilizing role."

## Mechanism
Positive-feedback trading and herding are necessary-but-not-sufficient for destabilization. If foreign trades carry *information* or change risk premia, their price impact is permanent and stabilizing, not overshooting. The data show foreign buys impound information instantly (permanent), foreign sells reverse (transitory/liquidity), and domestic individuals — far larger price-setters — absorb the flow. The deeper point: equities self-stabilize because prices fall to fair value on bad public news *without* trade, removing the incentive to dump (unlike bank loans, which must be repaid in full and trigger runs) — so equity-market opening is safer than creditor financing.

## -> Gravity application
**Core foundational evidence** for the *price-consequence* logic of foreign equity flow (A1/A3) and a direct caution for L3 signal construction.
1. **A1 flow-momentum, sign and horizon (key use):** foreign flow is genuinely momentum/positive-feedback *and herds*, so detected foreign buying clusters and persists — exploitable as A1. **But the price impact of a buy is permanent and impounded within minutes**: the alpha is in *detecting* the herd early, not in expecting post-event continuation. This calibrates Gravity's signal horizon (intraday-to-daily, fast decay).
2. **L3 asymmetry rule:** buys ≠ sells. Foreign *sells* mean-revert (liquidity-driven, absorbed by domestics); foreign *buys* are permanent (information). Gravity must sign-condition the flow→price transfer function — do not symmetrize.
3. **L1 counterparty awareness:** the dominant price-setter is the *domestic individual*, not the foreigner. A pure "foreign-flow" sensor will mis-size impact unless it accounts for who absorbs the flow — flow impact depends on counterparty elasticity (links to inelastic-markets logic).
4. **A3 spillover/herding:** 658-class herding up to 20.6% in large stocks is a structural reason cross-border flows co-move — supports A3 lead-lag/spillover modeling and concentration in large, foreign-held names.
5. **L5 validation discipline:** herding + momentum do NOT imply destabilization — a vital robustness lesson. Gravity's backtests must not infer a tradable "overshoot" signal from the mere presence of foreign herding; test for actual continuation vs reversal (here: reversal on sells).

## Limitations & caveats
- Single market, single 13-month window dominated by one extreme crisis — external validity to calmer regimes and other countries is limited.
- Foreign trades may be domestic investors using foreign nominee accounts (acknowledged); "destabilizing" is operationalized narrowly as post-event price continuation/volatility, not broader systemic/FX channels (the crisis itself was a debt/FX run).
- Crisis subsample is short (Oct–Dec 1997), reducing power; some herding decline in the crisis may be illiquidity, not behavior.
- Equity-only — says nothing about the bond/bank-funding channel that actually drove the 1997 won collapse (see BIS44/BIS73 notes).

## Verdict
**Core** — the seminal trade-level study establishing that foreign equity flow is momentum-driven and herds heavily yet impounds information fast and does not overshoot. For Gravity it pins down three build-critical facts: A1 foreign-flow momentum is real but fast-decaying (detect early), the flow→price map is **sign-asymmetric** (buys permanent, sells reverting), and impact hinges on the domestic-individual counterparty — plus an L5 warning that herding ≠ destabilization. Detect the herd, trade the permanent buy-impact, fade the reverting sell.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
