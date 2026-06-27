---
title: "The Behavioural Equilibrium Exchange Rate of the Czech Koruna"
authors: "Luboš Komárek, Martin Melecký"
year: 2005
venue: "Czech National Bank Working Paper Series 5/2005"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [cointegration, DOLS, ARDL, Johansen-FIML, error-correction, BEER]
alpha: [A5, A1, L2]
markets: [CZE, DEU]
relevance: 3
pdf: "research/papers/babecky_2005_czech_beer_equilibrium.pdf"
tags: [gravity/lit]
---

# Komárek & Melecký 2005 — Behavioural Equilibrium Exchange Rate of the Czech Koruna
> **One-line:** Over 1994-2004 the koruna was on average ~7% undervalued vs its BEER (up to ~12% on the Johansen estimate); the robust fundamental drivers are the productivity differential, real interest rate differential, terms of trade, and net FDI.

## Citation
Komárek, L. & Melecký, M. (2005). "The Behavioural Equilibrium Exchange Rate of the Czech Koruna." CNB Working Paper 5/2005, Czech National Bank.

## The question
What set of macroeconomic fundamentals determines the *equilibrium* real exchange rate (RER) of the CZK vs the euro/DEM, and how misaligned (over/undervalued) was the actual rate over the transition decade — relevant for choosing an ERM-II central parity?

## Method & data
- **Data:** quarterly, Q1-1994 to Q1-2004 (41 obs), seasonally adjusted. CPI-based bilateral RER vs DEM/EUR (IMF IFS, Eurostat).
- **Candidate fundamentals:** productivity differential (prod), terms of trade (tot), net FDI/GDP (fdi), openness (open), net foreign assets/GDP (nfa, proxied by negative banking-sector NFA), government consumption/GDP (gs), real interest rate differential (rird).
- **Model:** BEER derived from real UIP with a risk premium tied to relative fiscal stance.
- **Estimation:** three cointegration methods for robustness — Dynamic OLS (DOLS), ARDL (Pesaran-Shin), Johansen FIML. Unit roots via ADF-GLS; cointegration rank via Trace/Max-eigenvalue.
- **Misalignment:** short-run (actual vs BEER on actual fundamentals) and medium-run/PEER (HP-filtered sustainable fundamentals); error-correction test to pick the most informative BEER.

## Key findings (with numbers)
- **Average undervaluation ~7%** over 1994-2004 vs short-run BEER; Johansen implies highest avg undervaluation ~12%. Major undervaluation episodes: end-1996, early-1998, 2001; overvaluation: early-1997, 1999, early-2003.
- **Productivity differential** significant and appreciating in all three methods (DOLS −4.44, ARDL −3.75, JOH −2.17; negative sign = appreciation).
- **Net FDI** significant and appreciating in all three (DOLS −0.60, ARDL −0.10, JOH −0.17) — FDI inflow → real appreciation.
- **Terms of trade** appreciating, significant in DOLS (−4.59) and ARDL (−1.15).
- **Real interest rate differential**: significantly *positive* (ARDL +0.036, JOH +0.026) — a higher CZK-DEU rate gap forecasts ~3% *future appreciation* of the koruna, contradicting textbook UIP and consistent with a declining risk premium.
- ARDL judged best (most parsimonious, highest error-correction adj-R² ≈ 0.28, α = −0.173***).
- Cross-study appendix: across 31 CEE RER studies, the productivity proxy enters with appreciating sign in *all 31*.

## Mechanism
Catching-up transition economies show trend real appreciation (Balassa-Samuelson + terms-of-trade + FDI-driven productivity). Capital inflows (FDI, portfolio chasing the rate differential) raise demand for the currency; the "wrong-signed" rate-differential coefficient reflects that a positive carry was associated with *subsequent appreciation*, i.e. flow chasing yield bid the currency up rather than UIP-depreciation materialising.

## -> Gravity application
Directly feeds **A5 (carry + risk-switch)** and the **L1 flow-sensor's pull-factor side**: the paper empirically shows that for CZE, a positive real-rate differential *predicted appreciation* (positive carry was NOT offset by depreciation) — the precise carry-trade mechanism Gravity trades. The robust fundamental set (productivity diff, rate diff, ToT, net FDI) is a ready-made **pull-factor panel** for the CZE country dossier and a template for parameterising the L2 regime "fair value vs market" gap. The misalignment series (actual − BEER) is a candidate **mean-reversion / flow-pressure signal** — when the currency is far below BEER, flow-driven re-rating is more likely. Note: Gravity *detects* flow rather than forecasting fundamentals, so use BEER as a slow conditioning band, not a timing signal.

## Limitations & caveats
- Tiny sample (41 quarterly obs) — cointegration estimates fragile; signs/magnitudes vary materially across the three methods (e.g. nfa, open, gs only significant in DOLS).
- 2005 vintage, DEM/EUR transition era — pre-dates the 2013-17 FX floor regime; structural break since.
- BEER is an equilibrium/fundamentals model, **not a flow-detection model**; it forecasts the level, which violates Gravity's "never forecast flow" rule if used naively for timing.
- Bilateral CZK-EUR only; no portfolio-flow data.

## Verdict
**Supporting.** Strong empirical grounding for the carry/pull-factor channel in CZE and a clean fundamental panel for the country dossier, but it is a fundamentals-equilibrium paper — useful as a slow conditioning layer, peripheral to the high-frequency flow-detection core.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
