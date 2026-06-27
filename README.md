# Gravity — Capital-Flow Detection Engine

A research project to **detect cross-border capital flows into markets (FX, equities, bonds) and trade the price consequence of that flow**. The sample is a **30-country universe across six regions**, with **ASEAN as the live deployment focus** (home market, best data, near-term catalysts). This repository is the project's brain: the strategy, the proof of what is and is not possible, the full literature review, the per-country flow maps, and the code.

It is a research workspace, not a live trading system, and nothing here is investment advice.

---

## If you are an AI or a new analyst picking this up, read this first

You can understand the entire project from these seven facts.

1. **The goal.** Detect where foreign money is flowing across a 30-country universe (six regions: ASEAN, Asia ex-ASEAN, Latin America, EMEA, the Gulf, and developed-market anchors) and trade the price it pushes. ASEAN is the first build; the cross-sectional opportunity is global. The four developed anchors (United States, euro area, United Kingdom, Australia) are in the sample as the global *push source*, not as flow targets.

2. **The one rule that defines everything.** *Detect flow, never forecast it.* We proved (on our own data and in the literature) that forecasting future flow from macro data is near-impossible. Detecting flow that is happening now, and trading its persistent price impact, is tradable. See [`docs/FEASIBILITY_VERDICT.md`](docs/FEASIBILITY_VERDICT.md).

3. **Why it works.** Flows have persistent, gradual price impact (a dollar of order flow moves price several dollars, and foreign flow in many markets leads returns by a day or two). So we do not need to predict the flow, only to see it faster and ride the consequence.

4. **The five ways we make money (the Alpha Engine).** A1 flow momentum, A2 cross-sectional market-neutral long/short, A3 lead-lag and spillover, A4 mechanical index-rebalancing flows, A5 carry with a risk-off switch. See [`docs/ALPHA_ENGINE.md`](docs/ALPHA_ENGINE.md).

5. **The data unlock.** Many exchanges publish daily foreign buy/sell tapes (in ASEAN: Indonesia, Thailand, Philippines, Vietnam; also Korea, Taiwan, Brazil, South Africa, and China and Hong Kong via Stock Connect), and US-listed single-country ETFs give a free daily foreign-flow proxy for the whole universe. That is the L1 sensor.

6. **The live catalysts.** Vietnam's FTSE upgrade to Emerging (around September 2026), the Philippines joining the JPMorgan GBI-EM bond index (29 January 2027), and the recurring MSCI Emerging Markets reviews are scheduled, known-direction flow events.

7. **Where to go next.** Start at the brain: open [`brain/Gravity Index.md`](brain/Gravity%20Index.md). Then read the three design docs in `docs/`, then the flow maps in `deliverables/`. The full evidence base is in `brain/Literature/` and `research/`.

---

## The universe (the 30-country sample)

| Region | Markets | Role |
|---|---|---|
| ASEAN | Indonesia (home), Malaysia, Thailand, Philippines, Vietnam, Singapore | Live focus, best data |
| Asia ex-ASEAN | China, India, South Korea, Taiwan, Hong Kong, Japan | Core targets and hubs |
| Latin America | Brazil, Mexico, Chile, Colombia, Peru | Targets |
| EMEA emerging | South Africa, Turkey, Poland, Hungary, Czechia, Saudi Arabia | Targets |
| Gulf and MENA | UAE, Qatar, Egypt | Targets, thinner |
| Developed anchors | United States, euro area, United Kingdom, Australia | Push source, not targets |

ASEAN was the first scope because of its data quality and dated catalysts; the research, the brain, and the cross-sectional engine cover all 30.

---

## Repository map

```
.
├── README.md                 ← you are here
├── docs/                     ← the strategy (read these in order)
│   ├── FEASIBILITY_VERDICT.md    what is and is not possible, proven on our data + the literature
│   ├── ALPHA_ENGINE.md          the 5 ways detection makes money + the build plan
│   └── ASEAN_FLOW_MASTERPLAN.md  the data and analysis spine (ASEAN-focused, generalises)
├── deliverables/             ← the flow maps (PDF)
│   ├── Global_Equities_Map.pdf   the full 30-country equity flow map
│   ├── ASEAN_Equities_Map.pdf    the ASEAN deep-dive (focus subset)
│   ├── ASEAN_Bonds_Map.pdf       ASEAN government-bond flow map
│   └── ASEAN_FX_Map.pdf          ASEAN currency flow map
│                                 (each answers: how to enter, how it is structured for
│                                  foreigners, size and risk, per-market detail, drivers,
│                                  cross-market links, and a "What should QRD do" plan)
├── brain/                    ← the Obsidian knowledge vault (the "mapped-out brain")
│   ├── Gravity Index.md         the map-of-content; start here and follow the [[wikilinks]]
│   ├── (concept notes)          Thesis, Feasibility Verdict, Alpha Engine, Country Sample,
│   │                            Country Dossiers, Build Roadmap, Project Locations, etc.
│   ├── Literature Index.md      master index of the literature review
│   ├── (12 category indexes)    Order Flow, Push-Pull, Connectedness, Carry, ML/EWS, etc.
│   └── Literature/              190 deep-read paper notes (method, numbers, mechanism, use)
├── research/                 ← the literature review as source material
│   ├── RESEARCH_FOUNDATION.md    the 24-paper canon + literature-to-algo mapping
│   ├── clusters/                12 annotated bibliographies (global/methodology papers)
│   ├── countries/               30 per-country dossiers + _COUNTRY_INDEX.md (the flow-data map)
│   ├── urls/                     link lists to every paper (so you can fetch them yourself)
│   └── PENDING_PDFS.md           the few papers still to acquire
├── code/                     ← the pipeline
│   ├── scripts/                 Python: CEIC + TradingView scrapers, ingest, feature build
│   ├── analysis/                R: the v1 econometrics + the results CSVs (aggregate outputs)
│   └── config/                  the country universe and data-source maps (JSON)
└── data-schema/              ← data dictionaries (the schema, not the licensed data itself)
```

---

## The thesis, in full

Capital is attracted to economies whose macro state implies higher risk-adjusted return and lower risk (the "gravity" metaphor). We do not assume which macro parameters matter. We measure the flows directly and trade the price they move.

A first version (Gravity v1) modelled a global 29-country panel with a single price-based flow proxy and found very low predictive power (R-squared of 1 to 2 percent). That was the wrong target. The honest read: macro data explains *where* capital sits, not *when* it moves. So we pivoted: model FX, equities and bonds separately, and switch from inferring flow from prices to **measuring** flow directly from the data the exchanges publish. ASEAN is the first deployment; the same engine extends across the 30-country sample.

## Feasibility (this is the load-bearing part)

We tested it on our own data and cross-checked three independent literature passes. The verdict:

- **Detect / nowcast flow from macro and market data: yes.** Contemporaneous global "push" factors explain about 31 percent of the flow proxy across the ASEAN subset (up to 61 percent for Singapore, which confirms it as a regional risk thermometer).
- **Forecast future flow timing from macro: no.** Lagged macro gives an out-of-sample R-squared of about minus 0.03, and flows barely predict themselves month to month. This matches the entire push-pull literature.
- **Therefore:** build a detection plus regime plus cross-sectional-allocation plus spillover engine, validated out of sample against a random walk and a global-risk-only null. Never a flow-timing forecaster. Any single-country monthly model that shows above 50 percent out-of-sample R-squared is a look-ahead bug, not a win.

Full detail and the numbers: [`docs/FEASIBILITY_VERDICT.md`](docs/FEASIBILITY_VERDICT.md).

## The evidence base (the literature review)

190 papers were read in depth and turned into structured notes, each with the method, the key numbers, the mechanism, and how it applies to this project. They are sorted into 12 categories:

Push-Pull Determinants, Flow Nowcasting, Order Flow and Price Impact, Foreign Flows and Returns, ETF and Fund Flows, Connectedness and Spillover, Carry and Currency Risk, ML and Early Warning, Index Rebalancing and Mechanical Flows, Country Microstructure, Cross-Sectional Allocation, and Backtest and Validation.

Navigate them from [`brain/Literature Index.md`](brain/Literature%20Index.md) (thematic) or [`brain/Literature By Market.md`](brain/Literature%20By%20Market.md) (by country). The per-country flow-data map (where the measured foreign flow lives in each of the 30 markets, and the tradable signal) is in [`research/countries/_COUNTRY_INDEX.md`](research/countries/_COUNTRY_INDEX.md).

## How to continue building (Phase 0)

The next concrete step is the L1 flow sensor plus L2 regime detector:

1. Pull the single-country ETF daily shares-outstanding and premium/discount for the whole universe (free, daily), and the daily foreign net-buy tapes for the markets that publish them (the ASEAN four, plus Korea, Taiwan, Brazil, South Africa, and China and Hong Kong via Stock Connect). Normalise into one panel.
2. Build the global push/regime state (VIX, the dollar index, US 2y and 10y, China).
3. Confirm the flow-to-return lead per market, then stand up the cross-sectional long/short gated on the risk state, neutralised by region.
4. Wire the scheduled event trades (Vietnam upgrade, Philippines bond-index entry, MSCI reviews).

The per-instrument action plans ("What should QRD do") are the last page of each PDF in `deliverables/`.

---

## What is deliberately NOT in this public repo, and why

This repo is public, so two categories are excluded for legal reasons. Everything excluded can be regenerated by the code in `code/`.

- **The ~200 source journal PDFs.** These are third-party copyrighted papers. We publish our own annotated notes and the links to each paper (`research/urls/`, and each note's citation), not the PDFs. Use the links to retrieve any paper.
- **The raw macro and market data.** The CEIC macro panel and the TradingView price data are licensed and cannot be redistributed. We publish the data dictionaries (`data-schema/`), the aggregate analysis outputs (`code/analysis/results/`), and the scrapers (`code/scripts/`) so the data can be rebuilt with your own CEIC and TradingView access.
- **Secrets.** No credentials or `.env` files are included.

---

## Glossary

- **Flow.** Net buying or selling by foreign investors. Measured directly here (exchange foreign net-buy, bond foreign ownership, ETF creation/redemption), not inferred from prices.
- **Push vs pull.** Push = global drivers (US rates, the dollar, the VIX) that set *when* money moves. Pull = local drivers (growth, current account, carry) that set *who* gets it.
- **A1 to A5.** The five alpha sources: flow momentum, cross-sectional long/short, lead-lag spillover, mechanical index flows, carry with a risk switch.
- **L1 to L5.** The engine layers: flow sensor, regime detector, signal engine, portfolio and execution, validation.
- **NDF.** Non-deliverable forward, the offshore cash-settled venue used to trade currencies that cannot be moved freely.
- **GBI-EM / WGBI.** The JPMorgan emerging-market and FTSE developed-market local-currency government-bond indices. Membership drives mechanical, scheduled bond flows.

---

*Internal research, assembled 2026. Built by Claude (assisting the Legacy Bridge Capital team). Not investment advice.*
