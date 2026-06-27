---
title: "The Dynamic Relationship between Stock Prices and Exchange Rates: evidence for Brazil"
authors: "Benjamin M. Tabak"
year: 2006
venue: "Banco Central do Brasil Working Paper Series No. 124"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [bivariate-VAR, granger-causality, nonlinear-causality-Hiemstra-Jones, cointegration-Engle-Granger, cointegration-Gregory-Hansen, Zivot-Andrews-break, GARCH, impulse-response]
alpha: [A3, A1, L1, L3]
markets: [BRA, USA]
relevance: 3
pdf: "research/papers/tabak_stock_prices_exchange_rates_brazil.pdf"
tags: [gravity/lit]
---

# Tabak 2006 — Stock Prices ↔ Exchange Rates Lead-Lag in Brazil

> **One-line:** In Brazilian daily data (1994–2002, N=1,922), equity prices *linearly* Granger-cause the BRL exchange rate (Wald 48.6, p<0.01) with a **negative** sign (portfolio/flow channel), while the exchange rate only causes equities *nonlinearly* (traditional channel) — equity is the better predictor of FX, not the reverse, and the peak impact lands ~1 day after the shock and dies in 3–4 days.

## Citation
Tabak, B. M. (2006). *The Dynamic Relationship between Stock Prices and Exchange Rates: evidence for Brazil.* Banco Central do Brasil Working Paper Series No. 124, November 2006, pp. 1-37.

## The question
Which way does causality run between an emerging-market equity index and its currency, and is the relationship linear or nonlinear? Two competing theories: (i) the **traditional approach** — FX leads equities (devaluation changes firm competitiveness, asset/liability values, profits → equity value); (ii) the **portfolio/flow approach** — equities lead FX with a *negative* correlation (rising stocks pull foreign capital inflows that appreciate the currency; falling stocks → lower money demand/rates → capital outflow → depreciation). Brazil is a clean natural experiment because after the Jan-1999 float the Real *depreciated 49.51%* (14 Jan–3 Mar) while the BOVESPA simultaneously *rose 59.34%* (+4,097 pts) — the opposite of the Asian-crisis co-movement, plausibly via ADR arbitrage and an "overvalued currency" belief.

## Method & data
- **Data:** Bloomberg daily closes, IBOVESPA and BRL/USD, 1 Aug 1994 – 14 May 2002, **N = 1,922** observations. Full sample plus two sub-periods split at the regime break: 1994–Jan 1999 (crawling peg) and Jan 1999–2002 (float). On 13 Jan 1999 the Real fell 8.53% in a single day.
- **Integration/break tests:** ADF + KPSS (both series I(1)); Zivot-Andrews endogenous-break unit-root test.
- **Cointegration:** Engle-Granger 2-step and Gregory-Hansen (endogenous break) — to decide whether a VECM error-correction term is needed.
- **Linear causality:** bivariate VAR on first differences, Bayesian Schwarz lag selection, Wald Granger tests; impulse-response functions (IRFs). Robustness: add S&P 500 return and Δ fed funds rate as omitted-variable controls (Caporale-Pittis critique).
- **Nonlinear causality:** GARCH(1,1)/IGARCH(1,1) filtering to strip volatility and linear dependence, then the **Hiemstra-Jones (1994)** nonparametric nonlinear Granger test on the residuals.

## Key findings (with numbers)
- **No cointegration / no long-run link.** ADF levels S=−2.31, ER=−2.84 (both fail to reject unit root); ZA break tests S=−3.36, ER=−4.0*. Engle-Granger and Gregory-Hansen residual tests all fail to reject non-cointegration → VAR in differences, no ECM.
- **Linear Granger (Table 4):** S → ER Wald = **48.58*** (p=0.00) full sample, 17.30* (1994–99), 51.98* (1999–2003) — equities strongly lead FX throughout. ER → S = **0.81 (p=0.37, insignificant) full sample**, but 5.19** (sub1) and 3.93** (sub2) — bidirectional only in sub-periods.
- **Sign is negative (portfolio channel).** IRF Panel A (FX response to a +1 stock-return shock) is negative at all horizons: full-sample day-2 = −0.0490*, day-3 = −0.0116*, fading to 0 by day 5–6. Volatility-filtered IRF: day-2 = −0.2048*, peak at day 2, gone by day 4–5.
- **Equity predicts FX far better than vice-versa (Table 9).** Adding lagged equities raised the FX-forecast R² by **+43.99%** (p=1) / **+39.47%** (p=2); on volatility-filtered series the lift was huge (+145.8% / +140.7%). Adding lagged FX lifted the equity forecast by at most **~20%** (and −3.6% at p=1). FX has "little forecasting power for stock prices."
- **GARCH:** ARCH+GARCH persistence α+β ≈ 0.98–0.99 (full sample), significant in all sub-periods; IGARCH needed only for sub-period 1.
- **Nonlinear Granger (Table 10, Hiemstra-Jones):** ER → S is significant for the full sample (TVAL = 2.95*, 2.65*) and both sub-periods (e.g. 1999–2003 TVAL = 3.87*, 3.32*) — i.e. **FX nonlinearly leads equities** even though it doesn't linearly. S → ER nonlinear is mostly weak/insignificant in the float era.
- **Net:** equities → FX is the dominant *linear, negative* channel (flow/portfolio); FX → equities survives only *nonlinearly* (traditional). Both approaches hold; nonlinearity is not a volatility artifact (series were vol-filtered).

## Mechanism
The negative equity→FX link is the **portfolio-rebalancing / capital-flow channel**: rising BOVESPA attracts foreign equity inflows that appreciate the Real (and vice-versa on sell-offs → outflows → depreciation). Tabak explicitly ties the nonlinearity to foreign capital: BOVESPA "has depended heavily on foreign capital," net inflows are "highly volatile" (Fig 3), and nonlinearities "could arise from the behavior and influence of foreign capital, which is dependent on world liquidity, global risk aversion." He invokes Krugman-Miller (1993) stop-loss dynamics — when FX breaches a threshold, traders dump risky domestic assets, and the BCB's dollar-indexed bond issuance re-channels some of that pressure into the FX-linked bond market rather than spot FX.

## -> Gravity application
Direct support for **A3 (lead-lag / spillover)** and the **L1 flow-sensor → L3 signal-engine** pipeline in an EM equity↔FX pair.
- **Equity moves are a leading, tradable signal for the currency, not the reverse.** Concretely: in an EM like Brazil (and by analogy Indonesia/IDX↔IDR), use *yesterday's local equity-index return* as a same-pair predictor of *today's FX direction* — the negative sign means equity-up → currency-strength. This is exactly Gravity's "detect flow, trade the consequence": the equity rally is the *observable footprint* of the inflow; the FX move is the consequence we trade.
- **Horizon discipline for L4 execution:** peak impact is **~1 trading day** after the shock and decays within **3–4 days**. So any A3 FX signal sourced from equity flow is a *very short-horizon* trade — size and exit accordingly; do not hold the FX leg into week 2.
- **Don't expect a long-run anchor.** No cointegration → no mean-reverting equilibrium spread to fade; this is a momentum/impulse signal (A1/A3), not a stat-arb convergence trade. Keep it out of any cointegration-based pairs book.
- **Regime gate for L2:** linear equity→FX held in *every* regime, but FX→equity flipped between linear (peg) and nonlinear-only (float). The regime detector should down-weight any "FX leads equity" rule in floating regimes unless a nonlinear model is used.
- **Robustness lesson:** including S&P 500 and Δ fed funds left the lead-lag unchanged — i.e. the equity→FX flow signal is *not* just a proxy for the global (US) push factor, so it can coexist with A5 risk-switch / push-factor controls without collinearity wiping it out.

## Limitations & caveats
- **Old, low-frequency for the claim:** daily 1994–2002 data; the dynamics are sub-5-day, so daily sampling barely resolves the peak — Tabak himself says intraday data is needed and that the relationship "must be assessed employing high-frequency data." Gravity's tradable edge would require intraday confirmation he never provides.
- **Pure in-sample causality, no OOS / no P&L.** R² *uplift* (Table 9) is framed as "predictable portion," but there is **no out-of-sample backtest, no transaction costs, no Sharpe** — predictability ≠ profitability. The forecast R² levels are tiny in absolute terms (FX ΔR² ≈ 0.04–0.06).
- **Nominal, not real, FX; only the IBOVESPA index** (no cross-section) — so it informs A3 timing but not A2 cross-sectional selection.
- **Brazil-specific structural channel** (dollar-indexed bond issuance, ADR arbitrage, capital-control history) may not transfer cleanly to other Gravity countries.
- Hiemstra-Jones nonlinear test is known to over-reject in later literature (Diks-Panchenko 2006) — the "FX nonlinearly leads equity" result should be treated cautiously.
- Sub-period labels are inconsistent in the tables ("1999-2003" vs a sample ending May 2002), a minor data-hygiene flag.

## Verdict
**Supporting.** Clean, well-identified evidence that EM equity flows lead the currency with a negative sign over a 1–4 day horizon — exactly Gravity's A3/L1 thesis that price footprints of portfolio flows are detectable and the consequence is tradable. But it is in-sample, daily, single-pair, and produces no Sharpe; it justifies *building* an equity→FX lead-lag sensor for EM pairs and sets the horizon (≤4 days, peak day-1), not a turnkey strategy. Useful as a country-level (Brazil) building block and a methodological template (vol-filter before testing nonlinear lead-lag), not a core engine paper.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
