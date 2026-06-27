---
title: "Five Facts about the UIP Premium"
authors: "Şebnem Kalemli-Özcan, Liliana Varela"
year: 2024
venue: "NBER Working Paper / working draft (March 2024); orig. NBER SI 2019"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [panel-regression, two-stage-regression, survey-expectations, news-based-EPU, fixed-effects]
alpha: [A5, A1, L2]
markets: [global]
relevance: 5
pdf: "research/papers/httpssebnemkalemliozcan.comassetsworkingpapersdraft_2024_march_nber.pdf"
tags: [gravity/lit]
---

# Kalemli-Özcan & Varela 2024 — Five Facts about the UIP Premium
> **One-line:** Using survey expectations for 34 currencies (1996-2018), the EM UIP wedge is **always positive** and global + country-specific policy risk together explain **>40%** of its time-variation; crucially, the UIP wedge **comoves negatively with capital inflows in EMs** — and that price-quantity correlation *vanishes once risk factors are controlled for*, i.e. risk is the omitted variable linking flows and currency excess returns.

## Citation
Kalemli-Özcan, Ş., & Varela, L. (2024). "Five Facts about the UIP Premium." NBER Working Paper (March 2024 draft). (Earlier titled "The Exchange Rate and Interest Rate Disconnect," NBER SI 2019.)

## The question
What drives endogenous deviations from Uncovered Interest Parity (the "UIP premium / wedge" = interest-rate differential minus *expected* exchange-rate change), how do global vs country-specific risk factors interact to explain it, and how does this currency-risk *price* relate to the *quantity* of capital flows — differently in emerging (EM) vs advanced (AE) economies?

## Method & data
- **UIP wedge measured with survey expectations, not realized FX:** uses *Consensus Economics* monthly surveys of expected exchange rates at 1/3/12/24-month horizons (avg 55 forecasters per AE currency, 17 per EM currency; base currency always USD). This sidesteps the standard ex-post UIP test by using ex-ante expected depreciation.
- **Panel:** 34 currencies = **12 AEs + 22 EMs, monthly, 1996m11-2018m12**. Excludes country-months under fixed-rate regimes (Ilzetzki-Reinhart-Rogoff classification). Deposit rates, money, prices from IMF IFS; CDS/default from Bloomberg; capital flows interpolated to monthly (à la Miranda-Agrippino & Rey 2020).
- **Risk proxies:** global = VIX, US convenience/liquidity yields; country-specific = a *Policy Risk Premium (PRP)* index built Baker-Bloom-Davis-style from Factiva newspaper counts, augmented with EM words (capital controls, expropriation, nationalization, corruption), plus ICRG investment-profile/democratic-accountability and socioeconomic risk.
- **Identification:** panel regressions of the UIP wedge on global + country risk factors (with heterogeneous country slopes); a **two-stage regression** where stage 1 regresses forecast *dispersion* (high-low forecast spread, cross-investor std dev, e.g. from J.P. Morgan) on lagged global+country risk, stage 2 uses the predicted uncertainty to explain interest-rate differentials.

## Key findings (with numbers)
1. **EM UIP wedge is always positive** — persistent expected currency excess returns; AE wedge fluctuates around zero.
2. **Global + country policy risk jointly explain >40%** of EM-UIP-wedge time-variation. Allowing country-specific VIX loadings raises adjusted R² by **125%**; country-specific EPU slopes by **130%**; both together by **150%**. Global and local risk are *largely distinct*: their correlation is only **22%** on average (Turkey 2%, Brazil 18%, Chile 47%).
3. **Decomposition:** in EMs corr(UIP wedge, interest-rate-differential component) = **70%**, while corr(UIP wedge, expected-FX-change term) = **−21%**. In AEs the pattern flips: corr(wedge, FX term) = **93%**, and the rate-differential link is low/insignificant. → EM currency risk is priced *in the interest-rate differential*; AE risk shows up *in the exchange rate*.
4. **Investor expectations predict FX:** foreign investors expect EM currencies to depreciate most of the time and price an ex-ante premium into rate differentials. The two-stage result shows risk-driven forecast *dispersion* → higher EM rate differentials; for AEs only *global* risk is priced and the coefficient is **less than half** the EM coefficient.
5. **UIP wedge comoves negatively with capital inflows in EMs** (absent in AEs); this within-country correlation is **muted to insignificance once global + local risk factors are included** — risk factors were the omitted variable connecting the *quantity* (flows) and *price* (UIP premium) of currency risk.

## Mechanism
Risk-averse global financial intermediaries demand compensation for bearing time-varying global (VIX) and country-specific (policy uncertainty) risk when holding EM currencies. They price this compensation *ex ante* into the interest-rate differential, so the high EM carry is endogenous to perceived risk rather than a free lunch. Capital flows respond to the same risk shocks, which is why flows and the UIP premium comove — but the comovement is a reflection of common risk drivers, not a structural flow→price channel that survives controls.

## -> Gravity application
Directly informs **A5 (carry + risk-switch)** and the **L2 regime-detector**. (1) The headline result — high EM carry is *compensation for global+country risk*, and the carry-flow comovement is risk-driven — tells Gravity that an A5 carry book must be **risk-gated**: harvest the EM UIP premium only when the VIX + country-PRP regime is benign, and cut/flip when either spikes. (2) Build Gravity's **L2 country-risk score from this exact recipe**: VIX (global) + a Factiva/news-based country PRP index + ICRG investment-profile/socioeconomic risk — these are concrete, replicable inputs for the per-country dossier. (3) Fact 5 is a *warning for the flow→price thesis*: in EMs the raw correlation between capital inflows and the currency premium **disappears after risk controls**, so Gravity's L3 must residualize flow signals against the global+country risk state before trading them, or risk trading a spurious risk-proxy. (4) Fact 3 (EM premium lives in the rate differential, AE in the FX term) means the **flow-sensor must read different instruments per country tier**: rate-differential / carry signals for EMs, dollar-factor / FX signals for AEs. (5) The 22% global-vs-local risk correlation justifies keeping **two orthogonal regime axes** (a global risk-on/off axis and a per-country idiosyncratic-risk axis) rather than one composite.

## Limitations & caveats
- Survey-based expectations may not equal true risk-neutral expectations; Consensus forecasts can be biased/sticky, and EM coverage (17 forecasters) is thin.
- All results are *contemporaneous/explanatory*, not predictive — high R² on risk factors does **not** mean the UIP premium is forecastable out-of-sample.
- Fixed-rate country-months are excluded, so the framework is silent precisely on pegged/managed regimes (several Gravity nodes).
- The PRP news index inherits Baker-Bloom-Davis fragilities (keyword sensitivity, newspaper coverage drift).
- Monthly frequency; capital flows are interpolated to monthly, injecting smoothing that can attenuate the flow-premium correlation it measures.

## Verdict
**Core (supporting-to-core for A5/L2).** This is the cleanest modern evidence that EM carry is risk-priced and that the flow↔currency-return link is mediated by global+country risk — both load-bearing for how Gravity gates its carry and residualizes its EM flow signals. Highly relevant; the main caveat is that it is explanatory, not a tradable predictive model.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
