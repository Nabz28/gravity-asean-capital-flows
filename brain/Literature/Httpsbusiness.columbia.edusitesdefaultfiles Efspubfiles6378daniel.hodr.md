---
title: "The Carry Trade: Risks and Drawdowns"
authors: "Kent Daniel, Robert J. Hodrick, Zhongjin Lu"
year: 2017
venue: "Critical Finance Review, 6: 211-262"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [portfolio-sorts, GMM, factor-regression, risk-rebalancing, mean-variance-optimization, drawdown-analysis]
alpha: [A5, A2, L2, L4]
markets: [global]
relevance: 4
pdf: "research/papers/httpsbusiness.columbia.edusitesdefaultfiles-efspubfiles6378Daniel.Hodrick.Lu.Carry20Trade.Critical20Finance20Review.2017.pdf"
tags: [gravity/lit]
---

# Daniel Hodrick Lu 2017 — Carry: Dollar vs Dollar-Neutral
> **One-line:** Decomposing the G10 carry trade, the *dollar-neutral* leg carries the downside risk (negative skew, equity/bond-factor exposure) while the *dynamic dollar* leg (EQ-D$) earns the bulk of the premium with minimal skew and **no** factor exposure or downside risk — and longer-horizon negative skew comes from *time-varying autocorrelation* (strings of losses), not single crashes.

## Citation
Daniel, K., Hodrick, R.J. & Lu, Z. (2017). "The Carry Trade: Risks and Drawdowns." *Critical Finance Review*, 6: 211-262. DOI:10.1561/104.00000051. JEL F31, G12, G15.

## The question
Are currency carry-trade premiums compensation for priced risk (downside/skewness/factor exposure), or are they partly an anomaly? And specifically: does decomposing the standard carry trade into a **dollar-carry** component (time-varying USD exposure) and a **dollar-neutral** component reveal that they have fundamentally different risk profiles?

## Method & data
- **G10 currencies**, monthly, **Feb 1976–Aug 2013** (451 months); carry implemented in forward FX. Daily data used for drawdown analysis.
- Strategy variants: equal-weight (EQ), spread-weighted (SPD), risk-rebalanced (-RR), and a sequential conditional **mean-variance optimized** (OPT) strategy using an estimated currency covariance matrix.
- Decomposition of EQ carry into **EQ-$ (dollar)** and **EQ-0$ (dollar-neutral)** components; plus a dynamic **EQ-D$** built on conditional dollar exposure.
- Asset-pricing tests: GMM (Newey-West 3 lags) regressions on FF3 equity factors (Mkt, SMB, HML), bond factors, FX factors (DOL, HML-FX), and downside-risk betas (Lettau et al. 2014 / Jurek 2014 frameworks). Drawdown / maximum-loss distributions from daily data.

## Key findings (with numbers)
- **Baseline EQ Sharpe = 0.78** (SE 0.19), 1976:02-2013:08. Spread-weighted risk-rebalanced (SPD-RR) Sharpe up to **1.02** (0.19).
- Mean annualized returns: OPT 2.10% (0.47), EQ 3.96% (0.91), SPD 6.60% (1.31). All statistically significant.
- All strategies **significantly negatively skewed**; OPT most negative at **−0.89** (0.34); positive excess kurtosis throughout. Min monthly returns −4.01% (OPT) to −7.26% (SPD).
- **Base currency matters:** USD-base EQ has the highest Sharpe (0.78); non-USD base means range 2.42% (CHF) to 4.70% (NZD).
- **Decomposition (the headline):** ~**60% of the EQ premium is the dollar (EQ-$) component**. The dynamic **EQ-D$** earns a large premium *not* explained by (small, insignificant) factor exposures and has *insignificant* negative skew. The **dollar-neutral EQ-0$** is where the negative skew, equity- and bond-factor exposure, and downside risk live.
- **Downside risk** explains the *dollar-neutral* component but NOT the dollar component — yet the dollar component drives most of the return.
- **Drawdowns:** large and persistent; longer-horizon negative skew arises from *time-varying daily return autocorrelation* (sequences of losses), contradicting the "steamroller / single-crash" narrative.

## Mechanism
Carry violates UIP: high-rate currencies trade at forward discounts and (on average) don't depreciate enough to offset the differential. The *dollar* component is a dynamic bet on aggregate USD strength/weakness (driven by US vs rest-of-world rate levels) and behaves like a near-factor-neutral premium. The *dollar-neutral* cross-currency component is the classic risk-bearing carry that loads on equity-market crashes and skewness. Tail losses accumulate through autocorrelated daily losses (regime persistence), not lightning strikes.

## -> Gravity application
Informs **A5 (carry + risk-switch)** and **L2 (regime-detector) / L4 (portfolio)**. (1) Gravity's A5 should *separate the dollar leg from the cross-sectional leg*: the time-varying dollar bet is a distinct, largely factor-neutral premium and a natural risk-on/risk-off regime variable for L2 — when capital floods into/out of a country, the USD-direction component is part of the price consequence Gravity detects. (2) The cross-sectional dollar-neutral carry is the *risky* leg — pair it with Gravity's L2 regime-detector to switch off / de-lever in down-equity / high-vol regimes (its downside risk is concentrated there). (3) Use **risk-rebalancing and the estimated covariance matrix** verbatim in L4: scaling positions down as vol rises lifted Sharpe from 0.78 to 1.02 and is exactly the volatility-targeting Gravity's execution layer needs. (4) The autocorrelation-of-losses result tells L5/L2 that carry drawdowns are *persistent* — a trailing-loss / momentum-of-losses regime trigger will catch them better than a single-day stop.

## Limitations & caveats
- G10 only — no EM currencies, where carry skew and crash risk are far larger; Gravity's EM focus means these magnitudes are likely conservative.
- It is a *risk-characterization* paper, not a flow paper: it does not detect or measure capital flows, only the price premium they coexist with.
- Premiums are unconditional averages over 37 years; transaction costs and EM-specific frictions (capital controls, intervention) are not modeled.
- The "dollar component has no factor exposure" conclusion partly rests on rejecting a specific affine model rather than proving the absence of any priced risk.

## Verdict
**Supporting.** A rigorous decomposition that tells Gravity *how to structure and risk-manage the A5 carry leg* — split dollar vs dollar-neutral, regime-gate the risky leg, vol-target the book — but it is G10/risk-side and contains no flow-detection content of its own.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
