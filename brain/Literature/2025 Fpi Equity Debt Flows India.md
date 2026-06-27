---
title: "Foreign Portfolio Investment in India's Capital Market: A Comprehensive Analysis of Equity and Debt Flows"
authors: "Nishita Thakrar"
year: 2025
venue: "International Journal of Emerging Research in Engineering, Science, and Management (IJERESM), Vol. 4 (1), pp. 37-40"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [descriptive-trend-analysis, linear-regression]
alpha: [A1, L1]
markets: [IND]
relevance: 2
pdf: "research/papers/2025_fpi_equity_debt_flows_india.pdf"
tags: [gravity/lit]
---

# Thakrar 2025 — India FPI Equity & Debt Flows (2019-2024)
> **One-line:** Monthly NSDL FPI net flows show India equity swinging from +₹3.71 lakh-crore (2023) to −₹2.10 lakh-crore (2022) and debt from −₹104,873 cr (2020 COVID) to +₹110,813 cr (2024 post-JPM-index-inclusion) — a clean illustration that the *flow itself* is the volatile, regime-switching quantity Gravity must sense, not forecast.

## Citation
Thakrar, N. (2025). "Foreign Portfolio Investment in India's Capital Market: A Comprehensive Analysis of Equity and Debt Flows." *IJERESM*, 4(1), 37-40. doi:10.58482/ijeresm.v4i1.5.

## The question
How did FPI net flows into India's equity and debt markets behave across 2019-2024, and which macro/global events (COVID-19, US Fed tightening, geopolitics) line up with the big inflow/outflow episodes?

## Method & data
- **Data:** Monthly FPI net-investment records from **NSDL FPI Monitor** (the authoritative free-float Indian custodial flow series) plus Yahoo Finance prices; FY2019-2024, monthly frequency.
- **Method:** Descriptive trend analysis of the inflow/outflow tables, plus a stated linear-regression forecast for 2021-22 (forecast itself not tabulated). This is a data/descriptive paper, **not** an identified econometric study — no coefficients, t-stats, or causal model.

## Key findings (with numbers)
- **Equity net flows (₹ crore, NSDL):** 2019 +101,122; 2020 +170,262; 2021 +25,752; **2022 −121,439** (sharp outflow, Fed hikes + Ukraine); 2023 +171,107; 2024 (partial) +427. The narrative also cites calendar-year gross figures of +₹3,28,401 cr (2020) and +₹3,71,066 cr (2023).
- **Largest single-month equity moves:** Oct-2024 **−94,017** and Mar-2024 **+35,098**; pronounced March and November seasonality flagged as "strategic portfolio rebalancing."
- **Debt net flows (₹ crore):** 2019 +25,882; **2020 −104,873** (COVID flight, with March-2020 alone −60,376); 2021 −10,359; 2022 −15,911; 2023 +68,663; **2024 +110,813** (recovery, consistent with anticipated EM-bond-index inclusion).
- **Stated correlates:** short-run positive correlation of FPI with IIP, FDI, market cap; negative with USD exchange rate (DEXR) and REER (drawing on Hussain & Goswami's Panel-ARDL).

## Mechanism
FPI is framed as a "barometer of investor sentiment": global push factors (US Fed policy, global risk-off, COVID) drive the big reversals while domestic pull factors (valuations after corrections, growth) drive re-entry. Equity and debt flows are only loosely coupled — debt's 2020 collapse and 2024 surge follow a different clock (rate differentials, index inclusion) than equity's.

## -> Gravity application
Feeds **L1 (flow-sensor)** and **A1 (flow-momentum)** for the IND node. The NSDL monthly net-flow series named here is a concrete, free, authoritative input for the India flow-sensor — equity and debt tracked **separately** (this paper proves they diverge). The month-level table is a ready-made labelled history for sign/magnitude validation in **L5**: e.g. did our sensor flag the Oct-2024 −94k equity exodus and the 2020 debt sudden-stop? Use the documented March/November rebalancing seasonality as a calendar control so A1 momentum doesn't mistake mechanical rebalancing for fresh directional flow.

## Limitations & caveats
- Descriptive only: no identification, no out-of-sample test, no reported regression output — correlations are asserted, borrowed from cited studies, not estimated here.
- Predatory-tier journal; single author; 4 pages. Treat numbers as a convenient data digest, not as validated research.
- Aggregate national flows only — no cross-sectional (stock/sector) granularity, so it informs the country-level sensor, not A2 cross-sectional selection.
- Mixes ₹-crore table totals with separately-quoted calendar-year gross figures; reconcile against raw NSDL before wiring into a pipeline.

## Verdict
**Peripheral** — thin on method, but a useful, cheap pointer to the canonical NSDL India flow series and a clean labelled timeline of India's 2019-24 flow regimes for sensor validation. Value is the data source, not the analysis.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
