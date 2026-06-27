---
title: "The impact of Egypt's accession to the BRICS group on the foreign exchange crisis in Egypt"
authors: "Yasmeen Fekery Yaseen El Khodary, Mousa Gowfal Selmey Gowfal Selmey, Elsayed Farrag Elsaid Mohamed Elsayed"
year: 2024
venue: "Working paper (Damietta University / Mansoura University), Egypt"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [ARDL-bounds-test, error-correction-model, auto-ARIMA, ADF-unit-root]
alpha: [A1, A5, L1]
markets: [EGY]
relevance: 2
pdf: "research/papers/egypt_brics_2024_fxcrisis.pdf"
tags: [gravity/lit]
---

# El Khodary 2024 — Egypt's BRICS Accession & the FX Crisis

> **One-line:** A 24-obs annual ARDL on Egypt finds NO long-run cointegration between net foreign assets and BRICS-integration variables (F=2.659 < I(1) bound 4.01), so the headline "BRICS will fix the FX crisis" claim rests on a statistically fragile short-run regression (R²=0.74, n=24) — useful for the EGP push/pull narrative, weak as econometrics.

## Citation
El Khodary, Y. F. Y., Selmey, M. G. S. G., & Elsayed, E. F. E. M. (2024). *The impact of Egypt's accession to the BRICS group on the foreign exchange crisis in Egypt.* Working paper, Departments of Economics, Damietta University and Mansoura University, Egypt.

## The question
Did/will Egypt's January 2024 accession to BRICS+ affect Egypt's chronic foreign-exchange crisis? Concretely, how do four BRICS-integration variables move Egypt's net foreign assets (NFA), and what are their forecast trajectories to 2029?

## Method & data
- **Sample:** annual, **2000–2024**, **N = 24 observations** (single country, Egypt). Source: Central Bank of Egypt annual reports + author-constructed trade/investment ratios.
- **Dependent variable:** NFA = net foreign assets (ratio). **Independent:** EOF (Egypt's export opportunities in BRICS), EPR (economic participation rate), EER (economic exposure rate), PFI (BRICS share of total FDI into Egypt).
- **Method:** ARDL bounds-test cointegration + error-correction model (chosen because variables are a mix of I(0)/I(1) per ADF: EOF stationary at level, the rest I(1)). Lag order by AIC. Then **auto-ARIMA in EViews 12** to forecast each regressor 2024–2029 and back out an NFA forecast.
- Diagnostics: Breusch-Pagan-Godfrey (no heteroskedasticity, p=0.1356), Durbin-Watson 2.007 (no serial corr.), Jarque-Bera on residuals p=0.102.

## Key findings (with numbers)
- **No long-run relationship.** Bounds-test calculated **F = 2.659**, below the 95% I(1) critical bound of **4.01** (K=4, Case II) → null of "no cointegration" accepted. The authors nonetheless interpret the short-run ARDL.
- Short-run ARDL coefficients (Table 5, all "significant at 95%"):
  - **EOF: −14.97** (a 1-unit rise in export opportunities lowers NFA by ~15 units)
  - **EPR: −3.13**
  - **EER: +11.39** (the only positive driver — economic *exposure* ratio)
  - **PFI: −5.12** (BRICS FDI share); NFA(−1) = 0.89.
- **Standardized betas:** EER dominates at **+0.660**; EOF −0.178, EPR −0.178, PFI −0.201. So the single positive channel (exposure) is also the strongest.
- **R² = 0.743** (n=24). Wald test rejects equality of all coefficients (F=10.89, p=0.000).
- **Forecasts (auto-ARIMA, Table 9):** EER falls 44.08→37.30, EPR 199.99→145.41, EOF 0.21→0.15 (2025→2029); PFI (BRICS FDI share) **rises 70.33→81.70**. The mechanical NFA forecast is deeply negative (−973 to −1065), which the authors then verbally contradict by claiming NFA "will increase" — an internal inconsistency.
- Context data: EGP/USD ran **7.14 (2014) → 48.06 (2024)**; remittances fell from $31.9bn (FY21/22) to $22.1bn (FY22/23); reserves troughed at $14.94bn (June 2013).

## Mechanism
Claimed pull-side story: deeper BRICS integration (more intra-bloc trade, BRICS FDI, BRICS-currency settlement via NDB / BRICS Pay) diversifies Egypt away from USD dependence, easing the structural dollar shortage that drives recurrent EGP devaluation. The one empirically positive lever is "economic exposure" (EER) — broadly, the scale of Egypt's two-way economic linkage to the bloc.

## -> Gravity application
- **A5 (carry + risk-switch) / L1 flow-sensor — context only, not a tradable signal.** This paper is a *country dossier* input for EGP, not a flow-detection method. Its value to Gravity is the documented push/pull narrative: BRICS FDI share into Egypt is a slow-moving structural pull variable, while the USD-shortage / parallel-market premium is the regime that flips EGP into crisis. Gravity does not forecast accession effects; it would only act on *detected* BRICS-related inflows (e.g., NDB disbursements, BRICS-FDI prints) once they show up in the flow sensor.
- Treat NFA / reserves / remittances series as **L2 regime-detector inputs** for EGP (reserve adequacy → devaluation-risk switch). The EGP/USD step-devaluation pattern is the price consequence Gravity would trade, not the BRICS variable.
- **Do NOT import the model.** n=24 annual, no cointegration, internally contradictory forecast — fails the validation bar. Use only the descriptive constants.

## Limitations & caveats
- **n = 24 annual obs, 4 regressors** — severely under-powered; ARDL on this sample is fragile.
- **Bounds test fails** (F < I(1) bound) yet the paper proceeds as if a long-run relation exists.
- **Internal contradiction:** ARIMA path implies NFA collapses to ~−1,000 by 2029, but the narrative claims NFA "will increase." Page-17 also contains a copy-paste error referencing "FTSE-100 / sentiment from tweets," signaling template reuse and weak quality control.
- Endogeneity untreated; "economic exposure/participation" ratios are author-defined and not standard.
- Single country, no identification of *flow* — purely macro-accounting correlations.

## Verdict
**Peripheral.** Real numbers exist and were extracted, but the econometrics do not survive scrutiny (no cointegration, n=24, contradictory forecast). Keep as an EGP country-context note feeding the push/pull and regime narrative; it is not a methods source and not a tradable signal for the Gravity engine.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
