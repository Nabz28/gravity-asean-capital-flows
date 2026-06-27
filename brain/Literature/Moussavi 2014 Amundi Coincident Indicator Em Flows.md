---
title: "Portfolio Capital Flows: A Simple Coincident Indicator for Emerging Markets"
authors: "Julien Moussavi"
year: 2014
venue: "Amundi Working Paper WP-044-2014"
type: literature-note
category: "Flow Nowcasting Index"
methods: [cointegration, error-correction-model, ADF-PP-unit-root, Granger-causality, HP-filter, z-score]
alpha: [A1, A5, L1, L2]
markets: [global, CHN, IDN, BRA, KOR, TUR, ZAF]
relevance: 4
pdf: "research/papers/moussavi_2014_amundi_coincident_indicator_em_flows.pdf"
tags: [gravity/lit]
---

# Moussavi 2014 — EPFR Coincident Indicator for EM Flows

> **One-line:** An error-correction model maps weekly EPFR fund flows (available 3–9 months before BoP) onto true BoP portfolio flows — $1 of EPFR bond flow ≈ $2.3 of BoP bond flow for All-EMs — and the resulting "Investor Sentiment" index Granger-causes EM equity (MSCI-EM corr 60.8%) and bond returns, but NOT FX.

## Citation
Moussavi, J. (2014). *Portfolio Capital Flows: A Simple Coincident Indicator for Emerging Markets.* Amundi Working Paper WP-044-2014, November 2014.

## The question
True cross-border portfolio flows come from IMF Balance-of-Payments (BoP) data, which is quarterly and lagged 3–9 months — useless for real-time monitoring/trading EM stress. Can a simple, high-frequency proxy built from EPFR fund-flow data *coincidently track* BoP portfolio flows (liability side = non-resident net purchases), and does the resulting flow-based "Investor Sentiment" index carry information about EM asset returns?

## Method & data
- **Target:** liability-side BoP gross portfolio bond & equity flows. **Sample: 29 major EMs** (8 Emerging Asia incl. China/Indonesia, 7 LatAm, 11 Emerging Europe, 3 Other), Q1 2005–Q3 2013. BoP quarterly; EPFR daily/weekly/monthly.
- **Method:** extends Miao-Pant (2012). (1) ADF + Phillips-Perron unit-root tests → most series I(1); bonds more likely I(1), equity flows often stationary in level. (2) Engle-Granger cointegration on OLS residuals → >70% of series cointegrated. (3) **Error-Correction Model** ΔY = γΔX + δε_{t-1} + ν, where Y = BoP flow, X = EPFR flow, δ<0 = speed of adjustment to equilibrium. (4) Build "Investor Sentiment" indices: HP-filter detrend weekly EPFR (λ=270,400) → expanding-window z-score. (5) Granger-causality of sentiment → MSCI-EM (equity), GBI-EM (local bonds), MSCI-EM-Currency (FX), with Citi Economic Surprise Index (CESI-EM) as control.

## Key findings (with numbers)
- **EPFR share of BoP:** EPFR captures **59% of BoP equity flows, 28% of BoP bond flows** on average (it's a sample, not the universe).
- **BoP–EPFR correlation (All-EMs):** full sample bond **77.4%**, equity **85.3%**; rose post-GFC for bonds (60.6% → 75.6%), stable for equity (~82% → 86.8%).
- **ECM long-run multipliers (All-EMs):** +$1 EPFR bond flow → **≈ +$2.3 BoP bond flow** (β=3.50, γ=2.30, δ=−0.40, all sig.); equity ≈ +$1.4. Larger aggregates/EMs fit best.
- **Fit:** average R² ≈ 0.56; bond R² 0.32–0.66, equity R² 0.59–0.83. Bond-flow estimates more accurate than equity; small EMs (e.g. Venezuela) poor.
- **Weekly↔monthly EPFR comparability:** R²≈0.90; scale factor β 1.4–1.6 (bonds), 1.1–1.2 (equity) — weekly EPFR (1-week lag) is a usable real-time proxy.
- **Sentiment vs returns (avg 52-wk rolling corr):** Sentiment index ↔ MSCI-EM **59.3%**; equity-sentiment ↔ MSCI-EM **60.8%**; ↔ MSCI-EM-Currency **50.6%**; bond-sentiment ↔ GBI-EM 21.5%. Flow-sentiment beats CESI-EM macro surprises (~2% corr) at explaining returns.
- **Granger-causality:** All-EMs (and equity) Investor Sentiment **Granger-causes MSCI-EM equity returns**; bond sentiment Granger-causes GBI-EM bond returns. **Neither sentiment nor CESI-EM Granger-causes FX (MSCI-EM-Currency).**
- **Stress episodes flagged (<−2 SD):** mid-2006 (EM sell-off), 2007–08 (subprime), early-2011 (EM slowdown/QE2 end), **mid-2013 (Fed Taper Tantrum, 22 May 2013)**.

## Mechanism
EPFR fund flows are a (biased, sample) subset of total non-resident portfolio flows; because dedicated EM funds move with the broad institutional crowd, EPFR and BoP are cointegrated, so an ECM recovers the BoP flow at high frequency. Flows proxy investor sentiment / risk appetite; sentiment shifts move EM equity and bond prices (flow → price consequence), but FX is buffered by reserve management / intervention, breaking the flow→FX link at this frequency.

## -> Gravity application
A direct **L1 nowcasting recipe + A1/A5 signal validation** at the All-EM and large-EM (incl. Indonesia) level.
- **L1 flow-sensor (nowcast):** the ECM is a concrete, reproducible way for Gravity to convert weekly EPFR (1-week lag) into a real-time estimate of true BoP portfolio flow per country/region — exactly "detect flow, don't forecast it." Use the published scale factors (~2.3 bond, ~1.4 equity for All-EMs) as priors.
- **A1 flow-momentum on EM equity:** the headline result — flow-sentiment *Granger-causes* MSCI-EM equity returns (corr ~60%) — is the price-consequence-of-flow Gravity trades. Strong for equity, weaker for bonds, **absent for FX** → Gravity should weight the EPFR-sentiment signal toward EM equity, not FX.
- **A5 risk-switch / L2 regime:** the z-scored sentiment index crossing −2 SD is a clean risk-off regime trigger (correctly flagged 2013 Taper Tantrum) — usable as Gravity's EM risk-on/off gate.
- **Data-quality guardrail:** quantifies the EPFR-vs-BoP bias (EPFR = 59% equity / 28% bond of BoP) — Gravity must rescale EPFR, never use it raw as the flow magnitude.

## Limitations & caveats
- **Sentiment correlates with *contemporaneous*/coincident returns, not clearly future returns** — the indicator is *coincident* by design (it's literally named that). The paper itself notes markets may take weeks/months to move; Granger-causality here is weak evidence of tradable lead, not strong. Author flags it as a possible *contrarian* signal.
- FX leg is dead (no Granger-causality to MSCI-EM-Currency) — kills A1-on-FX for this data source.
- EPFR is a biased sample (funds only; misses hedge funds, SWFs, direct institutional) — same caveat as the IIF tracker note.
- Quarterly BoP target → coarse identification; small-EM estimates unreliable (low flow variance).
- Practitioner working paper (Amundi), pre-registration era; some robustness/small-EM tables "available upon request" only.
- Look-ahead risk: HP filter + expanding z-score must be applied strictly point-in-time in any backtest (HP filter is two-sided — a real trap here).

## Verdict
**Supporting.** Strong, concrete blueprint for Gravity's EPFR→BoP flow nowcasting (L1) and confirms flow-sentiment → EM equity-return linkage (A1). But it is explicitly a *coincident* indicator with weak forward-predictive claims and no FX signal, and the two-sided HP filter is a backtest hazard — method and equity-flow link are the value, not a turnkey alpha.

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
