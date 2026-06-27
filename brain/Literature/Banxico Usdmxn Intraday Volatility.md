---
title: "Around-the-Clock USD/MXN Volatility: Macroeconomic Announcement Spillovers and FX Market Intervention Mechanisms"
authors: "Wilfrido Jurado Pedroza"
year: 2021
venue: "Banco de México Working Paper No. 2021-05"
type: literature-note
category: "Country Microstructure Index"
methods: [high-frequency, ARMA-GARCH, Andersen-Bollerslev-FFF, event-study, OLS, Newey-West]
alpha: [A3, A4, L1, L2]
markets: [MEX, USA, CHN]
relevance: 4
pdf: "research/papers/banxico_usdmxn_intraday_volatility.pdf"
tags: [gravity/lit]
---

# Jurado Pedroza 2021 — Around-the-Clock USD/MXN Volatility & Announcement Spillovers
> **One-line:** On 5-minute USD/MXN data (2008–2017), the FOMC rate decision drives the biggest intraday vol jump (+337% instantaneous, +31% of daily cumulative absolute return), US Non-Farm Payrolls +311%, Chinese GDP +131%, Banxico COPOM only +145%/+7.8% — US and Chinese news dominate the peso far more than Mexican data; central-bank dollar sales cut vol ~28%.

## Citation
Jurado Pedroza, W. (2021). *Around-the-Clock USD/MXN Volatility: Macroeconomic Announcement Spillovers and FX Market Intervention Mechanisms.* Banco de México Working Paper 2021-05. JEL E5, F31, G12, G14.

## The question
(1) Characterize the *intraday* volatility process of USD/MXN at high frequency; (2) quantify which macro announcements (across 7 economies) drive intraday peso volatility and by how much; (3) test whether Mexico's FX Commission (MFXC) intervention mechanisms actually stabilized volatility.

## Method & data
- **Model:** Andersen-Bollerslev (1998) three-factor intraday volatility decomposition: interday GARCH component × intraday seasonal pattern × announcement shocks. Intraday seasonality fitted via Gallant's **Flexible Functional Form (FFF)** (Fourier order P=4) plus event dummies; two-step OLS on `2·log|x_{t,n}−µ| − log σ̂²`.
- **Interday component:** ARMA(0,1)+GARCH(1,1) on daily returns (α=0.14, β=0.84, highly persistent), QMLE.
- **Data:** **5-minute** USD/MXN spot quotes (Bloomberg), Eastern Time, **14 Jan 2008 – 8 Nov 2017** (~10 yrs; 288 intraday returns/day, peso traded 24h since CLS inclusion May 2008). **39 macro announcements** from 7 economies + Banxico's official FX-intervention dates.
- **Inference:** Newey-West robust t-stats (289 lags) for intraday autocorrelation. Announcement decay modeled with a 3rd-order polynomial forcing impact to zero after ~1 hour.

## Key findings (with numbers)
- **Announcement vol-jump ranking** (instantaneous jump / impact on daily cumulative abs return):
  - **FOMC rate decision: coef 2.18, +337.25% jump, +30.99% of daily cum. abs return** — the single biggest driver.
  - **FOMC Press Conference: 1.96, +276.67%, +31%.**
  - **US Non-Farm Payrolls: 2.09, +311.27%, +13.76%** — biggest *real-economy* release.
  - FOMC Minutes 1.34 (+147.8%); **Banxico COPOM 1.32 (+145%, only +7.84%)** — Mexico's own CB matters far less than the Fed.
  - **GDP China 1.23 (+130.57%)**, China Mfg PMI 0.76, China Services PMI 0.71, China Trade Balance 0.60 — China is a major peso driver.
  - US CPI 0.74 (+65%), US Mfg PMI 0.91 (+85%), ADP 0.82; ECB Press Conf 0.69, BoE 0.56 (smaller).
- **Mexican macro data is INSIGNIFICANT:** CPI Mexico (0.23) and GDP Mexico (−0.14) produce no significant vol jumps. Author attributes this to US economic dominance + the peso's role as an EM-risk proxy.
- **Session-open jumps:** London open +41.2% vol, Tokyo +25.9%, New York +16.8%. Day-of-week: Thursday highest (jobless claims).
- **FX intervention works (short-lived):** direct dollar sales coef −0.66 → **−28.09% volatility**; dollar auctions with minimum price −25.57%; auctions without minimum price −8.66%. All on intervention dates only.
- **Long memory:** filtered intraday absolute returns yield fractional integration **d ≈ 0.405**, consistent with other currencies — volatility is persistent/long-memory once seasonality+announcements removed.

## Mechanism
The peso is a 24-hour, ultra-liquid EM currency (≈$114bn daily turnover, 2nd-most-traded EM FX). Because it is liquid in every session and the USD is a safe haven, market participants **use the peso as a proxy hedge for global risk-on/risk-off and EM-asset news**. Therefore *global* announcements (US monetary policy, US payrolls, Chinese growth) move USD/MXN intraday volatility far more than domestic Mexican releases. Vol bursts are sharp but mean-revert within ~1 hour. Central-bank dollar supply temporarily dampens vol.

## -> Gravity application
- **Strong A3 (spillover) + L1 (flow-sensor timing) input.** This is a *precise, dated, quantified* map of WHEN the peso will move and WHY. Gravity can pre-register FOMC / NFP / Chinese-GDP timestamps and expect a deterministic intraday volatility regime — exactly the kind of event anchor L1/L2 needs to read the price consequence of cross-border repositioning.
- **The peso-as-EM-proxy result is doctrinally important for Gravity:** it confirms MXN is a *high-beta global-risk vehicle*, so a detected global-flow shock (US or China) should be traded *through* the peso even absent Mexican-specific flow. This supports A3 lead-lag designs where US/China news → MXN reaction.
- **A4 (mechanical) angle:** the central-bank intervention coefficients (dollar sales −28% vol) tell Gravity's L4 that on MFXC-intervention dates there is a known, mechanical liquidity injection — a regime to detect and *not* fight (vol-suppression), or to fade the pre-intervention vol spike.
- **Microstructure realism for L1:** 5-min bid-ask-bounce avoidance, 1-hour decay, London/NY/Tokyo open jumps, and d≈0.405 long memory are directly reusable parameters for Gravity's intraday FX flow-sensor calibration (sampling frequency, vol-state half-life).
- Concrete rule: anchor MXN signals to FOMC/NFP/China-GDP clocks; expect ~30%/14%/2% daily-cum-vol contributions; size exposure for the ~1h burst then revert.

## Limitations & caveats
- **Volatility, not direction.** The model explains absolute returns / vol magnitude, not signed peso moves — Gravity gets *when it moves and how much*, not *which way*. Direction must come from elsewhere (flow sensor).
- Mexico-specific; the "domestic data doesn't matter" result may not generalize to less-liquid Gravity countries.
- Intervention effects are short-lived (1-day max as measured) and dummies span the whole intervention day (timing of the actual intervention unknown) — endogeneity (Banxico intervenes *because* vol is high) is acknowledged but not fully resolved.
- Single FFF/announcement framework; no out-of-sample forecast evaluation, no tradable Sharpe.
- Sample ends 2017; post-2017 regime (e.g. trade-war, COVID) not covered.

## Verdict
**Core-to-supporting (high relevance).** One of the most directly actionable papers for the MXN node: it gives Gravity a quantified, dated event-clock for intraday peso volatility (US > China >> Mexico) and confirms the peso-as-global-risk-proxy thesis underpinning A3 spillover trades. It maps the *timing and magnitude* of flow consequences; pair it with a directional flow sensor to trade them.

**Category:** [[Country Microstructure Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
