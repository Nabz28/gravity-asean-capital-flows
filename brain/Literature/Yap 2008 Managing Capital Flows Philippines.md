---
title: "Managing Capital Flows: The Case of the Philippines"
authors: "Josef T. Yap (Philippine Institute for Development Studies); VAR analysis by Racquel A. Claveria (BSP)"
year: 2008
venue: "ADB Institute Discussion Paper No. 91"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [VECM, VAR, impulse-response, Johansen-cointegration, SUR-regression, EMP-index, correlation]
alpha: [A1, A5, L2, L1]
markets: [PHL]
relevance: 3
pdf: "research/papers/yap_2008_managing_capital_flows_philippines.pdf"
tags: [gravity/lit]
---

# Yap 2008 — Managing Capital Flows: The Case of the Philippines
> **One-line:** A VECM on quarterly 1989Q1–2007Q2 data finds Philippine capital inflows are mostly **"push"-driven** (global liquidity / weak-USD), raise reserves and cause peso *real* appreciation but have **negligible real-sector impact** (sterilized away), portfolio/FDI shocks are "insignificant or counter-intuitive" because they're too volatile (coefficient of variation 307 for portfolio, 178 for FDI), and the post-2005 peso surge is driven **more by USD weakness and a current-account swing than by an inflow surge**.

## Citation
Yap, J. T. (2008). *Managing Capital Flows: The Case of the Philippines.* ADBI Discussion Paper No. 91. Tokyo: Asian Development Bank Institute. JEL: F31, F32, F37. (VAR analysis by R. A. Claveria, BSP.)

## The question
How should the Philippines manage the post-1997 resurgence of capital/foreign-exchange inflows (1987–2007, focus post-1997)? Specifically: what *drives* the inflows (push vs pull)? What is their *macroeconomic impact* (reserves, ER, liquidity, prices, real sector, stocks)? And have BSP's policy responses — intervention, sterilization, inflation-targeting — actually worked?

## Method & data
- **Sample:** quarterly **1989Q1–2007Q2** (Philippine BOP, macro). Narrative covers 1987–2007.
- **Core econometrics:** ADF unit-root tests → all variables stationary in levels *except M3 and consumption* (I(2)); Johansen (1991) finds a **unique cointegrating vector** → **VECM** (not unrestricted VAR). Variable set: capital/financial account, reserves, 91-day T-bill rate, REER (major trading partners), M3, CPI, consumption, investment, government expenditure. **Cholesky-ordered IRFs** (capital flows ordered first; reserves second; T-bill third), 1997-crisis dummy. Separate VECMs for 4 flow groupings: FDI+portfolio combined, FDI alone, portfolio alone, remittances (current transfers).
- **Supplementary:** SUR-style regressions (à la Lamberte 1995) of investment & consumption on flows (1999–2006); an **Exchange Market Pressure (EMP) index** (Δ%ER and Δ%reserves, vol-normalized); a **sterilization coefficient** (ΔNDA-contribution regressed on ΔNFA-contribution); simple correlation analysis of intervention vs ER level/change/volatility.

## Key findings (with numbers)
- **Push dominates.** Inflows "ebb and flow with global patterns"; if pull dominated, FDI would be higher — Philippine FDI was only US$2,086m (2006), 6th in ASEAN absolute / 8th as %GDP, below its 1998 peak of US$2,287m. "$94bn of hot money" into developing countries in 2006 = 3× the 1997 peak, driven by excess global liquidity.
- **IRFs (aggregate capital-flow shock):** raises **reserves** (peak impact in Q2 after shock); raises **M3 and CPI** (liquidity + inflation); causes **REER appreciation** that dissipates by Q2 and reverts to pre-shock by Q7 then re-appreciates; impact on 91-day T-bill, consumption, investment, government spending **insignificant**.
- **Disaggregated flow shocks are useless as signals:** FDI and portfolio IRFs "insignificant or counter-intuitive" due to extreme volatility — **coefficient of variation 177.9 (FDI), 307.0 (portfolio)**, vs 94.3 for current transfers. Only the **current-transfers (remittances)** shock gives interpretable IRFs (↑reserves, ↑T-bill, ↑CPI, ↑gov't expenditure).
- **Counter-intuitive reserves→REER:** a positive *reserves* shock causes REER *appreciation* (Fig 4) — opposite to the precautionary story; flagged repeatedly.
- **Remittances matter for the real economy; portfolio/FDI don't.** 1999–2006 regressions: remittances significantly raise **both investment and personal consumption**; FDI and portfolio insignificant. Net current transfers 2006 = US$13.2bn (11.3% of GDP).
- **Peso surge mis-attributed to inflows.** Peso was the fastest-appreciating Asian currency 2003–07 and fastest nominal in 2007, but USD fell 38% vs EUR over 2003–07 (~10pp more than peso's appreciation vs USD); CA swung from −5.3% GDP (1998) to +4.5% (2006)/+4.4% (2007) as imports/GDP fell 63%→45.3%. De-dollarization (FCD/M3 fell 41% (2000)→26.4% (Oct 2007)) reinforced PHP via self-fulfilling conversion.
- **Intervention heavier but mixed effectiveness.** EMP max 1.3 (Aug 1996) vs **4.7 (Feb 2005), 9.1 (Jan 2006)**. Sterilization coefficient rose sharply 1998–2007 vs 1987–97 (SDA: P2.5bn Feb-2006 → P49.7bn Sep-2006 → P222.9bn May-2007 → P583.3bn Feb-2008). Correlation analysis (Table 11): intervention had only "a modicum of success" reducing 1993–96 volatility and prevented appreciation 2003–07, but **many coefficients are counter-intuitively positive** — consistent with the IMF (2007b) finding only limited systematic links between sterilized intervention and ER in PHL/IDN/IND/KOR/THA.

## Mechanism
Capital and FX inflows hit a small open economy → BSP buys USD to resist PHP appreciation → reserves and M3 rise → BSP sterilizes (OMO/SDA) to neutralize liquidity and protect the inflation target. Because intervention is large and sterilization heavy, inflows are absorbed monetarily and **little reaches the real sector**; the visible PHP appreciation is driven less by an inflow *surge* than by (i) generalized USD weakness, (ii) a current-account surplus from collapsed investment/imports plus remittances, and (iii) de-dollarization (residents converting FCDs to PHP). Portfolio/FDI are too volatile to have stable macro effects; remittances, being smoother, are the flow that actually transmits.

## -> Gravity application
A **Push-Pull determinants** anchor for PHL feeding **L1/L2** design and tempering **A1**:
- **Push-driven ⇒ external regime variable (L2).** PHL inflows track global liquidity/USD, so Gravity's PHL flow-sensor should lean on *global* push proxies (US rates, broad USD, global risk appetite) as the regime driver — the country's own pull fundamentals are secondary for *timing* flows.
- **A1 caveat — raw portfolio/FDI flow is too noisy alone.** The CV=307 (portfolio) / 178 (FDI) and "insignificant/counter-intuitive" IRFs are a direct warning: unfiltered quarterly portfolio-flow shocks have no stable PHP price consequence at this horizon. Gravity should (a) work at higher frequency than quarterly, (b) smooth/condition the flow signal, and (c) note that **remittances (CV=94)** are the *stable* FX-supply flow for PHP — a slow, structural appreciation input for A5/L2 rather than a fast A1 trigger.
- **"Don't attribute every PHP move to inflows."** The paper's core warning maps onto Gravity's "detect flow, never forecast it" discipline from the other side: when trading PHP, decompose the move into USD-broad, current-account/remittance, and de-dollarization components before attributing it to detected portfolio flow — otherwise the signal is contaminated.
- **Intervention/sterilization overlay (A5).** Confirms (with EMP 4.7–9.1 and rising sterilization coefficients) that BSP heavily blunts inflow-driven appreciation — pairs with the Guinigundo 2014 and Bayangos/Parcon-Santos reaction-function notes to model the price-dampening between detected inflow and realized PHP.
- **Equities:** foreign portfolio flow is "the main driver of the local stock market" yet has insignificant *macro* impact — i.e. its footprint is in *asset prices*, not GDP, which is exactly where Gravity trades. Supports using non-resident equity flow as a PSEi price signal (cross-ref Nomura-2018 PHP 56bn net foreign buying).

## Limitations & caveats
- **Coarse quarterly frequency, 1989–2007** — far too slow for tradable signals; pre-GFC/pre-taper-tantrum; "empirical results available upon request" — many disaggregated IRF tables are omitted from the paper.
- **Cholesky-ordering dependence** explicitly acknowledged; IRF signs can flip with reordering.
- Current-transfers series only consistent from 1999 — author flags the remittance→consumption "insignificance" as likely a data artifact ("inconclusive").
- Effectiveness of intervention assessed largely by *simple correlation* (Table 11) with admittedly counter-intuitive signs — weak identification.
- Policy-survey/narrative paper (much sourced from BSP officials at an ADBI workshop) — institutional framing.

## Verdict
**Supporting.** A useful PHL push-pull and intervention-context reference, but not a source of clean tradable coefficients. Its load-bearing lessons for Gravity: PHL flows are **push/global-liquidity-driven** (set the L2 regime from external proxies), raw **portfolio/FDI flow is too volatile (CV≈180–310) to trade unfiltered**, **remittances are the stable structural FX flow**, and PHP appreciation must be decomposed against broad-USD and the current account before being attributed to detected inflow. Quarterly/dated sample caps its direct signal value.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
