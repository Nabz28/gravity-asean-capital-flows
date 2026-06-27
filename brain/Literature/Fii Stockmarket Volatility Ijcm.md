---
title: "Foreign Institutional Investment, Stock Market, and Volatility: Recent Evidence from India"
authors: "Sayantan Bandhu Majumder, Ranjanendra Narayan Nag"
year: 2013
venue: "Indian Journal of Finance, July 2013, pp. 23-31"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [AR1-GARCH, mean-spillover, variance-spillover, Granger-causality, PP-KPSS-unit-root]
alpha: [A1, A3, L1, L3]
markets: [IND]
relevance: 4
pdf: "research/papers/fii_stockmarket_volatility_ijcm.pdf"
tags: [gravity/lit]
---

# Majumder & Nag 2013 — FII Flows, Returns & Volatility Spillover (India, GARCH)
> **One-line:** On 1,005 daily obs (Jan-2008→Feb-2012), lagged BSE return drives both the *level* and *volatility* of FII flow (return→flow mean-spillover coef .0082, t=13.1; return→flow-vol coef .000011, t=3.4) while flow has **no** significant effect on stock-return volatility — flows chase returns, not the other way round, which is exactly Gravity's "detect flow, never forecast it" thesis empirically confirmed.

## Citation
Majumder, S. B. & Nag, R. N. (2013). "Foreign Institutional Investment, Stock Market, and Volatility: Recent Evidence from India." *Indian Journal of Finance*, July 2013, 23-31. JEL: C58, G01, G23.

## The question
After the GFC, what is the *direction* of information transmission between FII equity flows and BSE Sensex returns in India — do returns drive flows, do flows drive returns, and which drives the other's *volatility*? Tested separately for daily-close, intraday (close→open), and overnight (open→open) returns.

## Method & data
- **Data:** daily, Jan-2008 to Feb-2012, 1,005 obs. FII net equity flow scaled by previous-day market cap → **RFIIN = FIIN_t / MCAP_{t-1}** (a clean normalized flow intensity). Returns: DRETURN=log(close_t/close_{t-1}), IRETURN=log(close_t/open_t) intraday, ORETURN=log(open_t/close_{t-1}) overnight.
- **Method:** **AR(1)-GARCH(1,1)** bivariate spillover system. Model-1: RFIIN mean & variance depend on lagged return (β3 tests return→flow-vol spillover). Model-2: return mean & variance depend on lagged RFIIN (tests flow→return-vol). Stationarity via PP and KPSS (both confirm stationary); ARCH-LM confirms no neglected ARCH; robust t-values for non-normal residuals.

## Key findings (with numbers)
- **Daily close (Table 2):** lagged DRETURN is significant and **positive** in BOTH the RFIIN mean (a2 = .0082, t=13.11) and the RFIIN variance (b3 = .000011, t=3.39). Joint test α2=b3=0 rejected (F=101.09, sig 1%). → higher prior-day return raises both the *amount* and the *volatility* of FII flow.
- **Reverse direction:** lagged RFIIN is **insignificant** in both the mean and variance of daily return (joint F=0.593, ns). → no flow→return spillover at daily-close frequency. Supports "positive feedback / return-chasing."
- **Intraday (Table 3):** **bidirectional mean spillover** — IRETURN→RFIIN mean (a2=.0067, t=8.24) and variance (b3=.000026, t=4.15) both significant; AND RFIIN→IRETURN mean significant & positive (a2=2.5135, t=2.15). Linkages strongest during trading hours.
- **Overnight (Table 4):** mean spillover bidirectional but **RFIIN→ORETURN is negative** (a2=−0.685, t=−1.90); crucially **no** spillover from overnight return to flow volatility (b3 ns). Overnight vs intraday transmit differently.
- **Volatility of the market:** FII flow does **not** significantly increase Sensex volatility in any spec → rejects the "FIIs destabilize EM markets" view. Contemporaneous correlations tiny (RFIIN-DRETURN = 0.034).

## Mechanism
Domestic residents hold a daily information advantage, so FIIs read price signals and trade *after* returns (Brennan-Cao-style return-chasing / positive-feedback). The price-pressure hypothesis appears only intraday (flow→intraday return positive) because real-time order flow mechanically pushes prices during the session; overnight the sign flips (correction/mean-reversion). Flow volatility is amplified by return shocks, not vice versa — the danger is *flow* instability, not market destabilization.

## -> Gravity application
A near-perfect empirical charter for Gravity's core rule and a template for **L1/L3**. (1) **RFIIN = flow / lagged-MCAP** is a directly reusable, comparable flow-intensity sensor we should adopt across country nodes — normalizing by market cap makes IND flow comparable to other markets. (2) The **return→flow but not flow→return-vol** asymmetry validates A1: we *detect* flow that has already responded to a price move, then trade the consequence — we never need to forecast flow from flow. (3) The **intraday flow→return positive / overnight flow→return negative** split is an exploitable microstructure signal for **A3 lead-lag and L4 execution timing**: ride intraday price-pressure, fade the overnight reversal. (4) Return→flow-volatility spillover gives L2 a regime warning — big return shocks today predict noisier (more reversible) flow tomorrow, so size down.

## Limitations & caveats
- Window is GFC-and-aftermath only (2008-2012) — a high-volatility regime; the authors themselves flag extending to a calm pre-crisis sample.
- Aggregate national FII equity flow, daily — no stock/sector cross-section (no A2), no debt channel.
- Symmetric GARCH(1,1) ignores leverage/asymmetry (they note EGARCH would be better); squared-return term used purely to keep variance positive.
- Spillover ≠ tradable PnL: significance of mean/variance coefficients is established, but no portfolio, transaction costs, or OOS test.

## Verdict
**Core (supporting)** — the single clearest India-specific evidence that *returns Granger-drive flows and flow does not destabilize returns*, which is the empirical license for Gravity's "detect, don't forecast" design. The market-cap-normalized flow measure and the intraday-vs-overnight spillover asymmetry are immediately usable in the sensor and execution layers.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
