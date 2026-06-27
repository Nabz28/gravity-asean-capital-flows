---
title: "Key changes in the Polish financial system in recent years"
authors: "Narodowy Bank Polski"
year: 2024
venue: "BIS Papers No 148, pp. 297-327"
type: literature-note
category: "Country Microstructure Index"
methods: [descriptive-statistics, balance-sheet-decomposition, cross-country-comparison]
alpha: [L1, A4, L2]
markets: [POL]
relevance: 3
pdf: "research/papers/bis148_2024_polish_financial_system_changes.pdf"
tags: [gravity/lit]
---

# NBP 2024 (BIS Papers 148) — Key Changes in the Polish Financial System
> **One-line:** Non-resident holdings of Polish Treasury bonds **fell ~23% to PLN 146.2bn (2018-22)** while domestic banks' T-bond portfolios rose **~36% to PLN 353.8bn** — a bank-absorbs-as-foreigners-exit dynamic — and foreigners still drive **56-64% of WSE equity trading** despite holding only ~40% of capitalization, making Poland a thin, foreign-flow-sensitive equity tape over a domestically-anchored bond tape.

## Citation
Narodowy Bank Polski (2024). *Key changes in the Polish financial system in recent years.* In BIS Papers No 148, pp. 297-327. Based on NBP's *Financial System in Poland 2022* report (Nov 2023).

## The question
A descriptive central-bank stocktake of the structure and 2018-2022 evolution of Poland's financial system: size, bank vs non-bank composition, the role of foreign capital, the COVID-era surge in state-development-bank (BGK/PFR) financing, and the under-development of capital markets. For Gravity: **where do foreign flows enter the Polish system, and how have foreign holdings of bonds/equities shifted?**

## Method & data
- **Descriptive balance-sheet decomposition** and cross-country comparison (Poland vs Czechia/Slovakia/Hungary/euro area). No econometrics. Sources: NBP financial-system statistics, MoF, WSE, Statistics Poland, EC SAFE survey, EIOPA.
- Sample period of interest **2018-2022**; financial-system snapshot at end-2022.

## Key findings (with numbers)
- **System is bank-dominated and shallow.** Total financial-system assets PLN 3.6trn (≈EUR 767bn) at end-2022; banks = **73-75%** of assets. Financial-system-assets/GDP = **117%** (vs euro area 515.6%, Hungary 141%, Czechia 163%) — "low to medium" financial development (IMF FDI 0.431).
- **Foreign capital ≈ 20% of total economy financing.** Over 2018-22, rising uncertainty/risk-aversion caused **portfolio-capital outflow, fully compensated by FDI/other inflows.**
- **Treasury bond market — the foreign exit (the key flow fact):** non-resident holdings of Polish T-bonds **fell ~23% to PLN 146.2bn** (2018-22), while **domestic banks' holdings rose ~36% to PLN 353.8bn.** ~45% of foreigners' remaining T-bond holdings are held by central banks / public institutions / insurers / pension funds (sticky money); the rest foreign financial institutions + collective accounts.
- **Equity market — foreigners dominate the *tape* not the *stock*:** foreign share of WSE Main Market capitalization ≈ **40%** (fell 42%→36% after COVID, 43%→39% after the Ukraine invasion); but foreign investors had the **largest share of WSE equity trading at 56-64%.** Non-resident equity portfolio fell to PLN 252.9bn (mostly price decline).
- **WSE shrinking in importance:** domestic-company capitalization/GDP fell **27.7%→18.7%** (lowest in 20 years). 2022: only 8 IPOs (all NewConnect graduations), total PLN 39.7m, vs 22 delistings. WIG20 -10% (2020), +15% (2021), -17.1% (2022).
- **COVID state-financing surge (mechanical-supply shock):** BGK + PFR bonds guaranteed by the Treasury reached **PLN 223.8bn** (PFR PLN 73.9bn) at end-2022, mostly 2020-21 issuance; NBP held ~PLN 61.9bn (≈30%) via QE structural OMOs. Treasury-guaranteed bonds outstanding jumped **PLN 18.5bn → 223.8bn** (2018-22); plain Treasury bonds **PLN 627.2bn → 862.9bn.**
- Foreign ownership of the **banking sector** fell 46.8%→43.1% (assets); ~48% of banking assets now have State Treasury participation.
- Household savings: 80% in cash+deposits (risk-averse); direct household holdings of Treasury bonds rose 1.9%→4.9% (yield-search 2020-21, inflation-protection 2022); investment-fund/UFK share collapsed ~30% (redemptions in Mar-2020 and Feb-Mar 2022).

## Mechanism
Poland's financial system is **bank-centric and capital-market-shallow**, so foreign flows concentrate in two thin, sensitive venues: (1) the **Treasury bond market**, where a domestic-bank buyer base (incentivized by the asset-tax T-bond exemption) absorbs foreign selling — muting yield impact but masking real outflow; and (2) the **WSE equity tape**, where foreigners are the marginal traders (56-64% of turnover) and thus set short-term price pressure despite a minority capitalization stake. The COVID BGK/PFR issuance is a large *mechanical supply* event partly soaked up by NBP QE and domestic banks.

## -> Gravity application
- **L1 flow-sensor (POL):** confirms and updates the foreign-holdings series for the post-2018 / COVID era that [[Bartkiewicz 2021 Polish Govbond Market]] could not cover. Gravity gets concrete end-points: foreign T-bond holdings PLN 146.2bn, foreign equity PLN 252.9bn, foreign equity *trading* share 56-64% — the denominators and marginal-trader share needed to scale flow-to-price impact.
- **Equity node design (A1/L1):** the 56-64% foreign-trading-share fact is decisive — on the WSE, *foreign order flow is the price-setting flow*. Gravity should weight WSE equity-price moves as foreign-flow-driven and treat domestic institutions (long horizon, low turnover) as inertial. High-IC candidate node.
- **Bond node correction for L2:** the "banks absorb foreign exits" dynamic warns Gravity not to read PLN-yield stability as absence of foreign outflow — net foreign flow against domestic-bank absorption before inferring price pressure.
- **A4 mechanical flows:** the PLN 223.8bn BGK/PFR guaranteed-bond surge + NBP QE absorption is a mechanical supply/demand event Gravity can use to calibrate how large primary-supply shocks transmit (or don't) to yields when a captive domestic + central-bank buyer base exists.
- **Risk gating:** the documented fund redemptions in Mar-2020 and Feb-Mar 2022 mark the risk-off episodes Gravity's L2 should recognize as foreign-flow-reversal regimes.

## Limitations & caveats
- **Purely descriptive** central-bank report — no models, no causality, no return/IC/Sharpe. Supplies stocks and flows, not signals.
- Annual-frequency snapshots (end-year); not the high-frequency series Gravity ultimately needs for L1.
- "Foreign investors" / "collective accounts" / "central banks" categories obscure beneficial ownership and intent (sticky vs hot money).
- Heavily policy/structural in focus (capital-market-development recommendations) — much of the document is not flow-relevant.
- 2022 cut-off; pre-dates 2023+ NBP rate-cut cycle and GBI-EM dynamics.

## Verdict
**Supporting (POL node, data-foundational).** Not a signal paper, but it pins down the post-2018 foreign-flow stocks in Polish bonds and equities, the decisive 56-64% foreign-equity-trading-share fact, the bank-absorption offset, and the COVID mechanical-supply surge — all direct inputs to Gravity's L1 sensor and equity/bond node design for Poland. Best read alongside Bartkiewicz (pre-2019 history) and WP365 (the global-driver decomposition).

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
