---
title: "Empirical Asset Pricing via Machine Learning"
authors: "Shihao Gu, Bryan Kelly, Dacheng Xiu"
year: 2020
venue: "Review of Financial Studies, 33(5): 2223-2273"
type: literature-note
category: "ML & Early Warning Index"
methods: [ML, neural-networks, gradient-boosted-trees, random-forest, elastic-net, PCR-PLS, cross-validation]
alpha: [A2, A1, L3, L5]
markets: [USA]
relevance: 4
pdf: "research/papers/httpsdachxiu.chicagobooth.edudownloadML.pdf"
tags: [gravity/lit]
---

# Gu Kelly Xiu 2020 — Empirical Asset Pricing via Machine Learning
> **One-line:** Across ~30,000 US stocks over 1957-2016 with 900+ predictors, trees and neural nets roughly *double* linear-model performance — a VW long-short decile spread on NN forecasts earns OOS Sharpe 1.35 (EW 2.45) vs OLS 0.61/0.83, and the entire gain comes from nonlinear predictor *interactions*; the dominant signals are momentum, liquidity, and volatility.

## Citation
Gu, S., Kelly, B. & Xiu, D. (2020). "Empirical Asset Pricing via Machine Learning." *Review of Financial Studies*, 33(5): 2223-2273. doi:10.1093/rfs/hhaa009. JEL C52, C55, C58, G17.

## The question
Can machine learning meaningfully improve measurement of equity risk premiums (conditional expected excess returns E[r_{i,t+1}|F_t]) relative to the linear regression methods that dominate empirical asset pricing — and if so, which methods, and what economic features (nonlinearity, interactions) drive the gains?

## Method & data
- **~30,000 individual US stocks, 1957-2016 (60 years), monthly.** Predictor set: **94 firm characteristics** × interactions with **8 aggregate time-series variables** + **74 industry dummies** = **900+ baseline signals** (some methods expand further via nonlinear transforms).
- Comparative "horse race": OLS (and OLS-3: size/value/momentum), penalized linear (**elastic net**), dimension reduction (**PCR, PLS**), generalized linear with splines, **gradient-boosted regression trees**, **random forests**, and **neural networks** (1 to 5 hidden layers).
- Strict protocol: recursive **training / validation / testing** split (validation used for tuning/regularization, true OOS testing thereafter). Performance measured by monthly OOS R² and by portfolio Sharpe ratios.

## Key findings (with numbers)
- **OOS monthly stock-level R²:** OLS with full 900+ predictors -> predictability *vanishes* (overfit); elastic net -> +0.11%; PCR/PLS -> 0.26%/0.27%; **trees and neural nets -> 0.33%-0.40%** (best). Plain OLS-3 benchmark fails out of sample once the full predictor set is used.
- **S&P 500 market timing:** simple linear model R² = −0.22% (worse than mean); GLM bottom-up = 0.71%; NN with 3 layers gives positive OOS R². **NN-timed S&P 500 Sharpe 0.77 vs buy-and-hold 0.51** (+26 ppts).
- **Cross-sectional long-short (decile spread on NN forecasts):** **VW Sharpe 1.35, EW Sharpe 2.45**; analogous OLS strategy: VW 0.61, EW 0.83 — ML *more than doubles* it.
- **Neural-net performance peaks at ~3 hidden layers** (shallow > very deep); boosted trees / RF favor few leaves and shallow depth.
- **Mechanism of the gain:** Monte-Carlo shows linear methods win when the DGP is linear/additive, but trees & NNs win decisively when predictors enter via **nonlinear transforms and pairwise interactions** — confirming the empirical gain is from interactions.
- **Dominant predictors (consistent across all methods):** (1) price trends — momentum, industry momentum, short-term reversal; (2) liquidity — market value, dollar volume, bid-ask spread; (3) volatility — total/idiosyncratic vol, market beta, beta². Gains concentrate in small/illiquid stocks.

## Mechanism
Risk premiums are swamped by unforecastable news, so squeezing signal requires (a) many weak predictors and (b) flexible functional forms that capture nonlinear interactions, while (c) regularization prevents the overfit that kills OLS in high dimension. ML delivers all three; the economically meaningful edge is the interaction structure linear factor models cannot represent.

## -> Gravity application
Informs **L3 (signal-engine), A2 (cross-sectional L/S), A1 (momentum), and L5 (validation)** — this is the methodological backbone for how Gravity should combine its flow signals. (1) Gravity's L3 should be a **regularized, interaction-capturing learner (gradient-boosted trees or a shallow ~3-layer NN)**, not a linear factor stack — its flow features (ETF creation/redemption, FX order flow, foreign-holding changes, carry, regime state) almost certainly enter *nonlinearly and interactively* (e.g. flow matters more in low-liquidity / risk-off regimes — exactly Bhattacharya-O'Hara's Props 3-4). (2) Adopt the **train/validate/test recursive protocol verbatim** as Gravity's L5 validation discipline — the paper is a master-class in avoiding the in-sample overfit that plagues factor research. (3) The dominant-predictor finding (momentum + liquidity + volatility) tells Gravity these *must* be control features so the flow signal earns *incremental* alpha over known anomalies. (4) Sharpe 1.35 VW is a realistic *ceiling* for a well-built cross-sectional ML engine and a benchmark Gravity's A2 leg should be measured against.

## Limitations & caveats
- US equities only, monthly — no FX, no bonds, no cross-border flows, no EM; Gravity must re-estimate everything on its own (smaller, noisier) data.
- Predictor set is firm *characteristics*, not *flow* variables — the paper validates the *method*, not Gravity's specific signals.
- OOS R²'s are tiny in absolute terms (0.3-0.4%/month); economic value depends on breadth across thousands of names — Gravity's narrower country/ETF universe has far fewer independent bets, so realized Sharpe will be lower.
- Net-of-cost performance and capacity (especially in the small/illiquid names where the edge lives) are not the focus; turnover/cost discipline is essential before porting.

## Verdict
**Supporting (methodological core).** Not a flow paper, but the definitive blueprint for *how Gravity's L3 signal-engine and L5 validation should be built* — regularized, interaction-aware ML with rigorous OOS discipline, controlling for momentum/liquidity/volatility — and a credible Sharpe benchmark for the cross-sectional leg.

**Category:** [[ML & Early Warning Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
