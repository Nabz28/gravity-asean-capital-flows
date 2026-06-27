---
title: "Conditional Risk Premia in Currency Markets and Other Asset Classes"
authors: "Martin Lettau, Matteo Maggiori, Michael Weber"
year: 2013
venue: "NBER Working Paper No. 18844 (later Journal of Financial Economics, 2014, 114(2))"
type: literature-note
category: "Cross-Sectional Allocation Index"
methods: [downside-CAPM, Fama-MacBeth, conditional-beta, cross-sectional-regression, PCA, multi-asset]
alpha: [A2, A5, L2, L3]
markets: [global]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw18844revisionsw18844.rev0.pdf"
tags: [gravity/lit]
---

# Lettau, Maggiori & Weber 2013 — Conditional Risk Premia (DR-CAPM)

> **One-line:** A single **downside-risk CAPM** (one extra parameter — the price of *downside* market beta) prices the cross-section of currency carry returns with **R² ≈ 79%** (vs **10%** for plain CAPM) and **jointly** prices currencies + equities + commodities + sovereign bonds with **R² ≈ 72–85%** using just two factors — because high-yield carry currencies have a market beta that **rises in down markets** (downstate correlation 0.33 vs upstate 0.03).

## Citation
Lettau, M., Maggiori, M. & Weber, M. (2013). "Conditional Risk Premia in Currency Markets and Other Asset Classes." *NBER Working Paper No. 18844*, February 2013. JEL F31, F34, G11, G12, G15.

## The question
Can the cross-sectional spread in currency carry returns (high-yield > low-yield) be explained by a **traditional risk factor** — the equity market return — once you allow risk to be **state-dependent**? Plain CAPM fails because high-yield currencies' market betas are too small to justify their return spread. The authors ask whether a **downside-risk CAPM (DR-CAPM)**, where both the market price of risk and asset betas jump in bad states, can do it — and whether the *same* model unifies currencies, equities, commodities, and sovereign bonds.

## Method & data
- **Model (DR-CAPM):** following Ang, Chen & Xing (2006). First stage = two time-series regressions per asset: an unconditional market beta β and a **downstate beta β⁻** estimated only on "downstate" months (market return more than 1 std below its mean). Second stage = Fama-MacBeth cross-sectional regression of average returns on β and the **relative downside beta (β⁻ − β)**, estimating a single free parameter: the **price of downside risk λ⁻**. The market price of risk is restricted to the sample mean market excess return (no free constant — zero-beta assets must earn zero).
- **Data:** Maggiori (2012) bilateral currency returns, **monthly Jan 1974 – Mar 2010**, **53 currencies**, 435 monthly observations (55 assigned to the downstate). Currencies sorted into 6 interest-rate portfolios (portfolio 6 split into 6A / high-inflation 6B; benchmark uses 6A). Excess return `r = i* − i − Δs`. Cross-asset test assets: 6 Fama-French size/B-M equity portfolios, 5 commodity-basis portfolios (Yang 2010), 6 sovereign-bond portfolios (Borri-Verdelhan 2011, 1995–2010). Market = value-weighted CRSP excess return.
- **Benchmarks:** unconditional CAPM; PCA-based factor models within and across asset classes.

## Key findings (with numbers)
- **State-dependent correlation is the engine.** The carry trade's unconditional correlation with the market is **0.14**, but conditional on the **downstate it is 0.33** vs only **0.03 in the upstate** — high-yield currencies co-move with the market precisely when the market crashes.
- **Currencies:** CAPM prices the cross-section with **R² = 10%** (predicts near-identical returns for all portfolios). **DR-CAPM → R² = 79%** with a positive, significant price of downside risk **λ⁻ = 2.18**. Average absolute pricing error 0.07%/month across portfolios 2–6A; biggest error is the low-yield portfolio 1 (−0.2%). RMSPE ~40% smaller than CAPM.
- **Developed-only subsample:** λ⁻ = **2.34** (consistent with 2.18), **R² = 85%**; χ² of zero pricing errors *not* rejected (p = 8%).
- **Joint cross-asset pricing (the headline):** adding equities → λ⁻ = 1.41, **R² = 72%** (CAPM 24%). Adding commodities → λ⁻ = 1.40, **R² = 74%** (CAPM adj. −17%). The **same** downside-risk price (~1.4) prices currencies, equities, and commodities together with two fundamental factors, where a PCA model needs up to **8** factors for similar power. Sovereign bonds also fit but with a short, noisy sample (1995–2010), so they are excluded from later analysis.
- Largest residuals are persistent "lottery-like" portfolios: small-growth equity and the low-yield currency portfolio.

## Mechanism
Carry currencies are risky because their exposure to the aggregate market is **concentrated in downturns**: when the market price of risk is also highest, high-yield currencies' betas spike, delivering losses exactly when investors most dislike them. This conditional (downstate) covariance — not the unconditional beta — commands the risk premium. The same asymmetry (assets that load more on the market in the downstate earn higher average returns) is **pervasive across asset classes**, giving a unified, risk-based (not behavioral) account of carry/value-style premia. It is the cross-sectional, risk-pricing complement to Brunnermeier-Nagel-Pedersen's funding-liquidity/crash story.

## -> Gravity application
This is a **cross-sectional risk-model backbone for A2 (market-neutral long/short) and a regime input for L2** — it tells Gravity *how to size and risk-rank* a cross-country flow book, not how to detect flow.
1. **A2 cross-sectional allocation (direct):** when Gravity ranks countries cross-sectionally (e.g. detected-inflow long vs detected-outflow short, or high-yield vs low-yield), DR-CAPM gives the **risk-adjustment metric**: estimate each country's *downside* beta to a global risk factor and penalise names whose return advantage is just compensation for spiking in crashes. A flow signal that survives a downside-beta control is closer to true alpha.
2. **L2 regime gate (the downstate):** the "downstate = market > 1σ below mean" definition is a clean, implementable regime trigger. In the downstate, Gravity should expect its high-carry / high-inflow longs to co-move (β⁻ jumps to ~0.33 correlation) → cut gross, raise hedges. This dovetails with the VIX/TED switch from Brunnermeier et al.
3. **A5 carry sleeve risk attribution:** confirms a large chunk of the carry premium is *priced downside risk*, so Gravity's carry expected-return estimates should be **net of a downside-risk charge** to avoid overstating the edge.
4. **Cross-asset hedging (portfolio layer):** because the same downside factor prices currencies, equities, and commodities, Gravity can hedge a cross-border FX/equity flow book with a **common downside-market overlay** rather than asset-class-specific hedges — and should expect carry/flow longs across asset classes to be more correlated in the downstate than diversification math implies.

## Limitations & caveats
- **Unconditional, full-sample estimation** — betas and λ⁻ are static (the model allows variation only across realised states, not over time); it does not give Gravity a *time-varying* tradable timing signal, only a risk-attribution lens.
- "Downstate" requires a **long history** to populate (55/435 obs); hard to estimate reliably for individual EM currencies or short samples (the sovereign-bond result is explicitly cautioned).
- The low-yield currency / small-growth portfolios are persistently mispriced — the model does not capture lottery/skewness preferences in those corners.
- Pricing R² is a **cross-sectional fit of average returns**, not an out-of-sample trading backtest; high R² ≠ realised Sharpe.
- Currency returns subject to sovereign-default / capital-control concerns (partly addressed via the developed subsample).
- Sample ends 2010 (pre-2013 taper, pre-COVID); developed-market centric.

## Verdict
**Supporting (risk model / cross-sectional sizing).** Not a flow-detection paper and not a backtest, but the definitive statement that carry-style cross-sectional premia are **priced downside risk** unified across asset classes. Load-bearing for Gravity's A2 risk-adjustment and L2 downstate regime definition; cite it whenever Gravity claims a cross-country flow long/short is alpha rather than hidden crash-beta, or hedges a multi-asset flow book with a single downside-market factor.

**Category:** [[Cross-Sectional Allocation Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
