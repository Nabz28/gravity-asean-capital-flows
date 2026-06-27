---
title: "How foreign participation in the Colombian local public debt market has influenced domestic financial conditions"
authors: "José Vicente Romero, Hernando Vargas, Pamela Cardozo, Andrés Murcia"
year: 2021
venue: "BIS Papers No 113 (pp. 83-104)"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [event-study, difference-in-differences, synthetic-control, local-projections, recursive-least-squares-CUSUM, two-period-portfolio-balance-model]
alpha: [A4, A3, A1, L1, L3]
markets: [COL, USA]
relevance: 5
pdf: "research/papers/perezvillalobos_2021_foreign-participation-tes.pdf"
tags: [gravity/lit]
---

# Romero/Perez-Villalobos 2021 — Foreign Participation in Colombian TES

> **One-line:** The Mar-2014 JP Morgan GBI-GD rebalancing (COL weight 3.9%→8%) drove ~$8.6bn of mechanical foreign inflows into Colombian local-currency bonds (TES) and produced a permanent **−94 bp** drop in the 10-year TES yield (Garcia 2019, DiD + synthetic control), with the USD-denominated Colombian bond yield NOT moving — a clean portfolio-balance / index-flow price impact.

## Citation
Romero, J. V., Vargas, H., Cardozo, P., & Murcia, A. (2021). "How foreign participation in the Colombian local public debt market has influenced domestic financial conditions." *BIS Papers No 113*, pp. 83-104. Bank for International Settlements.

## The question
Three questions: (1) What were the effects of rising foreign participation in the domestic TES market on credit markets and on local bond + lending rates? (2) Did higher foreign participation change the transmission of *external* financial conditions into Colombia? (3) Did it change the transmission of *domestic* monetary-policy shocks?

## Method & data
- **Identifying event:** the JP Morgan announcement (Mar-2014) that Colombia's GBI-EM Global Diversified weight would rise 3.9%→8% by end-Sep-2014 — an exogenous, mechanical inflow shock. ~80% of foreigners with significant COL presence benchmark to this index.
- A two-period small-open-economy portfolio-balance model (Appendix 1): two households (patient creditor / impatient debtor) + a bank whose cost function `C^B = θ_d D + θ_b B_b + θ_l L − 2λ(B_b·L)^½` allows **imperfect substitution** between loans and bonds — the theoretical engine for portfolio-balance effects.
- Empirics: Wald tests on pre/post TES- and lending-rate spreads vs the policy rate (subsamples: B_JP = Jun-2013→Mar-2014, A_JP = Apr-2014→Jun-2015); cites Garcia (2019) DiD + synthetic-control; sensitivity regressions `Δi_t^j = (1−d)[...] + d[...] + ε` of local rates on 22 external variables (Ext1-Ext22: CDS, EMBI, VIX, JPM EM-FX index & vol, DXY, oil, US yields at all tenors, US shadow rate, Jarociński-Karadi US monetary & equity shocks) with HAC s.e. and a d=1-after-Mar-2014 dummy; Jordà (2005) local projections for MP-shock transmission; recursive least squares + CUSUM for parameter stability. Sample 2008-2019, mostly monthly.

## Key findings (with numbers)
- **Magnitude of the flow:** estimated index funds ~$218bn in 2014 → expected COL inflow ~$9bn; actual TES inflows Mar-18→Dec-31 2014 = **$8.6bn** (Mar-18→Oct-1 = $7bn). 2014 was the highest-ever public-bond inflow year. Foreign share of TES outstanding rose ~4%→26% (2010-2019); offshore TES holdings reached ~$25bn.
- **Yield impact:** 10-year government yield fell 7.22%→6.54% (Mar→Dec 2014). Garcia (2019) DiD + synthetic control = permanent **−94 bp** on the 10Y TES yield from the rebalancing. Wald tests: TES-policy spread fell post-event at every tenor (F-stat rises monotonically with maturity: 1Y F=16.4 → 10Y F=149.7, all p≈0.00).
- **Portfolio-balance signature:** TES yields dropped around the announcement while **USD-denominated Colombian government bond yields did NOT** (Graph 8) — divergence consistent with portfolio-balance channels rather than a pure UIP/credit story.
- **Bank/credit channel:** foreigners bought TES *from banks* → banks' liquidity ↑ → credit supply ↑. López et al (2020): firms borrowing from banks that sold more TES got more credit, more debt/revenue/investment in 2014. Williams (2018, RFS): TES market-maker banks raised loan supply → higher sales/output/GDP/employment in exposed industries.
- **External-sensitivity shift:** post-2014 the sensitivity of TES yields to CDS and EMBI may have *increased* (Wald). Brent oil, the US shadow rate and short US Treasury rates became significant TES drivers after 2014; oddly, the correlation of *long* US Treasury yields with TES *weakened* after 2014. There is a statistically significant positive correlation between foreign share and the β-sensitivity of local yields to US yields (controlling for VIX). Lending rates showed NO strong external sensitivity in the full sample.
- **US MP shocks:** Jarociński-Karadi US monetary-policy shocks do NOT directly move TES or loan rates over the full sample.
- **Domestic MP transmission unchanged:** local-projection IRFs — transmission strongest for commercial loan rates (full effect ~8 months); weaker for consumer/mortgage; 10Y TES responds only contemporaneously. RLS + CUSUM: transmission coefficients stable through the foreign-participation jump → no regime break in domestic MP pass-through.

## Mechanism
Index-driven (mechanical, price-inelastic) demand for a fixed local-bond supply raises the value of the marginal TES under imperfect substitution → local yields fall even with foreign rates unchanged (the portfolio-balance channel). Because banks are the sellers, the inflow also eases bank balance sheets and expands credit. The same mechanism makes local yields *more* sensitive to global risk factors afterward, because benchmark-tracking (passive) investors weight global factors over country fundamentals — amplifying spillovers without breaking the domestic policy-rate transmission.

## -> Gravity application
- **A4 mechanical / index-rebalancing flows — this is a flagship case.** The GBI-EM weight-change event is exactly Gravity's A4 alpha: a pre-announced, mechanical bond-flow whose price consequence (−94 bp on 10Y, monotone in tenor) is *detectable and tradeable*. Build the **L1 flow-sensor** rule: when an index provider (JPM GBI-EM, FTSE WGBI, etc.) announces an EM local-bond weight increase, expect a multi-month yield compression concentrated at the long end, front-runnable between announcement and effective date. COL 2014 gives a sizing prior: ~$8.6bn inflow ≈ −94 bp / +22pp foreign-share move.
- **A3 spillover / L2 regime:** the documented rise in TES β-to-US-yields and to CDS/EMBI *after* foreign share crossed a threshold is a regime-conditioner — once COL foreign-bond share is high, treat COL bonds as a high-beta carrier of global-risk shocks (raise the loading of US-yield/VIX/EMBI features in the COL bond signal). The "USD bond didn't move while TES did" test is a clean **L5 validation diagnostic** to confirm a detected flow is genuinely portfolio-balance (local-only) rather than a credit/UIP repricing.
- **A1 flow-momentum:** the inflow + yield-compression persisted for months → supports a momentum window on detected EM-local-bond inflows rather than a one-day event trade.
- Concretely feeds **L1 sensor (index-event detector)**, **L3 signal-engine (COL bond carry/duration tilt around rebalancings)**, and the COL **Country Dossier**.

## Limitations & caveats
- The headline −94 bp is **Garcia (2019)'s** estimate, cited not re-run here; this paper's own causal evidence is Wald tests on short pre/post windows that admittedly also pick up the 2013 taper-tantrum, not just the JP Morgan event.
- Single-country, single-event — external validity to other EMs/index providers is assumed, not tested.
- External-sensitivity "increases" are mostly *suggestive* (some parameters statistically equal across subsamples per the Appendix-2 Wald tests on VIX / JPM-FX).
- The contemporaneous TES response to the domestic MP shock is anomalous (shock may not be fully unanticipated), weakening the clean-identification claim.
- 2008-2019 monthly sample → modest N for the many sub-period splits; HAC-only inference.

## Verdict
**Core.** Among the cleanest real-world demonstrations of an A4 index-rebalancing flow → measurable, tenor-structured price impact, with a built-in placebo (USD bond) and a documented post-event regime shift in global-risk sensitivity. Directly templates Gravity's index-event flow-sensor and the COL bond signal. Relevance 5.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
