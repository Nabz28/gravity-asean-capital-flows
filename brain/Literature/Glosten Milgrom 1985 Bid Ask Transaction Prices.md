---
title: "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders"
authors: "Lawrence R. Glosten, Paul R. Milgrom"
year: 1985
venue: "Journal of Financial Economics, 14(1): 71-100"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [theoretical-microstructure-model, sequential-trade-model, Bayesian-updating, martingale-pricing]
alpha: [A1, A3, L1, L3]
markets: [global]
relevance: 4
pdf: "research/papers/glosten_milgrom_1985_bid_ask_transaction_prices.pdf"
tags: [gravity/lit]
---

# Glosten & Milgrom 1985 — Bid, Ask & Transaction Prices with Informed Traders

> **One-line:** The canonical proof that **adverse selection alone produces a bid-ask spread** even with a zero-cost, zero-profit, risk-neutral market maker — each trade is a Bayesian signal, so **transaction prices form a martingale that converges to the informed traders' value**, and if informed flow is too aggressive relative to liquidity demand the **market shuts down entirely**. This is the theoretical foundation for *why* order flow carries information and moves price — the microstructure bedrock under EL2002 and all of Gravity's L1 logic.

## Citation
Glosten, L. R. & Milgrom, P. R. (1985). "Bid, Ask and Transaction Prices in a Specialist Market with Heterogeneously Informed Traders." *Journal of Financial Economics*, 14(1): 71-100.

## The question
Where does the bid-ask spread come from, and how do specialist markets process privately-held information? Prior models attributed the spread to inventory/holding costs (Ho-Stoll, Amihud-Mendelson, Garman). Can a spread arise **purely from information asymmetry** — with no transaction costs, no inventory cost, and competition forcing zero expected profit per trade? And how does information get impounded into price over a sequence of trades?

## Method & data
- **Pure theory** (no data) — a sequential-trade dealership model. A risk-neutral, competitive specialist quotes a bid and an ask, each set to yield **zero expected profit conditional on the trade direction**. Arriving traders are either **informed** (know something about the terminal value V, var(V) < ∞, realized at future time T) or **liquidity/uninformed** traders. Each trade is one unit.
- **Key device:** the ask = E[V | next trader buys], the bid = E[V | next trader sells]. Because a buy is more likely from someone with good news, the ask exceeds the bid — the spread is the dealer's protection against adverse selection. After each trade the specialist Bayesian-updates and re-quotes.
- Establishes 5 propositions about spread existence, martingale prices, a spread bound, belief convergence, and comparative statics; plus a worked numerical example and an extension to required-return measurement.

## Key findings (with numbers)
- **Prop 1 — adverse-selection spread exists:** bid and ask straddle the full-information price even with zero costs and zero profit. The spread is *purely informational*.
- **Prop 2 — transaction prices are a MARTINGALE:** quoted prices follow a martingale (semi-strong efficient given the specialist's info); they may reflect *more* information than the specialist had, because the ask already conditions on "the next trader will be a buyer." This rebuts the idea that bid-ask bounce *must* create negative serial correlation — under pure adverse selection it does not.
- **Prop 3 — spread bound:** E[(average spread)² × volume] is *uniformly bounded* by a number related to the variance of the underlying value, independent of the insider trading pattern. (Spread magnitude depends on the unobservable arrival pattern of informed traders — can't be pinned down without strong assumptions.)
- **Prop 4 — convergence:** specialist and insider value-expectations converge over time → inside information is fully disseminated into prices through trading.
- **Prop 5 — comparative statics:** spread widens when insiders' information is better, insiders more numerous relative to liquidity traders, or liquidity demand more elastic.
- **Market shutdown / no-trade:** if informed flow is too aggressive (insiders too numerous or too well-informed relative to liquidity-trader elasticity), **no break-even bid/ask exists → the market closes**. This "feeds on itself" (a closed market reveals no information, worsening adverse selection) — an externality and a potential Pareto-inferiority of the competitive-specialist arrangement.
- **Return-measurement bias:** the spread makes measured (transaction-price) returns *overstate* returns realizable by a liquidity trader — offered as a microstructure route to the small-firm / January effect.

## Mechanism
Trade is informative because the *direction* of a trade is correlated with private information: buyers are disproportionately informed-with-good-news. A rational, competitive dealer therefore can't quote a single price — he must quote a buy-price (ask) and a sell-price (bid), each conditioned on the information the trade itself reveals. The spread is the dealer's break-even compensation for losing to insiders, recouped from liquidity traders. As trades accumulate, the dealer's posterior converges to the informed value → **order flow is the channel through which private information becomes price.** This is the formal engine behind "order flow conveys non-public information" that EL2002 invokes.

## -> Gravity application
This is the **theoretical bedrock for why Gravity's central object — signed flow — carries information and moves price.** It is upstream of EL2002/EL2006 and supports L1/L3 conceptually rather than supplying a tradable number.
1. **L1 flow-sensor — the "why":** GM1985 is *the* reason a buy is not the same as a sell. Gravity signs cross-border flow because trade direction is informative (adverse selection); GM1985 is the citation that justifies treating signed flow as an information signal rather than noise. Every "order flow conveys information" claim in EL2002 traces to this paper.
2. **A1/A3 — price as a converging martingale:** Prop 2 + Prop 4 say price impounds order-flow information progressively and *permanently* (martingale convergence to value). This underwrites the *persistence* of flow-driven price moves that A1 flow-momentum and A3 lead-lag exploit — the impact doesn't bounce back like a pure inventory effect; it sticks as the market learns.
3. **L2/A5 regime — the shutdown / liquidity-evaporation result:** the market-shutdown proposition is a clean theoretical model of **risk-off liquidity collapse**: when informed (or panicked) flow overwhelms liquidity provision, spreads blow out and trade halts. This is a microstructure-level prior for Gravity's regime detector — flow that is "too informative/aggressive" predicts widening spreads and liquidity withdrawal, a state Gravity must detect and de-risk into (A5).
4. **L5 measurement caution:** the spread→return-overstatement result warns Gravity that transaction-price-based return measurement is biased upward relative to realizable returns — backtests on quoted/mid prices vs executable prices must account for the adverse-selection spread, especially in thin EM markets.

## Limitations & caveats
- **Pure theory, no data, no estimates** — gives mechanism and qualitative propositions, not a flow→price coefficient Gravity can size a trade on (that is EL2002/GK2021's job).
- **Single-dealer NYSE-specialist abstraction, unit trades, no limit orders, no inventory** — a deliberately stripped model. Modern FX/EM markets are multi-dealer, electronic, with limit-order competition; the qualitative results survive but the institutional setting differs.
- The spread *magnitude* is explicitly **not** pinned down (only bounded) — depends on the unobservable arrival pattern of informed traders.
- Adverse selection is *one* source of spread; real spreads also reflect inventory and order-processing costs that GM1985 zeroes out by assumption.
- 1985 vintage — predates the order-flow empirical literature it later underpins; its value to Gravity is foundational/conceptual, not directly empirical.

## Verdict
**Supporting (foundational).** The theoretical keystone that makes "signed order flow is informative and permanently moves price" a rigorous proposition rather than an empirical accident — it sits *under* EL2002, EL2006, and the inelastic-markets work. Not directly tradable (no numbers), but it is the citation Gravity needs whenever it asserts *why* detecting flow direction has predictive content, and its market-shutdown result is a clean prior for the L2 liquidity-regime detector. Cite it as the microstructure first principle of the L1 sensor.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
