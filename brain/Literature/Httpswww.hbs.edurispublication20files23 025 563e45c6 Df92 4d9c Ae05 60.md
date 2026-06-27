---
title: "The Disappearing Index Effect"
authors: "Robin Greenwood, Marco Sammon"
year: 2023
venue: "Harvard Business School Working Paper 23-025 (rev. Nov 2023); later Journal of Finance"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [event-study, cumulative-abnormal-returns, cross-sectional-regression, demand-elasticity-estimation]
alpha: [A4, L1, L5]
markets: [USA]
relevance: 5
pdf: "research/papers/httpswww.hbs.edurisPublication20Files23-025_563e45c6-df92-4d9c-ae05-608d4d0acab1.pdf"
tags: [gravity/lit]
---

# Greenwood 2023 — The Disappearing Index Effect

> **One-line:** The S&P 500 addition return collapsed from 7.4% (1990s) to 1.0% (2010s) and the deletion effect from −16.1% to −0.6%, *despite* indexation rising to ~7% of market cap — the demand multiplier M fell ~20× because liquidity provision, MidCap "migrations," and front-running absorbed the mechanical shock.

## Citation
Greenwood, R., & Sammon, M. (2023). *The Disappearing Index Effect.* HBS Working Paper 23-025, revised November 2023.

## The question
Index-inclusion price pressure was the canonical evidence for downward-sloping (inelastic) demand curves. If more dollars track the index, the price impact of a forced buy should grow. Yet it has shrunk to zero. Why did the S&P 500 index effect disappear, and what does it mean for market efficiency / demand elasticity?

## Method & data
- **Events:** S&P 500 additions and deletions, **1980–2020**, from Siblis Research (announcement + effective dates); matched to CRSP. 732/736 additions and 726/731 deletions matched for 1990–2020; pre-1990 from Barberis et al. (2005). Filters remove spin-offs, M&A-contaminated cases, and unmatched S12 holdings.
- **Index trackers:** Thompson S12 quarterly mutual-fund/ETF holdings; a fund is an "S&P 500 tracker" if it does ≥50% of index-tracking trades/year. Net tracker trading scaled by shares outstanding. MidCap 400 trackers identified by name + 99.5% return correlation.
- **Outcome:** CAR(i,t) = R(i,t) − R(S&P500,t), measured t−1 day before announcement to t+1 day after implementation (avg gap 4.8 days additions / 5.8 deletions).
- Four explanations tested: (1) changing composition, (2) MidCap migrations (net demand mismeasurement), (3) front-running/predictability, (4) increased liquidity / lower multiplier M (M = −1/elasticity in PriceImpact = M × D).

## Key findings (with numbers)
- **Addition effect by decade:** 3.4% (1980s) → **7.4% (1990s)** → 5.2% (2000s) → **1.0% (2010s, insignificant)**. Ex-Tesla, 2020 average inclusion effect was −3 bps.
- **Deletion effect:** −4.6% (1980s) → **−16.1% (1990s)** → −12.4% (2000s) → **−0.6% (2010s, insignificant)**.
- **Net tracker trading grew** from ~0% of shares outstanding (early 1990s) to **>6% for additions / ~8% for deletions** — i.e., the demand shock D *grew* while the return shrank. Regression of inclusion return on net purchases: negative slope, **R² only 2% (additions), 6% (deletions)** — Eq. (1) M×D relationship has broken.
- **Composition** explains only a small portion (Tesla — largest-ever addition at >2% of index, +5.2% announce / +4.5% implement — drives the 2020 uptick).
- **Migrations:** rose from ~50% of additions in the 1990s to **>70%** today; MidCap→S&P 500 migration triggers offsetting MidCap-fund selling, shrinking net D. Direct additions returned 10.2%/8.8%/5.4% across the late-90s/2000s/2010s; migrations returned 6.7%/2.7%/**−1.8%**.
- **Multiplier M** declined by a factor of **~20** for additions (even more for deletions) even after correcting D for migrations.
- **Front-running:** pre-announcement CAR up to day −1 rose 9.6% (90s) → 14.2% (2000s) → 18.7% (2010s) — consistent with more anticipation, but evidence is "mixed/limited"; could equally be S&P adding better performers.
- **Liquidity:** total institutional ownership barely moves around index changes even though trackers buy ~7-8% — active institutions are *providing liquidity* to indexers. Other index families (Russell 1000/2000, Nasdaq 100, S&P mid/small) show similar but weaker declines; Russell additions' decline is not statistically significant.

## Mechanism
Once mechanical index demand became large, predictable, and recurring, it stopped being a price-mover: arbitrageurs front-run it, offsetting MidCap flows net it out, and active managers stand ready to sell into the forced buying. The anomaly decayed exactly as McLean-Pontiff predict — anomalies shrink once well recognized. Demand curves look much *more elastic* for well-known, anticipated flows.

## -> Gravity application
A crucial **anti-naïveté guardrail for A4** and a **validation (L5)** prior. Gravity trades the *price consequence* of detected flow — this paper says: **mechanical, fully-anticipated, large, recurring flows have near-zero price impact in deep modern markets.** Practical implications: (1) Index-rebalancing/mechanical-flow alpha (A4) survives mainly where the flow is *less* anticipated, the offsetting cross-index demand is small, and liquidity provision is thin — i.e., **EM/frontier country reclassifications and newly-tracked indices**, not the S&P 500. (2) Net the demand shock for *offsetting* flows (the MidCap-migration analog = simultaneous up-tier/down-tier index moves) before sizing a trade; raw forced-buy size badly overstates impact. (3) Use the M-decline result to **time-decay** any mechanical-flow signal: backtest whether the country's index effect has already been arbitraged away before deploying capital. (4) For L1 flow-sensor calibration, the flow→price elasticity is regime- and market-dependent, not a constant — fit it per country/era, don't assume Gabaix-Koijen inelasticity everywhere.

## Limitations & caveats
- US-only; the disappearance is specific to deeply-arbitraged S&P 500. The paper itself implies EM index effects may still be alive (weaker/insignificant declines elsewhere).
- No position-level data → front-running is inferred from pre-event returns, with an unresolved endogeneity (S&P may add recent winners).
- Tracker AUM is a *lower bound* (excludes direct replicators, pensions, shadow indexers); sell-side estimates ~13% vs the paper's ~7%, so true D — and thus the M decline — could be even larger.
- Migrations dataset starts 1995 (MidCap), limiting pre-90s decomposition.

## Verdict
**Core.** It is the single most important sanity check on Gravity's A4 thesis: it tells us *where mechanical-flow alpha is dead* (deep, anticipated US indices) and *where to hunt for it* (less-arbitraged country/EM index events), and mandates netting offsetting flows and fitting flow-elasticity per market rather than assuming it.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
