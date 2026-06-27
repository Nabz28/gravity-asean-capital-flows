---
title: "Countercyclical currency risk premia"
authors: "Hanno Lustig, Nikolai Roussanov, Adrien Verdelhan"
year: 2014
venue: "Journal of Financial Economics, 111(3), 527-553"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [no-arbitrage-affine-model, predictive-regression, currency-portfolios, out-of-sample]
alpha: [A5, A1, L2]
markets: [USA, global]
relevance: 4
pdf: "research/papers/httpweb.mit.eduadrienvwwwLRV_JFE_2014.pdf"
tags: [gravity/lit]
---

# Lustig, Roussanov & Verdelhan 2014 — Countercyclical Currency Risk Premia (the "Dollar Carry Trade")
> **One-line:** A *timing* strategy that goes long a foreign-currency basket vs the USD only when the average foreign interest rate exceeds the US rate (i.e. in US recessions) earns a **Sharpe ≈ 0.66 (developed) / 0.56 (all)** — uncorrelated with the classic HML carry and with US equity — because the currency risk premium is **countercyclical in the US business cycle**, not a constant carry.

## Citation
Lustig, H., Roussanov, N., & Verdelhan, A. (2014). "Countercyclical currency risk premia." *Journal of Financial Economics*, 111(3), 527-553. doi:10.1016/j.jfineco.2013.12.005.

## The question
The standard cross-sectional carry trade (HML: long high-rate, short low-rate currencies) captures the *global* price of risk. Is there a separate, *time-series* dimension — does the average US-vs-rest-of-world interest-rate gap predict when to be long vs short the dollar against a whole basket, and is the resulting "dollar carry" premium driven by US-specific (not global) risk?

## Method & data
- **Data:** End-of-month spot + forward USD exchange rates, **Nov-1983 to Jun-2010**, ~38 currencies (Barclays/Reuters via Datastream). Three equal-weighted baskets: developed, emerging, all. Pegs (HK, Saudi, UAE) and Turkey (hyperinflation) excluded; CIP-failure windows deleted. Returns net of bid-ask.
- **Method:** Currency excess return rx = forward discount − spot change. Define the **dollar carry**: long the foreign basket when the average forward discount (AFD = avg foreign rate − US rate) > 0, short otherwise. Predictive regressions of basket excess returns on the AFD (Hansen-Hodrick / Newey-West SEs, Stambaugh bias-adjusted, stationary bootstrap). A **no-arbitrage essentially-affine SDF model** decomposes pricing kernels into US-specific + global components and is estimated to match interest-rate and FX moments. Adds US IP growth and consumption-vol as predictors; checks **out-of-sample** with real-time (vintage) macro data.

## Key findings (with numbers)
- **Dollar carry performance (after transaction costs):** mean excess return **5.60%/yr** (developed), **4.28%/yr** (all); Sharpe **0.66 / 0.56**. Levered to equity vol (15.5%), dollar carry returns **>10.2%/yr**. $100 in 1983 → **$1,467** by 2010 ($860 carry component, $607 from the predictable signed-dollar exchange-rate move).
- **Beats alternatives:** HML carry mean 3% (dev) / 4.4% (all), Sharpe ~0.3 / ~0.5 ($356 terminal); country-level (bilateral-sign) FX carry ~0.5% mean, Sharpe ≈ 0 after costs (barely breaks even). Dollar carry has **~zero unconditional correlation** with HML carry and with US equity, and little negative skew (0.27 vs HML's 0.98).
- **Predictability (AFD):** AFD forecasts basket returns — R² ≈ **3%** at 1 month rising to **~13%** at 12 months (developed). The AFD *drives out* the bilateral forward discount in a panel of developed currencies. Economic magnitude: +100 bp AFD → **+245 bp/yr** expected excess return and **−145 bp/yr** dollar depreciation.
- **Business-cycle predictor:** AFD + US IP growth give in-sample R² of **23% (developed) / 25% (all)** at the 1-year horizon. A −100 bp drop in YoY US IP growth raises expected excess return (dollar depreciation) by **+90 bp/yr** after controlling for AFD. AFD is countercyclical (negatively correlated with IP, payrolls, Help-Wanted). These macro predictors do **not** forecast HML carry returns — confirming the dollar premium is US-specific, the HML premium global.
- **Out-of-sample:** the basket-level evidence "is strong enough to survive most out-of-sample tests" (and survives real-time vintage IP/payroll data); not true for foreign-base-country baskets except US and UK (U-shaped relation between a country's mean AFD and base-carry/global-carry correlation).

## Mechanism
When the US pricing kernel is more volatile than abroad (bad US times, recessions), precautionary saving pushes US short rates *below* foreign rates → AFD positive → the strategy shorts the dollar. By no-arbitrage, the dollar *appreciates* on bad US shocks, so the investor bears US aggregate risk and is paid a positive premium. The premium is thus countercyclical: high in US recessions, low/negative in expansions. The HML carry, by contrast, nets out US-specific risk and is pure compensation for *global* risk (correlated with global FX volatility).

## -> Gravity application
Primary input to **A5 (carry + risk-switch)** and **L2 (regime-detector)**. Concrete uses: (1) The **AFD (US-vs-RoW average rate gap) is a clean, observable, daily regime switch** for the dollar leg of Gravity's portfolio — when AFD > 0 (US easing into recession), tilt long foreign currencies / short USD; flip otherwise. This is a *detect-the-regime* rule, not a forecast of flow. (2) **US IP growth as a countercyclical state variable** ( +90 bp per −100 bp IP) gives L2 a macro conditioner: scale A5 dollar exposure with the US cycle. (3) The crucial separation — **dollar carry (US-specific) is uncorrelated with HML carry (global)** — means Gravity can run *two orthogonal* carry sleeves (a dollar-timing sleeve and a cross-sectional HML sleeve) for diversification, each with its own regime trigger (US cycle vs global FX vol/VIX). (4) The finding that the **average** signal dominates **bilateral** signals warns A1/A2 not to over-fit per-country forward discounts; the basket-level common factor carries the predictable variation.

## Limitations & caveats
- US-centric and developed-market-centric; emerging-basket predictability is weaker/different (EM AFD shot up around the 1997-98 Asian crisis), and the strategy only "works" cleanly for USD and GBP base currencies.
- It is a *currency-return-premium* paper, not a *flow-detection* paper — it identifies a risk-premium regime, which is compensation for risk, not arbitrage; drawdowns coincide with bad US states (the premium can be deeply negative exactly when you're long the trade).
- R² at short horizons is small (~3%); the edge is at multi-month horizons where overlapping-return inference and Stambaugh bias are real concerns (authors address but cannot fully remove).
- Levered terminal-wealth figures use ex-post vol scaling (not implementable as stated); real Sharpe ~0.56-0.66.

## Verdict
**Supporting (strong).** Not a flow paper, but the canonical evidence that the *dollar's* currency risk premium is a timeable, countercyclical, US-business-cycle regime — exactly the kind of state Gravity's A5 risk-switch and L2 regime-detector must encode. The AFD and US-IP signals are directly usable regime triggers for the USD leg, and the orthogonality to HML carry justifies running dollar-timing and cross-sectional carry as separate Gravity sleeves.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
