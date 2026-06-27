---
title: "Carry"
authors: "Ralph S.J. Koijen, Tobias J. Moskowitz, Lasse Heje Pedersen, Evert B. Vrugt"
year: 2018
venue: "Journal of Financial Economics, Vol. 127 (2), pp. 197-225"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [cross-sectional-sorting, time-series-predictability, panel-regression, factor-model, drawdown-analysis]
alpha: [A5, A2, A1]
markets: [global]
relevance: 5
pdf: "research/papers/httpsspinup-000d1a-wp-offload-media.s3.amazonaws.comfacultywp-contentuploadssites3201904Carry.pdf"
tags: [gravity/lit]
---

# Koijen-Moskowitz-Pedersen-Vrugt 2018 — Carry
> **One-line:** Generalizes "carry" (futures return if prices stay flat) to **8 asset classes**; a long-high/short-low carry trade earns an avg annualized **Sharpe ~0.8 per asset class** and **1.2 for the diversified global carry factor**, but its three worst drawdowns (1972-75, 1980-82, 2008-09) all coincide with **global recessions** — carry is paid for bearing global recession/liquidity/volatility risk.

## Citation
Koijen, R. S. J., Moskowitz, T. J., Pedersen, L. H., & Vrugt, E. B. (2018). "Carry." *Journal of Financial Economics*, 127(2), 197-225. doi:10.1016/j.jfineco.2017.11.002.

## The question
Can the currency "carry trade" concept be defined *uniformly and model-free* for any asset, and does this generalized carry predict returns both cross-sectionally and in the time series across asset classes? If carry is a universal return predictor, what risk does it compensate for?

## Method & data
- **Definition:** an asset's *carry* = its futures return assuming the spot price is unchanged — an ex-ante, model-free characteristic. Total return decomposes into **carry + expected price appreciation + unexpected shock**. For currencies this reduces to the interest-rate differential; for bonds a yield + roll-down; for equities dividend yield vs financing; for commodities the futures basis; for options a defined analogue.
- **Asset classes (8):** global equity index futures, global 10Y bonds (level), 10Y-2Y bond slope, US Treasuries (across maturities), commodities, currencies, credit, and call & put index options.
- **Sample:** futures/forward data, broadly **1971/1983-2012** depending on class (currencies Nov-1983→Sep-2012; bonds from Nov-1983; commodities back to Aug-1971; options from Mar-1988).
- **Strategy:** within each class, rank securities by carry, go long high-carry / short low-carry (Carry1M and a turnover-reduced Carry1-12 time-averaged variant); also a *passive equal-weighted* benchmark and the *standard literature predictor* per class. The **global carry factor** weights each class by inverse full-sample volatility. Panel regressions test whether carry predicts returns controlling for known predictors; drawdown/expansion analysis links carry returns to the global business cycle.

## Key findings (with numbers)
- **Sharpe ratios (Table 2, Carry1M long-short by security):** Global equities **0.91**; US Treasuries **0.52**; Commodities (EW best) **0.74**; Currencies (yield) **0.46**; Credit **1.03**; the broad cross-asset benchmarks include a put-options carry of 0.68. **Global carry factor (all classes, inverse-vol weighted): mean 7.18% ann., st.dev 5.96%, skew ≈ −0.03, kurtosis 5.40 → Sharpe 1.20**, vs only 0.40 for an equal-weighted passive cross-asset portfolio.
- **Carry timing (time series):** going long an asset when its own carry is above its historical mean produces positive Sharpe in many classes; a combined cross-asset carry-timing strategy has Sharpe **0.9**.
- **Distribution:** contrary to the "currency carry = negative skew crash risk" stereotype, **several carry strategies have positive skew** and the global carry factor has *negligible* skew (−0.03); all have excess kurtosis (fat tails / occasional large losses).
- **Recession/drawdown risk:** the three biggest global-carry **drawdowns — Aug-1972→Sep-1975, Mar-1980→Jun-1982, Aug-2008→Feb-2009 — all coincide with global recessions/major macro events**; during these episodes *all* carry strategies do poorly and worse than passive exposure, revealing low-frequency common factor risk masked by modest monthly correlations.
- **Asset pricing:** carry is exposed to global recession, liquidity, and volatility risk, and is *not* subsumed by known predictors (value, momentum); but **none of these risks fully explains the 1.2 Sharpe** — the cross-asset carry premium remains a puzzle. The US Treasury carry is "particularly puzzling" (positive even though it should reflect rate expectations).

## Mechanism
Carry is a forward-looking expected-return component priced by varying risk premia: investors earn it for holding assets that crash together in bad global states (recessions, funding squeezes, volatility spikes). The common across-class drawdown timing supports a global-risk / limits-to-arbitrage interpretation (margin/funding constraints concentrate losses when arbitrage capital is scarce). Generalized UIP and the Expectations Hypothesis are rejected in favor of time-varying-risk-premium models.

## -> Gravity application
The empirical backbone of Gravity's **A5 (carry + risk-switch)** and a strong input to **A2 (cross-sectional market-neutral long/short)**. (1) The *model-free carry definition* gives Gravity a concrete, computable signal for each tradable: currency rate differential, bond yield+roll-down, equity-index carry — directly buildable from TradingView FX/yield/equity feeds (the Y-side of Gravity). (2) The cross-sectional **long-high/short-low carry portfolio** is a ready-made market-neutral A2 sleeve across Gravity's 30-country FX and bond universe, with documented Sharpe ~0.5 (FX) to ~0.9 (equities). (3) The **diversifying-across-classes → Sharpe 1.2** result is the case for combining Gravity's FX-carry, bond-carry, and equity-carry sleeves rather than running one. (4) Most important for risk management: the **global-recession drawdown timing** is the empirical justification for the L2 **risk-switch** — carry must be cut/hedged exactly when the global regime detector flags recession/risk-off (the 2008-09 and 1980-82 type episodes), because that is when all carry sleeves crash jointly. (5) The carry-timing (own-carry above its mean) result feeds an A1-style time-series momentum/level overlay on each carry position.

## Limitations & caveats
- Carry predicts *returns* but is a slow, low-turnover signal — it is **not a flow detector**; Gravity must treat it as a complementary risk-premium harvester, not a "detect-the-flow" alpha.
- Returns are gross of transaction costs and rely on liquid futures/forwards; in Gravity's smaller/EM nodes carry implementation costs and slippage can erase the edge.
- The premium is a *compensation for tail/recession risk* — by construction it loses money in the precise crisis states Gravity most needs to survive; sizing must respect the fat tails (kurtosis 5.4+).
- Pre-2012 sample; crowding and the post-2010 "carry unwind" episodes are under-represented.
- Options-class carry magnitudes are sensitive to data/methodology choices (very high kurtosis).

## Verdict
**Core.** This is the foundational, peer-reviewed evidence for the carry alpha that Gravity's A5 is built on, and it supplies both the buildable signal definition and — via the recession-drawdown timing — the empirical mandate for the L2 risk-switch that gates it. Directly actionable for A5/A2; the caveat is that carry is a risk-premium engine, not the flow-detection core.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
