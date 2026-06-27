---
title: "Exchange Rate Risk Premium: An Analysis of its Determinants for the Mexican Peso-USD"
authors: "Guillermo Benavides"
year: 2016
venue: "Banco de México Working Paper No. 2016-11"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [OLS, VAR, risk-neutral-density, option-implied, impulse-response]
alpha: [A5, A1, L2]
markets: [MEX, USA]
relevance: 3
pdf: "research/papers/banxico_mxn_exchangerate_riskpremium.pdf"
tags: [gravity/lit]
---

# Benavides 2016 — MXN/USD Exchange Rate Risk Premium Determinants
> **One-line:** The 3-month MXN/USD FX risk premium (extracted from option-implied risk-neutral densities) is driven mostly by EMBI (largest coefficient ≈0.1011), then VIX/TED — i.e. *global EM sovereign risk and risk-aversion*, not Mexico-specific fundamentals; CME order flow is significant but small.

## Citation
Benavides, G. (2016). *Exchange Rate Risk Premium: An Analysis of its Determinants for the Mexican Peso-USD.* Banco de México Working Paper 2016-11. JEL C22, C53, C58, G10, G13.

## The question
(1) Estimate the MXN/USD exchange-rate risk premium (ERP = expected future spot − current forward) from option-implied risk-neutral densities, and (2) identify which financial variables drive it. ERP = the compensation FX investors demand for an expected peso depreciation; a forward-looking risk-aversion gauge.

## Method & data
- **ERP extraction:** Risk-neutral densities (RND) from 3-month MXN/USD currency options via the **Volatility Function Technique** (Malz 1997; Garman-Kohlhagen). ERP measured as the percentage gap between the (non-parametric) VFT density mean and a lognormal density with the same mean/SD (Díaz de León-Casanova 2004 procedure).
- **Data:** daily MXN/USD spot + 3-month forward; VIX; TED spread; Credit Suisse ROCI carry-trade index; JP Morgan EMBI; CME futures net long/short positions (order flow). Option strategies (ATM 50-delta, 25-delta risk-reversals & strangles) from UBS OTC dataset. Domestic risk-free = 28-day Mexican CDs; foreign = US CDs.
- **Sample:** 01/Jan/2007–31/Dec/2015 (**2,354 daily obs**); order-flow subsample 31/Dec/2009–31/Dec/2015 (**1,571 obs**). An Andrews-Quandt test found a **structural break at end-2008**, so the reported regression starts Jan-2009.
- **Model:** OLS in first differences — `ΔERP = α + β1·ΔVIX + β2·ΔTED + β3·ΔCarry + β4·ΔEMBI + β5·ΔOF + u`, White HC SEs (ARCH-LM/White/Breusch-Pagan flagged heteroskedasticity). Plus a 2-lag **VAR** (order: ERP, VIX, Carry, OF; SBIC lag selection) with Cholesky impulse-responses for robustness.

## Key findings (with numbers)
- **EMBI is the dominant driver:** largest-magnitude, statistically significant coefficient ≈ **0.1011**. Author stresses this is *global* EM sovereign risk, not Mexico-specific default risk.
- **Ranking (linear regression):** EMBI > TED > VIX (all significant and Wald-test-distinct from each other). When order flow is added, ranking is EMBI > VIX > ROCI carry; TED drops out (insignificant) in the final spec.
- **Carry index has a negative sign:** rising carry-trade profitability → peso appreciates → ERP falls. Economically coherent.
- **Order flow (CME net positions):** statistically significant but small in magnitude.
- **VAR / impulse-responses:** the largest ERP response comes from a one-SD **VIX shock** (risk-aversion), with carry second. Qualitatively confirms the OLS conclusion: global financial-risk factors (EMBI, VIX) dominate ERP dynamics.
- ERP spiked in the 2008-09 crisis (peso depreciated ~19% in Oct-2008), Sept-2011 (Greek crisis), and May-2013 (Taper Tantrum), then trended lower/calmer from 2012-2014.

## Mechanism
The peso's risk premium is a *price of global risk*, not of Mexican idiosyncratics. When global EM sovereign risk (EMBI) or equity-vol risk-aversion (VIX) rises, FX investors demand more compensation to hold pesos → ERP widens → peso under depreciation pressure. Carry-trade demand works the opposite way (inflows compress ERP). Order flow proxies high-frequency dealer/speculative trading pressure.

## -> Gravity application
- Feeds **A5 (carry + risk-switch)** and **L2 (regime-detector)** for the MXN node. The result that EMBI/VIX dominate the peso risk premium tells Gravity that MXN is a *high-beta risk-on/risk-off* currency: when global risk flips, the peso's risk premium (hence expected return) moves predictably. L2 can use a VIX/EMBI regime flag to switch the MXN carry signal on/off.
- **Order-flow validation (A1/L1):** the paper confirms CME net-position order flow carries (small) information for ERP — supports using futures positioning as one Gravity flow sensor for MXN, while warning the standalone signal is weak.
- **Option-RND toolkit:** the VFT/RND extraction is a directly reusable *nowcast of the market's expected depreciation distribution* — Gravity could read RND skew on MXN options as a forward-looking flow-pressure / crowding indicator (positive skew = market expecting peso depreciation).
- Practical signal: trade the *price consequence* — when EMBI/VIX jump, the detected risk-premium widening implies short-MXN / risk-off positioning; when carry richens with calm vol, fade it.

## Limitations & caveats
- **Correlational, not causal** and endogeneity-prone: order flow is "highly sensitive to variations in the exchange rate" (admitted). VAR Cholesky ordering is ad hoc.
- ERP is defined inconsistently across the literature ("not a standard concept"); the VFT density-difference proxy is one of many possible measures.
- All variables in first differences as % changes — captures co-movement, not levels or longer-horizon predictability; says nothing about tradable Sharpe.
- Single currency (MXN), single (3-month) horizon; commodity/oil drivers omitted despite Mexico's oil exposure.
- Structural-break handling means pre-2009 dynamics excluded; regime-switching explicitly left to future work.

## Verdict
**Peripheral-to-supporting.** Useful confirmation that the MXN risk premium is a global-risk play (EMBI/VIX), which validates Gravity's A5/L2 design for the Mexico node and points to RND skew + CME order flow as candidate sensors. But it is descriptive/correlational with no backtest, no Sharpe, and weak identification — informs framing, not a core signal.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
