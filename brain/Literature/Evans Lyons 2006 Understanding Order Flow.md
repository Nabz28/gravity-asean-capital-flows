---
title: "Understanding Order Flow"
authors: "Martin D. D. Evans, Richard K. Lyons"
year: 2006
venue: "International Journal of Finance & Economics, 11(1): 3-23 (working draft Oct 2005)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [structural-microstructure-model, calibration, simulation, OLS, forecasting-regression, variance-decomposition]
alpha: [A1, A2, A3, L1, L3, L5]
markets: [USA, EUR, global]
relevance: 4
pdf: "research/papers/evans_lyons_2006_understanding_order_flow.pdf"
tags: [gravity/lit]
---

# Evans & Lyons 2006 — Understanding Order Flow

> **One-line:** Disaggregated **customer** order flow *forecasts* future FX returns — six Citibank end-user flow segments jointly explain **~19% of next-month excess returns** (vs 2-4% for interest differentials), and **about one-third of that forecasting power comes from flow's ability to forecast future flow**; crucially, segment coefficients have **no structural price-impact interpretation** because flows are cross-correlated and the price-driving variable is *interdealer* not *customer* flow.

## Citation
Evans, M. D. D. & Lyons, R. K. (2006). "Understanding Order Flow." *International Journal of Finance & Economics*, 11(1): 3-23. (Analyzed from Oct 2005 working draft.)

## The question
End-user FX flow is heterogeneous (corporations vs hedge funds vs mutual funds). Three puzzles: (1) price impact per dollar differs sharply across segments; (2) segments thought to be "liquidity-motivated" nonetheless *forecast* returns; (3) why does flow forecast returns one month ahead at all? Can one model where order flow gives dealers *timely but imperfect* information about a slowly-revealed macro state reproduce all three — and what does it imply for naively regressing returns on segment flows?

## Method & data
- **Model:** dealers quote `st = (1−b)·Ed_t·Σ b^i·f_{t+i}` (present value of fundamentals on *common dealer information*). Fundamentals follow a random walk with two shocks: `ut` (public, immediate) and **`vt` (private, revealed only with a 2-month macro-announcement lag)**. Dealers learn `vt` early from **aggregate customer order flow `xt = xs + xl + xt` (short-term investor + long-term investor + trade-based)**. Equilibrium depreciation: `st+1 = ut+1 + λvt + (1−λ)vt-1 + ψεt − ψεt-1`, where **λ = speed dealers learn fundamentals from flow** (0=only via announcements; 1=fully from flow).
- **Calibration:** baseline σ²v=2, σ²u=0.01, σ²ε=10; λ ranges 0.13-0.57, ψ ≈ 0.17-0.22. λ rises when customers are more **forward-looking** (long-term investors make flow more informative than short-term).
- **Data:** **Citibank customer order flow, USD/EUR, Apr 1993–Jun 1999 (~1,682 trading days, ~6 years)**. Citi share ~10-15% (largest). Six segments: {Corporate, Hedge, Investor} × {US, Non-US}. Compared against 10,000-month model simulations.

## Key findings (with numbers)
- **Customer flow forecasts returns — strongly.** Six segments jointly explain **R² ≈ 19% of next-month (t+1) excess returns** from month t-1 flow — "an order of magnitude above" the 2-4% from interest differentials. (Simulated counterpart R² ≈ 0.25.)
- **Aggregate flow has ~zero forecasting power; only the *components* forecast.** In simulation, aggregate `xt` forecasting R² ≈ 0.000; disaggregated components R² ≈ 0.25. Aggregation *destroys* the information advantage. (This is the deepest result.)
- **One-third / two-thirds split:** ~1/3 of flow's one-month-ahead forecasting power comes from flow forecasting *future flow*; the remaining ~2/3 applies to price components unrelated to future flow (dealer learning about already-realized but not-yet-common-knowledge fundamentals).
- **Contemporaneous R² rises with horizon:** six-segment return-regression R² = **8% (1 day) → 19.5% (1 week) → 30% (1 month)** — because idiosyncratic Citibank noise washes out as horizon lengthens, so flow better proxies the market-wide information flow. Daily inter-segment correlations are low (~0); monthly correlations range −0.95 to +0.95.
- **Negative coefficients are real and non-paradoxical:** some segments (e.g. Hedge-US, Corporate) carry *negative* coefficients in contemporaneous return regressions even while *positively* correlated with fundamentals — an artifact of cross-segment correlation, not "dealers think these buyers signal overvaluation."
- **Price impact is ~5x larger for interdealer than customer flow:** EL2002 interdealer R² ≈ 60% vs these customer-flow R²s of 8-30% — customer flow only affects price once inferred from interdealer flow.

## Mechanism
Information aggregation is **not instantaneous**. Customer orders carry private signals about a fundamental shock `vt` that the macro statistical agencies only reveal 2 months later. Forward-looking investors act on their signals; aggregating their orders cancels idiosyncratic noise so *aggregate* customer flow is informative — but dealers only price it after it surfaces in interdealer flow. Because λ<1, dealers are still digesting *past* shocks (vt-1) too, so flow correlates with both current and lagged information → flow forecasts returns. The forecastability is a feature of *slow market-wide learning*, not dealer irrationality. Backward-looking flow arises because forward-looking investors know aggregation is slow.

## -> Gravity application
This is the **bridge from "flow has contemporaneous price impact" (EL2002) to "flow forecasts the price consequence" — directly underwriting A1 flow-momentum and warning how to model flow data.** Primary source for L1/L3.
1. **A1/A3 the price consequence is forecastable, not just contemporaneous:** EL2002 showed flow→price same-period; EL2006 shows **disaggregated flow predicts next-month returns (R²≈19%)**. This is the empirical license for Gravity to *hold* a position after detecting flow — the consequence plays out over weeks because market-wide learning is slow (λ<1). The ~1/3 (flow forecasts flow) + ~2/3 (slow fundamental learning) decomposition tells Gravity *why* the hold works.
2. **L1 sensor design — DISAGGREGATE, never aggregate:** the headline lesson. Aggregate flow has ~0 forecasting power; the *components* carry it. Gravity should keep cross-border flow split by investor type / asset / source (equity vs bond, real-money vs leveraged) and feed segments jointly — collapsing them to one net number throws away exactly the predictive signal.
3. **A2 cross-sectional caution — coefficients are NOT price-impact:** the negative-coefficient result means Gravity must **never** read a single regression coefficient on one flow segment as that segment's structural price impact when segments are correlated. For A2 market-neutral cross-sectional bets, this mandates joint/orthogonalized treatment of flow regressors, not univariate sorts.
4. **Customer-flow vs market-flow gap:** EL2006 quantifies that a single dealer's customer flow (like Gravity's partial cross-border proxies) is a *noisy fraction* of the market-wide flow that drives price — so calibrate expected impact down and lean on cross-sectional breadth/horizon to recover signal (idiosyncratic noise fades with horizon).

## Limitations & caveats
- **Single bank (Citibank), one currency pair (USD/EUR), 1993-99.** Citi flow is one sample of market-wide flow with idiosyncratic noise — explicitly not the price-driving interdealer flow.
- **No structural price-impact coefficient delivered** — by design. The paper's whole point is that these regressions are reduced forms; it gives forecasting R², not a tradable elasticity.
- Model has a single private shock `vt` with a rigid 2-month announcement lag — a stylized representation of macro-data release timing; real release calendars are heterogeneous.
- 19% forecasting R² is *in-sample* on overlapping monthly windows (MA(h-1)-corrected SEs) — overlapping-observation and small-effective-N concerns apply; not a live OOS trading result.

## Verdict
**Core (supporting the A1 forecasting case).** Essential companion to EL2002: it extends the flow→price result to **flow forecasts future returns**, supplies the ~19% one-month R², and delivers two design rules Gravity must obey — *disaggregate flow* and *never treat correlated-segment coefficients as price impact*. Slightly below EL2002 in centrality only because it yields no single tradable elasticity, but it is the key reference for why and how Gravity holds flow-driven positions over weeks.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
