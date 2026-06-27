---
title: "Malaysia's September 1998 Controls: Background, Context, Impacts, Comparisons, Implications, Lessons"
authors: "Jomo K. S. (Jomo Kwame Sundaram)"
year: 2005
venue: "UNCTAD G-24 Discussion Paper Series, No. 36 (UNCTAD/GDS/MDPB/G24/2005/3)"
type: literature-note
category: "Push-Pull Determinants Index"
methods: [narrative-case-study, event-study, cross-country-comparison, balance-of-payments-accounting]
alpha: [A1, A3, A5, L1, L2]
markets: [MYS, IDN, KOR, THA]
relevance: 3
pdf: "research/papers/unctad_2005_malaysia_1998_controls.pdf"
tags: [gravity/lit]
---

# Jomo 2005 — Malaysia's September 1998 Capital Controls

> **One-line:** A pure portfolio-flow crisis: ~RM30bn (~1/5 of annual GNP) of foreign portfolio money fled Malaysia's stock market in the last three quarters of 1997, driving the KLCI from ~1,300 (Feb 1997) to 262 (Sep 1998), a ~80% collapse — the controls came 14 months too late to stop the flow, only after it had already happened.

## Citation
Jomo K. S. (2005). *Malaysia's September 1998 Controls: Background, Context, Impacts, Comparisons, Implications, Lessons.* G-24 Discussion Paper Series No. 36, UNCTAD, Geneva, March 2005.

## The question
Why did Malaysia's 1997-98 crisis differ from its East Asian neighbours, what exactly did the 1 September 1998 capital/currency controls do, and did they actually work? Underlying it: was Malaysia an "innocent bystander" hit by contagion, or was its heavy reliance on *portfolio* flows (not bank debt) the specific structural vulnerability that made it the worst-hit equity market in the region?

## Method & data
Narrative/comparative case study built on balance-of-payments accounting, not a formal econometric model. Sample: Malaysia benchmarked against Indonesia, Republic of Korea, Thailand, 1990-2002, mostly annual + some quarterly frequency. Data sources: IMF Balance of Payments database, IMF IFS, ADB ARIC indicators, Malaysian White Paper, and secondary work (Rajaraman 2003; Kaplan & Rodrik 2001; Johnson & Mitton 2001/2003). Identification is qualitative — the author explicitly stresses there is **no clean counterfactual** and causation cannot be cleanly attributed.

## Key findings (with numbers)
- **Portfolio-flow crisis, not bank-debt crisis.** Malaysia's June 1997 short-term debt / reserves ratio was ~60%, vs Korea >200%, Indonesia ~170%, Thailand ~150%. Its vulnerability was instead the volatility of foreign portfolio equity flows: foreign institutions held ~1/3 of the top-100 KLCI stocks and "moved the market."
- **The outflow magnitude.** Net >RM30bn of portfolio investment left in the last three quarters of 1997 (RM21.6bn shares/corporate securities + RM8.8bn money-market) ≈ almost 1/5 of annual GNP; RM16bn net in a single quarter (Jul-Sep 1997).
- **Equity price impact.** KLCI fell from ~1,300 (Feb 1997) to a low of 262 (early Sep 1998), ~80%; Figure 1 shows it falling more than IDN/KOR/THA indices (June 1997 = 100 base).
- **External debt / reserves** jumped from 139.6% (1996) to 298.2% (1997).
- **The September 1998 package** (six prongs): (1) kill the offshore ringgit market (Singapore-centred) by blocking transfer of externally-held ringgit; (2) ban ringgit credit to non-residents, force trade settlement in FX; (3) shut the offshore CLOB market in Malaysian shares (Singapore); (4) require prior approval for resident outward investment; (5) require repatriation of export proceeds within 6 months; (6) **12-month lock-in** on external portfolio capital principal (interest/dividends freely repatriable). Ringgit pegged at **RM3.8/USD** on 2 Sep 1998 (from RM4-4.2 range).
- **Exit-levy revision (15 Feb 1999):** graduated exit tax replacing the lock-in — **30%** on gains from investments held <1yr, **10%** on gains held >1yr; the 30% tier removed 21 Sep 1999; the 10% levy removed entirely 1 Jan 2001.
- **Recovery comparison:** Malaysia +6.3% in 1999 vs Korea +10.7%; Malaysia's recession ran one quarter longer (recovery from Q2 1999 vs Q1 1999 for IDN/KOR/THA). Average lending rate fell 11.5%→9.7% over 1998; 1-yr real deposit rate 6.6%→0.4%.
- **Honest verdict on efficacy:** controls were "undoubtedly well designed and effective in closing down the offshore ringgit market" but came **14 months too late** to stem flight; the regional turmoil ended in Q4 1998 mainly because the **US Fed cut rates** (post-LTCM/Russia), so the controls "were never tested." Kaplan & Rodrik (2001) argue they averted a *second* crisis (offshore overnight ringgit rate ~40% in Singapore); Thillainathan disputes this as a "thin" market.

## Mechanism
The crisis ran through a self-reinforcing FX↔equity vicious cycle: currency depreciation triggers foreign equity divestment → KLCI fall → more depreciation. The driver was **herd behaviour of global fund managers** treating the region as more homogeneous than it is ("contagion"), amplified by Malaysia's structural reliance on the most-reversible flow type (portfolio equity, which "builds up slowly but outflows tend to be larger and sudden"). The controls worked mechanically by severing the *offshore* ringgit funding channel that financed speculative dollar purchases, restoring domestic monetary-policy autonomy under a fixed peg. Crucially, the analysis confirms flow → price causation runs through reversibility and concentration of foreign ownership, not through fundamentals.

## -> Gravity application
Concretely useful for **L2 (regime-detector)** and **A5 (carry + risk-switch)**, secondarily **L1/A3**:
1. **Tail-regime template for the L2 detector.** This is a documented, dated "sudden-stop" episode for an EM equity market — exactly the regime Gravity must classify and switch out of. The mechanics (peg break → foreign equity divestment → 80% index drawdown) give a labelled historical example for training/validating the regime-switch logic on a country dossier (MYS). Detect-the-flow, never-forecast-it: the paper is a cautionary tale that even policymakers could only react 14 months late.
2. **Capital-control / convertibility as a hard kill-switch for the tradability filter.** The Sep 1998 controls (CLOB shutdown, 12-month lock-in, 30%/10% exit levy, RM3.8 peg) are precisely the *administrative* events that break the price-consequence link Gravity trades on. The portfolio/execution layer (L4) must carry a per-country convertibility/control flag; when a market imposes outflow controls, detected flow no longer cleanly maps to a tradable price move (and existing positions can be locked in). This is a concrete L4/L5 risk-management input for the MYS dossier and any pegged-EM exposure.
3. **Push-side dominance evidence for A5.** The episode's start *and* end are both driven by the US Fed (the peg effectively "handed determination of the ringgit's value to the US Federal Reserve") — strong support for weighting a global push factor (US rates / DXY / risk-off) heavily in the risk-switch leg, and for treating pegged EM currencies as quasi-USD carry exposures.
4. **Flow-asymmetry prior for A1.** "Inflows build slowly, outflows are large and sudden" — informs asymmetric thresholds in the flow-momentum sensor (faster trigger on outflow detection than inflow).

## Limitations & caveats
- **No econometrics, no clean identification.** Author repeatedly concedes causation cannot be attributed — recovery coincided with the Fed cut, a pre-Y2K electronics boom, higher palm-oil/petroleum prices, and El Niño agricultural effects, all confounded. Zero coefficients, t-stats, R², or formal event-study CARs.
- **Heavily descriptive/political-economy** (cronyism, Mahathir-Anwar politics, Renong/UEM bail-out RM2.34bn, KLSE losing RM70bn in 3 days) — rich context but not directly tradable signal.
- **2005 vintage, single episode** — pre-dates ETF-era flow data and modern high-frequency flow proxies; the offshore-market mechanism is Malaysia-specific.
- For Gravity the value is **structural/qualitative** (regime template + control-risk flag), not a parameterisable model.

## Verdict
**Supporting.** Not a quant alpha source — no estimable model, no IC/Sharpe — but a high-quality, well-documented case study of a portfolio-flow-driven equity collapse and the administrative break of the flow→price link. It earns a place as a labelled tail-regime example for the L2 detector and a concrete input to the L4 convertibility/control risk flag for the Malaysia country dossier, plus push-side (Fed) evidence for A5.

**Category:** [[Push-Pull Determinants Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Feasibility Verdict]]
