---
title: "International Asset Allocations and Capital Flows: The Benchmark Effect"
authors: "Claudio Raddatz, Sergio L. Schmukler, Tomás Williams"
year: 2017
venue: "IIEP Working Paper 2017-10 (GWU); forthcoming Journal of International Economics"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [panel-regression, event-study, micro-fund-allocations, variance-decomposition]
alpha: [A4, A1, A3, L1, L3]
markets: [global, ISR, ARG, COL, VEN, KOR, TWN, QAT, ARE]
relevance: 5
pdf: "research/papers/httpswww2.gwu.eduiiepassetsdocspapers2017WPWilliamsIIEPWP2017-10.pdf"
tags: [gravity/lit]
---

# Raddatz, Schmukler & Williams 2017 — International Asset Allocations & Capital Flows: The Benchmark Effect
> **One-line:** A +1% rise in a country's benchmark index weight raises the typical tracking fund's country weight by **0.7%** (passive funds ~one-for-one); benchmarks explain **~40% of mutual-fund capital flows (70% during big index events)**, and MSCI upgrades/downgrades generate **+1.5% CAR at announcement and +3.5% at the effective date** in prices — index rebalancing is a *pre-dated, mechanical, observable* flow that moves price and FX.

## Citation
Raddatz, C., Schmukler, S. L., & Williams, T. (2017). "International Asset Allocations and Capital Flows: The Benchmark Effect." IIEP-WP-2017-10, George Washington University; forthcoming *Journal of International Economics* (publ. 2017, vol. 108).

## The question
Do well-known benchmark indexes (MSCI EM, MSCI World, JPM bond indexes) *mechanically* drive international mutual-fund country allocations, and through them cross-border capital flows, asset prices, and exchange rates — over and above macro fundamentals? In short: is index membership itself a flow/price force?

## Method & data
- **Data:** Novel monthly micro panel of country-level portfolio weights for **2,837 equity + 838 bond international (multi-country) funds**, matched to the country weights of their *declared* benchmarks, Jan-1996 to Jul/Sep-2012 (some price work to 2014). Sources: EPFR + Morningstar Direct for fund weights; FTSE/JPM/MSCI for benchmark weights (86% of equity funds track MSCI). Equity funds ~US$1.05-1.2tn AUM.
- **Method:** (1) Panel regression of fund country weight on benchmark country weight (coefficient α, fund controls + country/time FE). (2) Exploits **exogenous, pre-announced upgrades/downgrades** and presence in *multiple* benchmarks to argue causality (vs common-shock / reverse-causality). (3) Variance decomposition: share of fund flows explained by "benchmark reallocation." (4) **Event study** of daily abnormal returns and FX around 79 well-identified upgrade/downgrade episodes, separating announcement vs effective dates (180-day pre-event estimation, returns vs global factor).

## Key findings (with numbers)
- **Allocation sensitivity (α):** +1% benchmark weight → **+0.70% fund weight** on average; explicit indexing funds **~0.92** (near one-for-one), mildly active 0.82, truly active still significant with ~**50%** of allocations explained by benchmarks. Benchmark term in the weight regression ≈ 0.77 baseline.
- **Flows:** benchmark reallocation explains a non-trivial **38.7%** of capital-flow variation across all funds; **67.8%** for explicit indexing funds, **22.6%** more broadly. During *large exogenous index changes* the share rises to **72.7%** (vs 14.3% in tranquil times). EPFR funds ≈ 25% of total foreign portfolio flows, so the aggregate footprint is material.
- **Country events:** benchmark reallocation explains 27.5% (Venezuela) to **62.9% (Israel)** of capital flows around its own up/downgrade; **88.7%** of *explicit-indexing* flows in Israel.
- **Price event study (79 episodes, pooled sign-normalized):** raw returns +2.62% at peak; **excess +1.52%, abnormal +1.83%** at peak. Splitting dates: announcement effect is permanent and positive; **effective-date** cumulative returns jump **3.5% to 4.3%** in the week prior to effective day, *peaking at the effective date* with only partial reversal after 4 weeks → classic price-pressure, liquidity-constrained demand shock. (Intro headline: ~1.5% around announcement, ~3.5% around effective.)
- **FX:** exchange rate appreciates/depreciates **0.5-0.61%** at peak around up/downgrades; sign correct but statistically fades within ~2 weeks (partly central-bank intervention).
- **Israel case (June-2009 announce → May-2010 effective MSCI EM→World upgrade):** passive funds dropped Israel's EM weight to zero *exactly at the effective date* (not at announcement), driving capital outflows and negative returns despite the upgrade being "good news."

## Mechanism
Benchmark-tracking funds (passive and closet-index) are pinned to index weights, so an index reweighting/up-down-grade forces coordinated rebalancing → mechanical, *uninformed*, calendar-known cross-border flow. Because real-world liquidity can't absorb the spike, prices peak at the effective date (price pressure) and only partly revert. Active funds dilute but do not break the link. Crucially, the effect runs *opposite* to fundamentals in cases like Israel (a fundamentals-driven upgrade triggers outflows), explaining "counterintuitive" flow/price moves.

## -> Gravity application
Direct backbone of **A4 (mechanical/index-rebalancing flows)** and a core L1 sensor input. Concrete uses: (1) The **0.7 (passive 0.92) weight pass-through + benchmark-explains-40%-of-flows** lets Gravity *compute expected flow* into a country from announced MSCI/FTSE/JPM weight changes (AUM tracking that benchmark × Δweight × pass-through) — a forecastable *quantity* of mechanical flow that we then trade as A4. (2) The **announcement (+1.5%) → effective-day (+3.5%, peaking, partial reversal)** template gives a dated entry/exit: accumulate into the effective date, fade the partial reversal. (3) The result that **prices peak at the effective date, not announcement**, tells L3 the price impact is *not* fully pre-arbitraged in EM — the tradable window is the week before effective day. (4) The **FX 0.5-0.61% move** wires the same event into the FX leg of Gravity (equity-flow → currency). (5) Israel-style cases warn L2/A1 that for index-event-driven flow, *ignore fundamentals* — the signal is the index calendar, not macro. This is the cleanest cross-country, multi-asset (equity+FX) evidence that detected mechanical flow moves price.

## Limitations & caveats
- Identification leans on event timing + multi-benchmark presence, not randomization; authors argue against common-shock/reverse-causality but it is inference, not a clean experiment.
- Fund country returns are *imputed* from country indexes (89% corr with actual) — fund-level flow precision is limited.
- Effective-day price effect only *partially* reverses within 4 weeks; long-run permanence is not pinned down (matters for A4 holding period).
- FX effect is small and short-lived (intervention) — the equity/bond price leg is the more reliable trade than the FX leg.
- Sample ends ~2012/2014; ETF share has grown since (see Converse-Levy-Yeyati-Williams), so today's mechanical-flow magnitudes are likely *larger*.

## Verdict
**Core.** The definitive cross-country quantification of the "benchmark effect": it converts a *known, scheduled* index event into a *measurable expected flow* and a *dated price/FX consequence*. Supplies the exact pass-through (0.7/0.92), flow-share (40%/70%), and effective-day CAR (3.5-4.3%) that Gravity's A4 sleeve and L3 impact kernel need. Pairs directly with Petajisto 2011 (US elasticities) and Converse et al. 2018 (ETF amplification).

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
