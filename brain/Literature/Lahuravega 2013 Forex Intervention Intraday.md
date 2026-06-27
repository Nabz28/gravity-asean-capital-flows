---
title: "Asymmetric effects of FOREX intervention using intraday data: evidence from Peru"
authors: "Erick Lahura, Marco Vega"
year: 2013
venue: "BIS Working Papers No 430"
type: literature-note
category: "Country Microstructure Index"
methods: [event-study, structural-VAR, Blanchard-Quah-long-run-restrictions, signalling-model]
alpha: [A3, L1, L2]
markets: [PER]
relevance: 3
pdf: "research/papers/lahuravega_2013_forex_intervention_intraday.pdf"
tags: [gravity/lit]
---

# Lahura & Vega 2013 — Asymmetric FX Intervention in Peru (Intraday)
> **One-line:** Using minute-by-minute undisclosed BCRP intervention data (2009–2011), central-bank FX operations have a *significant, transitory, asymmetric* intraday effect on PEN/USD — sales move the rate within ~15 minutes while purchases barely register — and a long-run-restricted SVAR confirms intervention has no permanent FX-level effect.

## Citation
Lahura, E. and Vega, M. (2013). *Asymmetric effects of FOREX intervention using intraday data: evidence from Peru.* BIS Working Papers No 430, September 2013. (Part of the BIS CCA Research Network on FX Market Operations in Latin America.)

## The question
Do central-bank FX purchases vs sales have *asymmetric* effects on the spot exchange rate, given that policymakers treat depreciations (crisis risk) and appreciations (capital-bonanza/misallocation risk) asymmetrically? Tested with high-frequency Peruvian data.

## Method & data
- **Two empirical approaches.** (1) **Event-study regression** (Payne-Vitale 2003; Dominguez 2003): separate purchase/sale regressions of 5-minute log returns on signed intervention volume (and on volume scaled by interbank turnover), with lead/lag terms, an hour-start dummy, lagged returns, Newey-West SE. (2) **Structural VAR** on [Δlog FX, USD purchases, USD sales], identified by **Blanchard-Quah long-run restrictions** — the key assumption: an exogenous intervention shock (buy or sell) has *no long-run effect on the FX level* (FX is a unit root / fundamentals-driven in the long run), while purchase/sale shocks have no long-run effect on each other.
- A **signalling-channel model** (adjusted UIP + noisy CB vs dealer signals about the unobservable fundamental ft) rationalizes asymmetry via a covariance term: sales convey clearer fundamental information than purchases (purchases are confounded by reserve-accumulation motive).
- **Data:** transaction-level (minute-by-minute) **undisclosed intraday** BCRP intervention for all trading days **Jan 2009–Apr 2011**, mapped to 5-minute intervals (market open 9:00–13:30 on the blind DATATEC platform). 6,045 purchases vs 1,339 sales (7,384 total); avg purchase 1.8m vs sale 1.3m; mean interval 77.5s (buys) vs 50.7s (sells). DF-GLS unit-root tests: FX level non-stationary, P and S stationary.

## Key findings (with numbers)
- **Significant, asymmetric, transitory effect.** Event study: a **USD 25m sale** moves cumulative returns strongly through ~minute 15; an equal **purchase has no significant effect** (same when scaled to 10% of interbank turnover). The SVAR impulse responses (9 lags, bootstrapped 95% CI) confirm intervention significantly affects the rate and "has a greater effect in reducing exchange rates (sales) than raising them (purchases)."
- **No long-run FX effect** — by construction (BQ restriction) and supported: the over-identifying-restriction LR test χ²(1)=2.32, p=0.13 (cannot reject the joint validity of the restrictions); estimated long-run effects matrix has expected signs (positive FX shock → negative cumulative effect on purchases, positive on sales).
- **Regression detail (appendix):** in the sale regression several lead/lag β's and the contemporaneous term are individually small/insignificant; the *cumulative* response is what carries the asymmetry. Lagged returns δ1..δ6 are negative and significant (mean reversion at 5-min frequency).
- **Internal inconsistency to flag honestly:** the abstract, conclusion, and signalling model state **sales are more effective than purchases**; one passage in §5.1 instead says "purchase interventions have stronger effects." The weight of evidence (abstract, SVAR, conclusion, theory, and the Flores 2003 Peru precedent the paper cites) is that **sales > purchases** in moving the rate; the §5.1 sentence appears to be a typo/transcription error in the text.

## Mechanism
Sterilized intervention can only move the spot rate by changing the market's expected long-run rate (signalling), since portfolio-balance and interest-differential channels are muted (BCRP perceived as unconstrained on reserves; interventions sterilized). A **sale** in a stress/depreciation episode credibly signals the CB's private fundamental view (reserve decumulation is a by-product, not the aim), so dealers update expectations strongly; a **purchase** is confounded by the reserve-accumulation motive, weakening the signal's covariance with fundamentals. Hence asymmetry. Effects are transitory because they ride conditional expectations that revert to E(f).

## -> Gravity application
**L1/L2 microstructure caveat + A3 lead-lag** value for the PEN FX node:
- **Detect-the-flow purity warning:** BCRP intervention is a large, discretionary, *price-moving* order flow in PEN — and it is asymmetric. Any Gravity FX flow signal on PEN must treat intervention as a confounding flow, especially **sale interventions during risk-off**, which move the rate intraday. This is exactly the kind of "official flow" L1 must separate from private cross-border portfolio flow.
- **Transitory, mean-reverting intraday signature** (effect dissipates by ~2 hours; 5-min δ's negative) supports an A3/short-horizon design: detected official-flow shocks have a known decay, so the price consequence is fadeable rather than persistent.
- **Order-flow → price methodology is portable:** the event-study-on-signed-flow and the BQ long-run-zero-restriction SVAR are reusable templates for Gravity's L1 when it has any signed flow series (broker flow, intervention prints) and wants to isolate transitory price impact from permanent fundamental moves.
- **Regime conditioning (L2):** asymmetry is *state-dependent* (sales bite in stress regimes) — reinforces gating flow→price elasticity on the volatility/risk regime.

## Limitations & caveats
- Single market (Peru), short window (2009–2011), one instrument (spot intervention) — external validity limited.
- The internal sales-vs-purchases wording inconsistency (above) lowers confidence in the literal magnitude direction; rely on the SVAR + theory.
- BQ long-run-neutrality is an *imposed* identifying assumption, not tested directly (only over-identification is testable).
- Effects are intraday and transitory — no portfolio-level, multi-day tradeable Sharpe; it informs micro flow-impact, not standalone alpha.
- Intervention data are undisclosed/confidential — not replicable or available for live Gravity use; treat as calibration, not a live feed.

## Verdict
**Supporting.** A clean microstructure result that (a) quantifies official FX order-flow's transitory, asymmetric price impact and (b) hands Gravity a reusable signed-flow→price SVAR/event-study method — but it is a confound-management and calibration input for the PEN node, not a source of standalone flow alpha.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
