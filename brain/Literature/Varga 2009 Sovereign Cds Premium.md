---
title: "Hungarian sovereign credit risk premium in international comparison during the financial crisis"
authors: "Lóránt Varga"
year: 2009
venue: "MNB Bulletin, July 2009, 43-52 (Magyar Nemzeti Bank)"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [VECM, Johansen-cointegration, error-correction-price-discovery, cross-sectional-rating-regression]
alpha: [A3, A5, L1, L2]
markets: [HUN, global]
relevance: 4
pdf: "research/papers/varga_2009_sovereign_cds_premium.pdf"
tags: [gravity/lit]
---

# Varga 2009 — Hungarian Sovereign CDS Premium
> **One-line:** The sovereign **CDS market leads** the FX-bond market in price discovery (VECM error-correction λ₂ = +0.083, sig; λ₁ ≈ 0, insig — CDS adjusts, bond follows), and a daily CDS-vs-rating cross-sectional regression over 15 EMs decomposes Hungary's spread into a *global risk-appetite* component and a *country-specific* residual — giving Gravity both the leading flow-risk instrument and a ready global-vs-idiosyncratic splitter.

## Citation
Varga, L. (2009). "Hungarian sovereign credit risk premium in international comparison during the financial crisis." *MNB Bulletin*, July 2009: 43-52. Magyar Nemzeti Bank. (Builds on Varga 2008, MNB Occasional Papers 78.)

## The question
(1) Which market — the 5y sovereign CDS or the 5y FX-bond yield spread — is the *primary venue of price discovery* for Hungary's sovereign credit risk? (2) How much of the 2008-09 crisis blow-out in the Hungarian spread was a *global* decline in risk appetite (common to all EMs) versus *country-specific* repricing?

## Method & data
Daily Datastream/Bloomberg data, **Jan 2007–May 2009** (the price-discovery VECM uses 2 Jan 2008–15 May 2009, **N=359**). Two engines:
1. **Price discovery:** Johansen cointegration + a bivariate **vector error-correction model** on the 5y CDS spread and 5y FX-bond yield spread; the error-correction loadings λ₁ (CDS), λ₂ (bond) identify which series does the adjusting.
2. **Global vs country split:** for *each day*, regress log(5y CDS) on average sovereign rating (Moody's+S&P) across **Hungary + 14 EMs** (BR, BG, HR, CZ, EE, LV, LT, PL, ZA, RO, RU, SK, TR, UA). The fitted value = "rating-justified / global" spread; Hungary's residual above the line = country-specific premium.

## Key findings (with numbers)
- **CDS leads, bonds follow.** VECM: bond-equation loading **λ₂ = +0.083 (significant)**, CDS-equation loading **λ₁ = −0.005 (insignificant)** → the FX-bond yield spread error-corrects toward the CDS, not vice-versa. Cointegration confirmed (Johansen trace 33.59*, reject no-coint), but the [1,−1] vector is rejected (β̂ = 0.80) — the two prices diverge persistently. Result holds in both 2006-08 and 2008-09 and is common across EMs (Varga 2008).
- **CDS is the more reliable spread.** Pre-Q4-2007 the two spreads tracked at ~20-30 bps; from end-2007 they diverged, the FX-bond spread running **100-200 bps above** the CDS — that gap is a *liquidity premium* on FX bonds, not extra credit risk.
- **Crisis decomposition.** Mar-2008: global surge justified CDS to ~150 bps; Hungary overshot to ~210 bps → **~60 bps country-specific**. 16 Oct 2008: global developments justified ~500 bps; Hungary's actual CDS exceeded the rating-line by **150 bps — a historical high**, i.e. markets priced Hungary several rating notches worse than its official rating.
- **Policy circuit-breakers.** The 22 Oct 2008 emergency rate hike + 26 Oct IMF facility collapsed the country-specific gap back toward zero. Nov-2008 and Mar-2009 Moody's/S&P downgrades realigned actual-vs-estimated spreads.
- **Mar–May 2009 rally:** the >300 bps CDS decline was "almost entirely attributable to improving **global** risk appetite," not a Hungary-specific improvement (residual stayed ~50 bps).
- **Microstructure:** liquidity-driven CDS demand spike — investors unable to dump illiquid forint bonds bought CDS protection instead, mechanically widening the CDS (a flow→price-impact event).

## Mechanism
For an EM whose sovereign debt is held by non-resident funds, the **CDS market is more liquid and informationally efficient** than the underlying FX-bond market, so new information about default/redenomination risk is impounded in CDS first and the bond yield catches up (error-correction). Aggregate EM CDS levels move with global risk appetite (the common factor extracted by the rating regression); idiosyncratic news shows up as a country-specific residual above the cross-sectional line. The liquidity premium on FX bonds is a separate, persistent wedge.

## -> Gravity application
- **A3 lead-lag / price discovery (L1):** Directly actionable — for HUN (and EMs generally) Gravity should treat the **sovereign CDS as the lead instrument** and the FX-bond yield as the *lagging* series that error-corrects to it. A CDS move is a leading indicator of the bond/FX price consequence the flow engine wants to trade. This is a concrete A3 spillover/lead-lag rule with an estimated adjustment speed (λ₂≈0.08/day).
- **A2 cross-sectional market-neutral (L3):** The daily CDS-vs-rating regression is exactly Gravity's needed **global-vs-idiosyncratic splitter** for a cross-section of EMs. The residual (actual CDS − rating-line) is a ready *relative-value/dislocation score*: countries far above the line (Hungary +150 bps Oct-2008) are cheap-credit / over-punished; the common factor (slope/constant of the daily line) is the risk-appetite regime variable for L2.
- **L2 regime-detector:** The slope flattening + constant rising of the daily regression (Chart 3) is a clean **global-risk-appetite regime signal** usable across the whole Gravity EM book.
- **Country dossier (HUN):** anchors — CDS 20-30 bps calm → ~210 (Mar-08) → rating-line +150 bps overshoot (Oct-08); IMF/rate-hike as the confidence circuit-breaker.

## Limitations & caveats
- Crisis-era sample (2007-09), short (N=359); pre-CDS-Big-Bang contract conventions; sovereign CDS market then "low liquidity… lowest quarter" with only 30-40 quotes/day — the lead-lag may be weaker in calm, deep markets.
- The rating regression is *contemporaneous*, not predictive — it explains where the spread *is*, not where it's going; the global/country split is descriptive.
- Linear-in-log(CDS)-on-ordinal-rating specification is a market convention, not a structural model; slope can flatten to 0.12 (Mar-2008) yet stay "significant."
- Only Hungary is studied in depth (the 14 EMs are the comparison cross-section); cross-country residual tradability is asserted via Varga 2008, not re-tested here.
- No trading rule, Sharpe, or OOS test in this bulletin piece.

## Verdict
**Core (for the spillover/relative-value layers).** Two genuinely reusable, estimated building blocks: (i) the CDS-leads-bond error-correction rule (A3) and (ii) the daily cross-sectional CDS-vs-rating decomposition that separates global risk-appetite from country-specific dislocation (A2 + L2). Both transfer beyond Hungary. Relevance 4 — slightly short of 5 only because it is an MNB bulletin with no explicit backtest/Sharpe and a thin-liquidity crisis sample.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
