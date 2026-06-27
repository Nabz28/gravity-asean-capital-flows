---
title: "International Borrowing, Capital Controls, and the Exchange Rate: Lessons from Chile"
authors: "Kevin Cowan, José De Gregorio"
year: 2007
venue: "NBER / University of Chicago Press (Edwards ed., Capital Controls and Capital Flows in Emerging Economies)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [cross-country-OLS, event-study, balance-sheet-accounting]
alpha: [A5, L1, L2]
markets: [CHL, global]
relevance: 4
pdf: "research/papers/cowan_2007_borrowing_capital_controls_exchange_rate.pdf"
tags: [gravity/lit]
---

# Cowan & De Gregorio 2007 — Borrowing, Capital Controls & the Exchange Rate (Chile)
> **One-line:** The exchange-rate REGIME, not capital controls, drives debt inflows — fixed/managed regimes grow external debt 27–32 pp more over 1991–97 (coef ~0.27 fixed, ~0.24 managed in change-in-debt/GDP), because a credible peg removes the variance penalty on dollar borrowing; the *encaje* (URR) had essentially no effect on the level of inflows or the real exchange rate.

## Citation
Cowan, K. & De Gregorio, J. (2007). "International Borrowing, Capital Controls, and the Exchange Rate: Lessons from Chile." In S. Edwards (ed.), *Capital Controls and Capital Flows in Emerging Economies: Policies, Practices and Consequences*. University of Chicago Press (NBER chapter c0154).

## The question
Why was Chile resilient to the Asian-Russian crisis (1998–99) while peers suffered "sudden stops"? Was it the famous *encaje* (unremunerated reserve requirement / URR on inflows), or something else — exchange-rate regime, bank regulation, currency mismatch? And does the exchange-rate regime systematically determine the volume and composition of debt inflows?

## Method & data
- Two contrasted episodes: late-1970s/early-1980s (strict controls, fixed rate → 1982 twin crisis) vs the 1990s (encaje + crawling band → mild 1999 recession). Data: Central Bank of Chile, IFS, BIS.
- Cross-country OLS (26–57 obs) regressing the change in external debt/GDP and % change in external debt over 1991–97 on exchange-rate-regime dummies (Levy-Yeyati–Sturzenegger de jure & de facto), the Chinn–Ito capital-control index (×−1), exchange-rate volatility, predicted growth, initial debt/GDP.
- Firm-level FECU/SVS panel (~150 nonfinancial firms, 1993–2002) on currency mismatch.
- Sudden-stop comparison table (Calvo–Izquierdo–Mejía episodes) decomposing net-flow reversals into gross-inflow vs gross-outflow shares.

## Key findings (with numbers)
- **Regime dominates.** Fixed-exchange-rate coefficient on Δdebt/GDP = 0.27 (de jure) / 0.29–0.33 (de facto), significant at 1%; managed ≈ 0.24–0.32. Floating is the lowest. Holds across samples; exchange-rate *volatility* coefficient is never significant. Capital-control coefficient is insignificant (and occasionally wrong-signed).
- **Encaje basically didn't move levels or RER.** VAR estimates (De Gregorio–Edwards–Valdés) show interest-rate effects of only 90–150 bp for a 30% encaje, dying within 12 months. Across all studies, *no* effect on the path of the real exchange rate. At most reduced total inflows by ~2% of GDP vs 27% of GDP net inflows 1991–97.
- **Composition tilt is the one real effect.** Short-term debt (narrow def.) fell from 11.3% of total (1991) to 3.4% (1999); the encaje's effect on short-term debt was ~0.5–1 pp of GDP.
- **The decisive resilience factor = no currency mismatch + sound bank regulation.** Firm-level currency mismatch (dollar debt net of derivatives & dollar assets) was <5% of assets (1993–98) and ~0% (1999–2002). Exporters/tradables hold more dollar debt (47.7% vs 19.4% for non-exporters) — they hedge naturally. In 1982 the corporate sector was massively mismatched (53% of FX loans went to nontradables) → twin crisis.
- **"Sudden start," not sudden stop.** In 1998–99 Chilean gross *inflows* actually rose; the net reversal (−7.6% GDP) was a *sudden start of outflows* by residents (AFPs raised foreign-asset share from ~1% to >10%; banks to >6%), making "% explained by inflows" = −39.1% vs a 13-country average of +97.5%.

## Mechanism
A credible fixed/managed peg removes the variance of debt-service in local currency, so risk-averse borrowers take on more (dollar) foreign debt — the peg subsidizes carry-style arbitrage of the interest differential. Conversely, a floating rate prices exchange risk into borrowing decisions and self-limits inflows. The encaje only raises the cost of *short-term* credit, so it reshuffles maturity but is arbitraged away (registered as trade credit, ADR loopholes). Vulnerability comes from mismatch, not the gross stock.

## -> Gravity application
- **L2 regime-detector:** This is direct empirical backing for a regime variable that flags *exchange-rate-regime credibility / managed-peg* states. In managed-peg regimes, detected inflow into a country's debt market should be treated as more *persistent and interest-differential-driven* (an A5 carry signal that can run far before a snap), whereas in floating regimes flow is more self-correcting. Gravity's L2 should down-weight A5 carry positioning when the target country has just floated or has a credible float, and up-weight it under a managed band.
- **A5 carry + risk-switch:** The paper says fixed-rate countries accumulate debt arbitraging the interest differential — exactly the flow Gravity wants to detect. Use de-facto regime classification (LYS / Ilzetzki–Reinhart–Rogoff) as a gating feature for the carry sleeve.
- **L1 flow-sensor design:** Critical lesson — *net* flows can hide everything. Chile's reversal was 100%+ a resident-outflow story. Gravity's flow-sensor must decompose into gross resident vs nonresident legs (AFP/pension and bank balance-sheet recomposition) rather than trade net capital-account prints, or it will mis-time the price consequence.
- **Country dossier (CHL):** Encode that Chilean reversals tend to be "sudden starts" led by AFP foreign-asset rebalancing — a structural feature that recurs (see Da 2016, Valdés 2007).

## Limitations & caveats
- Cross-country regressions, small N (26–57), 1991–97 window; regime/control measures are noisy and the relabeling problem (short→trade credit) plagues the composition result. Authors concede the encaje composition effect "may be blurred."
- Endogeneity: regimes and controls are chosen jointly with the flow environment; identification is weak (de jure capital-control correlation with regime is ~0, but that itself is suspicious).
- Findings are Chile-specific resilience drivers (related-lending rules, FDI-heavy liabilities, copper fiscal buffer) — not mechanically portable to every EM Gravity trades.

## Verdict
**Supporting.** Not a tradable signal by itself, but a strong prior for Gravity's L2 regime layer and the A5 carry sleeve: exchange-rate-regime credibility is a first-order conditioner of cross-border debt-flow persistence, and net-flow data masks resident-led reversals. Pair with De Gregorio 2000 (mechanics of the same URR) and Cowan 2007 sudden-stops (the policy-response companion).

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
