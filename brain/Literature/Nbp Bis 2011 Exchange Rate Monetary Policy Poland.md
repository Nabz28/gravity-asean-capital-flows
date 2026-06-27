---
title: "The role of the exchange rate in monetary policy in Poland"
authors: "Piotr Bańbuła, Witold Koziński, Michał Rubaszek"
year: 2011
venue: "BIS Papers No 57, pp. 285-295"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [policy-narrative, SVAR-survey, DSGE-FEVD, macro-model-simulation]
alpha: [L2, A5, A3]
markets: [POL]
relevance: 2
pdf: "research/papers/nbp_bis_2011_exchange_rate_monetary_policy_poland.pdf"
tags: [gravity/lit]
---

# Bańbuła, Koziński & Rubaszek 2011 — Role of the Exchange Rate in Polish Monetary Policy
> **One-line:** Under inflation targeting the NBP does **not** target the zloty (interest rates don't respond to FX — Frömmel-Schobert 2006, Vasicek 2009) and intervened only **twice in 23 years (1998 and once on 9-Apr-2010)** explicitly "to increase the riskiness of momentum trading strategies" — so the float is near-clean, the zloty was the **most volatile currency in CEE (2000-10, 17/28/55% above HUF/RON/CZK)**, and FX risk-premium shocks explain only **~4-11%** of macro forecast-error variance.

## Citation
Bańbuła, P., Koziński, W., & Rubaszek, M. (2011). *The role of the exchange rate in monetary policy in Poland.* In BIS Papers No 57, pp. 285-295. National Bank of Poland.

## The question
Within a strict/flexible inflation-targeting (IT) framework, what role should and does the exchange rate play in NBP monetary policy? Does the NBP target the zloty as a separate goal or only insofar as it affects inflation? Is there a place for FX intervention under IT? Backed by a survey of NBP studies on the zloty's macro impact.

## Method & data
- **Policy narrative + survey of internal NBP research** — not a single new estimation. Synthesizes (a) the history of Poland's exchange-rate regime (1990 fixed → 2000 free float), (b) SVAR pass-through estimates (McCarthy method), (c) two macroeconometric models (ECMOD, NECMOD) simulating FX risk-premium shocks, and (d) a DSGE model (SOE-PL, Grabek-Kłos 2008) forecast-error-variance decomposition (FEVD).
- Trade & IIP data 1995-2009; FX-volatility comparison across 28 currencies 2000:1-2010:8 (BIS NEER data).

## Key findings (with numbers)
- **The NBP does not target the zloty.** Reaction-function studies (Frömmel & Schobert 2006; Vasicek 2009) show **Polish interest rates do not respond to exchange-rate fluctuations** — pure(ish) IT, FX matters only via its inflation forecast effect.
- **A near-clean float with rare intervention.** Last interventions: **1998, then a single intervention on 9 April 2010** — "the first and only intervention since 1998" — aimed "to lower the high fluctuations of the zloty and **increase the riskiness of momentum trading strategies.**" (Direct policy hostility to FX momentum/carry crowds — Gravity-relevant.)
- **Highest FX volatility in CEE.** 2000-10 std-dev of monthly NEER log-changes for the zloty was **17%, 28%, 55% higher than the Hungarian forint, Romanian leu, and Czech koruna** respectively; few IT currencies worldwide were more volatile.
- **Pass-through (NBP SVAR studies):** long-run ERPT to import prices **0.7-0.8**, producer prices **0.5-0.6**, and consumer prices **declined from ~0.4 (2002) to ~0.2 (2008)**; depreciation pass-through > appreciation pass-through (asymmetric), and cycle-dependent.
- **FX risk-premium shocks explain modest macro variance (SOE-PL DSGE FEVD):** at the 4-quarter horizon, **10.8% of GDP** and **5.9% of CPI-deflator** forecast-error variance; long-horizon 4.1-8.4% of key aggregates; but **18.7-27.4% of the real-exchange-rate's own** variance.
- **Model FX-shock simulations:** ECMOD — a >1% NEER depreciation (via risk-premium) → CPI +0.67% over 5yr, GDP peak +0.2% at 2yr. NECMOD — a temporary 1% depreciation → CPI +0.08-0.12% (yrs 1-2), GDP +0.03% (yr 1).
- **External integration context:** exports rose 23.2%→39.5% of GDP (1995-2009), ~56% of exports to euro area; FX housing loans = **64.7% of total housing loans** at end-2009 (balance-sheet channel can offset the competitiveness gain from depreciation).

## Mechanism
Poland runs IT with a managed-by-neglect float: the zloty is allowed to act as a **shock absorber**, with the NBP responding to FX only through its inflation-forecast effect and reserving intervention for bubble-like misalignments (coordination-channel rationale — pricking the bubble, raising synchronization risk for momentum traders). State-related flows (EU funds, MoF FX bond proceeds) are converted at the NBP rather than on-market, partly isolating the zloty from those flows. The net result is a highly volatile, near-freely-floating, externally-driven currency.

## -> Gravity application
- **L2 / institutional-prior for the POL node.** The official confirmation that the NBP does *not* target the zloty and intervenes essentially never means Gravity can treat PLN as a **near-clean float** — its price reflects flow/risk forces with minimal policy-reaction-function contamination. This is the institutional complement to the empirical "67% global" decomposition in [[Nbp Wp365 Monetary Transmission Poland]].
- **A5 / A1 momentum-crowding warning.** The 2010 intervention was *explicitly* designed to punish FX momentum strategies. Gravity's L2 should carry a (rare but real) tail-risk flag: when the zloty is in a large, fast, one-directional momentum/carry move, the NBP can — historically once per decade — step in against the crowd. Size momentum/carry exposure on PLN with this asymmetric intervention risk in mind.
- **"Most volatile in CEE" → cross-sectional sizing.** Within a PLN/HUF/CZK/RON CEE basket, the zloty is the highest-vol leg — relevant for A2 market-neutral weighting and A3 regional spillover (the regional factor in WP365).
- **ERPT for flow→price translation:** the 0.2-0.4 CPI pass-through and asymmetric (depreciation>appreciation) behavior feed the bond-leg inflation translation, consistent with WP365's updated 0.09-0.21 range.

## Limitations & caveats
- **Dated (2011, data to 2010)** — pre-dates the post-2013 taper-tantrum dynamics, 2020 NBP QE, and the structural break to a lower-foreign-share regime. Superseded on the empirics by WP365 (2023).
- **Survey/narrative, not original estimation** — the numbers are pulled from cited NBP studies; no new identification, no return predictability, no backtest, no Sharpe.
- FX-risk-premium-shock magnitudes from ECMOD vs NECMOD are "not comparable" (different shock definitions — authors' caveat).
- Models omit the FX-loan balance-sheet channel (64.7% FX housing loans), which the authors flag may reverse the sign of depreciation's output effect.
- Single country, macro-policy focus; says little about tradable high-frequency flow signals directly.

## Verdict
**Peripheral (institutional context).** Valuable as the institutional prior establishing that the zloty is a near-clean, NBP-non-targeted float — which underpins Gravity's flow-detection thesis on Poland — plus the standout, Gravity-specific datum that the NBP's one modern intervention was aimed at FX *momentum traders*. But it is dated, narrative, and non-tradable; the live empirics are better sourced from WP365 and the flow stocks from Bartkiewicz / BIS148.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
