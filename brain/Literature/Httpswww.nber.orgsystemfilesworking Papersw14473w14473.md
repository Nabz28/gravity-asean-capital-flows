---
title: "Carry Trades and Currency Crashes"
authors: "Markus K. Brunnermeier, Stefan Nagel, Lasse H. Pedersen"
year: 2008
venue: "NBER Working Paper No. 14473 (later NBER Macroeconomics Annual 2008, vol. 23)"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [panel-regression, country-fixed-effects, VAR, impulse-response, Newey-West, skewness-analysis, kernel-density]
alpha: [A5, A1, A3, L2]
markets: [global, AUS, CAN, JPN, NZL, NOR, CHE, GBR, EUR, USA]
relevance: 5
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw14473w14473.pdf"
tags: [gravity/lit]
---

# Brunnermeier, Nagel & Pedersen 2008 — Carry Trades and Currency Crashes

> **One-line:** Carry trades "go up by the stairs, down by the elevator" — high interest-rate differentials predict **negative skewness** (cross-sectional R² = **81%**), and **funding-liquidity proxies (VIX/TED) predict the unwind**: a rising VIX coincides with carry losses and position cuts, and controlling for VIX *reduces* the interest-rate predictive coefficient — i.e. the carry premium is partly compensation for crash/liquidity risk, not free money.

## Citation
Brunnermeier, M. K., Nagel, S. & Pedersen, L. H. (2008). "Carry Trades and Currency Crashes." *NBER Working Paper No. 14473*, November 2008. JEL E44, F3, F31, G12.

## The question
Why do currency carry trades (long high-rate "investment" currencies, short low-rate "funding" currencies) earn positive average returns in violation of uncovered interest parity (UIP / the forward-premium puzzle), yet occasionally suffer dramatic crashes unrelated to news (e.g. the USD/JPY crash of 7–8 Oct 1998)? The authors conjecture: sudden exchange-rate moves are the **endogenous unwinding of carry trades** when funding-constrained speculators hit margin limits — a "liquidity spiral" (Brunnermeier–Pedersen 2009) applied to FX.

## Method & data
- **Data:** daily nominal spot rates vs USD + 3-month interbank rates from Datastream, **1986–2006**, for **8 major currencies** (AUD, CAD, JPY, NZD, NOK, CHF, GBP, EUR; pre-1999 Euro spliced with DEM). Carry-trade activity proxied by **CFTC non-commercial net futures positions** (5 currencies from 1986). Crash-risk *price* proxied by **JPMorgan 25-delta 1-month risk reversals** (1998–2006). Funding-liquidity proxies: **CBOE VIX** and the **TED spread** (LIBOR − T-Bill).
- **Core variables:** excess carry return `z(t+1) = (i*−i) − Δs(t+1)` (zero under UIP); within-quarter realised `Skewness` of daily FX changes; net `Futures` positions.
- **Methods:** (1) cross-sectional plots of average skewness / risk-reversal vs average rate differential; (2) long-short carry portfolios (k=1,2,3 highest minus lowest rate currencies); (3) **pooled panel predictive regressions with country fixed effects**, Newey-West SEs (6–10 lags); (4) **VAR(3)** on {z, i*−i, Skewness, Futures} with Cholesky-identified impulse responses to a rate-differential shock; (5) weekly regressions of positions/risk-reversals/returns on signed ΔVIX and ΔTED.

## Key findings (with numbers)
- **Cross-section — carry ⇒ crash risk.** Average currency skewness lines up on a downward-sloping line vs the average rate differential with **R² = 81%**. JPY (lowest rate) has the most positive skewness (+0.318); AUD/NZD (high rate) the most negative (−0.322 / −0.297).
- **Carry portfolios: high Sharpe, fat left tail.** Equal-weighted long-short carry portfolios earn **annualised Sharpe ≈ 0.65–0.78** with **skewness −0.70 to −0.98** (quarterly). Adding currencies does **not** diversify the negative skewness away → crashes are correlated across high-rate currencies. Comparable in magnitude to US stock-market skewness (−0.41 weekly, −0.88 quarterly).
- **Rate differential predicts crashes.** Panel regression of t+τ skewness on i*−i: coefficient ≈ **−24 to −17**, highly significant out to ~8 quarters. The same i*−i predicts positive future excess returns z (UIP violation) and positive future speculator positions.
- **Past gains build future crash risk.** Skewness regressions: futures positions and past return z(t) are **negative** predictors of future skewness — gains → bigger positions → bigger future crash risk (R² up to 0.21). Skewness is persistent.
- **VIX is the unwind switch.** In weekly regressions, signed ΔVIX is **negatively** related to carry positions (carry unwound as VIX rises), risk reversals fall (insurance gets pricier), and the carry trade **loses money** when VIX rises. **High VIX/TED predict higher future carry returns**, and controlling for VIX *reduces* the i*−i coefficient — directly attacking the UIP puzzle via funding liquidity.
- **VAR:** a positive rate-differential shock raises positions and drives skewness more negative, then slow mean-reversion; cumulative carry returns keep rising for ~15 quarters (consistent with under-reaction / slow-moving capital rather than pure overreaction).
- **Excess co-movement:** currencies with *similar* interest rates co-move (controlling for fundamentals & country-pair FE), consistent with common carry-book size changes.

## Mechanism
UIP fails because enforcing it requires leveraged speculators who face **funding-liquidity constraints**. After a positive rate shock, capital arrives slowly so the currency appreciates gradually (under-reaction), building a carry "bubble." When risk appetite drops (VIX↑) or funding tightens (TED↑), margins rise, speculators de-lever, and the crowded carry book unwinds **all at once** → a crash that pushes the rate away from fundamentals. Crash risk is therefore largely **endogenous to carry-book size**, not exogenous disaster risk — losses occur precisely when speculators have funding problems (negative skewness + liquidity beta).

## -> Gravity application
This is a **core A5 (carry + risk-switch) and L2 (regime-detector) anchor** — and the foundational statement of "crowded flow ⇒ crash risk" that Gravity must respect.
1. **A5 carry-with-risk-gate (direct):** Gravity's carry sleeve should *never* run carry unconditionally. Gate carry exposure on a funding-liquidity / risk regime: scale **down** (or flip to funding-currency long) when VIX or a TED-analogue is rising. The paper gives the empirical sign — high VIX → carry losses now but higher carry returns ahead — so the regime gate is both a *risk control* and a *timing edge*.
2. **L2 regime-detector design:** use VIX (and a money-market spread / cross-currency basis as TED proxy) as the **fast switch** for a global risk-on/risk-off state. The asymmetry (skewness is conditional, not unconditional) means the regime variable, not the level of rates, governs tail exposure.
3. **L1/flow-crowding sensor (the deep idea for Gravity):** the result that *position size and past gains predict future crash risk* tells Gravity to track **crowding of the detected flow**. When Gravity detects inflow into a high-yield country and that flow has been persistent/profitable, the *price consequence is increasingly asymmetric* — the next move is more likely a crash. Build a crowding/positioning proxy (CFTC futures, fund-flow cumulatives) as a tail-risk overlay on A1 flow-momentum.
4. **A1 flow-momentum holding period:** the VAR's slow build (returns accruing ~15 quarters) supports holding detected-inflow positions but with a **trailing risk-reversal / skewness monitor** to exit before the elevator.
5. **Cross-sectional construction (A2):** "similar-rate currencies co-move" warns that a market-neutral cross-sectional book sorted on yield is **not** as diversified as it looks — crash risk does not net out. Size the cross-sectional carry/flow book for correlated tail loss.

## Limitations & caveats
- **8 developed currencies only**, 1986–2006 — pre-GFC, pre-ZLB; no EM, no Indonesia/Asia detail that Gravity's universe needs.
- CFTC futures positions are an **imperfect** proxy for carry crowding (commercial/non-commercial classification noise; most FX liquidity is OTC forward).
- Realised skewness is exposed to the **peso problem** (the worst crash may be under-sampled); risk-reversals are immune but only available from 1998.
- It studies **drivers of FX skewness/returns**, partly the reverse of Gravity's "detect flow → trade price consequence" — most useful as a *regime + crowding* input, not a standalone flow→price elasticity.
- The "endogenous unwind" mechanism is inferred from co-movement of VIX/positions/returns, not from direct order-flow microstructure.

## Verdict
**Core.** This is one of the canonical papers behind Gravity's A5/L2 layers and the single best empirical statement of "crowded carry/flow ⇒ conditional crash risk, switched by funding liquidity." Cite it wherever Gravity gates carry on a VIX/TED regime, builds a positioning-crowding tail overlay, or justifies why a yield-sorted book is not as diversified as its correlations suggest.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
