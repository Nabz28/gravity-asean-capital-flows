---
title: "The Carry Trade: Risks and Drawdowns"
authors: "Kent Daniel, Robert J. Hodrick, Zhongjin Lu"
year: 2014
venue: "NBER Working Paper No. 20433 (later Critical Finance Review, 2017, 6(2))"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [long-short-portfolio, GMM, factor-regression, Fama-French, IGARCH, mean-variance-optimization, drawdown-analysis, dollar-decomposition]
alpha: [A5, A2, A1, L4, L5]
markets: [global, USA, AUS, CAN, JPN, NZL, NOR, CHE, GBR, EUR]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw20433w20433.pdf"
tags: [gravity/lit]
---

# Daniel, Hodrick & Lu 2014 — The Carry Trade: Risks and Drawdowns

> **One-line:** The G10 carry trade's profits live almost entirely in its **dollar-exposure** component: the **dollar-neutral** carry book (EQ0) is *explained by equity market + HML factors* (loadings explain ~45% of its return, t-stats 5.29/2.83) and earns insignificant alpha, while the **dollar-tilt** part (EQ-minus) earns significant abnormal returns with *little* skewness — so "carry" is really two trades, and downside-equity-beta does **not** rescue the dollar piece.

## Citation
Daniel, K., Hodrick, R. J. & Lu, Z. (2014). "The Carry Trade: Risks and Drawdowns." *NBER Working Paper No. 20433*, August 2014. JEL F31, G12, G15.

## The question
Are currency carry-trade returns compensation for exposure to **risk factors**, or are they an anomaly? The literature is split (Burnside et al.: no factor exposure; Lustig-Roussanov-Verdelhan, Lettau-Maggiori-Weber, Menkhoff et al.: yes). Daniel-Hodrick-Lu re-examine G10 carry with **better-constructed, risk-managed portfolios** and a key decomposition: separate the trade's **dollar exposure** from its **dollar-neutral** cross-currency bets. Does base currency matter? Does downside-equity risk (the Lettau-Maggiori-Weber story) explain the returns? And what do the **drawdowns** actually look like at the daily level?

## Method & data
- **Data:** spot + forward rates for the **G10 currencies** vs USD, Datastream / IHS Global Insight, **monthly Jan 1976 – Aug 2013 (451 observations)**; daily data for drawdown analysis; JPMorgan FX option data (currency-option sample Sep 2000 – Aug 2013).
- **Five carry constructions (all annualised):** `EQ` (equal-weight sign of rate differential — the standard academic carry), `SPD` (spread-weighted by size of differential), `EQ-RR` / `SPD-RR` (risk-rebalanced to constant ~5% annual vol via an **IGARCH (RiskMetrics, α=0.06)** conditional covariance matrix), and `OPT` (one-month **mean-variance optimisation**, positions ∝ H⁻¹μ, μ = interest differentials since FX appreciation is ~unforecastable).
- **Dollar decomposition:** `EQ0` = dollar-neutral book (exclude USD rate, go long/short the 4 currencies above/below the median G10 rate, scaled to EQ's size → zero direct dollar exposure). `EQ-minus` = EQ − EQ0 = the pure dollar-tilt (long/short USD vs the basket depending on whether USD rate is below/above the G10 median).
- **Risk tests:** GMM/Hansen; regressions on **Fama-French 3 factors**, FX volatility, the LRV currency factors (HMLFX, DOL; sample 1983:11–2013:08), and **downside-equity CAPM** (β conditional on down markets). **Options-hedged** carry. **Drawdown & pure-drawdown** distributions from daily data.

## Key findings (with numbers)
- **Carry is profitable and risk-management helps.** USD-based carry average returns 2.10% (OPT) to 3.96% (EQ) to 6.60% (SPD) annualised; Sharpe ratios **0.78 (EQ) up to 1.02 (SPD-RR)**. Spread-weighting and risk-rebalancing improve performance.
- **Base currency matters.** Carry performance attributes depend on the base currency; non-USD base versions have lower Sharpe (down to 0.36) — the trade is not base-invariant.
- **The dollar split is the headline.** **EQ0 (dollar-neutral)** earns 1.61% (full) / 1.72% (later), Sharpe **0.49 / 0.52** (~30% below EQ), skewness −0.47. Crucially, **EQ0 is largely explained by equity factors**: it loads significantly on the market (t = 5.29, ~30% of return) and **HML** (t = 2.83, ~15% of return), residual constant t = 1.54 (insignificant), R² = 0.10. By contrast plain **EQ** has a Fama-French alpha of 3.39 (t = 3.76) with R² of only 0.04 — the factors fail on EQ but *work* on the dollar-neutral piece.
- **EQ-minus (dollar tilt) carries the alpha.** The pure dollar-exposure portfolio earns significant abnormal returns with **little skewness** and is **not** explained by the equity/FX/vol factors.
- **Downside-equity risk does not save it.** Downside-equity-market betas of these carry trades are **not significantly different from their unconditional betas**; the downside risk premium explains only **0–5%** of the CAPM alphas of the dollar trades (20–40% for the dollar-neutral pieces). This directly pushes back on Lettau-Maggiori-Weber as an explanation for the *dollar* part.
- **Options hedging** reduces but does **not eliminate** abnormal returns.
- **Drawdowns are slow, not just sharp crashes.** Daily drawdown / pure-drawdown analysis shows carry losses accumulate over **substantial time intervals**; the longer-horizon negative skewness is driven importantly by **time-varying autocorrelation**, not only by sudden one-day crashes — a more nuanced view than "up the stairs, down the elevator."

## Mechanism
The standard carry portfolio bundles two distinct bets: (1) a **dollar-neutral cross-currency** bet that behaves like a risk-factor-exposed strategy (equity market + value/HML), and (2) a **dollar-directional** bet (USD vs the rest of G10) that conditionally goes long/short the dollar depending on where US rates sit in the G10 distribution — and *this* piece carries the unexplained abnormal return with low skewness. Risk-rebalancing (IGARCH-scaled) and spread-weighting improve Sharpe because raw EQ/SPD take more risk when FX vol is high (no VaR discipline). Drawdowns reflect persistent autocorrelated losses, implying funding/position dynamics rather than pure jump risk.

## -> Gravity application
This is a **construction-and-validation paper** — it tells Gravity *how to build and decompose* a carry/flow book and *how skeptical to be* about risk-factor explanations. Maps to L4 (portfolio/execution) and L5 (validation), with A5/A2 content.
1. **Decompose every cross-country book into directional + neutral (direct, L4):** Gravity should explicitly separate a **base-currency-directional** component (e.g. USD or IDR vs the basket) from the **cross-sectional market-neutral** component. The paper shows these have *different risk and different alpha* — Gravity's A2 (market-neutral) and A5 (directional carry) sleeves should be measured and risk-managed **separately**, not as one blended carry trade.
2. **Risk-rebalance positions (L4 execution):** the IGARCH constant-vol targeting (~5% annual) and spread-weighting lifted Sharpe from 0.78 to ~1.02 — Gravity should size detected-flow positions to **constant conditional vol** (VaR discipline) rather than equal notional, especially since raw books take *more* risk when FX vol is high.
3. **Base-currency awareness:** carry attributes depend on base currency → Gravity's IDR/USD-centric book is **not** the same as a generic G10 carry; backtest in the *actual* funding currency.
4. **L5 skepticism on risk attribution:** downside-beta explains almost none of the *dollar* alpha here — a caution against over-crediting the Lettau-Maggiori-Weber downside-CAPM story for Gravity's directional flow alpha. Use DR-CAPM as a *risk control on the neutral book*, not as a full explanation of directional flow returns.
5. **Drawdown modelling (L5/risk):** model carry/flow drawdowns as **persistent, autocorrelated** processes (not just one-day jumps) — design stops and capital buffers for multi-week bleed, and treat time-varying autocorrelation as a risk input.

## Limitations & caveats
- **G10 developed currencies only**, USD-centric; says little directly about EM / Asian flow dynamics central to Gravity.
- It is a **risk-attribution and construction study of currency carry**, not a flow-detection method — informs L4/L5 design, not the L1 sensor.
- Currency-option (hedging) sample is short (Sep 2000 – Aug 2013), limiting the hedged-carry conclusions.
- The dollar/dollar-neutral decomposition is specific to having a natural base currency; mapping to a multi-leg, multi-base Gravity book needs care.
- Published in *Critical Finance Review* as part of a **debate** (with replies) — conclusions on whether factors "explain" carry are contested; treat as one well-argued side.

## Verdict
**Supporting (construction + validation).** The most useful paper of this batch for *how Gravity should build and stress-test* a carry/flow book: decompose directional vs neutral, risk-rebalance to constant vol, respect base-currency dependence, and model drawdowns as persistent autocorrelated bleeds. Its skeptical take on factor explanations is a healthy L5 counterweight to Lettau-Maggiori-Weber. Cite it wherever Gravity separates its directional and market-neutral flow sleeves or sets position-sizing/drawdown discipline.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
