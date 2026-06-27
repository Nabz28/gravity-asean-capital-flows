---
title: "Price Discovery in the U.S. Treasury Market: The Impact of Orderflow and Liquidity on the Yield Curve"
authors: "Michael W. Brandt, Kenneth A. Kavajecz"
year: 2004
venue: "Journal of Finance, 59(6), 2623-2654"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [restricted-VAR, principal-components, factor-model, signed-orderflow-regression, liquidity-conditioning]
alpha: [A1, A3, L1, L3]
markets: [USA]
relevance: 5
pdf: "research/papers/brandt_kavajecz_2004_price_discovery_treasury_orderflow.pdf"
tags: [gravity/lit]
---

# Brandt-Kavajecz 2004 — Order Flow Moves the Yield Curve (GovPX, 1992-99)
> **One-line:** On days *without* major macro news, signed Treasury order flow explains up to **26%** of day-to-day yield changes; a 1-SD imbalance moves yields ~2.5-3.3 bp, the effect is **permanent** (no next-day reversal), strongest when liquidity is low, and operates through the **level factor** of the curve.

## Citation
Brandt, M.W., & Kavajecz, K.A. (2004). *Price Discovery in the U.S. Treasury Market: The Impact of Orderflow and Liquidity on the Yield Curve.* Journal of Finance 59(6): 2623-2654.

## The question
Term-structure models treat yield-curve factors (level, slope, curvature) as exogenous stochastic processes. But *why* does the curve move day to day? Two mechanisms: (i) public information (macro releases) or (ii) aggregation of heterogeneous **private** information via price discovery — i.e. order flow. The paper asks how much of daily yield variation order flow explains **on non-announcement days**, and whether that impact is permanent (price discovery) or transitory (liquidity/inventory premium).

## Method & data
- **Data:** GovPX intraday quotes + transactions covering 5 of 6 major interdealer Treasury brokers (~2/3 of interdealer, ~45% of secondary volume), **Jan 1992–Dec 1999**. 97.0M records (89.9M quotes, 7.1M trades), 949 CUSIPs, $69.5 trillion traded. Trades signed explicitly (clean, no estimation). Supplemented with MMS macro-announcement data (CPI, PPI, payrolls, FOMC, etc.).
- **Structure:** bonds partitioned into 6 maturity buckets × 3 seasonedness (on-the-run / just-off / off-the-run) = 18 categories. Net order flow = signed trade volume summed to 2:30pm; yields averaged 2:30pm-close (disjoint windows to avoid non-synchronous contamination).
- **Model:** restricted VAR — regress yields on lagged level/slope/curvature factors (from PCA), then add demeaned-standardized net order flow. Incremental adjusted R² = fraction of *VAR-residual* variance explained by flow. Robustness: exclude 3-day windows around CPI/PPI/unemployment/FOMC; lagged-flow reversal test; common-vs-maturity-specific flow factor; on-the-run flow in off-the-run yield regressions.

## Key findings (with numbers)
- **Yields are near random walks:** factor VAR fits yield *levels* with adj-R²>98% but yield *changes* with adj-R²≈0 — leaving all daily variation for flow to explain.
- **Flow → yields:** significantly negative (buying raises prices, lowers yields). On-the-run coefficient up to **-0.0166** (a 1-SD imbalance ⇒ **-1.66 bp**). Incremental R² ranges **5-25%** across categories.
- **Aggregate (no-news) statement:** order flow explains up to **21%** of daily yield variation on non-announcement days; with the common-flow factor a 1-SD curve-wide imbalance moves yields **~2.5-2.8 bp** (≈ half the daily-change SD).
- **Low liquidity amplifies:** conditioning on *low* liquidity, a 1-SD imbalance moves yields **>3.3 bp** with adj-R² up to **26%**.
- **Operates on the LEVEL factor:** flow explains **~28%** of level-factor changes (1-SD common flow ⇒ **5.5 bp** drop in level, >½ its daily SD); slope/curvature links weak. Since ~87% of Treasury portfolio returns are parallel shifts (Jones 1991), **~¼ of Treasury returns are associated with price discovery via flow**.
- **Common > idiosyncratic:** ≥80% of the flow effect comes from the *common* (curve-wide) flow factor, not maturity-specific flow.
- **Permanent, not liquidity premium:** (1) yields react to *whole-curve* flow not just own-maturity; (2) impact concentrated in *liquid* on-the-run bonds (off-the-run yields respond to on-the-run flow, own-flow insignificant) — substitutes price-discover in the liquid leg; (3) **no next-day reversal** of flow-induced yield changes (lagged-flow coefficients mostly negative, <10% significant). All three reject the inventory/liquidity-premium alternative.
- All-days sample shows *weaker* flow R² (up to 4.5pp lower) than non-announcement days — confirming public-news days clear instantly with balanced flow.

## Mechanism
Heterogeneous private valuations (or heterogeneous interpretation of public info) are aggregated into the curve through signed trading: excess demand pushes bond prices up / yields down, and that revaluation **sticks** because it reflects information, not a temporary inventory imbalance to be unwound. Price discovery happens in the most liquid (on-the-run) instruments and propagates to substitutes.

## -> Gravity application
This is the **bond-market analogue of the FX order-flow law** and a key L1/L3 input for Gravity's *rates* leg. It establishes that signed flow into a sovereign bond market is a *permanent* price mover concentrated in the **level** factor — exactly the price consequence Gravity wants to trade when it detects foreign portfolio flow into a country's bonds.
- **A1 flow-momentum (rates):** when Gravity's flow-sensor detects net foreign buying of a sovereign's bonds, the tradable consequence is a parallel *down-shift* in yields (~1.5-2.8 bp per 1-SD curve-wide imbalance, permanent) — trade the level, not slope/curvature.
- **L2 regime-detector:** the **low-liquidity amplification** (impact and R² both rise when liquidity is low) is a direct conviction-scaling rule — Gravity should up-weight detected flow signals in illiquid/stressed regimes.
- **L1 design:** use the **common (curve-wide) flow factor**, not maturity-by-maturity flow — most of the signal is in the aggregate, and on-the-run flow leads the whole curve.
- **A3 lead-lag/spillover:** on-the-run flow leads off-the-run yields → a within-market lead-lag template portable to cross-country bond spillovers.

## Limitations & caveats
- US Treasuries only (1992-99); Gravity's universe is EM sovereigns where foreign participation, liquidity tiers, and FX risk differ markedly — magnitudes will not transfer cleanly.
- Interdealer (GovPX) flow, missing Cantor Fitzgerald → sparse 30-year data; no customer-segment identity.
- Pre-electronic-platform-dominance era; structural-break risk for modern application.
- Contemporaneous in-sample R²; the paper does not claim out-of-sample yield predictability from flow.

## Verdict
**Core.** Together with Berger 2006 (FX) and Evans-Lyons, this is the canonical evidence that **signed order flow permanently moves sovereign asset prices and does so most in the liquid, aggregate dimension** — the exact mechanism Gravity monetizes in the bond leg, plus a ready-made liquidity-regime conviction rule.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
