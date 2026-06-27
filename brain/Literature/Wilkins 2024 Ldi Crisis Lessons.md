---
title: "Financial Stability and Monetary Policy: Lessons from the UK's LDI Crisis"
authors: "Carolyn A. Wilkins"
year: 2024
venue: "Griswold Center for Economic Policy Studies (Princeton) Working Paper No. 336 / Hoover Institution Press chapter"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [policy-narrative, event-study, central-bank-case-study]
alpha: [L2, A3, A4, A5]
markets: [GBR]
relevance: 4
pdf: "research/papers/wilkins_2024_ldi_crisis_lessons.pdf"
tags: [gravity/lit]
---

# Wilkins 2024 — Lessons from the UK's LDI Crisis
> **One-line:** A BoE-FPC insider's anatomy of the Sep-2022 gilt "doom loop": a 23 Sep fiscal shock drove **30yr nominal yields +130bps / 30yr real +170bps in 5 days** (a **24% / 38% price drop**), triggering **~£66bn of collateral & margin calls** on leveraged LDI funds against a market trading only **£12bn/day**, forcing **£37bn of gilt sales** and a **£19.3bn temporary-targeted BoE backstop** — the canonical case of a leverage-conditioned, mechanically-amplified forced-flow event with cross-market spillover (2yr swap → 6%, ~40% of mortgage deals pulled).

## Citation
Wilkins, C. A. (2024). *Financial Stability and Monetary Policy: Lessons from the UK's LDI Crisis.* Griswold Center for Economic Policy Studies WP No. 336 (Aug 2024); draft chapter in Bordo, Cochrane & Taylor (eds.), *Getting Global Monetary Policy on Track*, Hoover Institution Press 2025. Author is a BoE Financial Policy Committee external member.

## The question
A policy/lessons retrospective (not an econometric study): why did rapid rate rises *not* break the UK banking system ("the dog that did not bark") but *did* break the LDI/pension sector ("the dog that did bark"), and what does the episode teach about the interaction of monetary policy, financial-stability policy, and nonbank financial intermediation (NBFI)? Five lessons are drawn around predictability of market forces, stress-test design, the compatibility of targeted FS intervention with monetary policy, NBFI liquidity facilities, and FPC/MPC governance.

## Method & data
**Qualitative central-bank case study + event narrative**, drawing on BoE internal data and companion BoE staff research (Henning et al. 2023 "Lifting the Lid on a Liquidity Crisis"; Alexander et al. 2023 "Financial Stability Buy/Sell Tools"; Hauser 2023 speech). No regressions or estimated coefficients of its own — the quantitative content is descriptive event statistics and a structured comparison of FS vs QE purchase design (Table 13.1). Context: BoE MPC raised Bank Rate a cumulative **515bps** Nov-2021→Aug-2023.

## Key findings (with numbers)
- **The shock:** 22 Sep MPC hike (+50bps to 2.25%) + QT plan → orderly +20bps (like US). Then the **23 Sep "Growth Plan" mini-budget** broke the market: **30yr nominal gilt yield +130bps by 28 Sep; 30yr inflation-linked +~170bps** → **−24% / −38%** price drop on 30yr nominals / linkers. The 130bps long-gilt move was **~3× any comparable historical move** and exceeded the **~100bps buffer** LDI funds typically held.
- **The leverage trigger:** end-2021 **£1.4 trillion** in UK LDI strategies (~85% segregated, ~15% pooled), levered via repo and rate derivatives. Yield spike → **~£66bn cumulative collateral (repo, the biggest issue) + variation-margin (derivatives) calls** between 23 and 28 Sep.
- **Illiquidity proof:** in the first days, the huge yield move was driven by **<£5bn of completed sales** — liquidity had evaporated. Market intelligence: **≥£50bn** of further long-gilt sales needed "in short order" vs **£12bn/day** recent average volume (>4× daily volume).
- **Concentration channel:** pension/LDI funds are the largest holders of long-dated **index-linked** gilts → they were the *natural buyers*, so **no one was left to buy** when they all sold the same assets at once.
- **Interconnection/spillover:** 2yr interest-rate swap (used to price mortgages) hit **6%**; **~40% of mortgage deals pulled**. Gilt = core market → spillover to real economy.
- **The intervention (5 principles):** **temporary** (13 trading days, 28 Sep–14 Oct), **targeted** (long nominals, then linkers >3yr from 11 Oct), **backstop pricing** (reserve spread wider than normal, narrower than stress → demand-led, only **£19.3bn** bought, ~⅔ conventional), **orderly unwind** (sales from 29 Nov, fully sold by 12 Jan 2023), **regulatory follow-up** (TPR minimum LDI resilience).
- **Resilience rebuild:** funds cut leverage by **selling £37bn gilts** + **raising ~£33bn** from pension schemes; the market ultimately absorbed **~50% of total sales** with yields "broadly in check". FS purchases were **tiny vs the ~£875bn QE stock** → minimal monetary-policy spillover.
- **Cross-country contrast:** LDI = **80% of UK DB market** vs ~40% US, ~35% EU; Dutch LDI funds (more diversified, less leveraged) did not spark broader stress.

## Mechanism
A **leverage-amplified forced-selling "doom loop"** in a core sovereign market. Leveraged liability hedging (repo/swaps) is stabilising in normal times but **pro-cyclical under a large yield shock**: rising yields → mark-to-market losses → collateral/margin calls → forced gilt sales into a one-way, concentrated, illiquid market → further yield rises → more calls. Three amplifiers: (1) **forced-deleveraging/liquidity** (margin calls >> available cash), (2) **concentration** (correlated positions, LDI funds the only natural linker buyers), (3) **interconnection** (gilt centrality → swaps → mortgages → real economy). The BoE's temporary-targeted-backstop purchase broke the loop by *buying time*, not by easing policy — distinct from QE.

## -> Gravity application
- **L2 regime-detector (primary use):** this is the best plain-language specification of the **state variables** Gravity's regime layer must monitor to flag a forced-flow regime: aggregate sector **leverage** (repo outstanding, derivative notional), the **buffer vs shock size** (yield move relative to the ~100bps margin cushion), **holder concentration** (who is the natural/only buyer of the asset class), and **daily-volume capacity** (required sales ÷ ADV — here >4×). When these line up, a yield shock converts mechanically into a directional forced-flow cascade. Gravity should encode a "fragility score" from these inputs per country/asset.
- **A4 mechanical/deleveraging flows:** confirms (at policy level, complementing the trade-level evidence in [[Boe 2023 Gilt Crisis Anatomy]]) that **leverage predicts forced selling** and the price consequence is large and tradable in the long end and in inflation-linked vs nominal. The £37bn forced sales / £19.3bn backstop / ~50% absorption sequence is a template for sizing flow vs capacity.
- **A3 spillover / A5 risk-switch:** the gilt→swap→mortgage transmission is a concrete spillover map — Gravity's cross-asset signal engine should expect a sovereign-market liquidity break to propagate to FX, rates-swaps and credit, and to flip the risk regime (A5 carry-off / flight-to-quality). The cross-country contrast (UK vs NL vs US) gives a *conditioning variable*: countries where one leveraged investor class dominates an asset are most exposed.
- **Reversal trade (post-backstop):** the orderly-unwind / ~50% market absorption with yields "in check" shows the **mean-reversion leg** after a central-bank backstop — Gravity can trade the detected forced-selling dislocation *and* its policy-induced reversal.

## Limitations & caveats
- **Not an empirical paper** — no own coefficients, no IC/Sharpe/t-stats; all numbers are descriptive event statistics sourced from companion BoE work. It supplies *mechanism, state variables and event magnitudes*, not an estimated signal.
- **Single event, single country, insider perspective** (BoE FPC member) — framed to defend the intervention/governance, so the "framework showed its worth" conclusion is self-assessed.
- **Policy-lesson focus** (stress tests, NBFI facilities, MPC/FPC governance) is largely orthogonal to a trading engine; only the fragility/spillover content is directly actionable.
- The driving shock (the mini-budget) was an idiosyncratic fiscal-credibility event — unforecastable, reinforcing Gravity's "detect, don't forecast" stance; the paper offers no early-warning model, only an ex-post anatomy.
- UK-specific institutional detail (DB pensions, GBP linkers, repo-financed LDI, TPR/FCA) limits direct transfer to Gravity's EM universe — use the mechanism, not the plumbing.

## Verdict
**Supporting.** A high-readability, authoritative companion to the trade-level Pinter (2023) study: where Pinter quantifies the flow→price impact, Wilkins specifies the *conditions* (leverage, concentration, buffer-vs-shock, volume capacity) that turn a yield shock into a forced-flow cascade and maps the cross-market spillover and the policy reversal. Most valuable for Gravity's L2 regime-detector fragility score and A3/A5 spillover logic; not a signal/backtest source. Read alongside [[Boe 2023 Gilt Crisis Anatomy]] (the empirical core) and the fire-sale/funding-shock transmission evidence in [[Jotikasthira 2012 Asset Fire Sales Funding Shocks]].

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
