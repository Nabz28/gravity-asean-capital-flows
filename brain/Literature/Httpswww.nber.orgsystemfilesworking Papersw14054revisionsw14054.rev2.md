---
title: "Do Peso Problems Explain the Returns to the Carry Trade?"
authors: "A. Craig Burnside, Martin S. Eichenbaum, Isaac Kleshchelski, Sergio Rebelo"
year: 2008
venue: "NBER Working Paper No. 14054 (rev. Jan 2010); Review of Financial Studies"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [currency-options-hedging, two-pass-cross-sectional-GMM, SDF-estimation, peso-state-identification, Sharpe-ratio-analysis]
alpha: [A5, L2, L4]
markets: [global]
relevance: 5
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw14054revisionsw14054.rev2.pdf"
tags: [gravity/lit]
---

# Burnside 2008 — Do Peso Problems Explain the Carry Trade?

> **One-line:** The equally-weighted FX carry trade earns a Sharpe ratio of ~0.91 (vs 0.37 for US equities) uncorrelated with standard risk factors; option-hedging away the tail removes the alpha — so the carry premium is compensation for a rare "peso" event that did NOT occur in sample, where the SDF is ~106× its normal value rather than where losses are catastrophic.

## Citation
Burnside, A. C., Eichenbaum, M. S., Kleshchelski, I., & Rebelo, S. (2008). *Do Peso Problems Explain the Returns to the Carry Trade?* NBER Working Paper 14054, rev. January 2010.

## The question
The carry trade (borrow low-yield currencies, lend high-yield) earns large, persistent payoffs uncorrelated with traditional risk factors. Is this a free lunch, a risk premium, or a "peso problem" (compensation for a rare disaster that happens not to have materialized in the sample)? And if a peso problem, is the rare state characterized by *huge negative carry payoffs* or by a *high marginal-utility / high-SDF state*?

## Method & data
- **Data:** spot + 1-month forward rates from Datastream for the Euro + 20 countries, daily→monthly, **Jan 1976 – Jul 2009** (USD base over the full span via GBP cross-rates; bid/ask available vs USD from 1997). London interbank rates for 17 currencies. **Options:** CME put/call on USD-futures (AUD, CAD, EUR, JPY, CHF, GBP), 1987–2009; plus JP Morgan 1-month at-the-money implied vols for 11 currencies, 1995–2009.
- **Strategy:** equally-weighted portfolio carry trade via forwards; **hedged carry trade** = forward position + protective call/put so the position is immune to large adverse moves (peso events). Equivalent stock-market exercise: long S&P 100 financed at T-bill vs the same hedged with ATM puts.
- **Identification:** under a peso partition (non-peso states Ω_N + peso state with payoff z' and SDF M'), the difference between hedged and unhedged average payoffs identifies z' (peso-state carry loss) and M'/E_N(M) (peso-state SDF multiple). Cross-sectional GMM with the 25 Fama-French portfolios + carry/hedged-carry to test which SDFs price the strategies.

## Key findings (with numbers)
- **Carry Sharpe ratios (annualized):** equally-weighted portfolio **0.748** (GBP base, no costs), **0.507** with transaction costs; **0.865 / 0.694** with USD base. In the long USD sample, portfolio Sharpe **0.911** vs average single-currency 0.442 (huge diversification gain) and vs US stock market **0.373**.
- **No risk-factor correlation (unhedged):** carry payoffs have covariance with consumption growth, market return, and Fama-French factors statistically indistinguishable from zero → standard risk models fail to price the unhedged carry trade (cross-sectional R² negative for most).
- **Hedging kills the alpha:** the hedged carry trade remains *profitable* on average (cumulative payoff only modestly below unhedged, less volatile), but its **risk-adjusted payoff (alpha) is not significantly different from zero** under the Fama-French model; FF R² for hedged ≈ explains it. Annualized: unhedged carry 3.0% → hedged 1.6% (small drop), whereas unhedged *equity* 6.9% → hedged equity **−4.8%** (large drop). Hedging barely dents carry but guts equity — equities load on the peso/disaster state much more.
- **Peso-state estimates:** peso-state carry loss **z' = −0.0198/month** (SE 0.0055; 2-SE band −0.009 to −0.031) — only ~1.25 SD below mean payoff, i.e. *not* a catastrophic carry loss. The peso state is instead a **high-SDF** state: **M'/E_N(M) ≈ 106** (SE 38) from carry data, and **≈ 82** independently from the equity strategy (statistically indistinguishable) — one common SDF multiple prices both the equity premium and the carry premium. Implied peso-state equity payoff x' = −0.188 (~10× larger than z').
- Robust to FF-correlated hedged payoffs (z' = −0.0224) and to multiple-peso-event extensions.

## Mechanism
The carry premium is not compensation for *in-sample* risk (covariance with measured factors is zero). It compensates for a rare state that traders dread — but the dread is about *high marginal utility* (high SDF), not about the carry trade itself losing enormously. In that bad state equities crash hard (x' ≈ −19%) while carry loses only modestly (z' ≈ −2%); because the SDF is ~100× normal there, even the modest carry loss is heavily penalized, rationalizing the average premium. Option prices reveal this latent tail that historical returns alone cannot.

## -> Gravity application
Direct foundation for **A5 (carry + risk-switch)** and Gravity's **L2 regime-detector / L4 risk-management**. Concrete uses: (1) Carry is a real, large, diversifiable edge (portfolio Sharpe ~0.9) that Gravity should harvest cross-sectionally across its 30-country universe — but it is *tail-risk-funded*, so size it as a **risk-switch** strategy that the L2 regime-detector cuts in "risk-off" states, not a constant carry book. (2) **Use currency-option prices (implied vol / risk-reversals) as a forward-looking peso-state sensor** in L1/L2: the gap between hedged and unhedged carry, and the option-implied tail, tells Gravity when the latent disaster is being repriced — exactly the "risk-switch" trigger. (3) For L4, the hedged-carry construction is a *deployable execution template*: cap drawdowns with protective options, accepting a small premium give-up (carry only fell 3.0%→1.6% when hedged) to immunize against the peso crash. (4) The M'≈100 SDF result reinforces (with the Burnside 2007 comment, same lead author) that carry alpha is *not* explained by consumption risk — treat it as harvestable flow/risk-premium alpha, validated under proper GMM, not as fair compensation.

## Limitations & caveats
- Developed-market currencies only (G10-ish); EM carry — central to Gravity's universe — has fatter, more frequent tails and intervention/capital-control regimes not in this sample.
- Peso-event identification hinges on the assumed partition and on options being correctly priced; the chosen p (peso probability) is imported from Barro et al. (annual 0.014), not estimated here — M'/E(M) scales mechanically with p.
- "No peso event in sample" is a sample-period claim (1976–2009); GFC 2008 is in-sample yet not flagged as the catastrophic carry state, which some find surprising.
- 1-month option horizon; says little about longer-horizon carry dynamics or transaction-cost realism at scale in thin EM option markets.

## Verdict
**Core.** The definitive characterization of *what* the carry premium compensates (a high-SDF rare state, not in-sample risk), it both justifies harvesting carry (A5) and hands Gravity an operational risk-switch sensor (option-implied tail) and a hedged-execution template (L4) — while warning that carry is tail-funded and must be regime-gated.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
