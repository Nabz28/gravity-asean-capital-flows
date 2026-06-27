---
title: "Determinants of Asia-Pacific government bond yields"
authors: "Mikhail Chernov, Drew Creal, Peter Hördahl"
year: 2019
venue: "BIS Papers No 102"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [panel-VAR, fixed-effects-OLS, PCA, variance-decomposition, Kalman-filter-MLE]
alpha: [A3, A5, L2, L3]
markets: [CHN, IDN, KOR, SGP, USA]
relevance: 4
pdf: "research/papers/bis_2019_asiapacific_govbond_yields.pdf"
tags: [gravity/lit]
---

# Chernov, Creal & Hördahl 2019 — Determinants of Asia-Pacific Govt Bond Yields (BIS Papers 102)
> **One-line:** A panel VAR on China/Indonesia/Korea/Singapore LC bonds (1998/2003–2017) shows the **"Twin Cs" (credit & currency) feed back on each other** — past LC depreciation predicts higher credit spreads — and crucially **US factors drive the *currency* risk premium (82–98% of variance for Singapore) while *local* factors drive the *credit* risk premium (78–96%)**: the same global flow shock hits FX and credit through different channels.

## Citation
Chernov, M., Creal, D. & Hördahl, P. (2019). "Determinants of Asia-Pacific government bond yields." BIS Papers No 102, pp 29–39 (summary of forthcoming BIS Working Paper).

## The question
What drives local-currency (LC) sovereign bond yields and their risk premiums in Asia-Pacific EMEs, and how do these split between (a) credit risk vs currency risk (the "Twin Cs") and (b) local vs US/global factors? Do US factors carry predictive information for local yields beyond what US yields already contain?

## Method & data
- **Countries:** China, Indonesia, Korea, Singapore + United States. Singapore treated as **credit-risk-free (AAA)** so it has no credit factor.
- **Sample:** monthly zero-coupon yields — Singapore from **Jun 1998**, Korea Sep 1999, China Sep 2003, Indonesia Oct 2003, all ending **Dec 2017**; US from Feb 1977 (Gürkaynak et al 2007). Bloomberg spline zero-coupon yields.
- **Variables:** depreciation rate vs USD, inflation (CPI log-diff), IP growth, yield PCs (PC1 level, PC2 slope) measured as *differentials to the US PCs* (ΔPC1, ΔPC2), and a local credit factor = 1Y USD-AP yield minus 1Y US Treasury (synthetic via CDS for CHN/IDN).
- **Method:** reduce 35 yields to 10 PCs (first 10 explain **99.6%** of joint variation); first-order **panel VAR(1) with fixed effects**, US variables autonomous, AIC-pruned; 1134 free parameters tamed by cross-country pooling. Excess-return **fixed-effects OLS** regressions (2/3/5/10Y); decomposition into currency-risk component (LC minus USD bond returns) and credit-risk component (US Treasury minus AP-USD returns); **variance decomposition** via Kalman-filter MLE on the unbalanced panel.

## Key findings (with numbers)
- **UIP violated through the *slope* channel, not the level:** the US−local interest-rate **slope (PC2)** differential predicts the depreciation rate (coef **−3.398**, s.e. 2.125), and an appreciating-LC / hawkish-US-outlook combo flips depreciation — LC depreciates when US outlook turns hawkish or local turns dovish. Δs also loads on ΔPC1 (1.180) and ΔPC2 (6.112).
- **Twin Cs feedback (credit ↔ currency):** past LC depreciation predicts higher local credit spread (the credit equation loads on Δs, coef 0.0024, s.e. 0.0003), and rising credit risk predicts further depreciation — bidirectional. A higher US rate level raises local credit risk (0.029) → indirectly steepens the local curve.
- **Excess-return drivers (Table 3):** US inflation enters strongly *negative* across all maturities (10Y coef **−1.187**), US IP growth strongly *positive* (10Y **+0.815**); the US−local yield-level differential is the dominant local driver (when local yields rise more than US, excess returns rise); local credit risk raises excess returns out to 5Y.
- **Risk-premium decomposition (Table 4):** currency-risk premium loads on depreciation rate at short maturities (2Y coef 0.043 → 10Y 0.112) and on the credit factor at long maturities; a 1-SD depreciation raises the credit-risk-premium component by **≥8bp** (avg coef 0.12).
- **Variance decomposition — the headline split (Table 5):**
  - **Currency risk premium = mostly US-driven:** Singapore **89.85% US (2Y) → 97.59% US (10Y)**; China 72–83% US; Korea 50–66% US; Indonesia ~42% US (more local).
  - **Credit risk premium = overwhelmingly local-driven:** China ~78–80% local, Indonesia ~95% local, Korea ~91–92% local (Singapore N/A, no credit factor).
  - For factor dynamics, the term-spread differential (ΔPC2) is the one variable primarily US-driven (Singapore **79.95% US**); output growth, inflation and rate-level differential are mostly local.

## Mechanism
LC sovereign yields embed two compensations — for default (credit) and for currency depreciation — that are not independent: depreciation raises perceived fiscal/credit stress and vice versa (the Twin Cs). Global (US) monetary/macro shocks transmit predominantly through the *currency* channel (the US term-spread and inflation move the currency risk premium), while idiosyncratic local fiscal/credit conditions move the *credit* premium. For a AAA, credit-free node like Singapore, essentially the *entire* bond risk premium is the currency premium — and that is ~90%+ US/global-driven.

## -> Gravity application
**Core methodology for L3 spillover + L2 regime, directly covering SGP.** Concretely:
- **A3 (lead-lag / spillover):** the panel VAR gives *signed, lagged* transmission from US factors (PC1 level, PC2 slope, inflation, IP) to local AP yields/FX — a ready transfer function. Gravity can detect a US-side flow/rate shock and trade the *predicted* AP bond/FX response one month ahead (US slope ↑ → next-period LC depreciation; US IP ↑ → higher AP risk premia).
- **L2 regime-detector:** the **currency-vs-credit variance split is a regime classifier** — for Singapore, bond risk is ~90% global/currency-driven, so the SGP node should be modelled as a *global-risk-beta* asset (trade it off the US factor), whereas Indonesia's bond risk is mostly *local-credit-driven* (trade it off local fundamentals). This tells Gravity *which lever* (global vs local) to watch per country.
- **A5 (carry + risk-switch):** UIP-violation via the slope differential means carry signals should be built on the **term-structure-slope differential (ΔPC2)**, not the level — empirically the predictive one for depreciation.
- **L3 signal-engine:** the decomposition recipe (LC−USD returns = currency component; USD−Treasury returns = credit component) is a concrete way to *separate the flow signal* into FX-driven vs credit-driven legs, so Gravity can attribute a detected bond move to the right alpha source.
- Feeds the SGP, KOR, IDN, CHN dossiers simultaneously with country-specific betas.

## Limitations & caveats
- **Summary note, not the full paper** — many parameters and robustness checks are in the unpublished full BIS WP; Table 3's credit-factor row appears mis-transcribed (duplicates the inflation row).
- Short, partly overlapping samples (China/Indonesia from 2003) and VAR(1) single-lag, AIC-pruned, Cholesky-ordered — variance decomposition is order-sensitive (authors stack the deck toward US by ordering it first).
- Only 4 AP countries; pooling imposes a common structure across very different regimes (controls, pegs).
- Synthetic USD yields for China/Indonesia (CDS + Treasury) introduce measurement error in the credit factor.
- No defaults in-sample → "credit" is spread variation, not realised default risk; Singapore has *no* credit factor at all.

## Verdict
**Core.** The most rigorous econometrics in the SGP batch and one of the cleanest spillover frameworks across the whole library: a panel VAR + variance decomposition that quantifies, country by country, how much of bond FX-vs-credit risk is *global* vs *local* — directly telling Gravity which lever to trade per node (SGP ≈ 90% global/currency), giving a lagged US→AP transfer function for L3, and a decomposition recipe to split detected flow into FX and credit legs.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
