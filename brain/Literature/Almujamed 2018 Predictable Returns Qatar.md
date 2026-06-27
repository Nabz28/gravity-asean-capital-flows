---
title: "Predictable returns in an emerging stock market: Evidence from Qatar"
authors: "Hesham I. Almujamed"
year: 2018
venue: "Cogent Business & Management, 5:1, 1497573 (Taylor & Francis, open access)"
type: literature-note
category: "Country Microstructure Index"
methods: [moving-average-trading-rules, runs-test, autocorrelation, ANOVA, weak-form-EMH]
alpha: [A1, L1, L5]
markets: [QAT]
relevance: 3
pdf: "research/papers/almujamed_2018_predictable_returns_qatar.pdf"
tags: [gravity/lit]
---

# Almujamed 2018 — Predictable Returns in Qatar (Moving-Average Rules)
> **One-line:** The Qatar Stock Exchange is NOT weak-form efficient — variable moving-average rules beat buy-and-hold in 60.03% of cases (317/528) NET of 0.40% transaction costs, with the (1,50) rule earning +7.12% mean and wide bandwidths (5.0%) up to +25.63%.

## Citation
Almujamed, H. I. (2018). "Predictable returns in an emerging stock market: Evidence from Qatar." *Cogent Business & Management*, 5(1), 1497573. https://doi.org/10.1080/23311975.2018.1497573

## The question
Does the weak form of the Efficient Market Hypothesis hold on the Qatar Stock Exchange (QSE)? Concretely: can an investor using **technical (variable moving-average) trading rules** on past prices beat a passive buy-and-hold investor *after transaction costs*? If yes, prices contain exploitable trends/patterns → market is weak-form inefficient.

## Method & data
- **Data:** Daily closing prices of **44 QSE-listed firms** (7 sectors), 5 Jan 2004 – 1 Sep 2017 (~14 years), from QSE + Datastream. Returns = log returns. Market caps span QR155.9m (QGMD) to QR121,752.8m (QNBK).
- **Three nested tests:**
  1. **Autocorrelation** of daily returns, lags 1–5 (linear dependence).
  2. **Runs test** (non-parametric) — actual vs expected number of runs, Z-statistic (trend detection without normality assumption; important since 42/44 firms had non-normal returns, all kurtosis > 2× s.e.).
  3. **Variable Moving-Average (VMA) rules** à la Brock, Lakonishok & LeBaron (1992): buy when short MA exceeds long MA by more than a bandwidth, hold until a sell signal. **12 rules** = short=1 day × long∈{50,100,150,200} × bandwidth∈{0.0%, 1.0%, 5.0%}.
- **Assumptions (biased against finding profits):** no short-selling (QSE prohibits), no reinvestment, no leverage, no interest while out of market, **0.40% transaction cost** applied to every trade.
- **Attribution:** General-linear-model **ANOVA** of (rule profit − buy-and-hold profit) on sector, rule size, firm size (market cap), and rule×sector interaction.

## Key findings (with numbers)
- **Autocorrelation:** 28/44 firms (63.6%) significant at lag 1; only 23.18% of all coefficients significant; mean lag-1 autocorr = −0.0167. Mostly *supports* weak-form efficiency at the linear level (weak, short-lag inefficiency only). Range −0.2133 (DBIS) to +0.1462 (QNCD).
- **Runs test:** Null rejected for only 19/44 firms (43.18%); 25/44 insignificant. 21 firms had negative Z (fewer runs than expected → trends present). Inconclusive on its own.
- **Moving-average rules (the headline):**
  - **Buy-and-hold itself lost money:** average −3.4% across 44 firms; only 14/44 names positive. Large caps (QNBK, IQCD, ERES, MARK, QIBK) +128.26% vs small/mid caps −228.86% / −50.51%.
  - **8 of 12 MA rules beat buy-and-hold**; all rules except the four zero-bandwidth long-MA rules [(1,50,0.0)…(1,200,0.0)] outperformed.
  - **Best long-window = 50 days:** mean +7.12%; 100/150/200-day windows gave −3.02% / −4.10% / −1.89%.
  - **Bandwidth helps a lot:** 0% bandwidth weak; **1.0% bandwidth → +7.69% mean; 5.0% → +25.63% mean.** Wider bands cut trades drastically (e.g. (1,50) trades fell from ~197 avg to ~39 with a 5% band), so fewer transaction-cost drags. Outlier: MCGS +422.73% under (1,200,5.0).
  - **Overall 60.03% win rate** (317/528 firm-rule cases) beat buy-and-hold, net of costs.
- **Transaction costs do NOT kill it:** the 0.40% QSE cost left rule profits intact — contradicts Fama & Blume (1966) / Sweeney where costs erased technical gains.
- **ANOVA (Adj R² = 64.1%):** profit difference driven significantly by Rule (F=122.2, p<0.01), Sector (F=23.6, p<0.01), Market cap (F=14.0, p<0.01), and Rule×Sector (F=5.50, p<0.01). Consumer-goods/services, industrials, and insurance are the *most efficiently priced* (smallest excess-return-to-rules) — attributed to higher disclosure.

## Mechanism
Limited transparency, weak/late accounting disclosure, unsophisticated retail-heavy participation, and low foreign participation let price trends persist instead of being arbitraged away. Trends are strongest in the most opaque sectors (banks/financials, real estate), so momentum-style MA rules extract the most there; the well-disclosed sectors are closest to efficient. Wider bandwidths work because they filter out "whiplash" noise signals, raising signal-to-cost ratio.

## -> Gravity application
- **A1 flow-momentum / trend-persistence evidence in a frontier-GCC name:** Qatar exhibits exploitable price trends → supports Gravity trading the *price consequence* of flow via simple trend rules in thin EM/frontier markets where Gravity's flow sensor fires. The 50-day window + bandwidth design is a concrete, cheap baseline momentum filter for the L3 signal engine in such markets.
- **L5 validation discipline:** The paper is a model of *honest net-of-cost* testing (explicit 0.40% cost, no-short/no-leverage constraints) — exactly the friction realism Gravity's backtester must impose. The bandwidth→trade-count→cost tradeoff is the lesson: signal value must be measured net of turnover, and a tunable band is the lever.
- **Country/sector dossier input (QAT):** Concrete microstructure facts — buy-and-hold lost money 2004–2017, large-caps carried all positive returns, banks/real-estate most "trendy," consumer/industrials/insurance most efficient — feed Gravity's Qatar country dossier and tell us *where* in the QSE flow-driven momentum is most likely to pay.
- **Caveat for portfolio layer:** purely technical, price-only — provides the *price-consequence* half but says nothing about detecting the foreign flow itself (pair with Elsiefy 2017 for the flow side).

## Limitations & caveats
- **No actual flow data** — this is price-only technical analysis; it demonstrates predictability/inefficiency but does NOT identify cross-border flow, so it only informs the "trade the consequence" side of Gravity, not the "detect flow" side.
- **In-sample, no out-of-sample / walk-forward** — 12 rules tested on one fixed 2004–2017 window; data-snooping risk despite citing prior literature using the same rules. Brock et al.'s exact rules are themselves a known data-mined family.
- **Survivorship & sample:** 44 of 45 listed firms; results dominated by a few outlier names (MCGS +422%) — mean returns are not robust central tendencies.
- **No risk adjustment / Sharpe** — "profit" is raw cumulative, ignores volatility and drawdown; long-side-only (no shorting on QSE) so the strategy is structurally long-biased.
- **Slippage/liquidity** beyond the flat 0.40% cost ignored; thin QSE names may not absorb the implied turnover at quoted prices.

## Verdict
**Peripheral-to-supporting.** Solid, honest evidence that a thin GCC market is weak-form inefficient and that cheap MA-trend rules survive realistic costs — useful as (a) a momentum-baseline template for Gravity's signal engine in frontier markets and (b) a net-of-cost validation exemplar. But it has no flow data, no OOS test, and no risk adjustment, so it is a contextual/microstructure reference for the Qatar dossier rather than a core methodological pillar.

**Category:** [[Country Microstructure Index]]
**Related:** [[Country Dossiers]] · [[Feasibility Verdict]] · [[Research Foundation]]
