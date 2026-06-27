---
title: "Can ETFs Increase Market Fragility? Effect of Information Linkages in ETF Markets"
authors: "Ayan Bhattacharya, Maureen O'Hara"
year: 2016
venue: "NBER Summer Institute 2016 (working paper)"
type: literature-note
category: "ETF & Fund Flows Index"
methods: [theory-model, Kyle-auction, microstructure, herding-equilibrium, case-study]
alpha: [A3, A4, A2, L1, L3]
markets: [global, GRC]
relevance: 4
pdf: "research/papers/httpsconference.nber.orgconfer2016SI2016APBhattacharya_OHara.pdf"
tags: [gravity/lit]
---

# Bhattacharya & O'Hara 2016 — ETFs, Information Linkages & Fragility
> **One-line:** When the underlying is hard-to-trade, informed trading migrates to the ETF and underlying market-makers *learn from the ETF price* imperfectly — so idiosyncratic shocks propagate across unrelated constituents and speculators herd on the systematic factor; the Greek-ETF (GREK) natural experiment shows constituent-ETF correlation of 0.54-0.77 while Athens was closed, collapsing to 0.30-0.37 after it reopened.

## Citation
Bhattacharya, A. & O'Hara, M. (2016). "Can ETFs Increase Market Fragility? Effect of Information Linkages in ETF Markets." NBER SI 2016 Asset Pricing.

## The question
What is the risk of listing ETFs on *hard-to-trade* assets (EM equities, HY/sovereign bonds, country baskets)? Do such ETFs absorb or amplify shocks, and through what microstructure mechanism? Specifically, can ETF-to-underlying information linkages create (i) market instability — propagation of non-fundamental shocks — and (ii) rational herding?

## Method & data
- A tractable theoretical model: ETF tracks a weighted basket of N underlying assets; each market is a **Kyle (1985)-style auction**. Informed trading can occur in the ETF and/or the underlying, but access is *asymmetric/asynchronous* (licensing barriers, physical-delivery, OTC bond illiquidity, non-overlapping trading hours, or an underlying market that closes while the ETF stays open).
- Market makers in each underlying market rationally extract information from the ETF price; the paper solves for equilibrium prices, posterior variances, and a short-horizon **herding equilibrium**.
- Illustrative natural experiment: **GREK** (Greek ETF on NYSE) during the **29 Jun-2 Aug 2015** Athens-exchange/Lyxor shutdown, when GREK + foreign listings/ADRs of constituents kept trading.

## Key findings (with numbers)
- **Prop. 1-2 (instability):** the underlying MM cannot separate ETF price moves into "pertinent to my asset" vs "irrelevant"; an idiosyncratic shock ηj to asset j leaks into the price of *unrelated* asset i via the ETF channel -> the ecosystem becomes more coupled (6,100+ ETFs globally amplify this).
- **Prop. 3:** shock propagation is *higher for high-beta assets* (systematic factor has more weight, so MM leans harder on ETF order flow).
- **Prop. 4:** shock propagation is *higher for assets with larger weight in the ETF*.
- **Prop. 5 / Cor. 1:** ETF order flow *does* reduce MM posterior variance (a benefit) — aggregate-basket prices move *closer* to fundamentals, but individual assets suffer *persistent* distortions.
- **Prop. 6 (herding):** with short-horizon strategies, an equilibrium exists where all speculators trade only on the **systematic-factor signal** (Keynesian beauty contest); in it, prices contain *no idiosyncratic fundamental information* and markets are maximally coupled.
- **GREK evidence:** top-3 constituents = ~45% of the ETF (Coca-Cola HBC 25.05%, Hellenic Telecom 9.94%, Nat'l Bank of Greece 9.36%), with *very different* Greece exposure (5%/44%/64% of revenue domestic) — yet while Athens was closed, GREK-NBG corr = **0.767**, GREK-CCH = **0.540**; after reopening (Aug 3-Dec 31) these fell to **0.371 / 0.298**. "Tail wags the dog."

## Mechanism
With a hard-to-trade underlying, the ETF becomes the venue for informed trading and price discovery. Underlying MMs back out information from ETF order flow but can't filter out the noise/other-asset component, so non-fundamental and cross-asset shocks propagate. When MMs can't instantly synchronize via arbitrage, staggered information flow makes short-horizon speculation profitable, and the common signal everyone trades on is the systematic factor -> herding -> excess comovement unhinged from fundamentals.

## -> Gravity application
Directly informs **A3 (lead-lag / spillover), A4 (mechanical flows), and L1/L3** for Gravity's EM/country-ETF universe — the paper's "hard-to-trade underlying" is *exactly* Gravity's setting (EWZ, EIDO, EWM, EPOL… on illiquid EM constituents). (1) The ETF price *leads* the underlying basket when the underlying is hard-to-trade or closed — so Gravity's L1 can use the **US-listed country-ETF price/flow as a real-time nowcast of the foreign market** (the GREK closed-market case is the cleanest example; relevant for time-zone-offset markets like IDX vs US session). (2) Props 3-4 give a *concrete cross-sectional ranking*: the constituents most distorted by ETF-borne flow are **high-beta, high-ETF-weight** names — Gravity's A2 should target those for the fade/reversal trade. (3) The herding-on-the-systematic-factor result warns L2/L3 that in stress regimes idiosyncratic signals vanish and everything trades on one beta — Gravity should *expect comovement to spike and dispersion to collapse* in risk-off, and size the spillover (A3) trade accordingly.

## Limitations & caveats
- Pure theory; the GREK example is explicitly "heuristic, not rigorous empirical validation" (n=1 episode, ~5 weeks, 2-3 constituents).
- One-period Kyle framework; herding holds only in a "limited but non-empty" set of parameter scenarios.
- No P&L, no Sharpe — gives *direction and cross-sectional targeting* but no calibrated trade.
- Assumes the specific asymmetric-access structure; where the underlying is liquid and synchronously tradeable the effects shrink.

## Limitations note for Gravity
The model justifies *using ETF flow as a leading sensor and targeting high-beta/high-weight names*, but the magnitudes must be calibrated empirically from Gravity's own data (Brown-Davies-Ringgenberg and Da-Shive supply that calibration).

## Verdict
**Supporting.** The microstructure *theory* behind Gravity's whole premise — that mechanical/ETF flow on hard-to-trade EM underlyings creates detectable, tradeable price consequences and lead-lag — with a vivid closed-market illustration; not itself a strategy, but it tells L1/A3 *where* the signal lives and *which constituents* to trade.

**Category:** [[ETF & Fund Flows Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
