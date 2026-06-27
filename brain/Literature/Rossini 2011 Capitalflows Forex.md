---
title: "Capital Flows, Monetary Policy and FOREX Interventions in Peru"
authors: "Renzo Rossini, Zenón Quispe, Donita Rodríguez"
year: 2011
venue: "Banco Central de Reserva del Perú, Working Paper DT N° 2011-008 (presented at BIS Meeting of Deputy Governors, Basel, Feb 2011)"
type: literature-note
category: "Country Microstructure Index"
methods: [policy-descriptive, event-study, BEER-equilibrium-exchange-rate, HP-filter, descriptive-statistics]
alpha: [A2, A5, L1, L2]
markets: [PER]
relevance: 3
pdf: "research/papers/rossini_2011_capitalflows_forex.pdf"
tags: [gravity/lit]
---

# Rossini 2011 — Peru FX Intervention & Capital-Flow Management

> **One-line:** A partially-dollarized central bank can absorb capital-inflow surges with *discretionary, no-target* sterilized FX intervention — Peru bought US$8.7bn pre-Lehman, sold US$8.0bn during the acute 2009 crisis, and kept PEN variability near 4% vs 8–13% for regional peers.

## Citation
Rossini, R., Quispe, Z., & Rodríguez, D. (2011). *Capital Flows, Monetary Policy and FOREX Interventions in Peru.* BCRP Working Paper DT N° 2011-008. Presented at the BIS Meeting of Deputy Governors, Basel, 17–18 Feb 2011.

## The question
How should a central bank in a **partially dollarized** small open economy conduct monetary policy and FX intervention to neutralize the destabilizing effects of cross-border capital-flow surges and sudden stops — without surrendering inflation targeting or letting credit boom/bust? The paper documents the BCRP's risk-management framework rather than testing a hypothesis.

## Method & data
- **Type:** Descriptive policy paper (BIS Deputy Governors series), not a formal econometric study. Identification is narrative/event-based, supplemented by descriptive statistics and one equilibrium-exchange-rate estimation.
- **Sample/period:** Peru, ~1993–2010 (some series to 2011), drawing on three flow episodes around 2007–2010: (1) pre-Lehman surge, (2) post-Lehman acute crisis (Q4 2008–2009), (3) post-QE2 renewed surge (2010).
- **Tools used:** event-segmented intervention accounting; HP-filter with ±2 SD band on credit/GDP to flag excess credit expansion/contraction; cross-country variability-coefficient comparisons (SD/mean) for nominal and real exchange rates across 22 countries; **BEER** (Behavioural Equilibrium Exchange Rate) regression for RER misalignment (elasticities from Rodríguez & Winkelried 2011).

## Key findings (with numbers)
- **Dollarization decline:** credit dollarization fell from a peak of **82% (1999) to 44% (2010)** — slow because of inertia, transaction costs and thin local capital markets.
- **Reserve build-up as a flow buffer:** Net International Reserves rose from **12.9% of GDP (Dec 1994) to 28.8% of GDP (Dec 2010)**.
- **Intervention magnitudes (Table 1):** purchases of **US$8.7bn before Lehman**; **US$6.5bn** (incl. US$0.2bn swaps) during normalization/QE2; during the acute crisis (Q4 2009) the BCRP **sold US$4.8bn**, totaling **US$8.0bn** including US$3.2bn in maturing swap balances. Daily amounts follow **no rule** (deliberately discretionary).
- **Volatility suppression:** PEN nominal exchange-rate **coefficient of variability ≈ 4%**, vs **8–13%** for regional peers (Figure 5). RER was **3rd least volatile of 22 countries** (Dec 1994–Dec 2010) and **least volatile** over Jan 2001–Dec 2010 (Table 4). Interbank-rate volatility relative to FX volatility was the **lowest** among floating-rate peers (Figure 6), evidencing successful sterilization.
- **Macroprudential anti-circularity measures** (to stop sterilization paper from attracting more inflows): **4% fee** on BCRP paper sold to non-bank/non-resident buyers; **120% reserve requirement** on local-currency deposits of non-residents; marginal domestic-currency reserve requirement raised **6.0% → 25.0%**; marginal FX reserve requirement raised **30% → 49%** (2008), then to **55% FX / 75% on short-term external liabilities** (2010). SBS cut banks' long net FX position limit **75% → 60%**, capped FX derivatives at 40% of net worth; Treasury taxed forward capital gains at **30%**; pension-fund foreign-investment limit raised **17% → 30%**.
- **Sterilization cost:** return on foreign assets **exceeded** the average cost of BCRP liabilities (helped by interest-free currency liabilities) — sterilization was not loss-making.
- **Equilibrium FX:** BEER shows **no major RER misalignment**; the inflow surge did not materially damage competitiveness (effective RER stayed within ±5% of the 1993–2010 average).

## Mechanism
In a dollarized system the policy rate cannot reach FX-denominated credit, and a sharp depreciation impairs the loan book via balance-sheet effects (assets in PEN, liabilities in USD). Capital inflows therefore translate into **credit booms** (and sudden stops into busts) through foreign-currency deposit/credit-line channels. The BCRP breaks the link with a **three-tier liquidity strategy** (BCRP reserves + high bank liquidity requirements + strong fiscal position) and **discretionary sterilized intervention** that leans against *volatility* but never targets a *level* — preventing one-sided speculative bets while accumulating reserves. Reserve requirements act as the marginal, flow-throttling tool when the policy rate becomes ineffective during booms.

## -> Gravity application
This is a **flow-consequence and regime-detection** input for the Andean/EM cluster, feeding **L1 (flow-sensor)** and **L2 (regime-detector)**:
- **Detect, don't forecast:** the paper's three explicit episodes (pre-Lehman surge → post-Lehman stop → post-QE2 surge) give clean **regime labels** and an external-trigger taxonomy (US monetary events, global risk-off) for an L2 regime classifier in PEN/Andean assets.
- **Intervention as an observable flow signal (A5 carry + risk-switch):** BCRP's spot purchases/sales and swap placements are *publicly reported* and large (US$-billions) — they are a clean **measured-flow input**, not a forecast. When the central bank is a persistent buyer (leaning against inflow-driven appreciation), it signals sustained portfolio inflow pressure that a carry/risk-switch overlay should weight.
- **Volatility-regime gate (A2 cross-sectional):** the PEN's engineered ~4% variability vs 8–13% peers means PEN behaves like a *managed-low-vol* currency — a structural prior for cross-sectional market-neutral sizing (PEN is a low-beta, low-vol leg vs other LatAm).
- **Mechanical-flow triggers:** reserve-requirement hikes, non-resident fees and the 120% RR are **flow-suppression events** — useful as exogenous shocks that should *dampen* detected inflow-to-price pass-through in PEN (an interaction term in the signal engine: same inflow magnitude → weaker price effect when controls bind).

## Limitations & caveats
- **Not an identification paper.** No causal estimates of intervention on returns; effectiveness is argued from descriptive comparisons (variability coefficients) that ignore confounders (terms-of-trade, copper prices, global VIX). Selection bias is severe — intervention is endogenous to the very volatility it claims to reduce.
- **No tradable signal directly.** Intervention data are reported with a lag and at low (monthly/episodic) frequency; the paper offers no return predictability test, no IC, no Sharpe.
- **Authored by the intervening central bank** — strong incentive to present the framework favorably; "success" is self-graded.
- **Period-specific:** the post-GFC/QE2 sample is a single inflow cycle; the framework's robustness across later cycles (2013 taper, 2020) is untested here.
- **Peru-specific institutional plumbing** (partial dollarization, BCRP swap auctions) limits transfer to non-dollarized EMs.

## Verdict
**Supporting.** Genuinely useful as a *regime-and-control* reference for the PEN / Andean country dossier and as a catalogue of observable, large, central-bank-driven flows that the L1 sensor should track — but it is policy narrative, not an alpha-generating econometric study. It anchors priors (low managed PEN vol, episodic regime structure, RR-driven flow suppression) rather than supplying a backtestable signal.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
