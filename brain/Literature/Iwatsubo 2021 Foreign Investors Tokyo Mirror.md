---
title: "The changing role of foreign investors in Tokyo stock price formation"
authors: "Kentaro Iwatsubo, Clinton Watkins"
year: 2021
venue: "Pacific-Basin Finance Journal 67: 101548"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [VAR, Hasbrouck-information-share, variance-decomposition, impulse-response, diagonal-BEKK, Cholesky]
alpha: [A1, A3, L1, L3]
markets: [JPN, USA]
relevance: 5
pdf: "research/papers/iwatsubo_2021_foreign_investors_tokyo_mirror.pdf"
tags: [gravity/lit]
---

# Iwatsubo 2021 — Foreign investors' Tokyo trades are informed, and their edge IS global information

> **One-line:** Over 39 years (1980-2018) of weekly TSE data, foreign investors' trades carry a positive long-run price impact and rising efficient-price information share (33%→44%), but once you control for S&P 500 and USD/JPY, foreigners' own share collapses (to ~8% in the 2010s) and global information explains ~half-to-two-thirds of Japanese stock-price variance — foreigners are simply the *conduit* through which global information enters Tokyo prices.

## Citation
Iwatsubo, K. & Watkins, C. (2021). "The changing role of foreign investors in Tokyo stock price formation." *Pacific-Basin Finance Journal*, 67, 101548.

## The question
Do foreign investors trade at an informational advantage to domestic investors on the TSE, *what kind* of information drives that advantage, and how has it evolved as markets internationalised? Specifically: is the foreign edge local stock-picking skill or global-information timing?

## Method & data
- **Data:** Weekly yen value of purchases & sales by investor type (foreign, financial, trust, individual) on TSE First Section, 1980w1–2018w52 (~2033 weeks), Nikkei Financial Quest; weekly TOPIX, S&P 500, USD/JPY (Bloomberg); Nikkei forward EPS from 1994. Trade ratio x = log(Buys/Sells). Four ~decade sub-samples (1980s/1990s/2000s/2010s, n≈520/521/522/470).
- **Model:** Multivariate VAR (Hasbrouck 1991 "information content of trade"), block-recursive Cholesky identification, AIC lag choice. Price = efficient (random-walk) + transitory mispricing. Variance-decompose the efficient-price shock into each investor group's trade-related share and a non-trade (public-information) share via VMA inversion. **Benchmark model** (4 trade ratios + TOPIX) vs **extended model** (adds S&P 500 + USD/JPY). Diagonal BEKK for time-varying conditional correlations; Hasbrouck (1993) σs inefficiency measure.

## Key findings (with numbers)
- **Foreigners are the only informed group.** Long-run price impact of trade (Table 3a, benchmark): Foreign +1.27→+2.07 across decades (positive = informed); Financial/Trust near zero; Individual negative (−0.45→−1.52, i.e. liquidity-supplying). Foreign efficient-price information share rose 33.2%(1980s)→43.7%(2000s)→41.6%(2010s); TOPIX (domestic public info) share fell 60.5%→29.2%.
- **The edge is global information.** Extended model (Table 4b): once S&P 500 + USD/JPY enter, **foreign share collapses to 11.8%(80s)→12.7%(00s)→7.8%(10s)**. S&P 500 share rises to 54.2%(00s)/40.6%(10s); USD/JPY jumps to 25.0% in the 2010s. Global equity + FX together ≈ two-thirds of efficient-price variance in the 2010s (up from ~quarter in 1980s).
- **Timing/correlation evidence:** foreign-trade vs TOPIX correlation ~0.5 and stable only in 2000s/2010s; foreign-trade vs USD/JPY significantly positive *only in the 2010s* (BEKK dynamic correlation jumps post-2010) — coincides with BoJ QQE-driven yen-weakness/stock-strength linkage. USD/JPY long-run price impact flips negative→positive in 2000s/2010s (yen depreciation → higher stocks).
- **Not domestic fundamentals:** adding forward EPS (Table 7) leaves it with negligible share — foreigners' edge is NOT forecasting Japanese earnings.
- **Efficiency:** σs/σω falls every decade after the 1980s; foreign trades' inefficiency ratio declines continuously → foreign trading improves price efficiency even controlling for global info.

## Mechanism
As Japan financially liberalised (1980 FX law, 1998 "Big Bang") and global markets integrated, international factors became the dominant driver of Japanese stock returns. Foreign investors — predominantly global institutions — trade Tokyo on global signals (US equities, the yen) faster than domestic investors, so their order flow *carries and impounds* global information into local prices. Their apparent "informational advantage" is mostly a global-information-timing advantage, not local edge.

## -> Gravity application
High-value, relevance 5, directly informs **L1 flow-sensor, L3 signal-engine, and A3 spillover**. (1) Empirical proof of Gravity's central premise: **foreign/cross-border order flow has a positive, persistent long-run price impact** (the thing Gravity trades) — and it is *measurable* via the Hasbrouck VAR information-share decomposition, a concrete L1/L5 toolkit for quantifying "how much of local price formation is foreign flow." (2) The killer caveat for signal design: foreign flow's predictive content is *largely spanned by observable global variables (US equities + USD/JPY)*. So a Gravity flow signal must be **orthogonalised against global beta** — trade the component of detected foreign flow NOT already explained by S&P 500 / FX, or you are just re-trading global risk-on/off. This is the difference between genuine flow-alpha and disguised carry/beta. (3) A3 lead-lag concrete use: the rising TOPIX↔S&P 500 and TOPIX↔USD/JPY conditional correlations (BEKK) define the regime in which US→Japan spillover is tradeable; the yen-channel turning on only in the 2010s (QQE) shows spillover linkages are time-varying and policy-regime-dependent (ties to the Fatum intervention notes). (4) Generalises to Gravity's other markets: where foreign participation is rising from a low base (EMs, Indonesia), expect foreign flow to become the conduit for global information — flow-detection alpha should grow with foreign ownership share.

## Limitations & caveats
- Cannot separate whether foreigners exploit *public* vs *private* global information, nor the causality direction (does foreign activity raise correlation, or does rising correlation attract foreign flow?).
- Aggregate market-index level (TOPIX), weekly frequency, First-Section large caps only — no cross-sectional / single-stock flow, so A2 market-neutral design isn't directly addressed.
- "Foreign" = all non-residents (institutions + a few individuals); cannot decompose by country or strategy.
- Cholesky ordering assumption (global most exogenous); results shown robust to reordering and to MSCI Kokusai, but identification still recursive.

## Verdict
**Core.** Provides both the affirmative case (foreign flow is informed and price-moving — Gravity's reason to exist) and the essential discipline (that flow's alpha is mostly global-beta unless orthogonalised), plus a ready-made VAR/information-share measurement method. JPN/USA spillover anchor for the country dossier.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Research Foundation]] · [[Country Dossiers]]
