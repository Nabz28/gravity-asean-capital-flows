---
title: "An anatomy of the 2022 gilt market crisis"
authors: "Gabor Pinter"
year: 2023
venue: "Bank of England Staff Working Paper No. 1,019 (March 2023)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [transaction-level-microstructure, panel-regression, two-way-clustered-FE, cross-sectional-price-impact, event-study]
alpha: [L1, A1, A3, A4]
markets: [GBR]
relevance: 5
pdf: "research/papers/boe_2023_gilt_crisis_anatomy.pdf"
tags: [gravity/lit]
---

# Pinter 2023 — Anatomy of the 2022 Gilt Market Crisis
> **One-line:** Using near-universe trade-level data (MIFID II + EMIR swaps + SMMD repo) on the Sep-Oct 2022 gilt crisis, **£36bn of forced LDI-PI gilt sales** (3 firms = 70%+ of it) moved prices with a measured impact of **~2.8% per £1bn** of sector orderflow (**~6% per £1bn** for the top-3 sellers), with **pre-crisis linker-repo exposure** the dominant predictor of who sold (1% more linker-repo → 0.47-0.49% more gilt sales) — i.e. a clean, identified mechanical-deleveraging flow-to-price experiment.

## Citation
Pinter, G. (2023). *An anatomy of the 2022 gilt market crisis.* Bank of England Staff Working Paper No. 1,019. JEL G11, G12, G14, D83, D84. Sample: 30 Aug – 28 Oct 2022, ~1,500 firms.

## The question
Quantify market liquidity, investor behaviour and price dynamics during the September–October 2022 gilt market disruption. Specifically: (1) how did the swap and repo positions of liability-driven-investment / pension / insurance (LDI-PI) firms *before* the crisis determine the scale of their forced gilt liquidations? (2) Which segment of the gilt market (bond type, maturity, trade size, client, dealer) bore the illiquidity, and did it spill over from the LDI-PI sector to others? (3) Did hedge funds provide liquidity, and were they paid for it?

## Method & data
- **Granular transaction-level microstructure study** merging three near-universe datasets by Legal Entity Identifier (LEI): **MIFID II** (gilt trades, both counterparties identified, FCA-sourced), **EMIR TR** (SONIA OIS + RPI inflation swaps, 5 snapshots), and **SMMD** (gilt repo, daily transaction-level, BoE proprietary). ~1,500 firms consolidated to parent level; sectors = LDI-PI, hedge funds, asset managers, "other", and GEMM dealers.
- **Price-impact identification:** panel regression `r_{j,t} = β·Flow_{j,t} + δ_t + α_j + ε`, with day FE (absorbs market-wide moves) and bond FE, two-way clustered SEs at bond and day level → identified off *cross-bond* variation in returns vs LDI-PI orderflow.
- **Forced-selling identification:** cross-sectional regression of crisis gilt sales (23 Sep–14 Oct) on pre-crisis (22 Sep) OIS, linker-repo and conventional-repo exposures, log-transformed (≈% interpretation), winsorised 1-99%, on 58 matched net-seller firms.
- **Transaction costs:** `Cost_v = [ln P*_v − ln P̄]·(buy/sell flag)·10,000` in bps vs hourly Datastream benchmark; dummies for outbreak (23-27 Sep), crisis (28 Sep-14 Oct), post (17-28 Oct) with bond + client-dealer FE.
- **Price dispersion** decomposed into within-dealer and cross-dealer components; **hedge-fund returns** measured as 3-/6-day-ahead trade-level performance.

## Key findings (with numbers)
- **Total forced selling:** LDI-PI net sales of **£36bn+** (23 Sep–14 Oct); larger in index-linked gilts (linkers, only ~¼ of market) and uniform across linker maturities, whereas nominal selling was smaller and only in >10yr bonds. By 28 Oct cumulative orderflow was **−£6bn nominal vs −£18bn linkers**. (vs COVID-19 March-2020: this episode was **2-3× bigger** and concentrated in linkers, not nominals.)
- **Extreme concentration:** **3 firms = >70%** of LDI-PI gilt sales to dealers (>75% in linkers, <60% in nominals). The big-3 alone sold ~£30bn.
- **Price impact (the tradable):** £1bn of LDI-PI orderflow → **~2.8%** price move on the bond; £1bn of *top-3-seller* orderflow → **~6%**. Robust to standardised and volume-scaled flow measures; impact is *weaker* when flow is computed against all firms vs GEMMs only (dealers price gilts).
- **Who sold = pre-crisis leverage:** a 1% rise in 22-Sep OIS exposure → 0.52% more gilt sales, but this becomes insignificant once repo is added; **linker-repo exposure dominates**: 1% more pre-crisis linker-repo → **0.47-0.49%** more crisis sales (conventional-repo ≈0.30%). Scatter R²: linker-repo 0.56 vs OIS 0.17; slope −1.17 vs −0.52.
- **Positioning (22 Sep):** LDI-PI were largest OIS fixed-receiver (**£185bn** rate exposure), largest gilt-repo net borrower (**£135bn**, of which ~£95bn linker-repo / £40bn nominal-repo), and net inflation-swap receiver (£62bn). OIS contract value dropped ~£8bn in 23-27 Sep; total repo exposure cut ~£33bn by 14 Oct (matching the £36bn gilt sales).
- **Yields:** medium/long nominal yields rose **>100bps in days** (20yr >5% on 12 Oct); variation concentrated in >20yr (5y-1y spread barely moved), mirroring where LDI-PI sold.
- **Transaction costs soared & spilled over:** nominal-bond costs +6-7bps at outbreak; linker costs +14-16bps in crisis (LDI-PI linker trades +17-19bps). Costs rose *more* for **non-LDI-PI clients** and at **smaller dealers** (12bps vs 7bps at large dealers) — illiquidity contagion. The cross-client "size discount" steepened **~5.5×**; size penalty doubled.
- **Price dispersion** more than doubled within days; **cross-dealer component stayed elevated** throughout (intermediation frictions).
- **Hedge funds were paid to provide liquidity:** ran contrarian (bought as yields rose), earned **~80% unweighted / ~30% size-weighted cumulative 6-day return** over the sample, plus windfall gains on OIS floating-leg vs LDI-PI. Their provision was modest in scale (timed for return, not constrained).
- BoE intervention totalled ~£20bn purchases; fresh gilt supply of >£12bn hit during the crisis.

## Mechanism
A textbook **funding-liquidity → market-liquidity → fire-sale spiral** (Brunnermeier-Pedersen). An exogenous fiscal shock (the 23 Sep "Growth Plan") spiked long yields; LDI-PI funds' leveraged repo/swap positions generated mark-to-market losses and collateral/variation-margin calls; unable to source capital fast enough (pooled-fund collective-action and operational frictions), they were **mechanically forced to liquidate gilts** — disproportionately the index-linked gilts where they are the natural/only buyer. Because dealers' balance-sheet intermediation capacity is constrained and the LDI-PI market is concentrated in 3 firms, this one-way forced flow had outsized, *measurable* price impact (preferred-habitat / price-pressure à la Vayanos-Vila, Greenwood-Vayanos) and the illiquidity spilled across bonds, clients and dealers. Hedge funds with slack balance sheets absorbed some flow contrarian-style and were compensated.

## -> Gravity application
- **L1 flow-sensor (core template):** this is the *gold-standard ground truth* for what Gravity's flow sensor is trying to approximate from market data. It proves that signed sector orderflow in a sovereign-bond market is (a) measurable, (b) concentrated in a few actors, and (c) price-relevant. Where Gravity lacks LEI-level data, this paper tells us *what proxies to build*: repo/margin-implied selling pressure, ETF/linker price dislocation, and the foreign/leveraged-holder share.
- **A4 mechanical/index & deleveraging flows (primary use):** the headline result — **pre-crisis leverage (especially linker-repo exposure) predicts forced selling**, and that selling has ~2.8-6% per £1bn price impact — is *exactly* the A4 alpha thesis. Gravity should track aggregate leverage/margin build-up in a country's bond market (repo outstanding, margin posted, fund leverage) as a **conditioning state**: when a yield shock hits a high-leverage configuration, forced-flow price impact is large and *directional* (sell long-dated, sell linkers). Detect the flow (margin calls + completed sales), trade the price (long-end cheapening, breakeven moves), then the reversal after backstop intervention.
- **A1 flow-momentum:** the orderflow→yield mirroring (long-maturity term spread tracks LDI-PI selling intraday and reverts post-intervention) is a clean A1 persistence-and-reversal pattern. The ~£36bn flow played out over ~3 weeks — a horizon Gravity can ride.
- **A3 lead-lag/spillover (regime layer, L2):** illiquidity spilled from linkers → nominals → other clients → smaller dealers, and gilt stress jumped to the **2yr swap (→6%) and mortgage market (~40% of deals pulled)**. Gravity's L2 regime-detector should treat a core-market (sovereign) liquidity break as a contagion trigger that widens transaction-cost and dispersion measures system-wide — a "risk-switch" flag for A5.
- **L4/execution caveat:** the impact is largest against GEMMs and for large trades at small dealers — Gravity's execution layer must model that *its own* flow in a stressed sovereign market is expensive and that price dispersion across dealers is exploitable (best-execution / cross-dealer arbitrage during stress).

## Limitations & caveats
- **Single event, ~2 months, one country (UK).** External validity to EM sovereign markets (Gravity's main universe) is by analogy only; the price-impact magnitudes are crisis-specific and not a steady-state elasticity.
- **Limited time-series variation** — the author repeatedly flags that the clean identification comes from *cross-bond* variation; the time-series price-pressure evidence is "suggestive". The 2.8-6%/£1bn impact is a crisis estimate, explicitly *not* validated outside the stress window.
- **Reverse-causality / anticipation** largely ruled out (positive pre-crisis orderflow), but the fiscal shock itself is the exogenous driver — Gravity cannot forecast that, only detect the consequent flow (consistent with the "detect, never forecast" rule).
- **No tradable backtest, no Sharpe/IC** — it's an anatomy, not a strategy paper. Data (LEI-level repo/swap/gilt) is non-replicable outside the BoE/FCA.
- LDI structure (DB pensions, GBP linkers, repo-financed hedging) is UK-specific; the *mechanism* generalises, the *instruments* do not.

## Verdict
**Core.** This is one of the highest-quality identified flow-to-price studies in the whole library and a foundational reference for Gravity's L1 sensor + A4 mechanical-flow alpha. It demonstrates, with near-universe data, that concentrated forced flow in a sovereign market has large, measurable, directional price impact predicted by pre-crisis leverage — the central premise of "detect the flow, trade the price consequence." Pair with the policy/mechanism framing in [[Wilkins 2024 Ldi Crisis Lessons]] and the inelastic-markets price-impact theory in [[Gabaix Koijen Inelastic Markets Hypothesis]].

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]]
