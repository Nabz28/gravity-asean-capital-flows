---
title: "The Global Financial Cycle"
authors: "Silvia Miranda-Agrippino, Hélène Rey"
year: 2021
venue: "NBER Working Paper No. 29327; Handbook of International Economics, Vol. V"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [dynamic-factor-model, proxy-VAR, high-frequency-identification, BVAR]
alpha: [A3, A5, L2]
markets: [USA, EUR, CHN, global]
relevance: 5
pdf: "research/papers/mirandaagrippino_2021_globalfinancialcycle.pdf"
tags: [gravity/lit]
---

# Miranda-Agrippino & Rey 2021 — The Global Financial Cycle

> **One-line:** One global factor explains ~24% of the variance of risky asset prices worldwide and is highly correlated (ρ ≈ 0.82) with the first global capital-flow factor; a 100 bps Fed tightening contracts global flows, spikes the VIX, appreciates the USD — the single most important regime variable Gravity must condition on.

## Citation
Miranda-Agrippino, S. & Rey, H. (2021). *The Global Financial Cycle.* NBER WP 29327, Handbook of International Economics Vol. V. Survey + new estimates: dynamic factor models on asset prices, capital flows and private liquidity; proxy-VAR causal evidence on Fed/ECB/PBoC.

## The question
Is there a common global driver of risky asset prices, capital flows, leverage and liquidity ("the Global Financial Cycle", GFC)? What share of variance does it explain, which flows co-move with it, and is it *caused* by the monetary policy of the large central banks (especially the Fed)?

## Method & data
- **Dynamic factor models (DFM):** `x_t = Λ f_t + ξ_t`, factors follow a VAR(1), idiosyncratic terms AR(1), estimated by ML (PCA-initialized). Blocks for region / flow-type / advanced-vs-EME. Number of factors chosen by Bai-Ng ICp + Onatski tests.
- **Asset prices:** ~838 risky-asset-price series (equity components, commodities, corporate bonds), monthly, originally 1990–2010, extended 1980–2019 (adds Asian stocks). Two vintages correlate 0.896.
- **Capital flows:** IMF quarterly inflows/outflows (FDI / portfolio equity+debt / other-banking), 81 countries, 1990–2018, scaled by GDP.
- **Causal block:** proxy-VAR with US monetary shock identified by high-frequency Fed Funds Futures moves around FOMC (Stock-Watson external instrument), normalized to 100 bps impact on the 1-yr rate; monthly BVAR(12) with world production, world trade, commodity prices, GFC factor, VIX, capital flows.

## Key findings (with numbers) — the eight stylized facts
1. **One global asset-price factor explains ~24.1% of variance** (Table 1), loadings positive and homogeneous across countries; European stocks load highest, Asia/LatAm lowest; commodities lowest of all → hints of a separate commodity cycle. Highly correlated with **VIX / VSTOXX / risk-aversion measures**.
2. **Two global capital-flow factors explain ~35% of variance** (quarterly; >40% in annual Davis et al.). **F1 (20.7%)** correlates **0.815** with the asset-price factor though extracted from totally different data → prices and quantities share a driver.
3. Gross **inflow and outflow factors correlate 0.952**; portfolio-bond, portfolio-equity and banking flows all co-move; **FDI is the exception** (lower correlation, smoother, lagging).
4. **F2 (14.5%)** of flows correlates with commodity indices (oil), trade, world output → a "Global Trade & Commodity Cycle."
5. One private-liquidity factor explains **30.9%** of liquidity variance, correlated with flow-F2.
6–8. **Fed causes the GFC:** a 100 bps Fed tightening → global financial conditions tighten, USD appreciates, VIX spikes, commodity prices fall, EME inflows decrease/retrench. **Asymmetry:** a US-rate tightening lowers AE rate differentials by ~50 bps but raises **EME differentials by ~230 bps** (fear-of-floating / imperfect pass-through). ECB matters less for the GFC (more for the trade/commodity cycle); PBoC drives trade/commodity not finance. **Post-Lehman the Fed-vs-ECB spillover asymmetry shrank.**

## Mechanism
US monetary policy operates through a **risk-taking channel**: Fed easing lowers the price of risk (VIX falls), boosts global intermediary leverage (broker-dealers, global banks à la Bruno-Shin), and pushes capital into risky EME assets; tightening reverses it. The dollar's central role (invoicing, reserves, funding) makes the Fed the de facto global central bank. Net flows inherit the gross-flow factor, so the GFC propagates into domestic business cycles. "Dilemma not trilemma": the GFC constrains monetary independence even under floating rates.

## -> Gravity application
- **L2 regime-detector (core use):** This *is* the blueprint for Gravity's regime layer. Build a real-time GFC proxy (VIX / VSTOXX + a DFM factor over cross-country risky-asset prices) as the master risk-on/risk-off state. A1 flow-momentum and A2 cross-sectional signals must be conditioned on this regime — flow-chasing works in risk-on, reverses in risk-off.
- **A5 carry + risk-switch:** The Fed-tightening → USD-up, VIX-up, EME-retrench transmission is a *detectable, mechanical* sequence. Gravity detects the GFC turn (VIX spike + flow-factor reversal) and trades the **price consequence**: long USD, short high-beta EM FX/equity. EME rate differentials moving +230 bps on Fed shocks is the carry-unwind trade.
- **A3 lead-lag/spillover:** Country factor loadings (Λ) are the spillover map — high-loading countries (European equity, high-beta EM) are where the price consequence of a global flow shock lands hardest. Use loadings to size cross-sectional exposure.
- Critically supports "detect flow, never forecast it": the GFC factor and Fed shocks are **observable contemporaneously** (high-frequency FOMC surprises), so Gravity reads the regime rather than predicting it.

## Limitations & caveats
- It's a **handbook survey** — synthesizes others' estimates more than producing one clean dataset; magnitudes vary by sample/frequency (e.g. 24% vs 35% vs 40% across studies).
- Factors are **statistical**, not structurally identified; loadings are time-varying and heterogeneous, so a single GFC number understates country-level dispersion.
- Mostly **monthly/quarterly macro frequency** — useful for regime detection, not for intraday execution. The trading edge is in mapping the slow regime to fast price consequences.
- Theory is "in its infancy" (their words); causal VAR results depend on the external-instrument identification holding.

## Verdict
**Core.** The foundational regime paper for Gravity's L2. Establishes that global flows have a low-dimensional common driver, that prices and quantities co-move (so flow can be detected from prices), and that the Fed/VIX is the master switch. Everything in the engine should be conditioned on a GFC-state estimate built in this paper's spirit.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
