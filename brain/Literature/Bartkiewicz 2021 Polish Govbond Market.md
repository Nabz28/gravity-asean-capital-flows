---
title: "The evolution of the Polish government bond market"
authors: "Piotr Bartkiewicz"
year: 2021
venue: "Public Sector Economics 45(1), 149-169"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [descriptive-statistics, fixed-income-analytics, ownership-decomposition, event-narrative]
alpha: [L1, A1, A4]
markets: [POL]
relevance: 4
pdf: "research/papers/bartkiewicz_2021_polish_govbond_market.pdf"
tags: [gravity/lit]
---

# Bartkiewicz 2021 — Evolution of the Polish Government Bond Market
> **One-line:** Foreign holdings of PLN government debt nearly **quadrupled from PLN 59bn (Mar-2009) to PLN 207bn (Apr-2013)**, lifting the non-resident share from **13% to 37%** during QE — then stalled/reversed (net portfolio debt flow hit a record **-2% of GDP in 2019**) — a textbook QE-driven push-flow cycle into a small-open-economy LC bond market, with Poland's **10.05% weight in JPM GBI-EM Global Diversified** making it a mechanical index-flow node.

## Citation
Bartkiewicz, P. (2021). *The evolution of the Polish government bond market.* Public Sector Economics 45(1), 149-169. https://doi.org/10.3326/pse.45.1.5. JEL H63, G14.

## The question
Describe the long-term (1991-2019) structural evolution of Poland's sovereign local-currency (LC) bond market — its size, maturity profile, and especially the **ownership structure** and its shifts in reaction to global and national factors. Hypotheses tested narratively: (1) the market attained its liquidity/information features well before the present; (2) major institutional and macro events had only limited impact on its key features.

## Method & data
- **Descriptive/statistical analysis** plus fixed-income tooling (modified durations per security). No econometric identification — this is a structural-history + ownership-decomposition paper.
- **Data:** Polish Ministry of Finance (MoF) online datasets — treasury bond & bill transactions database (reconstructed to a full per-issue history), ownership structure of public debt, and detailed foreign-investor holdings (geographical breakdown available only from Apr-2014). Coverage **1991-Apr 2020**, cut to end-2019 for full-year data.

## Key findings (with numbers)
- **Market size (end-2019):** PLN 1.05 trn public debt (46.0% GDP); PLN 867bn marketable bonds, of which PLN 646bn PLN-denominated wholesale, PLN 257bn FX-denominated. LC debt = 31% of GDP. Marketable debt = USD 180bn.
- **Index weights (mechanical-flow relevance):** Poland = **10.05% of JPM GBI-EM Global Diversified**; 5.36% of FTSE RAFI Sovereign EM LC (explicitly underweighted from a market-value 10.05%); 5.03% of the iShares JPM LC Bond ETF.
- **The QE push-flow cycle:** foreign holdings of PLN debt **flat in nominal terms until early 2009**, then **PLN 59bn (Mar-2009) → PLN 207bn (Apr-2013)** — almost quadrupling; share **13% → 37%**. After the 2013 "taper tantrum" + Fed normalization, non-resident holdings were **essentially flat in nominal terms** thereafter.
- **The reversal:** since 2014 the current-account deficit rarely exceeded 1% of GDP and **portfolio flows into Polish debt were negative throughout most of the period; net portfolio debt flow reached -2% of GDP in 2019 (a record-high outflow).**
- **Who replaced foreigners:** commercial banks became the dominant net buyer — **PLN 91bn (18% of total, Dec-2012) → PLN 305bn (45%, Dec-2019)** — driven by falling loan-to-deposit ratios, rising bank capital, and the 2016 **bank asset tax from which government bonds are exempt**. The 2013-14 private-pension-fund (OFE) reform **cancelled ~PLN 140bn of bonds**, mechanically zeroing that holder and re-weighting others.
- **Foreign holder composition shifted:** from Apr-2014 to 2018 US + several European locations declined; Asian (esp. Japanese) investors and **central banks rose from 8.0% to 21.0% of the non-resident portfolio, then fell back to 12% at end-2019.** Foreign general-govt-debt ownership = 44.1% at end-2019 (EU avg 49.3%).
- Duration: only mid-2015 to mid-2017 saw a rapid (>1yr) lengthening of foreign-investor portfolio maturity — the biggest such shift in-sample. Bank portfolios stayed short (2.3-3.5yr duration) and unchanged despite the post-2013 accumulation.

## Mechanism
Poland is a **small open economy whose LC bond ownership is a barometer of global push factors**: QE/abundant global liquidity drove the 2009-2013 foreign inflow surge; Fed tapering/normalization drove the post-2013 stall and outflow. Because the country is a fixed, large weight in EM LC bond indices, *index-tracking* flows are partly mechanical — passive EM bond fund creations/redemptions translate directly into PLN debt buying/selling regardless of Polish fundamentals. The author's own framing: "in open economies sovereign bond markets cannot be analyzed separately from broader macroeconomic trends, in particular, changes in the external balance, foreign capital flows, and their determinants."

## -> Gravity application
- **L1 flow-sensor (POL bond node):** the MoF non-resident-holdings series is the *exact* monthly ground-truth flow variable Gravity wants to nowcast/detect for Poland. The paper hands us the canonical denominator (PLN debt outstanding) and the holder taxonomy (non-residents / banks / funds / insurers) to build a clean "foreign share of LC debt" sensor and its first difference (= net foreign flow).
- **A4 mechanical/index flows:** Poland's **10.05% GBI-EM weight** is directly actionable — Gravity can map EM-LC-bond-fund AUM changes onto expected mechanical PLN-debt buying, and trade the price (yield/PLN) consequence around index events, rebalances, and large passive-flow days.
- **A1 flow-momentum:** the 2009-2013 surge → 2014-2019 reversal is a clean illustration that detected foreign-flow regimes persist; the price consequence (yield compression during inflow, the opposite during outflow) is the tradable. Detect the flow direction, ride the price.
- **Regime caveat for L2:** the *substitution* by domestic banks (asset-tax-driven) means PLN yields can stay anchored even as foreigners exit — Gravity must net foreign flow against domestic-bank absorption, or it will over-predict the price impact of foreign outflows.

## Limitations & caveats
- **Purely descriptive** — no regressions, no causality, no IC/Sharpe, no return predictability test. It supplies the flow *data structure*, not a tradable signal estimate.
- Direction of causality between non-resident share and the external balance is "more debatable" (author's words).
- Foreign-investor geographical detail only starts Apr-2014; "central banks" and "collective accounts" obscure ultimate beneficial holders.
- Pre-COVID cutoff (end-2019): misses the 2020+ NBP QE, government-guaranteed off-balance (BGK/PFR) issuance surge, and pandemic dynamics that materially changed the holder mix (see [[Bis148 2024 Polish Financial System Changes]]).

## Verdict
**Core (data-foundational) for the POL node.** It is descriptive rather than a signal paper, but it precisely documents the foreign-flow series, the QE-driven inflow/outflow cycle, the domestic-bank offset, and the GBI-EM index weight — i.e. the raw materials for Gravity's L1 sensor and A4 mechanical-flow signal on Poland. Pair with the macro driver evidence in [[Nbp Wp365 Monetary Transmission Poland]] (zloty is 67% globally driven) for the full POL flow-and-price picture.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
