---
title: "Capital Flow Data — A Guide for Empirical Analysis and Real-Time Tracking"
authors: "Robin Koepke, Simon Paetzold"
year: 2020
venue: "IMF Working Paper WP/20/171, Asia & Pacific Department"
type: literature-note
category: "Flow Nowcasting Index"
methods: [meta-study, pseudo-out-of-sample-nowcasting, RMSFE-horse-race, OLS-mapping, dataset-construction]
alpha: [A1, A4, L1, L5]
markets: [global, BRA, CHL, MEX, POL, HUN, IND, KOR, THA, TUR, PHL, ZAF, IDN]
relevance: 5
pdf: "research/papers/koepke_paetzold_2020.pdf"
tags: [gravity/lit]
---

# Koepke & Paetzold 2020 — A Guide to Capital Flow Data
> **One-line:** High-frequency portfolio-flow proxies (IIF, EPFR) are not interchangeable — IIF beats EPFR, daily/weekly beat monthly early in the quarter, and in a nowcasting horse race all proxies cut quarterly-BoP forecast error by ≥80% vs an AR(1) benchmark.

## Citation
Koepke, R. & Paetzold, S. (2020). *Capital Flow Data — A Guide for Empirical Analysis and Real-Time Tracking.* IMF Working Paper WP/20/171, August 2020.

## The question
Which capital-flow datasets exist, how do they conceptually differ (especially high-frequency portfolio-flow proxies vs balance-of-payments truth), how has data choice biased the empirical literature, and which proxy best tracks official BoP flows in real time?

## Method & data
- **Meta-study:** classifies 88 academic studies (1993–2019) and 111/220 policy reports (since 2010) by data source, frequency, and push-vs-pull focus.
- **KP dataset:** constructs a free monthly portfolio-flow dataset for 18 EMs (mostly from 2010), built from national sources to be broadly BoP-consistent (residency-based, transaction-value, no valuation effects). Equity/debt split.
- **Nowcasting "horse race":** dependent variable = quarterly BoP portfolio flows (2010:Q1–2019:Q2). Predictors = cumulative within-quarter sums of each proxy (daily IIF, weekly EPFR, monthly EPFR, monthly IIF tracker, KP monthly). Single-regressor OLS `BoP_q = c + β·capflow_sum_ij`, re-estimated pseudo-OOS each quarter; evaluated by RMSFE in % of GDP. Benchmark = AR(1) with constant.

## Key findings (with numbers)
- **Proxies disagree hugely on level:** 2010:Q1–2019:Q2 average quarterly gross inflows to EMs ≈ **$11bn (EPFR)** vs **$68bn (IIF tracker)** vs **$71bn (IMF BoP)**. Same turning points, very different magnitudes.
- **Nowcasting:** all proxies have significant predictive content — **RMSFEs ≥80% lower than the AR(1) benchmark**. IIF consistently beats EPFR; expressed as a share of absolute average quarterly flows, IIF outperforms EPFR by ~20% early in the quarter and ~50% by quarter-end. Daily IIF improves sharply once ~20–30 days of data accumulate; monthly IIF tracker overtakes daily only after the second monthly release.
- **KP dataset quality:** covers ~46% of total EM BoP flows (53% equity, 44% debt). Correlations with quarterly BoP (All-EM, 2010–2019): equity — IIF Monthly 0.86, **KP 0.85**, EPFR 0.67, IIF Daily 0.81; debt — IIF Monthly 0.83, EPFR 0.68, **KP 0.64**, IIF Daily 0.57. Country-level equity correlations near 1.00 for Brazil/Turkey/Thailand; EPFR country-level is weak (India equity EPFR 0.18 vs KP 0.94).
- **Data choice biases the literature:** fund-flow (EPFR) data, used by ~14% of academic studies, are by construction subject to benchmark/common effects, which **overstates the role of "push" factors**. High-frequency studies disproportionately find push dominance; low-frequency studies find pull.

## Mechanism
BoP records residency-based transactions at market value with no valuation effects. EPFR measures flows into a *sample* of mutual/ETF funds (top-down country allocation, valuation-change-to-zero assumption, institutional investors underrepresented), so it captures a benchmark-driven slice of investor behaviour rather than total non-resident flows. IIF stitches national-source data that often *is* the input to official BoP, hence its tighter BoP fit. The frequency-bias result follows because weekly push-factor fluctuations cancel out at longer horizons, so push looks dominant only at high frequency.

## -> Gravity application
This is the **L1 flow-sensor design manual** and an **L5 validation reference**. Concretely:
1. **Proxy selection:** for detecting non-resident portfolio flow, prefer IIF/national-source (BoP-consistent) data over EPFR fund flows; treat EPFR as a *benchmark/push* signal, not a clean flow measure. The KP dataset (free, 18 EMs) is a usable backbone for building flow features where Gravity lacks paid feeds.
2. **Nowcasting template:** the cumulative-within-quarter-sum → OLS-map → pseudo-OOS RMSFE protocol is exactly the L1 nowcasting harness — use daily/weekly proxies to nowcast slower official flow truth, and gate any feature on beating an AR(1) benchmark (≥80% RMSFE reduction is the bar to clear).
3. **A1/A4 caution:** because EPFR loads on common (push) factors, a flow-momentum signal (A1) or mechanical/benchmark-rebalancing signal (A4) built on EPFR will be cross-sectionally contaminated by the global factor — net it out before cross-sectional A2 use.

## Limitations & caveats
- This is a **data guide, not an alpha paper** — no trading strategy, returns, or Sharpe; purely measurement and nowcasting accuracy.
- KP/IIF monthly data are **revised** for the latest 1–2 months, which mechanically flatters their measured forecast errors (the authors flag this).
- KP covers only 18 EMs and ~46% of BoP flows; debt coverage and some proxy countries (Sri Lanka equity corr 0.30, South Africa 0.64) are weak.
- Nowcasting sample is short (2010–2019, ~30 quarters) with growing in-sample size; robustness extension adding VIX/UST yields did *not* consistently improve RMSFE.

## Verdict
**Core (infrastructure).** Not a signal source, but it defines the measurement substrate Gravity's entire flow-detection thesis rests on: which proxy to trust, how to nowcast slow truth from fast data, and the standing warning that fund-flow data manufacture spurious "push" dominance. Read before wiring any flow feed into L1.

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Research Foundation]] · [[Alpha Engine]] · [[Feasibility Verdict]]
