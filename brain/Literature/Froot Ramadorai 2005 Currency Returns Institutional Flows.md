---
title: "Currency Returns, Intrinsic Value, and Institutional-Investor Flows"
authors: "Kenneth A. Froot, Tarun Ramadorai"
year: 2005
venue: "Journal of Finance, 60(3): 1535-1566"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [panel-VAR, return-decomposition, impulse-response, jackknife-SE, Monte-Carlo, variance-decomposition]
alpha: [A1, A2, A3, A5, L1, L3, L5]
markets: [global, USA, JPN, GBR, EUR, KOR, IDN, PHL, TWN, POL, MEX]
relevance: 5
pdf: "research/papers/froot_ramadorai_2005_currency_returns_institutional_flows.pdf"
tags: [gravity/lit]
---

# Froot & Ramadorai 2005 — Currency Returns, Intrinsic Value & Institutional Flows

> **One-line:** Institutional FX flows are bound up with the **transitory** component of currency moves, **not the permanent (intrinsic-value) component**: daily flow-return correlation ≈ 25-28% for majors, the flow/return correlation **peaks at ~43-45% around 20 trading days (1 month) then crosses zero at ~300 days (~1.2 years) and turns negative** — flows positively forecast returns short-horizon, negatively long-horizon. This is the empirical map of *how long Gravity's flow-driven edge lasts before it reverses*.

## Citation
Froot, K. A. & Ramadorai, T. (2005). "Currency Returns, Intrinsic Value, and Institutional-Investor Flows." *Journal of Finance*, 60(3): 1535-1566. (Revision of NBER WP 9101.)

## The question
Three competing views of how flows relate to currency value: **(a) strong flow-centric** — flows correlate with *permanent* intrinsic-value news (Kyle-style private info); **(b) weak flow-centric** — flows relate only to *transitory* deviations from intrinsic value (price pressure, demand shocks); **(c) fundamentals-only** — flows are unrelated to value. Which holds? Requires separating permanent from transitory return components, which no prior FX flow study had done.

## Method & data
- **Exact return decomposition** (FX analogue of Campbell-Shiller, but exact not approximate because currency returns are log-linear in interest rates): unexpected excess return `r − E[r] = νiv − νer`, where **intrinsic-value news νiv = innovation in cumulated future real interest differentials** (permanent) and **expected-return news νer = innovation in cumulated future required returns** (transitory). Long-run PPP imposed in expectation.
- **Panel VAR** in `z = [r, f, d, δ]` (return, flow-normalized-by-own-SD, real interest differential, real exchange rate). 65-trading-day lag (3 months, SBC-chosen), lags grouped (days 2-5, 6-10, 11-21, 22-43, 44-65) for tractability. Constant Π across currencies within a subsample. Delete-1 jackknife SEs.
- **Data:** **State Street Corp custodial FX transactions** (~$7tn institutional AUM), **18 currencies + Euroland, 1,735 trading days, June 20 1994 – Feb 9 2001** (daily). Includes EM relevant to Gravity: **Korea, Indonesia, Philippines, Taiwan, Singapore, Mexico, Poland, India, South Africa**. Returns measured vs estimated funding baskets, not just USD.

## Key findings (with numbers)
- **Daily flow-return correlation:** majors ≈ **27.8%** (range 15-38%: UK 38%, Euroland 33%, Japan 31%, Switzerland 26%, Canada 15%); all-18 panel ≈ **9.6%**. (Lower than EL2002's ~25%+ interdealer-count correlation because institutions sometimes provide liquidity via limit orders.)
- **Correlation rises to a 1-month peak then reverses:** naive flow/return correlation **peaks ≈ 43% (majors) / ~18% (all) at ~20 trading days**, statistically-significant positive non-contemporaneous correlation over ~2-70 days (majors), **crosses zero at ~300 trading days (~1.2 yr)**, and goes **negative** at 3+ year horizons. Country table ρ̂20: Euroland 0.52, Japan 0.56, UK 0.51, Mexico 0.39, Poland 0.30, Taiwan 0.28, Korea 0.12.
- **Expected-return (transitory) shocks dwarf intrinsic-value (permanent) shocks:** for majors, SD of long-horizon expected-return shocks = **200%** of intrinsic-value-shock SD; all-countries = **247%**. Permanent component is only **~15-20% of total return variance**.
- **Overreaction coefficient** β_over = 1 − 0.04 + 0.27 = **1.23 (majors)**; **1 − 0.34 + 0.89 = 1.55 (all)** — currencies underreact ~34% short-horizon (momentum) then overreact ~89% long-horizon (reversal).
- **Flows are uncorrelated with intrinsic-value (permanent) shocks** (column-4 covariances all insignificant) but strongly tied to transitory component. Price-impact cell ≈ 28% (majors) / 9% (all); short-term **trend-chasing ≈ 29% / 15%**; **anticipation** positive short-horizon, reliably **negative** beyond 30 days.
- **Flows are strongly autocorrelated** (~17% majors, higher for some Asian currencies — Korea 22%, Indonesia 21%) — persistence supports momentum signals.
- **Intrinsic-value news IS significantly correlated with real interest differentials** — so the permanent component is the one tied to fundamentals; the large transitory component obscured that link in prior Meese-Rogoff-style tests.

## Mechanism
Institutional flows generate *transitory* price pressure / demand shocks that push the currency away from intrinsic value, creating short-run momentum (under-reaction over ~1 month) that later reverses (over-reaction unwinding over ~1+ years). Flows trend-chase recent *permanent* shocks (buy after good intrinsic-value news) but **sell into transitory appreciations** (when appreciation comes from falling expected returns) — i.e. institutions partly distinguish permanent from transitory, contradicting the naive "dumb trend-chaser" caricature. The permanent component is small and fundamentals-linked; the dominant transitory component is flow-linked.

## -> Gravity application
This paper is the **horizon map and the strongest support for Gravity's weak-flow-centric premise** — flows have real, tradable, but *transitory* price consequences. Primary source for A1, A2, A3, A5, and L5 holding-period calibration.
1. **A1 flow-momentum holding period (the key takeaway):** the flow/return correlation **peaks at ~20 trading days and decays to zero by ~300 days**. This is a direct, multi-currency empirical estimate of *how long to hold* a detected-flow position: the edge is maximal at ~1 month and is gone (then negative) by ~1 year. Gravity should size hold windows around this profile and **exit/flip before the long-horizon reversal**.
2. **A3 lead-lag / anticipation:** flows positively forecast returns over ~2-70 days, negatively beyond — the empirical signature of momentum-then-reversal Gravity's A3 layer is trying to harvest. The country-level ρ̂h table gives per-market horizon profiles (Japan persists much longer; Euroland/Poland reverse sooner).
3. **A5 risk-switch & A2 cross-section:** because the dominant component is transitory/risk-driven (expected-return shocks 2-2.5x intrinsic-value), Gravity's edge lives in the risk-premium/denominator channel, not in forecasting fundamentals — consistent with "detect flow, don't forecast fundamentals." The cross-country breadth (18 currencies) directly supports A2 market-neutral cross-sectional flow ranking.
4. **L5 validation — the permanent/transitory decomposition is a template:** Gravity should separate the *transitory price consequence it can trade* from the *permanent fundamental move it cannot detect via flow*. FR2005's VAR decomposition is the method to prove a Gravity signal lives in the transitory bucket (good — tradable and mean-reverting) vs the permanent bucket (untradeable via flow).
5. **EM coverage:** Korea, Indonesia, Philippines, Taiwan, Poland, Mexico are all in-sample — directly relevant to Gravity's country dossiers; note EM flow autocorrelation is *higher* (Korea 22%, Indonesia 21%), strengthening momentum there.

## Limitations & caveats
- **One custodian (State Street), 1994-2001.** Institutional custodial flow ≠ total cross-border flow; reflects real-money (pension/mutual) more than leveraged/hedge or official flows.
- **Panel pools coefficients across currencies** (constant Π within subsample) — masks heterogeneity; individual-currency long-horizon estimates are noisy (7-year sample, cross-section does the heavy lifting at long horizons).
- Intrinsic-value news is a VAR *residual* — measurement error biases the overreaction coefficient toward 1 and could understate true under/overreaction.
- Inflation data monthly (smoothed into daily), introducing Granger-timing blur in the real-rate channel.
- The long-horizon reversal is statistically weak for some panels (point estimate negative, often indistinguishable from zero) — the "edge gone by 1 year" is robust; "edge turns reliably negative" is softer.

## Verdict
**Core.** With EL2002, one of the two pillars of Gravity's feasibility case — it proves institutional flows drive a *transitory, tradable* currency move, supplies the crucial **horizon profile (peak ~1 month, gone ~1.2 yr, then reverses)** that sets Gravity's holding periods, covers 18 currencies including key EM, and gives the permanent/transitory decomposition L5 should adopt. The single best reference for *when* a detected-flow position should be entered and exited.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
