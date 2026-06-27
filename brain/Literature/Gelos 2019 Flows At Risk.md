---
title: "Capital Flows at Risk: Taming the Ebbs and Flows"
authors: "Gaston Gelos, Lucyna Gornicka, Robin Koepke, Ratna Sahay, Silvia Sgherri"
year: 2019
venue: "IMF Working Paper WP/19/279"
type: literature-note
category: "Flow Nowcasting Index"
methods: [quantile-regression, skewed-t-distribution-fit, panel-fixed-effects, policy-shock-residuals, scenario-analysis]
alpha: [A1, A5, L1, L2, L5]
markets: [global, CHL, TUR]
relevance: 5
pdf: "research/papers/gelos_2019_flows_at_risk.pdf"
tags: [gravity/lit]
---

# Gelos et al. 2019 — Capital Flows at Risk (CaR)

> **One-line:** Quantile regression predicts the *entire conditional distribution* of future EM portfolio flows from global push factors — large outflows are disproportionately driven by the US BBB credit spread (risk aversion), and the framework lets you read off "Capital-flows-at-Risk" (e.g., Turkey 2018: 10% chance of ≥4.5% of GDP outflows over 2 quarters).

## Citation
Gelos, G., Gornicka, L., Koepke, R., Sahay, R., & Sgherri, S. (2019). "Capital Flows at Risk: Taming the Ebbs and Flows." IMF Working Paper WP/19/279.

## The question
Can we predict not just the *mean* but the whole probability distribution (especially the downside tail) of future EM portfolio flows, conditional on global financial conditions, country structure, and policy? Which policies/structural traits dampen tail risk (sudden stops) vs. surges, and over what horizon? This builds a "Capital-flows-at-Risk" (CaR) analog to Growth-at-Risk.

## Method & data
- **Method:** Quantile regression of average future gross portfolio inflows (% GDP) on current global push factors + domestic factors + policy, run for quantiles α = 0.05…0.95; then fit a flexible **skewed-t distribution** (Azzalini-Capitanio, 4 moments) to the quantile estimates via minimum-distance → a full forward density. CaR = the 5th/10th percentile of that density.
- **Data:** Quarterly, **1996Q4–2018Q4**, **35 EM/developing countries** (18 in the financial-integration spec). Focus on non-resident gross portfolio inflows (debt + equity), split because they are the most external-factor-sensitive (FDI and banking flows excluded).
- **Global push factors:** US corporate BBB spread/yield (risk aversion), US 10y Treasury yield, DXY dollar index. Horizons: short term = avg over quarters 1–2 ahead; medium term = avg over quarters 5–8 ahead.
- **Policy identification:** to fix endogeneity, estimate country-by-country policy rules (monetary, macroprudential, FXI, CFM) and use the *residuals* as identified policy shocks; interact each with the global factor (BBB).
- **Application:** Chile and Turkey case studies + risk-off scenario analysis (2-SD BBB shock).

## Key findings (with numbers)
- **Tails are push-driven:** higher US rates and stronger dollar → weaker future inflows. Large outflows (and to a lesser degree surges) are *disproportionately* explained by risk aversion (BBB spread) — coefficients are largest at the lowest/highest percentiles (consistent with Ghosh et al. 2014). The framework is non-linear: the same shock moves the tail far more than the median.
- **Horizon sign reversal:** the global-risk-appetite coefficient is negative/significant at the median in the current quarter but flips *positive* 3–5 quarters out (mean-reversion in risk appetite) — hence the deliberate "short term" (1–2q) vs "medium term" (5–8q) split that excludes ambiguous-sign quarters.
- **Financial depth (short term):** deeper markets raise the rebound after a shock — median inflow 0.3%→1.8% of GDP and the 95th-pctile "surge" 4%→8.75% of GDP moving from shallow to deep markets.
- **FX intervention works (short term only):** an unexpected FX reserve sale of 1.4% of GDP (2-SD shock) cuts the probability of outflows from ~35%→29% and improves 5th-pctile CaR from -4.5%→-3.5% of GDP. No effect on median flows; no medium-term effect.
- **CFM tightening backfires:** tightening capital-flow measures after an adverse shock *worsens* the left tail — 5th-pctile outflow -4.5%→-5.0% of GDP, 10th-pctile -2.75%→-3.25% (vanishes at higher percentiles); overall outflow probability unchanged. Likely leakage / signaling / reverse causality.
- **Monetary + macroprudential mostly impotent:** no short-term effect; macroprudential tightening only modestly reduces *surge* (top-percentile) probability in the medium term, and small.
- **Institutions help, slowly:** stronger rule of law + more transparent central banks → higher median medium-term inflows and fewer large in/outflows (CB transparency: 1.2%→1.6% of GDP median, 80th vs 20th pctile), but *no* short-term effect. Flexible FX regimes → higher short-term tail risk both ways, but better medium-term rebound.
- **Country cases:** Chile driven by global conditions + commodity prices; Turkey driven by domestic balance-sheet vulnerability (short-term external debt / reserves). As of 2018Q3, Chile CaR(10%) ≈ -2% of GDP (from +2.8% in 2012); Turkey short-term CaR(10%) ≈ -4.5% of GDP, and 5th-pctile worsened to -8% of GDP. Risk-off (2-SD BBB) scenario shifts whole Chilean density left.

## Mechanism
EMs are traded as an asset class by benchmark-driven investors, so global risk aversion (BBB spread) and the dollar/US-rate complex move the whole cross-section together; the *tail* moves more than the center because risk-off triggers correlated, non-linear withdrawals (sudden stops). Domestic buffers (depth, reserves, institutions) reshape the conditional density rather than just its mean — FX reserves can be spent to thin the left tail short-term, but structural traits dominate the medium-term distribution.

## -> Gravity application
This is the methodological backbone for Gravity's **L2 regime-detector + L5 validation**, and a direct A5 risk-switch input.
- **Distributional flow nowcast (L1/L2):** adopt the quantile-regression + skewed-t machinery to produce, for each of Gravity's 30 countries, a *conditional density* of near-term flows from live push factors (BBB spread, US 10y, DXY). Gravity does not need to forecast the trigger — it reads the current density and trades when the left tail fattens (risk-off detected).
- **A5 carry/risk-switch trigger:** the BBB spread is the single best tail predictor — use it (not just VIX) as the master risk-on/off switch; the horizon sign-reversal (negative short, positive medium) tells Gravity to fade an initial risk-off after ~3–5 quarters (mean reversion), informing holding-period/exit logic.
- **Cross-sectional sizing (A2/L3):** the vulnerability hierarchy — Turkey-type (short-term-debt/reserves driven) vs Chile-type (commodity/global driven) — is a portable country classifier for sizing the short leg: lean hardest on high external-debt/low-reserve names where the left tail is fattest.
- **L5 validation / regime metric:** CaR(5%/10%) is a clean, calibrated risk metric Gravity can compute live as a *position-sizing throttle* and as a backtest target (does detected flow line up with realized left-tail moves?).
- **Guardrail:** FX-intervention can artificially compress the tail short-term — when a central bank is actively selling reserves, Gravity should discount a benign-looking flow density (the calm is policy-supported and fragile).

## Limitations & caveats
- **Quarterly, 35 countries** — far too slow and coarse for tactical trading; Gravity must replace BOP/IIF quarterly flows with a weekly proxy (EPFR/iFlow) but can keep the quantile architecture.
- It predicts *flows*, not prices/returns; Gravity still needs the flow→price elasticity from Froot-O'Connell-Seasholes / Ebeke-Lu to convert a flow density into a tradable price view.
- Policy-shock identification (residuals from policy rules) is imperfect; the CFM-backfire result is explicitly flagged as possibly reverse causality.
- Skewed-t fit can be unstable in thin samples; tail (5th-pctile) estimates are the least precise — exactly the part Gravity most wants.
- Sample ends 2018; pre-COVID, pre-2022 tightening regime shift. The horizon sign-reversal and mean-reversion may not hold in a persistent-tightening regime.

## Verdict
**Core** (methodological). Gravity should lift the quantile-regression → skewed-t → CaR pipeline wholesale as its L2 regime/flow-density engine, with the BBB spread as the master risk-switch and CaR(5/10%) as a live position throttle and backtest target. The country vulnerability typology (Turkey-debt vs Chile-global) is a ready cross-sectional sizing feature. It must be paired with a flow→price elasticity model and re-based onto a higher-frequency flow proxy to become tradable.

**Category:** [[Flow Nowcasting Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
