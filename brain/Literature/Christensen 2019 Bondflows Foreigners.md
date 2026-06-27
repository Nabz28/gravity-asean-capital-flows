---
title: "Bond Flows and Liquidity: Do Foreigners Matter?"
authors: "Jens H. E. Christensen, Eric Fischer, Patrick Shultz"
year: 2019
venue: "Federal Reserve Bank of San Francisco Working Paper 2019-08"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [arbitrage-free-Nelson-Siegel, AFNS-L, extended-Kalman-filter, term-structure-model, Newey-West-OLS]
alpha: [A1, A4, L1, L3, L5]
markets: [MEX]
relevance: 4
pdf: "research/papers/christensen_2019_bondflows_foreigners.pdf"
tags: [gravity/lit]
---

# Christensen et al. 2019 — Foreign Holdings & Mexican Bonos Liquidity Premiums

> **One-line:** A 1pp rise in the foreign-held share of Mexican peso bonos raises their bond liquidity premium by **~0.75 bp** (adj. R²≈0.73); the +40pp foreign-share surge of 2010–2017 added **~0.3% (30 bp)** of liquidity premium — but it is a **stock effect, not a flow effect** (first-differenced regressions show nothing), so it is a slow-moving *positioning-risk* gauge, not a high-frequency flow trigger.

## Citation
Christensen, J. H. E., Fischer, E. & Shultz, P. (2019). "Bond Flows and Liquidity: Do Foreigners Matter?" *Federal Reserve Bank of San Francisco Working Paper 2019-08*, December 2019. https://doi.org/10.24148/wp2019-08. JEL E43, E44, F36, G12.

## The question
Does rising foreign participation in a leading EM local-currency sovereign bond market (Mexican fixed-coupon *bonos*) drive up the **liquidity risk premium** investors demand on those bonds — and does that price the latent risk of a future foreign-led sell-off, with implications for financial stability? Distinct from the well-trodden flow→*yield level* link, this paper isolates flow→*market-functioning / liquidity premium*.

## Method & data
- **Data:** Monthly, **Jun-2007–Dec-2017** (127 months). 21 individual Mexican fixed-coupon bonos (5/10/20/30-yr) priced from Bloomberg; a well-balanced panel growing from 6 bonds at the start to 15 at the end. Foreign vs domestic holdings from the **Bank of Mexico** custody database (collected since 1978, daily; here sampled month-end) — the key strength is exhaustive coverage of every holdings change by investor residency.
- **Liquidity premium extraction:** A 4-factor **arbitrage-free Nelson-Siegel model with a liquidity factor (AFNS-L)** following Andreasen-Christensen-Riddell (ACR). State = (level, slope, curvature, latent liquidity Xₗᵢq). Each bond i loads on the liquidity factor via βᵢ(1−e^(−λ_L,i(t−t₀ⁱ))) where t₀ⁱ is issuance date — encoding that an aging security gets locked into buy-and-hold portfolios, raising its illiquidity sensitivity. Estimated by **extended Kalman filter** (prices scaled by duration). The liquidity premium Ψ is the fitted yield minus the frictionless yield with the liquidity factor switched off (Xₗᵢq=0, σ₄₄=0, θ^Q_liq=0).
- **Regression:** liquidity premium (dependent) on foreign share (key regressor) + up to 15 controls (peso/USD, EMBI, WTI oil, CPI, debt/GDP, bid-ask spread, cetes rate, bonos age, yield vol, noise measure, CDS, MSCI Mexico return, VIX, on-the-run premium, TED). **Newey-West HAC SEs (3 lags).**

## Key findings (with numbers)
- **Liquidity premium is large:** average **0.57%** (57 bp), SD **0.19%** — vs. <0.15% for the on-the-run/off-the-run premium on 10-yr U.S. Treasuries. Liquidity risk is a first-order component of bonos pricing. AFNS-L cuts pricing RMSE from **6.86 bp (AFNS) to 4.16 bp**; 20/21 bonos have βᵢ significant at 5%.
- **Foreign share ↔ liquidity premium correlation = 70.4%.** Foreigners overtook domestic holders by late 2012 and now exceed them by a wide margin.
- **Headline coefficient:** in the preferred joint regression (core controls) the foreign-share coefficient is **0.76\*\*** (SE 0.25); full 15-control regression **0.70\*** (SE 0.35); isolated regression **0.79\*\*** (SE 0.12, individual adj. R²=0.49). → a **1pp ↑ foreign share ⇒ ≈0.75 bp ↑ liquidity premium.** Joint adj. R²≈**0.73**; dropping foreign share still leaves R²=0.71 (controls matter) but foreign share is the single most important regressor alongside bonos age.
- **Cumulative magnitude:** foreign share rose >40pp over 2010–2017 → explains up to **~0.3% (30 bp)** of the upward trend in liquidity premiums.
- **STOCK not FLOW (the load-bearing caveat):** re-running in **first differences yields no significant results** → the effect is driven by the *level/stock* of foreign holdings (a standing sell-off-risk premium), **not** by the *flow* of foreign purchases/sales. Other stable regressors: WTI (−), CPI inflation (−), bonos bid-ask spread (−); financial-stress proxies (VIX, EMBI, CDS, TED, OTR) are individually weak.

## Mechanism
The liquidity premium is **forward-looking**: even as *current* trading conditions improved (bid-ask spreads fell), investors demanded *more* compensation because a larger foreign-held stock raises the *probability and expected size of a future foreign-led sell-off* — especially with U.S. monetary normalization in progress. So the premium prices latent sudden-stop/redemption risk, consistent with the "buy-side deleveraging" channel (Shin 2013) replacing the old bank-led channel. Foreigners are more responsive to global shocks than locals (Xiao 2015; Zhou et al. 2014), so a higher foreign share = more sensitivity to global risk sentiment.

## -> Gravity application
A model for the **L1 positioning-risk sensor** and the **L3 bond-leg liquidity-premium transfer function** on the Mexico node — and a sharp warning about what flow data *can and cannot* trade.
1. **L1 — track the foreign *stock share*, not just net flow, as a regime/positioning state.** The paper proves the *level* of foreign ownership carries a priced risk (≈0.75 bp liquidity premium per pp). Gravity's MEX node should carry foreign-share as a slow-moving state variable: a high and rising share = elevated crowding/redemption risk = the setup A1/A5 should respect (size down longs, prime the sudden-stop short).
2. **The stock-vs-flow result disciplines A1.** First differences show nothing — so foreign *purchase flows* do not move the liquidity premium contemporaneously. This says **do not** build an A1 bond-liquidity momentum signal off month-to-month flow on this node; the tradable variable is the regime (stock level), feeding **A5 carry+risk-switch** (collect carry while the stock is stable, flip to defensive when share is extended).
3. **L3 — bonos liquidity premium as an early-warning observable.** A widening AFNS-L liquidity premium that is *not* explained by bid-ask/VIX/EMBI is the market pricing foreign-exit risk ahead of the event — a leading indicator for the L2 regime-detector to flag "crowded EM-local-bond" and pre-position the A4 sudden-stop trade.
4. **L5 — separate liquidity premium from the EH/frictionless yield.** Like Beltran, trade the *premium component*, not the raw yield. The AFNS-L decomposition (frictionless yield with liquidity factor off) is the template for extracting the tradable, frictions-driven part of the MEX bond signal.
5. **Sample-asymmetry guardrail.** The estimated elasticity is from an *inflow-only* window; the sell-off elasticity is unmodeled and almost certainly larger/non-linear. Gravity must size the short side (sudden stop) with a fatter multiplier than the symmetric 0.75 bp/pp.

## Limitations & caveats
- **Sample covers only a foreign-*inflow* regime** — the model cannot speak to the dynamics of an actual sudden stop, exactly the event Gravity wants to trade. The elasticity is one-sided.
- **Stock effect, no flow effect** — useful as a positioning gauge but useless as a high-frequency flow trigger; first-differenced significance is absent.
- Liquidity premium is **model-dependent** (AFNS-L / extended Kalman filter); the latent factor's level is identified only by a normalization (β₉=1 on one 30-yr bond).
- Correlational, not causal — foreign share and liquidity premium could share a common driver (global search-for-yield); no instrument is used. The 70% correlation could partly reflect reverse/common causation.
- Monthly frequency, single country, single instrument class (fixed-coupon bonos only; udibonos/cetes excluded).

## Verdict
**Supporting** — a rigorous, numbers-rich anchor for treating *foreign-ownership stock* as a priced positioning-risk state on the Mexico bond node (≈0.75 bp liquidity premium per pp of foreign share; ~30 bp cumulative). Its decisive contribution to Gravity is *negative as much as positive*: the **stock-not-flow** result tells us this channel is an A5/L2 regime input and an A4 sudden-stop early-warning, **not** an A1 flow-momentum signal. Pairs naturally with Beltran 2012 (short/long-run flow→yield) and the BIS113/Mexico foreign-LC-bond participation notes.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
