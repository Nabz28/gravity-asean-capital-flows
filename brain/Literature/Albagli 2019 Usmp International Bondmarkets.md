---
title: "US Monetary Policy and International Bond Markets"
authors: "Simon Gilchrist, Vivian Yue, Egon Zakrajšek"
year: 2019
venue: "NBER Working Paper No. 26012"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [event-study, high-frequency-identification, OLS, panel-regression, portfolio-sorts]
alpha: [A3, L3, L2]
markets: [USA, global, MEX]
relevance: 4
pdf: "research/papers/albagli_2019_usmp_international_bondmarkets.pdf"
tags: [gravity/lit]
---

# Gilchrist Yue Zakrajšek 2019 — US Monetary Policy & International Bond Markets
> **One-line:** A 100bp FOMC-induced rise in the 2y UST yield passes through ~0.75–1.07 to dollar sovereign yields (IG ~0.75, SG ~1.07 at 2 days; SG up to 1.91 at 6 days), and conventional US easing narrows speculative-grade sovereign credit spreads by ~50bp (2d) to ~150bp (6d) — pure financial channel, FX stripped out.

> **Filename caveat:** Manifest note is "Albagli 2019" but the actual PDF is Gilchrist, Yue & Zakrajšek, NBER WP 26012 (June 2019). The Albagli et al. (2018) local-currency paper is the *companion/comparison* study, repeatedly contrasted inside. Treat the manifest label as a misnomer.

## Citation
Gilchrist, S., Yue, V., & Zakrajšek, E. (2019). *US Monetary Policy and International Bond Markets.* NBER Working Paper 26012. JEL E4, E5, F3.

## The question
How strongly, and through which channel, does unanticipated US monetary policy spill over to foreign sovereign bond yields and sovereign credit spreads — and does the answer differ between the conventional (fed-funds) and unconventional (LSAP/forward-guidance, ZLB) regimes? By using **dollar-denominated** sovereign bonds they deliberately strip out the FX channel, isolating the pure *financial spillover channel* (portfolio-rebalancing / risk-repricing).

## Method & data
- **Identification:** intraday change in the on-the-run **2-year UST yield** in a narrow window bracketing FOMC announcements (30-min window conventional: 10 min before–20 min after; 60-min window unconventional). This `m^US_t` is a single combined "target + path" surprise. Intraday windows rule out reverse causality vs. daily-change instruments (Hanson-Stein, Gertler-Karadi).
- **Sample:** daily secondary-market prices of USD-denominated sovereign bonds from **95 countries** (EM + AE), Thomson Reuters Datastream, **Jan 1992 – Apr 2019**. 169 conventional FOMC announcements + 65 unconventional.
- **Regime dating:** unconventional = 25 Nov 2008 → 16 Dec 2015 (liftoff); conventional = the two surrounding periods.
- **Construction:** bond-level yields aggregated into market-value-weighted **portfolios** sorted by (i) duration (short <5y / long ≥5y) and (ii) credit rating (IG / SG). Credit spreads built bottom-up vs. a **synthetic duration-matched UST** (Gilchrist-Zakrajšek 2012 cash-flow replication) → free of the duration mismatch that plagues EMBI/EMBI+.
- **Specs:** `Δ_h y = α·m^US_t + ε` at h=2 and h=6 days, OLS, HC standard errors; plus bond-level panel (eq. 2) with liquidity interactions (par size, age, coupon, duration), country FE, two-way clustered SEs.

## Key findings (with numbers)
- **Level pass-through (duration sort, Table 2, h=2):** SD 0.93***, LD 0.85*** (conventional); SD 1.27***, LD 1.19*** (unconventional). Roughly one-for-one, no meaningful duration gradient. R² ~0.17–0.27.
- **Credit-risk sort (Table 3/4, h=2 conventional):** IG yield response **0.75***, SG **1.07***. Matched UST responses: IG 0.69, SG 0.53. ⇒ implied **credit-spread response: IG +0.05 (insignificant), SG +0.53*** (sig at 5%)**. So conventional easing of 100bp narrows SG spreads ~50bp, IG ~0.
- **6-day horizon (Table 5, conventional):** SG sovereign yield response jumps to **1.91***, IG 0.77***; implied credit-spread response **SG 1.53***, IG 0.29***** — both significant at 1%. Bigger response at longer horizon attributed to illiquidity / slow price discovery in the SG segment.
- **Unconventional regime:** sovereign and matched-UST yields both move ~one-for-one; **credit-spread responses are statistically zero** for both IG and SG. Forward-guidance contaminates the surprise (it also conveys economic-outlook news), attenuating risk repricing.
- **Bond-level panel (Table 6):** SG credit-spread response shrinks once liquidity controls added — 0.53→~0.35 (h=2), 1.53→~0.9 (h=6), still highly significant.
- **No asymmetry (Tables 7-8):** tightenings move yields more than easings, but matched USTs move symmetrically too, so the *credit-spread* response is the same regardless of policy direction. SG spread response ≈ 0.54** either way. Casts doubt on the "US easing → excessive EM risk-taking" narrative.

## Mechanism
Two layers. (1) A pure rate/level channel: foreign USD sovereign yields move ~one-for-one with policy-induced UST moves (no FX involved). (2) A *risk-premium* channel operative **only** under conventional policy: easing lowers global risk-free rates, improves perceived creditworthiness of risky sovereigns, and pushes yield-hungry investors into SG credit → spread compression. Under the ZLB/forward-guidance regime, announcements bundle policy-stance with outlook information, so the risk channel washes out.

## -> Gravity application
- Feeds **A3 (lead-lag / spillover)** and **L2 (regime-detector)**: the US 2y-UST FOMC surprise is a clean, exogenous *push* trigger. Gravity can use FOMC days as event anchors and read the price consequence in target-country USD sovereign / external-bond spreads — exactly Gravity's "detect flow, trade the consequence" doctrine.
- **Mexico (MEX) relevance:** Mexico is a heavy USD-sovereign issuer; the SG/IG-conditional pass-through gives a *priced* sensitivity coefficient (≈0.75–1.1 level, +0.5 spread) that L3 can apply when an FOMC surprise lands, then trade the spread move.
- **Regime gating is the key takeaway for L2:** the *same* US shock produces a spread-compression trade under conventional policy but a flat-spread/level-only trade under unconventional. Gravity must condition its spillover signal on the prevailing US policy regime — a hard-coded regime switch in the signal engine.
- Methodological transfer: the **duration-matched synthetic-Treasury spread** construction is a clean template for building clean external-bond spread series per Gravity country dossier (avoids EMBI duration contamination).

## Limitations & caveats
- USD-denominated sovereigns only → results say nothing directly about *local-currency* bonds or the FX channel (that's the Albagli 2018 companion). Gravity's FX leg needs the other paper.
- Unconventional-regime estimates are imprecise (65 obs, wide SEs); the "no spread response" finding is partly a power problem.
- Pass-through coefficients are *average* portfolio sensitivities; country-level heterogeneity (esp. for a single name like MEX) is not separately estimated.
- Sample skewed by Israeli securities (robustness-checked away) and survivorship in Datastream coverage.
- 6-day horizon results may absorb non-FOMC news; identification is cleanest at the intraday/2-day window.

## Verdict
**Supporting (high).** Not a flow-detection paper per se, but it gives Gravity a *quantified, regime-conditional* spillover coefficient from the cleanest possible US-policy shock to foreign sovereign yields/spreads — directly usable as an A3/L2 trigger-and-sensitivity input. The regime-dependence is the actionable insight.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
