---
title: "Exchange Traded Funds and Asset Return Correlations"
authors: "Zhi Da, Sophie Shive"
year: 2017
venue: "European Financial Management"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [panel-regression, fixed-effects, Driscoll-Kraay-SE, discontinuity-design, event-style]
alpha: [A4, A1, L1]
markets: [USA]
relevance: 4
pdf: "research/papers/httpsacademicweb.nd.eduzdaetf.pdf"
tags: [gravity/lit]
---

# Da & Shive 2017 — ETFs & Return Comovement
> **One-line:** A 1-SD rise in an ETF's turnover lifts the average pairwise correlation of its component stocks by ~1%, and a 1-SD rise in stock-weighted ETF turnover raises a stock's CAPM beta by 0.09 — with negative daily ETF autocorrelation (mean −0.06, t=−19.4) proving part of the comovement is non-fundamental and *reverses*.

## Citation
Da, Z. & Shive, S. (2017). "Exchange traded funds and asset return correlations." *European Financial Management*, 2017;1–33. DOI:10.1111/eufm.12137. JEL G23, G12.

## The question
Does ETF arbitrage (the mechanical, non-discretionary trade APs/arbitrageurs run between an ETF and its underlying basket) create *excess* — i.e. non-fundamental and reverting — comovement among the stocks an ETF holds, over and above comovement from shared fundamentals?

## Method & data
- Panel of **549 US equity ETFs** and **4,887 stocks**, monthly, **Jul 2006–Dec 2013** (90 months). Domestic equity only; levered/international/global ETFs removed. ETF holdings from CRSP MF holdings DB; shares-out from Morningstar.
- Fund-level: regress average pairwise stock correlation within a fund on ETF turnover, ownership %, creation/redemption activity, with **fund + time fixed effects**, a fund-FE × time-trend interaction, and **Driscoll–Kraay** SEs robust to cross-ETF common-holdings correlation.
- Identification via a **"discontinuity"** between the S&P100 (large-cap) and S&P400 (mid-cap) indices: Portfolio A = smallest S&P100 names, B = largest S&P400 names (A≈B by fundamentals), C = rest of S&P400. Greenwood–Thesmar (2011) framework isolates arbitrage-induced correlated trading on S&P400 ETFs.
- Stock-level: each stock held by **26.4 ETFs on average**; build a stock's "super-portfolio" (beta corr with CAPM beta = 0.90) and relate ETF ownership/turnover to next-month CAPM beta and *lagged* betas.

## Key findings (with numbers)
- **Fund level:** +1 SD ETF turnover -> +1% average component-stock correlation. Effect stronger for larger ETFs and ETFs traded simultaneously with their baskets.
- **Stock level:** a 1%-of-market-cap rise in total ETF ownership -> **+0.03 beta**; effect is **>3x** the effect of mutual-fund or other-institutional holdings. +1 SD weighted-avg ETF turnover -> **+0.09 CAPM beta**.
- **Excess / reversal evidence:** ETF daily returns are negatively autocorrelated — AR(1) mean **−0.06** (cross-sectional t=−4.11; negative in 59/90 months; negative for 488/549 ETFs; t=−19.37). Higher-turnover ETFs have *more* negative AR(1). Stocks with high ETF activity load **negatively on lagged market returns** (overshoot then revert). Reversal is fast (no AR(2) effect).
- Effects concentrated in **small and illiquid (low-turnover) stocks**.

## Mechanism
ETF demand -> price pressure on the ETF -> arbitrageurs simultaneously trade the ETF and the underlying basket -> a *common, non-information* order-flow shock is injected into all component stocks at once -> they comove more than fundamentals justify -> being non-fundamental, the price pressure is temporary and reverses (negative autocorrelation / negative lagged betas). This is mechanical index-driven flow, not discretionary trading.

## -> Gravity application
Directly informs **A4 (mechanical / index-rebalancing flows)** and **L1 (flow-sensor)**. (1) ETF creation/redemption + turnover is a *detectable, non-discretionary* flow proxy — exactly the kind of mechanical flow Gravity should sense rather than forecast. For country-ETF flows (EWZ, EWM, EWW, EIDO etc.), the same logic predicts that AP arbitrage transmits the foreign-investor demand shock into the local constituent basket and into excess comovement. (2) The **negative-autocorrelation / lagged-beta reversal** is a tradeable *price consequence*: detect a mechanical flow spike, fade the overshoot (supports A2 cross-sectional and the reversal leg of A1). (3) The "effect strongest in small/illiquid names" maps to EM constituents — Gravity's edge is largest where elasticity is lowest. Use turnover (not price–NAV gap) as the cleaner flow proxy, per the paper's own caveat.

## Limitations & caveats
- US domestic equities only, 2006–2013; pre-dates the largest EM-ETF growth and gives no direct cross-border / FX evidence.
- Holdings are quarterly-disclosed and interpolated by shares-out — a noisy intra-quarter proxy.
- Identifies *correlation/comovement*, not a clean trading P&L; reversal is documented but not turned into a net-of-cost strategy.
- Creation/redemption activity is only weakly linked (APs can borrow/return shares without trading the basket), so the flow signal is partial.

## Verdict
**Supporting.** Strong, clean mechanism-level evidence that mechanical ETF flow creates *reverting* excess comovement — the empirical backbone for Gravity's A4 sensor and the reversal trade — but US-equity-only, so it justifies the design logic rather than the EM/FX calibration.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
