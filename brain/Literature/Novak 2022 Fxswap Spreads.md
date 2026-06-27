---
title: "Hungarian forint FX swap spreads during and beyond crisis times"
authors: "Zsuzsanna Novák; Nikolett Sereg"
year: 2022
venue: "Journal of International Studies, 15(1), 26-46"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [VARX, OLS, ADF-unit-root, Granger-causality, Johansen-cointegration]
alpha: [A5, A3, L1, L2]
markets: [HUN]
relevance: 4
pdf: "research/papers/novak_2022_fxswap_spreads.pdf"
tags: [gravity/lit]
---

# Novák 2022 — Hungarian Forint FX Swap Spreads
> **One-line:** Deviations of HUF FX-swap implied rates from covered-interest-parity are driven positively by counterparty risk (5y CDS), EM risk (EMBI) and funding stress (TED) and dampened by central-bank FX-swap tenders — a VARX with adj-R² ≈ 0.95 (EURHUF) / 0.92 (USDHUF), giving Gravity a directly-tradable CIP-deviation stress gauge for a small open EM.

## Citation
Novák, Zs. & Sereg, N. (2022). "Hungarian forint FX swap spreads during and beyond crisis times." *Journal of International Studies* 15(1): 26-46. doi:10.14254/2071-8330.2022/15-1/2.

## The question
What drives the deviation of 3-month EURHUF and USDHUF FX-swap implied interest rates from their covered-interest-parity (CIP) values — i.e. the FX-swap spread / cross-currency basis — and how effective is central-bank (MNB) FX-swap intervention at compressing it, across crisis and calm sub-periods?

## Method & data
Daily and monthly Bloomberg/Reuters quotes, Jan 2008–Dec 2021 (extended from a 2008-2018 core). N = **3,556 trading days (EURHUF)**, **3,575 (USDHUF)**. FX-swap spread = HUF interbank (BUBOR) minus the CIP-implied rate from spot + forward points. Modelling: ADF unit-root tests (Schwert rule, 28 lags) → first-difference non-stationary regressors → OLS, then a **VARX(2)** (two lags by BIC/HQC) with endogenous {Δln(EURHUF/USDHUF), ΔTED, ΔEMBI, ΔHUN 5y USD CDS} and exogenous policy variables {MNB FX-tender dummy, MNB swap-spread, HUF 3y/5y bond overbidding}. Sub-periods: 2008-12 (crisis), 2013-15, 2016-18, 2020-21 (COVID). Robustness: HC1/HAC errors, Granger causality, VECM/Johansen (rejected as biased).

## Key findings (with numbers)
- **VARX fit is very high** (the swap spread is strongly autoregressive): adj-R² = **0.950 (EURHUF)**, **0.920 (USDHUF)** for 2008-18; swapspread_1 coeff ≈ 0.88 (EURHUF) / 0.67 (USDHUF).
- **Risk drivers enter positive & significant:** ΔEMBI (+0.00066 EURHUF / +0.00052 USDHUF, lag1, p<0.01), ΔHUN 5y CDS (+0.00022 / +0.00023, p<0.01/0.05), ΔTED (+0.00058 / +0.00047, lag1). So a rise in EM risk, country credit risk, or USD funding stress **widens** the CIP deviation.
- **Asymmetry by currency:** Hungarian CDS is a *more persistent* driver of USDHUF spreads (both lags significant) than EURHUF; EMBI matters relatively more for EURHUF. Interpretation: in the worst stress, HUF swap turnover concentrates in EUR/CHF, USD pushed to the background; country risk is the binding barrier for USDHUF.
- **Policy works:** MNB FX-swap-tender dummy enters **negative & significant** (−0.0075 EURHUF / −0.0073 USDHUF) — tenders *compress* mispricing. But the announced 3-month MNB swap price enters **positive** (+0.035 EURHUF) — overly-favourable central-bank pricing can itself *widen* the basis.
- **Magnitudes / regimes:** spreads peaked post-Lehman — EURHUF max **91 bps** (27 Oct 2008), USDHUF **107 bps** (3 Dec 2008). 2008-12 avg 20/30 bps; 2013-15 ~14/18; 2016-18 near-zero (EUR) / <10 bps (USD); global USD shortage kept USDHUF spread persistently >0 through 2021 while EURHUF effectively closed.
- **Sign flip in COVID (2020-21):** Hungarian CDS turned *negative* on swap spreads (−0.00206 USDHUF lag1) — in that window the *variability* not the level of spreads signalled stress, and country risk co-moved with downside swap volatility.

## Mechanism
FX-swap spread = the cross-currency basis = the price an EM pays to borrow hard currency synthetically when CIP arbitrage is impaired. Hedging demand (banks closing on-balance-sheet FX mismatches, institutional hedge ratios, NFC bond issuance) is price-inelastic; arbitrage is constrained by balance-sheet/counterparty regulation. So counterparty risk (CDS), broad EM risk (EMBI) and dollar-funding stress (TED) push the basis wider, while central-bank FX-swap tenders inject the missing liquidity and pull it back. The basis is therefore a **real-time gauge of cross-border funding pressure on the forint**.

## -> Gravity application
- **A5 carry + risk-switch (L1/L2):** The HUF FX-swap basis is a clean, high-frequency **funding-stress sensor** for the carry leg. When detected portfolio outflow coincides with a *widening* basis (CDS/EMBI/TED up), Gravity's regime-detector should flip to risk-off and the carry trade should be cut — the basis is the early tell that the carry is becoming costly to fund/hedge.
- **L1 flow-sensor input:** CDS, EMBI, TED and the basis itself are all the same instrument family flagged in the EC HUN dossier — Gravity can reuse them as the HUN risk-vector. The paper quantifies their signs and persistence so they can be weighted.
- **A3 spillover:** TED (USD funding) feeding the *EUR*HUF basis shows global-dollar stress transmits into a non-dollar EM pair — a concrete lead-lag channel (US funding → HUF hedging cost) for the spillover engine.
- **Policy-aware overlay:** MNB tender days compress the basis; Gravity must treat scheduled CB FX-swap operations as a known mean-reversion force (don't trade the consequence of a flow into a CB-backstopped basis).

## Limitations & caveats
- Authors are candid: **VARX is descriptive here, not predictive** — "our aim is simply to provide an adequate framework for analysing policy effects," and the model is "very sensitive to lag and variable selection." High R² is mostly the autoregressive lag, not the risk drivers.
- OLS on first differences explained **<5%** of daily spread change; explanatory power lives almost entirely in the lagged spread.
- HAC/HC1 robust errors drop EMBI (EURHUF) and both TED+EMBI (USDHUF) — the risk-driver significance is fragile to error correction.
- Omitted variables the authors flag: foreigners' net HUF position and the FX-loan share — i.e. the actual *flow* is not in the model. No trading rule, no Sharpe, no OOS.

## Verdict
**Supporting.** It does not deliver a backtested alpha, but it precisely characterises and signs the HUF funding-stress / CIP-deviation gauge that Gravity's carry and regime layers need, and it validates central-bank-intervention as a mean-reverting force on that gauge. Relevance 4 for a country-focused EM build; would be 5 if it included a flow variable or a tradable strategy.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
