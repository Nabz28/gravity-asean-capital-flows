---
title: "The Unintended Consequences of Rebalancing"
authors: "Campbell R. Harvey, Michele G. Mazzoleni, Alessandro Melone"
year: 2025
venue: "NBER Working Paper No. 33554 (March 2025, revised January 2026)"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [predictive-regression, return-based-signal, event-timing, managed-portfolio-backtest, factor-alpha, CFTC-ANcerno-ICI-holdings]
alpha: [A4, A1, A3, L1, L3, L4]
markets: [USA, global]
relevance: 5
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw33554w33554.pdf"
tags: [gravity/lit]
---

# Harvey, Mazzoleni & Melone 2025 — The Unintended Consequences of Rebalancing

> **One-line:** Institutional 60/40 rebalancing is **mechanically predictable and moves the whole market**: a 1-σ overweight-equity signal predicts **−16 to −20 bp equity vs −2/+4 bp bond** the next day (reverting within ~2 weeks), costing investors **~$16bn/yr (~$200/household)**; a front-running long/short S&P-vs-10y strategy on this signal earns **~10.2% p.a., Sharpe 1.11** (net of costs ≈1), and the effect extends to international equities — the canonical "**detect the mechanical flow, trade the price consequence**" result.

## Citation
Harvey, C. R., Mazzoleni, M. G. & Melone, A. (2025). "The Unintended Consequences of Rebalancing." *NBER Working Paper No. 33554*, March 2025 (rev. Jan 2026). JEL G0, G12, G14, G23.

## The question
Institutional investors (pension, sovereign-wealth, mutual funds) run trillions in **calendar- or threshold-based portfolio rebalancing** — selling winners, buying losers to hold target weights. Does this *mechanical, fundamentals-free* trading move **aggregate** stock and bond prices predictably? If so, how large is the cost to rebalancers, and can it be front-run?

## Method & data
- **"Macro identification":** rather than observe each fund's trades, simulate a representative **60/40 S&P 500 / 10y Treasury** portfolio on daily futures returns and measure the **weight deviation from target** as a proxy for rebalancing pressure. Two rule-based signals:
  - **Threshold** (state-dependent): rebalances when |weight − target| > δ; the headline signal averages δ over **0%–2.5%** in 0.1% steps (predictive t-stat peaks near δ≈2%, ~once-per-quarter rebalancing; median frequency ~16×/yr).
  - **Calendar** (time-dependent): rebalances on the last business day of the month; predictability concentrates in the **last ~4–5 days of the month** (the "week4"/Dummy-5-day interaction); ~12×/yr.
  - Both signals **positively correlate with trailing equity excess returns** (sum of horizon coefficients ≈0.24 = 0.6×0.4) and **negatively predict** future equity-minus-bond returns. Threshold–Calendar correlation ≈60%; signal–momentum correlation >67% (opposite signs → must control for momentum).
- **Predictive regression (eq. 4):** Ret_{t+1} (S&P − 10y futures) on Threshold + Calendar + Calendar×week4 + Momentum (medium+slow sign-of-return) + lagged Ret + controls (**VIX, MOVE, EPU, ADS business-conditions, news sentiment**). Heteroskedasticity-robust SEs. **N=6,226 daily obs, 1997-09-10 to 2023-03-17.**
- **Quantity validation, four datasets:** weekly **CFTC** COT (hedgers = rebalancers), **CFTC Large-Trader Net Position Changes** (2009–2011), **ANcerno** institutional equity trades (1999–2011), **ICI** mutual-fund flows (2007–2023).
- **Front-running backtest:** managed long/short S&P-futures-vs-10y-note portfolio driven by the two signals; factor-model alphas (CAPM, Carhart-4, etc.).

## Key findings (with numbers)
- **Price impact (Table 1).** Threshold coefficient **≈ −0.42*** (t≈4)**; Calendar×week4 **≈ −0.30*** (t≈4)**; momentum positive (+); adj. R² ≈ 0.024–0.025. **1-σ Threshold (Calendar) move ⇒ ~−16 bp (−17 bp)** equity and **+4 bp (+2 bp)** bond next day; restated, **1-σ ⇒ ~20 bp (19.2 bp)** cross-asset return. For scale: Da-Engelberg-Gao FEARS = 7.1 bp/σ; Hartzmark-Solomon dividend payout = 3.2 bp/σ — **rebalancing is several× larger.**
- **Reverts in ~2 weeks** — consistent with *uninformed* pressure, not fundamentals. Predictability is two-sided (positive *and* negative signal values predict), strongest when signal magnitude is large, and **robust to VIX/MOVE/EPU/ADS/sentiment, momentum, short- and long-term reversal, retail-attention (ARA), and end-of-month reversal controls.**
- **Cost.** ≈ **8 bp/yr** rebalancing cost → for a **>$20tn** market ≈ **$16bn/yr ≈ $200/US household** (Calendar ≈5 bp; Threshold 6–27 bp across δ, avg 15 bp). Recurs annually → larger in present value. **Randomizing the rebalance schedule largely eliminates the cost.**
- **Who's who (Fig. 5).** **Hedgers / asset managers / pension funds = rebalancers** (sell equities when overweight); **speculators / leveraged funds take the other side.** ICI: mutual funds sell equities, buy bonds when equities overweight.
- **Onset & cross-section.** Predictability became significant **early 2000s** (pension allocation shifts, 2006 PPA → TDF growth). Applies to **large- and small-cap** (not value/growth) → segment-specific funds. **Extends to international equity markets.**
- **Front-running strategy.** Annualized return **~10.2%, vol 9.17%, Sharpe 1.11** (vs 0.35 equity, 0.48 bond), skew +5.23; **Sharpe ≈1 net of transaction costs** (Harvey et al. 2018 assumptions); **significant alpha** across standard factor models; Sharpe stays **0.90 even excluding 2008 and March-2020**. Limits-to-arbitrage make it persist.

## Mechanism
Mandated funds must **mechanically sell recent winners and buy losers** to restore target weights — coordinated in **direction (by past returns) and timing (month/quarter-end)**. Because aggregate demand is inelastic, this synchronized, fundamentals-free flow exerts a **temporary, mean-reverting price impact** (down on the overweight asset, up on the underweight). Rebalancers are **macro-contrarians** who pay for it; speculators/levered funds **supply liquidity and harvest the reversal**.

## -> Gravity application
This is the **template strategy** for Gravity — mechanical flow is *detected from public information* and traded in its *price consequence*. Highest-relevance paper in the batch.
1. **A4 + A1 reference implementation.** The Threshold/Calendar signal is a fully specified, **real-time, public-data** flow detector whose price consequence is tradable at Sharpe ~1. Gravity's mechanical-flow sleeve should **port this design directly**: infer the representative rebalancer's required trade from realized returns + calendar, then trade the cross-asset reversal. The −16 to −20 bp/σ and 2-week reversion give concrete **sizing and holding-period** parameters.
2. **Cross-border extension (Gravity's actual edge).** Camanho-Hau-Rey (cited) show global portfolio rebalancing moves **exchange rates**; the paper itself confirms the effect in **international equities**. Gravity should build the same 60/40 (or local-benchmark) deviation signal **per country** and trade the **FX + local-equity/bond** consequence of foreign rebalancers — exactly the cross-border flow Gravity targets.
3. **L2 timing gate = the calendar.** Predictability concentrates in the **last 4–5 days of the month** and strengthens toward quarter-end. Gravity's regime/timing layer gets a **deterministic, free calendar gate** for when mechanical-flow signals are strongest.
4. **A3 lead-lag / direction.** Rebalancers are macro-contrarians (sign opposite to momentum); the signal–momentum correlation >67% with opposite predictions means Gravity must **orthogonalize flow signals against momentum** or the two cancel — a concrete L3 modeling instruction.
5. **L4/L5 realism.** Strategy is **robust to transaction costs** and to dropping the two crisis windows → Gravity can claim a mechanical-flow edge that isn't just crisis beta. The "randomization kills the cost" result also tells Gravity *which* funds are exploitable (rigid calendar/threshold rebalancers).

## Limitations & caveats
- **US 60/40 stocks/bonds is the core sample**; the international and cross-asset-to-FX claims are extensions/citations, not the main estimation — Gravity must re-estimate per country.
- The signal is a **return-based *proxy*** for a representative rebalancer, not observed trades; authors argue this **understates** true impact, but it is still a proxy.
- δ-calibration uses some full-sample information (addressed via first-half robustness), and adj. R² is small (~2.4%) — economically large per-σ, statistically modest fit.
- Effect only **significant from the early 2000s** → regime-dependent; pre-2000 the flow structure differs.
- Front-running Sharpe relies on **limits to arbitrage persisting**; a crowded Gravity-style strategy could erode it (cf. Greenwood-Sammon disappearing index effect).

## Verdict
**Core (flagship template)** — the most directly actionable paper for Gravity: a public-data mechanical-flow detector with a quantified, cost-robust, Sharpe-~1 price-consequence strategy that already extends to international markets and (via Camanho-Hau-Rey) to FX. Load-bearing for A4/A1 implementation, the cross-border extension, the month/quarter-end timing gate (L2), momentum-orthogonalization (L3), and cost-robustness evidence (L5). The single best "this is what Gravity should build" reference in the batch.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
