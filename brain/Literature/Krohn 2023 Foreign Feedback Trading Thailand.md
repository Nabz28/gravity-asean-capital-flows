---
title: "Foreign investor feedback trading in an emerging financial market"
authors: "Ingomar Krohn, Vladyslav Sushko, Witit Synsatayakul"
year: 2023
venue: "BIS Working Papers No. 1154"
type: literature-note
category: "Order Flow & Price Impact Index"
methods: [instrumental-VAR, 2SLS, impulse-response, predictive-regression, event-study, momentum-sorts]
alpha: [A1, A2, A3, L1, L3]
markets: [THA]
relevance: 5
pdf: "research/papers/krohn_2023_foreign_feedback_trading_thailand.pdf"
tags: [gravity/lit]
---

# Krohn, Sushko & Synsatayakul 2023 — Foreign Investor Feedback Trading in Thailand

> **One-line:** In regulator-grade, bias-free daily order flow across Thai FX, equity AND bond markets (2011–2020, 2,358 days), a 1-SD shock to foreign net buying predicts **+0.8 SD higher THB returns the next day** (significant ~5 days), and the predictive power comes entirely from the **transitory** order-flow component — foreign flow is informative, momentum-driven, and NOT explained by local macro fundamentals.

## Citation
Krohn, I., Sushko, V. & Synsatayakul, W. (2023). "Foreign investor feedback trading in an emerging financial market." *BIS Working Papers No. 1154*, December 2023. JEL F30, G11, G14, G15.

## The question
Do non-resident investors in an emerging market trade differently from locals, and does their order flow move and *predict* prices across FX, equity, and bonds? Is foreign trading driven by fundamentals (information) or by positive-feedback/momentum chasing — and who provides the liquidity?

## Method & data
- **Data:** comprehensive, regulator-sourced daily order flow, **Jan 2011 – Aug 2020 (2,358 trading days)**, aggregated from SET (equity), TBMA (bonds), and Bank of Thailand (FX). Free of selection/reporting bias (all executed trades, not one venue/broker). Buy/sell volumes disaggregated by investor type: foreign (FO) and local groups — institutional (IT), asset managers (AM), corporates (CO), banks (BA), retail (RE).
- **Constructs:** order flow OF = BUY − SELL; normalized order flow NOF = OF/VOL (in USD mn).
- **Methods:** (1) **instrumental-variable VAR** (Danielsson-Love 2006; Breedon et al. 2021) via 2SLS to handle contemporaneous return↔flow feedback at daily frequency — instruments = lagged returns/NOF, cross-asset lagged flows, Thai CDS, synthetic THB/EUR, FX risk reversals, regional EM/Singapore/Japan returns; (2) impulse-response functions; (3) predictive regressions of cumulative future returns (1d–1mo) on NOF; (4) transitory-vs-permanent flow decomposition (Lundblad et al. 2022); (5) news-loading regressions (Altavilla et al. 2017); (6) Grinblatt-Keloharju momentum sorts + profitability.

## Key findings (with numbers)
- **Contemporaneous:** foreign buying positively related to returns in all 3 markets (strong in FX & bonds, small in equity). Local buying negatively correlated with foreign flow: FX -0.35, equity -2.77 (locals take the other side).
- **Foreign flow is a feedback/positive-feedback trader:** a +1 shock to FX returns raises foreign FX buying **+0.25%** on impact (persists next day); equity +0.01% on impact rising to ~0.03% next day, **significant ~2 weeks**; bonds ~0.12% decaying over a week. Locals do the opposite (sell into return shocks: FX -0.12%, bond -0.21%).
- **Foreign flow → future returns (the predictive core):** +1 SD foreign FX buying ⇒ **+0.8 SD THB return next day**, significant for **4 additional days**. Bonds: slightly larger magnitude but dies after 2 days. Equity: significant only 1 day. **Local flow has NO predictive power** (FX/LD insignificant; equity even negative).
- **Transitory component drives it:** in the trend/shock decomposition, the **transitory** foreign-flow coefficients are 0.08–0.10 and highly significant; the **permanent** (trend) component is insignificant → it's the surprise demand, not the trend, that predicts returns.
- **Foreign flow ≠ macro news:** at weekly frequency, macro-news surprises explain only ~20% of foreign FX flow vs ~60% of local FX flow; ~50% of foreign bond flow vs ~70% local. Foreign flow is far *less* fundamental-driven.
- **Not rebalancing, it's momentum:** rejects Hau-Rey portfolio-rebalancing — higher local-vs-global return differentials are associated with *more* foreign buying and THB *appreciation* (opposite of rebalancing). Grinblatt-Keloharju sorts confirm foreign momentum trading, strongest and most persistent (>10-day lookback) in equities.
- **Liquidity provision hierarchy:** local financial investors (IT, AM, banks) follow foreigners *with a lag*; local corporates & retail consistently *provide liquidity* (take the opposite side) — classic Kyle informed/uninformed split.
- **Time-varying profitability tied to flows:** momentum-strategy returns are volatile and **rise with foreign capital inflows**; FX momentum turns consistently profitable from ~2015 (when FX controls relaxed, THB lending limit 300mn→600mn May 2015); equity momentum returns collapsed around the June 2013 Taper Tantrum; sharp dislocation + bounce in 2020 Covid.

## Mechanism
Foreign investors arrive with information not contained in local macro releases (or with superior processing), trade on transitory signals, and chase momentum. Their buying is contemporaneously and predictively associated with rising prices; the persistence indicates genuine information, not just liquidity pressure. Local sophisticated players imitate with a lag (amplifying momentum), while corporates/retail supply liquidity. Because foreign flow weakly loads on fundamentals, prices in the EM are partly *detached* from local macro and instead driven by foreign positioning — exactly the regime Gravity exploits.

## -> Gravity application
- **L1 flow-sensor — direct template & validation.** This is the cleanest possible proof of Gravity's premise: *detected foreign order flow predicts the price consequence.* NOF (= net order flow / volume) is a concrete, normalized L1 signal definition Gravity should adopt, with documented predictive horizons by asset (FX ~5d, bonds ~2d, equity ~1d). Use these as the **signal half-lives** for L4 holding periods.
- **A1 flow-momentum — the headline alpha.** Foreign feedback/momentum trading + persistent price impact = Gravity's A1. The +0.8-SD/SD FX next-day predictability is a calibratable effect size. Trade *with* detected foreign flow at short horizons (continuation), distinct from the Jotikasthira reversal trade — Gravity must regime-separate continuation (info-driven, Krohn) vs reversal (liquidity-driven, Jotikasthira).
- **A3 lead-lag/spillover — cross-asset + cross-investor.** FX↔equity↔bond order-flow linkages and the "locals follow foreigners with a lag" result give an intra-country lead-lag the L3 engine can exploit (foreign flow leads, local financial flow lags). The cross-asset instrument set (THB demand ↔ asset demand) maps the FX/equity/bond coupling Gravity trades jointly.
- **Decompose flow into transitory vs trend (operational instruction).** Only the *transitory* component predicts returns. Gravity's L1 should subtract a 1/3/6-month moving-average trend from raw flow and trade the residual — directly improves signal-to-noise.
- **L2 regime-detector.** Momentum profitability rises with foreign inflows and breaks around taper-tantrum/Covid/FX-control changes — a regime gate keyed to (a) aggregate foreign inflow intensity and (b) policy/FX-control events (e.g., May 2015 THB limit change).
- **Use foreign-vs-local news loading as a confidence filter.** When foreign flow loads *low* on macro news (the normal EM state), it carries more private-information alpha; Gravity can weight flow signals higher in low-news-loading regimes.
- **Thailand cluster anchor.** Most granular evidence available for THA; pairs with the BOT papers (push/pull, URR) and Jotikasthira (At-Risk) in this batch to make Thailand a fully-specified Gravity country dossier.

## Limitations & caveats
- Order flow is **aggregate per market**, not security-level (equity is whole-SET) — explains why equity predictability dies after 1 day; limits stock-selection use.
- Official-sector flow excluded (BOT FX ops, govt-bond primary) — a meaningful omission for bond/FX dynamics.
- Sample-specific (2011–2020); authors explicitly warn results may not hold in other periods. Many effects are regime-dependent (FX controls, taper tantrum).
- IV-VAR identification depends on instrument validity; while Hansen-J / C-tests pass, instruments are ad hoc (little theory guidance, as authors admit). Equity-return instruments weak (F-test p=0.20).
- Momentum-strategy profitability is gross, daily, and highly volatile — not a turnkey live Sharpe.
- Single market; the predictive coefficients are THB-specific and would need re-estimation per Gravity country.

## Verdict
**Core.** Alongside Jotikasthira, this is one of the two empirical pillars for Gravity: it proves at daily frequency, with bias-free regulator data, that *detected* foreign order flow predicts FX/bond/equity returns, is momentum/feedback-driven, lives in the transitory component, and is largely orthogonal to local macro — exactly the "detect flow, trade the consequence, never forecast it" thesis. Provides concrete signal definitions (NOF, transitory residual), horizons, and regime gates for L1/A1/A3.

**Category:** [[Order Flow & Price Impact Index]]
**Related:** [[Alpha Engine]] · [[Feasibility Verdict]] · [[Country Dossiers]] · [[Research Foundation]]
