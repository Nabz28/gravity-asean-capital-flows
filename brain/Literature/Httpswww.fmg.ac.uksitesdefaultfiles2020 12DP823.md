---
title: "Tracking Biased Weights: Asset Pricing Implications of Value-Weighted Indexing"
authors: "Hao Jiang, Dimitri Vayanos, Lu Zheng"
year: 2020
venue: "FMG/LSE Discussion Paper No. 823 (Paul Woolley Centre WP No. 73); later JFE"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [continuous-time-equilibrium-model, time-series-regression, Fama-MacBeth, portfolio-sorts, spanning-tests]
alpha: [A4, A1, A2, L3]
markets: [USA]
relevance: 5
pdf: "research/papers/httpswww.fmg.ac.uksitesdefaultfiles2020-12DP823.pdf"
tags: [gravity/lit]
---

# Jiang 2020 — Tracking Biased Weights (Value-Weighted Indexing)

> **One-line:** Flows into S&P 500 index funds push up large-cap prices disproportionately and *predict* a high future return of the small-minus-large index portfolio — a 1-SD past flow forecasts +2.82%/quarter, and within the index small-minus-large earns ~10%/year (no such effect outside the index).

## Citation
Jiang, H., Vayanos, D., & Zheng, L. (2020). *Tracking Biased Weights: Asset Pricing Implications of Value-Weighted Indexing.* FMG Discussion Paper 823 / Paul Woolley Centre WP 73, December 2020.

## The question
What does the growth of passive (value-weighted) indexing do to the *cross-section* of prices within an index? Standard CAPM logic says index inflows either do nothing (uniform active→passive switch) or raise high-beta stocks most (new participation). The paper asks whether the data instead show a systematic distortion driven by value-weighting on top of noise-trader-distorted prices.

## Method & data
- **Theory:** Continuous-time equilibrium model (builds on Buffa-Vayanos-Woolley 2020). Three agent types — experts (unconstrained), non-experts (must track the index), and noise traders (exogenous demand). Key object: *risk-adjusted net supply* (RANS). Price is a decreasing, **convex** function of RANS, so equal share-demand from index buying raises low-RANS (high noise-demand) stocks more in percentage terms.
- **Empirics:** S&P 500 stocks, **July 2000 – June 2019**. Returns/accounting from CRSP + Compustat; index-fund assets/flows from ICI (mutual funds) and CRSP (the 3 plain-vanilla S&P 500 ETFs: SPY, IVV, VOO). Quarterly aggregate flow series; monthly stock returns.
- Index-fund ownership of S&P 500 rose from ~2.5% to >6% over the sample; AUM tripled from <$500bn to >$1.5tn.
- Methods: time-series regressions of small-minus-large (SMB-SP) return on contemporaneous and lagged flows (with VIX split), concentration regressions (cross-sectional SD of weights, HHI), decile portfolio sorts, Fama-MacBeth cross-sectional regressions, and SMB-SP vs Fama-French SMB spanning tests.

## Key findings (with numbers)
- **Contemporaneous flow effect (H1):** a 1-SD rise in Flow1,contemp (=0.14%) is associated with a **−3.56%/quarter** contemporaneous decline in the equal-weighted small-minus-large return (slope −25.47). Flows push large-cap prices up more than small-cap.
- **Predictive flow effect (H1):** a 1-SD rise in past Flow2 (=0.20%) predicts **+2.82%/quarter** future small-minus-large return (slope 14.01). Effects ~2–4× stronger in high-VIX quarters.
- **Concentration (H2):** flows raise index-weight concentration (positive, significant); a 1-SD rise in Dispersion predicts **+4.17%** small-minus-large return two quarters ahead, **adj R² 19.1%**; predictive power persists 6–7 quarters.
- **Size effect within index (H3):** Decile-1 (smallest weight) earns **1.16%/month** vs Decile-10 **0.37%/month** → spread **0.79%/month** equal-weighted (0.81% value-weighted), significant at 1%. After CAPM-beta adjustment the alpha spread is **0.58–0.61%/month**. Annualizes to ~10%/year.
- **Distinct from classic size (H4):** SMB-SP *spans* Fama-French SMB (alpha 0.57–0.59%/mo, significant) but not vice-versa (FF alpha ≈ −0.04%, insignificant). No January seasonality (unlike classic size). Fama-MacBeth log(index-weight) t-stat = −2.95 univariate, strengthening to **−3.45** multivariate. Outside the index the same portfolio-weight slope is ~1/5 the size and insignificant (t = −0.80).
- In the earlier 1964–2000 sample the within- and outside-index size effects were nearly identical (slopes −0.118 vs −0.119); over time the within-index effect strengthened to −0.171 while the outside effect vanished (→ +0.002).

## Mechanism
Noise-trader demand inflates favored stocks; because value-weighted indices weight by market cap, those overvalued stocks get *over*-weighted. Index inflows buy an equal number of shares of every constituent, but since price is convex in RANS, the same share-demand raises the already-distorted (large, low-RANS) stocks more in percentage terms — exacerbating the distortion. Reversal then makes small-minus-large predictably positive going forward.

## -> Gravity application
This is a foundational **A4 (mechanical/index-rebalancing flows)** result with a clean **A1/A2** trading edge for Gravity's signal engine (L3). Concretely: (1) when Gravity's L1 flow-sensor detects inflows into a *country* index/ETF (the cross-border analog of S&P 500 fund flows), expect the **largest-cap constituents to be pushed up disproportionately** — so the contemporaneous flow→price map is non-uniform across the cross-section. (2) The *predictive* leg is directly tradeable: detected past inflows + rising index-weight **concentration** forecast a positive small-minus-large reversal (here adj R² ~19% at 2-quarter horizon) — a market-neutral **A2 long-small/short-large within-index** overlay, strongest when volatility is high (ties to L2 regime-detector: scale the signal up in high-VIX regimes). Use index-weight concentration (cross-sectional SD or HHI of the country basket) as a standalone L1 state variable. Honors the core rule: we *detect* the flow and trade the mechanical price consequence; we do not forecast the flow.

## Limitations & caveats
- US S&P 500 only; the within-index size effect and the convex-RANS channel may not transplant cleanly to thinner EM indices with different microstructure and float adjustments.
- Reverse causality (performance-chasing into a large-cap-driven index) is a real concern for the contemporaneous regression; authors only *partly* address it by including the index return.
- Quarterly aggregate flow series → limited N; ETF dollar flows are *inferred* from CRSP NAV changes, not observed.
- The noise-trader vs no-noise-trader identification rests on which hypotheses jointly hold, not a clean instrument.

## Verdict
**Core.** Provides both the mechanism and a directly portable predictive signal (flow + concentration → small-minus-large reversal) for Gravity's index/ETF flow-consequence trades, plus a strong theoretical justification for treating value-weighted index demand as cross-sectionally non-neutral.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
