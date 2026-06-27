---
title: "What drives euro area financial markets? The role of US spillovers and global risk"
authors: "Lennart Brandt, Arthur Saint Guilhem, Maximilian Schröder, Ine Van Robays"
year: 2021
venue: "ECB Working Paper Series No 2560 (revised March 2026)"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [Bayesian-SVAR, sign-magnitude-restrictions, proxy-SVAR, historical-decomposition, FEVD]
alpha: [A3, A5, L1, L2, L3]
markets: [EUR, USA, global]
relevance: 5
pdf: "research/papers/ecb_2021_wp2560_us_spillovers_euroarea.pdf"
tags: [gravity/lit]
---

# Brandt 2021 — US Spillovers & Global Risk into EA Markets

> **One-line:** US shocks + global-risk shocks explain **~half** of daily EA asset-price variation (US shocks ~40% of EA yields & equity FEVD); global risk is the **dominant** driver of EUR/USD — and the *same* yield move maps to opposite macro outcomes depending on which of 5 shocks caused it.

## Citation
Brandt, L., Saint Guilhem, A., Schröder, M., & Van Robays, I. (2021, rev. March 2026). *What drives euro area financial markets? The role of US spillovers and global risk.* ECB Working Paper No 2560.

## The question
Can one jointly decompose *daily* EA (and US) asset-price moves into five structural drivers — EA monetary policy, US monetary policy, EA macro, US macro, and a **global risk** (flight-to-safety) shock — while explicitly allowing two-way transatlantic spillovers? And does the *driver mix* behind a financial-market move change its transmission to the real economy?

## Method & data
- **Daily two-country Bayesian SVAR**, 5 variables: EA 10Y OIS, EUROSTOXX, US S&P 500, EUR/USD, and the EA–US 10Y yield spread. Jan 1999 – Dec 2023, 4 lags. Yields/spread in first difference, equity/FX in log-difference.
- **Identification = sign + magnitude restrictions** (Arias-Rubio-Ramírez-Waggoner 2018) on *same-day* cross-asset co-movements (Table 1):
  - MP vs macro distinguished by yield–equity co-movement: tightening MP → yields ↑, equity ↓; positive macro → yields ↑, equity ↑.
  - **Spillovers via magnitude restriction on the EA–US spread:** a domestic shock moves the domestic yield *more* than the foreign one (softer than Cesa-Bianchi & Sokol's zero restrictions → allows simultaneous two-way spillover).
  - **Global risk shock:** equity ↓ & risk-free yields ↓ together; US Treasuries fall *more* than EA (safe-haven), EUR depreciates vs USD. Two-sided (risk-on and risk-off).
- **"Continuous-time" MP shocks** (not narrow announcement windows) — captures repricing on non-meeting days; validated to co-move with high-freq OIS surprises (β≈2.5bp per 1σ shock; R² ~40% beyond 4Y maturity) and to spike on APP/PEPP/LSAP dates.
- **Stage 2: monthly Bayesian proxy-SVAR** (Caldara & Herbst 2019) using the daily shocks as instruments, adds industrial production, inflation, unemployment (EA & US) to trace macro transmission.

## Key findings (with numbers)
- **FEVD (Fig 6):** US shocks explain **~40%** of EA 10Y yields and EA equity variation. US + global-risk together ≈ **half** of average EA asset-price variation. Foreign forces explain **>50%** of EA equity. EA shocks explain only ~30% of US equity (spillovers asymmetric, US-dominant — but EA→US is non-trivial, à la Kearns et al. 2023).
- **EUR/USD:** EA-specific shocks ≈ **20%**, US shocks ≈ 2× that, but **global risk is the single dominant driver** of the bilateral pair — consistent with safe-haven / risk-premium FX literature.
- **Event decompositions (Fig 4):** Brexit referendum = EA 10Y OIS −20bp, split ~evenly between **global risk** (flight to USD safety) and **EA macro** (trade/financial linkage repricing). "Whatever it takes" = largest positive EA long-rate surprise.
- **Spillover asymmetry (Fig 7):** US dot-com crash → EA equity −20% (≈ full pass-through of the US move); EA sovereign-debt crisis → <half of the EA equity drop reached US equity, but US was hit via the **global-risk/safe-haven** channel (flows into USD bonds) instead. Fed QE strongly lowered EA 10Y yields; ECB unconventional policy barely registered in US 10Y.
- **Shock-dependence (proxy-SVAR, Fig 8 — the punchline):** a +10bp EA 10Y move has *opposite* macro implications by driver. EA-MP-driven rise → higher unemployment, lower output. EA-macro- or US-macro-driven rise → output & inflation *rise* (demand). Global-risk-driven rise (recovery/risk-on) → strengthening growth + inflation. Same price, different economics.

## Mechanism
US dollar assets are the global safe asset; in risk-off, investors flee into USD Treasuries (convenience yield) → US yields fall more than EA, USD appreciates. US MP steers the global financial cycle (Miranda-Agrippino & Rey), so Fed shocks transmit strongly abroad while ECB shocks transmit weakly to the US (US anchored by its own forward guidance). EA markets are therefore a *price-taker* buffeted by US-origin and risk-origin impulses on top of domestic ones.

## -> Gravity application
This is close to a **blueprint for L2 (regime-detector) + L3 (signal-engine)** and is the strongest single justification for Gravity's **A3 lead-lag/spillover** and **A5 carry+risk-switch** alphas:
1. **Regime detector (L2):** the two-sided **global-risk factor** is exactly the risk-on/risk-off switch Gravity's A5 needs. The sign-restriction recipe (equity & risk-free yields co-move down; US Treasuries fall *more* than peers; USD appreciates) is a deployable, daily, cross-asset rule to *detect* flight-to-safety flow without forecasting it. Rebuild this 5-variable SVAR per-country corridor as the regime gate.
2. **A3 spillover sensor (L1→L3):** the magnitude-restriction-on-the-spread trick lets Gravity attribute a detected EA (or any small-open-market) move to a *US-origin* impulse in real time, and the asymmetry result (US→EA strong, reverse weak) tells the engine which direction the lead-lag tradeable consequence runs. For Indonesia/EM corridors the analogue is US/global-risk → local — detect the US/risk impulse, trade the local price consequence.
3. **Shock-dependent sizing (L3/L4):** Fig 8 proves a yield/FX move is *not* a sufficient statistic — the *driver* flips its forward macro meaning. Gravity must condition signal sign/size on the decomposed driver (MP vs macro vs risk), not the raw price change. A risk-off-driven yield fall ≠ a macro-driven yield fall.
4. **FX is risk-premium-led:** since global risk dominates EUR/USD FEVD, A5 carry trades must be gated by the risk regime, not by rate differentials alone.

## Limitations & caveats
- Parsimonious 5-var set: no sovereign/credit spreads, single (10Y) maturity — can't separately identify NIRP vs forward-guidance vs QE (authors note loading on Target/Path/QE jointly).
- Sign+magnitude restrictions give *set-identified* (not point) shocks; "global risk" is a residual-style label that can absorb other co-moving forces; using sovereign yields instead of OIS contaminates EA-MP and risk shocks (robustness §B.2).
- "Continuous-time" MP shock is a *broad* definition (market repricing), wider than narrow-window announcement surprises — interpret accordingly.
- Proxy-SVAR macro responses are often insignificant with wide bands (esp. MP shocks); the clean signal is the *sign/direction* difference across drivers, not precise magnitudes.

## Verdict
**Core.** This paper is the methodological backbone for Gravity's detection-not-forecasting thesis applied cross-border: it operationalizes (a) a daily flight-to-safety/global-risk detector, (b) two-way spillover attribution via spread magnitude restrictions, and (c) proof that the *consequence* of a flow depends on its *driver*. Directly feeds L2 regime detection, A3 spillover and A5 risk-switch. Relevance 5.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Research Foundation]]
