---
title: "Stock price determinants on Abu Dhabi Securities Exchange: A Python-based OLS approach"
authors: "Olga Starkova; Gayatri Nair"
year: 2025
venue: "International Journal of Sustainable Business (IJSB / Canadian University Dubai), 1(1), 46-62"
type: literature-note
category: "Country Microstructure Index"
methods: [OLS, cross-sectional-regression, moderation-interaction, correlation-analysis]
alpha: [A2-cross-sectional, L3-signal-engine]
markets: [ARE]
relevance: 1
pdf: "research/papers/cud_adx_stock_price_determinants_ols.pdf"
tags: [gravity/lit]
---

# Starkova & Nair 2025 — ADX Stock-Price Determinants (Python OLS)
> **One-line:** A pooled OLS on the 15 FADX15 constituents (2019-2024) where the ONLY robust price driver is the PER×market-cap interaction (β=8.83e-06, t=23.2, p<0.001, R²=0.897) — stand-alone PER is significantly *negative* (β=-0.53, p=0.020), dividends and board size are insignificant.

## Citation
Starkova, O., & Nair, G. (2025). "Stock price determinants on Abu Dhabi Securities Exchange: A Python-based OLS approach." *International Journal of Sustainable Business*, 1(1), 46-62. Canadian University Dubai.

## The question
Which firm-level valuation and corporate-governance variables — price-earnings ratio (PER), dividend per share (DPS), board size (BS), plus PER moderated by firm size and by leverage — explain the cross-section of end-of-year stock prices among the most liquid Abu Dhabi (ADX) names over 2019-2024?

## Method & data
- **Sample:** Census of all 15 constituents of the FADX15 index (the 15 most liquid/economically significant UAE names). Pooled over 2019-2024. Financial data from FactSet; board size hand-collected from annual reports. N is small (15 firms × 6 years, with missing-year backfill).
- **Model:** Single pooled OLS in Python (statsmodels-style):
  `SP = β0 + β1·PER + β2·DPS + β3·BS + β4·(PER×SIZE) + β5·(PER×LEV) + β6·AGE + β7·COVID + ε`
  where SIZE = market capitalization, LEV = debt-to-equity, AGE = years since incorporation, COVID = pandemic dummy. Dependent = end-of-year closing price per share.
- **Diagnostics:** Pearson correlation heatmap, VIF for multicollinearity (mean VIF 2.41), Durbin-Watson 2.07.

## Key findings (with numbers)
- **Model fit:** R² = 0.897, Adjusted R² = 0.888, F = 102.3, Prob(F) = 8.37e-38, Durbin-Watson = 2.066.
- **OLS coefficients (Table 3):**
  - PER: **β = -0.5317**, t = -2.381, **p = 0.020** — significant but NEGATIVE (rejects the hypothesized positive PER→price link).
  - DPS: β = -5.7107, t = -0.408, p = 0.685 — insignificant.
  - BS (board size): β = 0.1898, t = 0.206, p = 0.837 — insignificant.
  - **PER×SIZE: β = 8.827e-06, t = 23.196, p = 0.000** — the dominant, highly significant driver (VIF 1.50).
  - PER×LEV: β = -0.1850, t = -0.718, p = 0.475 — insignificant.
  - AGE: β = 0.2254, p = 0.139; COVID: β = -9.5576, p = 0.106 — both insignificant.
- **Descriptives:** SP mean 22.36 (sd 73.52, max 410); PER mean 14.54 (sd 16.70, max 105.3); DPS mean 0.22; BS mean 5.83; PER×SIZE mean 2.75M (sd 8.38M).
- Net: 4 of 5 hypotheses rejected; only H4 (firm size positively moderates PER→price) supported.

## Mechanism
Because PER×SIZE is essentially price interacting with market cap (price is embedded in both PER numerator and the cap), the dominant coefficient is partly mechanical/tautological — large, high-priced firms drive the fit. The economically interesting reading the authors give: in the UAE, a *high stand-alone PER signals downward price pressure / overvaluation* (negative β), but large-cap status attenuates that penalty — big firms are treated as more stable and less vulnerable to high-multiple risk. Dividends and board size carry no pricing signal in this thin market, contrary to DDM and agency-theory priors.

## -> Gravity application
**Peripheral — a firm-level valuation regression, not a flow study.** No cross-border flows, no returns, no price-impact-of-flow estimate. Honest uses for Gravity:
- **A2 cross-sectional / L3 signal-engine — a cautionary calibration note for ADX:** If Gravity ever runs a *within-UAE* market-neutral long/short on detected foreign flow, this paper warns that naive valuation factors (PER, DPS, board size) are NOT clean return predictors on ADX — and that PER even loads negative. So any cross-sectional ranking on ADX must be size-conditioned (interact with market cap) or it will mis-rank.
- **L1 / float-normalization:** Reinforces that ADX pricing is dominated by a few large caps (the PER×SIZE result) — the cross-section is highly concentrated, so detected $-flow into "the UAE" is really flow into a handful of mega-caps; size weighting is essential when mapping flow to price impact.
- Use as **dossier-level evidence** that ADX is shallow and large-cap-dominated, not as a signal source.

## Limitations & caveats
- **N=15 firms** (one index) — extremely small cross-section; the F=102 / R²=0.90 is inflated by the near-mechanical PER×SIZE term and by tiny N relative to 8 regressors.
- **Backfill bias (author-acknowledged):** missing-year values were set equal to the most recent year — injects autocorrelation and understates variance.
- Pooled OLS with no firm or year fixed effects, no clustering of SEs — t-stats are optimistic; the panel structure is ignored.
- PER×SIZE is partly tautological (price appears on both sides), so the headline result is weak as a behavioral finding.
- Single market, single index, no out-of-sample, no link to flows or returns — zero direct tradability for Gravity.

## Verdict
**Peripheral.** Methodologically thin (tiny N, mechanical interaction, no panel correction) and entirely firm-valuation-focused with no flow or return-prediction content. Retain only as a UAE/ADX country-dossier note: ADX is large-cap-concentrated and standard valuation factors don't rank cleanly there — a constraint on any future ARE cross-sectional sleeve, not a signal.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
