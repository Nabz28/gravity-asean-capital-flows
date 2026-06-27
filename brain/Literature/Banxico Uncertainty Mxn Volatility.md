---
title: "Uncertainty and Exchange Rate Volatility: the Case of Mexico"
authors: "Gabriela López Noria, Georgia Bush"
year: 2019
venue: "Banco de México Working Paper No. 2019-12"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [GARCH, OLS, system-GMM, survey-based-uncertainty, interaction-terms]
alpha: [A5, L2]
markets: [MEX, USA, global]
relevance: 3
pdf: "research/papers/banxico_uncertainty_mxn_volatility.pdf"
tags: [gravity/lit]
---

# López Noria & Bush 2019 — Uncertainty & MXN/USD Exchange-Rate Volatility
> **One-line:** Over 1999–2018, MXN/USD GARCH volatility is driven mainly by *international* uncertainty (VIX coef ≈0.012–0.020; Global EPU ≈0.0034–0.0051, both 1–5% sig) plus domestic political uncertainty (DPU ≈0.006–0.009*); macro surprises (GDP/inflation) and Mexico's own EMBI+ are **not** significant; domestic economic uncertainty bites only in recessions.

## Citation
López Noria, G., & Bush, G. (2019). *Uncertainty and Exchange Rate Volatility: the Case of Mexico.* Banco de México Working Paper 2019-12. JEL F31, D80, D84.

## The question
What kinds of uncertainty — international vs. domestic, political vs. economic vs. financial — drive MXN/USD exchange-rate *volatility*, and is the effect amplified during Mexican elections or recessions? Motivated by the failure of macro-fundamental models (Meese-Rogoff) and the financial-market view of FX (Engel et al.).

## Method & data
- **Two-stage.** Stage 1: univariate **GARCH(1,1)** on daily Banco de México FIX MXN/USD returns → monthly conditional variance σ²_t (the dependent variable, in logs). Stage 2: regress log(σ²) on uncertainty measures + controls + its own lag.
- **Novel survey-based uncertainty:** built from Banco de México's Survey of Professional Forecasters (SPF) — analysts' stated factors limiting growth, split into Domestic Political Uncertainty (DPU), Domestic Economic Uncertainty (DEU), International Political Uncertainty (IPU), International Financial Instability (IFI). First paper to use these SPF data this way.
- **Other regressors:** VIX, Baker-Bloom-Davis Global EPU (versions with/without Mexico), a Google-Trends trade-policy-uncertainty index, GDP & inflation surprises (observed − SPF-expected), Mexican crude oil export price (Δlog), EMBI+ (Mexico).
- **Sample:** Jan 1999 – Dec 2018, **monthly, N≈239** (180–228 for subsamples). Four Mexican elections (1994/2000/2006/2012/2018), recessions dated via Bry-Boschan on INEGI IGAE.
- **Estimation:** OLS and **System-GMM** (instruments for endogeneity), HAC SEs; Hansen J-test passes (instruments exogenous). Interaction terms: DPU×election, DPU×recession, DEU×recession.

## Key findings (with numbers)
- **International uncertainty dominates.** VIX coefficient **0.012–0.020* (p<.05)** across specs; Global EPU (with Mexico) **0.0034–0.0043*** (p<.001)**; both robustly positive. EPU's effect "seems to dominate" per standardized coefficients/simulations.
- **DPU is the one domestic measure that matters:** **0.006–0.009 (* to **)** positive, mostly significant. DEU on its own is **insignificant**.
- **Macro surprises insignificant:** neither GDP nor inflation surprise enters (matches Mavée et al. on the rand). Supports the "uncertainty, not fundamentals" view.
- **Mexico's own EMBI+ insignificant** (coef ≈0.0001, SE 0.0003) — country risk doesn't add beyond global uncertainty. Trade-policy-uncertainty (Google) also insignificant (likely absorbed by VIX/EPU).
- **Recession amplification:** DEU×recession **+0.06 to +0.09* (p<.05)** — domestic economic uncertainty raises FX vol *only* in downturns. Election interaction generally insignificant.
- **Oil price negative** (Δlog oil ≈ −0.45 to −0.75, sometimes sig): higher oil → more govt revenue certainty → lower FX vol.
- High AR(1) persistence: lagged log(σ²) ≈ 0.62–0.76***. Adj-R² ≈ 0.70–0.81. Results robust to realized-vol dependent variable, GMM, and EPU-without-Mexico.

## Mechanism
The peso is a high-turnover EM currency (2nd-most-traded EM FX after CNY) and acts as a buffer/adjustment valve for external shocks. Its volatility is therefore governed by *global* risk-aversion and policy-uncertainty regimes (VIX, EPU) transmitted through capital flows, not by Mexican macro data releases. Domestic political uncertainty adds a layer; domestic economic uncertainty only matters when the economy is already weak (recession).

## -> Gravity application
- Feeds **L2 (regime-detector)** and **A5 (carry + risk-switch)** for the MXN node. The clean result that **VIX + Global EPU dominate MXN vol** gives Gravity a ready-made *volatility-regime classifier*: high VIX/EPU ⇒ MXN high-vol regime ⇒ size down carry, widen stops, expect risk-off outflows. This is exactly the "regime gate" Gravity's L2 needs.
- Confirms **MXN is a global-beta currency**: Mexico-specific signals (EMBI+, macro surprises) are weak for *volatility*; Gravity should source MXN flow-risk signals from global factors, not domestic data, when in risk-off mode.
- **DEU×recession interaction** is a usable conditional rule: combine a Gravity domestic-activity nowcast with the SPF economic-uncertainty series to flag the worst FX-vol regime (uncertain + recession).
- The **GARCH(1,1) monthly vol** construction is a clean, cheap template for Gravity's per-country FX volatility state variable in L2.
- Caveat for trading: this is a *volatility* model, not a *direction/return* model — it informs position sizing and regime gating, not the directional flow signal.

## Limitations & caveats
- Explains **volatility, not the level/return** of MXN — directly useful for risk-sizing/regime gating but not for generating a directional Gravity trade.
- Monthly frequency, N≈239 — coarse; can't capture intraday flow dynamics that Gravity ultimately trades.
- Survey-based uncertainty measures are novel but author-constructed and Mexico-specific; not portable off-the-shelf to other Gravity countries.
- Some stationarity flags (EPU, realized-vol, inflation surprise fail Ng-Perron); coefficients to be read with mild caution.
- Correlational; GMM mitigates but does not fully resolve simultaneity between uncertainty proxies and FX vol.
- No out-of-sample/backtest; no Sharpe or tradable-signal evaluation.

## Verdict
**Supporting (risk layer).** A solid, well-identified confirmation that MXN volatility is a *global-uncertainty* phenomenon (VIX/EPU > domestic), which Gravity can hard-wire into its L2 regime detector and A5 sizing for the Mexico node. It is a volatility/risk paper, not an alpha paper, so it shapes the gate, not the signal.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
