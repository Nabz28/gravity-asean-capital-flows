---
title: "Leading Indicators of Currency Crises"
authors: "Graciela Kaminsky, Saul Lizondo, Carmen M. Reinhart"
year: 1998
venue: "IMF Staff Papers, Vol. 45 (1), March 1998, pp. 1-48"
type: literature-note
category: "ML & Early Warning Index"
methods: [signals-approach, noise-to-signal-ratio, nonparametric, threshold-percentile, event-study]
alpha: [L2, L5, A5]
markets: [global]
relevance: 4
pdf: "research/papers/httpsmpra.ub.uni-muenchen.de69811MPRA_paper_6981.pdf"
tags: [gravity/lit]
---

# Kaminsky-Lizondo-Reinhart 1998 — Leading Indicators of Currency Crises ("KLR signals")
> **One-line:** The canonical early-warning "signals approach": across 76 currency crises in 20 countries (1970-95), the **real exchange rate is the single best leading indicator with a noise-to-signal ratio of 0.19**, while four variables (real-rate differential 0.99, imports 1.16, bank deposits 1.20, lending/deposit rate 1.69) carry ≥1.0 noise and should be discarded.

## Citation
Kaminsky, G., Lizondo, S., & Reinhart, C. M. (1998). "Leading Indicators of Currency Crises." *IMF Staff Papers*, 45(1), 1-48. (Scanned image PDF; read via page-image OCR.)

## The question
Can a system of macro/financial indicators issue advance "signals" that a currency crisis is likely within a defined horizon, and *which* indicators have the best track record (anticipate crises while sending few false alarms)? The paper both surveys ~25 prior empirical studies and applies its own nonparametric "signals" methodology (building on Kaminsky & Reinhart 1996).

## Method & data
- **Sample:** 76 currency crises across **15 developing + 5 industrial countries, monthly, 1970-1995**.
- **Crisis definition:** an *index of exchange market pressure* = weighted average of monthly % change in the bilateral exchange rate (vs USD/DEM) and the *negative* of % change in gross international reserves (weighted to equalize conditional variance). A crisis = months where this index exceeds its mean by **>3 standard deviations** (with a high-inflation-episode adjustment splitting samples at 150% inflation).
- **Signals approach (nonparametric):** monitor 15 indicators. For each, a country-specific **threshold** is set at the optimal percentile (grid-searched over the 10th-20th percentile of each indicator's distribution) that **minimizes the noise-to-signal ratio**. A deviation past threshold = a "signal." A signal followed by a crisis within the **24-month signaling horizon** is a *good signal*; one not followed by a crisis is *noise (false alarm)*.
- **Scorecard (A/B/C/D matrix):** A = good signals, B = false alarms, C = crises missed, D = correct quiet months. **Adjusted noise-to-signal ratio = [B/(B+D)] / [A/(A+C)]** — a value-of-information metric; lower is better, and ≥1.0 means the indicator adds no predictive value.

## Key findings (with numbers)
From Table 1, the **adjusted noise-to-signal ratios** (15 indicators, ranked best→worst):
- **Real exchange rate (deviation from trend) — 0.19** (best by far; good signals in 25% of pre-crisis months)
- Banking crisis — 0.34
- Exports — 0.42
- Stock prices — 0.47
- M2 / international reserves — 0.48
- Output — 0.52; "Excess" real M1 balances — 0.52
- International reserves — 0.55
- M2 multiplier — 0.61
- Domestic credit / GDP — 0.62
- Real interest rate — 0.77; Terms of trade — 0.77
- **Real interest-rate differential — 0.99; Imports — 1.16; Bank deposits — 1.20; Lending/deposit rate — 1.69** → these four ≥1.0, "introduce excessive noise" and are dropped.
- **Conditional vs unconditional probability:** for every useful indicator the probability of a crisis *conditional on a signal* P(crisis | signal) = A/(A+B) exceeds the unconditional P(crisis) = (A+C)/(A+B+C+D); the gap (col. 7) is positive for all retained indicators (e.g. ~39 percentage points for the real exchange rate). This higher conditional probability is mathematically equivalent to adjusted noise/signal < 1.
- **Persistence / compounding:** signals issued by the *six best* indicators carry a higher conditional crisis probability than signals from weaker ones — multiple simultaneous signals raise the crisis odds, motivating a composite index.

## Mechanism
A currency crisis is preceded by an *abnormal* macro-financial configuration: an overvalued real exchange rate, weakening exports/output, asset-price and banking-sector deterioration, and reserve drawdowns relative to broad money (M2/reserves). Each indicator departing from its "normal" range is a fragment of evidence; the signals approach is essentially a transparent, per-indicator Bayesian filter that converts these departures into a crisis probability without imposing a parametric logit/probit form.

## -> Gravity application
This is a **regime-detector (L2)** and **validation (L5)** template, not a flow detector. Gravity's core rule is "detect flow, never forecast it" — KLR forecasts crises, so it sits one layer out, as a **risk-off / sudden-stop regime classifier** that arms or disarms the trading layers. Concrete uses: (1) port the **noise-to-signal ratio** as the selection/weighting metric for *which* macro X-variables (CEIC) enter Gravity's L2 regime score — keep only inputs with adjusted noise/signal < 1, discard the rest exactly as KLR drops the bottom four. (2) The **real-exchange-rate-deviation indicator (0.19)** is the cheapest, highest-value crisis sensor — wire REER-gap into the per-country dossier as a kill-switch that flips A5 carry off and biases A1 toward outflow-momentum shorts. (3) The **A/B/C/D confusion matrix + 24-month-horizon scoring** is a ready-made backtest scaffold for L5: evaluate any Gravity regime signal by its good-signal / false-alarm split rather than raw hit-rate. (4) Crisis = exchange-market-pressure >3σ (FX move + reserve loss) is a clean, reproducible label for the worst-case flow-reversal events Gravity must survive.

## Limitations & caveats
- It **forecasts** (crisis probability), which is exactly what Gravity refuses to do directionally — useful only as a regime/risk gate, never as a trade trigger.
- All thresholds and the "optimal" percentile are **in-sample grid-searched** to minimize noise/signal — genuine out-of-sample crisis prediction is materially weaker (a critique the authors themselves note about EWS models).
- Monthly frequency and a 24-month horizon are far too slow for Gravity's tradable-flow detection; the value is the *methodology*, not the cadence.
- Sample is 1970-95, pre-dating the modern ETF/electronic-FX flow regime; indicator rankings may not be stable today.
- Crisis dates are dated *ex post*; the EMP-index construction (weights, 3σ cut, inflation split) is somewhat arbitrary and sensitive to the reserve series.

## Verdict
**Supporting.** Foundational and rigorous, but it is a crisis-*forecasting* paper, orthogonal to Gravity's detect-don't-forecast spine. Its enduring contributions to the build are two transferable tools — the **noise-to-signal feature-selection metric** and the **good-signal/false-alarm backtest matrix** — plus a validated REER-gap risk gate for L2/L5. Not a core alpha source.

**Category:** [[ML & Early Warning Index]]
**Related:** [[Feasibility Verdict]] · [[Research Foundation]] · [[Alpha Engine]]
