---
title: "In Search of the Origins of Financial Fluctuations: The Inelastic Markets Hypothesis"
authors: "Xavier Gabaix, Ralph S. J. Koijen"
year: 2021
venue: "NBER Working Paper No. 28967"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [granular-instrumental-variables, IV-estimation, PCA, general-equilibrium-model, demand-system, FoF/13F-holdings]
alpha: [A1, A4, A5, L1, L4, L5]
markets: [USA, global, CHL, CHN, HKG, JPN]
relevance: 5
pdf: "research/papers/gabaix_koijen_inelastic_markets_hypothesis.pdf"
tags: [gravity/lit]
---

# Gabaix & Koijen 2021 — The Inelastic Markets Hypothesis

> **One-line:** Aggregate markets are **~100x more inelastic than standard models assume** — investing **$1 into equities raises aggregate market value by ~$5** (GIV multiplier **M = 5.3 with 2 PCs, 7.1 with 1 PC, SE ~1.9**; macro elasticity **ζ ≈ 0.13-0.17**), and the price impact of a permanent flow is **permanent**. This is the macro-level proof that flows move whole markets, generalizing the order-flow result to the aggregate and underwriting Gravity's premise that country-level cross-border flows move country-level prices.

## Citation
Gabaix, X. & Koijen, R. S. J. (2021). "In Search of the Origins of Financial Fluctuations: The Inelastic Markets Hypothesis." *NBER Working Paper 28967*, June 2021. JEL E7, G1, G32, G4.

## The question
When an investor sells $1 of bonds and buys $1 of stocks, what happens to the aggregate market's value? Efficient-markets theory says ~$0 (price = PV of dividends, unchanged). The paper asks: what is the true **macro elasticity** of the aggregate stock market (distinct from the much-studied *micro* elasticity of one stock vs another), and how big is the price impact of flows?

## Method & data
- **Theory:** households allocate to institutions with rigid mandates (e.g. fixed 80% equity share, low sensitivity κ to the equity premium). Aggregate demand elasticity `ζ = 1 − θ + κδ` is small; price impact multiplier `M = 1/ζ`. Buying $1 pushes prices up, mandate-constrained funds rebalance into the now-more-expensive equities, prices rise again → amplification to ~$5. **Permanent flow → permanent price impact** (`E[pt] = f0/ζ`), not because flow carries information but because a permanent demand shift needs a permanent price shift. Share buybacks count as flow.
- **Identification — Granular Instrumental Variables (GIV)**, invented for this paper: extract *idiosyncratic* demand shocks of large sectors/institutions via PCA on holdings changes `∆qit = αi − ζ∆pt + λ'iηt + uit`; the size-weighted sum of idiosyncratic shocks `Zt = ∆qSt − ∆qEt` is orthogonal to common factors ηt, so it instruments price. Regress `∆pt = M·Zt + β'ηt + et`.
- **Data:** **Flow of Funds sector holdings (quarterly 1993.Q1-2018.Q4)**; **13F filings (1999-2019)**; Morningstar mutual fund + ETF flows; Boston College pension data; CRSP returns; Gallup return-expectation surveys. US equity market.

## Key findings (with numbers)
- **Macro multiplier M ≈ 5** (the headline): GIV estimate **M = 7.1 (SE 1.9)** with 1 principal component, **M = 5.3** with 2 PCs. "Investing $1 in the stock market increases the market's aggregate value by about $5" (estimates $3-$8). Buying 1% of the market → price up ~5.3-7.1%.
- **Macro elasticity ζ ≈ 0.13-0.17** (inverse of M) — vs ~10-20 in standard models (≈100x too elastic). Price elasticity of 0.2 means a 5% price move only reduces demand by 1%.
- **Corporate supply elasticity ζC ≈ 0.01** (near-inelastic supply) — so buybacks have large aggregate effect (buying back $1 vs paying $1 dividend raises equity value ~$2 in calibration; Modigliani-Miller says $0).
- **Price impact is long-lasting / permanent** — consistent with Deuskar-Johnson (2011) finding ~half of S&P500 futures price variation is flow-driven and permanent.
- **No macro arbitrageurs exist:** hedge funds hold <5% of equities and *sell* in crises (3.06%/quarter of their holdings 2007Q3-2009Q1 ≈ 0.1% of market/quarter); broker-dealers hold <0.5%. Cross-sector flows average **at most 0.5% of market/quarter** — too small to make markets elastic.
- **Literature elasticity ladder** (Table 1): micro multiplier ≈ 1 (index inclusion 0.7-2.5), **factor-level multiplier ≈ 5** (Morningstar-ratings 5.3, fund-flows 4.8-5.7), **macro multiplier > 1** (Chile pension rebalancing **2.2**, China IPO restrictions **2.6-6.5**).
- The constructed equity-flow measure correlates strongly with realized returns and survey return expectations, only weakly with macro growth.

## Mechanism
Markets are inelastic because almost everyone is mandate-constrained: pure-equity funds *cannot* supply equities for bonds; pension funds rebalance mechanically; hedge funds are small and pro-cyclical. With no deep-pocketed macro arbitrageur, a flow into equities is not offset — it must be absorbed by a *permanent price move* that re-equilibrates the size-weighted equity share. The "dark matter" of asset pricing (latent discount-rate shocks) is replaced by *observable flows* in inelastic markets. Flows change the equity premium (unlike Kyle, where rational updating leaves the premium unchanged), creating excess volatility.

## -> Gravity application
This is the **macro-level generalization of the order-flow result and the theoretical backbone for Gravity's whole-market price-impact claim** — primary source for the A4 mechanical-flow alpha and the L1/L4 sizing logic.
1. **A4 mechanical / index-rebalancing flows (direct fit):** GIV + the inelastic-markets frame is *exactly* the engine for A4. The Chile pension-rebalancing multiplier (2.2) and China IPO-restriction multiplier (2.6-6.5) are country-level macro multipliers Gravity can use to size the price consequence of *mechanical* cross-border flows (index inclusions/exclusions, WGBI/GBI-EM additions, rebalancing). Permanent flow → permanent price move is the A4 thesis.
2. **L1/L4 sizing — the multiplier is the conversion factor:** M ≈ 5 (and country macro multipliers 2-6.5) is the literal number that turns "Gravity detected X% of the market bought by foreigners" into "expect ~M·X% price move." Gravity's portfolio/execution layer (L4) can size positions against a detected-flow-times-multiplier expected move.
3. **GIV is a candidate Gravity estimator (L1/L5):** the GIV method — isolate idiosyncratic flow shocks from large foreign investor sectors, instrument prices with the size-weighted idiosyncratic flow — is *directly portable* to estimating the price impact of cross-border flows per country (Koijen-Yogo 2020 already extends this to a global cross-country demand system, cited here). Gravity could build its own country-level GIV from foreign-holdings data.
4. **A5 regime / amplification:** "no macro arbitrageurs + pro-cyclical hedge funds + small cross-sector flows" means inelasticity *worsens in stress* — flows have even larger price impact in crises (hedge funds sell, not buy). Supports an A5 risk-switch that *scales up* expected flow impact in risk-off regimes.
5. **"Detect flow, don't forecast it":** GK explicitly postpone "what drives flows" to future work and replace latent shocks with observable flows — the same epistemics as Gravity's core rule.

## Limitations & caveats
- **US aggregate equity market, 1993-2018, working paper (not peer-reviewed at this vintage).** The $5 multiplier is US-equity-specific; country macro multipliers (Chile 2.2, China 2.6-6.5) show it varies a lot by market depth/segmentation — do **not** assume M=5 for EM FX/bonds.
- **Wide standard errors:** M = 7.1 (SE 1.9) → 95% CI roughly [3.4, 10.8]; the "$5" is a rounded central estimate across specifications, not a precise constant.
- GIV identification rests on idiosyncratic shocks being orthogonal to common macro factors (E[uitηt]=0) and on a few large granular investors — threats from omitted common factors are mitigated only by adding PCs.
- It estimates *equity* macro elasticity; Gravity trades FX, bonds and equities cross-border — the multiplier must be re-estimated per asset class/country (the paper points to Koijen-Yogo global demand system for that).
- Theory and estimation are about *aggregate* domestic flows; cross-border-specific frictions (capital controls, FX hedging, segmentation) are outside the baseline model.

## Verdict
**Core.** The decisive macro-level evidence that flows move *entire markets* (not just relative prices), generalizing EL2002/FR2005 from FX microstructure to aggregate valuation, and supplying (a) the **multiplier (~5, country-varying 2-6.5)** Gravity uses to size price consequences and (b) the **GIV methodology** Gravity can adopt to estimate country-level cross-border flow impact. Indispensable for the A4 mechanical-flow alpha and the L4 sizing layer.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
