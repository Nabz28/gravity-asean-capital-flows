---
title: "Box 2: Understanding non-resident bond statistics and recent changes"
authors: "South African Reserve Bank (Quarterly Bulletin statistical box)"
year: 2021
venue: "SARB Quarterly Bulletin — Statistical Box 2"
type: literature-note
category: "Country Microstructure Index"
methods: [data-methodology, settlement-vs-trade-date, participation-rate, holdings-vs-transactions]
alpha: [A1, A4, L1, L5]
markets: [ZAF]
relevance: 4
pdf: "research/papers/sarb_2021_nonresident_bond_stats_box.pdf"
tags: [gravity/lit]
---

# SARB 2021 — Non-resident Bond Statistics (Settled vs Matched)
> **One-line:** JSE switched non-resident bond stats from MATCHED-trade to SETTLED-trade in Nov 2020, and the two are not comparable — 2019 showed net SALES of R39.1bn (matched) vs net PURCHASES of R76.8bn (settled), so picking the wrong series flips the sign of your flow signal.

## Citation
South African Reserve Bank (2021). *Box 2: Understanding non-resident bond statistics and recent changes*. Quarterly Bulletin statistical box (JSE-sourced non-resident bond data).

## The question
A data-methodology / interpretation note: how should the JSE-published non-resident bond statistics be read after the November 2020 switch from a matched-trade to a settled-trade compilation basis, and what do settled-trade data reveal about the dimensions of non-resident activity (trade type, issuer sector, participation rate, holdings vs transactions) in the SA government bond market?

## Method & data
- **Source:** JSE Limited non-resident transactions + National Treasury holdings + SARB. Daily, measured at consideration (and nominal) value, roughly 2016–2021.
- **Definitions:** *Matched trades* = booked but ownership/payment not yet transferred (measured on trade date). *Settled trades* = ownership transferred + paid (measured on settlement date, ~T+3). Settled history available from Jan 2019.
- **Decompositions:** by trade type (outright vs repo; standard spot vs structured vs options); by issuer sector (national govt, public corp, local govt, private corp); participation rate (non-resident purchases+sales / total turnover); holdings by instrument (R186, R2030, R2048, R2035, R2032; ILBs I2038/I2029).

## Key findings (with numbers)
- **Sign-flip between measures (the headline):** 2019 = net sales of **R39.1bn** (matched) vs net purchases of **R76.8bn** (settled). 2020 = both net sales but **R126bn** (matched) vs **R39.9bn** (settled). Matched includes trades that were later rolled/cancelled before settlement → systematically different magnitude AND sign.
- **Participation rate:** averaged **6.8% in 2019**, spiked to a high of **14.6% in July 2020** (Covid volatility/perceived risk), then fell back to ~pre-pandemic levels in 2021.
- **Holdings:** non-resident SAGB holdings rose in nominal value from **R713bn (end-2018) to R838bn (Nov 2021)**, but as a SHARE of total SAGBs fell from a high of **42.8% (March 2018) to 28.2% (Nov 2021)** as government issuance ballooned.
- **Concentration:** non-resident holdings AND net transactions are dominated by the most liquid 5-year **R186** benchmark (largest single contributor), then R2030/R2048/R2035/R2032; ILB holdings subdued.
- **Trade type:** mostly outright, standard spot trades; some net repo buying in the 13 months to Nov 2021. National government bonds dominate.
- **Holdings≠transactions gap:** persistent wedge attributable to **off-exchange transactions** (direct resident↔non-resident deals not in trading stats but reflected in holdings).
- **Price linkage:** R186 yield spiked early-2020 (Covid) alongside non-resident net SALES; net purchases late-2020/early-2021 coincided with the yield DECLINE — i.e. flow and yield move together.

## Mechanism
Pure microstructure/data-plumbing: the trade-date vs settlement-date timing difference (~3 days) plus cancellation of unsettled matched trades makes the two series structurally different. Off-exchange deals mean holdings data captures activity invisible in transaction data. Non-resident demand concentrates in the liquid benchmark, so flow pressure transmits to the R186 yield.

## -> Gravity application
- **L1 flow-sensor (ZAF) — data hygiene gate:** This is a hard constraint on Gravity's South Africa bond sensor: ALWAYS use the **settled-trade** JSE series, never mix with pre-Nov-2020 matched data, or the flow signal sign inverts (the R39.1bn-sales-vs-R76.8bn-purchases example is the cautionary tale). Pairs directly with [[Mamburu 2025 Portfolioflows Assetprices]], which validates JSE settled transactions against BoP.
- **L5 validation:** The holdings-vs-transactions wedge (off-exchange deals) tells Gravity that JSE transaction flow will systematically miss some real positioning — use the 28.2%/838bn holdings series as an independent cross-check on cumulative detected flow.
- **A4 mechanical flows / A1 momentum:** The R186 concentration means Gravity can run the ZAF bond flow signal at the single-benchmark-bond level (R186 yield + R186 non-resident net purchases) rather than a basket, sharpening the price-consequence trade. Participation-rate spikes (6.8%→14.6%) are a regime/stress flag for L2.

## Limitations & caveats
- A statistical/explanatory box, NOT research: no model, no regression, no t-stats, no causal claims.
- Coverage is short (mostly 2016–2021) and SA-specific; settled history only from 2019 limits backtest depth.
- Consideration-value (not nominal) measurement and off-exchange invisibility mean the flow series is an imperfect proxy for true cross-border movement.

## Verdict
**Supporting.** Not a results paper, but operationally important: it defines the exact data construction Gravity must use for the ZAF bond flow sensor and warns of a sign-flipping pitfall. Essential plumbing reference for the country dossier and the L1 sensor, complementing the Mamburu briefing.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Research Foundation]] · [[Feasibility Verdict]]
