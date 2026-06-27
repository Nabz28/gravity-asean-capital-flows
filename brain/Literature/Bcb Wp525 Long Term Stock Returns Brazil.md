---
title: "Long-term stock returns in Brazil: volatile equity returns for U.S.-like investors"
authors: "Eurilton Araújo, Ricardo D. Brito, Antônio Z. Sanvicente"
year: 2020
venue: "Banco Central do Brasil Working Paper Series No. 525"
type: literature-note
category: "Cross-Sectional Allocation Index"
methods: [historical-moments, Jacquier-unbiased-estimator, Merton-lifetime-portfolio, Aumann-Serrano-riskiness]
alpha: [A2, A5, L4]
markets: [BRA, USA]
relevance: 2
pdf: "research/papers/bcb_wp525_long_term_stock_returns_brazil.pdf"
tags: [gravity/lit]
---

# Araújo, Brito & Sanvicente 2020 — Long-Term Brazilian Equity Returns
> **One-line:** Over 1968–2019 Brazilian equities returned 21.3%/yr arithmetic (6.8%/yr geometric) with a *huge* 67% vol and only 0.30 Sharpe vs the US 8.2%/6.4% premium at 17% vol and 0.38 Sharpe — same investor risk aversion (~4–6) rationalizes both, implying ~12% (BR) vs ~32% (US) equity weight.

## Citation
Araújo, E., Brito, R. D., & Sanvicente, A. Z. (2020). *Long-term stock returns in Brazil: volatile equity returns for U.S.-like investors.* BCB Working Paper Series 525 (July 2020).

## The question
How does a half-century of emerging-market (Brazil) equity returns/equity premium compare with the US benchmark, and can standard portfolio theory rationalize the very different volatility environments with *similar* investor risk preferences?

## Method & data
- **Data:** Ibovespa total-return index from creation (Dec 1967) to Dec 2019, nominal, deflated by IGP-DI; local-currency, domestic-investor view. Risk-free = Caderneta de Poupança (inflation-indexed savings account). US: CRSP (1968–70) then Wilshire 5000 (1971–2019), deflated by PPI; risk-free = 1-yr constant-maturity Treasury. 52 annual obs (208 quarterly).
- **Estimators:** arithmetic mean, geometric mean, and **Jacquier et al. (2003) unbiased estimator** that penalizes expected return for volatility × horizon (parameter uncertainty).
- **Riskiness:** **Aumann-Serrano (2008) index** (NIG parametrization, Homm-Pigorsch 2012) to compare riskiness incorporating skew/kurtosis.
- **Allocation:** **Merton (1969) lifetime-portfolio** model extended with sampling uncertainty (Jacquier et al. 2005).

## Key findings (with numbers)
- **Arithmetic (1968–2019):** Brazil equity **21.3%/yr**, σ **66.6%**; equity premium **20.1%/yr**, σ **67.0%**, Sharpe **0.30**. US equity **8.2%/yr**, σ **18.1%**; premium **6.4%/yr**, σ **17.0%**, Sharpe **0.38**.
- **Geometric (quarterly-based):** Brazil equity **6.77%/yr** at σ **49.21%** (risk-free 0.86%); US equity **6.30%/yr** at σ **17.76%** (risk-free 1.59%). Arithmetic–geometric gap is driven almost entirely by Brazil's extreme variance.
- **Riskiness:** AS index 1.888 (BR equity) vs 0.275 (US); the gap is *variance*, not tail-shape — skew/kurtosis effects on AS are similar across the two (BR ratio of NIG/normal AS closer to 1).
- **Extreme years:** BR worst −74.11% (1987, Plano Cruzado), −73.85% (1990, Plano Collor); best **+316.38%** (1991). 25 of 52 years negative real (longest run 6 yrs, 2010–2015). US worst −40.70% (1974), best +37.50% (1991); 18 negative years.
- **Allocation:** for RRA ~4–6 and 5–20yr horizons, Merton model implies **~12% (Brazil)** vs **~32% (US)** equity share of financial wealth — matches income-tax/household evidence. Cross-country GDP corr 0.23, stock-return corr **0.33** (common world business-activity factor).

## Mechanism
Higher EM equity *returns* are dominated by far higher *volatility* (macro/inflation instability — 227%/yr avg inflation, 746%/yr in 1980–94, 7 stabilization plans). Vol penalizes long-horizon expected wealth and depresses optimal equity allocation despite the higher premium — so similar-aversion investors hold much less Brazilian equity. The 0.33 cross-country return correlation is evidence of a common global driver.

## Mechanism / -> Gravity application
Mostly a *parameter/context* paper for Gravity rather than a flow-detection mechanism. Concrete uses: (1) **A2 cross-sectional market-neutral** sizing — the country-level (premium, vol, Sharpe, AS-riskiness) trio is exactly the per-country risk normalization needed when ranking/longing-shorting across markets; Brazil's 0.30 vs US 0.38 Sharpe tells the engine the *price-consequence* trade in BRL equity must be vol-scaled hard. (2) **A5 carry+risk-switch / L4 portfolio sizing** — the 12% vs 32% allocation result is a sane prior on EM-vs-DM gross exposure caps. (3) The **0.33 global return correlation** quantifies the common-factor that L2 regime-detection must strip before treating a flow-driven move as country-specific alpha. (4) Provides realistic σ inputs (BR equity ~50–67%) for backtest stress design.

## Limitations & caveats
- Annual frequency, historical (backward-looking) premium only — explicitly abstracts from predictability/learning/forward-looking premium models. No flow data, no detection content.
- Local-currency, domestic-investor view (not the USD/foreign-investor lens Gravity trades) — though Fama-French USD numbers are cited (34.99% excess, 79.15% σ, 1987–95).
- Riskless rate = inflation-indexed savings account; alternative higher-rate series omitted (changes premium materially).
- Brazil-specific; one EM vs one DM.

## Verdict
**Peripheral.** No flow signal and no tradable edge for the detect-the-flow thesis, but a rigorous, numerically rich reference for per-country return/vol/Sharpe/riskiness priors and EM-vs-DM allocation sizing — useful calibration for A2 ranking and L4 exposure caps, not a core engine input.

**Category:** [[Cross-Sectional Allocation Index]]
**Related:** [[Country Dossiers]] · [[Feasibility Verdict]] · [[Research Foundation]]
