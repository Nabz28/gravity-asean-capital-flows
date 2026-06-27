---
title: "What Drives Cross-Border Bank Flows? (2022 version, with regression tables)"
authors: "Veronica Bayangos & Ramon Moreno (BSP Research Academy)"
year: 2022
venue: "BSP Research Academy working paper (this version 14 June 2022)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [unbalanced-panel-GMM, bank-level-panel, Granger-causality, HP-filter-credit-cycle, interaction-terms, Hansen-test]
alpha: [A1, A3, L1, L2]
markets: [PHL, USA]
relevance: 4
pdf: "research/papers/bayangos_2022_what_drives_crossborder.pdf"
tags: [gravity/lit]
---

# Bayangos & Moreno 2022 — What Drives Cross-Border Bank Flows? (PHL, with tables)
> **One-line:** The published version of the BSP bank-level cross-border-flow study (55–58 PHL banks, 2015Q1–2020Q4, N≈1,982) — now printing the actual GMM coefficients: VIX **−0.066***, BSP-Fed spread **−0.216*** on claims, REER(−1) **+0.277**, ADVG **+0.108**, ROA **+0.109**; and the headline Gravity number — cross-border asset position (PCA) → domestic credit cycle = **+0.071** (R²=0.699) — i.e. cross-border bank flows measurably push the domestic credit cycle.

## Citation
Bayangos, V., & Moreno, R. (2022). *What Drives Cross-Border Bank Flows?* BSP Research Academy (this version 14 June 2022). JEL: E52, F34, F36, G21. Revised/extended version of BSP RA Discussion Paper No. 04 (2021); same dataset, identical abstract, data extended to Dec 2020/Sep 2021 and with the full annex regression tables (Tables 2–10) printed.

## The question
Same as the 2021 draft: what push and pull factors drive cross-border bank *claims* and *liabilities* in the Philippines; do they differ by banking group; does the domestic credit cycle drive cross-border positions and do those positions feed back into the domestic credit cycle? This version adds the published coefficient tables and extends the data window.

## Method & data
- **Data:** quarterly bank-level CBFP, 55–58 internationally-active PHL banks, March 2015–December 2020; **N = 1,982** bank-quarter observations. Gross position grew ~7.2%/yr to **USD 62.5bn** (Dec 2021), ~16.2% of banking assets.
- **Estimator:** unbalanced-panel GMM, bank-clustered robust SEs, first-differenced; Hansen + Arellano-Bond AR(2) tests; Granger-causality screens.
- **Dependent vars:** PCA (claims/assets), PLL (liabilities/liabilities), Ccy (credit-cycle gap, one-sided HP). Banking-group dummies (DUKB, DFB) interacted with positions; PRD (BSP RRP–Fed funds spread) interacted with DFB.

## Key findings (with numbers — from the printed Tables 2–10)
- **Table 2 (drivers of positions):**
  - Claims (PCA): PLL +0.055***, **PRD (BSP-Fed spread) −0.216*** (wider spread → UKBs cut foreign claims), REE(−1) **+0.277**, LCR gap +0.005***, CET1 gap +0.207***, DFX +0.007*.
  - Liabilities (PLL): PCA +0.091***, **VIX −0.066** (risk-off cuts foreign funding), ADVG **+0.108**, REE +0.181***, **ROA +0.109***, LCR(−1) +0.051***, CET1 gap +0.117***, DFX +0.021*.
  - Diagnostics: adjusted R² 0.632 (claims) / 0.620 (liabilities); serial-corr p≈0.12–0.18; Hansen p 0.002–0.009 (weak).
- **Table 10 — the key Gravity coefficient:** with the **domestic credit cycle (Ccy) as dependent variable**, cross-border claims **PCA = +0.071** (sig 5%), residential property RREP(−1) +0.202, real lending rate RLE(−1) −0.078, output gap OGAP(−1) +0.063, CET1 gap +0.013***; **R² = 0.699**, N=1,982. → cross-border bank flows are a statistically significant *positive driver* of the domestic credit cycle.
- **Pre-pandemic (Table 8):** VIX −0.095 on liabilities, ADVG +0.276/+0.356 — push factors strongest for claims; pull (REER, capital buffer) strongest for liabilities; the interest-differential contribution *fell* in early-pandemic as the BSP cut rates.
- **Banking-group:** UKBs dominate; PRD×DFB interaction +0.132** (foreign banks respond differently to the rate spread). Credit-cycle effect on cross-border claims stronger in foreign banks.

## Mechanism
Identical to the 2021 note: bank-lending + risk-taking channels (Bruno-Shin, Correa et al.). Push (VIX, advanced-economy growth) and pull (REER, ROA, capital/liquidity buffers) set the cross-border claims/liabilities mix; a wider BSP-Fed spread raises funding costs and contracts cross-border claims; the domestic credit cycle is both a pull factor and a feedback recipient (PCA → Ccy = +0.071). REER *appreciation* (+0.277) attracts flows — the standard expected-return-in-lender-currency logic.

## -> Gravity application
Same use as the 2021 draft but now **numerically calibratable** — this is the version to pull coefficients from:
- **A1 (flow-momentum):** the Table-2 coefficients give a ready linear nowcast of PHL cross-border bank claims/liabilities from observables — VIX (−0.066 on funding), BSP-Fed spread (−0.216 on claims), REER (+0.277), advanced-economy growth (+0.108), bank ROA (+0.109). Gravity's PHL bank-flow proxy can be initialized straight from these signs/magnitudes.
- **A3 (lead-lag / spillover) + price consequence:** Table 10's **PCA → credit cycle = +0.071** quantifies the *price/quantity consequence* of detected cross-border bank flows — the detected-flow-to-domestic-effect link Gravity is built on. The US Fed→BSP-spread→claims→credit-cycle chain is the cross-border transmission to exploit.
- **L2 regime:** VIX as a risk-switch (negative on funding), FX-liberalization episodes (DFX positive, significant) as structural breaks.
- Prefer this 2022 version over the 2021 draft when calibrating; treat the 2021 note as the methodology companion.

## Limitations & caveats
- **Single country (PHL)**, quarterly, N=1,982 over 24 quarters; ends in COVID disruption.
- **Hansen test p-values low (0.002–0.076)** in most tables → instrument validity is shaky; the GMM identification should be treated with caution before trusting magnitudes.
- Credit cycle via one-sided HP filter (well-known end-point/criticism issues; authors flag Drehmann-Yetman).
- Near-duplicate of the 2021 discussion paper — same study, so it does not add independent evidence, only the printed tables and a slightly longer window.
- Quarterly bank-level — calibrates drivers and the flow→credit link, not an intraday tradable signal.

## Verdict
**Supporting (core for PHL calibration).** The number-bearing version of the BSP bank-flow study: it hands Gravity the actual GMM coefficients for the PHL cross-border-bank flow drivers (VIX, BSP-Fed spread, REER, ADVG, ROA) and, most usefully, the **+0.071 cross-border-claims → domestic-credit-cycle** link that operationalizes "detect the flow, trade the consequence." Single-country and with weak instruments, so use the signs/structure confidently and the magnitudes as priors, not ground truth.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
