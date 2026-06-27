---
title: "The Share of Systematic Variation in Bilateral Exchange Rates"
authors: "Adrien Verdelhan"
year: 2013
venue: "Conference draft (ECB, March 2013); later published Journal of Finance 73(1), 2018"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [factor-model, cross-sectional-sorting, time-series-regression, beta-sorting]
alpha: [A5, A3, L2]
markets: [global]
relevance: 4
pdf: "research/papers/httpswww.ecb.europa.eueventspdfconferences1306272.1a_A.Verdelhan_Paper.pdf"
tags: [gravity/lit]
---

# Verdelhan 2013 — The Share of Systematic Variation in Bilateral Exchange Rates
> **One-line:** Just **two risk factors — "carry" and "dollar" — explain 20% to 90%** of daily-to-annual bilateral FX moves (R² 19-91% in developed, 10-75% in developing floaters); the new **dollar-beta-sorted cross-section** pays 0.4%/yr for low-beta vs **7.6%/yr for high-beta currencies (Sharpe ≈ 0.6)**, proving exchange rates are mostly *common global shocks*, not idiosyncratic.

## Citation
Verdelhan, A. (2013/2018). "The Share of Systematic Variation in Bilateral Exchange Rates." ECB conference draft (March 2013); published *Journal of Finance*, 73(1), 375-418 (2018).

## The question
Individual bilateral exchange rates look almost entirely idiosyncratic (macro regressions deliver ~0% R²). Is that true, or is there a small set of *common risk factors* that account for a large, systematic share of every currency's movement — and do those factors carry risk premia in the asset-pricing sense?

## Method & data
- **Two factors, both built from currency portfolios (vs USD):**
  - **Carry factor** = change in exchange rates between baskets of *high-interest-rate* vs *low-interest-rate* currencies (HML-FX).
  - **Dollar factor** = average change in the USD vs all other currencies.
- **Regression:** each bilateral FX change (t→t+1) on the carry factor, a "conditional carry" (carry × country's own interest-rate differential), and the dollar factor. The dependent currency is *excluded* from the factors to avoid mechanical fit.
- **Data:** end-of-month spot & forward FX from **Barclays and Reuters via Datastream, Nov-1983 to Dec-2010**; **13 developed countries** + **18 developing countries** with floating regimes. Run at daily, monthly, quarterly, and annual frequencies.
- **New cross-section:** sort currencies into 6 portfolios by their time-varying *dollar beta* (loading on the dollar factor); go long/short based on the average forward discount sign; compare to interest-rate-sorted (carry) portfolios.

## Key findings (with numbers)
- **Macro baseline R² ≈ 0:** contemporaneous IP growth + inflation give essentially zero adjusted R² on monthly developed-country FX, 1983-2010 → each rate looks idiosyncratic.
- **Factor R² jumps by an order of magnitude:** carry factor alone → adjusted R² **0% to 23%**; adding the dollar factor pushes higher (e.g. **USD/GBP R² = 51%**). Across countries: **R² = 19-91% (developed), 10-75% (developing floaters)**. Distribution of R²s is *stable across all four frequencies* (daily→annual).
- **UIP redux:** in country-level UIP tests, betas are **all below one and mostly negative**; of 13 developed countries only 3 give positive betas, none significant; 10 of 13 are >1 std error from the UIP value of 1 → the forward-premium anomaly holds.
- **Dollar-beta-sorted cross-section (novel):** average log excess returns rise monotonically from **~1.3% (portfolio 1) to ~7.1% (portfolio 6)** annually; the conditional high-minus-low **dollar-beta portfolio earns 7.6%/yr (low-beta only 0.4%/yr), Sharpe ≈ 0.6 over 30 years**. Covariance with the *dollar* factor prices this cross-section; covariance with the *carry* factor does not.
- **Determinants of the systematic share:** countries with higher FX R² also have higher comovement in *equity and fixed-income* markets and in *output/consumption growth* — the systematic share is tied to real and financial integration, not just to interest rates.

## Mechanism
Bilateral exchange rates are dominated by two priced global risk factors. The *carry* factor captures cross-sectional currency risk (high-yield currencies load positively and crash in bad states); the *dollar* factor is a conditional aggregate USD risk premium that is positive when the average foreign-minus-US interest rate is positive. A currency's R² is its exposure to global shocks — high for integrated economies, low for insulated ones — consistent with an Euler-equation/SDF view where currencies are claims on global marginal utility.

## -> Gravity application
Strong support for **A5 (carry)**, **A3 (lead-lag/spillover via a common factor)**, and **L2 (regime detection)**. (1) The **dollar factor is a buildable global regime variable**: Gravity can compute it directly from its TradingView FX cross-rates as the average USD move, and use its sign/level as a master risk-on/risk-off switch in L2 — when the dollar factor is strong, EM currencies sell off together. (2) The **carry factor (HML-FX)** is the cross-sectional A5/A2 signal, here shown to be a genuine *risk factor* — reinforcing that Gravity should trade it market-neutral and gate it by regime. (3) The headline R² result is a **design constraint for L1**: because 20-90% of any single currency is *common factor*, a per-country flow signal must first **residualize the currency against the carry + dollar factors** to isolate the country-idiosyncratic move that actually reflects local flow — otherwise Gravity will mistake a global dollar shock for country-specific flow (the exact trap Kalemli-Özcan also warns of). (4) The **dollar-beta sort** gives a concrete per-country state variable for the dossier: each node's *dollar beta* sizes how much of its FX is global vs local, telling Gravity which countries are tradeable on idiosyncratic flow (low beta) vs only on the global axis (high beta). (5) R² ties to equity/bond/output comovement → use cross-market comovement as a feature to predict which nodes are "factor-driven."

## Limitations & caveats
- The high R²s come from **contemporaneous** factor regressions — they describe, they do **not forecast**; FX remains hard to predict out-of-sample.
- Two-factor structure is estimated over 1983-2010; factor loadings and the dollar-beta cross-section can be unstable, especially across crisis regimes.
- Developing-country sample restricted to *floating* currencies; silent on pegs/managed floats (several Gravity nodes).
- Forward/spot data quality varies for thin EM currencies; bid-ask and CIP-deviation episodes (2008) can distort.
- The dollar factor's risk-premium interpretation depends on the average-forward-discount conditioning, which is itself somewhat in-sample.

## Verdict
**Supporting (core for L1/L2 design discipline).** Not a flow-detection paper, but it establishes the single most important structural fact for Gravity's flow sensor: most of a currency's variation is two common factors, so country-level flow signals must be factor-residualized first. It also hands Gravity a directly computable dollar-factor regime variable and validates the carry factor as priced risk. Highly relevant as a guardrail and a regime input.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
