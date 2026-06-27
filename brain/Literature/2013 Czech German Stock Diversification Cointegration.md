---
title: "Can we still benefit from international diversification? The case of the Czech and German stock markets"
authors: "Krenar Avdulaj, Jozef Baruník"
year: 2013
venue: "Working paper (arXiv:1308.6120), Institute of Economic Studies, Charles University / Czech Academy of Sciences"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [time-varying-copula, GAS, realized-GARCH, high-frequency, Monte-Carlo, CPA-test]
alpha: [A2, A3, L2, L5]
markets: [CZE, DEU]
relevance: 3
pdf: "research/papers/2013_czech_german_stock_diversification_cointegration.pdf"
tags: [gravity/lit]
---

# Avdulaj & Baruník 2013 — Czech-German Stock Diversification (Time-Varying Copula)
> **One-line:** The PX-DAX conditional correlation swings from ~0.45 to ~0.70 across 2008-2013, and conditional diversification benefits (5% ES) oscillate 0.25-0.48 — dependence between markets is strongly time-varying, not constant.

## Citation
Avdulaj, K. & Baruník, J. (2013). "Can we still benefit from international diversification? The case of the Czech and German stock markets." Working Paper, arXiv:1308.6120v2.

## The question
After the 2008 crisis, did diversification benefits between a CEE emerging market (Czech PX) and its dominant developed neighbour (German DAX) actually disappear, as the cointegration/integration literature claims? Can a model of the *time-varying joint distribution* recover benefits that static methods miss?

## Method & data
- **Data:** 5-minute intraday prices of Prague PX and German DAX cash indices, 3 Jan 2008 – 31 May 2013, 1,349 trading days (open-close daily returns + realized variance from 5-min squared returns).
- **Margins:** AR(2)–log-linear Realized-GARCH(1,1) with skewed-t innovations (Hansen 1994); realized volatility added to the GARCH recursion (Hansen-Huang-Shek 2012). DAX has constant mean, PX needs AR(2).
- **Dependence:** Time-varying copulas (Normal, rotated Gumbel, Student-t) driven by Generalized Autoregressive Score (GAS) dynamics (Creal et al. 2013), estimated by multi-stage ML; constant copulas as benchmark; semiparametric variants too.
- **Evaluation:** Conditional Predictive Ability (CPA, Giacomini-White 2006); out-of-sample split at 2 May 2012, fixed-window; VaR via Monte-Carlo simulation of the joint distribution; Conditional Diversification Benefit (Christoffersen et al. 2012).

## Key findings (with numbers)
- **Realized-GARCH beats plain GARCH** decisively in margins (e.g. DAX log-L −1606.75 vs −1682.13; PX AIC 3034 vs 3051).
- **Time-varying Normal-GAS copula wins:** parametric N-GAS log-L = 312.28 vs constant-Normal 305.90 and rotated-Gumbel-GAS 266.69. Student-t GAS collapses to Normal (very high d.o.f.) — **no residual tail asymmetry** once margins are properly modelled; PX-DAX joint is effectively conditional-Normal.
- **Correlation is strongly time-varying:** rose to ~0.70 during the Lehman crash (Q4 2008), fell to ~0.45 in 2009, back to ~0.70 from 2010.
- **Conditional diversification benefit (α=5%)** ranges ~0.25-0.48, statistically departs from a bootstrapped constant-CDB band (10,000 sims) — benefits are real and time-varying, peaking late 2009, lowest early 2012.
- Out-of-sample, time-varying copulas significantly beat constant copulas (CPA); parametric beats semiparametric.

## Mechanism
Crisis raises cross-market correlation (contagion / common risk-factor exposure), which mechanically shrinks diversification benefit — but the relationship is *dynamic*, so periods of decoupling open exploitable risk-reduction windows even between highly integrated neighbours. Proper margin modelling absorbs the tail dependence that naive copulas attribute to asymmetry.

## -> Gravity application
Informs **L2 (regime-detector)** and **A2 (cross-sectional market-neutral)**: the time-varying-correlation copula is a concrete tool for detecting when a small market (CZE) decouples from its anchor (DEU) — exactly the regime where cross-border flow into the periphery can be isolated from the common factor. The CDB metric is a clean way to size how much idiosyncratic, flow-driven movement is available to trade. Use the GAS-correlation series as a **conditioning variable** that gates A2 long/short pairs (only take the periphery-vs-anchor spread when conditional correlation is low). Also a **L5 validation** template: realized-GARCH + GAS-copula + CPA/VaR backtest is a rigorous pattern for validating any pairwise-dependence signal.

## Limitations & caveats
- Pure **returns/volatility** study — no capital-flow data at all; dependence is modelled, flow is never observed, so it only indirectly informs flow detection.
- Fixed-window OOS (model estimated once) — not a rolling production backtest.
- Bivariate only (PX-DAX); does not scale to the 30-country cross-section Gravity needs without heavy re-estimation.
- Daily (open-close) returns despite 5-min inputs; intraday lead-lag/spillover direction is not exploited here.
- Finding "no asymmetry left" is sample/period specific (crisis years).

## Verdict
**Supporting.** Methodologically valuable (GAS-copula + realized-GARCH + CDB is a transferable L2/L5 toolkit) and gives a concrete CZE-DEU dependence picture, but it is a dependence-modelling paper, not a flow-detection paper — peripheral to Gravity's core "detect flow" thesis.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
