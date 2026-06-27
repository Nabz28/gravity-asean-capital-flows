---
title: "What are the determinants of capital inflows to Thailand?"
authors: "Supachoke Thawornkaiwong, Chidchanok Annonchan (Bank of Thailand, FAQ Issue 78)"
year: 2013
venue: "BOT Monetary Policy Report, April 2013 (pp. 24–25)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [OLS, time-series-regression, relative-importance-decomposition]
alpha: [A1, A5, L1, L2]
markets: [THA]
relevance: 4
pdf: "research/papers/bot_2013_determinants_capital_inflows_thailand.pdf"
tags: [gravity/lit]
---

# Thawornkaiwong & Annonchan 2013 — Determinants of Capital Inflows to Thailand

> **One-line:** In a monthly OLS of foreign net baht purchases (Jul 2007–Sep 2012), **risk sentiment beats fundamentals** — ΔVIX (-0.371) and expected baht appreciation (+0.621) are the dominant drivers (18% + 15% of explained inflow), while the interest-rate differential is tiny and statistically insignificant.

## Citation
Thawornkaiwong, S. & Annonchan, C. (2013). "What are the determinants of capital inflows to Thailand?" *BOT Monetary Policy Report, April 2013*, pp. 24–25 (summarising FAQ Issue 78, "Do interest rate differentials affect capital inflows?", BOT website, 4 Mar 2013, in Thai).

## The question
What drives foreign capital inflows into Thai bond and stock markets — classic pull/push fundamentals (GDP, inflation, rate differential) or investor risk-sentiment variables? Specifically, does the Thailand–US policy-rate differential matter for inflows (UIP test)?

## Method & data
- **Method:** OLS time-series regression, monthly, **Jul 2007 – Sep 2012** (~63 obs). Two specs (Model A: Δ rate-differential; Model B: level of rate-differential). Plus a **relative-importance decomposition** (variance-share attribution) on the significant variables.
- **Dependent variable:** net purchase of Thai baht for equity/bond investment by foreign financial institutions — a **cash-settlement flow measure**, argued to be cleaner than BOP data (which records ownership changes without actual cash settlement).
- **8 regressors, two groups:** (1) macro — PMI (global growth proxy), BSI (Business Sentiment Index, 1-mo lag), TH–US policy-rate differential, Thai unemployment (1-mo lag), Thai inflation (1-mo lag); (2) sentiment — ΔVIX, expected baht appreciation, baht implied volatility.

## Key findings (with numbers)
Model A coefficients (* = significant):
- **ΔVIX: -0.3714*** (risk-off → outflow)
- **Thai baht appreciation: +0.6208*** (largest magnitude; expected appreciation pulls flows)
- **Baht implied volatility: -0.0192*** (FX vol deters inflows)
- **Inflation (1-mo lag): -0.1296***
- **BSI (1-mo lag): +0.0054*** (growth expectations pull flows)
- **Δ interest-rate differential: +0.1706*** (significant only as a *change*)
- Global PMI (+0.21) and unemployment (-0.0115): **not significant**
- **R² = 0.61** (Model A), 0.56 (Model B)
- **Model B killer result:** the *level* of the TH–US rate differential = **+0.0009, NOT significant** — UIP/interest-rate-parity rejected. Rate levels do not drive Thai inflows.

Relative-importance decomposition (% of explained stock inflows):
- ΔVIX (risk sentiment): **18%**
- Expected baht appreciation: **15%**
- BSI (growth): 11%
- Expected baht volatility: 10%
- Δ rate differential: 3%
- Inflation: 3%

## Mechanism
Foreign investors are return-seeking but risk-averse and **respond only to new information** (changes, not levels). Global risk appetite (VIX) and FX expectations dominate; carry/rate levels matter little. A policy-rate cut to deter inflows therefore has only a **one-period** effect — once the new differential is priced, flows stop reacting.

## -> Gravity application
- **L1 flow-sensor / A1 flow-momentum:** validates Gravity's core design choice — use a **cash-settlement net-purchase flow series**, not BOP, as the THB flow proxy. The paper explicitly argues cash-flow data captures FX pressure better than BOP. Mirrors Gravity's X=CEIC/Y=TradingView split.
- **L2 regime-detector / A5 carry+risk-switch:** ΔVIX as the top driver (18%) is direct support for a **global-risk regime gate**. When risk-off, the carry/inflow signal flips. Gravity should weight VIX/risk-appetite heavily in the Thailand regime layer.
- **Levels-vs-changes lesson:** the rate-differential is significant only in *changes*, insignificant in *levels* — a concrete instruction to **first-difference push/pull macro regressors** before feeding the signal engine, and to discount carry-level signals for Thailand.
- **Feature set for the THA model:** ΔVIX, expected-appreciation proxy (FX forwards/momentum), THB implied vol, BSI/PMI growth nowcast, Δ rate differential — a ready-made feature list with sign priors and significance flags.

## Limitations & caveats
- Short sample (63 monthly obs), single country, single regime (post-GFC 2007–2012); coefficients may not generalise to taper-tantrum or 2020.
- Plain OLS — no HAC/Newey-West stated, no out-of-sample test, no reported t-stats (only significance stars). R²=0.61 in-sample is not a tradeable IC.
- Dependent variable mixes bond + stock flows; sign on rate differential could differ by asset.
- Underlying FAQ is in Thai; this is the English summary, so some specification detail (lag structure, estimator) is unverifiable from the source.

## Verdict
**Supporting (strong).** Short but unusually useful: it hands Gravity a sign-and-importance-ranked feature set for the Thailand flow model, validates cash-flow over BOP, and gives empirical backing for a VIX-driven risk-regime gate and for first-differencing rate differentials. Not identification-grade, but directly operational.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
