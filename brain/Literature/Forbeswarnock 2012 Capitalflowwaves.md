---
title: "Capital Flow Waves: Surges, Stops, Flight, and Retrenchment"
authors: "Kristin J. Forbes, Francis E. Warnock"
year: 2012
venue: "Journal of International Economics (NBER WP 17351)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [event-identification, cloglog-panel, SUR, contagion-modeling]
alpha: [A1, A3, L1, L2, L5]
markets: [global]
relevance: 5
pdf: "research/papers/forbeswarnock_2012_capitalflowwaves.pdf"
tags: [gravity/lit]
---

# Forbes & Warnock 2012 — Capital Flow Waves (Surges, Stops, Flight, Retrenchment)

> **One-line:** Global risk (VXO/VIX) is the **only** variable that consistently predicts all four extreme-flow episode types — high risk → more stops/retrenchment, fewer surges/flight — while domestic fundamentals and **capital controls have essentially no predictive power** for foreign-driven surges/stops.

## Citation
Forbes, K. J. & Warnock, F. E. (2012). "Capital Flow Waves: Surges, Stops, Flight, and Retrenchment." *Journal of International Economics* 88(2): 235–251 (NBER Working Paper No. 17351, Aug 2011, rev. Feb 2012).

## The question
What drives *extreme* movements in international capital flows, and does it matter whether you measure flows gross (separating foreign vs. domestic investors) instead of net? Are these "waves" driven by global push factors, contagion, or domestic pull factors — and do capital controls insulate a country?

## Method & data
The paper's central methodological contribution: a **gross-flow episode taxonomy** distinguishing the actor. Using **quarterly gross BOP flows, 58 countries (54 in regressions), 1980–2009**:
- **Surge** = sharp ↑ gross inflows (foreigners buy in)
- **Stop** = sharp ↓ gross inflows (foreigners pull back)
- **Flight** = sharp ↑ gross outflows (domestics send money abroad)
- **Retrenchment** = sharp ↓ gross outflows (domestics bring money home)

Episode rule: year-over-year change in 4-quarter gross flow exceeds ±2 SD (of trailing 5-yr/20-quarter rolling mean) at least once, with the episode spanning all consecutive quarters beyond ±1 SD, length >1 quarter. Then a **complementary log-log (cloglog)** panel (extreme-value cdf, since 83% of obs are zeros) for Prob(episode=1) on lagged **global** (VXO risk, global M2 liquidity, global long rate, global growth), **contagion** (regional dummy, trade-linkage-weighted, BIS bank-linkage-weighted rest-of-world episodes), and **domestic** (financial depth = mkt-cap/GDP, Chinn-Ito capital controls KAOPEN, growth shock vs trend, public debt/GDP, GDP per capita) factors. Estimated as a SUR system allowing cross-episode error correlation, SEs clustered by country.

## Key findings (with numbers)
- **Global risk (VXO) is the dominant, only-consistent predictor:** positively correlated with stops & retrenchment, negatively with surges & flight (flight only at 10%). Robust across VIX, CSFB Risk Appetite Index, and Variance Risk Premium (VRP) — VRP isolates risk *aversion* specifically and still loads on stops(+)/surges(−), so it is risk aversion, not just uncertainty.
- **Other global factors are episode-specific:** strong global growth → more surges, fewer stops/retrenchment. High global interest rates → retrenchment. **Global liquidity (M2 growth) is NOT significant for any episode** — strikingly against the "global liquidity glut drives surges" view.
- **Contagion matters for stops & retrenchment:** trade-linked, bank-linked, and geographic-neighbor episodes raise the probability of same-type stop/retrenchment.
- **Domestic factors largely insignificant / non-robust:** negative growth shock → stops; positive → surges; richer countries → retrenchment; but most fail robustness. **Capital controls (Chinn-Ito + de facto + Schindler + Ostry measures) show NO significant effect on surges or stops** — controls don't insulate against foreign-driven flow volatility (only weak link to flight).
- **Gross vs. net is decisive:** repeating with net-flow episodes, global risk is **no longer significant** for surges/stops, and some signs flip (counterintuitively, controls→stops). Foreign and domestic actions counteract each other in net flows, masking the risk signal.
- **Flows are hard to fit:** simple logit pseudo-R² = 0.04 (flight), 0.07 (surges), 0.13 (retrenchment), 0.15 (stops). Episode-type correlations: stops↔retrenchment 0.47, surges↔flight 0.37 (consistent with global driver); stops↔flight and surges↔retrenchment negative.
- During the GFC, stops spiked to **78% of the sample in 2008Q4** (because mass retrenchment by domestics = stop of foreign inflows everywhere).

## Mechanism
Low global risk → foreigners buy abroad (surges) AND domestics buy abroad (flight) simultaneously; high global risk → foreigners pull home (stops) AND domestics pull home (retrenchment). The actor-symmetric response to a single global risk factor is why net flows hide the signal and gross flows reveal it. Contagion propagates stops/retrenchment through trade/bank/geographic linkages. Domestic fundamentals are second-order for the *extreme* episodes.

## -> Gravity application
This is a **foundational core paper** for L1/L2 and A1/A3. Concretely: (1) **The four-way gross-flow taxonomy IS Gravity's flow-state ontology** — the L1 flow-sensor should classify each country's regime as surge/stop/flight/retrenchment (foreign-in, foreign-out, domestic-out, domestic-in), never collapse to net. The ±2-SD-over-trailing-5yr episode rule is a ready-made, non-look-ahead detector to port directly into L1. (2) **A1 flow-momentum**: surges/flight cluster, stops/retrenchment cluster — momentum within an episode is tradable once detected. (3) **L2 regime-detector**: global risk (VXO/VIX, or better VRP for pure risk aversion) is the master gate — risk-on vs risk-off flips the sign of which episode is likely; this validates VIX as the primary regime variable but with the honest caveat (see Cerutti) that it *predicts episode incidence*, not magnitude. (4) **A3 spillover/lead-lag**: the trade-linkage and bank-linkage contagion weights are a concrete construction for cross-country lead-lag — when a financially-linked partner stops, you are more likely to stop next; build the same BIS/DOTS-weighted neighbor-episode feature. (5) **Do NOT model capital controls as a flow dampener** — they don't work on foreign-driven episodes.

## Limitations & caveats
- Quarterly, low frequency; pseudo-R² 0.04–0.15 — predicts *incidence* of extreme episodes weakly, not flow magnitude or returns. Detect-don't-forecast applies hard here.
- Correlational, explicitly "we do not assess causation."
- Episode definition is ad hoc (±SD thresholds, 5-yr window) — a choice, not a unique truth; sensitive to window length.
- Gross-flow residency confounded by tax havens / financial centers.
- Sample skews to high-income countries with better data; flight is "more idiosyncratic and harder to explain."

## Verdict
**Core** — alongside Cerutti, the backbone of Gravity's flow-detection design. It gives (a) the canonical surge/stop/flight/retrenchment taxonomy the flow-sensor should adopt, (b) the empirical primacy of global risk as the regime variable, (c) the gross>net imperative, and (d) the concrete contagion/linkage construction for spillover signals. The low R² is itself a load-bearing lesson: detect realized episodes and trade their price consequence; do not pretend to forecast the wave.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
