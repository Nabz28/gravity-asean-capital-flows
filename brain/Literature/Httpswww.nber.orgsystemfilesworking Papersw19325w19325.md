---
title: "Carry"
authors: "Ralph S.J. Koijen, Tobias J. Moskowitz, Lasse Heje Pedersen, Evert B. Vrugt"
year: 2013
venue: "NBER Working Paper No. 19325 (later Journal of Financial Economics, 2018, 127(2))"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [predictive-regression, panel-regression, long-short-portfolio, return-decomposition, drawdown-analysis, multi-asset]
alpha: [A5, A2, A1, L3]
markets: [global]
relevance: 5
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw19325w19325.pdf"
tags: [gravity/lit]
---

# Koijen, Moskowitz, Pedersen & Vrugt 2013 — Carry

> **One-line:** "Carry" = expected return *assuming the price doesn't move* is **model-free, observable ex-ante, and predicts returns in every asset class** — long-high/short-low carry earns ~**0.7 Sharpe per asset class** and **1.1 Sharpe diversified across 9 asset classes**; carry's predictive coefficient is ~1 (you earn the carry, no more/less), and the worst global-carry drawdowns (1972–75, 1980–82, **2008–09**) all line up with global recessions.

## Citation
Koijen, R. S. J., Moskowitz, T. J., Pedersen, L. H. & Vrugt, E. B. (2013). "Carry." *NBER Working Paper No. 19325*, August 2013. JEL F3, G1.

## The question
The concept of "carry" — the return earned if prices stay constant — has been studied almost exclusively for currencies (where it is the interest-rate differential). Can it be **generalised** to any asset and used as a **model-free, ex-ante predictor** of returns? If `return = carry + E(price appreciation) + shock`, then under the expectations hypothesis price appreciation should offset carry (constant expected return). Empirically, does carry instead predict returns — across global equities, bonds, currencies, commodities, US Treasuries, credit, and equity index options?

## Method & data
- **Definition:** for a fully-collateralised futures position, carry `C = (S − F)/F` (spot minus futures, scaled). Equity carry ≈ expected dividend yield − local risk-free; commodity carry ≈ convenience yield − rf (computed from the **slope of the futures curve**, near vs next contract); bond carry ≈ yield-curve slope / roll-down; currency carry = rate differential. All measured **ex-ante from futures prices**.
- **Data:** **9 asset classes** via futures/forwards, broad cross-sections, **sample Jan 1973 – Sep 2012** (~40 years), monthly. Includes "new" cross-sections never tested for carry: US Treasuries across maturities (buckets 1–12, 13–24, …, 61–120 months), US credit portfolios, and US equity index options across moneyness.
- **Strategies:** within each asset class, **long high-carry / short low-carry** zero-cost portfolio (and a coarser region/group version). A **diversified global carry factor (GCF)** = inverse-volatility-weighted average across asset classes. Also: (1) **decomposition** of carry returns into a *passive* (always long high-average-return securities) and a *dynamic* (timing variation in carry) component; (2) **predictive panel regressions** of future returns on carry; (3) **time-series timing** strategies (long when carry > its mean); (4) **drawdown/expansion** analysis vs a GDP-weighted **global recession indicator** (NBER-style).

## Key findings (with numbers)
- **Carry works everywhere.** All carry strategies in all 9 asset classes have significantly positive returns. Sharpe ratios range from **0.37 (call options) to 1.80 (put options)**, averaging **~0.74**. Every carry strategy beats a passive long in its own asset class (passive average Sharpe only **0.21**).
- **Diversified GCF: Sharpe 1.10.** The cross-asset diversified carry factor earns **annualised Sharpe ≈ 1.1**, vs **0.47** for a diversified passive long — large diversification gains because cross-asset carry correlations are near zero (except bond level vs slope).
- **Skewness is NOT universal.** Currency, commodity, fixed-income and (especially) options carry have negative skewness; but **equities, US Treasuries, and credit carry have positive skewness**, and the **diversified GCF has skewness near zero** and smaller tails than a diversified passive book — a direct challenge to the "carry premium = crash-risk compensation" story.
- **Predictive coefficient ≈ 1.** Carry predicts future returns with a positive coefficient in every asset class; for most, the coefficient is statistically indistinguishable from **1** (carry does not predict price changes → you earn exactly the carry). >1 in some cases (price moves *add* to carry); **<1 for commodities and options** (carry predicts negative future price changes).
- **Dynamic component matters.** The dynamic (timing) part of carry contributes **most** of equity/fixed-income/options carry returns and **~half** of Treasury/currency/credit/commodity carry returns → carry varies meaningfully over time, not just a static long-short tilt.
- **Drawdowns = global recessions.** The three biggest GCF drawdowns — **Aug 1972–Sep 1975, Mar 1980–Jun 1982, Aug 2008–Feb 2009** (plus May 1997–Oct 1998) — all coincide with global recessions. The global recession indicator averages **0.33 during carry drawdowns vs 0.19 in expansions**, and *every* asset-class carry strategy does poorly together in drawdowns (shared bad states).

## Mechanism
Carry is a **discount-rate signal**: if expected returns rise while cash flows are fixed, prices fall and carry rises (Campbell-Shiller logic), so high carry ⇒ high expected return — consistent with time-varying risk premia in macro-finance models. The cross-asset commonality of carry *drawdowns* in global recessions suggests part of the premium is compensation for a **global recession / funding-squeeze risk** that hits all carry books at once — but the near-zero skewness of the diversified book means it is **not** simply currency-style crash risk. The puzzle (very high diversified Sharpe with low skew/kurtosis) is hard for standard consumption/disaster models and points toward limited-arbitrage + funding-liquidity explanations.

## -> Gravity application
This is a **core A5 (carry + risk-switch) generalisation and a multi-asset portfolio template** — it tells Gravity that "carry" is a universal, ex-ante, model-free expected-return signal it can compute for **every market it trades (FX, equity, bonds)**, not just FX.
1. **A5 universal carry signal (direct):** Gravity should compute carry the same way across its FX, equity-index, and government-bond legs (rate differential / forward-curve slope / dividend-yield-minus-rf). This gives a **price-side expected-return prior** to combine with the flow-side detection: when detected inflow *and* positive carry agree, conviction is highest.
2. **Diversify carry across asset classes (portfolio layer):** the jump from ~0.7 to **1.1 Sharpe** by combining low-correlation carry books across asset classes is exactly the diversification Gravity wants — run FX-carry, bond-carry, and equity-carry sleeves together and inverse-vol weight them.
3. **Decompose static vs dynamic (don't pay for the passive tilt):** Gravity should separate the *dynamic* (timing) component of any carry/flow signal from the *passive* always-long-high-yield tilt — the dynamic part is where the time-varying alpha lives and is most defensible.
4. **L2 regime gate = global recession indicator:** the GDP-weighted global-recession state (drawdown indicator 0.33 vs 0.19) is a ready-made **macro regime switch** for cutting carry/flow gross — complements the VIX/TED (Brunnermeier) and downstate (Lettau) switches with a slower, fundamentals-based gate.
5. **Tail-risk nuance for A2:** because skewness is *positive* in some asset classes' carry, Gravity should **not** assume every flow/carry book is short-vol; size tails per asset class, and exploit the diversified book's near-zero skew rather than over-hedging.

## Limitations & caveats
- **Carry ≠ flow.** This is a *price/yield-based* expected-return predictor, not a flow-detection method — it informs Gravity's price-side prior and portfolio construction, not the L1 flow sensor.
- High Sharpe ratios are **gross of realistic transaction costs, funding, and limits-to-arbitrage** (the authors note carry faces larger costs than passive); options/Treasury carry especially may be hard to capture net.
- Survivorship / data-construction issues in long futures histories; some series are synthetic before liquid futures existed.
- The drawdown ↔ recession link is descriptive (a recession indicator average), not a tradable timing model.
- Universe is **developed/liquid futures markets**; thin coverage of the EM / Asian names central to Gravity's mandate, where carry is real but tradability and crash behaviour differ.

## Verdict
**Core.** The defining generalisation of carry and a direct template for Gravity's multi-asset A5 sleeve and portfolio construction. Cite it whenever Gravity computes carry across FX/bonds/equities as a price-side prior, inverse-vol-combines carry books for diversification, separates dynamic from passive carry, or uses a global-recession regime gate. Pair with Brunnermeier et al. (crash/liquidity) and Daniel-Hodrick-Lu (what carry risk really is) for the full picture.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
