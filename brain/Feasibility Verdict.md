# Feasibility Verdict

**Can an algorithm detect capital flow from macro data?** Answered with due diligence (our own data + 3 literature passes).

## The verdict
- ✅ **DETECT / nowcast** ("is money flowing now, which regime"): **YES.**
- ❌ **FORECAST** future flow timing from macro: **NO** — doesn't exist for anyone.
- "Macro data" really means **global PUSH state** (Fed, DXY, VIX) for the *when*, and **local PULL** for the *who* (cross-section).

## The proof (our ASEAN data, 1,409 country-months)
- Detection: contemporaneous push → flow **R² = 0.31** pooled (Singapore 0.61 → it's the risk-thermometer).
- Forecast: lagged macro walk-forward OOS **R² = −0.03**, flow autocorrelation **0.06**. Zero forward power.
- Carry vs capital-attraction corr = **−0.72** (carry = risk, not attractor; UIP failure).

## The literature agrees
Koepke survey · Forbes-Warnock waves · Rey global financial cycle · Cerutti-Claessens-Puy · Ghosh "Surges". Push governs *when*, pull governs *who*; honest single-country monthly forward R² is single-digit and regime-unstable. >50% OOS R² = overfitting red flag.

## Consequence for the build
Build a **detection + regime + cross-sectional-allocation + spillover** engine, validated out-of-sample against a random-walk and a push-only null. Never a flow-timing forecaster.

---
Related: [[Gravity Thesis]] · [[Alpha Engine]] · [[Research Foundation]]
