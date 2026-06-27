---
title: "Price convergence between dual-listed A and H shares"
authors: "Wensheng Peng; Hui Miao; Nathan Chow"
year: 2007
venue: "HKMA China Economic Issues No 6/07"
type: literature-note
category: "Cross-Sectional Allocation Index"
methods: [panel-unit-root, fixed-effects-panel, ADF, nonlinear-regression, half-life]
alpha: [A2, A3, A4, L3]
markets: [HKG, CHN]
relevance: 4
pdf: "research/papers/hkma_2007_AH_priceconvergence.pdf"
tags: [gravity/lit]
---

# Peng-Miao-Chow 2007 — A/H Dual-Listed Share Price Convergence
> **One-line:** Across 39 dual-listed A/H pairs (Jul 2005–Jun 2007), the A-share premium is stationary around **77%** (half-life of a shock ≈ **40 trading days**), and a wider gap mechanically pushes the A price down and pulls the H price up — but nonlinearly: beyond a **~100% premium threshold** the dampening on A fades and the pull on H accelerates, evidence of a deliberate cross-border manipulation strategy.

## Citation
Peng, W., Miao, H., & Chow, N. (2007). *Price convergence between dual-listed A and H shares.* HKMA China Economic Issues No 6/07, July 2007.

## The question
Same company, two segmented markets (mainland A-shares vs HK H-shares, same voting/dividend rights). Do the persistent A-H price gaps (1) converge via arbitrage, and (2) how does a given price gap feed back into next-day A and H returns — convergence (arbitrage) vs divergence (segmentation/manipulation)?

## Method & data
- **Data:** daily closing prices, **39 dual-listed firms**, 22 Jul 2005 – 8 Jun 2007, **13,837 panel observations** (Bloomberg); A prices converted to HKD. Dual-listed stocks = ~10–11% of each market's cap, 13%/18% of mainland/HK turnover.
- **Test 1 — panel ADF unit-root** on log A-H price differential (Levin-Lin critical values, Campbell-Perron lag selection): β<0 ⇒ convergence; half-life = −ln2 / ln(1+β). α≠0 ⇒ relative (not absolute) convergence.
- **Test 2 — two-way fixed-effects panel** (firm + time effects) of next-day A (or H) return on lagged price gap, controlling for CSI300 / Hang Seng index returns. Linear, then augmented with squared gap (nonlinear).

## Key findings (with numbers)
- **Price gaps are stationary around a positive mean** ⇒ *relative* convergence, not equalization. α = **0.770** (t=10.97) ⇒ average **77%** A-premium; β = **−0.017** (t=−10.7) ⇒ **half-life ≈ 40 trading days**.
- **Size split:** index-constituent (large-cap) stocks α=0.329 (avg gap **33%**, half-life 47 days); non-constituent (small-cap) α=1.204 (avg gap **120%**, half-life 37 days) — small caps have bigger gaps but converge slightly faster.
- **Gap → return feedback (linear, Table 3):** A-share β=−0.012 (t=−8.6, premium depresses A); H-share β=+0.009 (t=6.8, premium lifts H) — both signs match the convergence/arbitrage hypothesis after controlling for market. Effect strengthened in 2007 (A β=−0.027, H β=+0.013).
- **Nonlinearity (Table 4, squared gap):** turning point ≈ **100% premium**. A 20% gap cuts next-day A by 0.4%; a 100% gap cuts it by 1.17%; a 200% gap cuts it only 0.03% (dampening fades past threshold). Conversely the pull-up on H *accelerates*: 20% gap → +0.04% on H, 100% gap → +0.93% on H.
- **Market-control γ ≈ 0.92–0.97** (A) — index beta dominates the regression; the gap effect is a small but robust overlay (adj-R² ~0.26 for A, ~0.16 for H).
- 13 of 39 stocks had >100% premium (mostly small-cap, only 3 index constituents).

## Mechanism
Capital controls (QFII/QDII restrictions) segment the two markets and create a structural A-premium (scarce A-shares, captive less-elastic mainland demand). Informal cross-border arbitrage partially closes gaps (relative convergence, 40-day half-life). But for small caps, a reported **manipulation strategy** exploits the segmentation: acquire H cheaply, then push the thin A market up to widen the gap, signalling foreign investors to bid up H (information asymmetry favors local investors), and profit on the H leg. This explains the nonlinear pull-up on H and fading push-down on A past the 100% threshold.

## -> Gravity application
- **A2 cross-sectional / pairs-trade template:** the A-H pair is a textbook market-neutral mean-reversion spread with a *measured* equilibrium (77% mean) and *measured* speed (40-day half-life). Gravity's A2 engine can trade the gap toward its stationary mean — long the cheap leg, short the rich leg — sizing by deviation and exiting on the ~40-day half-life clock.
- **A4 mechanical / event overlay:** the convergence reflects *cross-border flow through informal channels*; the gap is itself a proxy for the intensity of (illicit) HK↔mainland portfolio flow. A widening gap signals flow pressure Gravity can read as a flow-sensor input for the CHN/HKG node.
- **A3 lead-lag within the pair:** for small caps, A leads H (information asymmetry + manipulation) — a directional spillover Gravity's L3 can exploit (A-share run-up → H-share follow-through), but ONLY for small-cap, high-gap names where the nonlinearity bites.
- **Regime caution for L2:** the 100% threshold is a regime switch — below it, trade convergence; above it, the pair can *diverge* (manipulation overwhelms arbitrage), so Gravity must gate the mean-reversion signal by gap level and market-cap.
- Concrete rule: build an A2 A/H convergence spread, target mean 77% / half-life 40d, but disable convergence and flip to momentum for small-cap pairs once premium >100%.

## Limitations & caveats
- **Low time-series fit:** the unit-root regressions have adj-R² ≈ 0.008–0.011 — the half-life is precisely estimated in-sample but the daily-return predictability is tiny.
- **Not fungible:** A and H shares cannot be physically arbitraged (no conversion); "arbitrage" here is statistical/behavioral, so the spread is *not* riskless and can persist or widen — the manipulation result proves divergence is real.
- 2005–2007 bull-market sample, pre-Stock-Connect; QDII/QFII and now Stock Connect have since changed the segmentation drastically — magnitudes (77% premium) are dated, the *mechanism* less so.
- No out-of-sample test, no trading P&L/Sharpe; signs and half-life are the deliverable, not a backtested strategy.
- Manipulation evidence is inferential (consistent with, not proof of, the reported strategy).

## Verdict
**Supporting-to-core for the A2 sleeve.** A clean, quantified cross-sectional mean-reversion case with a measured equilibrium and half-life, plus a crucial regime warning (the 100% threshold where convergence flips to manipulation-driven divergence). Directly usable as an A2 pairs/relative-value template and a CHN-HKG flow proxy; gate it by cap size and gap level per the nonlinearity.

**Category:** [[Cross-Sectional Allocation Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
