---
title: "Push Factors and Capital Flows to Emerging Markets: Why Knowing Your Lender Matters More Than Fundamentals"
authors: "Eugenio Cerutti, Stijn Claessens, Damien Puy"
year: 2015
venue: "IMF Working Paper WP/15/127 (later Journal of International Economics, 2019)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [dynamic-latent-factor-model, Bayesian-MCMC, cross-sectional-regression, Bayesian-model-averaging, variance-decomposition]
alpha: [A1, A3, L1, L2]
markets: [global]
relevance: 5
pdf: "research/papers/cerutti_claessens_puy_2015.pdf"
tags: [gravity/lit]
---

# Cerutti, Claessens & Puy 2015 — Push Factors & Knowing Your Lender

> **One-line:** It is not a country's fundamentals but the *composition of its foreign investor base* that sets its sensitivity to global push factors — going from zero to perfect correlation with global funds/banks raises the response to a common EM shock by 0.45 (equity), 0.24 (bonds), 0.75 (banks).

## Citation
Cerutti, E., Claessens, S., & Puy, D. (2015). "Push Factors and Capital Flows to Emerging Markets: Why Knowing Your Lender Matters More Than Fundamentals." IMF Working Paper WP/15/127.

## The question
Why are some EMs always more sensitive to global "push" factors (US monetary policy, global risk aversion, dollar liquidity) than others? Is the cross-country heterogeneity driven by macro/institutional *fundamentals* (the conventional view) or by *financial-market structure* (size, liquidity, investor-base composition)? And does aggregate co-movement hide differences across asset types?

## Method & data
- **Data:** Quarterly gross capital *inflows* (changes in domestic liabilities to non-residents) from IMF BOP, normalized by GDP, **34 EMs, 2001Q1–2013Q4** (50 quarterly obs). Disaggregated into FDI, Portfolio Equity, Portfolio Bond, Other Investment (OI) to Banks, OI to Non-Banks.
- **Stage 1 — latent factor model** (Kose-Otrok-Whiteman 2003): each country's inflow = loading on an unobserved common EM factor + regional factor + idiosyncratic AR(2) residual. Estimated by Bayesian MCMC (300k draws after 30k burn-in). Key outputs per country/asset: factor loading β_i^EM (contemporaneous sensitivity) and variance share R²_i^EM.
- **Stage 2 — what drives the factor:** regress the estimated common factor on observed push (G4 growth, VIX, expected US policy-rate change, US yield-curve slope, US REER, dealer leverage, TED, 10y UST, lagged EMBI/MSCI-EM returns) and pull (commodity prices, EM growth) variables. n=50.
- **Stage 3 — what drives the loadings:** cross-sectional regression of β_i^EM on 14 fundamentals (trade openness, public debt, reserves, FX regime, growth, ICRG Rule-of-Law/Investor-Protection) vs. market-structure variables (size, turnover/liquidity, MSCI/EMBI membership, and a novel investor-base proxy = correlation of BOP flows with EPFR fund flows / BIS global-bank flows). Robustness via Bayesian Model Averaging.

## Key findings (with numbers)
- **Aggregate co-movement hides asset heterogeneity:** only Portfolio Equity, Portfolio Bond, and OI-to-Banks co-move across EMs; **FDI and OI-to-Non-Banks do NOT** (no identifiable common factor). FDI is the largest inflow share, so naive aggregate "flow" sensitivity is misleading.
- **Push >> pull:** push factors account for ~65% of R² for OI-banks, ~60% for bonds, **~75% for equity**. VIX and US REER are the most robust push variables; yield-curve slope, G4 growth, expected policy rate only sporadically significant. VIX's power is largely a GFC artifact.
- **Big cross-country dispersion:** a 1-SD common-EM shock moves equity flows ~1 SD for Pakistan, ~0.6 SD for India, but ≈0 for Latvia/Estonia/Belarus. Three groups: high-sensitivity-everywhere (Brazil, Indonesia, Thailand, Turkey, S. Africa), asymmetric (Pakistan, Philippines, India, Mexico — high in 1–2 assets), insensitive (Estonia, Latvia, Chile). For Pakistan/Philippines, >50% of equity-funding variance is the common factor.
- **Investor base, not fundamentals, drives sensitivity:** going from zero→perfect correlation with global funds/banks raises β by **0.45 (equity), 0.24 (bonds), 0.75 (banks)** — large vs. typical β levels. More liquid (turnover) equity markets and MSCI-Frontier membership → higher β. Only for *bonds* do some macro fundamentals matter (lower reserves, higher trade openness, more flexible FX → MORE sensitive — opposite of "good fundamentals insulate"). No robust role for institutional quality or public debt.
- **Validation:** higher-β countries suffered deeper retrenchments in both the GFC and the 2013 Taper Tantrum (Figure 5), confirming the loadings capture real sensitivity, not just crisis noise.

## Mechanism
Global investors (mutual funds, ETFs, global banks) are pro-cyclical: when conditions at home (AEs) deteriorate they cut exposure to *all* portfolio countries at once, generating correlated fire-sales independent of local fundamentals (Raddatz-Schmukler, Jotikasthira). A country's sensitivity is therefore a property of *who holds its assets*, not how well-run it is. Deep, liquid markets are paradoxically *more* exposed because they are the ones funds can actually rebalance in/out of quickly.

## -> Gravity application
This is a foundational **L1 flow-sensor + L2 regime-detector** prior and an **A3 spillover** justification.
- **Detect, don't forecast:** confirms the core Gravity thesis — common global factors drive synchronized cross-border flows, and the *price consequence* concentrates in high-β, fund/ETF/bank-heavy, liquid markets. Use the investor-base correlation idea to **rank Gravity's 30 countries by expected flow-sensitivity**: countries whose flows correlate highly with EPFR fund flows / BIS bank flows are where detected global-risk-on/off should be traded hardest.
- **Asset-type routing:** do NOT pool FDI/OI-non-bank into the flow signal — only equity, portfolio-bond, and bank flows carry the tradable common factor. Gravity's L3 signal-engine should weight equity/bond/bank channels and ignore FDI.
- **Regime gate (L2):** VIX + US REER are the cleanest observable proxies for the common factor; combine with the caveat that VIX only "works" in crisis — so Gravity should treat VIX spikes as a high-confidence A5 risk-switch trigger but not rely on it in calm regimes.
- **Cross-sectional sizing (A2):** within an risk-off detection, go more short the high-β / high-fund-correlation / liquid EMs and less short the insensitive (Estonia/Chile-type) ones — a market-neutral basis for the long/short leg.

## Limitations & caveats
- Quarterly BOP frequency is too slow for tactical trading; the loadings are structural priors, not real-time signals. Gravity needs a higher-frequency proxy (EPFR weekly, iFlow, TIC) to *detect* the flow the factor predicts.
- Cross-sectional stage has only **34 obs** — coefficients are imprecise; authors lean on BMA to claim robustness. Treat magnitudes (0.45/0.24/0.75) as directional, not exact.
- VIX dominance is GFC-driven; out-of-crisis the observable push proxies explain little co-movement, so the "factor" is partly unobserved.
- Sample ends 2013 (pre-2018 EM stress, pre-COVID, pre-2022 tightening) — investor-base composition has shifted toward passive ETFs since, plausibly *raising* mechanical sensitivity.
- Inflows only (non-resident); ignores resident outflows that can offset (the Malaysia caveat), so flow→price mapping is country-specific.

## Verdict
**Core.** This is a load-bearing reference for the entire push-pull and flow-sensitivity foundation. It empirically grounds three Gravity design choices: (1) trade the price consequence in high-investor-base-correlation/liquid markets, (2) split the flow signal by asset type and drop FDI, (3) use VIX/US-REER as regime proxies with crisis-only confidence. The novel "correlate BOP flows with EPFR/BIS" proxy is directly portable as a country-ranking feature.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
