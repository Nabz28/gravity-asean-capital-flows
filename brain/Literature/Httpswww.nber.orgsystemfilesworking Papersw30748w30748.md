---
title: "The Disappearing Index Effect"
authors: "Robin Greenwood, Marco C. Sammon"
year: 2022
venue: "NBER Working Paper No. 30748 (December 2022)"
type: literature-note
category: "Index Rebalancing & Mechanical Flows Index"
methods: [event-study, abnormal-return, cross-sectional-regression, fund-holdings-classification]
alpha: [A4, A1, L1, L5]
markets: [USA]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw30748w30748.pdf"
tags: [gravity/lit]
---

# Greenwood & Sammon 2022 — The Disappearing Index Effect

> **One-line:** The S&P 500 index-inclusion abnormal return **collapsed from +7.6% (1990s) to +0.8% (2010s)** — and deletions from −16.6% to −0.6% — **even as indexed AUM kept rising to 7–13%**, because the market *learned to provide liquidity*: arbitrageurs front-run, ~80% of adds are now MidCap "migrations" with offsetting flows, trading costs fell ~10×, and the demand shock is absorbed by active institutions — a textbook McLean-Pontiff anomaly decay that warns Gravity that **a mechanical-flow edge erodes once it's well-known**.

## Citation
Greenwood, R. & Sammon, M. C. (2022). "The Disappearing Index Effect." *NBER Working Paper No. 30748*, December 2022. JEL G1, G10, G14, G4.

## The question
The classic index-inclusion effect (Shleifer 1986; Harris-Gurel 1986) is the cleanest evidence that **uninformed demand moves prices** (downward-sloping demand curves). A constant-elasticity demand curve hit by a growing indexed-AUM shock predicts the **price impact should grow** over time. Instead it **shrank to zero**. Why? And what does its disappearance say about market efficiency / the elasticity of aggregate demand?

## Method & data
- **Events:** S&P 500 additions and deletions **1980–2020** from Siblis Research (announcement date + effective date), matched to CRSP (752/755 adds, 749/750 deletes matched); pre-1990 from Barberis-Shleifer-Wurgler (2005).
- **Abnormal return:** ARᵢₜ = Rᵢₜ − R_{S&P500,t}. **Total return** = cumulative market-adjusted return from day before announcement to day after implementation (adds avg 4.8 days announce→effective; deletes 5.8). Split into announcement-window and effective-day returns.
- **Index-tracker identification:** Thompson S12 quarterly mutual-fund/ETF holdings. A fund is an "S&P 500 tracker" if it performs ≥50% of index-tracking trades per year; **Net Trading** = 100 × (shares held t+1 − shares held t−1)/shares outstanding.
- **Composition test:** regress Total Return on lagged **turnover, size-relative-to-index-cap, 12-month return volatility** + era dummies (Fama-French 2001 style) to test whether changing add/delete characteristics explain the decline.

## Key findings (with numbers)
- **Inclusion effect by decade:** **3.42% (1980s) → 7.6% (1990s) → 5.21% (2000s) → 0.8% (2010s, statistically zero).** The 2010s/2020 uptick is **entirely Tesla** (Nov 2020, largest-ever add at >2% of index cap; +5.2% announcement, +4.5% implementation); **ex-Tesla the 2020 add effect was −3 bp**.
- **Deletion effect:** **−4.6% (1980s) → −16.6% (1990s) → −12.3% (2000s) → −0.6% (2010s, statistically zero).**
- **Indexation rose the whole time:** tracker net buying of adds went from ~0% of shares outstanding (early 1990s) to **>6%**; selling of deletes to ~8%. Authors call this a **lower bound** (excludes direct replicators, pensions, shadow indexers); sell-side puts S&P 500 indexed share at **~13% in 2022**.
- **No event-level relationship:** regressing inclusion returns on mechanical buying gives a **negative slope, R² ≈ 2% (adds), ≈ 6% (deletes)** — bigger forced buying does *not* mean bigger price impact.
- **Five explanations, weighed:**
  1. *Composition* (smaller adds relative to index, lower vol) — partial, can't fully account post-2010.
  2. *Lower trading costs* — value-weighted bid-ask spreads fell **~10×** from early-1990s to late-2010s; implementation shortfall down sharply — but timing predates the effect's disappearance, so not the whole story.
  3. *Smaller net shock via migrations* — MidCap→500 "migrations" rose from **~40% of adds (1990s) to >80%**; migration adds went from +6.7% (mid-1990s) to **−2.3% (late 2010s)** while direct adds fell to +2.2%; index-fund buying is offset by S&P MidCap-tracker selling.
  4. *Predictability / front-running* — more of the total return now occurs **before** announcement; "largest eligible firm" is a better predictor — arbitrageurs anticipate and trade ahead.
  5. *Better liquidity provision* — Wall Street index desks (UBS, Goldman); volume on the effective date rose from **15% (1990s) to ~30% (2010s)** of surrounding monthly volume; total institutional ownership **barely moves** around index changes → active institutions sell to passive buyers.

## Mechanism
In the 1980s index changes were unanticipated, index funds small, mispricing real. As indexed AUM grew the *opportunity* deepened, so **sophisticated capital moved in to supply liquidity** — front-running inclusions, building MidCap/500 migration offsets, and standing ready to trade against indexers. The anomaly **declined precisely because it became well-recognized** (McLean & Pontiff 2016). The demand curve is still downward-sloping in the cross-section, but the *event* now has an elastic supply response.

## -> Gravity application
This is a **decay/limits warning for A4 and a design lesson for L1/L5** — the single most important "don't get fooled" paper for mechanical-flow alpha.
1. **A4 mechanical-flow alpha is perishable.** The cleanest mechanical-flow event in finance **went to zero** as it became predictable and crowded. Gravity's index-rebalancing/mechanical sleeve (A4) must assume **edge decays with publicity and crowding**, and continuously re-estimate effect size rather than trust historical magnitudes.
2. **Net, not gross, demand is what moves price.** The migration result (offsetting 500-add / MidCap-delete flows) is the key subtlety: Gravity must compute the **net cross-index demand shock** for any forced-flow event (e.g. a country graduating EM→DM in MSCI is simultaneously *added* to DM trackers and *deleted* from EM trackers). Gross inclusion flow overstates the tradable signal.
3. **Front-running window = where the return lives now.** Increasingly the abnormal return accrues **before** the official announcement/effective date. Gravity's L1 should target the **anticipation window** (predict the constituent change) rather than trade the mechanical effective-date print, which is now arbitraged away.
4. **L5 validation discipline.** Any Gravity backtest of mechanical-flow alpha must be **time-split** — an effect strong in 1995–2005 may be dead by 2015. Report effect size *by sub-period* and against an indexed-AUM trend, exactly as this paper does, or risk shipping a dead anomaly.

## Limitations & caveats
- **US S&P 500 only** — the *direct* result is about one index in one market; the cross-border MSCI/FTSE analogue (Gravity's actual interest) is argued by analogy, not estimated here.
- Tracker identification is **coarse** (quarterly, often-stale S12 holdings; SPY only annual pre-2008) → net-trading estimates are a lower bound; magnitudes uncertain.
- "Front-running" and "better liquidity provision" evidence is **suggestive, not dispositive** (the authors say so) — multiple explanations co-exist and aren't cleanly separated.
- It documents **disappearance of the *average* effect**, not absence of cross-sectional opportunity — large idiosyncratic adds (Tesla) still move a lot.

## Verdict
**Core (limits / decay anchor for A4)** — the definitive cautionary result that mechanical-flow price impact erodes once anticipated and crowded, plus the net-vs-gross-flow (migration) insight that directly shapes how Gravity must measure forced cross-index flows. Load-bearing for A4 design, L1 anticipation-window targeting, and L5 sub-period validation. Cite wherever Gravity claims a mechanical-flow edge or sizes an index-rebalancing trade.

**Category:** [[Index Rebalancing & Mechanical Flows Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
