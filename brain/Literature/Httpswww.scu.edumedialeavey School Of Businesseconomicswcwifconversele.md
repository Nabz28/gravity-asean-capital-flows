---
title: "How ETFs Amplify the Global Financial Cycle in Emerging Markets"
authors: "Nathan Converse, Eduardo Levy-Yeyati, Tomas Williams"
year: 2018
venue: "Working paper (SCU/WCWIF copy; later Review of Financial Studies, 2023)"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [panel-fixed-effects, interaction-regression, push-pull, rolling-beta]
alpha: [A5, A4, A1, L1, L2]
markets: [global, BRA, MEX, KOR, ZAF, IDN, THA, TUR]
relevance: 5
pdf: "research/papers/httpswww.scu.edumedialeavey-school-of-businesseconomicswcwifConverseLevy-YeyatiWilliams.pdf"
tags: [gravity/lit]
---

# Converse, Levy-Yeyati & Williams 2018 — How ETFs Amplify the Global Financial Cycle in EM
> **One-line:** Investor flows into dedicated-EM equity ETFs are **2.5x** (bond ETFs 2.25x) more sensitive to global risk than mutual-fund flows and are *uncorrelated with local fundamentals* at monthly frequency — so a country's ETF ownership share is a direct, observable dial on how violently global risk-off will hit its flows and prices (inflow beta to global risk: −0.083 at mean ETF share → −0.211 one SD higher).

## Citation
Converse, N., Levy-Yeyati, E., & Williams, T. (2018). "How ETFs Amplify the Global Financial Cycle in Emerging Markets." Working paper, May 20 2018 (SCU/WCWIF-hosted copy). Published version: *Review of Financial Studies*, 36(9), 2023.

## The question
Has the rise of ETFs (EM fund-asset share 3.5%→14% overall, ~20-25% for EM equity by 2017) made EM cross-border capital flows and asset prices *more sensitive to the global financial cycle*? And is that because ETF investors react to global push factors while ignoring local pull factors?

## Method & data
- **Data:** EPFR Global monthly fund-level investor flows, Jan-1997 to Aug-2017 (equity) / 2002-2017 (bond). Cleaned panel: **12,852 mutual funds + 2,525 ETFs**, US$26.4tn AUM (~66% of world fund assets); no survivorship bias. Flows normalized by lagged AUM (fit = Fit/Ait−1).
- **Push factor:** St. Louis Fed Financial Stress Index (1st PC of 18 US financial series); robustness with VIX, TED, US HY, Fed funds + Wu-Xia shadow rate. **Pull factor:** investment-scope median IP growth (IMF IFS), deliberately *not* local returns (mechanically tied to flows).
- **Identification:** fund FE + **investment-scope×time fixed effects** — compares ETF vs mutual fund flows with the *same destination*, absorbing all time-varying destination shocks. Aggregate stage interacts a country's lagged **ETF-share-of-market-cap** with global risk; exogeneity backstops via multi-country/benchmark-driven ETF holdings (Raddatz et al. 2017) and MSCI classification (frontier=0/EM=1/DM=2).

## Key findings (with numbers)
- **Fund level (dedicated EM):** ETF push-factor sensitivity = **2.5x** mutual funds for equity, **2.25x** for bonds (ratio (β+γ)/β), robust to scope×time FE, fund controls, and dropping the 2007-09 GFC. **No effect for developed-market funds** — the amplification is an EM phenomenon.
- **Pull factors:** EM mutual-fund flows respond to destination IP growth; **ETF flows do not** at monthly frequency (Local-Factor-ETF coefficient ≈ 0). At 6-month horizon, equity ETF flows *do* track growth — consistent with institutions using ETFs for high-frequency liquidity management but low-frequency allocation.
- **Not size, not passivity, not active/passive:** large mutual funds and passive index mutual funds are *not* like ETFs — the distinctive driver is ETF **liquidity** (continuous exchange trading), not low fee or passive nature.
- **Aggregate (country level):** at mean ETF share (0.477%), portfolio-equity-inflow beta to global risk = **−0.083**; one SD higher ETF share (+0.737pp) → **−0.211** (2.55x exposure). Stock-return exposure 1.36-1.4x higher per SD. Non-ETF mutual-fund share interaction is insignificant. MSCI upgrades raise betas (exogenous proxy confirms causality).
- **Time trend:** 36-month rolling ETF-flow sensitivity rising steadily since ~2012; aggregate fund-flow sensitivity ratcheted up after the 2011 Euro crisis and stayed elevated — driven by ETFs, not mutual funds.

## Mechanism
ETF share liquidity attracts institutional "quick-in/quick-out" investors who trade on *global* risk appetite and are inattentive to local fundamentals at high frequency. Authorized-participant create/redeem arbitrage transmits ETF-share flows into the underlying basket → cross-border flow → price impact. The more of a country's market cap is held through ETFs, the larger the share of its flow/price variance that is driven by the common global factor rather than idiosyncratic local news.

## -> Gravity application
Central to **L2 (regime-detector)** and **A5 (carry + risk-switch)**, and a key conditioning variable for **L1/A1**. Concrete uses: (1) **ETF-share-of-market-cap becomes a per-country "global-beta amplifier" feature** in L2 — Gravity can pre-rank which nodes will bleed hardest on a global risk-off (high ETF share = high −beta) and tilt the A5 risk-switch accordingly. (2) The finding that **ETF flows lead the basket mechanically** means EPFR/ETF creation-redemption and on-exchange ETF flow is a *fast, daily, observable* proxy for incoming cross-border flow — a prime L1 flow-sensor input that fires *before* slower BoP/custody data (detect-don't-forecast). (3) The **2.5x sensitivity ratio + −0.083→−0.211 betas** calibrate how much to scale the flow-momentum signal by ETF penetration. (4) The "ETF flows ignore local fundamentals monthly" result is a warning for A1: in high-ETF-share names, flow momentum is global-risk-driven noise, so condition the signal on the global regime (VIX/StLouis-FSI) rather than local macro.

## Limitations & caveats
- EPFR ETF/mutual-fund flows ≈ subset of total cross-border flows (ETFs < half of EM fund assets, funds < all investors) — amplification is real but partial; don't treat ETF flow as the whole flow.
- Identification is panel-FE + plausibility arguments, not a true natural experiment; residual endogeneity (ETFs created for high-beta markets) is argued away, not eliminated (MSCI/benchmark robustness helps but isn't airtight).
- Synthetic ETFs (non-US) affect prices without generating capital flows — measurement gap for European-domiciled EM exposure.
- Monthly frequency; says little about the intraday/weekly horizon Gravity may trade. Effects are EM-specific — does not transfer to DM nodes.

## Verdict
**Core.** Provides the single most actionable cross-country amplifier variable for Gravity's regime layer — ETF-share-of-market-cap — plus hard betas (2.5x, −0.083/−0.211) and the crucial behavioral fact that ETF flow is global-risk-driven and fundamentals-blind. Directly wires into L1 (fast ETF flow sensor), L2 (per-country global-beta), and A5 (risk-switch sizing).

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
