---
title: "How ETFs Amplify the Global Financial Cycle in Emerging Markets"
authors: "Nathan Converse, Eduardo Levy-Yeyati, Tomas Williams"
year: 2020
venue: "Federal Reserve Board, International Finance Discussion Papers No. 1268 (later Review of Financial Studies 2023)"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [panel-FE, interaction-regression, scope-time-fixed-effects, instrument-proxy, rolling-beta]
alpha: [A1, A4, A5, L1, L2, L3]
markets: [global, BRA, IDN, ZAF, TUR, MEX, KOR, IND, THA, MYS, PHL]
relevance: 5
pdf: "research/papers/converse_levyyeyati_williams_2020_etfs_amplify_gfc.pdf"
tags: [gravity/lit]
---

# Converse, Levy-Yeyati & Williams 2020 — How ETFs Amplify the Global Financial Cycle

> **One-line:** ETF investor flows are **~2.5x more sensitive (equity) and ~2.25x (bond)** to global financial conditions than mutual-fund flows, and crucially **insensitive to local fundamentals** — so where ETFs hold a bigger slice of a country's equity market, aggregate inflow-betas to global stress jump **2.9x** (from −0.27 to −0.79) and return-betas **1.2x**. ETFs are a mechanical, fundamentals-blind transmission belt for the global financial cycle.

## Citation
Converse, N., Levy-Yeyati, E. & Williams, T. (2020). "How ETFs Amplify the Global Financial Cycle in Emerging Markets." *Board of Governors of the Federal Reserve System, IFDP No. 1268*, January 2020. JEL F32, G11, G15, G23.

## The question
Has the rise of ETFs as a conduit for cross-border portfolio investment made emerging-market capital flows *more sensitive to global push factors* (US risk/monetary conditions) — i.e. has the financial vehicle itself amplified the global financial cycle, independent of fundamentals? And if so, *why* — is it the ETF clientele?

## Method & data
- **Data:** EPFR Global monthly fund-level flows. Equity funds **Jan-1997–Aug-2017**, bond funds **Jan-2002–Aug-2017**. Full universe 33,019 mutual funds + 6,431 ETFs (US$26.4tn AUM, ~66% of world fund assets, June 2017); after cleaning (drop <1yr, <US$10M, top/bottom 1% of flows/returns, drop domestic + domicile-in-scope funds): **12,852 mutual funds + 2,525 ETFs**. Unbalanced panel, no survivorship bias.
- **Flow variable:** `f_it = F_it / A_it−1` (net purchases/redemptions ÷ prior-month AUM). EPFR computes flows by stripping NAV changes from AUM changes, so monthly flows are *not* a mechanical artefact of ETFs being intraday-traded.
- **Push factor (GF):** St. Louis Fed Financial Stress Index (1st PC of 18 mostly-US variables — rates, spreads, implied vol), in log-differences. Robustness with VIX, TED spread, US HY spread, Fed Funds rate, Wu-Xia (2016) shadow rate.
- **Pull factor (LF):** month-on-month country industrial-production growth (IMF IFS, X12 SA), median across the fund's investment scope; robustness with mean/GDP-weighted, and Consensus 1y-ahead short-rate forecasts.
- **Identification (the clever part):** `f_it = θ_i + βGF_t + γ(GF_t·ETF_i) + λLF_it + η(LF_it·ETF_i) + Σδ_k R_it−k + ε`. The headline is **γ** (excess ETF sensitivity to global shocks). The cleanest spec replaces βGF with **investment-scope×time fixed effects θ_st**, so γ is identified by comparing an ETF to a mutual fund *with the same investment destination in the same month* — nonparametrically absorbing all time-varying destination conditions and killing the "ETFs are created for high-beta markets" endogeneity.
- **Aggregate panel:** 43 emerging markets. `y_ct = α_c + βGF + µ(GF·ETFShare_ct−1) + δ·ETFShare + θ_t + ν`, with y = quarterly portfolio-equity-liability inflows/GDP (BoP) or monthly MSCI country return.

## Key findings (with numbers)
- **ETF flows are far more push-sensitive:** sensitivity of EM ETF flows to the global factor is **~2.5x** that of mutual funds for **equity**, **~2.25x** for **bond** (ratio = (β+γ)/β). Survives scope×time FE (slightly smaller, consistent with mild upward endogeneity bias, still significant).
- **ETF investors are fundamentals-blind:** the ETF×local-factor interaction (η) is never significant, and λ+η (total ETF response to pull factors) is **never statistically different from zero** at monthly frequency. Mutual-fund flows *do* respond positively to destination IP growth. (At quarterly/6-month frequency equity ETF investors show *some* delayed pull response; bond ETF investors never do.)
- **Not a speed artefact:** re-estimating at quarterly and 6-month frequency keeps the excess ETF sensitivity (even larger for bonds) — it's not just that ETFs trade intraday.
- **Aggregate amplification (the macro money result):** at the mean ETF share (0.43% of mkt cap), a country's inflow-beta to global stress is **−0.27**; one SD higher ETF share (1.16%) → beta **−0.79**, i.e. **2.9x larger exposure**. For equity returns, +1 SD ETF share → global-factor beta **1.2x** larger.
- **Robust to omitted-variable / reverse-causality concerns:** mutual-fund share interaction is insignificant and tiny (so it's ETFs specifically, not fund ownership generally); controlling for de facto/de jure financial integration (Lane–Milesi-Ferretti) barely moves the ETF coefficient; using only **global/regional ETF holdings driven by benchmark weights** (exogenous, per Raddatz et al. 2017) reproduces the result.
- **Taper-Tantrum decomposition:** June-2013 saw US$38bn (2.8% of assets) pulled from dedicated EM funds (US$11.5bn from ETFs) as the stress index rose 1.5 SD; ~US$26.3bn attributable to stress; ETFs' extra sensitivity added ~US$5.5bn (0.5% of assets) → outflows would have been **~15% smaller** with mutual-fund-like sensitivity.
- ETF flows' push-sensitivity has *itself trended up* since ~2012 (36-month rolling beta), while mutual-fund sensitivity is flat — so the GFC-amplification grows over time. DM funds show no such ETF excess sensitivity (except for non-safe-haven funds), confirming the effect is an EM phenomenon.

## Mechanism
ETFs attract a distinct clientele that **values liquidity and ignores local fundamentals** (low-fee passive mutual funds do *not* show the excess sensitivity, so it's liquidity, not fees/passivity). When global risk rises, these inattentive, fast-money investors redeem en masse regardless of destination conditions; **Authorized Participants** then arbitrage the ETF-vs-underlying gap by selling the EM basket — generating a *gross cross-border outflow classified in the BoP*. Country-level holdings are largely set by **benchmark/index weights** (Raddatz et al.), so the flow is mechanical: a global redemption maps to country sells proportional to index weight, not to country fundamentals.

## -> Gravity application
This is a **core paper for A4 (mechanical/index flows), A1 (flow-momentum) and L2 (regime)** — it tells Gravity *which countries' prices are most mechanically driven by detected global-risk flow*, and gives a sizeable, sourced cross-sectional dispersion to exploit.
1. **A4 / L1 — ETF-share as a flow-amplification weight:** Gravity should carry each country's **ETF-share-of-equity-market-cap** as a structural multiplier on its flow→price sensitivity. The 2.9x inflow-beta and 1.2x return-beta give a concrete cross-sectional tilt: when global risk moves, *high-ETF-share countries* (and high-weight index members) will see the largest, most predictable price consequence. Sort the cross-section (A2 long/short) on ETF penetration interacted with the detected global-risk move.
2. **L2 — risk-on/off regime is the dominant ETF driver:** ETF flows respond to global stress, *not* local fundamentals → the global-risk regime gate (St-Louis FSI / VIX / shadow rate) is the right L2 state variable for the ETF-driven leg. In risk-off, expect synchronized, fundamentals-blind EM equity outflows.
3. **A4 mechanical detection via benchmark weights:** because AP arbitrage maps a redemption to index-weight-proportional country sells, Gravity can *predict the per-country price consequence* of a measured aggregate EM ETF redemption from the benchmark weights — the cleanest "detect flow, trade consequence" template in the batch. This is a forecast-free mechanical flow (the alpha is in knowing the weight map, not predicting the redemption).
4. **L1 data source:** EPFR fund-level flows are a usable real-time L1 flow sensor (monthly, broad, no survivorship bias); the paper validates them as a leading driver of aggregate BoP equity flows and MSCI returns.
5. **A5 carry/risk-switch corroboration:** the asymmetry (push-sensitive, pull-blind) reinforces treating EM exposure as a single risk-on/risk-off factor — useful for the carry+risk-switch leg's regime conditioning.

## Limitations & caveats
- The dependent objects are **fund/BoP flows and returns sensitivity** — the paper does **not** estimate a tradable bps-per-$ flow→price elasticity; the 2.9x/1.2x are *beta ratios*, not impact coefficients Gravity can directly size a position with. Pair with an order-flow/price-impact paper for the elasticity.
- ETF share is small in levels (mean 0.43%, +1 SD = 1.16% of mkt cap) — the amplification is real but operates off a low base; extrapolation to today's larger ETF footprint is implicit.
- Aggregate results are **equity-only** (bond flows/prices too heterogeneous to aggregate cleanly).
- Sample ends Aug-2017; the post-COVID ETF surge and 2022 EM stress are out of sample.
- Push factor is US-centric (St-Louis FSI) — embeds the assumption that the global cycle is a US cycle; fine for Gravity's US-as-source framing but worth noting.

## Verdict
**Core** — one of the most directly load-bearing papers for Gravity's mechanical-flow alpha (A4) and cross-sectional tilt (A2). It (a) identifies a *fundamentals-blind, push-driven, index-weight-mechanical* flow channel — exactly the "detect flow, trade the consequence, never forecast it" setup; (b) hands Gravity a concrete country-level amplification weight (ETF share) with sourced beta multipliers; and (c) cleanly separates global-risk regime (the driver) from local fundamentals (irrelevant for ETF flows), validating the L2 regime gate. Keep it central wherever Gravity justifies ETF/index-driven country selection.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
