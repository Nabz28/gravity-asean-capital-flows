---
title: "US Monetary Policy and the Global Financial Cycle"
authors: "Silvia Miranda-Agrippino, Hélène Rey"
year: 2020
venue: "Review of Economic Studies (87:6, 2754–2776)"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [dynamic-factor-model, Bayesian-VAR, external-instrument-IV, high-frequency-identification, impulse-response]
alpha: [A3, A5, L1, L2]
markets: [global, USA, GBR, EUR]
relevance: 5
pdf: "research/papers/httphelenerey.euContent_DocumentsMirandaAgrippinoRey_REStud_Final.pdf"
tags: [gravity/lit]
---

# Miranda-Agrippino & Rey 2020 — US Monetary Policy & the Global Financial Cycle

> **One-line:** One global factor explains >20% of the variance of risky asset prices worldwide; a +1% US monetary-policy surprise makes that factor fall ~40% (≈8% local stock drop everywhere), risk aversion rise >50%, and global credit/inflows/bank-leverage contract by double-digit percents — and floating exchange rates provide NO insulation.

## Citation
Miranda-Agrippino, S., & Rey, H. (2020). "US Monetary Policy and the Global Financial Cycle." Review of Economic Studies 87(6), 2754–2776.

## The question
Does US monetary policy drive a single "Global Financial Cycle" (GFC) in risky asset prices, capital flows, credit, and intermediary leverage across the world? Is there really *one* global factor in world risky-asset prices, and does a floating exchange rate insulate a country from US-driven financial spillovers (the Mundellian trilemma → Rey's "dilemma")?

## Method & data
- **Stage 1 — Dynamic Factor Model (DFM):** on a large heterogeneous panel of risky asset prices (equities, corporate-bond indices, commodities ex-precious-metals) across North America, Latin America, Europe, Asia-Pacific, Australia. Two panels: 858 series monthly 1990–2012; and 303 series 1975–2010 (US/EU/Japan/commodities). Extracts global/regional/asset-specific factors.
- **Stage 2 — Bayesian VAR with external-instrument identification:** rich-information BVAR(12 lags), monthly 1980–2010, identification step 1990–2010. US monetary-policy shock identified by **high-frequency surprises in fed funds futures (FF4, 3m-ahead) in 30-min windows around FOMC announcements** (Gürkaynak-Sack-Swanson / Gertler-Karadi). Three VARs: (1) 13-var closed US economy; (2) 15-var global with world-aggregate GFC variables; (3) 15-var global restricted to floating-FX countries. IRFs normalized to +1% policy-rate impact, with 68%/90% posterior bands.
- **Stage 3:** a heterogeneous-investor model + bank-level microdata on global-bank risk-taking to interpret the leverage/risk-aversion channel.

## Key findings (with numbers)
- **One global factor exists:** explains **>20%** of common variation in the 858-series panel (and **~60%** in the narrower 303-series long sample). It co-moves tightly (negatively) with VIX/VSTOXX/VFTSE/VNKY; decomposed into realized-volatility and **aggregate-risk-aversion** components.
- **Instrument is strong:** FF4 first-stage F ≈ 18 (domestic), ≈ 15 (global) — robust across open-economy VARs, whereas the Romer-Romer narrative IV collapses (F < 3) in the global VARs.
- **The headline spillover (per +1% US tightening):**
  - Global factor falls **~40% on impact** → if assets loaded equally, ≈ **8% impact decline in the local stock market** everywhere (consistent with the US S&P -~10% and UK/EA market plunges).
  - Aggregate **risk aversion rises >50%** above trend.
  - Dollar (BIS real EER) appreciates ~3–5%; corporate/excess-bond-premium spreads jump on impact (US and abroad).
  - **Global domestic credit, global capital inflows, and global-bank leverage all contract by "several percentage points" — double-digit % at the trough** (e.g., global credit ex-US ~ -15%, inflows to banks ~ -18%, US broker-dealer leverage ~ -30%). Inflows fall then rebound at longer horizons.
- **Floaters get no shield:** restricting to IMF "independently floating" countries, the credit/inflow contractions are *very similar in magnitude* to the full sample — a floating exchange rate does NOT insulate from US-driven GFC spillovers. UK and Euro Area responses (stock plunge, dollar appreciation, spread widening) are remarkably alike.

## Mechanism
The dollar is the dominant funding/invoicing/portfolio currency, so US monetary policy directly changes (a) global banks' funding cost → their leverage/risk-taking (risk-taking channel of Bruno-Shin/Borio-Zhu), and (b) the discount rate and marginal-investor composition for dollar assets worldwide. A US tightening deleverages global intermediaries, raises aggregate risk aversion, depresses the common asset-price factor, and triggers a synchronized retrenchment of cross-border credit and portfolio inflows — the GFC. Because this runs through *financial* (not just trade/FX) channels, exchange-rate flexibility cannot break it.

## -> Gravity application
This is the macro keystone for Gravity's **L2 regime-detector + A3 spillover + A5 risk-switch** — it identifies the single exogenous driver behind synchronized global flows.
- **Master regime variable (L2):** Gravity should build/track a live analog of the *global factor* (or proxy it with VIX/VSTOXX + a dollar index + global risk-aversion) as its top-level risk-on/off regime. A detected fall in the global factor = system-wide risk-off across all 30 countries simultaneously.
- **US MP surprise as the exogenous trigger (A5/L1):** the FF4 high-frequency surprise is a clean, tradable, *exogenous* shock Gravity can compute around every FOMC. A hawkish surprise predicts the entire cascade (factor down, risk aversion up, inflows retrench, dollar up) — Gravity detects the shock and trades the mechanical price consequence (short risky EM equity/FX, long USD) without forecasting flows.
- **Flows are an outcome, not the cause (detect-don't-forecast):** the paper shows inflows *respond* to the US shock — so Gravity's flow-sensor (L1) is downstream; the upstream observable (US MP surprise / global factor) gives an *earlier* read than the flow data itself. This supports a two-tier sensor: lead = US shock/global factor, confirm = realized flows.
- **Kills the "floater is safe" prior (cross-sectional A2):** because floating FX gives no insulation, Gravity should NOT down-weight floating-currency countries when sizing risk-off shorts — the spillover hits them equally. This is a direct guardrail against a naive regime-classification feature.
- **Leverage/risk-aversion as amplifier (L2):** global-bank deleveraging is the propagation mechanism — when intermediary leverage is high entering a tightening, the inflow retrenchment is larger; Gravity can use bank-leverage / risk-aversion state to scale expected spillover magnitude.

## Limitations & caveats
- **Aggregate/world-level**, monthly, 1980–2010 — pre-2013 taper, pre-COVID, pre-2022 hiking cycle; the GFC strength and the floater result could differ in a QT regime. No country-level price elasticities for Gravity's specific 30 names.
- The global factor "has no measurement unit"; the 40%→8% local-stock translation rests on an *equal-loading* assumption — magnitudes are illustrative, not precise per-country gains.
- Identification depends on the FF4 instrument being a pure MP surprise; the "Fed information effect" (Nakamura-Steinsson) can contaminate it — the authors lean on the rich-information VAR to mitigate, but it is an assumption.
- Quarterly credit/inflow/leverage data interpolated to monthly (cubic) — interpolation smooths the true high-frequency dynamics.
- Shows spillover *exists and is large* but does not, by itself, give a tradable timing rule beyond "around FOMC + when global factor turns."

## Verdict
**Core.** This is the single most important macro reference for Gravity's regime layer: it proves a unifying global factor exists, names US monetary policy as its exogenous driver, quantifies the synchronized cascade (factor -40%, risk aversion +50%, credit/inflows/leverage -double-digits), and demolishes the "floating-FX insulation" prior. Gravity should adopt the global factor + US-MP-surprise as its top-tier L2/A5 risk-switch and lead indicator, with realized flows (Froot/Cerutti) as the confirming L1 layer. Pair with Gelos (distributional tail nowcast) and Cerutti (which countries' flows load hardest on the common factor).

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
