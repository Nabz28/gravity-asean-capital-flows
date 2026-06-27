---
title: "The Dynamics of Foreign Portfolio Inflows and Equity Returns in India"
authors: "Amita Batra"
year: 2003
venue: "Indian Council for Research on International Economic Relations (ICRIER), Working Paper No. 109"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [OLS, bivariate-VAR, impulse-response, Granger-causality, LSV-herding, Wermers-herding, event-study]
alpha: [A1, A3, L1, L3, L5]
markets: [IND]
relevance: 4
pdf: "research/papers/icrier_wp109_fpi_equity_dynamics.pdf"
tags: [gravity/lit]
---

# Batra 2003 — FII Positive-Feedback Trading & Herding in India
> **One-line:** Daily 2000-2002 FII trade-imbalance loads +3.49 (t=6.82) on *lagged* daily Sensex return but ~0 on monthly returns, LSV herding = 9.41% daily / 14.72% monthly (rising to heavy sell-side herding in the East-Asian-crisis sub-period), yet event-study abnormal returns show **no persistent price impact** — FIIs are day-horizon momentum/return-chasers that herd but do not destabilize.

## Citation
Batra, A. (2003). "The Dynamics of Foreign Portfolio Inflows and Equity Returns in India." ICRIER Working Paper No. 109, September 2003.

## The question
Do FIIs in India (i) engage in **positive-feedback / momentum trading** (flow chases recent returns), (ii) **herd** (correlated trading on one side of the market), and (iii) **destabilize** equity prices? At what horizon — daily vs monthly?

## Method & data
- **Data:** SEBI aggregate FII equity purchases & sales. **Daily** Jan-2000→Dec-2002 (data-constrained); **monthly** Jan-1994→Dec-2002 (longer horizon + sub-samples). Returns = log-difference of BSE Sensex. Dependent var TRIM = normalized trade imbalance (excess buys / total FII trade); also UTRIM = unexpected (residual) imbalance.
- **Theory:** Brennan-Cao (1997) international-portfolio model — flows are a linear function of recent returns when domestic investors have a *cumulative* information advantage (predicts positive γ).
- **Methods:** (1) Positive feedback — Granger causality (returns→flows confirmed, one-way), unit-root ADF/PP, **OLS** TRIM = γ·R_{t-1}, plus **bivariate VAR** with impulse-response. (2) Herding — **LSV (1992)** measure HM = |p(t)−E[p]| − E|p(t)−E[p]| and **Wermers (1999)** conditional buy/sell herding (BHM/SHM). (3) Destabilizing — **event study** of abnormal returns (constant-mean model) from −5 to +5 days around largest buy/sell imbalance days.

## Key findings (with numbers)
- **Positive feedback (daily, Table V.1):** TRIM on R(−1) = **3.49, t=6.82 (sig 0.5%)**; contemporaneous R and R(+1) insignificant (0.53, t=1.01; 0.94, t=1.77). UTRIM on R(−1) = 3.62, t=7.28 — **returns predict flows beyond past flows**.
- **Monthly (Table V.2):** R(−1) coefficients are insignificant in full sample and both sub-periods (e.g. 0.67, t=0.64) → **no monthly positive feedback**. Trading horizon of FIIs is ~a day, not a month.
- **VAR / IRF:** TRIM response to a one-S.E. shock in lagged daily return is sharp, significant, but **short-lived** (decays within days); monthly IRF insignificant.
- **Herding (Table V.3):** LSV HM = **9.41% daily**, **14.72% monthly** (both > Kim-Wei Korea & Bonser-Neal Indonesia pre-crisis). Conditional: daily BHM 9.04 / SHM 9.82; monthly BHM 14.31 / SHM 15.16. **East-Asian-crisis sub-period** shows distinct **heavy sell-side herding** (BHM collapses 22.6→6.79 vs SHM 26.5→20.97 from pre-period to crisis).
- **Destabilizing?** Event study: buy imbalances *follow* positive returns but price increase does **not** persist post-purchase; abnormal returns where price-rise persists are insignificantly different from zero → **no persistent destabilizing price impact**. Press claim "flows drive returns" rejected for India.

## Mechanism
Domestic residents have superior *daily* information; FIIs infer it from price moves and pile in the next day (Brennan-Cao). The momentum is real but informationally driven and short-lived, so it corrects rather than compounds — hence herding without destabilization. Sell-side herding intensifies in regional crisis (contagion / liquidity dry-up makes same-side trading the default).

## -> Gravity application
Foundational evidence for **A1 (flow-momentum)** and **A3 (lead-lag)** at the IND node, and a methods toolkit for **L5 validation**. (1) The **horizon result is a design constraint:** FII momentum is a *daily* phenomenon that dies in days and vanishes monthly — Gravity's flow-momentum signal for equity-FII must run at daily (not monthly) frequency or it will find nothing. (2) **Returns Granger-cause flows one-way** → license to use realized returns as a *detector* of imminent flow (A1) while never forecasting flow from flow. (3) The **LSV/Wermers herding measures** are a ready-made L2/L5 instrument: rising herding (esp. crisis-time sell-side herding, BHM collapse) is a regime flag and a crowding/reversal-risk gauge for L4 sizing. (4) The **event-study abnormal-return template** (−5..+5 around extreme imbalance days) is exactly the validation harness for "did detected flow move price?" — reuse it to confirm the *price consequence* Gravity trades on actually exists in each market.

## Limitations & caveats
- **Old & short daily window** (2000-2002, 3 years) — predates HFT, modern EM index flows; magnitudes may not carry to today's India.
- Aggregate market-index level only (Sensex), no stock cross-section — informs A1/A3, not A2 cross-sectional selection (LSV herding here is index-level, a coarsening of the original firm-level measure, as the author notes).
- "No destabilization" rests on a constant-mean event study with one event tabulated; limited statistical power for tail episodes.
- Equity FII only; no debt, no FX channel.

## Verdict
**Core (supporting)** — the canonical, careful India study establishing daily positive-feedback momentum, quantified herding, and (importantly) *no* persistent price-destabilization — together they justify A1's existence, fix its frequency, and hand Gravity reusable herding + event-study validation tools. Dated data is the main caveat.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
