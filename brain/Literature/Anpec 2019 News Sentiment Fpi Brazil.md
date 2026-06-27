---
title: "News sentiment and foreign portfolio investment in Brazil"
authors: "Leilane de Freitas Rocha Cambara, Roberto Meurer"
year: 2019
venue: "ANPEC (Encontro Nacional de Economia, Área 5 – Economia Internacional)"
type: literature-note
category: "Flow Nowcasting Index"
methods: [VAR-with-exogenous, DCC-GARCH, GMM, sentiment-text-analysis, Hausman-endogeneity]
alpha: [A1, L1, L2]
markets: [BRA, USA]
relevance: 4
pdf: "research/papers/anpec_2019_news_sentiment_fpi_brazil.pdf"
tags: [gravity/lit]
---

# Cambara & Meurer 2019 — News Sentiment & Brazil Portfolio Flows
> **One-line:** A +1pp improvement in a WSJ-built news-sentiment index raises next-month foreign portfolio inflows to Brazil (VAR coeff 0.60*** on aggregate PORTFOLIO, 0.14** equity, 0.26*** debt as % of GDP), and flow *volatility* reacts asymmetrically — sentiment matters more when it worsens (CC–sentiment corr −0.31 equity / −0.27 debt).

## Citation
Cambara, L. de F. R., & Meurer, R. (2019). *News sentiment and foreign portfolio investment in Brazil.* ANPEC, Área 5. Federal University of Santa Catarina (UFSC).

## The question
Does *news sentiment* — over and above the standard push/pull economic and financial determinants — explain foreign portfolio investment (FPI) flows into Brazil, and does it affect the *volatility* of those flows asymmetrically? First such analysis for Brazil.

## Method & data
- **Sentiment index:** sentiment analysis of **26,406 WSJ news stories** containing "Brazil" (ex culture/sports/lifestyle), Jan 1999 – May 2018, monthly. Harvard-IV-4 "Positiv"/"Negativ" dictionary, bag-of-words. NS = (pos−neg)/(pos+neg), monthly average ×100. Realised range 1.84 to 11.14, mean 5.48.
- **Flows (dependent):** BCB net liabilities of portfolio investment, equity issued in Brazil, debt issued in Brazil — as % of Brazilian GDP, USD-CPI-deflated. Securities issued *in Brazil only* (most volatile segment).
- **Controls (Koepke 2015 push/pull):** push = TB3M (US 3-mo Treasury), USGDP, VIX; pull = BRGDP, IBOV, EMBI+Br country risk, SELIC, real FX, FISCAL (PSBR).
- **Methods:** (1) VAR with exogenous push factors, 1 lag (BIC), HAC-robust SEs; (2) DCC-GARCH(1,1) (Engle 2002) for time-varying conditional correlations of flow volatility; (3) two-step GMM (Hansen 1982) for contemporaneous/endogeneity-corrected effects; Hausman tests flag DFOREX, SELIC, DIBOV as endogenous.

## Key findings (with numbers)
- **VAR (lagged sentiment, Table 4):** NEWSSENT(t−1) coefficients all positive & significant — EQUITY **0.1446**, DEBT **0.2639***, PORTFOLIO **0.6030*** (% of GDP per +1pp index). Impulse response: inflow bump persists, dissipates ~24 months. R² 0.25 / 0.18 / 0.29.
- **GMM (contemporaneous, Table 6):** NEWSSENT(t) EQUITY **0.1506**, DEBT **0.3410***, PORTFOLIO **0.9538*** — even stronger contemporaneously.
- **Domestic dominance:** SELIC, real FX (DFOREX), IBOV, EMBI all significant; **external factors (VIX, USGDP) mostly NOT** — contra the usual "push dominates" literature. Only US interest rate (TB3M) matters across flows. Interest-rate coefficients carry *unexpected* signs (SELIC negative).
- **Asymmetric volatility (DCC):** conditional correlation of sentiment with flows is itself negatively correlated with sentiment (−0.3108 equity, −0.2695 debt, both 1%): sentiment becomes *more important when it worsens*. Equity-flow volatility reacts more to global crises (2000, 2001, 2008, 2012); debt-flow volatility reacts to domestic events (2006 tax exemption, 2013/2015 protests).
- Uncertainty indices (EPU-BR, GEPU) insignificant; FGV IIE significant only for equity (it embeds market vol). Sentiment corr with EPU-BR −0.53, with GEPU −0.54.

## Mechanism
News tone proxies information not yet in hard data; it shifts foreign investors' *risk perception*. Improving sentiment → next-period inflows. Pessimism is more contagious / acted on more aggressively than optimism (Chau 2016, Tsai 2017), generating asymmetric flow-volatility response. Equity vol is globally driven; debt vol is locally driven.

## -> Gravity application
Feeds the **L1 flow-sensor / L2 regime-detector** as a *nowcasting covariate*, and supports **A1 flow-momentum**: a country-specific English-language news-sentiment index is a cheap, high-frequency leading indicator of next-month foreign inflows (the lag-1 result is the actionable one — we DETECT a sentiment shift, then position for the flow consequence). The **asymmetry** is the most useful design input: build the regime-detector to weight *negative* sentiment shifts more (bigger vol response on the downside) — i.e. tighten risk/exposure faster on deteriorating sentiment than you loosen it on improving sentiment. The finding that domestic (pull) factors dominate in Brazil argues against a pure global-push template for LatAm sleeves.

## Limitations & caveats
- Sentiment built from WSJ "Brazil" stories only → by construction does NOT capture global/external sentiment (authors note CC collapses to zero precisely during global crises 2000/2001/2008/2012).
- Monthly frequency, single country, single news source; bag-of-words ignores word order/negation.
- Interest-rate coefficients have "wrong" signs (endogeneity / monetary-policy lags), so structural interpretation is weak.
- Securities-issued-in-Brazil only; excludes investment funds (series starts 2010) and offshore issuance.
- Granger/precedence not deeply established for sentiment→flow vs reverse; contemporaneous correlation dominates.

## Verdict
**Supporting.** Not a tradable engine on its own, but a clean, numerically grounded case that a country-level news-sentiment series is a leading + asymmetric predictor of foreign portfolio flows — directly usable as an L1/L2 input feature and an A1 confirmation signal. Brazil-specific "pull dominates" warning is valuable for Gravity's country-dossier weighting.

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
