---
title: "Capital flows, exchange rates and financial conditions in an evolving international monetary system — Malaysia's perspective"
authors: "Central Bank of Malaysia (Bank Negara Malaysia)"
year: 2024
venue: "BIS Papers No 171 (pp. 209-224)"
type: literature-note
category: "Country Microstructure Index"
methods: [narrative-policy-note, descriptive-statistics, financial-conditions-index, correlation-analysis]
alpha: [A1, A5, L1, L2]
markets: [MYS]
relevance: 4
pdf: "research/papers/bnm2024_bis171m_capital_flows_fx_stability.pdf"
tags: [gravity/lit]
---

# BNM 2024 — Malaysia Capital Flows, FX & Financial Conditions

> **One-line:** Domestic pension/insurance NBFIs act as an automatic stabiliser to non-resident bond flows in Malaysia — government-bond holdings of domestic NBFIs vs foreigners ran a correlation of **−0.34 over 2009-25, tightening to −0.81 post-pandemic and −0.84 in the 2017-19 outflow episode**; non-resident bond share peaked near 1/3 of outstanding (2016) and now sits ~1/5.

## Citation
Central Bank of Malaysia (2024). "Capital flows, exchange rates and financial conditions in an evolving international monetary system — Malaysia's perspective." In *BIS Papers No 171*, pp. 209-224. Bank for International Settlements.

> NOTE ON THE FILE: the manifest filename points to the 16-page Malaysia chapter (print pp. 209-224) of the larger BIS Papers No 171 volume. This note covers that chapter only. It is a central-bank *policy note*, not an econometric study — numbers are descriptive/illustrative, not estimated coefficients.

## The question
How do global financial conditions (the dollar cycle, US-rate differentials, global risk appetite) transmit into Malaysian domestic financial conditions through the ringgit and portfolio flows, and what policy framework does BNM use to keep adjustment orderly? Implicit empirical sub-question: who absorbs non-resident flow reversals, and how much do exchange-rate vs term-premium moves account for domestic financial-condition swings?

## Method & data
- Narrative policy note with descriptive charts/tables; data from Central Bank of Malaysia, CEIC, EPFR Global. Coverage roughly 2002-2025 for holdings shares; event windows for Covid-19 (Apr-Dec 2020), the 2022-23 Fed hiking cycle, and the end-2024 "delayed easing" episode.
- Three analytic objects: (1) investor-composition shares of government bonds (MTB/MGS/MGII); (2) BNM's **Financial Conditions Index (FCI)** decomposed into FX, capital-market, and banking components, expressed in std-dev from long-run levels; (3) a stylised event table (Table 1) of cumulative non-resident bond flows, ringgit performance, 10y MGS yield change, and credit growth across three global events.

## Key findings (with numbers)
- **Non-resident bond share:** rose to "almost one third" of outstanding government securities by 2016, now "around one fifth" — still high vs regional peers. Short-term benchmark-driven funds fell from ~2/5 to ~1/3 of non-resident holdings over the past decade; long-term/stable investors rose from 42.0% (Dec-2015) to 58.0% (Dec-2025) of non-resident holdings.
- **Domestic NBFI countercyclicality (the headline empirical fact):** correlation between government-bond holdings of domestic NBFIs (esp. pension funds) and foreign investors = **−0.34 (2009-25)**, **−0.81 post-pandemic**, **−0.84 in the 2017-19 outflow episode**. Pension funds buy as foreigners sell.
- **Event table (Table 1):** Post-GFC (end-2008→12): cumulative non-resident bond inflow +$4.2bn, ringgit +12.4% vs USD, 10y MGS yield −108bp, credit growth 11.5%. 2022-23 Fed hikes: −$4.1bn outflow, ringgit −9.3%, +14bp, 5.4%. End-2024 delayed-easing: −$0.6bn, ringgit −7.8%, +11bp, 4.9%.
- **Covid-19 shock:** non-resident bond outflow of **USD 3.8bn** and a **5% ringgit depreciation**; FCI tightened to ~1.4 std dev (driven by FX + capital-market components). 2022-23 cycle: FCI tightened ~0.9 std dev despite Malaysia's own 125bp hike vs the Fed's 525bp.
- **Pass-through:** a 5% MYR/USD move ≈ +0.1pp core inflation next quarter (short run), +0.2pp over a year — i.e. low ERPT. FCI historically leads real GDP by 2-4 quarters, but spillover to real activity is "more contained" when tightness stays in FX/capital markets vs the banking system.
- **QRI programme** (resident-corporate repatriation incentive) attracted >USD 2bn inflows since 2024; onshore FX daily turnover rose to ~USD 18bn from ~USD 15.5bn after coordinated conversion measures.

## Mechanism
Malaysia is a small open economy whose financial conditions are first registered through the ringgit and portfolio flows. Short-term, benchmark-driven, procyclical foreign funds amplify risk-off moves through FX and yields; long-horizon domestic institutional investors (EPF, KWAP, insurers, GLICs) with long mandates buy cheap during outflows, mechanically damping the price consequence of foreign selling. The exchange rate is the primary shock-absorber (deliberate flexibility), so flow reversals show up more in spot/term-premia than in policy rates. BNM's stance: monetary policy stays domestic-focused; FX intervention only smooths excess volatility ("does not defend a level, does not resist fundamental flows").

## -> Gravity application
- **L1 flow-sensor (MYS calibration):** the −0.34/−0.81/−0.84 NBFI-vs-foreigner correlation is a directly usable structural prior. When Gravity detects non-resident MGS *outflow*, the realised ringgit/yield price consequence is *partly offset* by a known countercyclical domestic bid. This argues for a **flow-absorption haircut** on MYS bond/FX signals: the same gross detected outflow produces a smaller price move than in markets without a deep stabilising NBFI base. Concretely, scale MYS flow-momentum (A1) signal magnitude down relative to peers with no domestic stabiliser.
- **L2 regime-detector:** Table 1 gives a clean mapping from a *global state* (Fed hiking / dollar strength) to MYS outcomes — outflow + ~8-12% MYR depreciation + small positive yield move. Use the dollar cycle / US-MYS rate differential as a regime gate on MYS flow signals (A5 carry+risk-switch: the ringgit is a risk-off underperformer).
- **L4 execution wall:** BNM intervenes only to smooth volatility and runs the QRI/dynamic-hedging plumbing — a soft, non-mechanical wall (unlike a hard band). Treat as a mild fade-the-tail caveat, not a tradable trigger.
- Feeds **Country Dossiers** (MYS): foreign bond share ~1/5, EPFR-trackable, FCI-monitored, low ERPT, flexible MYR.

## Limitations & caveats
- Policy note, not research: no regressions, no t-stats, no identification. The correlations are bivariate and self-reported by BNM.
- Forward-looking sections (AI valuations, stablecoins, fragmentation) are speculative narrative, not evidence.
- "Dec 2025" figures imply the chart extends to a near/post-publication date — treat the latest points as provisional.
- The countercyclical-NBFI story is reassuring for *stability* but is exactly what *dampens* tradable flow-to-price edge in MYS — read it as a constraint, not an opportunity.

## Verdict
**Supporting.** No alpha of its own, but a high-quality MYS country dossier with one genuinely usable structural parameter (the domestic-NBFI countercyclical correlation) that should down-weight Malaysian flow signals, plus a clean global-state→MYS-outcome map for regime gating. Relevance 4.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
