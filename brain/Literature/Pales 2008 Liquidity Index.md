---
title: "Trends in the liquidity of Hungarian financial markets — What does the MNB's new liquidity index show?"
authors: "Judit Páles; Lóránt Varga"
year: 2008
venue: "MNB Bulletin, April 2008, 44-51 (Magyar Nemzeti Bank)"
type: literature-note
category: "Country Microstructure Index"
methods: [liquidity-index-construction, bid-ask-spread, return-to-volume, normalization-aggregation]
alpha: [A4, L1, L2, L5]
markets: [HUN]
relevance: 3
pdf: "research/papers/pales_2008_liquidity_index.pdf"
tags: [gravity/lit]
---

# Páles & Varga 2008 — MNB Hungarian Liquidity Index
> **One-line:** A reproducible recipe for a single market-liquidity index across the four core HUF markets (EUR/HUF spot, USD/HUF FX-swap, govt bonds, interbank) built from 16 normalised series (bid-ask, return-to-volume, transaction size, transaction count) — the exact construction Gravity needs to build a HUN liquidity-regime gate, with the empirical result that liquidity crashes are *tightness* (bid-ask) events, not turnover events.

## Citation
Páles, J. & Varga, L. (2008). "Trends in the liquidity of Hungarian financial markets — What does the MNB's new liquidity index show?" *MNB Bulletin*, April 2008: 44-51. Magyar Nemzeti Bank.

## The question
How can a central bank construct a single, regularly-updatable index that captures the three theoretical dimensions of market liquidity (tightness, depth, resiliency) across the most systemically important Hungarian financial markets — and what did that index reveal during the 2007 sub-prime turmoil and the March-2008 Hungarian government-bond liquidity crisis?

## Method & data
Methodology paper. Builds on the BoE (Apr-2007) and ECB (Jun-2007) liquidity indices but extends them to compute *all three dimensions for every market*. Four markets: **EUR/HUF spot FX, USD/HUF (tomnext) FX-swap, secondary Hungarian government bonds, overnight interbank unsecured**. Four sub-indicators per market → 16 series:
1. **Bid-ask spread** (tightness) — firm Reuters D3000 quotes for FX; CEBI index for bonds; implied-yield loan/deposit difference for swaps; indicative Reuters for interbank.
2. **Return-to-volume ratio** (depth+resiliency) — |daily price change| / daily turnover.
3. **Average transaction size** (depth) = turnover / number of transactions.
4. **Number of transactions** (depth).
Each series oriented so higher = more liquid, then **normalised** (subtract mean, divide by st.dev. over the whole sample), aggregated by *dimension* (unweighted mean) into four sub-indices, then averaged (unweighted) into the headline index. Long-run mean = 0; >0 means above-average liquidity. Turnover/counts from MNB daily bank reports + KELER (depository) for bonds. Sample ~mid-2005 to March-2008.

## Key findings (with numbers)
- Liquidity rose steadily to **mid-2006** (foreign-investor/hedge-fund inflows, narrowing bid-ask, rising transaction size), then the trend-growth stopped; index fluctuated above its long-run mean from 2006 Q2.
- **Two stress episodes** identified: Aug-Sep 2007 (sub-prime) and **early March 2008** (domestic+international govt-bond liquidity crisis). In both, the **bid-ask-spread sub-index hit historic lows** — i.e. tightness collapsed, trading costs spiked.
- **Crashes are tightness events, not depth events:** in both episodes turnover/depth held up; the fall in liquidity was "primarily reflected in a decrease in tightness… while market turnover usually did not decline significantly." In Aug-Sep 2007 the spread widening was partly offset by *rising* transaction size and count (deepening); in March 2008 transaction count also turned down but average transaction size stayed near its historic high.
- **Hungary decoupled from core in 2007:** the MNB index's sub-prime drop was "not outstanding compared to its earlier fluctuations," whereas BoE/ECB indices fell at "unprecedented degree and speed" — domestic March-2008 stress was the bigger local shock.
- **Contagion across HUF markets:** the March-2008 bond-market freeze spilled into bid-ask widening across *all four* domestic markets (FX, swap, interbank), not just bonds.

## Mechanism
Market liquidity is multidimensional; aggregating normalised tightness/depth/resiliency proxies yields a comparable cross-market gauge. In stress, market-makers widen bid-ask to compensate for adverse-selection and inventory risk (Amihud 2002) faster than turnover falls — so the *tightness* dimension is the leading, most sensitive stress signal. Because the underlying flow into HUF assets is foreign-investor/hedge-fund driven, a sentiment shift shows up first as widening spreads across correlated domestic markets before it shows up as turnover collapse.

## -> Gravity application
- **L2 regime-detector (HUN liquidity gate):** This is a build-ready spec for a **Hungarian liquidity-regime indicator**. Gravity can reconstruct it (CEBI/bond bid-ask + EUR/HUF spot bid-ask + FX-swap implied-yield spread + interbank) and use crossings below the long-run mean to flag the illiquid regime in which detected flow has *outsized* price impact — exactly when A1 flow-momentum signals are strongest and A2/A4 mechanical flows most slippage-prone.
- **A4 mechanical flows / execution (L4):** The finding that *bid-ask*, not turnover, drives liquidity crashes tells Gravity's execution layer to gate on spread, not just volume — slippage models for HUF should key off the tightness sub-index.
- **L5 validation:** Provides the normalise-then-unweighted-average aggregation pattern Gravity can reuse to combine heterogeneous flow/price proxies into a single comparable regime score, and warns that **equal weighting** is the honest default when relative market importance can't be quantified.
- **Cross-market contagion:** March-2008 spillover across all four HUF markets supports treating HUN liquidity as a single regime variable rather than per-market.

## Limitations & caveats
- Old (2008), pre-GFC sample; **no statistical model, no predictive test** — purely descriptive index construction.
- Index is *relative* (z-scored over its own history): values are sample-dependent and not comparable across re-estimations without re-anchoring — a real hazard for live Gravity use.
- Excludes non-resident-only trades (e.g. London EUR/HUF), so it understates exactly the cross-border flow Gravity cares about; bond data via KELER does capture some non-resident turnover.
- Drops the liquidity-premium dimension (used by BoE/ECB) for cross-market comparability — so it omits the priced liquidity-risk channel.
- Unweighted averaging deliberately over-weights depth (3 of 4 sub-indicators) — a known bias.

## Verdict
**Peripheral-to-supporting.** No alpha and no backtest, but a clean, reproducible blueprint for the HUN liquidity-regime gate and a robust empirical rule (tightness leads, turnover lags) that informs both Gravity's regime detector and its execution/slippage modelling. Relevance 3 — useful infrastructure for one country, not a signal source.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Alpha Engine]] · [[Research Foundation]]
