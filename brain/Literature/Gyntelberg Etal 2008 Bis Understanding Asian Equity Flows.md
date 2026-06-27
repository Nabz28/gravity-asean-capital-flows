---
title: "Understanding Asian equity flows, market returns and exchange rates"
authors: "Chayawadee Chai-Anant, Corrinne Ho"
year: 2008
venue: "BIS Working Papers No 245"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [Granger-causality, panel-VAR, impulse-response, event-study, joint-probability]
alpha: [A1, A3, L1, L2]
markets: [IND, IDN, KOR, PHL, TWN, THA]
relevance: 5
pdf: "research/papers/gyntelberg_etal_2008_bis_understanding_asian_equity_flows.pdf"
tags: [gravity/lit]
---

# Chai-Anant & Ho 2008 — Asian Equity Flows, Returns & FX

> **One-line:** Daily foreign net equity purchases *chase* yesterday's local return AND lead next-day FX: a +1pp scaled net-purchase shock → +0.59% next-day currency appreciation in Korea/Taiwan — the cleanest empirical proof that *detecting* equity flow predicts the near-term price consequence.

## Citation
Chai-Anant, C. & Ho, C. (2008). *Understanding Asian equity flows, market returns and exchange rates.* BIS Working Papers No 245, Bank for International Settlements. (Manifest filename mis-attributes to "Gyntelberg".)

## The question
Three linked questions on daily foreign-investor equity transactions in emerging Asia (1999–2006): (1) How do net equity purchases relate to local market returns — do foreigners chase returns and/or move them (positive feedback)? (2) Are exchange-rate changes a *driver* or a *consequence* of equity flows? (3) Do foreigners treat Asian markets as one bloc — flocking in/out simultaneously (cross-market co-movement)?

## Method & data
- **Data:** Daily foreign-investor net equity purchases for 6 markets — India, Indonesia, Korea, Philippines, Taiwan, Thailand. Source: CEIC (IN, ID, TW, TH) + Korea/Philippine Stock Exchanges direct. Returns from Datastream; spot FX from CEIC. Sample 1 Jan 1999 – 29 Dec 2006; common-calendar cross-market sample = 1,599 daily obs.
- **Net purchases are "scaled"** (normalized by market cap) so coefficients are comparable across markets.
- **Methods:** (a) Granger-causality (AIC lag selection); (b) 2-var VAR (net purchases, total return) and 3-var VAR (net purchases, local return, currency return), Cholesky-ordered with net purchases first (flows can hit returns contemporaneously; returns hit flows only with a lag); (c) impulse responses to 1-SD shocks; (d) cross-market correlations + joint/conditional probabilities of simultaneous in/outflows; (e) 4 event studies.

## Key findings (with numbers)
- **Return-chasing:** date-*t* net purchases significantly positively associated with date *t-1* total return in all 6 markets. Currency return adds little: significant for net purchases only in India.
- **Positive feedback:** date-*t* return positively associated with *t-1* net purchases in all markets except Indonesia, significant in **India, Korea, Taiwan**. So yesterday's return → today's buying → tomorrow's return, same sign.
- **Contemporaneous price impact (Table A, market-return eq, date-*t* net-purchase coef):** India 3.42*, Indonesia 0.78*, Korea **16.88\*\***, Philippines 2.12**, Taiwan **12.65\*\***, Thailand **20.35\*\*** — large and significant in all 6.
- **Flow → FX:** in the 3-var VAR, *t-1* net purchases have positive significant coefficients in the FX equation for **India, Korea, Taiwan**. Magnitude: a +1pp scaled-net-purchase shock ≈ **+0.59% next-day appreciation** (KR/TW, the largest). But typical daily net purchases are only ~0.036% of market cap, so the real-world daily FX impact is small — partly muted by official FX intervention.
- **Push factors:** adding MSCI World, MSCI EM, and VIX to the flow equation raises adjusted R². MSCI World/EM returns have **positive** *t-1* coefficients (wealth effect); VIX has a **negative** *t-1* coefficient (risk-off discourages Asian inflows). None significant in Indonesia/Philippines (domestic-dominated).
- **Cross-market co-movement:** net-flow correlations positive in nearly all pairs; strongest **Korea–Taiwan, Taiwan–Thailand, Korea–Thailand**. Out of 1,599 days, **844 (53%)** had ≥4 markets with simultaneous inflows, **431 (27%)** with ≥4 outflows. All-six simultaneous inflow days = **129** (vs ~25 expected under independence); all-six outflow days = 54. Inflows are a *regional* phenomenon; outflows more idiosyncratic.
- **Event studies (dates):** (i) 11 Sep 2001 — foreigners bargain-hunted *into* Asia 13 Sep while locals sold (relationship breaks, stabilizing). (ii) Thai coup 19 Sep 2006 — minimal regional impact; foreigners net-bought THB197m of Thai stock on re-open despite −1.1% return. (iii) **Thai capital controls 18–19 Dec 2006** — SET −16% in one day, **US$703m** one-day foreign net sale (0.6% of market cap, largest ever); brief contagion to KR/IN/TW; controls revoked same evening. (iv) **May–Jun 2006 sell-off** — US$10bn net outflow over 11 days (12–26 May) + US$4.6bn over 8 days (6–15 Jun); synchronized onset 12 May (VIX >1 SD above 3-mo MA), staggered unwind.

## Mechanism
Foreigners are less informed than locals about domestic fundamentals (Brennan–Cao), so they extrapolate recent returns → return-chasing. As "big fish in small ponds," their equity purchases require FX conversion, mechanically pushing the local currency — or proxy currency-expectation/sentiment shifts. Common push factors (global risk appetite via VIX, global equity wealth via MSCI) synchronize inflows region-wide; idiosyncratic local shocks drive selective exits.

## -> Gravity application
This is a **template paper for A1 (flow-momentum) and L1/L2** on EM-Asia (includes Indonesia, the home market). Concretely:
- **L1 flow-sensor validation:** confirms daily foreign net-equity-purchase data (CEIC, exchange feeds) is the right primitive — and that it carries signal. Gravity's flow sensor should ingest the same CEIC daily foreign-buy/sell series.
- **A1 signal:** the positive-feedback result (flow → same-sign next-day return, significant in KR/TW/IN) is exactly the *price consequence of detected flow* Gravity trades — strongest in Korea/Taiwan, weak in Indonesia/Philippines. Calibrate signal weights by market liquidity: down-weight or skip ID/PH.
- **Flow→FX leg (A1 on the currency):** detected equity inflow → next-day appreciation lets Gravity express the same flow signal in FX as well as equity. Magnitude is small per day, so this is a high-frequency, low-per-trade-edge leg.
- **A3/L2 regime + cross-market:** the "inflows regional, outflows idiosyncratic" asymmetry tells the regime detector to treat a *coincident* multi-market inflow as a high-conviction regional risk-on signal, but a single-market outflow as local noise — don't symmetrically fire risk-off. VIX↓ and MSCI-World↑ as push-factor gates for the EM-Asia bloc.

## Limitations & caveats
- Daily horizon only — FX-impact magnitude is tiny (≈0.036% of cap typical) and likely intervention-muted; not necessarily monetizable net of costs.
- Relationships are weak/absent in Indonesia & Philippines (low foreign participation) — exactly the smaller markets where Gravity might want edge.
- Cholesky identification imposes ordering (flows→returns contemporaneously); results are ordering-sensitive for contemporaneous effects.
- Sample is a mostly-bull post-crisis era (1999–2006); event studies show average relationships *break* in stress (9/11), so the A1 signal is regime-dependent.
- "Net purchases" is exchange-reported foreign activity, a proxy for true cross-border flow; FX order-flow link is assumed, not measured.

## Verdict
**Core.** Directly validates Gravity's founding premise — detected foreign equity flow predicts the near-term return and FX consequence — on EM-Asia including Indonesia, with concrete daily-data sourcing, magnitudes, and a usable regime asymmetry (inflows regional / outflows idiosyncratic).

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
