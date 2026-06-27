---
title: "International Capital Flows and U.S. Interest Rates"
authors: "Francis E. Warnock, Veronica Cacdac Warnock"
year: 2006
venue: "NBER Working Paper No. 12560 (rev. of IFDP #840); later Journal of International Money and Finance 2009"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [cointegration, error-correction, OLS, IS-LM-augmented, robust-SE, benchmark-consistent-flows]
alpha: [A1, A4, L1, L3]
markets: [USA, JPN, CHN, HKG]
relevance: 5
pdf: "research/papers/warnock_2006_uscapitalflows.pdf"
tags: [gravity/lit]
---

# Warnock & Warnock 2006 — Foreign Official Flows Move the 10-Year Treasury

> **One-line:** Foreign official bond inflows are detectable in the price of the world's safest asset — absent the last 12 months of foreign flows the 10-yr Treasury yield would be ~90 bps higher; a reversal to net sales would double the effect to ~184 bps.

## Citation
Warnock, F. E. & Warnock, V. C. (2006). *International Capital Flows and U.S. Interest Rates.* NBER WP 12560. Monthly US data, Jan 1984 – May 2005; augmented IS/LM cointegrated yield model + exogenous foreign-official-flow measures.

## The question
Do international capital flows have a measurable, economically large effect on long-term US interest rates — i.e. can foreign demand explain Greenspan's "conundrum" (long rates staying low in 2004–05 despite Fed tightening, deficits, and rising growth/inflation)? Most market participants then believed foreigners "don't have much influence."

## Method & data
- **Baseline model:** standard forward-looking IS/LM for the 10-yr Treasury yield — drivers = 10-yr inflation expectations, federal funds rate, structural budget deficit/GDP, long-rate volatility (risk premium), expected growth. **Cointegration restriction:** yields non-stationary, cointegrated with funds rate + expected inflation (coefficients constrained to sum to 1); also estimated on *real* rates and on the **real 5-yr-forward-5-yr-hence ("5-5") rate** to purge business-cycle endogeneity.
- **Extended model:** append exogenous foreign flows = trailing **12-month foreign official flows scaled by lagged GDP**.
- **Identification:** foreign *official* (government) flows are treated as exogenous to US yields — central banks/SWFs (BoJ, PBoC, petrodollar recyclers) don't optimize reserves as a return-seeking portfolio (Dooley-Folkerts-Landau-Garber). Foreigners own **just over half** of the Treasury market → large enough to move prices.
- **Data contribution:** "benchmark-consistent" flows correcting two TIC defects — (i) third-country intermediaries hide official buyers (so TIC official = lower bound), (ii) TIC overstates agency-bond inflows (by **$158bn** in mid-2001→mid-2002). SEs robust to heteroskedasticity + serial correlation.

## Key findings (with numbers)
- **Baseline (Table 1, nominal 10-yr):** +1 pp inflation expectations → **+57 bps**; +1 pp Fed funds → **+43 bps**; +1 pp deficit/GDP → **+24–25 bps**. Decline from 9% (1987) to ~5% (late 1990s) driven mostly by **Fed credibility** (inflation expectations 4.5%→2.5%, lower long-rate vol).
- **Headline foreign-flow result:** with no foreign official flows over the trailing year, the 10-yr yield would be **~90–92 bps higher** (benchmark-consistent flows). Using TIC official flows (a lower bound): **74 bps**; the TIC-impact peaked ~**125 bps** in summer 2004.
- **Asymmetry / reversal:** were foreigners to reverse to similarly sized *sales*, the impact **doubles to ~184 bps**.
- **Geographic decomposition:** ~**two-thirds** from East Asia. Flow coefficients **−0.45 (East Asia)** vs **−0.13 (Other)**, both significant at 1%. East-Asian impact ≈ 55 bps (down from 130 bps peak); "Other"/petrodollar ≈ 31 bps and rising.
- **Per-dollar elasticity:** ~$100bn/yr of foreign inflow ≈ **0.7 bps** on the 10-yr (so the ~90 bps reflects very large cumulative official accumulation).
- **Yield-curve shape:** foreign flows (concentrated at the long end) flattened the 10y–2y spread by **~50–52 bps** of the 147 bps flattening in the last sample year. Effect strong on corporate (Aaa/Baa) and 30-yr fixed mortgage rates, weaker on short rates.
- Robust to real-rate, 5-5 forward, corporate-savings, exchange-rate, and sub-sample (post-1987, post-1994) specifications.

## Mechanism
Price-inelastic, non-return-motivated official demand for long-dated US bonds compresses the term premium. Because reserve managers buy regardless of yield and concentrate at the long end, their flow directly lowers long rates and flattens the curve — a quantity shock to a near-fixed-supply safe asset (a precursor to inelastic-markets / preferred-habitat thinking). The flow is *exogenous* and *observable*, so its price consequence is identifiable rather than confounded by yield-chasing.

## -> Gravity application
- **A4 mechanical flows + L1 flow-sensor (core):** This is the canonical proof that **non-price-sensitive official/mechanical flows leave a detectable, signed footprint in bond prices** — exactly Gravity's thesis. Operationalize: track foreign-official Treasury accumulation (TIC, custody data, central-bank reserve changes) as a flow signal and trade the **price consequence on the term premium / curve slope**, never forecasting the reserve manager.
- **L3 signal-engine / A1:** The +1 SD-of-flow → bps-on-yield mapping is a template for converting any country's foreign-bond-flow series into an expected yield move. Replicate for Gravity's EM targets (foreign holdings of LC govvies → LC yield/curve).
- **A4 reversal/asymmetry:** the "reversal doubles the impact" finding flags that flow *exits* hit harder than entries — Gravity should asymmetrically size short-the-bond trades when detecting official outflows (sudden-stop tail).
- **Data discipline:** the TIC-defect correction is a direct warning for Gravity's flow sensor — raw TIC/portfolio-flow data is biased (third-country routing, agency-bond overstatement); build benchmark-consistent flow measures before signaling.

## Limitations & caveats
- **US-specific, 1984–2005, monthly** — pre-GFC, pre-QE; the term-premium regime has shifted massively since (Fed balance sheet now dominates). Magnitudes are dated.
- Exogeneity of official flows is an *assumption*, not an experiment; if reserve accumulation responds to US growth/yields, coefficients are biased.
- Cointegration restriction (coefficients sum to 1) is imposed, not tested freely; results lean on the IS/LM specification.
- Flows are aggregate official, low frequency (12-month trailing) — good for a slow term-premium signal, useless intraday.
- Foreigners owning "half the market" is the enabling condition; in shallower EM bond markets the same flow can have a *larger* per-dollar impact — extrapolate the elasticity with care.

## Verdict
**Core.** Foundational evidence that detectable, exogenous cross-border bond flows move prices with a large, signed, estimable magnitude — the empirical bedrock of Gravity's "detect flow, trade the price consequence" doctrine on the rates side (A4/A1). Directly informs both the flow-sensor design and the data-cleaning discipline.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
