---
title: "Market Macrostructure: Institutions and Asset Prices"
authors: "Valentin Haddad, Tyler Muir"
year: 2025
venue: "NBER Working Paper No. 33434 (January 2025)"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [survey-review, equilibrium-model, demand-system, quasi-natural-experiment, holdings-data]
alpha: [A4, A1, A3, A5, L1, L2, L3]
markets: [global]
relevance: 4
pdf: "research/papers/httpswww.nber.orgsystemfilesworking_papersw33434w33434.pdf"
tags: [gravity/lit]
---

# Haddad & Muir 2025 — Market Macrostructure: Institutions and Asset Prices

> **One-line:** A framing review of "market macrostructure" — *who holds what and how that shapes prices* — with the key quantitative takeaways that **quantities move prices when demand is inelastic**: the rise of passive made the stock market **~20% more inelastic** (strategic active responses offset only ~2/3 of the shift), **QE1 cut the 10y Treasury yield 100–150 bp** mostly via the term-premium/duration channel, and asset classes where intermediaries dominate (MBS, FX, credit, derivatives) have Sharpe ratios that respond far more to intermediary risk-bearing shocks than stocks do.

## Citation
Haddad, V. & Muir, T. (2025). "Market Macrostructure: Institutions and Asset Prices." *NBER Working Paper No. 33434*, January 2025. JEL E0, G0, G1.

## The question
A *review/synthesis* defining "market macrostructure" — the broad organization of markets into **key players** (banks, mutual funds, pension funds, hedge funds, central banks, passive funds) and how their **demand, strategies, and constraints** set the *level and dynamics* of asset prices. Four organizing questions: (1) who are the key players, (2) what are their strategies / how do they trade, (3) how does this set equilibrium prices, (4) counterfactuals (what shocks or fragilities move markets). Distinguished from microstructure (low- vs high-frequency, less info-asymmetry) and intermediary asset pricing (broader player set, less focus on binding constraints).

## Method & data
- **A stylized model:** active institutions with demand D_I(p, x_A, x_I) + inactive/inertial households D_H(p, D_I*, x_A, x_H), market clearing D_H + D_I = S. **Macrostructure matters iff households don't perfectly offset institutions** (∂D_H/∂D_I ≠ −1); imperfect substitution → institutional demand shifts move prices.
- **Three empirical approaches reviewed:** (1) **quasi-natural experiments** (index inclusions; quarter-end CIP regulatory constraints; financial crises vs other disasters); (2) **equilibrium models** of active arbitrageurs + inelastic/preferred-habitat or noise traders (Vayanos-Vila, Gabaix-Maggiori, Greenwood-Vayanos); (3) **bottom-up demand systems** estimated from position-level holdings (Koijen-Yogo 2019, Gabaix-Koijen 2021, Haddad et al. 2024a). The unifying tool is **quantity/holdings data**.
- **Three worked examples:** rise of passive investing, central-bank QE, levered-intermediary crises.

## Key findings (with numbers)
- **Passive investing & elasticity.** US passive mutual-fund + ETF share rose from ~0 to ~20% of the market on a fund basis; broader estimates (Haddad et al. 2024a; Chinco-Sammon 2024) put the **passive share ~40%**. Haddad et al. (2024a) estimate **strategic active responses offset only ~2/3** of the direct passive shift → **the rise of passive made aggregate demand ~20% more inelastic.** Ben-David et al. (2018): index-inclusion-driven passive share **raises stock volatility** substantially.
- **Central banks / QE.** Central-bank balance sheets average **~40% of GDP** across US/UK/EA/Japan (2022); they own **~30% of public debt** outstanding; the Fed's balance sheet peaked **>$9tn** and it bought **>$1tn of Treasuries in a few weeks in March 2020**. **QE1 announcements cut the 10y Treasury yield by 100–150 bp**, a "sizable fraction" via the **term-premium / duration-supply channel** (Vayanos-Vila preferred-habitat logic). Haddad et al. (2024b): because the Fed buys in bad times, long Treasuries become **safer ex-ante**, raising demand and **lowering unconditional yields even when the Fed isn't buying** — a "Fed put" in quantities.
- **Intermediaries & crises.** Muir (2017): financial crises depress asset prices **more than equally-bad non-financial macro disasters** (140 years, 14 countries) → it's intermediary risk-bearing, not just cash-flow risk. Haddad-Muir (2021): asset classes where intermediaries dominate (**MBS, FX, sovereign, commodities, options, credit**) have Sharpe ratios that respond **much more strongly** to intermediary risk-aversion shocks than **stocks/Treasuries** (households can't easily absorb net supply in dealer-dominated markets). Du et al. (2018): persistent **CIP deviations** tied causally to bank quarter-end regulation. Coval-Stafford (2007): mutual-fund-outflow fire sales cause cross-fund price pressure.

## Mechanism
Prices are set by the **net supply that active, risk-bearing institutions must absorb**. When end investors are inertial/inelastic (households, preferred-habitat bond holders, passive funds), any shift in institutional demand or in net supply that institutions hold **moves prices in proportion to how inelastic the residual demand is**. Crises, regulation, QE, and the growth of passive all work through this one channel: they change *who* must hold the marginal unit of risk and *how much risk-bearing capacity* they have.

## -> Gravity application
This is the **theoretical spine** for Gravity's entire "detect flow → trade the price consequence" thesis, and a map of where the price consequence is largest.
1. **Inelastic demand is *why* flow → price works (all of A1–A5).** Gravity's whole premise requires that demand curves slope down at the aggregate/asset-class level. This review supplies the modern evidence (passive made markets ~20% more inelastic; quantities move prices) — the **economic licence** to trade detected flows. Cite it as the foundation under [[Alpha Engine]].
2. **Target dealer/intermediary-dominated assets for the biggest price consequence (L1/L4 sizing).** Haddad-Muir (2021)'s cross-asset ranking says **FX, sovereign bonds, MBS, credit** respond far more to intermediary risk shocks than equities. Gravity should expect a **larger, more reliable price consequence per unit of detected flow in EM-FX and EM-bond markets** than in large-cap equity — directly informs which Gravity markets carry the strongest A1/A3 signal.
3. **L2 regime detector = intermediary risk-bearing capacity.** "Crises depress prices beyond fundamentals" and intermediary balance-sheet expansion compresses risk premia (Baron-Muir 2022) → Gravity's regime layer should track an **intermediary-health / risk-bearing-capacity state variable** (e.g. dealer balance-sheet proxies, CIP-deviation width) as a gate, not just VIX.
4. **A4 / central-bank flows.** The QE term-premium result (100–150 bp on 10y) and the "Fed-put-in-quantities" are a **mechanical, announceable flow** Gravity can detect and trade in the duration consequence — and the dynamic-strategy point (investors price the Fed's *reaction function*) warns that the consequence is partly anticipated.
5. **Reading guide / bibliography.** This is the best single map to the underlying primary papers (Koijen-Yogo, Gabaix-Koijen, Vayanos-Vila, Du et al., Coval-Stafford) Gravity should pull for concrete elasticities.

## Limitations & caveats
- **It's a review, not original estimation** — no new data, no backtest, no Sharpe of its own. Every number is *reported from* another paper; Gravity should source elasticities from the primaries.
- Numbers are **US-centric** (passive share, QE, balance sheets); cross-border / EM analogues are mentioned (Gabaix-Maggiori, Miranda-Agrippino-Rey, global financial cycle) but not quantified here.
- The framework is **qualitative/organizing** — it tells Gravity *that* inelasticity matters and *where*, not a plug-in coefficient to size a trade.
- Selective examples (passive, QE, crises) by the authors' admission; many macrostructure questions (ESG, insurers, pensions, FX) only sketched.

## Verdict
**Core (theoretical foundation)** — the cleanest modern statement of *why detected flows move prices* (inelastic residual demand) and *where the price consequence is largest* (intermediary-dominated markets: FX, sovereign bonds, credit). Load-bearing as the economic justification under the whole Alpha Engine and as the rationale for prioritizing EM-FX/bond markets in L1/L4, plus an intermediary-capacity regime variable for L2. Use as a foundation + bibliography; pull primaries for actual coefficients.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Feasibility Verdict]]
