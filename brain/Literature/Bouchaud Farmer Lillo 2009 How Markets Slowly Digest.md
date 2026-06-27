---
title: "How Markets Slowly Digest Changes in Supply and Demand"
authors: "Jean-Philippe Bouchaud, J. Doyne Farmer, Fabrizio Lillo"
year: 2009
venue: "Handbook of Financial Markets: Dynamics and Evolution (Academic Press); arXiv:0809.0822"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [empirical-microstructure-review, long-memory-FARIMA, transient-impact-propagator, concave-impact-law, agent-based-model]
alpha: [A1, A4, L1, L4]
markets: [global]
relevance: 4
pdf: "research/papers/bouchaud_farmer_lillo_2009_how_markets_slowly_digest.pdf"
tags: [gravity/lit]
---

# Bouchaud-Farmer-Lillo 2009 — Order Flow is Long-Memory; Impact is Concave & Transient
> **One-line:** Order-flow signs are a **long-memory** process — autocorrelation decays as C(τ)∼τ^(−γ) with **γ≈0.5 (Hurst H≈0.7)**, predictable out to ~10⁴ trades (~10 days) — yet prices stay near-efficient; reconciling the two forces single-trade impact to be **concave (∝V^δ, δ≈0.4)** and **transient/mean-reverting**, with only aggregated impact looking roughly linear and permanent.

## Citation
Bouchaud, J.-P., Farmer, J.D., & Lillo, F. (2009). *How Markets Slowly Digest Changes in Supply and Demand.* In Handbook of Financial Markets: Dynamics and Evolution. (arXiv:0809.0822).

## The question
A review/synthesis: how does the market incorporate supply/demand imbalances into prices? Two empirical facts are in tension — (1) order flow is strongly **persistent** (long-memory), so future trade signs are predictable; (2) returns are **unpredictable** (efficiency). How can predictable order flow coexist with unpredictable prices, and what does that imply for the *shape and time-dependence of market impact*, the bid-ask spread, and volatility?

## Method & data
Theory + empirical review across LSE, Paris Bourse, NYSE equity tick data. Key tools: autocorrelation/Hurst estimation of signed order flow; the "strategic order-splitting" model linking flow long-memory to hidden-order size tails; transient-impact **propagator** models (Bouchaud et al.); Glosten-Milgrom and MRR spread models; comparison of fixed-permanent vs. transient-impact frameworks; zero-intelligence / statistical order-book models.

## Key findings (with numbers)
- **Long-memory of order flow:** sign autocorrelation C(τ)∼τ^(−γ), **γ≈0.5** (γ ranging 0.2-0.7 across stocks; LSE H≈0.7 ⇒ γ≈0.6). Still above noise after **~10⁴ transactions (~10 days)** → a buy now gives non-vanishing predictability of trade sign two weeks out.
- **Origin = order splitting:** large "hidden" parent orders executed incrementally. Hidden-order size distribution exponent α = γ+1 ⇒ **α≈1.5** (heavy-tailed). Confirmed via exchange-membership codes.
- **Concave single-trade impact:** price impact ∝ V^δ with **δ≈0.4** (LSE highly-cap stocks) — large trades have *proportionally smaller* impact; matches the Berger 2006 FX nonlinearity and Jones-Kaul-Lipson equities.
- **Impact is transient (mean-reverting):** modeled by a decaying propagator G(ℓ); the bare impact must *decay* over time to keep returns unpredictable despite persistent flow. Permanent + transient components are mathematically equivalent (history-dependent vs. fixed/temporary impact models map onto each other).
- **Aggregated impact:** for a fixed participation rate, impact of N trades ∼ N^(1−β) with β=(1−γ)/2 — i.e. **sub-linear in quantity**; only at the coarse-grained level does impact look ~linear with a permanent component.
- **Mechanical, not informational:** on anonymous electronic markets there is no usable distinction between "informed" and "uninformed" trades — *all* trades have on average the same impact; impact has a **mechanical origin** (an extra buyer moves price up). Estimated fraction of "truly informed" trades is very small. "Information" is internal to the market: trades/cancellations *are* the information.
- Liquidity is chronically tiny relative to latent demand → prices are *never* instantaneously in equilibrium; supply/demand is digested slowly (over days-to-months).

## Mechanism
Big players split orders to hide them → persistent same-sign flow. Market makers, to avoid being picked off by predictable flow yet keep prices efficient, supply **asymmetric, history-dependent liquidity**: liquidity adjusts so that the predictable part of flow has *no* net price effect, leaving impact concave and decaying. Price formation is a slow tâtonnement driven primarily by supply/demand fluctuations, not exogenous news.

## -> Gravity application
This paper is the **physics of flow detection and execution** — it tells Gravity what the raw flow signal looks like and how to convert detected flow into expected price, and how to execute without paying away the edge.
- **L1 flow-sensor (signal structure):** flow is **long-memory** (γ≈0.5, persistent ~10 days). This *validates Gravity's entire premise* — detected flow today predicts continued same-sign flow for days, so "detect flow, ride the price consequence" is statistically sound, not noise. Set flow-momentum lookbacks consistent with the ~10-day persistence horizon.
- **L4 portfolio/execution:** concave (δ≈0.4) + transient impact ⇒ Gravity's own trading should be **split and slow** (the same order-splitting that creates the long memory), and impact models for slippage/capacity must be **sub-linear in size**, not linear-permanent. Critical for sizing without self-defeating market impact.
- **A1 flow-momentum sizing:** aggregated impact ∼ N^(1−β) gives a concrete decay law for how much of detected cumulative flow is already in the price vs. still to come.
- **A4 mechanical flows:** the "all trades have equal mechanical impact" result supports treating *index-rebalancing / passive* flows (which carry no information but real impact) as a fully tradable A4 source — impact does not require information.

## Limitations & caveats
- Equity-microstructure focused (LSE/Paris/NYSE single names); cross-border country-level flow (Gravity's object) is far more aggregated and lower-frequency — the tick-level laws are *suggestive*, not directly measured at Gravity's horizon.
- A review/synthesis, not a single clean dataset — exponents vary across markets (γ from 0.2 to 0.7), so magnitudes are ranges, not point estimates.
- The "no informed vs. uninformed" claim is about *high-frequency anonymous* trading; at Gravity's macro/portfolio-flow horizon, informed cross-border flow is precisely the thing being detected — so this paper's anti-information stance does not negate Gravity, it just describes a different timescale.
- Says nothing about *forecasting* fundamentals — by design it is agnostic about news.

## Verdict
**Supporting (high).** Not a country/strategy paper, but it supplies the two load-bearing facts Gravity rests on: (1) order flow is persistent/long-memory (so flow detection has predictive content), and (2) impact is concave-and-transient (so execution and capacity must be modeled sub-linearly). Indispensable for L1 signal design and L4 execution, even if not core to a specific alpha.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
