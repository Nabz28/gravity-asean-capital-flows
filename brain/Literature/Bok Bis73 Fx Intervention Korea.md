---
title: "Foreign exchange market developments and intervention in Korea"
authors: "Sangdai Ryoo, Taeyong Kwon, Hyejin Lee (Bank of Korea)"
year: 2013
venue: "BIS Papers No. 73"
type: literature-note
category: "Carry & Currency Risk Index"
methods: [descriptive, institutional-analysis, policy-case-study]
alpha: [A5, A4, L2, L4]
markets: [KOR]
relevance: 3
pdf: "research/papers/bok_bis73_fx_intervention_korea.pdf"
tags: [gravity/lit]
---

# Ryoo, Kwon & Lee (BoK) 2013 — Korean FX Market & Intervention

> **One-line:** The won is a structural **risk-on/risk-off currency** whose crisis-time blowups come from a self-reinforcing **bank-funding loop** (exporter/AMC forward-dollar selling → banks fund the short via short-term external USD debt → dollar squeeze in stress forces fire-sale rollovers); BoK intervenes *reactively and only after* the market moves, working mainly through the **signalling channel**, fully sterilizing via MSBs — and post-2010 macroprudential limits cut foreign-bank-branch short-term debt from **>90% to ~60% of external debt**.

## Citation
Ryoo, S., Kwon, T. & Lee, H. (2013). "Foreign exchange market developments and intervention in Korea." *BIS Papers No. 73*, pp. 205–213. Bank of Korea. JEL E58, F31.

## The question
Descriptive policy review: (1) Why has the Korean won been so volatile and crisis-prone under the post-1997 float? (2) How, when, and through which channels does the BoK/MOSF intervene, and how is it sterilized? (3) Did the post-2010 macroprudential package actually reduce won vulnerability?

## Method & data
- **Data/approach:** narrative + institutional description, BoK and Bloomberg series (USD/KRW level and 3-month implied vol from 1999). Covers the float (1997) through Q3-2012, centered on the 2008 GFC and 2010–11 European crisis. No formal model — the paper explicitly says no reliable indicator set or model governs intervention timing.

## Key findings (with numbers)
- **KRW is asymmetrically a risk currency:** appreciates slowly in risk-on (current-account surplus), spikes sharply in risk-off; implied vol "moderate in risk-on, surges in risk-off." Korea was "one of the most severe cases" in 2008.
- **The vulnerability mechanism (the core contribution):** exporters (esp. shipbuilders) and AMCs forward-sell USD to hedge; banks square by borrowing short-term USD (mostly via foreign bank branches) and buying domestic bonds. Maturity mismatch + large external debt ⇒ in crises, **dollar squeezes force rollover failure and fire-sale securities selling for safe-haven USD**, pushing KRW down, which signals weakness and worsens funding — onshore and offshore FX-funding stress feed each other (Ree et al. 2012).
- **Intervention is reactive, discretionary, secret:** "actual intervention is based on developments at least being observed — not pre-emptively." Conducted via confidential agent banks; no public disclosure (to avoid feeding speculation).
- **Channels:** **signalling channel "generally the most effective"**; portfolio-balance and microstructure channels sometimes work; overall effect has weakened as the market grew; monetary channel nil because intervention is **fully sterilized** (primary tool: MSB issuance/withdrawal; also MSA deposits, repo).
- **Crisis liquidity provision:** in 2008 BoK supplied **$10.27bn via competitive-bid swaps** plus **$16.35bn via the Fed swap line**.
- **Macroprudential package worked:** post-2010 (bank forward-position limits, withholding tax on foreign KTB/MSB purchases, macroprudential stability levy on non-deposit FX liabilities) cut foreign-bank-branch short-term debt from **>90% → ~60%** of external debt by Q3-2012; KRW vol generally fell — though authors caution this partly reflects fewer shipbuilding orders and a shift to longer-horizon sovereign/real-money bond investors (reversed dominance late-2009), which reduces herding.

## Mechanism
Impossible-trinity bind: open capital account + float + inflation target. The hedging-driven bank-funding loop converts a *current-account-surplus* economy into one with large *short-term external debt*, so risk-off triggers a USD funding run that mechanically depreciates KRW. Intervention can lean against volatility (signalling) and supply USD liquidity (swap market) but is sterilized so as not to disturb the rate path; macroprudential tools attack the *stock* of mismatch rather than the flow.

## -> Gravity application
A **regime + carry-risk reference for the Korea FX node** (descriptive, so it informs L2 state definitions and A5 risk-switch logic, not a coefficient).
1. **A5 carry + risk-switch (best use):** KRW is a canonical carry/risk currency — long in risk-on, violently unwound in risk-off via the funding-squeeze channel. Gravity's A5 should treat KRW as a high-beta risk leg and gate it on a global risk-off detector (VIX/dollar-funding stress), expecting sharp asymmetric downside.
2. **L1 detectable mechanical-flow feature:** bank short-term external-debt / forward-position data and the FX-swap basis are observable proxies for the funding-loop pressure — a leading stress sensor for the won.
3. **L2 regime gating — intervention is an event, not a forecast:** BoK intervenes *after* observed moves and never discloses; for Gravity this means (a) intervention is itself a detectable price-consequence event to fade/follow, and (b) the signalling channel can cap moves — model intervention reaction functions as a regime constraint on KRW, not as predictable.
4. **A4 mechanical hedging flow:** exporter/shipbuilder forward-dollar selling is a structural, partly-calendar FX-supply force distinct from speculative flow.
5. **L4 risk sizing:** the macroprudential-driven decline in vol post-2010 is a reminder that the won's flow→price elasticity is **regime/structure-dependent** — recalibrate sizing across the pre/post-2010 break.

## Limitations & caveats
- **Central-bank policy note — no econometrics, no event-study, no t-stats**; effectiveness claims ("signalling most effective", macroprudential "helped") are asserted, and the authors themselves flag confounders (fewer ship orders, investor-base shift).
- Intervention is undisclosed, so no intervention dataset is provided — the reaction function can only be inferred.
- Ends Q3-2012; pre-dates 2015 RMB shock, 2018 EM selloff, COVID; the funding-loop structure may have evolved.
- Self-assessment by the intervening institution — favorable framing of its own tools.

## Verdict
**Supporting** — no identification, but the clearest available articulation of *why* KRW is a risk currency (the hedging→short-USD-debt→squeeze loop) and how BoK reacts, which directly informs Gravity's A5 risk-switch treatment of KRW, an L1 funding-stress sensor, and an L2 reminder that intervention is a reactive, sterilized, signalling-driven event to be detected — not forecast.

**Category:** [[Carry & Currency Risk Index]]
**Related:** [[Alpha Engine]] · [[Country Dossiers]] · [[Feasibility Verdict]]
