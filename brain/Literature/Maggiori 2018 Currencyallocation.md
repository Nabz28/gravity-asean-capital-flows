---
title: "International Currencies and Capital Allocation"
authors: "Matteo Maggiori, Brent Neiman, Jesse Schreger"
year: 2018
venue: "NBER Working Paper No. 24673 (rev. April 2019); later Journal of Political Economy 2020"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [security-level-panel, within-firm-fixed-effects, OLS, R2-decomposition]
alpha: [A1, A5, L1]
markets: [USA, EUR, CAN, GBR, CHE, SWE, AUS, NOR, DNK, NZL, global]
relevance: 4
pdf: "research/papers/maggiori_2018_currencyallocation.pdf"
tags: [gravity/lit]
---

# Maggiori, Neiman & Schreger 2018 — Currency, Not Country, Drives Global Bond Portfolios

> **One-line:** Currency of denomination — not issuer nationality — is the dominant predictor of who holds a bond; home-currency-bias R² ≈ 2× home-country-bias R², and after 2008 the dollar's cross-border corporate-bond share jumped from ~40% to >60% while the euro collapsed from ~30% to ~20%.

## Citation
Maggiori, M., Neiman, B., & Schreger, J. (2018, rev. 2019). *International Currencies and Capital Allocation.* NBER WP 24673. Security-level Morningstar mutual-fund / ETF holdings, ~$32tn of positions, 2005–2017.

## The question
What shapes the cross-sectional geography of cross-border bond portfolios? Specifically: is the well-known "home bias" really a bias for one's home *country*, or for one's home *currency*? And how stable over time is the "international currency" status that lets a country attract foreign capital?

## Method & data
- **Data:** Morningstar position-level holdings of open-end mutual funds + ETFs domiciled in >50 countries; ~5m unique positions held by ~9,000 US funds and ~6m positions held by ~52,000 RoW funds (Dec 2017). Covers 93% of US fixed-income AUM vs ICI by 2017; ~½–¾ of non-US. Final benchmark sample: 23 countries (14 collapsed into EMU) → 10 effective domiciles. Issuers traced to ultimate parent via Coppola et al. (2019) tax-haven-unwinding algorithm.
- **Identification:** within-firm variation. For each investor country *j*, regress security *c*'s holding share `s_{j,p,c} = α_{j,p} + β_j·1{Currency_c = Currency_j} + Controls + ε`, with **parent-firm fixed effects α_{j,p}** and controls for maturity bucket + coupon bucket. Same issuer, same credit/sector/jurisdiction → only currency varies, so β_j isolates pure home-currency bias.
- Plus a three-regression horse-race (eqs. 2–4) putting home-*country* dummy vs home-*currency* dummy head-to-head, and an R² decomposition.

## Key findings (with numbers)
1. **Home-currency bias is huge.** β_j positive, significant, large for every country. Canada: a CAD-denominated bond gets a **+90 pp** larger Canadian holding share than a same-issuer non-CAD bond. Robust across 11 alternative specs (multi-currency issuers only, foreign issuers only, financials/non-financials split, governing-law dummies, etc.).
2. **Currency beats country.** Home-country dummy γ ranges 10%–71% and alone explains ~⅓ of holding variation. But swap in the home-*currency* dummy and **both the coefficient and the R² roughly double**. Run jointly (eq. 4): the currency coefficient barely moves vs univariate, while the country coefficient collapses. → "home-country bias largely reflects home-currency bias."
3. **The US is the exception.** Foreigners hold large shares of USD bonds even when neither investor nor issuer is US ("dollar bias" / international-currency bias). US LC-only firms place dollar bonds into foreign portfolios as easily as domestic ones — true for no other country. This is the operational content of "exorbitant privilege."
4. **Time-series regime shift.** On the eve of 2008, USD ≈ 40% and EUR ≈ 30%+ of cross-border corporate-bond positions, stable for the prior 4 years. By late 2017: **EUR collapsed to ~20%, USD exceeded 60%.** (2005 baseline cited in abstract: USD 41% / EUR 38% → 2017 USD 63% / EUR 22%.) Robust to entry/exit of countries and confirmed in BIS data.

## Mechanism
Investors disproportionately hold bonds in their own currency (hedging fit, FX-frictions, market segmentation by currency); only the largest firms pay the fixed cost to issue in foreign currency and thereby tap foreign capital (Melitz-style selection). The dollar uniquely functions as a *global* home currency — everyone is willing to hold it — so US firms borrowing only in USD still reach foreign portfolios. The post-2008 shift shows international-currency status is endogenous and *unstable*: a crisis re-rated the euro out of global portfolios.

## -> Gravity application
- **L1 flow-sensor / A1:** This is the structural justification for treating **currency** as the primary unit of cross-border flow detection, above issuer country. When we read a flow into "Mexico bonds," what actually moves portfolios is the USD-vs-LC composition. Gravity's flow sensor should tag positions by currency of denomination, and treat *shifts in the LC-vs-USD share of a country's external bond financing* as a first-class flow signal.
- **A5 carry / risk-switch:** The 2008 euro→dollar collapse is a clean template for a **regime-switch / safe-haven rotation** signal (L2). When global risk spikes, cross-border bond positions rotate *out of secondary reserve currencies into USD*; Gravity can detect this as a measurable reallocation rather than forecast it.
- Concretely: build a "currency-share" feature per country (USD vs LC vs EUR share of foreign-held bonds) and trade the *price consequence* (LC FX weakness, LC yield widening) when the share rotates toward USD.

## Limitations & caveats
- **Quantities only, no prices** — cannot measure borrowing costs or the size of the "privilege" directly; cannot run a flow→return trade off this data alone.
- Mutual-fund/ETF universe excludes official investors (China/Japan reserves, SWFs), insurers, pensions, and **all bank lending** — so currency shares are skewed (e.g. EMU dollar share overstated vs ECB). Cross-border-flow detection in Gravity must remember funds ≈ 23%–43% of bond holdings, not the whole market.
- Annual/cross-sectional, developed-country heavy (10 effective domiciles); only a handful of EM-relevant lessons, and not transaction-frequency. It's a *structural fact* layer, not a high-frequency signal.
- No exogenous variation separating currency from country — association, not causation.

## Verdict
**Supporting.** Not a trading-signal paper, but a foundational structural fact: it tells Gravity to index cross-border bond flows by *currency* and validates the dollar-rotation regime signal. Core to the "detect flow, never forecast it" philosophy on the bond/FX side.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
