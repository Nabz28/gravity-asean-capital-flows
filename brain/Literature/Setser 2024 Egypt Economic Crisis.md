---
title: "Egypt's 2023-24 Economic Crisis: Will This Time Be Different? (PIIE Policy Brief 24-6)"
authors: "Ruchir Agarwal, Adnan Mazarei"
year: 2024
venue: "Peterson Institute for International Economics (PIIE) Policy Brief 24-6"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [historical-event-study, exchange-rate-regime-classification, narrative-political-economy]
alpha: [A5, A1, L2]
markets: [EGY]
relevance: 4
pdf: "research/papers/setser_2024_egypt_economic_crisis.pdf"
tags: [gravity/lit]
---

# Agarwal & Mazarei 2024 — Egypt's Eight BOP Crises

> **One-line:** Egypt has run ~one balance-of-payments crisis per decade since 1952 (eight total), each following the same script — overvalued peg → reserve drain → parallel-market premium >100% → step devaluation of 20-45% + IMF money — making EGP devaluations a *mechanically predictable, geopolitically-timed* regime flip rather than a random shock.

## Citation
Agarwal, R., & Mazarei, A. (2024). *Egypt's 2023–24 Economic Crisis: Will This Time Be Different?* PIIE Policy Brief 24-6, August 2024. Peterson Institute for International Economics, Washington DC.
*(Note: the manifest/filename labels this "Setser 2024"; the actual authors are Agarwal & Mazarei. Recorded correctly here.)*

## The question
Will the 2023–24 IMF-backed devaluation/float finally break Egypt's recurring crisis cycle, or will Egypt revert to a fixed/overvalued exchange rate once geopolitical bailout money arrives? Diagnostic, not predictive: what structural features generate the repeating BOP crisis?

## Method & data
- **Approach:** historical event-study + de facto exchange-rate-regime classification (no regression). Covers **1952–2024** (with an 1876 default noted), Egypt only.
- **Data sources:** IMF AREAER regime database (1999–2024, authors extend 2022–24); Ilzetzki-Reinhart-Rogoff (2021) regime chronology (1931–2019); CEIC for the official EGP/USD series; Darvas REER database; IMF WEO for fiscal/CA balances; IMF lending records.
- **Output tables:** the eight crises (Table 1), de facto regime by year (Tables 2–3), and the full **IMF borrowing history 1956–2024** (Table 4).

## Key findings (with numbers)
- **Eight BOP crises since 1952** (1956 Suez, 1962 repeg, 1973 multiple-rate, 1979, 1989–91, 2002–03, 2016, 2023–24) — "roughly one per decade."
- **Devaluation magnitudes:** 1962 −20%; 1979 −44% ($2.56→$1.43); **1989–91 three cuts of −35/−45/−40% = ~80% over three years**; 2016 −45% (Nov, EFF SDR8.6bn = 422% of quota); 2023 −40% (Jan); March 2024 float to ~$0.02.
- **2023–24 trigger chain:** dwindling GCC aid + falling remittances + COVID + Ukraine war eroded reserves and banks' net-FX positions → **parallel-market premium exceeded 100%**, rising CDS, rating downgrades, widening CA deficit (**6.3% of GDP FY23/24 vs 1.2% prior**). The **Oct-2023 Gaza war raised Egypt's geopolitical value**, unlocking **>$50bn** (EU + IMF + UAE + World Bank). IMF program (Dec-2022, stalled) **resumed and augmented $3bn → $8bn in March 2024**, paired with a **38% devaluation + 600bp rate hike + FX-system unification + clearance of the FX payments backlog** and removal of the transfer limit (June 2024).
- **The "geopolitical safety net":** Egypt has the **largest gross financing need of any EM in 2024 (~34% of GDP)**; public debt ~96.4% of GDP, external debt >59%; energy subsidies 23.8% of GDP (2023). Devaluation is resisted because Egypt is the **world's largest wheat importer** (food-price → social-unrest fear) and FX-debt service rises on devaluation.
- **Core thesis:** crises are driven by (1) fixed rates amid persistent twin deficits, (2) reliance on geopolitical rents → IMF programs, (3) state/military-dominated, crony governance that prefers an overvalued rate (military gets cheap FX/imports). The authors expect **Scenario 2 ("perpetual cycle") — reform unlikely**, because crises haven't been severe enough to force change (Drazen-Easterly 2003).

## Mechanism
Overvalued peg + structural CA/fiscal deficits → reserves bleed defending the peg → segmented FX market and a widening parallel-market premium → eventually a forced step devaluation/float, almost always co-timed with an IMF package and Gulf/Western bailout that is *itself a function of Egypt's geopolitical salience*. Once the crisis passes, the authorities re-stabilize the rate and the cycle restarts.

## -> Gravity application
- **L2 regime-detector — high value.** This is a near-perfect template for an EGP **devaluation-risk regime switch**. Observable, *detectable* precursors that Gravity can monitor without forecasting: (i) **reserves / import-cover falling**, (ii) **parallel-market premium widening toward/over 100%**, (iii) **CDS spread blowing out + rating-agency negative actions**, (iv) **IMF program status (stalled vs resumed/augmented)**. When these align, the EGP regime is primed to flip from "stabilized peg" to "step devaluation/float."
- **A5 (carry + risk-switch):** EGP runs as a high-carry currency under the stabilized peg, then suffers a sharp devaluation — the classic "peso problem." Gravity's risk-switch should **exit/short EGP carry when the regime-detector trips**, capturing the −20% to −45% step move as the price consequence of the (geopolitically-timed) capital-flow reversal.
- **A1 (flow-momentum):** the bailout inflow (>$50bn, IMF $8bn, UAE Ras El Hekma deal) is a *detectable mechanical inflow* that re-rates EGP assets post-float; Gravity acts on the detected inflow print, not on predicting the accession of aid.
- **Country dossier anchor for EGP** — Tables 1–4 give the canonical devaluation calendar and IMF-quota draws to backtest the regime model against eight historical events.

## Limitations & caveats
- **Narrative/descriptive, no formal model** — no coefficients, t-stats, or out-of-sample test; identification is historical judgment.
- The crucial precursor *thresholds* (how wide a premium, how low a reserve cover) are described qualitatively, not estimated — Gravity must calibrate them itself.
- **Geopolitical timing is the wildcard:** the Gaza war that triggered the 2024 bailout was exogenous and unforecastable, which is precisely why Gravity should *detect* the resulting flow rather than predict the catalyst.
- Single country; lessons (Korea vs Pakistan analogies) are illustrative, not tested.

## Verdict
**Supporting (strong).** Not a quantitative methods paper, but the single best structured account of *why and when* the EGP regime flips, with a usable eight-event devaluation calendar and a clear, observable precursor set. Core input to the EGP regime-detector (L2) and the A5 risk-switch; underpins treating EGP devaluations as detectable, recurring events rather than noise.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
