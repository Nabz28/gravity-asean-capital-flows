---
title: "Local and External Economic Policy Uncertainty and Their Impact on Exchange Rates in Emerging Markets: Evidence from Poland"
authors: "Jędrzej Białkowski, Rafał Klepka, Anna Sławik"
year: 2024
venue: "Working paper (University of Canterbury / Jagiellonian University)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [news-text-index-construction, ARCH, GARCH, EGARCH]
alpha: [L2, A5, L1]
markets: [POL, EUR, USA, CHE]
relevance: 3
pdf: "research/papers/epu_poland_zloty_uncertainty.pdf"
tags: [gravity/lit]
---

# Białkowski et al. 2024 — Local vs External EPU and the Zloty
> **One-line:** A newly built **EPU Poland** news index has a positive, almost-always-significant effect on PLN depreciation against EUR/USD/CHF (PLN/EUR GARCH(1,1) local-EPU coeff **+0.0078, p≈0.04**), and **local** policy uncertainty dominates **external** (US/EU) EPU — flipping the usual "EM FX is all global" story for the *uncertainty* channel specifically.

## Citation
Białkowski, J., Klepka, R., & Sławik, A. (2024). *Local and External Economic Policy Uncertainty and Their Impact on Exchange Rates in Emerging Markets: Evidence from Poland.* Working paper. JEL D81, F3, F31, G12, G15.

## The question
Does **local** economic-policy uncertainty (EPU) or **external/global** EPU have the larger impact on Poland's key exchange-rate pairs (PLN/EUR, PLN/USD, PLN/CHF)? Secondary contribution: construct and validate the first **EPU index for Poland**.

## Method & data
- **Index construction (Baker-Bloom-Davis 2016 methodology adapted to Polish media):** count newspaper articles containing ≥1 term from each of three categories — Economy / Policy / Uncertainty — via Factiva, geographically filtered to Poland. Two indices: **EPU Poland Long** (3 papers, Mar-2003–Jan-2024) and **EPU Poland Short** (5 papers, Aug-2018–Jan-2024). Papers: Rzeczpospolita, Gazeta Wyborcza, Parkiet, Fakt, Dziennik Gazeta Prawna.
- **External proxies:** US Daily News Index, European News Index, Germany News Index (for EUR), all from policyuncertainty.com.
- **Model:** mean equation `r_t = c + φ0·r_{t-1} + φ1·EPU_local + φ2·EPU_external + y_t` with variance modelled by **ARCH(1), GARCH(1,1), EGARCH(1,1)**. `r_t` = log daily exchange rate vs PLN. Daily data on three pairs; estimation horizon governed by index availability.

## Key findings (with numbers)
- **Local EPU → PLN depreciation, statistically significant** (positive φ1, direct quote = PLN per FX, so positive coeff = zloty weakens):
  - **PLN/EUR:** ARCH(1) +0.0076 (p≈0.03), **GARCH(1,1) +0.0078 (p≈0.04)**, EGARCH +0.0062 (n.s.).
  - **PLN/USD:** ARCH(1) +0.0216 (p≈0.002), **GARCH(1,1) +0.0130 (p≈0.05)**, EGARCH +0.0142 (p≈0.025).
  - **PLN/CHF:** GARCH(1,1) +0.0037 (p≈0.10), EGARCH +0.0020 (p≈0.02) — weaker/"inconclusive" overall.
- **External EPU is mostly insignificant.** φ2 on US/European indices generally not significant. The one exception: the **Germany News Index** in PLN/EUR GARCH(1,1) has a small **negative significant coeff (-0.0004, p<0.01)** → higher German uncertainty modestly *appreciates* PLN (a substitution/relative-uncertainty effect).
- **Leverage effect present:** EGARCH γ1 positive & significant across all pairs (PLN/EUR 0.28, PLN/USD 0.42, PLN/CHF 0.43) — bad news raises FX volatility more than good news.
- **EPU spikes** track national elections (post-election 2-month windows), the 2008/09 GFC, and the Feb-2022 Russian invasion — each coinciding with PLN depreciation. Elevated, structurally higher EPU since 2015.
- **Index validity:** EPU Poland Long & Short correlate **0.90**; correlations with US (0.61/0.58) and European (0.72/0.51) EPU are moderate. Highest FX volatility: PLN/USD > PLN/CHF > PLN/EUR.

## Mechanism
Domestically generated policy uncertainty (elections, legislative/regulatory shifts, central-bank-related news) raises the risk premium investors demand to hold zloty assets → capital-flow pressure → zloty depreciation, amplified asymmetrically (leverage) during bad-news episodes. The authors argue that for *uncertainty*, local political/policy risk is the binding constraint in this EM, whereas global EPU is largely already priced or transmitted through other channels.

## -> Gravity application
- **L2 regime-detector (POL):** EPU Poland is a ready-made, *high-frequency-constructible* local-risk regime variable for the zloty node. When local EPU is elevated (post-election windows, legislative shocks), Gravity should expect/flag PLN depreciation pressure and widen its risk gating — a complement to the global-factor regime from [[Nbp Wp365 Monetary Transmission Poland]] (which says the *level* is 67% global). The two reconcile: global factor sets the baseline; local EPU is the idiosyncratic kicker.
- **A5 carry + risk-switch:** elevated local EPU = adverse carry conditions for long-PLN positions; the significant depreciation coefficients let Gravity *switch off* PLN carry during local-uncertainty regimes and lean short into the detected risk premium.
- **A1/L1 flow proxy:** a domestic news-uncertainty index is an indirect nowcast of foreign-investor reluctance — pair with the MoF non-resident-holdings flow series (Bartkiewicz) to test whether EPU spikes *lead* foreign outflows from PLN debt/equity.
- **Reusable tool:** the Baker-Bloom-Davis news-index recipe is portable — Gravity could spin local-EPU indices for other small-open-economy nodes (HUF, CZK, etc.) as cheap idiosyncratic-risk sensors.

## Limitations & caveats
- **Correlational, contemporaneous** daily regressions — no lead-lag/predictive horizon, no out-of-sample, no Sharpe; cannot say EPU *forecasts* FX, only co-moves.
- **Coefficients are economically tiny** (1e-2 to 1e-3 on log FX) — statistically significant but the FX move per unit EPU is small; tradability unproven.
- **PLN/CHF inconclusive** (no Swiss EPU index; proxies used); CHF results "lack statistical significance."
- Monthly EPU index vs daily FX creates a frequency mismatch handled implicitly; endogeneity (FX moves ↔ news coverage) not addressed.
- Working-paper stage; some typos in the reported tables (e.g., date ranges Mar vs Aug 2018) and a couple of sign-interpretation ambiguities.

## Verdict
**Supporting (POL regime layer).** A genuinely useful, novel local-risk sensor for the zloty node with real (if small) significant coefficients showing local policy uncertainty → PLN depreciation, dominant over external EPU. It nuances the "all-global" view from WP365 by isolating an *idiosyncratic, domestically-sourced* risk channel Gravity can gate on. Not a standalone tradable signal — contemporaneous and small-magnitude — so it informs L2/A5 gating rather than driving a core alpha.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
