---
title: "Impact of the CNB's exchange rate commitment: pass-through to inflation"
authors: "Michal Skořepa, Vladimír Tomšík, Jan Vlček"
year: 2016
venue: "BIS Papers No 89"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, pass-through-accounting, input-output, descriptive]
alpha: [A4, A5, L2]
markets: [CZE, EUR, DEU]
relevance: 3
pdf: "research/papers/cnb_2016_impact_exchange_rate_commitment.pdf"
tags: [gravity/lit]
---

# Skořepa, Tomšík & Vlček 2016 — CNB FX Commitment: Pass-Through to Inflation
> **One-line:** A pre-announced ~5% CZK devaluation floor (CZK 27/EUR, Nov 2013) produced only a ~0.5pp CPI and ~0.8pp PPI price-level wedge after 2 years — roughly half the CNB's ex-ante 1.6pp expectation, because initial overvaluation, the oil crash, and a deeper Czech recession partly absorbed the shock.

## Citation
Skořepa, M., Tomšík, V. & Vlček, J. (2016). "Impact of the CNB's exchange rate commitment: pass-through to inflation." BIS Papers No 89, pp. 153-167.

## The question
When the CNB hit the zero lower bound and imposed a one-sided FX floor (a deliberate ~5% nominal devaluation), how much of that NER shock passed through into the relative price level (the "price-level wedge" vs the euro area), and why did the realised wedge fall short of expectations?

## Method & data
- **Event:** 7 Nov 2013 floor at CZK ≥ 27/EUR; spot jumped from 25.8 (~4.7% day-on-day, ~5% YoY). Window: Nov 2013 – Oct 2015 (first 24 months).
- **Approach:** descriptive pass-through accounting, not a formal econometric model. Compares cumulative CPI/PPI in CZ vs "effective euro area" (14 EA economies weighted by Czech exports); decomposes the shortfall into asymmetric shocks.
- **Pass-through benchmark:** CNB input-output table analysis → ~1.6pp expected CPI wedge from a permanent 5% NER move (≈ one-third of the shock, due to low import content of services).
- Cross-checks: BEER/FEER overvaluation estimates, HP-filter RER gap, IMF EBA; oil price, Russia food-import ban, output gaps.

## Key findings (with numbers)
- **CPI wedge ≈ 0.5pp** (CZ CPI +1.1% vs EA +0.6% over 24m); **PPI wedge ≈ 0.8pp** (CZ −2.0% vs EA −2.8%) — both ~half the expected 1.6pp.
- PPI preferred over CPI (less contaminated by administered prices / indirect taxes); HICP "Goods" sub-index wedge 1.5pp confirms stronger pass-through in tradables.
- **Why short:** (1) **Initial RER overvaluation** late-2013 of ~1-5% (CNB BEER/FEER ~1-3%, IMF EBA ~5%, HP-filter ~1%) — part of the devaluation just offset overvaluation; (2) **oil price crash** Aug-2014→Jan-2015, asymmetric across CZ/EA energy & intermediate PPI; (3) **deeper Czech recession** (output gap CZ −3.6% in 2013 vs EA −1.5%); (4) Russian food-import ban; (5) **credibility doubts** — analysts' 1Y CZK expectation only reached the floor by Jul 2014, exporters initially doubted duration, weakening wage/price pass-through.
- Empirical PPI pass-through should be 2-3× CPI pass-through (Babecka-Kucharcukova et al. 2013).

## Mechanism
A credible NER floor at the ZLB aims to engineer a permanent price-level wedge (PPP re-rating) via direct import-price, demand-substitution, exporter-profit/wage, and expectations channels. Pass-through is incomplete and slow because of low import content, natural hedging by exporter-importers, sticky dollar/euro invoicing, and — crucially for flow logic — because the size of the move that actually re-rates the real economy depends on the *pre-existing misalignment* and on *competing asymmetric shocks*.

## -> Gravity application
Feeds **A4 (mechanical/policy-driven flows)** and **L2 (regime-detector)**: the CNB floor is a clean natural experiment in a *policy-mandated, pre-announced FX intervention* — exactly the kind of mechanical flow Gravity wants to detect and front-run the price consequence of. The key transferable lesson for **L5/L2**: the tradable price consequence of an FX shock is *conditioned on initial misalignment* (a floor on an already-overvalued currency yields a muted real move). So Gravity's flow→price model must net out the BEER/FEER gap before sizing expected impact. Also a caution for the **expectations channel** — credibility lags meant the real-economy response lagged the announced policy by ~8 months, i.e. detected policy flow does not translate instantly into price pressure. Use the overvaluation-conditioning rule in the CZE dossier's intervention playbook.

## Limitations & caveats
- **Descriptive, not econometric** — wedge decomposition is qualitative; no formal identification or standard errors.
- Mid-episode assessment (floor still active in 2016); explicitly declines to judge the policy's appropriateness.
- Confounds are acknowledged but not cleanly separated (oil, recession, food ban all overlapping).
- CPI/PPI focus — informative on *price consequence* of an FX move, but contains no portfolio-flow series itself.

## Verdict
**Supporting.** A high-quality case study of the price consequence of a mechanical/policy FX flow, with a directly usable conditioning rule (net out misalignment, expect lags). Peripheral to flow *detection* but core to translating detected policy flow into a tradable price view.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
