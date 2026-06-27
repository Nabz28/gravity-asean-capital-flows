---
title: "The Random Walk Hypothesis and the Behavior of Foreign Capital Portfolio Flows: the Brazilian Stock Market Case"
authors: "Benjamin Miranda Tabak"
year: 2002
venue: "Banco Central do Brasil Working Paper Series No. 58"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [variance-ratio-test, rolling-VR, Lo-MacKinlay, Chow-Denning, Johansen-cointegration, VECM, Granger-causality]
alpha: [A1, A3, L1, L5]
markets: [BRA]
relevance: 3
pdf: "research/papers/tabak_2002_foreign_capital_random_walk.pdf"
tags: [gravity/lit]
---

# Tabak 2002 — Random Walk & Foreign Flows in Brazil
> **One-line:** Daily Ibovespa rejected the random walk *before* 1994 (Z1 7.9, Z2 5.3 at q=2) but *not* after (post-1994 stats insignificant) — and foreign portfolio inflows, which jumped ~6× post-1994 (mean inflow USD 420m → 2,530m), cointegrate with the index and bicausally drive it, so the surge of foreign flow is what made the market efficient.

## Citation
Tabak, B. M. (2002). *The Random Walk Hypothesis and the Behavior of Foreign Capital Portfolio Flows: the Brazilian Stock Market Case.* BCB Working Paper Series 58 (Dec 2002).

## The question
Does the Ibovespa follow a random walk (i.e. is the Brazilian equity market efficient), does that change over time, and is the rise of **foreign portfolio inflows** in the 1990s the cause of any increase in efficiency?

## Method & data
- **Data:** daily Ibovespa, 1986–1998 (3,051 obs), real returns deflated by commercial BRL/USD rate. Monthly foreign portfolio inflows/outflows 1990–1998.
- **Efficiency tests:** Lo-MacKinlay (1988/89) **variance-ratio** Z1 (homoscedastic) and Z2 (heteroscedasticity-robust) at horizons q = 2,4,6,8,16,32,48,64 days; Chow-Denning (1993) **multiple** VR (SMM critical 2.491); **rolling** VR with 1024-day window to locate structural break. Returns modeled ARMA(1,1)-GARCH(1,1) (justifies hetero-robust stats).
- **Flow link:** ADF/Phillips-Perron unit-root → Johansen cointegration of Ibovespa with inflows → bivariate VECM + Granger causality (3 lags, Schwarz).

## Key findings (with numbers)
- **Full sample 1986–98 (Table 1):** RWH **rejected** all horizons — Z1 from 7.90 (q=2) to 2.79 (q=64); Z2 from 5.30 to 2.28. VRs > 1 → *positive* serial correlation (no long-run mean reversion, unlike US).
- **Sub-sample 1986–94 (Table 2):** RWH rejected at every horizon, homo- and hetero-robust (Z1 7.05→3.02, Z2 5.09→2.65).
- **Sub-sample 1994–98 (Table 3):** RWH **cannot be rejected** — only a marginal q=2 homoscedastic blip (Z1 2.26, flagged inferential error), insignificant under hetero-robust/multivariate. → **structural break ≈ 1994.**
- **Flow surge:** mean monthly inflow USD **420.08m (1990–94) → 2,530.02m (1994–98)**; outflow 231.83m → 2,061.68m; equality-of-means rejected at 99% (t=13.74 inflows).
- **Cointegration & causality (Tables 7–8):** Ibovespa and inflows cointegrate (1 CE, 1% level). VECM: only the *inflow* equation's error-correction coefficient is significant (**0.1260***, t=4.02) — inflows do the adjustment to long-run equilibrium. **Bicausality:** lagged inflows help predict Ibovespa (ΔINFLOW(t−1) 0.0508**, (t−3) 0.0827*) *and* lagged Ibovespa predicts inflows (ΔIBOV(t−1) 0.7550*). Negative cointegration sign ⇒ inflows and index move together.

## Mechanism
Pre-liberalization, thin liquidity and infrequent trading produced predictable (positively autocorrelated) returns. The post-1994 opening to international investors (plus ADR program from 1994, Plano Real stabilization) brought a ~6× jump in foreign flow and liquidity, arbitraging away predictability → returns approach a random walk. Foreign flow is the *source* of efficiency; flow and price reinforce each other bicausally.

## -> Gravity application
A founding-era data point on the **flow ⇄ price** loop and a **L5-validation** caution. (1) **A1 / A3 evidence:** establishes that foreign inflows and EM equity prices are cointegrated and *bicausal* — flow leads price AND price leads flow (trend-chasing). Gravity's "detect flow → trade the price consequence" thesis rests on exactly this bidirectional coupling; the lagged-inflow→Ibovespa coefficients are direct support for a flow-momentum signal. (2) **Regime/efficiency warning (L5):** the *same* market flips from highly predictable to efficient once foreign flow/liquidity arrives — so any backtested flow-edge must be checked for structural breaks tied to liberalization/index-inclusion dates; an edge present in an illiquid pre-inclusion regime can vanish post-inclusion. Use rolling variance-ratio (or rolling predictability) as a built-in **regime/efficiency monitor** in L2/L5. (3) Mechanically links *index inclusion / market opening* events to a step-change in flow — relevant to A4 mechanical flows.

## Limitations & caveats
- Old (1986–1998), low-frequency-flow (monthly) data; pre-modern microstructure.
- Cannot reject RWH ≠ proof of efficiency (author notes); illiquid index components may bias VR.
- Nonsynchronous/infrequent trading can induce spurious autocorrelation in daily data — the very effect that may drive pre-1994 rejection.
- Cointegration/VECM with short monthly flow series; "bicausality" is Granger-temporal, not structural.
- Single index, single country; no transaction-level flow.

## Verdict
**Supporting.** Dated, but a clean, numerically explicit demonstration that (a) foreign-flow arrival changes market efficiency/regime and (b) flows and EM equity prices are cointegrated and bicausal — the empirical bedrock of Gravity's flow→price thesis, plus a concrete L5 prescription to monitor for liberalization/inclusion structural breaks when validating any flow edge.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
