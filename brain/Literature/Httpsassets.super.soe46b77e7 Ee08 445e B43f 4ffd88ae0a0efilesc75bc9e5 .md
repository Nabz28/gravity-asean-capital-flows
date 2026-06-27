---
title: "ETF Arbitrage, Non-Fundamental Demand, and Return Predictability"
authors: "David C. Brown, Shaun William Davies, Matthew C. Ringgenberg"
year: 2021
venue: "Review of Finance (working-paper draft, Apr 2020)"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [theory-model, portfolio-sorts, panel-regression, factor-adjustment, long-short-backtest]
alpha: [A4, A2, A1, L1, L3]
markets: [USA]
relevance: 5
pdf: "research/papers/httpsassets.super.soe46b77e7-ee08-445e-b43f-4ffd88ae0a0efilesc75bc9e5-6673-438a-b108-97703f2773a9.pdf"
tags: [gravity/lit]
---

# Brown Davies Ringgenberg 2021 — ETF Flows Signal Non-Fundamental Demand
> **One-line:** ETF primary-market flows (creation/redemption) are a clean, *observable* proxy for non-fundamental demand: a long-low-flow / short-high-flow ETF portfolio earns 0.8%–2.0%/month (top vs bottom decile underperform by 1.8%/month), with annualized Sharpe 0.60 (1m) to 0.99 (6m), and the mispricing reverses in both the ETF *and its underlying assets*.

## Citation
Brown, D.C., Davies, S.W. & Ringgenberg, M.C. (2021). "ETF Arbitrage, Non-Fundamental Demand, and Return Predictability." *Review of Finance*. SSRN 2872414. JEL G12, G14.

## The question
Non-fundamental demand shocks move prices but are hard to *observe* (fundamental value is latent; volume and even mutual-fund flows are confounded by skill). Can ETF primary-market flows — creations/redemptions executed by authorized participants (APs) to enforce the law of one price between an ETF and its basket — serve as a clean, publicly observable signal of non-fundamental demand that predicts subsequent returns?

## Method & data
- **Theory:** a parsimonious ETF-market model (secondary markets for shares *and* basket; AP arbitrage in the primary market; passive management). Result: ETF flow ∆t reveals the latent non-fundamental demand shock; APs correct *relative* mispricing but not *fundamental* mispricing, so prices of both the ETF and its basket subsequently predictably revert.
- **Data:** Bloomberg daily ETF price, NAV, shares-out, volume; merged with CRSP (Lipper codes, returns, holdings). Sample **2007–2016**, **1,515 unique ETFs** (require ≥12 months; ≥$50m AUM — drops 27% of ETFs but <1% of mkt cap). A "mature" subsample requires active primary markets (≥half of trading days with creation/redemption); split into unleveraged vs leveraged.
- **Tests:** monthly univariate portfolio sorts (long smallest-flow, short largest-flow ETFs); multivariate panel regressions with fund/time controls and aggregate-MF-flow control; factor adjustment (FF3, Carhart, FF5, HXZ q-factor); investor-cost measures IRR and SGAR.

## Key findings (with numbers)
- Long-short (low minus high flow) earns **0.8%–2.0% per month** at the 1-month horizon; persists at 3- and 6-month horizons.
- Multivariate: top-decile-flow ETFs **underperform bottom-decile by 1.8%/month** (statistically significant), robust to risk adjustment and to controlling for aggregate mutual-fund flows.
- **Trading Sharpe ratios: 0.60 (1-month signal) and 0.99 (6-month signal)**, annualized; not driven by a few months.
- Predictability **strongest in leveraged ETFs and high-primary-activity ETFs** (volatile flows). Leveraged ETFs are 15% of mature obs but 33% of the top/bottom flow deciles.
- **No** predictability in passively-managed *index mutual-fund* flows -> the signal is specific to AP arbitrage, distinct from MF-flow information.
- Investor cost: in SPY, indirect mistiming costs are an order of magnitude larger than the explicit fee.

## Mechanism
At t=1 a latent non-fundamental demand shock pushes the ETF price away from NAV (a premium/discount). At t=2 APs arbitrage the relative mispricing — buy the cheap leg, sell the rich leg, then create/redeem shares — and this generates *observable* flow. Because AP arbitrage only fixes the ETF-vs-basket gap, not the underlying fundamental mispricing, both the ETF and the basket subsequently revert -> negative flow-return relation ("ice in the ocean": flow is the visible tip; reversal size depends on how non-fundamental the shock is).

## -> Gravity application
This is a near-blueprint for **A4 (mechanical flows) + A2 (cross-sectional L/S) + L1 (flow-sensor) + L3 (signal-engine)**. (1) Gravity's country-ETF universe (EWZ, EWW, EWM, EIDO, EPOL, EWY…) is exactly the primary-market-flow object: daily creation/redemption = a *publicly observable, non-discretionary* foreign-demand signal — detect, don't forecast. (2) Implement the paper's signal verbatim: rank country/sector ETFs by last-month primary-market flow, go long low-flow / short high-flow as a **market-neutral cross-section**, expecting reversal; Sharpe 0.6–1.0 is a realistic baseline. (3) The reversal propagates *into the underlying basket* — so detected ETF flow becomes a tradable signal on the local constituent stocks/index too (the "price consequence" Gravity is built to trade). (4) Use **premium/discount changes + flow**, not flow alone, and concentrate where flows are most volatile (leveraged / single-country EM ETFs) — that is where the edge is largest.

## Limitations & caveats
- US-listed ETFs, 2007–2016; single-country/EM ETFs exist in the universe but the paper does not isolate cross-border or FX P&L.
- Signal works best in leveraged/high-activity ETFs — for many EM single-country ETFs primary-market activity may be thin, weakening the signal.
- It is a *relative-value reversal* result; net-of-transaction-cost performance for hard-to-borrow short legs (EM ETFs) is not stress-tested.
- Flow can be correlated with fundamental over/under-reaction; the model concedes the non-fundamental fraction is not directly separable.

## Verdict
**Core.** The single most directly implementable flow->price-consequence strategy in this batch: an observable mechanical-flow sensor with a documented, factor-robust, positive-Sharpe long/short — the empirical template for Gravity's A4/A2 ETF leg.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
