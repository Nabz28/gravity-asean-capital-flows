---
title: "The bond market impact of the South African Reserve Bank bond purchase programme"
authors: "Roy Havemann, Henk Janse van Vuuren, Daan Steenkamp, Rossouw van Jaarsveld"
year: 2022
venue: "SARB Working Paper Series WP/22/03"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [event-study, MCSGARCH, DCC-GARCH, counterfactual-forecast, intraday-microstructure, yield-curve-by-counterparty]
alpha: [A1, A3, A4, L1, L2, L4]
markets: [ZAF, USA]
relevance: 5
pdf: "research/papers/sarb_2022_wp2203_downgrade_bondmarket.pdf"
tags: [gravity/lit]
---

# Havemann et al. 2022 — SARB Bond-Purchase Impact (trade-by-trade)
> **One-line:** During the March 2020 capital-flow reversal the SA bond market literally BIFURCATED — foreign sellers transacted at yields ~100bps above domestic counterparties on 24 March (law of one price broke) — and using >1m trades + bond-specific GARCH counterfactuals, the SARB QE *announcement* cut 10Y yields ~50–87bps while the Fed's 23 March announcement was itself a major stabiliser of SA bonds.

## Citation
Havemann, R., Janse van Vuuren, H., Steenkamp, D. & van Jaarsveld, R. (2022). *The bond market impact of the South African Reserve Bank bond purchase programme*. SARB Working Paper WP/22/03, 9 March 2022.

## The question
What was the high-frequency (intraday + daily) impact of the SARB's unanticipated 25 March 2020 bond-purchase programme on SA government bond LIQUIDITY (bid-ask spreads), YIELDS, and pricing VOLATILITY — separating (i) the announcement, (ii) the actual purchases, and (iii) the spillover of the US Federal Reserve's own programme onto SA bonds? Did purchase size relative to bond-specific liquidity matter?

## Method & data
- **Data:** a unique universe of **>1 million fixed-coupon bond trades + quotes**, 1 Jan 2020 – 30 May 2021, from the JSE (which clears OTC SA bond trades). Each trade coded by counterparty: ForeignBuy / ForeignSell / DomesticTrade (foreign-foreign trades excluded as bilateral). Plus exact SARB purchase ticket timings (confidential, redacted), Bloomberg intraday bid-ask + mid-yields for 12 sovereign bonds (labelled A–L, short→long maturity, ~2 to >25yr).
- **Identification:** the 25 March 2020 announcement is a CLEAN policy surprise (no prior SARB QE, no telegraphing) — solving the usual QE-anticipation identification problem.
- **Method:** event study built on a **GARCH-family counterfactual**. Intraday MCSGARCH (Engle-Sokalska 2012 / Ghalanos 2014) decomposing variance into daily × diurnal × stochastic at 10-minute intervals; **DCC-GARCH** for cross-maturity purchase spillovers; bond-SPECIFIC model selection by lowest out-of-sample forecast error over Jan–Feb 2020 (not goodness-of-fit). Abnormal yield AY = actual − counterfactual, standardised by forecast-error-corrected SD for t-tests. Yield curves fitted by counterparty via dynamic Nelson-Siegel.

## Key findings (with numbers)
- **Market bifurcation (the striking microstructure result):** On 24 March 2020 trades involving foreign buyers occurred at statistically significantly LOWER yields (higher prices) than domestic; foreign activity collapsed from 25–30% to **10%** of volume. Domestic short-end trades printed near **0% yield** (policy rate was 5.25%) — extreme flight-to-liquidity. Yields rose **30bps on 12 March**, **>100bps on 24 March**. Dislocation worst for 10–20yr bonds (2030–2040) — consistent with foreign exit from long positions ("original sin redux", Carstens-Shin 2019).
- **Capital flight scale:** SA had the LARGEST 2020 outflows of any EM (IMF 2020). Globally unusual: non-residents net-SOLD **USD475.6bn** of US Treasuries in Mar–Apr 2020 (largest since 1978 records).
- **Announcement >> purchases:** Immediate intraday (30-min / 5-hr) effects were tiny and sometimes perverse (spreads/yields up); effects strengthened over the trading day. At 1-day horizon the announcement lowered spreads for ALL 12 bonds (>5bps for A,B,C,F,J,L) and yields for all (largest Bond F ≈ **-100bps**). First purchase smaller (E,F yields ~ -30bps). Whole-programme yield-level effects ranged ~ -0.7 to **-13.3bps** (Bond B).
- **Cross-study benchmark (Table 4):** SARB announcement cut **10Y yields ~ -50 to -87bps** (2Y: -35 to -55) vs Goel et al. (2020) -22bps across 10 EMs; De Padua et al. SA -66, Colombia -50, India -15, Poland -45. SARB's announcement effect is LARGE relative to peers and even original AE QE1.
- **Purchase-only effects modest (Table 5):** ~ -3bps (2Y) / **-17bps (10Y)** cumulative — smaller than AE QE (Gagnon -91bps 10Y) because SA's sovereign CREDIT spread spiked simultaneously (Soobyah-Steenkamp 2020), partly offsetting.
- **Fed spillover:** The Fed's 23 March 2020 announcement meaningfully reduced SA yields and SA spread/yield VOLATILITY — bigger spread effect than SARB, smaller yield effect. "The Federal Reserve played an important role in stabilising South Africa's bond market."
- **Size×liquidity:** weakly negative — purchases LARGE relative to that bond's daily liquidity had bigger impacts (stronger for spreads).
- **Volatility:** post-announcement, same-size shocks raised spread volatility LESS (news-impact curves, Engle-Ng 1993) — programme dampened volatility transmission.

## Mechanism
A sudden non-resident capital-flow reversal (fire-sale of long SAGBs) overwhelmed dealer balance-sheet/inventory capacity, fragmenting the market so the law of one price failed across counterparties. The central-bank announcement restored confidence (a "signalling"/confidence channel) faster than mechanical purchases absorbed supply — hence announcement dominance and sluggish, day-long price adjustment. The Fed's global-safe-asset stabilisation fed through to SA because foreign investors are >35% of the SAGB market.

## -> Gravity application
- **L1 flow-sensor / A1 momentum (THE trade Gravity exists for):** This is a gold-standard demonstration that detectable non-resident order flow MOVES SA bond prices — the price-consequence Gravity trades. The counterparty-coded trade tape (ForeignBuy/ForeignSell) is exactly the flow-detection signal; the resulting 30→100bps yield moves are the tradable consequence. Use foreign net-selling intensity as a ZAF bond flow-momentum trigger.
- **L2 regime-detector — the bifurcation/fragmentation flag:** The foreign-vs-domestic yield gap (law-of-one-price breakdown) and the collapse of foreign volume share (25-30%→10%) are concrete, observable **stress-regime indicators**. Gravity's regime layer should widen risk limits / switch to A5 risk-off mode when foreign participation share craters and counterparty yield dispersion blows out.
- **A3 lead-lag / spillover:** Quantifies that the **Fed announcement leads/stabilises SA bonds** — Gravity's spillover alpha should condition ZAF bond signals on US central-bank events (and the global safe-asset bid), not just domestic news.
- **A4 mechanical flows:** Central-bank purchase tickets are mechanical, sign-known flow; the size-relative-to-liquidity result tells Gravity to scale expected price impact by purchase-size / bond-daily-liquidity.
- **L4 execution:** "Effects strengthen over the trading day" + size×liquidity → execution layer should expect slow price adjustment and size relative to per-bond liquidity; concentrate in the liquid benchmark (R186) where impact is cleanest.
- **L5 validation — methodology to port:** the bond-specific GARCH counterfactual selected by out-of-sample forecast error (not in-sample fit) is a directly reusable template for Gravity's event-impact and abnormal-return estimation.

## Limitations & caveats
- Single event (Covid March 2020) in one market — low external validity; effects entangled with a simultaneous sovereign-credit-spread spike, which the authors admit muddies the yield impact (-17bps could be net of widening credit risk).
- Purchase details confidential/redacted (sizes, timings, axis labels) → cannot fully replicate the size-effect chart.
- Event-study power is low over long windows; authors cap windows at 1 day to avoid contamination, so persistent/term-premium effects are explicitly left to future work.
- No output/inflation channel assessed; programme was financial-stability-only and small (<1% GDP vs US 12%).

## Verdict
**Core.** The most rigorous piece in the ZAF batch and one of the strongest flow→price-impact demonstrations in the whole library: trade-level evidence that foreign flow reversals dislocate SA bond prices, a portable GARCH-counterfactual event-study method, and explicit quantification of US-Fed spillover. Feeds L1/L2/L4/L5 and A1/A3/A4 directly.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
