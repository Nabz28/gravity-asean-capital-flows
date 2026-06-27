---
title: "Order Flow and Exchange Rate Dynamics"
authors: "Martin D. D. Evans, Richard K. Lyons"
year: 2002
venue: "Journal of Political Economy, 110(1): 170-180 (this draft: NBER/working version, Dec 1999)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [OLS, time-series-regression, portfolio-shifts-model, microstructure, causality-decomposition, out-of-sample-forecast]
alpha: [A1, A3, L1, L3, L5]
markets: [USA, DEU, JPN, global]
relevance: 5
pdf: "research/papers/evans_lyons_2002_order_flow_exchange_rate_dynamics.pdf"
tags: [gravity/lit]
---

# Evans & Lyons 2002 — Order Flow and Exchange Rate Dynamics

> **One-line:** Signed interdealer **order flow explains 64% of daily DM/$ and 45% of daily ¥/$ exchange-rate changes** (t-stats >5) where macro fundamentals explain <1% — and **$1 billion of net dollar purchases moves the DM price of the dollar by ~0.5%** (coefficient 2.1, average trade $3.9m). This is the founding empirical proof that flow *is* the proximate driver of price, the keystone of Gravity's entire "detect flow, trade the consequence" thesis.

## Citation
Evans, M. D. D. & Lyons, R. K. (2002). "Order Flow and Exchange Rate Dynamics." *Journal of Political Economy*, 110(1): 170-180. (Analyzed from the Dec 1999 full working draft.)

## The question
Macro exchange-rate models since Meese-Rogoff (1983) are empirical failures: monthly R² ≈ 0, out-forecast by a random walk. Can a *microstructure* variable — **order flow** (net signed buyer-vs-seller-initiated interdealer trades) — explain nominal exchange rates where interest rates, money supplies and trade balances cannot? And does causality run from flow → price, or is it just simultaneity?

## Method & data
- **Portfolio Shifts model:** a 3-round dealer trading model. Public portfolio shifts arrive as customer orders (round 1, not publicly observed), dealers share inventory risk via interdealer trading (round 2, observable order flow ∆x), then the public re-absorbs at a price that must move because demand is **less than perfectly elastic**. Yields the estimating equation:
  - `∆pt = β1·∆(it − it*) + β2·∆xt + ηt`
  - where ∆xt = (# buyer-initiated − # seller-initiated interdealer trades, in thousands), ∆(it−it*) = change in overnight interest differential.
- **Data:** tick-by-tick transactions for **DM/$ and ¥/$** from the **Reuters Dealing 2000-1** interdealer system (>90% of direct interdealer volume), 4 pm-to-4 pm GMT daily, **May 1–Aug 31, 1996 = 89 trading days**. ~1 million trades/day. Trades pre-signed by a bought/sold indicator (no noisy sign algorithm needed). This is the *whole interbank market*, not a single dealer — first of its kind.
- Estimation: OLS, White-corrected SEs for DM (heteroskedasticity).

## Key findings (with numbers)
- **In-sample fit:** DM equation **R² = 0.64**, Yen **R² = 0.45**. Order-flow coefficient β2 = **2.10 (SE 0.20)** for DM and **2.90 (SE 0.46)** for Yen — both t > 5, correctly signed (net $ buying → $ appreciation).
- **Magnitude:** coefficient 2.1 → 1,000 more $ purchases than sales lifts DM/$ by 2.1%. At avg trade $3.9m, **$1bn net dollar purchases → DM price of dollar up 0.54%** (≈ 0.8 pfennig). Squares with single-dealer estimate of Lyons (1995) of ~1 pfennig per $1bn.
- **Macro alone is near-useless:** regressing ∆p on the interest differential alone gives **R² < 1%** with insignificant coefficients. Interest differential only significant in the Yen equation, and only once order flow is included.
- **No mean reversion in interdealer flow** — cumulative ∆x is persistent (Figure 1), unlike customer flow which round-trips. This is *why* a transaction-level variable explains daily/4-month moves (the "hot potato" passing of inventory).
- **Causality runs flow → price (Pressure hypothesis), not reverse.** Lagged order flow ∆xt-1 insignificant; lagged price change ∆pt-1 insignificant (rules out positive-feedback trading). Bias analysis: for feedback trading to generate the result, common-knowledge news would have to be **1-2 orders of magnitude** more important than order-flow news (φ > 10) — judged implausible.
- **Out-of-sample:** Portfolio Shifts model beats random walk with **RMSE 30-40% lower** at 1-day to 2-week horizons (1-day DM RMSE 0.29 vs RW 0.44). (Uses realized future forcing variables, à la Meese-Rogoff; not significant at weekly horizon due to the tiny 89-day sample.)

## Mechanism
Order flow conveys information that is **not common knowledge** — shifts in the public's demand for foreign-currency assets (changing risk tolerance, hedging, expectations of future fundamentals). Dealers learn this demand shift only by observing interdealer order flow, then quote prices reflecting it. Because asset demand is **inelastic**, the absorbed portfolio shift *requires* a permanent price move to clear. Flow plays a dual role: direct market-clearing pressure **plus** belief-updating. This is distinct from the old "flow approach" (which had no information aggregation) and from Walrasian auctioneer clearing (where price adjusts before any trade).

## -> Gravity application
This is the **single most load-bearing theoretical/empirical anchor for Gravity's core rule "detect flow, never forecast it."** It is a direct primary source for L1 (flow sensor) and the A1/A3 alpha logic.
1. **L1 flow-sensor — the founding result:** Gravity is built on the premise that observable cross-border flow has a measurable, persistent price consequence. EL2002 proves that signed flow explains 45-64% of daily FX returns where macro explains ~0%. Any Gravity sensor that signs cross-border buying/selling pressure (FX order proxies, equity/bond net foreign purchases) inherits this empirical mandate.
2. **A1 flow-momentum sizing anchor:** the **~0.5% per $1bn** elasticity (and the linear, symmetric, **non-mean-reverting** price impact) is a concrete order-of-magnitude for translating a *detected* flow into an expected price move. The persistence of cumulative interdealer flow is exactly what makes a flow-momentum hold viable rather than a quick fade.
3. **Causality discipline for L5 validation:** EL2002's bias/causality taxonomy (Anticipation / Pressure / Feedback) is the template for proving Gravity is detecting flow→price (Pressure) and not feedback-trading on its own signal. Gravity's validation layer should replicate the lagged-flow / lagged-return null tests.
4. **Detect, don't forecast:** EL2002's enduring lesson — flow is the *proximate* cause; its underlying driver (what drives the portfolio shift) is hard to forecast. Gravity sides with EL2002: measure the flow as it happens, trade the mechanical consequence, leave the "what drives flow" question open.

## Limitations & caveats
- **Interdealer flow ≠ the original customer/cross-border flow.** EL2002 measures the *interdealer* hot-potato, which is observable and persistent precisely because it is a noisy amplification of the underlying customer order. Gravity's cross-border flow proxies are closer to the (round-tripping) customer flow — the mapping is not 1:1 (a point EL themselves and the 2006 sequel stress).
- **Tiny sample:** 89 trading days, 1996, two majors only. The 0.5%/\$1bn coefficient is regime- and liquidity-specific; do **not** extrapolate the exact number to EM, to 2020s liquidity, or to equity/bond flows.
- Out-of-sample test uses *realized* future order flow (it is not a true ex-ante forecast) — it shows order flow is contemporaneously informative, not that flow itself is predictable.
- "What drives order flow?" is explicitly left unanswered — consistent with Gravity's stance but means EL2002 gives no signal generation, only the price-consequence link.

## Verdict
**Core.** The foundational citation for the entire Gravity feasibility argument: it is the canonical empirical proof that signed flow is the proximate driver of FX prices, with a clean magnitude (≈0.5%/\$1bn), a high R² (45-64%), and a rigorous causality defense. Every Gravity document that justifies "detect flow → trade the price consequence" should cite this first.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
