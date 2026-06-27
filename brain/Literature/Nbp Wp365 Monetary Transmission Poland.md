---
title: "Monetary policy transmission mechanism in Poland: What do we know in 2023?"
authors: "Greszta, Humanicki, Kapuściński, Kleszcz, Kocięcki, Kotłowski, Ledóchowski, Łesyk, Łyziak, Pipień, Popowski, Stanisławska, Szafranek, Szafrański, Ścibisz, Wesołowski, Wróbel (NBP)"
year: 2023
venue: "NBP Working Paper No. 365"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [SVAR, BVAR, local-projections, factor-model-PCA, single-equation-ERPT, quantile-regression]
alpha: [L2, A3, A5, L1]
markets: [POL, USA]
relevance: 4
pdf: "research/papers/nbp_wp365_monetary_transmission_poland.pdf"
tags: [gravity/lit]
---

# NBP 2023 (WP365) — Monetary Transmission in Poland
> **One-line:** Variance decomposition of the monthly PLN/USD (Jan-2000–Oct-2022) is **67% global factor, 15% regional, 18% domestic** — and domestic monetary-policy shocks explain only **R²≈2.4%** of daily PLN/USD moves — i.e. the zloty is overwhelmingly an *externally-driven, flow-sensitive* currency, with exchange-rate pass-through to CPI of only **0.09** (rising to **0.15-0.21** in high-inflation regimes).

## Citation
Narodowy Bank Polski (2023). *Monetary policy transmission mechanism in Poland: What do we know in 2023?* NBP Working Paper No. 365. Warsaw. ISSN 2084-624X.

## The question
A comprehensive 2023 stocktake of how NBP monetary policy transmits to Polish macro variables (money-market rates, retail deposit/loan rates, credit volumes, the exchange rate, inflation expectations). For Gravity the load-bearing sub-question is **§3.3: what shapes the zloty exchange rate — global factors vs domestic monetary policy — and what is the exchange-rate pass-through (ERPT) to prices?**

## Method & data
- **FX driver decomposition (§3.3.1):** three hierarchical **factor models** (static PCA à la Adam & Szafrański 2014; two Bayesian hierarchical-factor approaches — Neely-Rapach/Kose et al., and Moench-Ng-Potter) on monthly PLN/USD, decomposing variance into global / regional / domestic factors. Sample **Jan-2000 to Oct-2022.** Bloomberg data.
- **FX response to MP shocks (§3.3.1):** **local projections** (Jordà 2005) of daily & monthly PLN/USD on NBP conventional / forward-guidance / quantitative-tightening shocks (Swanson-2021 method; shocks from Kapuściński 2023b); Fed shocks added separately.
- **ERPT (§3.3.2):** quarterly **SVAR** (McCarthy 1999/2007: Brent, output gap, NEER, import prices, PPI, CPI); monthly **SBVAR** with sign restrictions (Szafranek et al. 2023; 8 structural shocks incl. risk-aversion & cost-push FX shocks); plus **single-equation** ERPT models (Takhtamanova 2010; Anderl-Caporale 2022) and **quantile regressions** for state-dependence.
- **Headline transmission:** structural MMPP & NECMOD models simulate a 1 p.p. WIBOR-3M rise for one quarter.

## Key findings (with numbers)
- **The zloty is globally driven.** Variance decomposition of monthly PLN/USD (2000-2022): **global factor 67%, regional 15%, domestic 18%.** Global dominance peaked during risk-off (Russia's invasion of Ukraine; Fed tightening).
- **Domestic MP barely moves the zloty.** A model with only domestic MP shocks yields **R² = 2.4%** for daily PLN/USD — "consistent with the low share of the domestic factor." A conventional NBP tightening *appreciates* PLN (peak ~10 days / ~1 month out, then fades to insignificance); forward-guidance and quantitative-tightening shocks have *depreciating* effects (the latter on a short, noisy COVID-era sample).
- **The zloty reacts to the Fed.** PLN/USD **depreciates** to a US conventional-tightening shock and to a US forward-guidance shock (economically intuitive); US-QE shock effect insignificant.
- **ERPT to CPI is low and fast:** long-run pass-through **0.09 for CPI, 0.27 for PPI, 0.71 for import prices** (SVAR). CPI reaches half of full adjustment by Q2, 100% by Q4; import prices fully adjust by Q2.
- **ERPT is state-dependent (quantile regression):** ~**0.02 at low inflation → up to 0.15 at high inflation.** Across components, fuel for private transport (0.25) and energy (0.17) pass through most; food (0.03) and core (0.02) least.
- **SBVAR nuance:** a risk-aversion FX shock explains only **17%** of effective-exchange-rate variance (ERPT 0.13 at 12m); a **cost-push FX shock explains 45%** of FX volatility (cumulative HICP pass-through 0.21, PPI 0.68).
- **Headline MP simulation:** +1 p.p. WIBOR-3M → NEER **appreciates 0.8-1.2%** rapidly; GDP growth slows by max 0.3 p.p. (2-4 quarters); CPI falls max 0.3 p.p. (6 quarters); **the exchange-rate channel accounts for ~half of the CPI inflation response** but only ~25% of the core response.
- Inflation expectations: enterprises' short-term expectations load heavily on core inflation (coeff 0.78-1.07) and respond to interest rates (-0.44 to -0.75); analysts anchor on the NBP target/projection.

## Mechanism
The PLN is a high-beta, externally-driven currency: its level is set primarily by the **global "dollar" factor** (Fed policy + international risk sentiment; the paper cites Verdelhan 2013, Lustig et al. 2011) and a CEE-regional factor, with NBP policy a third-order influence. Because so little of the FX move is domestic, the zloty behaves as a *sensor of global capital-flow pressure* rather than of Polish fundamentals. ERPT then governs how those FX moves bleed into Polish prices — modest in calm times, materially larger when inflation is already high (nonlinear/menu-cost behavior).

## -> Gravity application
- **L2 regime-detector — the headline result.** "67% global / 15% regional / 18% domestic" is the empirical license for Gravity's core thesis on the POL node: *do not forecast the zloty from Polish macro — read it as a global-risk/flow gauge.* Gravity's L2 can adopt the same global/regional/domestic factor decomposition as a live regime classifier for PLN (risk-on vs risk-off, dollar-strong vs dollar-weak).
- **A3 lead-lag / spillover.** The documented PLN/USD *depreciation* to US conventional + forward-guidance tightening makes the Fed an explicit lead variable for the zloty — Gravity can trade the price consequence of detected US-MP/dollar-factor shifts on PLN (and, by extension, on the GBI-EM-weighted PLN bond node from [[Bartkiewicz 2021 Polish Govbond Market]]).
- **A5 carry + risk-switch.** Cost-push & risk-aversion FX shocks dominate zloty volatility; the regional factor (15%) supports CEE-basket (PLN/HUF/CZK) cross-sectional carry/risk treatment rather than treating PLN in isolation.
- **ERPT as a translation layer.** The 0.09 (→0.15-0.21 high-inflation) pass-through lets Gravity convert a *detected FX flow shock* into an expected inflation/rates path — useful for the Polish bond leg and for sizing how much a flow-driven PLN move feeds back into local-currency bond returns.

## Limitations & caveats
- Factor decomposition is **statistical/correlational**, not a tradable signal — it tells you *how much* is global, not *when* to trade. Global/regional/domestic factor identities are model-dependent.
- QT-shock FX results rest on a "relatively short sample from the period of severe disturbances" (COVID) — treat with caution; authors explicitly do.
- Local-projection FX responses fade to statistical insignificance after 1-3 months — short-horizon only.
- This is a *transmission* report (policy → macro), not a return-predictability or backtest study; no Sharpe, no out-of-sample.
- Pre-2000 FX dynamics and the float's early years excluded; results "should be treated with caution, focus on processes rather than point estimates" (authors).

## Verdict
**Core (for the POL node's regime layer).** The 67/15/18 global-regional-domestic FX decomposition and the R²≈2.4% domestic-MP result are exactly the empirical backbone Gravity needs to justify treating the zloty as a flow/risk sensor rather than a forecastable fundamental — directly feeding L2 and A3. The ERPT estimates give a clean flow-to-price translation. Descriptive on its own, but the single most decision-relevant Poland paper in this batch alongside Bartkiewicz.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
