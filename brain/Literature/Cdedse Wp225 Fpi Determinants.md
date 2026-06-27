---
title: "Foreign Portfolio Investment Flows to India: Determinants and Analysis"
authors: "Pami Dua, Reetika Garg"
year: 2013
venue: "Centre for Development Economics, Delhi School of Economics, Working Paper No. 225 (Feb 2013); published in World Development 59 (2014)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [ARDL, bounds-test, cointegration, GARCH-volatility, DFGLS-unit-root, Granger-causality-ECM]
alpha: [A1, A5, L1, L2]
markets: [IND]
relevance: 4
pdf: "research/papers/cdedse_wp225_fpi_determinants.pdf"
tags: [gravity/lit]
---

# Dua & Garg 2013 — India FPI Determinants (Portfolio-Balance ARDL)
> **One-line:** Over 1995M10-2011M10, India's monthly net FPI rises with the BSE Sensex (LR coef .000368, p=.002) and an appreciating NEER (+.183, p=.004), falls with EM-MSCI (−.0051, p=.021) and FX-volatility (−.379, p=.036) — confirming that domestic equity, the currency, and substitution-vs-peer-EMs are the *pull* levers a flow-sensor should watch.

## Citation
Dua, P. & Garg, R. (2013). "Foreign Portfolio Investment Flows to India: Determinants and Analysis." CDE Working Paper No. 225, Delhi School of Economics. (Journal version: *World Development*, 59, 16-28, 2014.)

## The question
What macro factors drive monthly portfolio flows to India, and do the disaggregated components — FII flows vs ADR/GDR flows — respond to the *same* drivers? Grounded in a Fernández-Arias / Montiel **portfolio-balance (push-pull) arbitrage** model.

## Method & data
- **Sample:** monthly, Oct-1995 to Oct-2011 (~193 obs). Dependent vars (US$ bn): aggregate net FPI, net FII, net ADR/GDR.
- **Regressors:** BSE Sensex (S), NEER 36-country export-based (e), reserves/imports ratio (R/M, creditworthiness), MSCI EM net index (regional substitution), interest-rate differential 3m India T-bill − 3m LIBOR (i−i*), domestic IIP growth (y), OECD IIP growth (y*), **GARCH-estimated NEER volatility** Vol(e), plus a sub-prime-crisis dummy.
- **Method:** **ARDL bounds-test cointegration** (Pesaran-Shin-Smith 2001) — valid with mixed I(0)/I(1) regressors; DFGLS/ADF/PP/KPSS unit-root pre-tests; long-run coefficients + ECM-based Granger causality. Chosen over OLS (Gordon-Gupta) precisely to handle endogeneity.

## Key findings (with numbers)
- **Bounds test rejects no-cointegration** for every spec (e.g. FPI Model II F(7,156)=5.21 > 3.646 upper bound at 95%).
- **Aggregate FPI long-run coefs (Model II, p-values):** BSE **+.000368 [.002]**, NEER **+.1832 [.004]**, MSCI **−.005096 [.021]**, i−i* +.1361 [.110, ns], IIP growth y **+.1190 [.010]**, Vol(NEER, GARCH) **−.3787 [.036]**.
- **FII coefs (Model II):** BSE +.000339 [.003], NEER +.1351 [.026], MSCI −.004899 [.022], **i−i\* +.1424 [.080]** (sig at 10% — debt-component sensitivity), y +.1011 [.018], Vol(e) −.3824 [.026]. FII ≈ aggregate FPI because FII dominates the book.
- **ADR/GDR coefs (Model IV):** BSE +.000018 [.000], NEER +.0354 [.000], y +.0109 [ns], **foreign growth y\* −.0169 [.007]** (sig). Crucially MSCI, i−i*, reserves and FX-vol are **insignificant** for ADR/GDR.
- **Reserves/imports** is insignificant for *all* components (creditworthiness doesn't move flows in-sample). **ECM Granger causality:** every retained driver Granger-causes its flow (e.g. BSE→FPI χ²=106.6, p=.000; FX-vol→FPI χ²=77.4).

## Mechanism
Foreign investors arbitrage expected host return (equity performance + FX appreciation as a second return channel) against home opportunity cost, scaled by creditworthiness. A rising NEER adds currency-gain return; FX volatility adds uncertainty and repels flow. The negative MSCI sign means **substitution dominates income** — India competes with peer EMs for a fixed EM allocation, so good *other-EM* performance pulls money away. ADR/GDRs strip the investor's FX-conversion burden, so they ignore FX-vol and rate differentials but respond to home-bias (y* up → flows diverted abroad).

## -> Gravity application
Direct **L1 flow-sensor + L2 regime-detector** feature set for the IND node, and the empirical backbone for **A1 (flow-momentum)** and **A5 (carry/risk-switch)**. Concretely: (1) build the India flow-pull index from exactly these CEIC/TradingView-available inputs — Sensex level, NEER, MSCI-EM, India-US rate gap, IIP, and a GARCH FX-vol term; the signs here are priors for the sensor. (2) The **MSCI-EM substitution** result is a cross-sborder insight for **A3/A2**: when peer-EM equity rips, expect India *outflow* — a relative-value short-India-vs-EM tilt. (3) FX-volatility's strong negative loading is a clean **regime gate** — high GARCH FX-vol = risk-off regime where flow reverses, feeding L2. (4) ADR/GDR's indifference to FX-vol warns us to treat depositary-receipt flow as a distinct, currency-hedged channel. Note: this gives *drivers of* flow — Gravity uses them to interpret/contextualise detected flow, never to forecast it.

## Limitations & caveats
- Sample ends 2011 — pre-dates taper-tantrum, COVID, and India's 2024 bond-index inclusion; coefficients are long-run averages over an older regime.
- Reduced-form arbitrage proxies, monthly frequency — no microstructure, no daily lead-lag; mis-timed for execution-grade signals.
- Single country, in-sample only; no pseudo-OOS or backtest, so signs are descriptive priors, not validated trading edges.
- Reserves/imports insignificance may reflect India's persistently adequate reserves over the window rather than true irrelevance of creditworthiness.

## Verdict
**Core (supporting)** — the cleanest identified push-pull determinant model for India's exact flow series, with publishable-grade ARDL coefficients and signs that map straight onto Gravity's IND flow-sensor and regime gates. The disaggregation (FII vs ADR/GDR) and the negative-MSCI substitution result are directly actionable for A3/A5.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
