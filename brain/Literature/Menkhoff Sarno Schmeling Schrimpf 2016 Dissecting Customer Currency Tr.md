---
title: "Information Flows in Foreign Exchange Markets: Dissecting Customer Currency Trades"
authors: "Lukas Menkhoff, Lucio Sarno, Maik Schmeling, Andreas Schrimpf"
year: 2016
venue: "Journal of Finance, 71(2): 601-634 (BIS Working Paper No. 405; submitted 2012, final 2015)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [portfolio-sorts, out-of-sample-forecasting, factor-model, event-study, panel-regression, customer-segmentation]
alpha: [A1, A2, A3, A5, L1, L3]
markets: [global, AUS, BRA, CAN, EUR, HKG, JPN, SWE, MEX, NZL, NOR, SGP, ZAF, KOR, CHE, GBR]
relevance: 5
pdf: "research/papers/menkhoff_sarno_schmeling_schrimpf_2016_dissecting_customer_currency_trades.pdf"
tags: [gravity/lit]
---

# Menkhoff et al. 2016 — Dissecting Customer Currency Trades

> **One-line:** Disaggregated *customer* FX order flow forecasts currency returns out-of-sample: sorting on total lagged flow earns **~10% p.a.** (BMS spread 10.31-12.43%, Sharpe ~1.26), but **who** trades matters enormously — long-term "real-money" managers' flow predicts a **+15% p.a.** spread with **permanent** price impact (informed), while individual investors' flow predicts **−14% to −15% p.a.** (Sharpe −1.55) and short-term managers' flow (+10% p.a.) is **transitory and reverses**.

## Citation
Menkhoff, L., Sarno, L., Schmeling, M. & Schrimpf, A. (2016). "Information Flows in Foreign Exchange Markets: Dissecting Customer Currency Trades." *Journal of Finance* 71(2): 601-634. (BIS WP 405.) JEL F31, G12, G15.

## The question
In the world's largest, most decentralized, opaque OTC market (FX, ~$5tn/day), (1) does **customer** order flow contain predictive information for *future* exchange rates (not just contemporaneous)? (2) How is risk shared — do customer groups trade against each other or all dump onto the dealer? (3) Do different end-user types trade differently (trend vs contrarian) and carry different risk exposures? Crucially, it dissects flow by **customer type** to ask *which* flow is informed.

## Method & data
- **Data:** proprietary daily **customer** order flow from **one of the top global FX dealers**, **2 Jan 2001 - 27 May 2011** (2,664 trading days). Aggregate ("total") flow for **15 currencies** (AUD, BRL, CAD, EUR, HKD, JPY, SEK, MXN, NZD, NOK, SGD, ZAR, KRW, CHF, GBP); **disaggregated** flow for **9 major currencies** split into four end-user segments:
  - **LT** = long-term demand-side investment managers ("real money": mutual & pension funds)
  - **ST** = short-term demand-side investment managers (other funds, prop-trading firms)
  - **CO** = commercial corporations (nonfinancial)
  - **II** = individual investors
- Flow = USD value of buyer-initiated minus seller-initiated trades of a currency vs USD (net buying pressure, *not* volume). Spot/forward rates from Reuters via Datastream.
- **Method (the key design):** a **pure out-of-sample portfolio sort** conditioning only on *lagged* flow. Each period sort currencies into quintiles by lagged flow → buy-minus-sell (BMS) long-short portfolio mimicking each customer group. Economic value via excess returns + annualized **Sharpe ratios**. Persistence/permanence checked with cumulative-impulse event studies (moving-block bootstrap, 1,000 reps). Risk exposure via augmented Fung-Hsieh + Lustig-Roussanov-Verdelhan carry + Menkhoff et al. global-FX-volatility factor models. Transaction-cost robustness via bid-ask-adjusted returns.

## Key findings (with numbers)
- **Total flow predicts returns.** Highest-minus-lowest lagged-total-flow BMS portfolio earns **10.31% p.a.** (15-currency T15) to **12.43% p.a.** (9-currency T9), highly significant, with **Sharpe ratios ≈ 1.26**.
- **Customer type is decisive (disaggregated spreads):**
  - **LT (real-money) flow: +15% p.a.**, Sharpe **1.79** — and the price impact is **permanent** (cumulative BMS return rises ~15 bps and does *not* reverse) → these managers process **superior fundamental information**.
  - **ST flow: +10% p.a.** — but impact is **transitory** (consistent with short-term liquidity provision, not information).
  - **CO (corporates): ≈ 0 / −4% p.a.** — essentially uninformed.
  - **II (individuals): −14% to −15% p.a.**, Sharpe **−1.55** — *negatively* predictive; individuals are **contrarian (negative-feedback) traders** with poor short-term timing.
- **Permanence vs reversal by aggregation.** Total flow on **all 15** currencies → **permanent** appreciation (no reversal) over ~3 days then levels out. But on the **9 developed-only** currencies, ~½ of the initial 15-bps impact **reverses within 25-30 trading days** — major markets are more efficient, less scope for informed flow.
- **Trading styles / risk.** LT managers are **trend-followers** (positive feedback) yet *not* adversely exposed to systematic risk → information, not risk premium. ST managers **load on volatility/liquidity/credit risk** → earn returns by selling insurance / providing liquidity. Individuals act as contrarian (implicit liquidity providers) but, unlike in equities (Kaniel-Saar-Titman), **do not get paid** for it in FX.
- **Risk sharing.** Customer-group flows are **negatively correlated** at short-to-intermediate horizons → end-users share risk *with each other* through the dealer's platform, not only via the interdealer market (extends Lyons 1997).
- Results survive transaction costs (bid-ask-adjusted net BMS returns remain economically large for informed segments).

## Mechanism
Order flow is the vehicle that impounds dispersed information and demand into FX prices (Evans-Lyons microstructure). But OTC FX is *non-anonymous* — the dealer sees *who* trades — so the **identity** of the counterparty is itself information: a real-money manager's net buy signals fundamental views (→ permanent move), while an individual's buy signals noise/contrarian liquidity demand (→ no or negative information). The same gross flow carries opposite signals depending on source, which is why disaggregation unlocks the predictability that aggregate or interdealer flow obscures.

## -> Gravity application
This is **arguably the single most directly applicable paper to Gravity's FX leg** — it is "detect cross-border customer flow → trade the currency price consequence," done out-of-sample, across exactly the kind of currency cross-section Gravity targets (incl. BRL, MXN, ZAR, KRW, NOK, NZD — EM and commodity FX).
1. **A1 + A2 — the core FX trade.** The BMS quintile sort on lagged flow *is* Gravity's A1 (flow-momentum) and A2 (cross-sectional market-neutral long/short) for currencies, validated at ~10-15% p.a. with Sharpe >1, purely out-of-sample. This is a near-turnkey design for L3/L4.
2. **L3 — classify flow by investor type (the headline lesson).** The permanent-vs-transitory split by customer segment is the operational version of Kyle (informed→permanent) vs Lou (uninformed→reversing). Gravity must, wherever possible, **tag detected flow by holder type** (real-money/EM-dedicated funds → momentum/hold; retail/leveraged/contrarian → fade). If Gravity only has *aggregate* flow, this paper warns the signal is a blend and weaker.
3. **A3 lead-lag + reversal horizon.** Permanent impact for informed flow vs ~25-30-day half-reversal for developed-market aggregate flow gives concrete **holding-horizon and exit calibration** for L4 execution.
4. **A5 carry + risk-switch.** ST managers' returns load on global FX volatility/liquidity/credit (carry-trade-like insurance selling) — links flow-based signals to the carry/risk-on-off regime gate; in risk-off, fade the insurance-seller flow.
5. **L1 sensor design.** Confirms **net customer flow (buyer- minus seller-initiated), standardized across currencies**, is the right primitive — and that interdealer flow is *not* where the information lives (it's in end-user flow). Guides what Gravity's flow proxies should approximate.

## Limitations & caveats
- **Single dealer's proprietary book** — not market-wide; reflects that dealer's particular customer mix, and the data provider reviewed the paper pre-publication. Gravity rarely has this granularity (customer-type tags) for cross-border flows; public proxies (TIC, EPFR, ETF flows) are coarser blends.
- **FX only**, vs USD, developed-skewed disaggregation (9 majors); EM-specific customer segmentation is thinner.
- The informed-flow alpha lives in *less-efficient* markets (15-currency permanent impact) — in the 9 developed majors it partly reverses, so the tradable edge is concentrated where data/liquidity are worse.
- Out-of-sample but still a single 2001-2011 sample spanning the GFC; regime dependence of the segment behavior (esp. ST risk loadings) is plausible.
- Says nothing about forecasting *flow* — only the price consequence of *observed* lagged flow (correctly aligned with Gravity's rule).

## Verdict
**Core (FX alpha + classification).** The definitive empirical proof that *customer* FX order flow forecasts currency returns out-of-sample with large Sharpe, and — most importantly for Gravity — that the **sign and persistence of the price consequence depend on who is trading** (real-money = permanent/momentum, individuals = contrarian/reverse, short-term funds = transitory/liquidity). This directly shapes Gravity's FX L1 sensor, L3 informed-vs-uninformed classifier, and the A1/A2/A3/A5 currency trades. Highest-priority FX reference.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
