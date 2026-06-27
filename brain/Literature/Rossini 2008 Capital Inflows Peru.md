---
title: "Facing Up a Sudden Stop of Capital Flows: Policy Lessons From the 90's Peruvian Experience"
authors: "Paul Castillo Bardález, Daniel Barco Rondán"
year: 2008
venue: "Banco Central de Reserva del Perú, Working Paper DT N° 2008-002"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [case-study, balance-of-payments-decomposition, descriptive-time-series]
alpha: [A5, L2]
markets: [PER]
relevance: 3
pdf: "research/papers/rossini_2008_capital_inflows_peru.pdf"
tags: [gravity/lit]
---

# Castillo & Barco 2008 — Facing a Sudden Stop: Peru's 1998–2000 Experience
> **One-line:** Peru's 1998–99 sudden stop cut annual capital inflows to 1% of GDP (USD 583m, ~10% of 1997's USD 5,805m) and doubled the EMBI spread from 500→1,100bp in under a month, yet a highly-dollarized Peru avoided a banking crisis — buffered by a large reserve stock (67% of M3 in 1997) and counter-cyclical fiscal policy; short-term capital did ~76% of the damage while long-term/FDI and government flows stayed put.

## Citation
Castillo, P. and Barco, D. (2008). *Facing Up a Sudden Stop of Capital Flows: Policy Lessons From the 90's Peruvian Experience.* BCRP Working Paper DT N° 2008-002, January 2008. (Prepared for the IDB "Policy Responses to Sudden Stops" project. NB: manifest attributes this to "Rossini"; actual authors are Castillo & Barco.)

## The question
How did Peru — a highly *financially dollarized* economy — absorb the late-1990s sudden stop (SS) of capital flows (Russia/Brazil crises) without a banking crisis or output collapse, and what policy mix / pre-conditions made it resilient? A policy case study, not an econometric estimation.

## Method & data
- **Case study + balance-of-payments decomposition.** Cumulative capital flows over 1994–97 vs 1998–2001; year-by-year 1997–99 BoP; flows split into short-term vs long-term, private vs government, FDI vs non-FDI. Cross-country comparison to LA-7. Descriptive time-series of EMBI spread, stock index, bank credit, current account, real exchange rate, investment.
- **Data:** BCRP/IMF balance-of-payments and reserves, 1991–2006; annual + quarterly. Sudden stop defined (Calvo et al. 2004) as a flow drop > 2 s.d. below historical mean (the 1999 threshold ≈ USD 963m).

## Key findings (with numbers)
- **Magnitude of the stop:** total annual capital inflows fell to **1% of GDP = USD 583m in 1999, ~10% of the 1997 level (USD 5,805m)**. 4-year cumulative flow fell from 8% of GDP (USD 17,302m, 1994–97) to 2% of GDP (USD 4,941m, 1998–2001) — a **71% reduction** (vs ~80% average for the LA-7; Peru's ~73% was milder than the regional crash).
- **Composition (the actionable signal):** **short-term capital = 76% of the reduction**, swinging from +4.3% of GDP (USD 2,471m, 1997) to −2.9% of GDP (−USD 1,476m, 1999); within that, 48% was Peruvian banks' short-term foreign debt. **Long-term** flows fell only 38% (private flows = 90% of that). **Government** borrowing barely moved (−USD 124m, 2% of total reduction); multilateral disbursements even fell USD 392m. → the stop was overwhelmingly a *private short-term* hot-money reversal.
- **Price/risk transmission:** EMBI spread **>doubled, 500→1,100bp in <1 month** (Jul→Aug 1998), staying elevated through Q1-2000 (then a fresh jump on 2000 election turmoil). Stock index, bank credit and real exchange rate all hit; current account adjusted; investment fell.
- **Why resilient (pre-conditions):** 1997 reserves = **67% of M3** (2nd-highest in LatAm after Venezuela); FDI/long-term debt 1991–97 = USD 15,664m (27% of 1997 GDP); high FX reserve-requirement ratios on USD deposits kept bank liquidity; pre-1997 tradable-sector (mining) investment drove fast export recovery; fiscal surplus +0.1% of GDP (1997) vs −2.9% (1991); public external debt down 61.9%→31.9% of GDP.
- **Policy mix:** contingent monetary policy injecting USD liquidity (continuous reduction of reserve-requirement ratios — judged *more effective* than direct FX sales because it adds USD liquidity without draining PEN liquidity) + counter-cyclical fiscal policy financed from accumulated government deposits. Amplifiers to avoid: reserve requirements that hit deposits but not foreign debt; no automatic contingent reserve-release clause (delayed liquidity injection).
- **2006 vs 1997 resilience:** dollarization fell 73%→52%; growth now driven by terms-of-trade/profits not debt (2006 capital flows only 0.9% of GDP, CA surplus +2.6%); but public-sector share of reserves shrank (40%→16%), i.e. less government dry powder for counter-cyclical use.

## Mechanism
A sudden stop is a **risk-off reversal of the marginal foreign (and domestic-bank) short-term creditor**: external risk premium (EMBI) spikes → short-term cross-border funding flees → in a dollarized system this threatens bank balance sheets and the real exchange rate. Resilience comes from *stock buffers* (reserves) that let the CB be USD lender-of-last-resort and the government run counter-cyclical without inflationary financing. The differential behavior of flow *types* (short-term flees, FDI/long-term/government sticky) is the core empirical regularity.

## -> Gravity application
**L2 regime-detector** + **A5 (carry + risk-switch)** content; "detect the stop, trade the consequence":
- **Flow-composition is the detectable signal:** the 76%-short-term result tells Gravity *which* flow series to monitor for stop risk — high-frequency **short-term/portfolio + bank cross-border funding**, not FDI or official flows (which are sticky and lag). L1 should weight short-term flow reversals as the leading edge of a sudden stop.
- **EMBI spread as the regime trigger:** a spread that doubles in <1 month is a clean, observable L2 risk-off switch — Gravity can use a country-spread jump (e.g. >2 s.d., Calvo definition) to flip from carry-on to risk-off mode and trade the price consequence (FX depreciation, equity/bond drawdown) in the affected market.
- **Reserves/dollarization as cross-sectional resilience features (A2/A5):** reserves-to-M3, FDI share of inflows, fiscal balance, public-sector reserve share differentiate who *survives* a stop with limited price damage — directly usable as country-dossier features for cross-sectional flow trades (sell the fragile, hold the buffered).
- **Detect-don't-forecast fit:** the paper does not predict stops; it characterizes their anatomy and the buffer variables — exactly the regime/feature library Gravity needs.

## Limitations & caveats
- Single-country, single-episode **case study** — no econometric identification, no coefficients/t-stats, no out-of-sample test. Causal "buffers caused resilience" is narrative.
- Old (ends 2006), pre-GFC; commodity/terms-of-trade context specific to Peru.
- BCRP authors → favorable framing of BCRP policy.
- No tradeable signal directly; it supplies regime triggers and cross-sectional features, not a backtested strategy.

## Verdict
**Supporting.** Best read as the empirical anatomy of an EM sudden stop — it hands Gravity concrete L2 triggers (EMBI-doubling, short-term-flow reversal) and A2/A5 resilience features (reserves/M3, FDI share, fiscal/reserve buffers), with hard 1998–99 magnitudes for Peru. Not core (descriptive, one episode) but a useful regime/feature reference.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
