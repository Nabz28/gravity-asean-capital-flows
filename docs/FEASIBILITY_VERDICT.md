# Gravity-ASEAN — Feasibility Verdict: "Can an algorithm detect capital flow from macro data?"

> **Date:** 2026-06-27. Due-diligence: our own v1 data (ASEAN subset) + academic/practitioner literature (3 research passes).
> **One-line answer:** **YES for DETECTION (nowcast), NO for FORECASTING (timing) — and "macro" means mostly the GLOBAL PUSH state, with local macro for the cross-section.**

---

## 1. The verdict in one paragraph

You can build an algorithm that **detects / nowcasts** capital flow into ASEAN markets from macro + market data — this is real, and we measured it: global "push" factors alone explain **31% of contemporaneous flow-proxy variance pooled across ASEAN (up to 61% for Singapore)**. You **cannot** build one that **forecasts the timing** of next month's flow from macro data — we measured that too: lagged macro gives **in-sample R² 0.013 and walk-forward out-of-sample R² of −0.03** (worse than guessing the mean), and the proxy's month-to-month autocorrelation is **0.06** (essentially none). The entire published literature says the same thing. The honest, buildable product is a **detection + regime + cross-sectional-allocation + spillover engine**, not a flow-timing forecaster.

---

## 2. Our own empirical evidence (ASEAN subset of the v1 panel, 1,409 country-months)

DV = v1 capital-inflow proxy (mean z of FX-appreciation, yield-compression, equity-return). "Push" = US10Y change, DXY return, S&P return.

| Test | Result | Read |
|---|---|---|
| **DETECTION** — contemporaneous push → flow, pooled | **R² = 0.31** | global risk state explains ~⅓ of current flow direction |
| ↳ per country | IDN .35 · MYS .41 · THA .37 · PHL .37 · VNM .21 · **SGP .61** | **Singapore is the most globally-driven → validates it as the hub / risk thermometer** |
| **FORECAST** — lagged push (t−1) → flow, in-sample | R² = 0.013 | macro does not lead the flow proxy |
| **FORECAST** — lagged push, **walk-forward OOS** | **R² = −0.03, IC = 0.03** | **zero genuine forward predictive power** |
| Flow **persistence** corr(flow_t, flow_t+1) | 0.06 | flows don't even predict themselves month-to-month |
| Local **pull** (CA, carry, real rate, reserves, GDP…) contemporaneous | R² ≈ 0.04 | local macro barely moves the common flow; it governs the cross-section, not the level |

**Caveat:** the DV here is the *price-proxy*, not measured flows. Contemporaneous push explaining asset returns is partly mechanical (global risk-on lifts all EM assets together). The decisive, robust signal is the **contrast**: contemporaneous ≈ 0.3–0.6, forward ≈ 0. That contrast is the whole answer.

---

## 3. The literature agrees (3 independent research passes)

- **Detection/nowcasting works; forecasting doesn't.** Koepke & Paetzold (IMF WP/20/171): high-frequency proxies nowcast official BoP flows with **80–90% AR-error reduction** — but this is *coincident, not predictive*. Amundi: EPFR↔BoP correlation **77% (bonds) / 85% (equity)** — a *coincident indicator*.
- **Push dominates the common wave; pull governs the cross-section.** Koepke (2019 survey); Forbes-Warnock (2012) — global risk (VIX) is the only consistent driver of flow surges/stops, domestic factors "generally insignificant" for the *waves*. Ghosh et al. "Surges" — global factors are the **gatekeeper of *when*; domestic factors set *which country* and *how big***.
- **Honest R² ceiling.** Cerutti-Claessens-Rose: global-cycle models "rarely explain more than a quarter" of flow variation; **R² > 0.5 only when country fixed effects absorb variance** (not forecastable). Forbes-Warnock episode pseudo-R² = **0.04–0.15**. Single-country monthly forward R²: **single-digit, regime-unstable**, no reliable edge over a random walk (Meese-Rogoff wall; Forbes-Warnock 2020 "ripples").
- **Extremes are easier than the level.** Surge/stop *classification* (logit/probit/ML, ROC-AUC with managed false-alarm rate) is a well-posed problem; ML (gradient boosting) adds value mainly by surfacing nonlinear/interaction effects, not by beating linear models on the continuous level.
- **Carry = risk, not attractor.** Matches v1's −0.72: high-carry EMs attract flow in calm regimes and suffer the sharpest stops in stress.
- **Connectedness.** Diebold-Yilmaz (GFEVD-from-VAR) is the standard for directional spillovers and has been applied to EM/Asian portfolio flows; Singapore/HK/Korea are the constant net transmitters in Asian markets — again validating SGP as the hub node.

---

## 4. What "CAN" concretely means — realistic accuracy by task

| Task | Feasible? | Realistic accuracy | Notes |
|---|---|---|---|
| **Detect / nowcast** current flow & risk-regime from macro+market push | ✅ **Yes** | R² ~0.2–0.6 (demonstrated); higher with measured-flow DV + EPFR | the core, reliable product |
| **Cross-sectional allocation** (which ASEAN market wins, given the global state) | ✅ Yes | modest but real edge | local pull governs dispersion |
| **Surge / stop classification** (extreme-episode early warning) | ✅ Yes | AUC ~0.65–0.80 (literature) | report false-alarm rate, not a point forecast |
| **Spillover / contagion map** (who transmits to whom) | ✅ Yes | descriptive, time-varying | Diebold-Yilmaz |
| **Forecast next-month continuous flow level from macro** | ❌ **No** | ~0% OOS, regime-unstable | do not build or sell this |

**Red-flag rule:** any single-country monthly model claiming **>50% genuine out-of-sample predictive R²** is overfitting or silently nowcasting (using contemporaneous info). We will treat that as a bug, not a win.

---

## 5. The two moves that lift the ceiling (why ASEAN specifically can work)

1. **Switch the DV from price-proxy → MEASURED foreign flows.** ASEAN publishes them: Indonesia SBN daily foreign ownership, IDX/SET/PSE/HOSE daily foreign net-buy, BNM monthly MGS holdings, BSP monthly registered FPI. Detecting *measured* flow is the literature's strong suit (the 77–90% nowcast results); the v1 proxy was the weakest possible target.
2. **Frame as push-state × local cross-section, not "macro → flow".** Lead with the global push block (Fed/US rates, DXY, VIX, global liquidity, China) to set the regime; use local macro + structural features (VNM room, THA NVDR, MYS basis, IDN SBN crowding) to rank *who* inside ASEAN. Condition on risk-on/off.

---

## 6. Bottom line for the principal

- **Is it possible? Yes** — as a **detection / nowcast + regime + cross-sectional allocation + spillover** engine, primarily driven by the **global push state**, using ASEAN's **measured** foreign-flow data as the target.
- **Is a precise macro-only forecaster of future flow timing possible? No** — our data and every cited paper say it doesn't exist. Building toward that is the one way this project fails.
- **Recommended scope:** build (4)'s green rows; benchmark honestly against (a) random walk and (b) push-only; declare victory only on out-of-sample detection/classification, never on in-sample forward R².
