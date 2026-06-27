---
title: "Machine-learning Growth at Risk"
authors: "Tobias Adrian, Hongqi Chen, Max-Sebastian Doví, Ji Hyung Lee"
year: 2025
venue: "IMF / arXiv:2506.00572 (econ.GN)"
type: literature-note
category: "ML & Early Warning Index"
methods: [ML, quantile-regression, QPCR, variable-selection, pseudo-OOS, GARCH, random-forest]
alpha: [A2, L2, L5]
markets: [USA]
relevance: 4
pdf: "research/papers/imf_2025_machine_learning_growth_at_risk.pdf"
tags: [gravity/lit]
---

# Adrian, Chen, Doví & Lee 2025 — ML Growth-at-Risk

> **One-line:** A selection-based ML quantile method (QPCR) nowcasts the 5%-tail of US industrial-production growth with the lowest mean quantile error (MPE 1.462×10⁻³, beating LASSO-QR 1.692 and GARCH 1.599) and — crucially for Gravity — lets you *decompose* tail risk into clean, look-ahead-free, sector-specific financial / labour / housing indices.

## Citation
Adrian, T., Chen, H., Doví, M.-S. & Lee, J. H. (2025). *Machine-learning Growth at Risk.* IMF; arXiv:2506.00572v1 [econ.GN], May 2025.

## The question
Standard Growth-at-Risk (GaR, Adrian-Boyarchenko-Giannone 2019) regresses growth quantiles on a single aggregate Financial Conditions Index (FCI). That FCI (a) may not aggregate information optimally, (b) is uninterpretable (which component drives risk *now*?), (c) misattributes non-financial effects to "financial," and (d) embeds look-ahead bias via Kalman-filter smoothing. Can a high-dimensional ML method instead select the *individual* macrofinancial drivers of downside risk, and build sector-specific, look-ahead-free indices?

## Method & data
- **Method: Quantile Partial Correlation Regression (QPCR)** — a variable-screening ML quantile method (Ma-Li-Tsai 2017; Chen-Lee 2024) that iteratively picks predictors most predictive of the τ-quantile *conditional on already-selected predictors and their high-correlation "confounding set."* Handles p > T, has variable-selection-consistency guarantees under time-series (β-mixing) data, mitigates the correlated-predictor failure of LASSO, and keeps QR's interpretability (linear coefficients) and distribution-free robustness.
- **Target:** τ = 0.05 quantile of one-month-ahead US **industrial-production (IP) growth** (chosen over quarterly GDP because tail-quantile selection needs many obs; IP-GDP corr = 0.75).
- **Data:** FRED-MD monthly, Jan 1971 – Oct 2024; each rolling window = **420 obs, 111 predictors**; pseudo-OOS one-step forecasts from Jan 2006 → Oct 2024 = **225 OOS predictions**. Transforms per McCracken-Ng.
- **Benchmarks:** ℓ1-QR, SCAD, MCP (penalized QRs), QRF (two random-forest variants), GARCH(1,1)-AR(1). Evaluated by mean quantile prediction error (MPE) + Diebold-Mariano.

## Key findings (with numbers)
- **Forecasting (Table 2, MPE ×10⁻³, τ=0.05):** QPCR **1.462**, QRFM 1.449, QRFATW 1.480, GARCH 1.599, ℓ1-QR 1.692, MCP 1.759, SCAD 1.769. QPCR beats all penalized-QR and GARCH (DM stats negative; SCAD −2.017 significant); statistically tied with the non-linear random forests but with full interpretability + theory.
- **Simulations (Table 1):** with T=500, p=110 (monthly-like) all selection methods recover the 5 true predictors at ~0.80–0.97 frequency; **QPCR has the lowest false-selection rate (~1.2–2.2 vs 7–15 for ℓ1-QR/SCAD/MCP)**. With T=100, p=220 (quarterly-like) *all* methods fail (~0.10 hit rate) — justifying monthly IP over quarterly GDP.
- **Drivers of US downside risk** collapse to four groups (after IP lag): **capacity utilisation** (CUMFNS); **labour market** (UNRATE, CLAIMSx, PAYEMS, hours); **housing** (HOUST, PERMIT); **financial** (commercial-paper spread CP3Mx/COMPAPFFx, Treasury-FedFunds spreads TB3/6SMFFM, Aaa spread, **VIX**). Labour + housing are *consistently* selected; financial variables (CP spread, VIX) spike in selection during GFC and Covid/2022 inflation surge.
- **Quantified magnitudes (controlling for all others):** +1 SD unemployment → lowers the 5%-tail of IP growth by **up to ~0.5pp**; +1 SD commercial-paper spread (recent hiking cycle) → lowers the 5%-tail by **~1pp**. Six-month-T-bill-minus-FedFunds widening (yield-curve steepening) → *lower* vulnerability.
- **Sector indices:** QPCR-built targeted FCI / labour / housing indices correlate most with their natural benchmarks (NFCI, payrolls, Case-Shiller) but are near-orthogonal to other sectors. The NFCI, by contrast, is significantly correlated with labour + housing benchmarks → it smuggles non-financial signal. The targeted FCI is built pseudo-OOS so it is **look-ahead-free**.

## Mechanism
Downside growth risk is multi-sourced: labour slack (supply shocks → recession risk), tight short-term firm financing (CP spread → weaker investment), housing cycles (pre-2016, before macroprudential tightening), and acute financial stress (VIX/spreads in GFC/Covid). A single FCI blurs these; QPCR's partial-correlation conditioning isolates each sector's *marginal* tail contribution net of the others.

## -> Gravity application
This informs Gravity's **L2 regime-detector and L5 validation**, and the cross-sectional A2 feature engineering — not the flow sensor itself.
- **L2 regime / risk-switch:** QPCR is a ready template for a *country-level downside-risk nowcaster*. Replace US IP growth with a target Gravity cares about (e.g. local equity-drawdown tail, or "flows-at-risk" quantile) and feed a wide macrofinancial panel; the method selects which drivers matter *this month*, giving a time-varying, interpretable risk-on/risk-off gate that A5 (carry + risk-switch) can use to cut exposure pre-stress.
- **A2 features without multicollinearity death:** QPCR's confounding-set screening is exactly the tool for building cross-sectional country-ranking features from highly correlated macro series — it avoids the unstable, arbitrary selection LASSO produces on collinear flow/macro predictors.
- **L5 look-ahead discipline:** the paper's pseudo-OOS index construction (never fit on the whole sample) is the gold-standard Gravity must copy to avoid the FCI look-ahead trap; directly relevant to Gravity's blindfolded-backtest doctrine.
- **VIX + CP-spread as cheap risk-off triggers:** confirms VIX and short-term funding spreads as the highest-signal financial-stress predictors — use as Gravity's global risk-regime inputs.

## Limitations & caveats
- **US-only.** Every result is on US IP growth + FRED-MD. Transfer to EM / Indonesia is asserted ("framework readily adapted") but not demonstrated; EM data is shorter and noisier (their own sims show small-T tail selection fails).
- It is a **growth/recession-risk** model, not a flow-detection or trading model — no Sharpe, no portfolio, no FX. Gravity must repurpose the *method*, not the *findings*.
- Targets the 0.05 tail at monthly frequency — coarse for execution; gives regime context, not trade timing.
- QPCR is linear-in-selected-predictors; genuinely non-linear tail dynamics are captured only as well as random forests (with which it merely ties).
- Coefficient signs can be unstable (capacity utilisation flips sign over time) — interpretability is real but not uniform.

## Verdict
**Supporting.** Not about cross-border flows or trading, so peripheral to the flow-sensor core — but a high-quality, directly portable methodology for Gravity's L2 regime detector and L5 validation: variable-selection-consistent quantile ML, sector-decomposable risk, and an explicit look-ahead-free, pseudo-OOS construction Gravity should emulate.

**Category:** [[ML & Early Warning Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
