---
title: "The Effects of Foreign Investors' Holdings on the Local Currency Sovereign Bond Markets in Latin America"
authors: "Iván Baumann Fonay"
year: 2022
venue: "Inter-American Development Bank, Technical Note IDB-TN-2451"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [panel-IV, fixed-effects, interaction-terms, nonlinear-threshold]
alpha: [A3, A5, L1, L3]
markets: [ARG, BRA, CHL, COL, MEX, PER, URY]
relevance: 4
pdf: "research/papers/idb_foreigninvestors_localcurrency_latam.pdf"
tags: [gravity/lit]
---

# Baumann Fonay 2022 — Foreign Holdings & LC Sovereign Bond Yields in LatAm
> **One-line:** Foreign participation in LatAm local-currency government bonds is a double-edged sword — it compresses yield spreads by ~4.5–12bp (up to 22–29bp with time effects) per extra ppt of foreign share in calm times, but *raises* spreads once expected depreciation jumps past a threshold (~3.5ppt/month in the cleanest model); capital controls on outflows are the single most powerful spread driver (~−30 to −46bp).

## Citation
Baumann Fonay, I. (2022). *The Effects of Foreign Investors' Holdings on the Local Currency Sovereign Bond Markets in Latin America.* IDB Technical Note IDB-TN-2451, May 2022. Inter-American Development Bank, Department of Research.

## The question
Do foreign investors lower local-currency (LC) sovereign bond yield spreads in Latin America, and is that effect linear — or does it flip ("blessing → curse") when depreciation expectations deteriorate? Secondary: do capital controls and fundamentals condition the effect?

## Method & data
- **Panel instrumental-variables fixed-effects** regression of LC 5y bond yield *spread over US Treasury* on the share of foreign holdings, fundamentals, and risk factors, with **interaction terms** to detect nonlinearity (following Ho 2019; Ebeke & Lu 2015). Foreign share, public debt/GDP, Δinflation and Δexpected-depreciation are instrumented with lags + "financial remoteness" to address endogeneity.
- **Sample:** 7 LatAm countries (Argentina, Brazil, Chile, Colombia, Mexico, Peru, Uruguay), **monthly**, 2004–mid-2021, foreign-holdings from the Arslanalp-Tsuda (2014, updated) database. n ≈ 1,070–1,167.
- Key constructs: expected depreciation = 1y NDF/spot spread − US 1y Treasury; reserves/imports (months); capital-controls indices for inflows and outflows separately (Fernández et al. 2016, 0–1); Latam corporate spread (ICE BofA) as market-risk proxy; IIF net portfolio inflows.
- 9 model specifications (Table 2), some with time controls, some with interaction terms.

## Key findings (with numbers)
- **Baseline (linear) effect of foreign holdings:** −4.5 to −12bp on the spread per +1ppt foreign share in Models 1/4/5/7/8 (sign in line with literature, often not individually significant). In time-effects models where it *is* significant, the coefficient is larger: −22 to −29bp. (Cf. literature: Peiris 2010 ~−6bp; Ebeke & Lu 2015 ~−60–80bp per 10ppt; Carvalho-Fidora euro area −13bp.)
- **Nonlinearity (the curse):** the interaction Foreign-Participation × ΔExpected-Depreciation is positive and significant (β ≈ +0.078–0.081, *** ). At the 5th percentile of Δdep (≈ −2ppt), +10ppt foreign holdings reduce spread by ~2–4bp; at the 99th percentile (≈ +10ppt depreciation shock), +10ppt foreign holdings *raise* spreads by ~5–7bp. The sign flip kicks in at Δexpected-depreciation ≈ **+3.47ppt/month (~97th pct)** in Model 8, but as low as **+0.57ppt (85th pct)** in Model 6.
- **Capital controls dominate:** controls on *outflows* lower spreads ~−22 to −46bp (***); controls on *inflows* raise spreads ~+7 to +23bp. Outflow-control effect ≈ 2× inflow-control effect. (Authors flag these were "strangely overlooked" in prior literature.)
- **Fundamentals matter for LC bonds:** fiscal balance (≈ −1bp per ppt, ***), public debt/GDP (+, sig.), reserves/imports (≈ −0.27 to −0.57, sig.) all enter with expected signs. External debt/GDP and the current-account proxy are *not* significant → LC bond yields have become sensitive to **reserves** and fiscal strength, not external debt (confirms IMF 2020).
- **External-factor channel:** ΔLatam corporate spread is +, *** in no-time-control models (external risk transmits to *domestic-currency* bonds, à la Calvo) — but IIF net portfolio flows lose significance once corporate spread is included.
- **Country effects (Table 3):** Argentina carries large positive idiosyncratic spread (+12 to +16, an outlier driving most extreme values); Chile/Mexico/Uruguay negative.

## Mechanism
Foreign investors hold unhedged LC bonds for the dollar-expected-return pickup; in normal times exchange-rate noise is too small to unwind positions, so their incremental demand compresses yields. When depreciation expectations spike, the unhedged FX loss justifies unwinding, and concentrated foreign ownership becomes a **fire-sale amplifier**, pushing spreads up — a flow-driven, currency-risk (not credit-risk) channel. Reserves act as "insurance" that mutes this; capital controls on outflows mechanically trap the marginal seller.

## -> Gravity application
Strong **A3 (lead-lag/spillover)** + **A5 (carry + risk-switch)** content for the bond/FX side of L1/L3:
- **Detect the flow state, trade the consequence:** foreign-holdings share (Arslanalp-Tsuda) is an *observable, slow-moving* flow-stock that Gravity's L1 can track per country. The sign of its price impact is **state-dependent on expected depreciation** — Gravity should condition any "foreign bonds → lower yield" signal on the NDF-implied depreciation regime (carry-on vs risk-off), exactly the A5 switch.
- **Concrete regime threshold:** when Δ1y-NDF-implied depreciation exceeds ~+3.5ppt/month, flip the sign — high foreign ownership becomes a *short* (spread-widening) catalyst rather than a tailwind. This is a directly codable L2 gate.
- **Capital-controls overlay:** outflow-control intensity (Fernández index) is the dominant cross-sectional spread driver — Gravity's country dossiers/A2 cross-sectional ranking should include it as a feature.
- **Reserves as buffer feature** (reserves/imports) for the risk-switch and for cross-country differentiation of who survives a flow reversal.
- Peru-relevant: included in the panel; its idiosyncratic spread effect is near-neutral/small-negative, i.e. a "well-behaved" LC market vs Argentina's tail.

## Limitations & caveats
- Foreign-participation per-se coefficient is frequently *insignificant* — the robust result is the *interaction*, not the level.
- Argentina dominates the extreme values; results "perform worse" without it, so identification leans on one tail country.
- Quarterly foreign-holdings forward-filled to monthly (interpolation noise); term mismatch between 1y NDF depreciation proxy and 5y bond spread acknowledged as a real weakness (LatAm FX/NDF markets thin — Peru NDFs only quote to 9 months).
- Reduced-form/correlational despite IV; "why and when foreigners enter" left unanswered (liquidity vs investors chicken-and-egg).

## Verdict
**Supporting.** Gives Gravity a concrete, state-dependent flow→price rule for EM LC bonds (carry-on compresses, risk-off amplifies) with a usable NDF threshold and a capital-controls feature, across 7 markets including Peru. Not core (interaction-only, single-tail identification) but a clean A3/A5 building block for the bond layer.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Research Foundation]]
