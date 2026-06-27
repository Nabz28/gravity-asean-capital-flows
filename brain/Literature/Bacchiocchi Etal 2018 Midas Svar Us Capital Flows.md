---
title: "Structural Analysis with Mixed-Frequency Data: A MIDAS-SVAR Model of US Capital Flows"
authors: "Emanuele Bacchiocchi, Andrea Bastianin, Alessandro Missale, Eduardo Rossi"
year: 2018
venue: "arXiv:1802.00793 [econ.EM] (working paper, University of Milan / University of Pavia)"
type: literature-note
category: "Flow Nowcasting Index"
methods: [MIDAS-SVAR, mixed-frequency-VAR, structural-VAR, impulse-response, FEVD, Monte-Carlo, LR-test]
alpha: [A1, A3, A5, L1, L2, L3]
markets: [USA]
relevance: 3
pdf: "research/papers/bacchiocchi_etal_2018_midas_svar_us_capital_flows.pdf"
tags: [gravity/lit]
---

# Bacchiocchi et al. 2018 — MIDAS-SVAR of US Capital Flows

> **One-line:** The flow→rate relationship is **invisible at quarterly frequency but strong intra-quarter**: a Fed Funds shock in **month 1 of a quarter raises gross US inflows on impact**, but the **same shock in month 3 turns the effect negative** — temporal-aggregation bias hides the signal, and the MIDAS-SVAR recovers up to **~10x more on-impact flow variance** explained by rate shocks vs the quarterly SVAR.

## Citation
Bacchiocchi, E., Bastianin, A., Missale, A. & Rossi, E. (2018). "Structural analysis with mixed-frequency data: A MIDAS-SVAR model of US capital flows." *arXiv:1802.00793 [econ.EM]*, 1 Feb 2018. JEL C32, E52.

## The question
When a low-frequency *flow* (quarterly gross capital inflows) is driven by high-frequency *prices* (monthly Fed Funds rate, monthly VIX), does forcing everything to quarterly frequency destroy the structural relationship via "temporal-aggregation bias"? The motivating puzzle: standard quarterly SVARs (e.g. Bruno-Shin 2015) find weak/insignificant links between US rates, VIX and cross-border flows. Is that economics, or an artefact of averaging monthly drivers to match a quarterly flow?

## Method & data
- **Model:** a new **MIDAS-SVAR** (mixed data sampling structural VAR). High-freq block = monthly Fed Funds rate `i(t,j)` and monthly VIX `vix(t,j)`, j=1,2,3 within quarter t; low-freq block = quarterly gross-inflows/GDP ratio `k(t)`. Variables are "stacked skip-sampled" so the quarter carries 3 monthly realisations of each price — letting a single quarterly flow be hit **m=3 times** by intra-quarter price shocks. This nests U-MIDAS and reverse-U-MIDAS as special cases.
- **Identification:** AB-SVAR scheme. Recursive within-quarter ordering — VIX shocks affect the rate after one month; rate shocks hit VIX contemporaneously (per Bekaert-Hoerova-Lo Duca 2013). Monetary-policy shock identified Taylor-rule style with contemporaneous + 2 monthly lags of inflation and IP growth as exogenous controls; lagged EU and Japanese short rates also exogenous. 2 quarterly lags (AIC/BIC).
- **Data:** Gross capital inflows quarterly from **IMF Balance of Payments Statistics** (gross, not net — larger and crisis-relevant); Fed Funds rate and VIX monthly. **Sample 1988:Q1–2013**, ~109 quarterly observations.
- **The contribution test:** a formal **LR/Wald test** of whether the MIDAS-SVAR collapses to the aggregated quarterly SVAR (null: the extra month-2/month-3 coefficients are zero). Monte Carlo (5,000 reps, T=109) shows the test is correctly sized and high-powered.

## Key findings (with numbers)
- **The aggregation test decisively rejects collapsing to quarterly.** Reduced-form LR = **339.99** vs χ²(36), p ≈ 0 — quarterly aggregation throws away information that is essential for identification. Structural-form over-identification tests also strongly reject (LR = 372.45; LR = 209.98; all p ≈ 0).
- **Within-quarter timing flips the sign of the flow response to a rate shock.** A positive (contractionary) Fed Funds shock:
  - **Month 1 of quarter:** positive and significant on impact on inflows.
  - **Month 2:** positive but only significant after ~2 quarters (delayed).
  - **Month 3:** turns **negative** on impact.
  - Test that the three months have equal effect: rejected (LR = 13.915, p = 0.00) — timing genuinely matters for rates.
- **Mechanism is flow accumulation + rate persistence.** Rate shocks are persistent (hump-shaped FFR response peaking ~2 months out). A persistent hike early in the quarter boosts net foreign asset purchases that **cumulate over all 3 months** → big quarterly flow; the same hike in month 3 barely registers in that quarter's flow.
- **VIX shock: immediate, negative, timing-robust.** A VIX shock cuts inflows immediately and significantly **regardless of which month** it hits (strongest in month 2). Equal-effect test across months **not** rejected (LR = 1.178, p = 0.56) — risk shocks transmit fast, rate shocks slowly.
- **Variance explained is dramatically larger in MIDAS.** FFR shocks explain **~2x** the FEVD of flows at the 20-quarter horizon vs the quarterly SVAR, and **up to ~10x on impact**. Test that only month-1 shocks drive flows is rejected (LR = 11.287, p = 0.02) — month-2/3 shocks contribute.
- **Robust** to: reversed VIX/rate ordering; endogenising IP and inflation; using the Wu-Xia (2016) shadow rate for the ZLB period; adding S&P500 return, 10y UST, effective exchange rate, OECD+BRICST global IP, unemployment as exogenous controls.

## Mechanism
Cross-border flows are a *stock-change accumulated over the measurement window*, while their price drivers (rates, risk) move continuously. The economic content lives **inside** the quarter: a price shock's effect on the quarterly flow depends on how many days/weeks of the window remain for the induced trading to accumulate, and on how persistent the price shock is. Risk (VIX) acts like a fast switch — flight from US assets regardless of timing — consistent with the global-financial-cycle view (Miranda-Agrippino & Rey; Forbes & Warnock: VIX is the single most consistent predictor of extreme flow episodes). Rates act slowly through persistent reallocation.

## -> Gravity application
This paper is a **frequency-alignment warning for the L1 flow-sensor and a regime input for L2** — not a tradable signal itself (it's a small-N US-only structural study).
1. **L1 sampling discipline (the core lesson):** Gravity must **not** down-sample fast price/risk drivers to the frequency of slow flow data. If TIC/BoP flow proxies are monthly/quarterly but FX, yields and VIX are daily, a MIDAS-style stacking (carry all intra-period price realisations) is the right way to map detected price moves onto the flow window — otherwise the flow→price link looks spuriously weak (exactly the false-negative that killed naive quarterly SVARs here).
2. **L2 regime detector — VIX is the fast switch:** the asymmetry (VIX transmits in any month, rates only when persistent and early) supports a **risk-on/risk-off regime gate** (A5 carry+risk-switch). When VIX spikes, expect immediate outflow pressure on US-asset inflows independent of the rate cycle — a clean regime trigger.
3. **A1/A3 timing of the price consequence:** the sign-flip-by-timing result says the *price consequence of a detected macro shock is path/horizon dependent*. For Gravity, a rate shock detected early in a flow-measurement window has a larger, longer-lived consequence than one late in the window — informs how long to hold an A1 flow-momentum position and how to weight the lead-lag (A3) horizon.
4. **L5 caution on aggregation bias:** any Gravity validation regression that mixes daily price outcomes with monthly/quarterly flow regressors should report the MIDAS-vs-aggregated test as a robustness check; a null result on flows could be aggregation bias, not absence of signal.

## Limitations & caveats
- **US-only, single flow series, working paper** — no cross-country generalisation, not peer-reviewed in this version.
- It models the response of **flows to rate/VIX shocks** (drivers → flow), the *opposite* direction to Gravity's core "detect flow → trade the price consequence." Useful for the sensor/regime layers and the mechanism, but it does **not** estimate a flow→price elasticity Gravity can size a trade on.
- Sample ends 2013; the ZLB era is patched only via a shadow-rate robustness check.
- Heavy methodological apparatus (identification rank conditions, LR machinery); the tradable content is thin relative to the econometrics.
- Recursive within-quarter ordering is an assumption; results are "substantially confirmed" under reordering but the structural shocks remain order-dependent.

## Verdict
**Supporting (methods/sensor)** — load-bearing for *how Gravity samples and aligns* flow vs price data (the temporal-aggregation-bias lesson is real and directly applicable to L1), and a clean empirical anchor for VIX-as-fast-regime-switch in L2/A5. Peripheral as a source of a tradable flow→price coefficient. Keep it cited wherever Gravity justifies high-frequency flow nowcasting against low-frequency official flow data.

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
