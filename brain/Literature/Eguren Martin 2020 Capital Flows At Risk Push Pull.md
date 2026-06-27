---
title: "Capital Flows-at-Risk: Push, Pull and the Role of Policy"
authors: "Fernando Eguren-Martin, Cian O'Neill, Andrej Sokol, Lukas von dem Berge"
year: 2020
venue: "Bank of England, Staff Working Paper No. 881, August 2020"
type: literature-note
category: "Flow Nowcasting Index"
methods: [panel-quantile-regression, local-projections, skew-t-fitting, relative-entropy, PCA-FCI, financial-conditions-index]
alpha: [A1, A2, A5, L1, L2, L5]
markets: [ARG, BRA, CHL, COL, HUN, IND, IDN, MEX, PER, PHL, RUS, ZAF, TUR]
relevance: 4
pdf: "research/papers/eguren_martin_2020_capital_flows_at_risk_push_pull.pdf"
tags: [gravity/lit]
---

# Eguren-Martin et al. 2020 — Capital Flows-at-Risk: Push, Pull & Policy

> **One-line:** Push (global) and pull (local) factors hit the **left tail** of the EM portfolio-flow distribution hardest — but with opposite *term structures*: a global-conditions shock's effect on "flows-at-risk" (5th percentile) **fades within ~1 year**, while a local-conditions shock **stays significant for >2 years**; FDI is essentially immune, portfolio & banking flows do all the moving.

## Citation
Eguren-Martin, F., O'Neill, C., Sokol, A. & von dem Berge, L. (2020). "Capital flows-at-risk: push, pull and the role of policy." *Bank of England Staff Working Paper No. 881*, August 2020. JEL F32, F34, G15.

## The question
Instead of defining "sudden stops" / "surges" with arbitrary cut-offs and running probits, can you characterise the **entire conditional distribution** of EM capital flows — especially its tails — from financial-asset-price information, separating push vs pull factors and tracing their effect *across horizons*? And does policy (capital controls, macroprudential) shift that distribution?

## Method & data
- **Push/pull construction (the novel input):** build country-level **Financial Condition Indices (FCIs)** via PCA (1st PC) on term/sovereign/interbank/corporate spreads, long rates, equity returns & vol, and financial-sector relative market cap, for **43 advanced+EM economies, Apr-1995–Dec-2018**. **Global FCI (push)** = GDP-PPP-weighted combination of the 43 country FCIs. **Domestic FCI (pull)** = residual of regressing each country FCI on the global component → mean-orthogonal to push (a cleaner pull proxy than raw local GDP growth).
- **Core model — panel quantile regression** (Koenker-Bassett 1978, Canay 2011 FE): `Q_{KF_{i,t+h}}(τ|X) = α_h(τ) + β1_h(τ)·GFCI_t + β2_h(τ)·DFCI_{i,t} + ε`. KF = sum of gross non-resident inflows over 3 quarters from t+h. Estimated on **13 EMs (ARG, BRA, CHL, COL, HUN, IND, IDN, MEX, PER, PHL, RUS, ZAF, TUR), 1996Q1–2018Q4**. Flows split into **FDI, portfolio, "other" (mostly banking)**; portfolio further split debt/equity.
- **Distribution fitting:** map quantile estimates to a **skew-t distribution** (Azzalini-Capitanio 2003, à la Adrian et al. GDP-at-Risk) to read off probabilities/magnitudes.
- **Term structure:** panel-quantile **local projections** (Jordà 2005) on the **5th percentile** = "capital flows-at-risk," horizons 0–12 quarters.
- **Relative-entropy** measures quantify additional left-tail probability mass (comparable across flow types).
- **Policy:** extend model with Fernández et al. (2016) capital-control indices (split inflow/outflow controls, lagged 4q) and macroprudential indices, plus interactions with global FCI.

## Key findings (with numbers)
- **Effects are heterogeneous across the distribution, strongest in the LEFT TAIL.** Tail coefficients differ materially from OLS → mean-based models miss the action. A 1-SD tightening of global conditions moves portfolio-inflow quantiles by up to roughly **−1.4 to −1.6% of GDP in the far left tail** vs near-zero at the centre/right.
- **FDI is insensitive; portfolio & banking flows react.** No significant FDI response to push or pull (consistent with prior lit). Portfolio flows most push-sensitive; banking flows most pull-sensitive.
- **Push compresses the whole distribution; pull only fattens the left tail.** Tighter global conditions shift *both* tails left (lowers the chance of surges *and* raises the chance of sudden stops). Tighter local conditions shift *only* the left tail (raises sudden-stop risk) and leave the right tail / surges unaffected. So **only global conditions carry information about surges**; local conditions don't.
- **Term structure is the headline result:** the push effect on portfolio flows-at-risk (5th pctile) is **strongest on impact and fades entirely within ~a year**; the pull effect is **much more persistent, only starting to fade after ~2 years**. No clear long-horizon sign reversal (unlike GDP-at-Risk).
- **Debt vs equity:** push tightening raises sharp-outflow risk for *both* portfolio debt and equity; pull tightening hits **only debt** flows' left tail, **not equity**.
- **Relative entropy:** FDI downside entropy insignificant; for portfolio & banking, global tightening adds significant left-tail mass (point estimate higher for portfolio, not significantly different); local tightening adds left-tail mass with banking's reaction significantly stronger than portfolio's.
- **Policy (correlational, not causal):** controls on *outflows* → no distributional change; controls on *inflows* → a **narrower distribution** (lower probability of both large outflows and large inflows). Tighter **macroprudential** policy → narrower distribution *and* a **smaller push-factor impact on flows-at-risk** (resilience/insurance interpretation). This contrasts with Gelos et al. (2019), who find little tail-policy effect.

## Mechanism
Asset prices are forward-looking aggregators of the same structural shocks that drive flows, so FCIs nowcast the flow distribution without needing a causal story. Push (global risk) acts like a system-wide risk-on/off switch that compresses the whole flow distribution; pull (idiosyncratic local conditions) acts as a slower-burning, country-specific fragility that mainly governs *severity of the downside*. FDI's contractual stickiness makes it immune; portfolio (and to a lesser degree banking) flows are the fast, tail-prone leg. The persistence asymmetry (pull > push) reflects that local financial stress resolves slowly while global risk spikes mean-revert.

## -> Gravity application
This is a **tail-risk and horizon framework for Gravity's L2 regime detector and L5 validation** — and a sourced map of *which flows and which tail* the detected risk regime will move.
1. **L2 / L5 — flows-at-risk as the regime risk metric:** Gravity should monitor a **global FCI** (PCA over spreads/rates/equity-vol, GDP-PPP-weighted) as the push state variable. When it tightens, the model should expect a **left-tail-skewed** portfolio-flow distribution → size A1/A2 positions for asymmetric downside (sudden-stop risk), not symmetric moves. The skew-t fitting is a ready method for L5 to attach probabilities/magnitudes to the price consequence.
2. **A1/A5 horizon discipline (the most tradable insight):** the **push effect fades within ~1 year, pull persists >2 years.** For Gravity this sets *holding-period* rules — a global-risk-driven flow signal is a short-window trade (mean-reverts fast), whereas a local-conditions-driven flow signal has a long, persistent price consequence worth holding. This is a concrete A1 momentum-decay parameter split by driver type.
3. **A2 cross-sectional sort by flow type & sensitivity:** FDI-immune / portfolio-push-sensitive / banking-pull-sensitive gives a clean cross-sectional structure — go long/short the *portfolio-flow-sensitive* exposures on the global-risk signal, and tilt on *local* FCI for the persistent leg. Use the orthogonalized domestic FCI to isolate genuine pull (cleaner than raw GDP growth).
4. **Asymmetry of the consequence:** "only global conditions inform surges" → Gravity's upside (surge/bonanza) trades should key off the *global* regime, while downside (sudden-stop) trades can use *either* global or local — a direct rule for conditioning long vs short legs.
5. **L2 resilience adjustment:** the macropru→smaller-push-impact result says high-macropru countries dampen the global-cycle pass-through — Gravity can down-weight expected flow→price impact for countries with tight macroprudential stance.

## Limitations & caveats
- **Explicitly non-causal:** push/pull are asset-price-derived "shocks," not exogenous — relations are informational/nowcasting, not structural. (Small-open-economy assumption gives the push factor *some* exogeneity.)
- **Quantile regression is data-hungry**; the model is kept deliberately parsimonious (just GFCI + DFCI), and the relatively short 1996–2018 sample makes long-horizon term-structure estimates imprecise.
- Flow object is **gross non-resident inflows at quarterly/3-quarter horizon, % of GDP** — informs the *distribution* of flows, not a tradable bps-per-$ flow→price elasticity. Like the rest of the nowcasting cluster, it feeds the sensor/regime layers.
- Pull-factor significance (vs Forbes-Warnock's null) may partly reflect un-modelled **EM-to-EM spillovers** being mislabelled as pull (authors flag this).
- Policy results are conditional correlations with coarse breadth indices (presence, not strength, of controls); not causal.

## Verdict
**Core/strong-supporting (regime + horizon)** — gives Gravity (a) a clean push/pull decomposition from tradable asset prices for the L2 regime gate, (b) the single most actionable horizon rule in the nowcasting batch (**push fades <1yr, pull persists >2yr** → driver-specific holding periods for A1/A5), and (c) a tail-aware (left-skew) view of the price consequence for L5 sizing. Peripheral only as a source of a direct price elasticity. Pairs naturally with Gelos et al. 2019 (the other flows-at-risk paper) and Lo Duca 2012 (time-varying drivers).

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
