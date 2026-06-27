---
title: "Modelling the Time Varying Determinants of Portfolio Flows to Emerging Markets"
authors: "Marco Lo Duca"
year: 2012
venue: "European Central Bank, Working Paper Series No. 1468, September 2012"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [time-varying-parameter-regression, Kalman-filter, random-walk-coefficients, panel-TVP, orthogonalized-factors]
alpha: [A1, A5, L1, L2, L3]
markets: [global, BRA, RUS, IND, CHN]
relevance: 4
pdf: "research/papers/ecb_2012_wp1468_timevarying_determinants_em_portfolio_flows.pdf"
tags: [gravity/lit]
---

# Lo Duca 2012 — Time-Varying Determinants of EM Portfolio Flows

> **One-line:** The drivers of EM equity flows are **not stable** — a Kalman-filter time-varying-coefficient model lifts R² from **0.25 (static) to 0.64**, and the regime story is sharp: in moderate stress investors watch **regional fundamentals**, but in extreme stress (post-Lehman) flows become a **fundamentals-blind panic driven purely by confidence/risk-aversion shocks**.

## Citation
Lo Duca, M. (2012). "Modelling the Time Varying Determinants of Portfolio Flows to Emerging Markets." *European Central Bank Working Paper Series No. 1468*, September 2012. JEL F32, F34, G01, G11.

## The question
The relative importance of push (global) vs pull (local) drivers of EM portfolio flows is known to *change over time*, but prior work captured this only with arbitrary crisis dummies or regime switches. Can you let the regression coefficients themselves **evolve endogenously and continuously**, so the data tell you *when* and *how* the drivers shift — and does doing so materially improve the fit and reveal financial-stability-relevant regime changes (e.g. when investors stop pricing fundamentals)?

## Method & data
- **Data:** Daily portfolio **equity** flows to EMs from **EPFR Global** (~16,000 individual equity funds aggregated), **April 2007 – March 2012**. Flows expressed as % of EM equity AUM, cumulated over 3 days (investors react with delay). >80% of funds are US-domiciled → the lens is a **foreign/US (balance-of-payments) investor** perspective.
- **Model:** `y_t = β_t · X_{t-1} + ε_t` where **each loading β_{i,t} follows a random walk** `β_{i,t} = β_{i,t-1} + µ_{i,t}`. Estimated by **Kalman filter** (Kim & Nelson 1998). All regressors standardized so coefficient size = relative contribution. Regressors lagged one period (flows respond after observing variables).
- **Five orthogonalized drivers (X):**
  - *Liquidity shock* = Δ(OIS − T-bill spread), 3-month, avg US + euro area.
  - *Credit shock* = Δ(interbank − OIS spread), avg US + euro area.
  - *Confidence shock* = Δ(avg VIX + VDAX) — captures uncertainty *and* risk aversion.
  - *Global/US factor* = part of US equity returns orthogonal to the three shocks (global economic outlook).
  - *EME regional factor* = part of EM equity returns orthogonal to the shocks and US returns (EM outlook / herding).
  - The three shocks are nearly uncorrelated over the sample (highest pairwise corr = 0.2, credit×confidence).
- **Panel extension:** country-level version (eq. 1A) with a domestic factor replacing the EME factor, βs constrained equal across countries, estimated for **BRIC** (Brazil, Russia, India, China).

## Key findings (with numbers)
- **Static benchmark (SD model):** adjusted R² = **0.25**; all five drivers significant with expected signs (positive global/regional factors → inflows; the three shocks → outflows). The **regional (pull) factor is the single most important** regressor, then confidence shock, then US/global factor, then credit shock; the liquidity shock is statistically significant but economically small. Aggregating, **push factors (US/global + 3 shocks) collectively have more explanatory power than the single pull (regional) factor.**
- **Time-varying model (TVP) dominates:** R² = **0.64** (vs 0.25), RMSE **0.60** (vs 0.87) — large, robust improvement across all sub-periods. Confirms the betas genuinely move.
- **Regime narrative (the core result):**
  - *Pre-Lehman (Aug-2007 → mid-Sep-2008):* regional-factor β at its **highest** of the whole sample; US/global and confidence βs also peak (in abs value) — investors closely scrutinizing fundamentals as conditions deteriorated. The **liquidity shock dominated Aug–Oct 2007** (money-market spreads at records), then faded as central-bank interventions relieved liquidity.
  - *Post-Lehman:* the **confidence shock becomes the dominant driver**; regional and US/global betas collapse → the EM withdrawal was **panic (loss of confidence / risk aversion), not a fundamentals reassessment**. Credit-risk β rose, peaking H1-2009.
  - *2009–2012:* less beta variation overall; regional attention re-rises when tensions spike (2010 EU sovereign escalation, Aug-2011 US downgrade); confidence + credit betas strengthen in those episodes; **credit-risk shock became the main driver in Oct–Nov 2011** (EU banking-system fears). Notably, 2010–11 shocks raised scrutiny **without** triggering full panic.
- **Panel (BRIC)** confirms the time-series dynamics of the betas.
- **Robust** to: adding EM/G10/US economic-surprise indices (insignificant — local equity prices already embed macro news); replacing US factor with a G10 global factor; not cumulating flows; defining shocks as AR(1) innovations vs first differences; adding lagged flows (improves fit, betas unchanged); different Kalman starting values and sample windows.

## Mechanism
Why do drivers shift? The paper offers four channels: (1) information asymmetries → demand- vs supply-determined quantities (Mody-Taylor disequilibrium); (2) a changing mix of heterogeneous active investors (Forbes-Warnock); (3) binding constraints in turbulence (margin calls, VaR/risk-profile-preserving sales) that make flows track benchmark-asset prices/vol and drive self-reinforcing deleveraging (Adrian-Shin); (4) shifting investor *attention* across risk factors after salient events. In calm/moderate stress, fundamentals-watching dominates; in extreme stress, constraint-driven, confidence/risk-aversion-driven selling takes over and fundamentals stop mattering.

## -> Gravity application
This is a **direct blueprint for Gravity's L2 regime detector and the time-varying weighting of the L3 signal engine** — and a warning that fixed flow→driver coefficients are wrong.
1. **L2 regime detector — the panic switch:** the post-Lehman finding (confidence/risk-aversion β dominates, fundamentals β → 0) is exactly the risk-on/risk-off state Gravity's L2 must detect. Use a confidence-shock measure (ΔVIX/VDAX) as the regime trigger; when it dominates, Gravity should expect **fundamentals-blind, synchronized EM outflows** and lean on A5 (carry+risk-switch) rather than A2 cross-sectional fundamentals.
2. **L3 — make signal weights time-varying, not static:** the 0.25→0.64 R² jump says a *fixed* mapping from drivers to flows badly underfits. Gravity's flow-sensor/signal coefficients should be Kalman-filtered (random-walk betas) so the engine *re-weights push vs pull in real time* — a concrete, sourced methodology to import wholesale.
3. **L1 — orthogonalized driver construction:** the liquidity (OIS−Tbill), credit (interbank−OIS), confidence (VIX/VDAX), global, and regional factors are a clean, low-collinearity driver basis Gravity can reuse to *decompose* a detected flow into its push/pull components, and to know *which* shock is currently in the driver's seat.
4. **A1/A5 timing:** the daily, lagged-regressor, 3-day-cumulated setup is a usable A1 flow-momentum spec — flows respond to *yesterday's* shocks, giving a tradable lead; and the regime-conditional dominance of confidence shocks tells Gravity when momentum (A1) should defer to the risk-switch (A5).
5. **L5 anomaly/risk flag:** the model "detects periods when investors don't pay attention to fundamentals" — Gravity can use the collapse of the fundamentals β as a *mispricing / fragility* signal (crowded, panic-prone positioning) for validation and risk sizing.

## Limitations & caveats
- **EPFR equity-only, US-fund-dominated** → captures the foreign/US (BoP) lens only; says nothing about EM-resident investors or bond flows. EPFR covers only ~5–20% of market cap (argued representative, but a sample).
- The global/regional factors are **generated regressors** (regression residuals) → potential generated-regressor bias when used to explain flows (the author flags this explicitly).
- Random-walk betas can overfit / wander; identification of "regime" is narrative (reading the β paths against events) rather than a formal regime test.
- Sample **2007–2012** is one crisis cycle — the regime taxonomy is GFC/euro-crisis-specific; out-of-sample generalization to non-crisis or non-EM settings is untested here.
- It models **drivers → flows**, not flow → price; like the other nowcasting-cluster papers it informs the sensor/regime layers, not a tradable flow→price elasticity.

## Verdict
**Core (regime + sensor methodology)** — the single cleanest argument in the batch that **flow-driver relationships are time-varying and regime-dependent**, with a ready-to-port Kalman-filter TVP method and a sharp, sourced regime taxonomy (fundamentals-watching vs panic). Directly load-bearing for Gravity's L2 regime detector and for making L1/L3 coefficients adaptive instead of static. Peripheral only as a source of a tradable price elasticity.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
