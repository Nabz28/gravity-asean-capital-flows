---
title: "Exchange Rate Risk Premium: An Analysis of its Determinants for the Mexican Peso-USD"
authors: "Guillermo Benavides"
year: 2016
venue: "Revista Mexicana de Economía y Finanzas (REMEF), Vol. 11 No. 1, pp. 55-77"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [risk-neutral-density, option-implied, OLS-first-differences, VAR, impulse-response, structural-break-test]
alpha: [A5, A1, L2, L3]
markets: [MEX]
relevance: 3
pdf: "research/papers/remef_2016_mxn_riskpremium_determinants.pdf"
tags: [gravity/lit]
---

# Benavides 2016 — Determinants of the Peso/USD Exchange-Rate Risk Premium

> **One-line:** The peso/USD FX risk premium (extracted from option-implied risk-neutral densities) is driven first by **sovereign credit risk (EMBI, coeff ≈0.1011, the largest)**, then **VIX**, with **carry-trade returns negative** (better carry ⇒ lower premium) and **CME futures order flow significant but small**; a structural break at end-2008 means only the post-crisis (Jan-2009→) sample is well-behaved.

## Citation
Benavides, G. (2016). "Exchange Rate Risk Premium: An Analysis of its Determinants for the Mexican Peso-USD." *Revista Mexicana de Economía y Finanzas (REMEF)*, Vol. 11 No. 1, pp. 55-77. JEL C22, C53, C58, G10, G13.

## The question
What financial variables drive the **peso/USD exchange-rate risk premium (ERP)** — the forward-looking compensation a risk-neutral investor demands for holding the (depreciation-biased) peso, defined as the % gap between the option-implied risk-neutral mean and the matched lognormal mean? The paper both (i) *estimates* the ERP from derivatives and (ii) *explains* its dynamics with risk proxies.

## Method & data
- **ERP extraction:** Risk-neutral densities (RNDs) from 3-month (T=0.25) peso/USD options via the **Volatility Function Technique (Malz 1997)** using at-the-money (50-delta) vols plus 25-delta risk-reversals and strangles (skewness/kurtosis). ERP = % difference between the VFT (non-parametric) RND mean and a same-mean/SD **lognormal** density mean (Díaz de León–Casanova 2004 method). Domestic discount = 28-day Mexican CD secondary-market rate; foreign = matched-maturity U.S. CD.
- **Data:** Daily, Bloomberg + UBS (OTC option vols) + CME. Two windows: **01-Jan-2007 → 18-Jun-2015 (2,202 obs)** and **31-Dec-2009 → 18-Jun-2015 (1,256 obs)** — the shorter one chosen because CME **order-flow** data only start in 2009.
- **Regression (first differences, to avoid spurious regression):**
  ΔERP_t = α + β₁ΔVIX + β₂ΔTED + β₃ΔCarry + β₄ΔEMBI + β₅ΔOF + u_t
  where Carry = Credit Suisse **ROCI** carry-trade index, EMBI = JPM EM Bond Index (sovereign risk), OF = net long-short peso futures positions at CME (liquidity/dealer-activity proxy). **White heteroskedasticity-consistent SEs** (ARCH-LM, White, Breusch-Pagan all flagged heteroskedasticity). Two specs: with and without OF.
- **Robustness:** a **2-lag VAR** (lags by Schwarz BIC) treating all variables endogenous, plus **Cholesky impulse-response functions**. An **Andrews-Quandt structural-break test** locates a break at **end-2008**, so the headline regression uses the Jan-2009-on sample.

## Key findings (with numbers)
- **EMBI dominates:** the change in EMBI (sovereign credit risk) has the **largest-magnitude, significant coefficient ≈ 0.1011** on ΔERP — sovereign risk is the top driver. Wald tests confirm the coefficients are statistically different from each other.
- **VIX is second** (after TED in the full text's ordering; VIX is the second-largest in the OF-inclusive spec). Financial-volatility/risk-aversion is a robust ERP driver — consistent with global-financial-cycle intuition.
- **Carry trade is negative:** a higher ROCI (carry strategies more profitable) ⇒ **lower** ERP — because profitable carry pulls demand into the peso, appreciating it and shrinking the premium (economically sensible sign).
- **Order flow significant but small:** ΔOF (net CME peso-futures positioning) is statistically significant yet **small in magnitude** vs. EMBI/VIX; dropping OF leaves results qualitatively unchanged (and avoids its potential endogeneity to the exchange rate).
- **TED:** significant in some specs but **drops out (insignificant)** in the final preferred regression.
- **VAR/IRF agree:** the **largest ERP response is to a one-SD VIX shock** (positive, significant) — financial-volatility shocks move the peso premium most in the dynamic system, corroborating the static OLS that EMBI+VIX are the dominant drivers.
- **ERP level history:** spikes in 2008-09 (peso fell ~19% in Oct-2008), Sep-2011 (Greek crisis), May-2013 (Taper Tantrum); a secular **decline in ERP level and volatility from ~2012 on**.

## Mechanism
The peso ERP is a **risk-aversion / risk-premium price**, not a fundamentals-only object: investors demand more peso compensation when (a) Mexico's sovereign default risk rises (EMBI), and (b) global financial volatility rises (VIX), because integrated markets transmit U.S./global risk aversion into EM currency premia. Carry profitability works the opposite way — it is a *pull* force generating peso demand. Order flow proxies short-horizon dealer/speculative pressure (Evans-Lyons channel) but is a minor driver of the *premium* (vs. its known power over high-frequency *spot* moves).

## -> Gravity application
A **driver map and a ready-made priced state** for the Mexico FX carry leg — feeding A5 (carry+risk-switch) and the L2 regime-detector, with order flow as a (weak) L1/A1 cross-check.
1. **A5 — the ERP is the carry-leg's risk-switch variable.** Gravity's peso carry trade should be conditioned on the option-implied ERP: it is the *market's* forward-looking price of peso tail risk. Rising ERP (driven by EMBI/VIX) = the moment A5 cuts peso exposure; falling ERP = carry-on. The negative carry→ERP sign means crowded-carry compresses the premium — a classic "carry crash" setup the L2 detector should watch for (low ERP + extended ROCI = fragile).
2. **L2 regime-detector — EMBI and VIX are the two state axes for the MEX node.** EMBI (sovereign) is the *largest* driver, VIX the *most dynamically reactive*. Gravity should build the Mexico FX regime on this (sovereign-risk × global-risk) plane; the VAR/IRF result (peso premium jumps most on a VIX shock) tells the engine to treat VIX spikes as the primary regime-flip trigger on this node.
3. **A1/L1 — order flow is a usable but weak detector here.** CME net peso-futures positioning is *significant* for the ERP, validating order flow as a flow proxy on the MEX node — but it is *small* relative to risk drivers, so Gravity should use it as a confirming L1 sensor, not a standalone A1 trigger for the *premium* (it likely carries more signal for the *spot*, per Evans-Lyons, which this paper cites).
4. **L3 — option-implied RND is a cheap, daily, forward-looking observable.** The VFT/risk-reversal-skew construction gives a tradable, high-frequency gauge of peso tail-risk pricing without needing slow custody/flow data — a good real-time input to the L3 signal engine for the FX leg.
5. **Structural-break discipline (L5).** The end-2008 break is a hard warning: estimate Gravity's MEX FX elasticities on regime-homogeneous sub-samples (post-2009), not across the GFC, or the coefficients are unstable.

## Limitations & caveats
- **Purely correlational, single country, single currency pair, daily.** No causal identification; OF endogeneity acknowledged (omitting it doesn't change results, but that is robustness, not identification).
- **ERP is model/assumption-dependent:** rests on the VFT RND and the lognormal-benchmark definition; assumes peso liquidity and counterparty risk are "small/zero" (justified by peso liquidity, but an assumption nonetheless). Only 3-month maturity used (others have data gaps).
- **Structural instability:** the Andrews-Quandt break forces a shorter sample; pre-2009 dynamics differ — so the "drivers" are a post-crisis statement.
- **Drivers are risk *proxies*, not flows** — EMBI/VIX/TED/ROCI are price-based risk gauges; this is not a direct flow-detection study, so it informs *regime/risk-switch* logic more than flow-sensing.
- Commodity/oil prices and regime-switching models explicitly left for future work — likely-relevant omitted variables for a major oil exporter.

## Verdict
**Supporting** — a solid, numbers-grounded determinant map for the **peso FX risk premium** that hands Gravity a ready-made A5/L2 state variable (option-implied ERP) and ranks its drivers cleanly: **sovereign risk (EMBI ≈0.1011) > VIX > carry (−) > order flow (small)**. It does not detect flows or backtest a strategy, so it is a calibration/regime input rather than core engine, but it is the right lens for conditioning the Mexico carry leg and is best paired with the Banxico risk-premium/intraday-volatility notes and the broader carry/global-financial-cycle literature.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
