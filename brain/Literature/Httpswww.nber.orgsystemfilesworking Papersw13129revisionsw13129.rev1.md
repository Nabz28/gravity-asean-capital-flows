---
title: "The Cross-Section of Foreign Currency Risk Premia and Consumption Growth Risk: A Comment"
authors: "Craig Burnside"
year: 2007
venue: "NBER Working Paper No. 13129 (rev. July 2007); American Economic Review comment"
type: literature-note
category: "Backtest & Validation Index"
methods: [two-pass-cross-sectional-regression, GMM, beta-estimation-correction, Shanken-correction, cross-sectional-R2-critique]
alpha: [A5, L5]
markets: [global]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw13129revisionsw13129.rev1.pdf"
tags: [gravity/lit]
---

# Burnside 2007 — Currency Risk Premia & Consumption Risk: A Comment

> **One-line:** Lustig-Verdelhan's "87% of carry-portfolio variation explained by consumption risk" collapses to R² ≈ 0.34 (or negative without the constant) once you correctly count the constant as a pricing error and correct standard errors for estimated betas — none of the factor risk premia survive, because carry returns are essentially *uncorrelated* with the consumption factors.

## Citation
Burnside, C. (2007). *The Cross-Section of Foreign Currency Risk Premia and Consumption Growth Risk: A Comment.* NBER Working Paper 13129, May/July 2007.

## The question
Lustig & Verdelhan (2007) claim a consumption-based (durable + nondurable + market) linear SDF prices the cross-section of currency carry portfolios with R²≈0.87. Burnside asks: does the model actually explain the cross-sectional spread, or is the high R² an artifact of (a) mislabeling the regression constant and (b) ignoring sampling uncertainty in first-pass betas?

## Method & data
- Re-estimates LV's exact two-pass procedure on their own data: 8 currency portfolios sorted on interest-rate differential vs the US; factors = nondurable consumption growth, durables growth, value-weighted market return; log-linearized Yogo (2006) SDF.
- **Pass 1:** time-series regressions Re_it = a_i + β'_i f_t + ε → factor betas. **Pass 2:** cross-sectional Re_i = (const) + β̂'_i λ + u → factor risk premia λ.
- Critiques: (1) the second-pass constant is a *pricing error for the risk-free rate* and must be counted in the R² and in the test of pricing errors; (2) Pass-2 standard errors must correct for β̂ being a generated regressor (Shanken 1992 correction / GMM that replicates point estimates); (3) VARHAC GMM standard errors for first-pass betas.

## Key findings (with numbers)
- **First-pass betas are essentially zero.** Joint test that all consumption betas = 0 has **p = 0.81**; durables p = 0.62; market p = 0.37; all betas jointly p = 0.64. SDF betas: joint test m_i = 0 for all i has p = 0.44–0.50 across three calibrations. No significant covariance between factors and returns.
- **The R² is constant-driven.** With the constant counted in predicted returns: R² = 0.87, pricing-error p = 0.483 (LV's claim). Correctly counting the constant as pricing error → **R² ≈ −2.6** and pricing-error **p = 0.001** (reject). Estimating without the constant → factor risk premia shrink, none significant, **R² = 0.34**, model rejected below 1%.
- **The constant is a ~−3%/yr risk-free-rate pricing error**, statistically large (t = 3.4 when betas treated as known). The fitted SDF mispricing line implies an SDF-mimicking portfolio earning −1.7% vs the theoretical +0.29%.
- LV's calibrated b vector (b_c=6.74, b_d=23.3, b_r=0.31) and two-pass b (b_c=−21.0, b_d=130, b_r=4.46) imply **economically implausible structural parameters** (negative marginal utility / negative intertemporal elasticity of substitution); the constructed SDF is negative in 38% of observations.
- **Corrected inference:** factor risk premia are significant *only* in cases where the R² is negative — i.e., the apparent significance is spurious.

## Mechanism
Risk-based explanations of carry require genuine spread in cov(factor, return) across portfolios. That spread is statistically absent here. A high cross-sectional R² with a freely-estimated, large constant tells you the *constant* (not the risk factors) does the explaining; and treating estimated betas as known massively overstates the precision of factor risk premia.

## -> Gravity application
This is a **methodology / validation (L5) discipline paper** that directly governs how Gravity is allowed to claim that **A5 (carry + risk-switch)** signals are "risk-explained" or that any cross-sectional factor model "works." Concrete rules to bake into Gravity's L5 backtest harness: (1) **Never report a cross-sectional R² without forcing the constant into the predicted returns and the pricing-error test** — an unconstrained constant inflates fit. (2) **Always Shanken/GMM-correct standard errors for generated (estimated) betas** before declaring a factor priced; naïve OLS t-stats lie. (3) For any carry or risk-premium attribution, first check that signals have *significant covariance* with the proposed risk factor (joint beta test) — if betas are jointly zero, the premium is *unexplained* and should be treated as a flow/anomaly edge, not a risk compensation. (4) Treat carry excess returns as alpha to *harvest* (consistent with A5), not as fair compensation, until a properly-corrected risk model survives. It is the empirical-rigor backbone behind trusting Gravity's own t-stats.

## Limitations & caveats
- It is a *comment*, not a standalone dataset — entirely within LV's 8-portfolio sample; doesn't propose an alternative model (does so in companion work, e.g. Burnside et al. peso-problem paper).
- Conclusions are about *consumption-risk* explanations specifically; silent on other rationales (crash risk, intermediary/funding factors) that later literature finds more promising.
- Small N (8 portfolios) makes all cross-sectional inference fragile — which is partly the point.

## Verdict
**Supporting (methodological core for L5).** Not a tradeable signal, but an indispensable guardrail: it shows exactly how cross-sectional asset-pricing fit gets over-claimed, and hard-codes the corrections (constant-as-pricing-error, generated-regressor SE correction, beta-spread test) that Gravity's validation layer must apply before trusting any carry/factor result.

**Category:** [[Backtest & Validation Index]]
**Related:** [[Feasibility Verdict]] · [[Alpha Engine]] · [[Research Foundation]]
