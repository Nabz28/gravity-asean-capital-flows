---
title: "Managing Capital Flows: The Case of the Republic of Korea"
authors: "Soyoung Kim, Doo Yong Yang"
year: 2008
venue: "ADB Institute Discussion Paper No. 88"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [structural-VAR, Cholesky-identification, Bayesian-inference, variance-decomposition, impulse-response]
alpha: [A1, L1, L3]
markets: [KOR, USA]
relevance: 4
pdf: "research/papers/kim_managing_capital_flows_korea.pdf"
tags: [gravity/lit]
---

# Kim & Yang 2008 — Capital Inflows → Korean Asset Prices (VAR)

> **One-line:** A portfolio-inflow shock of ~2.5% of trend GDP raises KOSPI ~3% on impact (and KOSDAQ ~4%) and the effect persists ~1 year, but FX-rate response is tiny (~0.25%, often insignificant) because the central bank diverts the flow into reserves — the price consequence shows up in equities, not the won.

## Citation
Kim, Soyoung, and Doo Yong Yang. 2008. *Managing Capital Flows: The Case of Korea.* ADBI Discussion Paper 88. Tokyo: Asian Development Bank Institute. JEL: F32, F21, G12.

## The question
Do surges in foreign capital inflows — specifically the post-1997 portfolio-inflow surge — *causally* push up Korean asset prices (equities, land, FX), and through which channel? And which policy levers can absorb the price consequence? The paper is explicitly a flow→price transmission study for a single small open economy that opened its capital account after the Asian crisis.

## Method & data
- **Model**: Reduced-form VAR identified via recursive (Cholesky) zero restrictions on contemporaneous structural parameters (Sims 1980). Bayesian inference with 90% probability bands; stated to be robust to non-stationarity (Sims 1988; Sims & Uhlig 1991). Constant + 3 lags.
- **Sample**: **Korea, monthly, Jan 1999 – Sep 2007** (pre-1999 deliberately excluded — different post-crisis behavioral regime). N ≈ 105 months.
- **Basic ordering**: `{Y, P, R, CAP_OUT, CAP_IN, X}` where Y=industrial production (log), P=CPI (log), R=call rate, CAP measured as ratio to trend GDP, and **X** rotated across KOSPI200, KOSPI, KOSDAQ, won-USD/JPY/EUR rates, NEER, REER, apartment/housing prices, FX reserves, MB, M1, M2. Control variables are ordered contemporaneously exogenous to inflows; inflows are contemporaneously exogenous to X (justified by end-of-period construction of X vs flow-during-period for CAP). **FDI is excluded** from the flow measures (different dynamics).
- **Determinants model**: `{Y*, R*, Y, P, R, CAP_IN, SP}` with US variables proxying world Y*, R*; used to push/pull-decompose inflow variance.

## Key findings (with numbers)
- **Shock size**: a typical capital-inflow shock ≈ **4% of trend GDP** on impact; a portfolio-inflow shock ≈ **2.5%**. Both mean-revert fast; portfolio is more persistent.
- **Equities (the live signal)**: capital-inflow shock raises **KOSPI ~2%** on impact, portfolio-inflow shock **~3%**; **KOSDAQ ~2.5% / ~4%** respectively. KOSPI reverts to baseline **~4 months** after a capital shock but **~1 year** after a portfolio shock — i.e. *portfolio flow leaves a tradeable, multi-month price footprint.*
- **Real estate**: housing/apartment responses are small (**<5%**) and **insignificant** (90% bands include zero) — partly attributed to active housing regulation.
- **FX rate (muted)**: NEER/REER appreciate only **~0.25%** on impact and is **marginally significant at best** (portfolio case: bands span zero). Won-USD effect "very small and insignificant."
- **Reserves (the offset)**: FX reserves rise **~0.35% → ~0.5%** within 2–3 months (capital shock) and **~0.2% → ~0.5%** (portfolio shock). Money aggregates (MB, M1, M2) do **not** rise significantly → near-complete sterilization absorbs the flow.
- **Variance decomposition (Table 2)**: own `CAP_IN` shock explains **65.9% → 56.0%** of inflow variance over 6→48 months. Push factors (world Y*, P*) jointly ~10%; pull factors larger (domestic output ~10% for capital inflows; **stock-price shocks ~10%** for portfolio inflows). No single dominant external driver.
- **Stylized facts**: foreign equity = **35.2% of Korean market cap in 2006** vs foreign bond holdings just **0.59%**. Coefficient of variation: **FDI 1.45, equity 4.44, debt 2.04, bank loans 5.60** — formal "hot vs cold money" ranking. Portfolio = up to 80% of private inflows post-crisis.

## Mechanism
Three channels: (1) **direct demand** — foreign equity buying inflates stock prices, then spills to bonds/real estate as expected equity returns fall; (2) **liquidity** — inflows force FX intervention → reserve accumulation → money supply (only partial sterilization leaks into asset prices); (3) **macro boom** — lower world rates and capital inflows fuel consumption/investment. In Korea the *managed-float + heavy sterilization* configuration channels the shock into **equities and reserves rather than the exchange rate** — the FX appreciation is "hidden" inside the reserve build.

## -> Gravity application
This is a clean **L1 flow-sensor + A1 flow-momentum** validation for an EM equity market.
- **A1 flow-momentum, concretely**: portfolio inflows leave a ~3% KOSPI price footprint that persists ~1 year — that is exactly the *price-consequence-of-detected-flow* Gravity trades. Once L1 detects a Korean equity inflow surge, the engine can ride the equity drift over a multi-month horizon (the capital-shock 4-month vs portfolio-shock 12-month asymmetry is a usable holding-period prior).
- **L3 signal asymmetry across asset classes**: equities respond strongly and persistently; FX and real estate do **not** in a managed-float/sterilizing regime. So for KOR the engine should weight the *equity* leg of a detected inflow, and **down-weight or suppress an FX-appreciation trade** — the won response is intercepted by BOK reserve accumulation. The reserve series itself becomes a confounder/regime flag (L2): rising reserves = intervention regime = muted FX pass-through.
- **L2 regime-detector input**: the "hot/cold" CoV ranking (FDI 1.45 → bank loans 5.60) tells Gravity which flow components carry the tradeable, reversible signal (portfolio/bank) vs the inert one (FDI) — filter FDI out of the flow sensor, as the authors do.
- **Detect-don't-forecast discipline**: the own-shock dominance (~56–66% of inflow variance is unexplained by push/pull factors) is a feature, not a bug — it confirms inflows are largely *unpredictable* from macro fundamentals, so Gravity is right to *detect realized flow* rather than forecast it from push/pull regressions.

## Limitations & caveats
- **2008 vintage, single country, pre-GFC sample** (ends Sep 2007) — no global-crisis stress, no post-2010 EM cycle, no QE-era spillovers.
- **Monthly frequency** — too coarse for the intraday/weekly flow-detection Gravity ultimately wants; gives the *shape* of the response, not a tradeable lag structure.
- **Recursive Cholesky identification** is a strong assumption; the contemporaneous-exogeneity ordering of inflows vs X is defended by end-of-period timing but the authors themselves flag possible simultaneity between domestic variables and inflows as "future study."
- **Wide probability bands** on FX and real-estate responses — many "effects" are statistically insignificant; only the equity result is robust.
- Reduced-form magnitudes are regime-specific to Korea's managed float + sterilization; not directly portable to free-floaters without re-estimation.

## Verdict
**Supporting.** Not a trading-strategy paper, but a high-quality causal confirmation of the Gravity premise for an EM equity market: detected portfolio inflows produce a sizeable, persistent (~1yr) equity price consequence while the FX leg is absorbed by intervention. It pins down *which asset class to trade* (equities), *which flows to filter* (drop FDI), and *which regime mutes the FX trade* (sterilizing managed float) — directly shaping the KOR node of the engine. Relevance 4 (not 5 only because frequency is monthly and it is a single-country reduced-form study, not a backtested signal).

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
