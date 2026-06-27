---
title: "Forecasting Fuel Prices with the Chilean Exchange Rate (summary)"
authors: "Pablo Pincheira-Brown; Nabil Jarsun"
year: 2020
venue: "MPRA Paper No. 105056 (Universidad Adolfo Ibáñez Business School working paper / summary)"
type: literature-note
category: "Cross-Sectional Allocation Index"
methods: [time-series, Granger-causality, nested-OOS-forecast-evaluation, ENCNEW, HAC-OLS]
alpha: [A3, A1, L3]
markets: [CHL, global]
relevance: 4
pdf: "research/papers/pincheira_forecasting_with_chilean_exchange_rate.pdf"
tags: [gravity/lit]
---

# Pincheira 2020 — Forecasting Fuel Prices with the Chilean Peso

> **One-line:** The CLP (a copper-driven commodity currency of a net *oil importer*) Granger-causes next-month oil, Brent, gasoline, propane and heating-oil returns out-of-sample — ENCNEW up to 21.5*** vs RW/AR/futures benchmarks, OOS-R² up to 0.129 — proving a tradable lead from one country's FX to a co-moving global asset.

## Citation
Pincheira-Brown, P. & Jarsun, N. (2020). "Forecasting Fuel Prices with the Chilean Exchange Rate" (summary). MPRA Paper No. 105056, posted 31 Dec 2020. Business School, Universidad Adolfo Ibáñez.

## The question
Can the Chilean peso — the floating currency of a copper exporter that is *not* a player in global fuel markets and is in fact a net oil importer — predict the returns of crude oil and oil-derivative products (gasoline, propane, heating oil) in-sample and out-of-sample? I.e., does the Commodity Currencies Hypothesis (CCH) extend from the home commodity (copper) to *other commodities the currency is not directly tied to*, via cross-commodity co-movement?

## Method & data
- **Theory:** present-value model of the nominal exchange rate (Campbell-Shiller 1987) → CCH (Chen-Rogoff-Rossi 2010/2014): the FX rate, being a forward-looking discounted sum of fundamentals, can Granger-cause the future commodity price even though economic causation runs commodity→FX.
- **Data:** monthly, Oct 1999–Dec 2019 (start = Chile's pure-float adoption), **243 price obs / 242 return obs**. CLP/USD and LME metals index from Thomson Reuters Datastream; WTI/Brent/propane/gasoline/heating-oil + WTI futures from EIA; copper from the Chilean Copper Commission. Daily sampled to month-end.
- **Predictor construction (after Pincheira & Hardy 2019):** six lagged monthly CLP returns aggregated into two quarterly distributed lags (ER(-1..-3) and ER(-4..-6)) → only two CLP parameters per model (parsimony).
- **5 nested benchmark specifications** each augmented with the two CLP lags: AR(1), RW, no-change/DRW, a crude-oil **futures spread** model, and a **Non-Oil** model using LME-index lags.
- **Tests:** in-sample Wald test of H0: both CLP coefficients = 0, HAC (Newey-West) SEs. Out-of-sample **ENCNEW** test of Clark & McCracken (2001) for equal population MSPE in nested models; expanding window, P/R = 2 (first 1/3 estimation, last 2/3 evaluation). Goyal-Welch (2008) OOS-R².

## Key findings (with numbers)
- **In-sample (Non-Oil spec, Table 2):** both CLP distributed lags significant for *every* fuel; second lag strongest. ER(-1..-3) coefficients −0.235 to −0.336; ER(-4..-6) coefficients −0.422 to −0.614 (all negative). Wald p-values 0.001–0.013 (reject "no CLP info" at ≤5% for all fuels). R²: WTI 0.141, Brent 0.128, Heating oil 0.119, Gasoline 0.078, Propane 0.044 (U-shape).
- **Out-of-sample (Table 3, ENCNEW, crit. values 1.914/2.889/5.107 at 10/5/1%):** CLP beats *all five* benchmarks for *all* fuels. WTI 14.8–21.5***; Brent 14.4–20.6***; Heating oil 11.1–21.5***; Gasoline 7.8–11.8***; Propane 2.18*–9.02*** (weakest, but still rejects). Hardest benchmark to beat is Non-Oil/LME (as expected, since LME already captures cross-commodity co-movement).
- **OOS-R² (Goyal-Welch, Table 4, vs updating-constant):** Heating oil 0.129, WTI 0.109, Brent 0.106, Gasoline 0.054, Propane 0.036 — positive for every fuel, i.e. genuine finite-sample gain, not just a population-MSPE artifact.
- **Sign:** CLP coefficients are *negative* (a CLP appreciation, i.e. CLP/USD falls, predicts *higher* future fuel returns) — same sign as Pincheira-Hardy (2019) for copper.

## Mechanism
Two channels combine: (1) **CCH / present-value lead** — the forward-looking CLP impounds expected copper (and thus broad commodity) fundamentals before they show up in spot commodity prices; copper ≈ 48% of Chilean exports and a similar share of FDI, so CLP is exquisitely copper-sensitive. (2) **Co-movement + dollar effect** — fuels are highly positively correlated with copper, and both are USD-denominated, so a stronger USD (weaker CLP) depresses commodity demand/prices (Akram 2009). Because copper and fuels co-move, a currency that leads copper also leads fuels — *even for a country with no fuel-export interest*. Negative sign: stronger CLP (anticipating commodity-dollar inflows) → higher subsequent commodity returns.

## -> Gravity application
This is a clean, quantitative template for **A3 (lead-lag / spillover)** in the **L3 signal-engine**, with an A1 (flow-momentum) flavor:
1. **Currency-leads-asset spillover primitive:** Gravity's A3 layer can use a country's FX as a *forward-looking sensor* of where co-moving global assets go next. The exact construction is portable — aggregate 6 monthly FX-return lags into 2 quarterly distributed lags (2 params, parsimonious, HAC errors) and test incremental predictive power with **ENCNEW** vs RW/AR benchmarks. Adopt ENCNEW + Goyal-Welch OOS-R² as the L5 validation gate for any lead-lag signal (real OOS test, nested-model-correct distribution).
2. **CHL country-dossier signal:** CLP/USD is a usable leading indicator for the copper complex and, by co-movement, the broader commodity block — directly relevant to commodity-heavy markets in the Gravity universe (e.g., IDN/ZAF/CHL equity and FX sensitivity to metals). Detected metal-price moves → CLP → other-commodity prices is a tradable chain.
3. **Detect-not-forecast compliance:** the FX rate is an *observed* forward-looking aggregator of fundamentals (we detect what the currency already says), so using CLP as a signal does not violate Gravity's no-forecasting-flow rule — we read price, not predict flow.
4. **Magnitude realism for sizing:** OOS-R² ≈ 0.04–0.13 monthly is the realistic ceiling for cross-asset FX-lead signals — set L4 position sizing and Sharpe expectations accordingly; this is a *weak-but-real* edge, not a high-IC signal.

## Limitations & caveats
- **This file is the author's "summary," not the full paper** — full tables (all 5 in-sample specs, the 60/40 split robustness) are "available upon request" and absent here; only Model-5 in-sample and P/R=2 OOS are shown.
- Authors flag the standard nested-OOS caveat: ENCNEW tests *population* MSPE; "remarkable predictive ability… may not translate into accurate forecasts" in finite samples — hence the modest OOS-R² (0.04–0.13). Real-money edge is small.
- Monthly frequency, single currency, single sample (1999–2019, one float regime) — no multi-country panel, no regime/structural-break analysis, no transaction costs.
- In-sample R² for propane/gasoline is low (0.04–0.08) and propane is the weakest OOS (ENCNEW 2.18*), so the co-movement channel is uneven across derivatives.
- Predictability ≠ profitability after costs; no trading-strategy P&L is reported.

## Verdict
**Core (methodologically) / supporting (signal).** The *method* — FX-as-forward-aggregator, quarterly-distributed-lag parsimony, ENCNEW + Goyal-Welch nested-OOS validation — is a directly adoptable blueprint for Gravity's A3 lead-lag engine and L5 validation. The *CHL signal itself* (CLP leading the commodity complex, OOS-R² ~0.1) is a genuine but weak edge worth including in the CHL/commodity dossier. Strong evidence, honest about its small finite-sample magnitude.

**Category:** [[Cross-Sectional Allocation Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
