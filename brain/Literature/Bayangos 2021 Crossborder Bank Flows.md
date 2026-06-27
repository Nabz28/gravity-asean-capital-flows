---
title: "What Drives Cross-Border Bank Flows? (BSP Discussion Paper, 2021 version)"
authors: "Veronica Bayangos & Ramon Moreno (BSP Research Academy)"
year: 2021
venue: "BSP Research Academy Discussion Paper Series No. 04 (27 June 2021)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [unbalanced-panel-GMM, bank-level-panel, Granger-causality, HP-filter-credit-cycle, Hansen-test, Arellano-Bond]
alpha: [A1, A3, L1, L2]
markets: [PHL, USA]
relevance: 4
pdf: "research/papers/bayangos_2021_crossborder_bank_flows.pdf"
tags: [gravity/lit]
---

# Bayangos & Moreno 2021 — What Drives Cross-Border Bank Flows? (PHL)
> **One-line:** Using a unique bank-level panel of 55–58 internationally-active Philippine banks (2015Q1–2020Q2, GMM), cross-border bank positions are driven by both **push** (VIX risk appetite, advanced-economy GDP growth) and **pull** (real-exchange-rate appreciation, ROA, capital/liquidity buffers) factors plus the **BSP–Fed policy-rate spread** (negative on claims) — and, novelly, the **domestic credit cycle drives banks' cross-border asset positions** (effect stronger in foreign banks), which in turn feed back positively into the domestic credit cycle.

## Citation
Bayangos, V., & Moreno, R. (2021). *What Drives Cross-Border Bank Flows?* BSP Research Academy Discussion Paper Series No. 04 (27 June 2021). JEL: E52, F34, F36, G21. (Earlier draft of the 2022 version; same dataset and findings, tables held in the annex.)

## The question
What drives the cross-border *asset* (claims) and *liability* positions of banks in a destination EM (the Philippines), going beyond the traditional liabilities-only focus? Do these positions differ by banking group (domestic universal banks vs foreign banks)? Does the domestic credit cycle drive cross-border positions — and do cross-border positions feed back into the domestic credit cycle?

## Method & data
- **Data:** quarterly bank-level Report on Cross-Border Financial Position (CBFP) — **55–58 internationally-active Philippine banks**, March 2015–June 2020. 58 banks as of June 2020 (14 universal/UKBs, 7 commercial/KBs, 26 foreign/FBs, 11 subsidiary thrift). First study to use the *individual-bank* source report (vs aggregated BIS country data) and to cover *both* claims and liabilities.
- **Estimator:** unbalanced-panel GMM (handles endogeneity between claims/liabilities and credit cycle); first-differenced, ratios, residuals clustered by bank. Hansen overidentification + Arellano-Bond AR(2) tests.
- **Dependent vars:** PCA = cross-border claims / total assets (mean 14.0%); PLL = cross-border liabilities / total liabilities (mean 34.9%, far more volatile). Credit cycle Ccy = deviation of banking-system credit from one-sided HP trend.
- **Regressors:** push (VIX, advanced-economy GDP growth ADVG); pull (real GDP, REER, ROA, LCR gap, CET1 gap); the BSP RRP–Fed funds spread (PRD, mean 0.24%); FX-liberalization dummy DFX; Granger-causality used throughout.

## Key findings (with numbers)
- **Both push and pull drive positions.** Claims (PCA): REER appreciation (+), ADVG (+), liquidity & capital buffers (+); **interest-rate gap PRD negative** → higher BSP-Fed spread makes domestic UKBs *cut* claims abroad. Liabilities (PLL): **VIX negative** (risk-off cuts foreign funding), REER appreciation (+), ROA/liquidity/capital buffers (+).
- **Domestic universal banks (UKBs) dominate** cross-border flows; foreign banks play a much smaller role (FBs ≈ 6–7% of system loans). Local monetary policy affects UKBs' decision to invest abroad but **not** foreign banks'.
- **NEW result — the domestic credit cycle drives cross-border asset positions**, and the effect is *stronger in foreign banks* (their parent-bank network makes them responsive). Ccy>1 (credit below trend = healthy) attracts more flows.
- **Feedback — cross-border claims raise the domestic credit cycle for all banks** → cross-border bank flows are a genuine driver of the domestic credit cycle; ~31% of banks' cross-border claims are loans to NFCs abroad.
- **Composition / scale facts:** gross cross-border position grew ~9.3%/yr to **USD 56.1bn** (June 2020), ~15.6% of total banking assets; 85% of claims in USD, 78% to advanced economies; UKB funding cost rose 1.1%→1.9% (2015→2019) as the BSP-Fed spread peaked at 0.34% in 2019.
- **COVID shock:** bills payable −32.4%, USD liabilities −22.3% (June 2020); impairment losses +430.6%; push & pull contributions both fell early-pandemic. DCOV and sterilization (DST) dummies negative but insignificant.

## Mechanism
Push (global risk appetite via VIX, advanced-economy growth) and pull (REER, bank health, rate differential) jointly set banks' cross-border asset/liability mix through the **bank-lending and risk-taking channels** (Bruno-Shin, Correa et al.): a higher Fed rate / wider BSP-Fed spread raises funding costs and reduces leverage, cutting cross-border flows. Crucially, the *domestic credit cycle* itself is both a pull factor for cross-border positions and a destination they feed back into — a two-way loop between external bank flows and domestic credit.

## -> Gravity application
Strong input to the **L1 flow-sensor** and **A1/A3** for the Philippines (and EM bank-flow detection generally):
- **A1 (flow-momentum):** identifies the *measurable drivers* of cross-border bank claims/liabilities for PHL — VIX (push), advanced-economy growth, REER appreciation, and the **BSP-Fed policy-rate spread** — so Gravity's PHL bank-flow proxy can be nowcast from these observables (all high-frequency or near-real-time).
- **A3 (lead-lag / spillover):** the documented two-way Granger causality (US Fed funds ↔ BSP rate ↔ cross-border claims ↔ domestic credit cycle) is exactly the spillover chain Gravity exploits — US monetary tightening → wider spread → UKBs cut foreign claims → domestic credit cycle moves, a detectable cross-border transmission.
- **L2 regime:** VIX-negative on liabilities makes VIX a usable risk-switch state variable for ASEAN bank funding; FX-liberalization episodes (DFX, significant positive) are structural-break flags.
- Bank-group heterogeneity (UKBs drive flows; FBs respond to credit cycle) tells the dossier *who* the marginal cross-border actor is.

## Limitations & caveats
- **Single country (Philippines)** — bank-level granularity is unique but generalizes cautiously to other ASEAN markets.
- **Hansen test p-values are low (0.002–0.009)** → instrument validity is questionable in several specs (a real concern for the GMM identification).
- Short sample (5.5 years, 22 quarters) ending in the COVID disruption; credit-cycle estimated via the much-criticised HP filter (authors acknowledge Drehmann-Yetman).
- This 2021 draft holds the actual coefficient tables in an annex (see the 2022 version for the numeric tables).
- Quarterly bank-level data — not a high-frequency tradable signal; a *driver-identification* and dossier paper.

## Verdict
**Supporting (toward core for PHL).** The first bank-level decomposition of *both* cross-border claims and liabilities for an ASEAN EM, with a clean push/pull/rate-spread driver set and a novel credit-cycle ↔ cross-border-flow feedback loop. Excellent for building the PHL flow-sensor and the US→ASEAN spillover chain (A3), though single-country and with shaky GMM instruments. Superseded numerically by the 2022 version (which prints the coefficient tables).

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
