---
title: "Foreign participation in the local currency bond markets of emerging market economies: good or bad for market resilience and financial stability?"
authors: "Hong Kong Monetary Authority (summarizing Ho 2019 and Leung & Wan 2019)"
year: 2020
venue: "BIS Papers No 113, pp. 133–140"
type: literature-note
category: "Foreign Flows & Returns Index"
methods: [panel-regression, marginal-effects, volatility-spillover, GARCH-spillover]
alpha: [A1, A3, L1, L2]
markets: [CHN, IND, IDN, MYS, PHL, KOR, THA, MEX]
relevance: 3
pdf: "research/papers/bis113_mexico_foreign_lcbond_participation.pdf"
tags: [gravity/lit]
---

# HKMA 2020 (BIS Papers 113) — Foreign Participation in EME Local-Currency Bond Markets
> **One-line:** Once foreign holdings exceed ~13% of a local-currency EME govt bond market, foreign participation *narrows* yield spreads in calm times (~43bp tighter at 40% holdings under appreciation expectations) but *widens* them under strong depreciation expectations (~+47bp at 40% holdings) — and the entire effect runs through the **currency-risk** component, not credit risk; LC bond-fund flows show ~2x the FX volatility spillover (15.10 vs 6.47) of hard-currency funds during distress.

> **Label caveat (important):** Manifest tags this "Mexico" / cluster country_MEX, but the note is authored by the **Hong Kong Monetary Authority** and the empirics cover **emerging Asia** (China, India, Indonesia, Malaysia, Philippines, South Korea, Thailand). **Mexico is NOT a sample country.** The mechanism is highly transferable to Mexico (a large, heavily foreign-held LC govt-bond market — Mbonos), but treat all numbers as emerging-Asia evidence applied by analogy.

## Citation
Hong Kong Monetary Authority (2020). *Foreign participation in the local currency bond markets of emerging market economies: good or bad for market resilience and financial stability?* BIS Papers No 113, 133–140. Summarizes Ho (2019, HKMA RM 2019/14) and Leung & Wan (2019, HKMA RM 2019/09). JEL G15, F31, F32.

## The question
(1) Does larger foreign presence in Asian LC government-bond markets affect the yield spread, and which component (currency risk vs credit risk)? (2) Does currency denomination of EME bond funds matter for fund-flow behavior during market distress?

## Method & data
- **Two underlying studies summarized.**
  - **Ho (2019):** panel of emerging Asia (CHN, IND, IDN, MYS, PHL, KOR, THA) LC govt-bond yield spreads regressed on foreign-holdings share, *conditional on FX-rate expectations* proxied by **risk reversals** (option-implied skew). Decomposes spread into currency-risk and credit-risk components; reports marginal-effect plots over foreign-holdings levels. "Strong depreciation/appreciation" = 99th/1st cross-economy percentile of change in risk reversal.
  - **Leung & Wan (2019):** volatility-spillover model (EME exchange-rate vol → bond-fund-flow vol) on EPFR LC vs HC bond-fund flows, post-GFC, splitting "market distress" (10th pct fund flow / 90th pct flow vol) vs whole sample.
- **Data sources:** Bloomberg, EPFR Global, Asian Bonds Online, HKMA staff estimates. Illustrative event: 2013 taper tantrum (5y yield change 21–29 May 2013 vs foreign-holdings share; cross-economy R²=0.78).

## Key findings (with numbers)
- **Threshold non-linearity:** foreign holdings and yield spread display a *positive* relationship only once foreign holdings exceed **~13%**.
- **State-dependent spread effect (Ho 2019, Graph 3):**
  - Strong **appreciation** expectations → spread *narrows* ~**43bp** at 40% foreign holdings (vs ~10bp at 13%).
  - Strong **depreciation** expectations → spread *widens*, peaking ~**+47bp** at 40% foreign holdings.
- **Channel is currency risk, not credit risk:** the marginal effect appears entirely in the currency-risk component of the spread; **no significant effect on the credit-risk component** (both foreign and domestic investors bear similar credit loss, so foreign share doesn't amplify credit sensitivity).
- **Fund-flow volatility spillover (Leung & Wan 2019, Table 1):**
  - Distress: **volatility spillover LC 15.10*** vs HC 6.47*** — significantly different (LC ≈ 2.3x HC).** Volatility effect negative (LC −2.31*, HC −3.01***).
  - Whole sample: LC spillover 0.07* (HC 0.25, insignificant for HC); under normal conditions spillover affects *only* LC funds.
  - **Mean effect positive** (FX appreciation → more inflows): consistent with return-chasing (Bohn-Tesar, Bekaert et al.); LC vs HC mean effect not significantly different.
- **2018 episode:** Apr–Oct 2018 EME currencies (JPM EMCI) fell 14.9%; LC bond funds suffered larger outflows than HC — flows and FX vol tightly linked.

## Mechanism
Local-currency denomination does NOT eliminate FX risk; it *transfers* it from the issuer to the foreign investor. So when depreciation is expected, foreign holders of LC bonds face FX-translation losses and demand a higher currency-risk premium / flee — widening spreads precisely when holdings are large. In calm/appreciation states the same foreign demand compresses spreads (liquidity, search-for-yield). LC bond *funds* therefore transmit FX volatility into flow volatility far more than HC funds (whose investors don't bear local FX risk). Net: foreign participation is a "double-edged sword" — stabilizing in good times, amplifying in distress.

## -> Gravity application
- **Direct A1/A3 + L2 input for the *bond leg* of any heavily foreign-held LC market (incl. Mexico's Mbonos, ~30-40% foreign-held historically).** Gravity can build a *conditional* signal: foreign-holdings share × FX-expectation state (risk-reversal skew) predicts the *sign and size* of the LC-bond spread move. High holdings + depreciation skew ⇒ detect imminent foreign exit and trade the spread-widening / currency-weakening consequence.
- **Risk-reversal skew as a regime variable (L2):** the paper validates option-implied FX skew (risk reversals) as the conditioning state that flips foreign participation from spread-narrowing to spread-widening — a clean, tradable regime gate. Pair this with the Banxico risk-premium note (RND skew) for the MXN node.
- **A4/structural flag:** the ~13% foreign-holdings threshold gives Gravity a per-country "fragility level" — countries above it have a foreign-flow-amplification regime; below it, foreign flows are stabilizing. Useful for cross-sectional country ranking in the dossiers.
- **LC vs HC fund-flow distinction (L1 sensor design):** because LC fund flows carry ~2x the FX-vol spillover, Gravity's flow sensor should weight LC-denominated EPFR fund flows more heavily as an early-warning of FX-driven exits, and treat HC flows as the calmer baseline.
- Trade thesis: when a Gravity country sits above the foreign-holdings threshold AND risk-reversal skew turns depreciation-ward, position for LC-bond spread widening + currency depreciation; in the mirror state, fade.

## Limitations & caveats
- **Mexico is not actually studied** — this is emerging-Asia evidence; applying the 13% threshold / 43–47bp magnitudes to MXN is an analogy, not a measurement.
- It is a **summary note**, not the primary papers; coefficients are abridged, full specs/SEs are in the underlying HKMA Research Memos (Ho 2019; Leung & Wan 2019).
- Cross-economy pooling hides country heterogeneity; the 13% threshold and magnitudes are averages.
- Volatility-spillover table reports significance but the spillover units (15.10 vs 6.47) are model-specific and not a directly tradable elasticity.
- Conditional-on-expectations design uses ex-ante risk reversals — implementable, but the identification of "strong depreciation" via 99th-percentile tails limits sample for the most actionable state.

## Verdict
**Supporting.** Gives Gravity a concrete, *state-dependent* mechanism and conditioning variable (foreign-holdings share × FX skew) for the LC-bond / currency leg, plus a fragility threshold (~13%) usable in country ranking and an L1 weighting rule (LC > HC fund-flow sensitivity). Docked from "core" because Mexico is mislabeled/not in-sample and the numbers are emerging-Asia analogies in an abridged note.

**Category:** [[Foreign Flows & Returns Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
