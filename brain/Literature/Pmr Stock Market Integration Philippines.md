---
title: "Stock Market Integration: Case of the Philippines"
authors: "Tiffany Adelaine G. Tan (University of the Philippines Cebu College)"
year: 2012
venue: "Philippine Management Review 2012, Vol. 19, pp. 75–90"
type: literature-note
category: "Connectedness & Spillover Index"
methods: [Markov-switching, MSVAR, regime-switching, correlation-analysis]
alpha: [A3, L2, A2]
markets: [PHL, USA, GBR, JPN, SGP, CHN, HKG]
relevance: 3
pdf: "research/papers/pmr_stock_market_integration_philippines.pdf"
tags: [gravity/lit]
---

# Tan 2012 — Stock Market Integration: Case of the Philippines
> **One-line:** Using a 2-regime Markov-switching VAR on weekly 2000–2010 returns for 7 markets, the Philippines is **only weakly integrated** with the world — its tightest link is **regional (Singapore ρ≈0.45/0.50, Hong Kong ρ≈0.43/0.41) not global (US ρ≈0.25/0.40, UK ρ≈0.30/0.41)** — and the PSEi switches regimes fast when the volatility *source is foreign* (US-led) but stays in-regime far longer when the trigger is *domestic*.

## Citation
Tan, T. A. G. (2012). *Stock Market Integration: Case of the Philippines.* Philippine Management Review, Vol. 19, pp. 75–90, University of the Philippines.

## The question
How integrated is the Philippine stock market with major international markets (US, UK, Japan, Singapore, China via Shanghai & Hong Kong)? Does the integration structure change around global crises, and are **regional (Asian) or global (US/UK)** factors more important for PSEi returns?

## Method & data
- **Data:** weekly Wednesday-close indices, **3 Jan 2000 – 27 Dec 2010** (**572 observations**), local-currency log returns ×100; 7 markets — Philippines (PSEi), Singapore (STI), Hong Kong (Hang Seng), China (Shanghai A), Japan (Nikkei 225), UK (FTSE 100), US (DJIA). US FED rate included as exogenous control for global/monetary shocks.
- **Model:** Hamilton (1989) **Markov-switching VAR (MSVAR)** via Krolzig's MSVAR/Ox, 2 regimes (high-vol regime 1, low-vol regime 2) for parsimony; base VAR with interest-rate control follows Forbes & Rigobon. Foreign returns lagged 1 week vs PHL (trading-hour/time-zone alignment). ADF + ARCH-LM diagnostics confirm non-normality/ARCH effects justifying regime-switching.

## Key findings (with numbers)
- **PHL regime persistence is low and source-dependent.** Transition probabilities: P₁₁ (stay in high-vol) = **0.5845**, P₂₂ = 0.8958 — far below Singapore (0.94/0.955) and Hong Kong (0.988/0.997). Mean state durations: PHL **2.41 wks (regime 1) / 9.59 wks (regime 2)** vs US 12.1/29.8, HK 85/290. Only 56 of 572 weeks were classified regime 1.
- **Foreign-triggered = quick switches; domestic-triggered = persistent.** PHL (and Shanghai) smoothed-probability paths do *not* track the synchronized US-led structural shifts (2001 WTC, 2007–08 GFC) that move all developed markets together; when the shock is domestic (e.g. 2009 election, Ondoy typhoon, Aug-2010 hostage crisis) PHL stays in one regime up to 92 weeks.
- **Regional > global integration.** PHL contemporaneous correlations: with **Singapore 0.4493 (regime 1) / 0.5037 (regime 2)**, **Hong Kong 0.4294 / 0.4127**, vs **US 0.2528 / 0.4029**, **UK 0.3032 / 0.4167**. "Popular belief" that PSEi tracks the Dow is rejected — Singapore is the stronger co-mover.
- **Correlations rise into the low-vol regime for PHL–US (0.25→0.40)** — opposite to developed pairs (London–US *falls* 0.75→0.68; SGP–US 0.55→0.50) — i.e. the PHL–US link behaves atypically across regimes.
- Developed Asian markets are tightly linked (HK–SGP 0.78/0.67, SGP–Japan 0.63/0.60); Shanghai is the least correlated with everyone (capital-controls/QFII segmentation).

## Mechanism
The PSEi is a relatively **segmented, locally-driven emerging market**: global shocks transmit weakly, so it does not co-move strongly with the US/UK and reacts more to idiosyncratic domestic news (politics, disasters) — which makes its regimes long-lived when domestically triggered but brief when a foreign crisis briefly drags it. The strongest external linkage runs through **Singapore as a regional signalling hub** ("local investors look to Singapore for whether US/EU crises will hit Asia").

## -> Gravity application
Feeds the **L2 regime-detector**, the **A3 lead-lag/spillover** alpha, and conditions **A2** cross-sectional design for PHL:
- **A3 lead-lag wiring — use Singapore, not the US, as the PHL upstream.** The headline practical result: the dominant spillover channel into PHL equities is *regional* (Singapore/HK), not direct US. Gravity's spillover graph should route PHL's lead-lag edge primarily from STI/Hang Seng, with the lagged-foreign-return structure (1-week lag) matching the time-zone setup here.
- **L2 regime state = source-of-shock.** The clean finding that PHL switches fast on *foreign* shocks but persists on *domestic* shocks gives a usable regime variable: distinguish "imported-volatility regime" (short, US-led, co-moving) from "domestic regime" (long-lived, idiosyncratic). Detected cross-border flow signals should be weighted up in the imported regime and down in the domestic regime.
- **A2 caution — low integration = thin cross-sectional hedge.** Because PHL is weakly correlated with global benchmarks, it offers diversification but also means a global market-neutral book gets little PHL hedge ratio; size PHL as a semi-segmented sleeve rather than assuming tight beta to MSCI EM/US.
- **Correlation is regime-varying** — Gravity must not use a single static correlation for PHL; use the regime-conditional values (e.g. PHL–US 0.25 vs 0.40).

## Limitations & caveats
- **Index-return correlations only — no actual capital flows.** This measures *price co-movement*, not detected flow; it informs the spillover wiring, not a direct flow signal.
- Weekly frequency, 2000–2010 — pre-dates the 2013 taper tantrum, 2020 COVID, and the post-2015 rise in foreign PSE participation; integration has likely increased since.
- Only 56 high-vol weeks for PHL — regime-1 parameter estimates are thin/imprecise; some reported "mean −116%" regime values are extreme small-sample artifacts.
- 2-regime restriction is for parsimony, not tested against 3+ regimes; abstract even mislabels MS as setting breaks "exogenously" vs the body's "endogenously."
- Local-currency returns — conflates FX and equity moves for a cross-border investor (Gravity cares about USD-hedged comparison).

## Verdict
**Supporting.** A solid PHL-specific spillover/regime reference. Its two durable, usable results for Gravity: (1) the upstream lead-lag node for PHL equities is **Singapore/HK, not the US** — wire A3 accordingly; (2) PHL regime persistence is **source-dependent** (fast switches on foreign shocks, slow on domestic) — a ready-made L2 state variable. Limited by being price-correlation-only and a now-dated sample.

**Category:** [[Connectedness & Spillover Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
