---
title: "Empirical Asset Pricing via Machine Learning"
authors: "Shihao Gu, Bryan Kelly, Dacheng Xiu"
year: 2018
venue: "NBER Working Paper No. 25398 (rev. Sep 2019; later Review of Financial Studies, 2020, 33(5))"
type: literature-note
category: "ML & Early Warning Index"
methods: [ML, neural-networks, regression-trees, random-forest, gradient-boosting, elastic-net, PCR, PLS, GLM, variable-importance, out-of-sample-R2]
alpha: [A2, A1, L3, L5]
markets: [USA, global]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw25398w25398.pdf"
tags: [gravity/lit]
---

# Gu, Kelly & Xiu 2018 — Empirical Asset Pricing via Machine Learning

> **One-line:** On ~30,000 US stocks × 60 years with 900+ predictors, **trees and (shallow) neural nets roughly double** the economic value of return forecasts — a NN long-short decile spread earns **out-of-sample Sharpe 1.35 (value-weighted) / 2.45 (equal-weighted)** vs 0.61/0.83 for the OLS benchmark — and the gains come **entirely from nonlinear predictor interactions**; the dominant signals are **price trends (momentum/reversal), liquidity, and volatility**.

## Citation
Gu, S., Kelly, B. & Xiu, D. (2018, rev. 2019). "Empirical Asset Pricing via Machine Learning." *NBER Working Paper No. 25398*, December 2018. JEL C45, C55, C58, G11, G12.

## The question
Risk-premium measurement is fundamentally a **prediction** problem — estimating `E(r_{i,t+1} | F_t)` — but the predictor set is huge (hundreds of correlated characteristics) and the functional form is unknown. Which machine-learning methods best measure equity risk premia out-of-sample, how large are the **economic** gains, where do the gains come from (nonlinearity? interactions?), and **which predictors** actually matter? A comparative horse-race across the ML toolkit on a canonical asset-pricing problem.

## Method & data
- **Data:** **~30,000 individual US stocks, 1957–2016 (60 years)**, monthly. Predictor set = **94 firm characteristics** × 8 aggregate time-series variables (interactions) + **74 industry dummies** = **>900 baseline signals** (some methods expand further via nonlinear transforms/interactions).
- **Methods compared (with regularisation + a strict train/validate/test split, e.g. 18y train / 12y validate / rolling OOS):** OLS (3-char benchmark: size, B/M, momentum), OLS with all predictors, **elastic net**, **principal components regression (PCR)**, **partial least squares (PLS)**, **generalized linear model (GLM, splines, no interactions)**, **regression trees / gradient-boosted trees / random forests**, and **neural networks (1–5 hidden layers)**.
- **Evaluation:** **out-of-sample R²** (stock-level and portfolio/factor-level), **variable importance** (reduction in R² from zeroing each predictor; consistent ranking across methods), Diebold-Mariano tests, and **economic value** via bottom-up S&P 500 market timing and long-short decile-spread portfolio Sharpe ratios. Monte-Carlo simulations isolate linear vs nonlinear/interactive DGPs.

## Key findings (with numbers)
- **OLS with many predictors collapses; shrinkage/dim-reduction rescue it.** 3-char OLS benchmark OOS R² = **0.16%/month**; full OLS goes deeply negative; **elastic net = 0.11%**, **PCR = 0.26%**, **PLS = 0.27%** — high-dimensional linear is at least competitive once over-parameterisation is controlled.
- **Nonlinearity (via interactions) is the prize.** Trees and neural nets reach stock-level OOS R² **0.33%–0.40%/month**. GLM (nonlinear but *no* interactions) fails to robustly beat linear → the gain is specifically from **predictor interactions**, not univariate curvature.
- **Shallow beats deep.** NN performance **peaks at 3 hidden layers** then declines; boosted trees/forests pick shallow trees (<6 leaves on average) — low signal-to-noise + limited data favour shallow models.
- **Portfolio-level R² much higher.** Bottom-up S&P 500 forecast: 3-char OLS = **−0.22%**, GLM = **0.71%**, trees/NN = **1.08%–1.80%/month** (aggregation averages out stock noise). A 3-layer NN gives positive OOS R² for *every* characteristic factor portfolio.
- **Economic gains are large (the headline).** Timing the S&P 500 with NN forecasts → annualised OOS **Sharpe 0.77** vs **0.51** buy-and-hold (+26 ppt). A long-short decile spread on NN stock forecasts → **Sharpe 1.35 (value-weighted) / 2.45 (equal-weighted)**, vs **0.61 / 0.83** for the OLS benchmark — roughly **doubling** the leading regression strategy.
- **All methods agree on the dominant signals:** (1) **price trends** — momentum, industry momentum, short-term reversal (most informative); (2) **liquidity** — market value/size, dollar volume, bid-ask spread; (3) **volatility** — return vol, idiosyncratic vol, market beta, beta². Stable ranking across every method.
- **What ML cannot do:** it measures the conditional expectation well but **does not identify economic mechanisms or equilibria** — those still require structure imposed by the economist.

## Mechanism
Expected returns are a **complex, interactive function** of many characteristics; classical OLS either can't fit it (too few predictors) or overfits (too many). ML wins by combining (i) high-dimensional flexibility, (ii) regularisation to control overfit in a tiny-signal/low-SNR regime, and (iii) efficient search — and the *specific* edge is modelling **interactions** among predictors (size × momentum × volatility, etc.) that linear and additive models miss. Aggregating noisy stock forecasts into portfolios raises the realised signal because idiosyncratic noise averages out.

## -> Gravity application
This is the **methodology / L3 signal-engine and L5 validation blueprint** for Gravity's ML layer — not a flow paper, but the canonical guide for *how to do ML asset pricing without fooling yourself*.
1. **L3 signal-engine architecture (direct):** when Gravity combines its detected-flow features (FX/yield/equity flow proxies) with macro/CEIC drivers, use **shallow trees / boosted trees / 1–3-layer NNs** with **elastic-net-style regularisation** — the paper's evidence that depth and raw OLS both fail in low-SNR financial data is exactly Gravity's regime. Start shallow.
2. **Interactions are the alpha (design principle):** Gravity should deliberately let the model learn **interactions** between flow signals and regime variables (flow × VIX, flow × carry, flow × global-recession state) — the result that GLM (no interactions) fails but trees/NN succeed says the country-level flow→price map is interactive, which is where Gravity's edge over linear scorecards will come from.
3. **L5 validation discipline (the most transferable lesson):** rigid **train/validate/test temporal splits**, report **out-of-sample R²**, and judge models on **economic value (OOS Sharpe of the traded long-short)** not in-sample fit — directly mirrors Gravity's blindfolded-OOS-backtest doctrine. The OLS-with-900-predictors collapse is a standing warning against Gravity over-fitting its cross-country panel.
4. **Variable-importance for feature triage (A2):** adopt the "zero-out-and-measure-R²-drop" importance method to prune Gravity's feature set and confirm signal stability across model families. Note that **momentum, liquidity, volatility** dominate at the stock level — Gravity should ensure its *country/flow* features add value *beyond* these well-known price-trend/liquidity factors (i.e. test flow signals controlling for momentum/vol).
5. **Aggregate to portfolios to lift signal (A2/L4):** the stock→portfolio R² jump (0.4% → up to 1.8%) tells Gravity that **country-basket or regime-bucket forecasts** will be far more reliable than single-name/single-currency forecasts — build the tradable signal at the basket level.

## Limitations & caveats
- **US equities only** — not cross-border flows, not FX/bonds, not EM. The *methodology* transfers; the *specific predictors and magnitudes* do not map to Gravity's flow-detection problem.
- ML "measures, does not explain" — it will not tell Gravity *why* flow moves price; Gravity must keep its economic structure (detect flow → trade consequence) and use ML only for the prediction/combination layer.
- Even the best monthly stock-level OOS R² is **<0.5%** — financial signal is tiny; Gravity should expect modest R² and rely on breadth/portfolio aggregation, not headline R².
- Results are sensitive to the **train/validate/test protocol**; naive cross-validation leaks future information — a real risk for Gravity's panel.
- Heavy compute / hyperparameter tuning; reproducibility and stability across samples require care.

## Verdict
**Supporting (methodology / validation).** The reference implementation for ML in asset pricing and a direct template for Gravity's L3 signal-combination and L5 out-of-sample discipline — shallow-and-regularised, interaction-driven, judged on traded Sharpe, validated with strict temporal splits and variable importance. Peripheral to flow *detection* but load-bearing for *how Gravity turns flow features into a tradable, non-overfit signal*. Cite wherever Gravity builds or defends its ML layer.

**Category:** [[ML & Early Warning Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
